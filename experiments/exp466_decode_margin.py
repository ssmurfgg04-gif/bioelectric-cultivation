"""exp466 — GU-B rescue attempt: continuous decode margin vs binary frontier.

Pre-registered in docs/REVIEW-exp466.md (written before this ran).
Reuses exp461's harness by import (base arm, same seeds/design); primary
margin m=(n-k)-(2e+s) at k=8, levels=16. Gate: RESCUED iff AUC(-m) >=
AUC(-fidelity)+0.03 (paired, same individuals) in a majority of
non-degenerate snapshot-age cells (40/50/60/70); else DEAD (park GU-B).

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp466_decode_margin
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import pearsonr, spearmanr

from experiments._common import write_result
from experiments.exp461_syndrome_decode import (
    HORIZON, N_CL, SEEDS, SNAP_AGES, YEARS, _cell_rows, _run_cohort, auc,
)

K_CANON = 8
LEVELS = 16
V_MIN, V_MAX = -70.0, -10.0


def _job(seed):
    return _run_cohort("base", seed)


def _sym_idx(values, levels):
    span = V_MAX - V_MIN
    return np.clip(np.round((np.asarray(values, float) - V_MIN) / span
                            * (levels - 1)), 0, levels - 1).astype(int)


def _per_age(run, age):
    """Per-individual margin-family arrays at one snapshot age (all K)."""
    death = np.asarray(run["death_age"], float)
    rec = run["snapshots"][str(age)]
    alive = np.asarray(rec["alive"], bool)
    cl_sen = np.asarray(rec["cl_sen"], float)
    cl_mv = np.asarray(rec["cl_meanV"], float)
    arch_means = np.asarray(run["theta0"], float).reshape(N_CL, -1).mean(axis=1)
    era = cl_sen > 0.5
    obs_idx = np.array([_sym_idx(row, LEVELS) for row in cl_mv])
    arch_idx = _sym_idx(arch_means, LEVELS)
    err = (obs_idx != arch_idx[None, :]) & (~era)
    cost = era.astype(int) + 2 * err.astype(int)
    s = era.sum(axis=1)
    e = err.sum(axis=1)
    B = cost.sum(axis=1)
    live_dist_sym = np.where(~era, np.abs(obs_idx - arch_idx[None, :]), 0).sum(axis=1)
    live_dist_volt = np.where(~era, np.abs(cl_mv - arch_means[None, :]), 0).sum(axis=1)
    y = (death > age) & (death <= age + HORIZON)
    rem = np.where(np.isinf(death), YEARS, death) - age
    return {
        "alive": alive, "y": y, "rem": rem,
        "fid": np.asarray(rec["fid"], float),
        "sen_frac": np.asarray(rec["sen_frac"], float),
        "s": s, "e": e, "B": B,
        "m": (N_CL - K_CANON) - B,
        "mean_u": (N_CL - B) / N_CL,
        "min_u": 1 - cost.max(axis=1),
        "B_sym": s + 2 * live_dist_sym,
        "B_volt": s + 2 * live_dist_volt / (60.0 / (LEVELS - 1)),
    }


def _ols_slope_and_fit_end(values_by_age, ages):
    """values_by_age (N,T); returns slope (N,), fitted value at last age."""
    ages = np.asarray(ages, float)
    ctr = ages - ages.mean()
    denom = float((ctr ** 2).sum())
    slope = values_by_age @ (ctr / denom)
    fit_end = values_by_age.mean(axis=1) + slope * (ages[-1] - ages.mean())
    return slope, fit_end


def main():
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        runs = list(ex.map(_job, SEEDS))

    # ---- sanity: B == 2e+s (exp461 counts) and k/means AUC invariance
    max_B_diff = 0
    for run in runs:
        rows16 = _cell_rows(run, LEVELS)
        for age in SNAP_AGES:
            d = _per_age(run, age)
            max_B_diff = max(max_B_diff, int(np.abs(d["B"] - (2 * rows16[age]["e"] + rows16[age]["s"])).max()))

    # ---- cross-sectional pooled cells (primary) + secondaries
    cells, spear_rem, corr_by_age = {}, {}, {}
    for age in SNAP_AGES:
        pool = {k: [] for k in ("y", "fid", "sen_frac", "m", "mean_u", "min_u",
                                "B_sym", "B_volt", "rem")}
        for run in runs:
            d = _per_age(run, age)
            mk = d["alive"]
            for k in pool:
                pool[k].append(d[k][mk])
        P = {k: np.concatenate(v) for k, v in pool.items()}
        y, prev = P["y"], float(P["y"].mean())
        m = P["m"]
        rec = {
            "n_alive": int(len(y)), "outcome_prev": prev,
            "auc_margin": auc(-m, y), "auc_mean_u": auc(-P["mean_u"], y),
            "auc_min_u": auc(-P["min_u"], y),
            "auc_margin_k6": auc(-(m + (K_CANON - 6)), y),
            "auc_margin_k10": auc(-(m + (K_CANON - 10)), y),
            "auc_excess_recheck": auc((N_CL - K_CANON) - m, y),
            "auc_negfid": auc(-P["fid"], y), "auc_sen": auc(P["sen_frac"], y),
            "auc_Bsym_exploratory": auc(P["B_sym"], y),
            "auc_Bvolt_exploratory": auc(P["B_volt"], y),
            "mean_margin": float(m.mean()), "mean_B": float((N_CL - K_CANON - m).mean()),
            "mean_fid": float(P["fid"].mean()),
            "corr_margin_fid_pearson": float(pearsonr(m, P["fid"]).statistic),
            "corr_margin_fid_spearman": float(spearmanr(m, P["fid"]).statistic),
        }
        # levels=8 margin (exploratory secondary), pooled
        ms8, ys8 = [], []
        for run in runs:
            r8 = _cell_rows(run, 8)[age]
            mk = r8["alive"]
            ms8.append(((N_CL - K_CANON) - (2 * r8["e"] + r8["s"]))[mk])
            ys8.append(r8["y"][mk])
        rec["auc_margin_levels8_exploratory"] = auc(-np.concatenate(ms8), np.concatenate(ys8))
        rec["delta_margin_vs_negfid"] = rec["auc_margin"] - rec["auc_negfid"]
        rec["nondegenerate"] = bool(len(y) >= 100 and 0.05 <= prev <= 0.95 and np.var(m) > 0)
        rec["cell_pass"] = bool(rec["nondegenerate"] and rec["delta_margin_vs_negfid"] >= 0.03)
        cells[str(age)] = rec
        spear_rem[str(age)] = {
            "rho_margin_remaining": float(spearmanr(m, P["rem"]).statistic),
            "rho_fidelity_remaining": float(spearmanr(P["fid"], P["rem"]).statistic),
            "n": int(len(y)),
        }
        corr_by_age[str(age)] = {
            "pearson_margin_fid": rec["corr_margin_fid_pearson"],
            "spearman_margin_fid": rec["corr_margin_fid_spearman"],
            "mean_margin": rec["mean_margin"], "mean_fid": rec["mean_fid"],
        }

    nondeg = [c for c in cells.values() if c["nondegenerate"]]
    n_pass = int(sum(c["cell_pass"] for c in nondeg))
    rescued = bool(nondeg) and (n_pass > len(nondeg) / 2.0)

    # ---- per-seed paired deltas (robustness, not gate)
    seed_deltas = {}
    for run in runs:
        sd = {}
        for age in SNAP_AGES:
            d = _per_age(run, age)
            mk = d["alive"]
            if mk.sum() >= 50 and 0.05 <= d["y"][mk].mean() <= 0.95:
                sd[str(age)] = float(auc(-d["m"][mk], d["y"][mk]) - auc(-d["fid"][mk], d["y"][mk]))
        seed_deltas[str(run["seed"])] = sd
    all_sd = [v for sd in seed_deltas.values() for v in sd.values()]

    # ---- landmark slope / time-to-frontier (supporting diagnostics)
    # Stack per-individual trajectories (run-major order preserved).
    traj_m, traj_fid, alive_traj, death_all = [], [], [], []
    for run in runs:
        per = [_per_age(run, a) for a in SNAP_AGES]
        traj_m.append(np.stack([d["m"] for d in per], axis=1).astype(float))
        traj_fid.append(np.stack([d["fid"] for d in per], axis=1).astype(float))
        alive_traj.append(np.stack([d["alive"] for d in per], axis=1))
        death_all.append(np.asarray(run["death_age"], float))
    traj_m = np.concatenate(traj_m); traj_fid = np.concatenate(traj_fid)
    alive_traj = np.concatenate(alive_traj); death_all = np.concatenate(death_all)

    landmarks = {}
    for A in (50.0, 60.0, 70.0):
        ia = SNAP_AGES.index(A)
        ages_up = SNAP_AGES[: ia + 1]
        mk = alive_traj[:, ia]
        slope_m, fit_end_m = _ols_slope_and_fit_end(traj_m[:, : ia + 1], ages_up)
        slope_f, _ = _ols_slope_and_fit_end(traj_fid[:, : ia + 1], ages_up)
        slope_mk = slope_m[mk]
        with np.errstate(divide="ignore", invalid="ignore"):
            t_cross = np.asarray(ages_up, float).mean() - traj_m[mk][:, : ia + 1].mean(axis=1) / slope_mk
        t_front = np.where(slope_mk < -1e-12, t_cross, 999.0)
        y = (death_all[mk] > A) & (death_all[mk] <= A + HORIZON)
        fidA = traj_fid[mk, ia]
        senA = []
        for run in runs:
            senA.append(np.asarray(run["snapshots"][str(A)]["sen_frac"], float))
        senA = np.concatenate(senA)[mk]
        landmarks[str(A)] = {
            "n_alive": int(mk.sum()), "outcome_prev": float(y.mean()),
            "auc_neg_slope_margin": auc(-slope_m[mk], y),
            "auc_neg_ttf": auc(-t_front, y),
            "auc_negfid": auc(-fidA, y),
            "auc_sen": auc(senA, y),
            "auc_neg_slope_fid": auc(-slope_f[mk], y),
            "frac_slope_nonneg": float((slope_m[mk] >= 0).mean()),
            "frac_margin_already_below_frontier_at_landmark": float((fit_end_m[mk] < 0).mean()),
        }

    # ---- trajectory shapes
    slope_m_full, _ = _ols_slope_and_fit_end(traj_m, SNAP_AGES)
    slope_f_full, _ = _ols_slope_and_fit_end(traj_fid, SNAP_AGES)
    mk70 = alive_traj[:, -1]
    ss_slope = {
        "spearman_slope_margin_vs_slope_fid_alive70": float(spearmanr(slope_m_full[mk70], slope_f_full[mk70]).statistic),
        "pearson_slope_margin_vs_slope_fid_alive70": float(pearsonr(slope_m_full[mk70], slope_f_full[mk70]).statistic),
        "n_alive70": int(mk70.sum()),
        "mean_slope_margin_per_yr": float(slope_m_full[mk70].mean()),
        "mean_slope_fid_per_yr": float(slope_f_full[mk70].mean()),
    }
    # pooled descriptive decay (all alive points, repeated measures)
    pts_age, pts_m, pts_f = [], [], []
    for i, a in enumerate(SNAP_AGES):
        sel = alive_traj[:, i]
        pts_age.append(np.full(int(sel.sum()), a)); pts_m.append(traj_m[sel, i]); pts_f.append(traj_fid[sel, i])
    pts_age = np.concatenate(pts_age); pts_m = np.concatenate(pts_m); pts_f = np.concatenate(pts_f)
    pooled_slope_m = float(np.polyfit(pts_age, pts_m, 1)[0])
    pooled_slope_f = float(np.polyfit(pts_age, pts_f, 1)[0])
    n_age_spear_ge90 = int(sum(abs(c["spearman_margin_fid"]) >= 0.90 for c in corr_by_age.values()))
    n_age_spear_ge75 = int(sum(abs(c["spearman_margin_fid"]) >= 0.75 for c in corr_by_age.values()))

    res = {
        "experiment": "exp466_decode_margin",
        "prereg": "docs/REVIEW-exp466.md",
        "design": {
            "seeds": SEEDS, "arm": "base (exp461 harness)", "K_per_seed": 300,
            "snapshot_ages": SNAP_AGES, "horizon_yr": HORIZON, "years": YEARS,
            "n_clusters": N_CL, "k_canonical": K_CANON,
            "levels_primary": LEVELS, "levels_secondary_exploratory": 8,
            "outcome": "death in (age, age+horizon]",
        },
        "sanity": {
            "max_abs_B_minus_2e_plus_s": int(max_B_diff),
            "max_abs_auc_margin_minus_mean_u": float(max(abs(c["auc_margin"] - c["auc_mean_u"]) for c in cells.values())),
            "max_abs_auc_margin_minus_k6": float(max(abs(c["auc_margin"] - c["auc_margin_k6"]) for c in cells.values())),
            "max_abs_auc_margin_minus_k10": float(max(abs(c["auc_margin"] - c["auc_margin_k10"]) for c in cells.values())),
            "max_abs_auc_margin_minus_excess_recheck": float(max(abs(c["auc_margin"] - c["auc_excess_recheck"]) for c in cells.values())),
        },
        "primary_cells": cells,
        "primary": {
            "n_nondegenerate_cells": len(nondeg), "n_cell_pass": n_pass,
            "median_delta_vs_negfid": float(np.median([c["delta_margin_vs_negfid"] for c in nondeg])) if nondeg else None,
            "RESCUED": rescued,
        },
        "per_seed_delta_margin_vs_negfid": seed_deltas,
        "per_seed_median_delta": float(np.median(all_sd)) if all_sd else None,
        "landmark_slope_ttf_supporting": landmarks,
        "spearman_vs_remaining_life": spear_rem,
        "trajectory": {
            "corr_margin_fid_by_age": corr_by_age,
            "pooled_slope_margin_per_yr": pooled_slope_m,
            "pooled_slope_fid_per_yr": pooled_slope_f,
            "slope_vs_slope_alive70": ss_slope,
            "n_ages_abs_spearman_ge_0.90": n_age_spear_ge90,
            "n_ages_abs_spearman_ge_0.75": n_age_spear_ge75,
        },
        "verdict": "RESCUED" if rescued else "DEAD",
    }
    for age, c in cells.items():
        print(f"age={age} n={c['n_alive']} prev={c['outcome_prev']:.3f} "
              f"AUCm={c['auc_margin']:.3f} AUCfid={c['auc_negfid']:.3f} AUCsen={c['auc_sen']:.3f} "
              f"delta={c['delta_margin_vs_negfid']:+.3f} pass={c['cell_pass']} "
              f"AUCmin={c['auc_min_u']:.3f} AUCBsym={c['auc_Bsym_exploratory']:.3f} "
              f"AUCBvolt={c['auc_Bvolt_exploratory']:.3f} AUCm8={c['auc_margin_levels8_exploratory']:.3f} "
              f"rho_m_fid={c['corr_margin_fid_spearman']:.3f} mean_m={c['mean_margin']:.2f}")
    print(f"PRIMARY pass {n_pass}/{len(nondeg)} -> {'RESCUED' if rescued else 'DEAD'}")
    for A, lm in landmarks.items():
        print(f"landmark {A} AUCslope={lm['auc_neg_slope_margin']:.3f} AUCttf={lm['auc_neg_ttf']:.3f} "
              f"AUCfid={lm['auc_negfid']:.3f} AUCslopefid={lm['auc_neg_slope_fid']:.3f} "
              f"frac_below_frontier={lm['frac_margin_already_below_frontier_at_landmark']:.3f}")
    print(f"sanity maxBdiff={max_B_diff} AUCinvariance_max={res['sanity']['max_abs_auc_margin_minus_mean_u']:.2e}")
    print(f"traj spearman_slope_vs_slope={ss_slope['spearman_slope_margin_vs_slope_fid_alive70']:.3f} "
          f"pooled_slope_m={pooled_slope_m:.4f}/yr pooled_slope_fid={pooled_slope_f:.5f}/yr")
    write_result("exp466_decode_margin.json", res)
    print("wrote results/exp466_decode_margin.json")
    return res


if __name__ == "__main__":
    main()
