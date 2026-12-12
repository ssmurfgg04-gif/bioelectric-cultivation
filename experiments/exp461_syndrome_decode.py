"""exp461 — Round 7, C1/GU-B: senescence as syndrome.

Pre-registered in docs/ROUND7_PREREG.md (written before this ran).
Primary: does binary RS-frontier failure (2e+s > n-k, n=12 clusters;
s = senesced-majority clusters = erasures, e = live clusters whose
quantized cluster-mean V != archived quantized cluster mean = errors)
predict death within 15 yr better than senesced fraction and
(-fidelity), AUC, pooled across seeds per (k, snapshot age) cell at
RS levels=16? PASS iff AUC exceeds BOTH baselines by >=0.05 in a
majority of non-degenerate cells.

Secondary: continuous frontier excess; levels=8; true-codec arm on an
RS-engineered target (exp6 method) using rs_erase_decode + CRC at k=8;
S3 broadcast-vs-stasis arm via SemanticsCohort (latch="none").

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp461_syndrome_decode
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import spearmanr

from cultivation.bioelectric.aging import AgingParams
from cultivation.bioelectric.fidelity import FidelityAgingCohort
from cultivation.bioelectric.senescence_semantics import SemanticsCohort
from cultivation.coding.reed_solomon import ClusterRSCodec, rs_erase_decode, crc16
from experiments.exp8_fidelity import REGIME, fidelity_target

N_CELLS = 60
N_CL = 12
CL = N_CELLS // N_CL
K_INDIV = 300
YEARS = 130.0
SNAP_AGES = [40.0, 50.0, 60.0, 70.0]
HORIZON = 15.0
KS = [6, 8, 10]
SEEDS = [1100, 1101, 1102, 1103, 1104]          # prereg; fallback [1100,1101,1102]
LEVELS_PRIMARY = 16
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def auc(scores, y):
    """Mann-Whitney AUC with tie-averaged ranks. NaN if a class absent."""
    s = np.asarray(scores, float); y = np.asarray(y, bool)
    npos = int(y.sum()); nneg = int((~y).sum())
    if npos == 0 or nneg == 0:
        return float("nan")
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s), float)
    ranks[order] = np.arange(1, len(s) + 1)
    # average ranks within ties
    ss = s[order]
    i = 0
    r_sorted = ranks[order]
    while i < len(s):
        j = i
        while j + 1 < len(s) and ss[j + 1] == ss[i]:
            j += 1
        if j > i:
            r_sorted[i:j + 1] = r_sorted[i:j + 1].mean()
        i = j + 1
    ranks[order] = r_sorted
    return float((ranks[y].sum() - npos * (npos + 1) / 2.0) / (npos * nneg))


def _archive_cluster_means(theta0):
    return np.asarray(theta0, float).reshape(N_CL, CL).mean(axis=1)


def _snapshot_rec(cohort):
    sen = cohort.senesced
    return {
        "alive": cohort.alive.tolist(),
        "sen_frac": sen.mean(axis=1).tolist(),
        "fid": cohort.global_fidelity().tolist(),
        "cl_sen": sen.reshape(cohort.K, N_CL, CL).mean(axis=2).tolist(),
        "cl_meanV": cohort.V.reshape(cohort.K, N_CL, CL).mean(axis=2).tolist(),
    }


def _run_cohort(arm, seed):
    t0 = time.time()
    records = {}   # age -> snapshot rec
    state = {"next": 0}

    def probe(t, cohort):
        while state["next"] < len(SNAP_AGES) and t >= SNAP_AGES[state["next"]] - 1e-9:
            records[SNAP_AGES[state["next"]]] = _snapshot_rec(cohort)
            state["next"] += 1

    digest = None
    codec_true = None
    if arm == "engineered":
        codec_true = ClusterRSCodec(N_CL, 8, levels=16)
        natural = fidelity_target(N_CELLS)
        means = natural.reshape(N_CL, CL).mean(axis=1).tolist()
        syms = codec_true.quantize(means)
        cw, digest = codec_true.encode(syms[:8])
        theta0 = np.repeat(np.array(codec_true.dequantize(cw)), CL)
        params = AgingParams(n_cells=N_CELLS, target0=theta0, **REGIME)
    else:
        theta0 = fidelity_target(N_CELLS)
        params = AgingParams(n_cells=N_CELLS, target0=theta0, **REGIME)

    if arm in ("s3_stasis", "s3_bcast"):
        sem = "broadcast" if arm == "s3_bcast" else "stasis"
        cohort = SemanticsCohort(K=K_INDIV, params=params, seed=seed,
                                 death_semantics=sem, latch="none",
                                 snapshot_ages=tuple(SNAP_AGES))
    else:
        cohort = FidelityAgingCohort(K=K_INDIV, params=params, seed=seed,
                                     snapshot_ages=tuple(SNAP_AGES))
    cohort.run(years=YEARS, dt=0.25, intervention=probe)
    out = {"arm": arm, "seed": seed, "death_age": cohort.death_age.tolist(),
           "theta0": np.asarray(cohort.theta0, float).tolist(),
           "snapshots": {str(a): records[a] for a in sorted(records)},
           "runtime_s": time.time() - t0}
    if arm == "engineered":
        # true erasure decode per individual per snapshot (rs_erase_decode + CRC;
        # no error-probing search -- declared in prereg/review)
        dec = {}
        for age_s, rec in records.items():
            cl_sen = np.asarray(rec["cl_sen"]); cl_mv = np.asarray(rec["cl_meanV"])
            ok = np.zeros(len(cl_mv), bool)
            for i in range(len(cl_mv)):
                obs = codec_true.quantize(cl_mv[i].tolist())
                dead = [j for j in range(N_CL) if cl_sen[i, j] > 0.5]
                rep = rs_erase_decode(list(obs), codec_true.nsym, dead)
                ok[i] = rep is not None and crc16(rep[:codec_true.k]) == digest
            dec[str(age_s)] = ok.tolist()
        out["true_decode_ok"] = dec
    return out


def _cell_rows(run, levels):
    """Yield per-(age) arrays (alive only) with s, e, outcome, baselines."""
    death = np.asarray(run["death_age"], float)
    arch_means = _archive_cluster_means(run["theta0"])
    codec = ClusterRSCodec(N_CL, 8, levels=levels)  # quantize is k-independent
    arch_syms = np.array(codec.quantize(arch_means.tolist()))
    rows = {}
    for age_s, rec in run["snapshots"].items():
        age = float(age_s)
        alive = np.asarray(rec["alive"], bool)
        cl_sen = np.asarray(rec["cl_sen"]); cl_mv = np.asarray(rec["cl_meanV"])
        era = cl_sen > 0.5
        s_cnt = era.sum(axis=1)
        # quantized observed symbols (K,12)
        obs_syms = np.array([codec.quantize(row.tolist()) for row in cl_mv])
        e_cnt = ((obs_syms != arch_syms[None, :]) & (~era)).sum(axis=1)
        rem = np.where(np.isinf(death), YEARS, death) - age
        y = (death > age) & (death <= age + HORIZON)
        rows[age] = {"alive": alive, "s": s_cnt, "e": e_cnt,
                     "sen_frac": np.asarray(rec["sen_frac"]),
                     "fid": np.asarray(rec["fid"]), "y": y, "rem": rem,
                     "era_fail_rate": None}
    return rows


def _auc_cells(runs, levels, ks):
    """Pooled AUCs per (k, age). Returns dict keyed 'k@{age}'."""
    pooled = {}
    for run in runs:
        rows = _cell_rows(run, levels)
        for age, r in rows.items():
            m = r["alive"]
            if m.sum() == 0:
                continue
            key = age
            d = pooled.setdefault(key, {"y": [], "sen": [], "fid": [], "s": [], "e": []})
            d["y"].append(r["y"][m]); d["sen"].append(r["sen_frac"][m])
            d["fid"].append(r["fid"][m]); d["s"].append(r["s"][m]); d["e"].append(r["e"][m])
    cells = {}
    for age, d in pooled.items():
        y = np.concatenate(d["y"]); sen = np.concatenate(d["sen"])
        fid = np.concatenate(d["fid"]); s = np.concatenate(d["s"]); e = np.concatenate(d["e"])
        rec = {"n": int(len(y)), "outcome_prev": float(y.mean()),
               "auc_sen": auc(sen, y), "auc_negfid": auc(-fid, y)}
        for k in ks:
            fail = (2 * e + s > N_CL - k).astype(float)
            excess = (2 * e + s - (N_CL - k)).astype(float)
            rec[f"auc_fail_k{k}"] = auc(fail, y)
            rec[f"auc_excess_k{k}"] = auc(excess, y)
            rec[f"fail_rate_k{k}"] = float(fail.mean())
        cells[str(age)] = rec
    return cells


def _job_tup(a):
    return _run_cohort(a[0], a[1])


def main():
    t_start = time.time()
    jobs = ([("base", s) for s in SEEDS] + [("engineered", s) for s in SEEDS]
            + [("s3_stasis", s) for s in SEEDS] + [("s3_bcast", s) for s in SEEDS])
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        runs = list(ex.map(_job_tup, jobs))
    wall = time.time() - t_start
    by_arm = {}
    for r in runs:
        by_arm.setdefault(r["arm"], []).append(r)

    # ---- PRIMARY cells (levels=16, base arm), pooled across seeds
    cells16 = _auc_cells(by_arm["base"], LEVELS_PRIMARY, KS)
    cells8 = _auc_cells(by_arm["base"], 8, KS)
    cell_verdicts = []
    for age_s, rec in cells16.items():
        for k in KS:
            fr = rec[f"fail_rate_k{k}"]; pv = rec["outcome_prev"]
            degen = not (0.02 <= fr <= 0.98 and 0.05 <= pv <= 0.95)
            d_sen = rec[f"auc_fail_k{k}"] - rec["auc_sen"]
            d_fid = rec[f"auc_fail_k{k}"] - rec["auc_negfid"]
            cell_verdicts.append({
                "k": k, "age": float(age_s), "degenerate": bool(degen),
                "auc_fail": rec[f"auc_fail_k{k}"], "auc_sen": rec["auc_sen"],
                "auc_negfid": rec["auc_negfid"], "d_vs_sen": float(d_sen),
                "d_vs_negfid": float(d_fid), "fail_rate": fr,
                "cell_pass": bool((not degen) and d_sen >= 0.05 and d_fid >= 0.05)})
    nondeg = [c for c in cell_verdicts if not c["degenerate"]]
    n_pass = sum(c["cell_pass"] for c in nondeg)
    primary_pass = bool(nondeg) and (n_pass > len(nondeg) / 2.0)
    med_d_sen = float(np.median([c["d_vs_sen"] for c in nondeg])) if nondeg else float("nan")
    med_d_fid = float(np.median([c["d_vs_negfid"] for c in nondeg])) if nondeg else float("nan")

    # ---- Spearman secondary (k=8): decode success vs remaining life, pooled
    spear = {}
    for age in SNAP_AGES:
        succ, rem_all, fid_all = [], [], []
        for run in by_arm["base"]:
            rows = _cell_rows(run, LEVELS_PRIMARY)
            r = rows[age]; m = r["alive"]
            fail8 = (2 * r["e"] + r["s"] > N_CL - 8)
            succ.append((~fail8)[m].astype(float)); rem_all.append(r["rem"][m]); fid_all.append(r["fid"][m])
        succ = np.concatenate(succ); rem_all = np.concatenate(rem_all); fid_all = np.concatenate(fid_all)
        spear[str(age)] = {
            "rho_decode_success": float(spearmanr(succ, rem_all).statistic) if len(succ) > 2 else None,
            "rho_fidelity": float(spearmanr(fid_all, rem_all).statistic) if len(succ) > 2 else None,
            "n": int(len(succ))}

    # ---- True-codec engineered arm (k=8): AUC of decode failure
    eng_cells = {}
    for age in SNAP_AGES:
        y_all, fail_all, sen_all, fid_all = [], [], [], []
        for run in by_arm["engineered"]:
            rec = run["snapshots"][str(age)]
            death = np.asarray(run["death_age"], float)
            alive = np.asarray(rec["alive"], bool)
            ok = np.asarray(run["true_decode_ok"][str(age)], bool)
            y = (death > age) & (death <= age + HORIZON)
            y_all.append(y[alive]); fail_all.append((~ok)[alive].astype(float))
            sen_all.append(np.asarray(rec["sen_frac"])[alive]); fid_all.append(np.asarray(rec["fid"])[alive])
        y = np.concatenate(y_all)
        eng_cells[str(age)] = {"n": int(len(y)), "outcome_prev": float(y.mean()),
                               "auc_decodefail": auc(np.concatenate(fail_all), y),
                               "auc_sen": auc(np.concatenate(sen_all), y),
                               "auc_negfid": auc(-np.concatenate(fid_all), y),
                               "fail_rate": float(np.concatenate(fail_all).mean())}

    # ---- S3 arm (k=8, levels=16): s at first failure + AUCs
    def s_at_first_failure(arm_runs):
        s_vals, e_vals, never = [], [], 0
        tot = 0
        for run in arm_runs:
            rows = _cell_rows(run, LEVELS_PRIMARY)
            K = len(run["death_age"])
            first_s = np.full(K, np.nan); first_e = np.full(K, np.nan)
            for age in SNAP_AGES:
                r = rows[age]
                fail = (2 * r["e"] + r["s"] > N_CL - 8) & r["alive"] & np.isnan(first_s)
                first_s[fail] = r["s"][fail]; first_e[fail] = r["e"][fail]
            tot += K
            s_vals.append(first_s); e_vals.append(first_e)
        s_vals = np.concatenate(s_vals); e_vals = np.concatenate(e_vals)
        got = np.isfinite(s_vals)
        never = int((~got).sum())
        return {"n": int(tot), "n_failed_by_snapshot_end": int(got.sum()),
                "n_never_failed": never,
                "median_s_at_first_failure": float(np.median(s_vals[got])) if got.any() else None,
                "mean_s_at_first_failure": float(np.mean(s_vals[got])) if got.any() else None,
                "median_e_at_first_failure": float(np.median(e_vals[got])) if got.any() else None,
                "mean_e_at_first_failure": float(np.mean(e_vals[got])) if got.any() else None}

    s3_stasis = s_at_first_failure(by_arm["s3_stasis"])
    s3_bcast = s_at_first_failure(by_arm["s3_bcast"])
    s3_cells_stasis = _auc_cells(by_arm["s3_stasis"], LEVELS_PRIMARY, [8])
    s3_cells_bcast = _auc_cells(by_arm["s3_bcast"], LEVELS_PRIMARY, [8])
    ratio = None
    if s3_stasis["median_s_at_first_failure"] and s3_bcast["median_s_at_first_failure"] is not None:
        ratio = s3_bcast["median_s_at_first_failure"] / s3_stasis["median_s_at_first_failure"]
    s3_supported = bool(ratio is not None and ratio <= 0.65
                        and (s3_bcast["mean_e_at_first_failure"] or 0) > (s3_stasis["mean_e_at_first_failure"] or 0))

    res = {
        "experiment": "exp461_syndrome_decode", "prereg": "docs/ROUND7_PREREG.md",
        "design": {"seeds": SEEDS, "K": K_INDIV, "years": YEARS, "dt": 0.25,
                   "snapshot_ages": SNAP_AGES, "horizon_yr": HORIZON,
                   "n_clusters": N_CL, "ks": KS, "levels_primary": LEVELS_PRIMARY,
                   "regime": REGIME, "arms": ["base", "engineered", "s3_stasis", "s3_bcast"],
                   "runtime_wall_s": wall,
                   "per_job_runtime_s": {f"{r['arm']}/{r['seed']}": round(r["runtime_s"], 1) for r in runs}},
        "deviations_from_prereg": [],
        "primary_cells_levels16": cells16,
        "primary_cell_verdicts": cell_verdicts,
        "primary": {"n_nondegenerate_cells": len(nondeg), "n_cell_pass": int(n_pass),
                    "median_delta_vs_sen": med_d_sen, "median_delta_vs_negfid": med_d_fid,
                    "PASS": primary_pass},
        "secondary_levels8_cells": cells8,
        "secondary_spearman_k8": spear,
        "secondary_true_codec_engineered_k8": eng_cells,
        "secondary_s3": {"stasis": s3_stasis, "broadcast": s3_bcast,
                         "median_s_ratio_bcast_over_stasis": ratio,
                         "halves_burden_supported": s3_supported,
                         "cells_stasis_k8": s3_cells_stasis, "cells_bcast_k8": s3_cells_bcast},
        "verdict": "PASS" if primary_pass else "FAIL",
    }
    print(f"exp461 wall {wall:.0f}s")
    for c in cell_verdicts:
        print(f"  k={c['k']} age={c['age']:.0f} {'DEGEN' if c['degenerate'] else ('PASS' if c['cell_pass'] else 'fail')}"
              f" AUCfail={c['auc_fail']:.3f} AUCsen={c['auc_sen']:.3f} AUCfid={c['auc_negfid']:.3f}"
              f" d_sen={c['d_vs_sen']:+.3f} d_fid={c['d_vs_negfid']:+.3f} failrate={c['fail_rate']:.3f}")
    print(f"PRIMARY cells pass {n_pass}/{len(nondeg)} median d_sen={med_d_sen:+.3f} d_fid={med_d_fid:+.3f} -> {'PASS' if primary_pass else 'FAIL'}")
    print(f"S3 median_s ratio bcast/stasis = {ratio} supported(<=0.65 & e up)={s3_supported}")
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "exp461_syndrome_decode.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("wrote results/exp461_syndrome_decode.json")
    return res


if __name__ == "__main__":
    main()
