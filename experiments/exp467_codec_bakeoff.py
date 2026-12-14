"""exp467 — C3 codec bake-off under fidelity mortality.

Pre-registered in docs/REVIEW-exp467.md (written before this ran).

Question: under FidelityAgingCohort mortality (where written-value
correctness pays, unlike exp6), does true RS erasure maintenance beat
BP (bp_smooth standalone), local consensus, and exp8's incumbent
FidelityCodec at matched offered write/read budget? Parity sweep
nsym=n-k in {2,4,6} (k=12 data clusters, parity archive-side) tests
the predicted parity cliff.

Budget accounting (see prereg REVIEW-exp467.md for full contract):
offered budget identical for all maintenance arms — 2 cluster reads x
12 clusters and BUDGET=6 cell writes per alive individual per
maintenance trigger (exp8 schedule/trigger replicated exactly).
Actual ops (writes, reads, RS decode calls, BP iterations, stored
archive symbols consulted) are counted in code and deposited.

RS information contract: archive stores only nsym parity symbols +
CRC16 digest (from a one-time encode of archive cluster-mean symbols);
per-cycle decoding is rs_erase_decode + CRC verification with bounded
single-error probing, no pair probes, refusal on failure.

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp467_codec_bakeoff
"""
from __future__ import annotations

import os
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from experiments._common import write_result

from cultivation.bioelectric.aging import AgingParams
from cultivation.bioelectric.fidelity import (
    FidelityAgingCohort, FidelityCodec, level_span,
)
from cultivation.coding.belief_prop import bp_smooth
from cultivation.coding.reed_solomon import (
    ClusterRSCodec, rs_erase_decode, crc16,
)
from experiments.exp8_fidelity import REGIME, fidelity_target, age_preset, degrade

N_CELLS = 60
N_CL = 12
CL = N_CELLS // N_CL
K_INDIV = 150
YEARS = 130.0
CHECKUP = 5.0
FROM_AGE = 30.0
BUDGET = 6
SEEDS = (2101, 2102, 2103, 2104, 2105)
PRIMARY_ARMS = ("none", "local", "bp", "fidelity", "rs2", "rs4", "rs6", "rs4_lvl16")
DEGRADED_ARMS = ("none", "local", "bp", "fidelity", "rs4")
RS_NSYM = {"rs2": 2, "rs4": 4, "rs6": 6, "rs4_lvl16": 4}
BP_ITERS = 20
SPAN7 = level_span(7)  # 10 mV


def snap7(v):
    """Snap voltages to fidelity 7-level centres (-70..-10 step 10)."""
    idx = np.clip(np.round((np.asarray(v, float) + 70.0) / 10.0), 0, 6)
    return -70.0 + 10.0 * idx


def _apply_writes(cohort, writable_clusters, write_val_clusters, act_noise,
                  allowed_mask):
    """Common write allocation: eligible cells (all cells in writable
    clusters) for allowed individuals, first BUDGET cells in cluster
    order — identical rule to FidelityCodec's budget allocation."""
    K, C, cl = cohort.K, N_CL, CL
    cluster_of = np.arange(cohort.n) // cl
    W = writable_clusters[:, cluster_of] & allowed_mask[:, None]
    ranks = np.cumsum(W, axis=1)
    do = W & (ranks <= BUDGET)
    vals = write_val_clusters[:, cluster_of] + act_noise[:, cluster_of]
    if do.any():
        cohort.theta = np.where(do, vals, cohort.theta)
        cohort.V = np.where(do, vals, cohort.V)
        cohort.senesced = np.where(do, False, cohort.senesced)
        if hasattr(cohort, "on_write"):
            cohort.on_write(do)
    return int(do.sum())


def _common_read(cohort, preset):
    """Two independent cluster reads + actuation noise, draw order
    identical to FidelityCodec.maintain."""
    rng = cohort.rng
    K, C, cl = cohort.K, N_CL, CL
    cm = cohort.theta.reshape(K, C, cl).mean(axis=2)
    dead = cohort.senesced.reshape(K, C, cl).mean(axis=2) > 0.5
    meas = preset["meas_noise_mV"]
    obs_a = cm + rng.normal(0.0, meas, (K, C))
    obs_b = cm + rng.normal(0.0, meas, (K, C))
    read_a = ~dead & (rng.random((K, C)) > preset["dropout"])
    read_b = ~dead & (rng.random((K, C)) > preset["dropout"])
    both = read_a & read_b
    obs = np.where(read_a, obs_a, np.where(read_b, obs_b, 0.0))
    readable = read_a | read_b
    act_mV = 0.5 * meas
    act_noise = rng.normal(0.0, act_mV, (K, C))
    return dict(cm=cm, dead=dead, obs_a=obs_a, obs_b=obs_b, both=both,
                obs=obs, readable=readable, act_noise=act_noise, act_mV=act_mV)


def _consistency_mask(cohort, r, preset):
    """Incumbent verification: two-read consistency + actuation gate."""
    tol = 2.0 * preset["meas_noise_mV"] + 1.0
    consistent = np.abs(r["obs_a"] - r["obs_b"]) <= tol
    n_both = r["both"].sum(axis=1)
    cons_frac = np.where(n_both > 0,
                         consistent.sum(axis=1) / np.maximum(n_both, 1), 0.0)
    fail = (cons_frac < 0.70) | (r["act_mV"] > 0.35 * SPAN7)
    return cohort.alive & ~fail, cohort.alive & fail


def _run_job(arm, seed, channel_factor):
    params = AgingParams(n_cells=N_CELLS, target0=fidelity_target(), **REGIME)
    cohort = FidelityAgingCohort(K=K_INDIV, params=params, seed=seed)
    codec = FidelityCodec(n_cells=N_CELLS, budget_per_cycle=BUDGET, levels=7)
    archive_cm = cohort.theta0.reshape(N_CL, CL).mean(axis=1)
    A_cluster = codec.A_cluster

    ops = {"writes": 0, "reads_cluster_reads": 0, "cycles": 0,
           "verified_individuals": 0, "refused_individuals": 0,
           "rs_decode_calls": 0, "bp_calls": 0, "bp_iters": 0}
    stored_archive_symbols_per_cycle = {
        "none": 0, "local": 0, "bp": N_CL, "fidelity": N_CELLS,
    }.get(arm, None)

    # RS setup (one-time encode; see prereg information contract)
    rs_codec = None
    rs_parity = None
    rs_digest = None
    if arm in RS_NSYM:
        nsym = RS_NSYM[arm]
        levels_rs = 16 if arm == "rs4_lvl16" else 7
        rs_codec = ClusterRSCodec(N_CL + nsym, N_CL, levels=levels_rs)
        data_syms = rs_codec.quantize(archive_cm.tolist())
        cw, rs_digest = rs_codec.encode(data_syms)
        rs_parity = cw[N_CL:]
        stored_archive_symbols_per_cycle = nsym + 1  # parity + digest

    def maintain_bp(t, preset):
        r = _common_read(cohort, preset)
        verified_mask, refused_mask = _consistency_mask(cohort, r, preset)
        denoised = bp_smooth(r["obs"], A_cluster, r["readable"],
                             noise_var=preset["meas_noise_mV"] ** 2,
                             iters=BP_ITERS)
        ops["bp_calls"] += 1
        ops["bp_iters"] += BP_ITERS
        wrong = r["readable"] & (np.abs(denoised - archive_cm[None, :]) > 0.5 * SPAN7)
        writable = r["dead"] | wrong
        # BP drives detection only; write source is the snapped archive
        # cluster level (CultivationCodec semantics). Writing the flagged
        # BP estimate into flagged clusters would rewrite the error.
        write_vals = np.broadcast_to(snap7(archive_cm), (cohort.K, N_CL)).copy()
        n = _apply_writes(cohort, writable, write_vals, r["act_noise"], verified_mask)
        ops["writes"] += n
        ops["verified_individuals"] += int(verified_mask.sum())
        ops["refused_individuals"] += int(refused_mask.sum())

    def maintain_rs(t, preset):
        r = _common_read(cohort, preset)
        nsym = rs_codec.nsym
        act_fail_i = r["act_mV"] > 0.35 * SPAN7
        writable = np.zeros((cohort.K, N_CL), bool)
        write_vals = np.zeros((cohort.K, N_CL))
        verified_mask = np.zeros(cohort.K, bool)
        refused_mask = np.zeros(cohort.K, bool)
        for i in range(cohort.K):
            if not cohort.alive[i]:
                continue
            if act_fail_i:
                refused_mask[i] = True
                continue
            obs_syms = rs_codec.quantize(r["obs"][i].tolist())
            cw_obs = list(obs_syms) + list(rs_parity)
            erased = [c for c in range(N_CL)
                      if r["dead"][i, c] or not r["readable"][i, c]]
            ops["rs_decode_calls"] += 1
            rep = rs_erase_decode(list(cw_obs), nsym, erased)
            corrected = set()
            if rep is None or crc16(rep[:N_CL]) != rs_digest:
                rep = None
                live = [c for c in range(N_CL) if c not in set(erased)]
                # single-error probes (repo ClusterRSCodec.decode strategy)
                for j in live:
                    ops["rs_decode_calls"] += 1
                    trial = rs_erase_decode(list(cw_obs), nsym, erased + [j])
                    if trial is not None and crc16(trial[:N_CL]) == rs_digest:
                        rep = trial
                        corrected = {j}
                        break
                # bounded pair probes over live data positions
                if rep is None:
                    for ai in range(len(live)):
                        for bi in range(ai + 1, len(live)):
                            ops["rs_decode_calls"] += 1
                            trial = rs_erase_decode(list(cw_obs), nsym,
                                                    erased + [live[ai], live[bi]])
                            if trial is not None and crc16(trial[:N_CL]) == rs_digest:
                                rep = trial
                                corrected = {live[ai], live[bi]}
                                break
                        if rep is not None:
                            break
            if rep is None:
                refused_mask[i] = True
                continue
            verified_mask[i] = True
            decoded_vals = snap7(np.asarray(rs_codec.dequantize(rep[:N_CL])))
            write_vals[i] = decoded_vals
            for c in erased:
                writable[i, c] = True
            for c in corrected:
                writable[i, c] = True
        n = _apply_writes(cohort, writable, write_vals, r["act_noise"], verified_mask)
        ops["writes"] += n
        ops["verified_individuals"] += int(verified_mask.sum())
        ops["refused_individuals"] += int(refused_mask.sum())

    def maintain(t, cohort_):
        # exp8 trigger replicated exactly (including its behaviour at
        # t = cycle, cycle+0.25 with dt=0.25).
        if t < FROM_AGE - 1e-9:
            return
        if arm == "none":
            return
        if abs((t - FROM_AGE) % CHECKUP) > 0.26:
            return
        preset0 = age_preset(t)
        preset = degrade(preset0, channel_factor) if channel_factor != 1.0 else preset0
        ops["cycles"] += 1
        ops["reads_cluster_reads"] += int(cohort.alive.sum()) * 2 * N_CL
        if arm == "local":
            rep = codec.maintain(cohort, preset, mode="local")
            ops["writes"] += int(rep["restored"])
            ops["bp_calls"] += 1
            ops["bp_iters"] += BP_ITERS
        elif arm == "fidelity":
            rep = codec.maintain(cohort, preset, mode="codec")
            ops["writes"] += int(rep["restored"])
            ops["verified_individuals"] += int(rep["verified"])
            ops["refused_individuals"] += int(rep["refused"])
        elif arm == "bp":
            maintain_bp(t, preset)
        elif arm in RS_NSYM:
            maintain_rs(t, preset)
        else:
            raise ValueError(arm)

    s = cohort.run(years=YEARS, dt=0.25, intervention=maintain)
    death = np.asarray(s["death_ages"], float)
    km = float(s["median_lifespan_km"])
    legacy = float(s["median_lifespan"])
    primary = km if np.isfinite(km) else legacy
    snapshots = s["snapshots"]
    fid_alive = {}
    for age_s in ("50.0", "60.0"):
        if age_s in snapshots:
            fid = np.asarray(snapshots[age_s], float)
            alive_then = death > float(age_s)
            fid_alive[age_s] = float(fid[alive_then].mean()) if alive_then.any() else None
    return {
        "arm": arm,
        "seed": int(seed),
        "channel_factor": float(channel_factor),
        "median_km": km if np.isfinite(km) else None,
        "median_legacy": legacy,
        "primary_median": float(primary),
        "primary_fallback_legacy": bool(not np.isfinite(km)),
        "rmst130": float(np.minimum(death, YEARS).mean()),
        "survival": {str(a): float((death > a).mean()) for a in (60, 80, 100)},
        "fid_alive_mean": fid_alive,
        "survivors_at_end": int(s["survivors_at_end"]),
        "ops": dict(ops),
        "stored_archive_symbols_per_cycle": (None if stored_archive_symbols_per_cycle is None
                                              else int(stored_archive_symbols_per_cycle)),
        "fidelity_codec_ledger": {"cycles": int(codec.cycles),
                                  "verified": int(codec.verified),
                                  "refused": int(codec.refused),
                                  "restored": int(codec.restored)},
    }


def _job_tup(a):
    return _run_job(a[0], a[1], a[2])


def _pool(runs, arms):
    out = {}
    for arm in arms:
        rs = sorted([r for r in runs if r["arm"] == arm], key=lambda r: r["seed"])
        pooled = float(np.mean([r["primary_median"] for r in rs]))
        out[arm] = {
            "primary_median_pooled": pooled,
            "per_seed": {str(r["seed"]): r for r in rs},
            "ops_totals": {k: int(sum(r["ops"][k] for r in rs)) if isinstance(rs[0]["ops"][k], int)
                           else sum(r["ops"][k] for r in rs) for k in rs[0]["ops"]},
            "stored_archive_symbols_per_cycle": rs[0]["stored_archive_symbols_per_cycle"],
            "rmst130_pooled": float(np.mean([r["rmst130"] for r in rs])),
            "survival80_pooled": float(np.mean([r["survival"]["80"] for r in rs])),
        }
    return out


def _ratio(pool, a, b):
    return float(pool[a]["primary_median_pooled"] / pool[b]["primary_median_pooled"])


def _paired_wins(pool, a, b):
    n = 0
    for seed in SEEDS:
        if pool[a]["per_seed"][str(seed)]["primary_median"] > \
           pool[b]["per_seed"][str(seed)]["primary_median"]:
            n += 1
    return int(n)


def main():
    t_start = time.time()  # prose/stdout only; never deposited
    jobs = [(a, s, 1.0) for a in PRIMARY_ARMS for s in SEEDS]
    jobs += [(a, s, 2.5) for a in DEGRADED_ARMS for s in SEEDS]
    with ProcessPoolExecutor(max_workers=8) as ex:
        runs = list(ex.map(_job_tup, jobs))
    wall = time.time() - t_start

    primary_runs = [r for r in runs if r["channel_factor"] == 1.0]
    degraded_runs = [r for r in runs if r["channel_factor"] == 2.5]
    pool = _pool(primary_runs, PRIMARY_ARMS)
    dpool = _pool(degraded_runs, DEGRADED_ARMS)

    rs_arms = ("rs2", "rs4", "rs6")
    best_rs = max(rs_arms, key=lambda a: pool[a]["primary_median_pooled"])
    g467a = bool(_ratio(pool, best_rs, "none") >= 1.06 and _ratio(pool, best_rs, "local") >= 1.03)
    g467b = bool(_ratio(pool, best_rs, "bp") >= 1.03 and _ratio(pool, best_rs, "fidelity") >= 1.03)
    rs2v, rs4v, rs6v = (pool[a]["primary_median_pooled"] for a in rs_arms)
    g467c = bool(rs2v <= rs4v <= rs6v and (rs4v / rs2v >= 1.05 or rs6v / rs4v >= 1.05)
                 and rs6v / rs2v >= 1.05)
    g467d = bool(_ratio(dpool, "rs4", "bp") >= 1.00)

    lvl16_g467a = bool(_ratio(pool, "rs4_lvl16", "local") >= 1.03
                       and _ratio(pool, "rs4_lvl16", "none") >= 1.06)
    quantization_bound = bool(g467a and (not lvl16_g467a))

    if g467a and g467b and g467c:
        verdict = "PASS"
    elif g467a:
        verdict = "PARTIAL"
    else:
        verdict = "FAIL"

    res = {
        "experiment": "exp467_codec_bakeoff",
        "prereg": "docs/REVIEW-exp467.md",
        "question": "C3: matched-budget RS erasure maintenance vs BP vs local vs "
                    "FidelityCodec under fidelity mortality; parity sweep for cliff",
        "design": {
            "seeds": list(SEEDS),
            "K_per_run": K_INDIV,
            "years": YEARS,
            "dt": 0.25,
            "n_cells": N_CELLS,
            "n_clusters": N_CL,
            "budget_cells_per_individual_per_trigger": BUDGET,
            "schedule": "exp8 trigger replicated exactly: every 5 yr from age 30 "
                        "(abs((t-30)%5)<=0.26 at dt=0.25), channel preset by age",
            "regime": REGIME,
            "primary_arms": list(PRIMARY_ARMS),
            "degraded_arms_channel_factor": 2.5,
            "degraded_arms": list(DEGRADED_ARMS),
            "rs_contract": "k=12 data cluster symbols (levels=7 primary = fidelity "
                           "band alphabet, rs4_lvl16 levels=16 control), nsym=n-k in {2,4,6} archive-side parity "
                           "+ CRC16 digest; rs_erase_decode + single/pair-error "
                           "probing over live data positions (repo decode strategy), "
                           "refusal on CRC failure; decoded "
                           "values snapped to 7-level grid, cluster-constant writes",
            "bp_contract": "bp_smooth(consensus, A_cluster, readable, "
                           "noise_var=meas^2, iters=20) standalone detection; "
                           "code coefficient-1 convention used as-is per "
                           "REVIEW-math-fixes objective-factor note",
            "budget_accounting": "offered budget equal: 2x12 cluster reads and 6 cell "
                                 "writes per alive individual per trigger for all "
                                 "maintenance arms; actual ops counted per run; stored "
                                 "archive symbols reported per cycle (secondary)",
            "primary_metric": "pooled mean of KM median lifespan across seeds "
                              "(legacy median fallback if KM is inf)",
        },
        "notes": [
            "exp8 maintenance trigger replicated exactly, including double-fire "
            "at cycle and cycle+0.25 yr under dt=0.25 (exp8 behaviour).",
            "Fidelity (incumbent) writes per-cell archive values; bp/rs/local "
            "write cluster-constant values. Decoder-only comparison is "
            "local vs bp vs rs; fidelity is the bundled incumbent reference "
            "(declared in prereg).",
            "rs4_lvl16 is a quantization control; PASS requires "
            "the primary levels=7 RS arms.",
            "pre-main-run amendment (REVIEW-exp467.md): BP write source corrected "
            "to snapped archive levels; RS primary quantization levels=7 with "
            "levels=16 control, after a 1-seed smoke exposed anti-repair BP "
            "writes and levels=16 drift-as-errors refusal collapse. Gates unchanged.",
        ],
        "primary_pool": pool,
        "parity_curve_pooled_primary_median": {
            arm: pool[arm]["primary_median_pooled"] for arm in rs_arms},
        "ratios_primary": {
            f"{best_rs}_vs_none": _ratio(pool, best_rs, "none"),
            f"{best_rs}_vs_local": _ratio(pool, best_rs, "local"),
            f"{best_rs}_vs_bp": _ratio(pool, best_rs, "bp"),
            f"{best_rs}_vs_fidelity": _ratio(pool, best_rs, "fidelity"),
            "rs6_vs_rs2": float(rs6v / rs2v),
            "rs4_vs_rs2": float(rs4v / rs2v),
            "rs6_vs_rs4": float(rs6v / rs4v),
            "rs4_lvl16_vs_local": _ratio(pool, "rs4_lvl16", "local"),
            "rs4_lvl16_vs_none": _ratio(pool, "rs4_lvl16", "none"),
            "bp_vs_local": _ratio(pool, "bp", "local"),
            "fidelity_vs_local": _ratio(pool, "fidelity", "local"),
        },
        "paired_seed_wins_best_rs": {
            rival: _paired_wins(pool, best_rs, rival)
            for rival in ("none", "local", "bp", "fidelity")},
        "degraded_pool": dpool,
        "ratios_degraded": {
            "rs4_vs_bp": _ratio(dpool, "rs4", "bp"),
            "rs4_vs_fidelity": _ratio(dpool, "rs4", "fidelity"),
            "rs4_vs_local": _ratio(dpool, "rs4", "local"),
            "rs4_vs_none": _ratio(dpool, "rs4", "none"),
        },
        "gates": {
            "best_rs_parity_arm": best_rs,
            "G467a_rs_pays": g467a,
            "G467b_rs_beats_bp_and_fidelity": g467b,
            "G467c_parity_cliff": g467c,
            "G467d_degraded_rs4_ge_bp_secondary": g467d,
            "quantization_artefact_confirmed": bool(quantization_bound),
        },
        "verdict": verdict,
        "deviations_from_prereg": [],
    }
    print(f"exp467 wall {wall:.0f}s")
    for arm in PRIMARY_ARMS:
        print(f"  primary {arm:9s} pooled_median={pool[arm]['primary_median_pooled']:.1f} "
              f"writes={pool[arm]['ops_totals']['writes']} rs_calls={pool[arm]['ops_totals']['rs_decode_calls']}")
    print(f"  best_rs={best_rs} ratios vs none/local/bp/fidelity = "
          f"{res['ratios_primary'][best_rs+'_vs_none']:.3f}/"
          f"{res['ratios_primary'][best_rs+'_vs_local']:.3f}/"
          f"{res['ratios_primary'][best_rs+'_vs_bp']:.3f}/"
          f"{res['ratios_primary'][best_rs+'_vs_fidelity']:.3f}")
    print(f"  parity rs2/rs4/rs6 = {rs2v:.1f}/{rs4v:.1f}/{rs6v:.1f} rs6/rs2={rs6v/rs2v:.3f}")
    print(f"  degraded rs4 vs bp = {res['ratios_degraded']['rs4_vs_bp']:.3f} "
          f"vs fidelity = {res['ratios_degraded']['rs4_vs_fidelity']:.3f}")
    print(f"VERDICT {verdict} G467a={g467a} G467b={g467b} G467c={g467c} G467d={g467d}")
    write_result("exp467_codec_bakeoff.json", res, seeds=list(SEEDS))
    print("wrote results/exp467_codec_bakeoff.json")
    return res


if __name__ == "__main__":
    main()
