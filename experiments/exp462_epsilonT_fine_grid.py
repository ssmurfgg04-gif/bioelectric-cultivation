"""exp462 — Round 7: epsilon*T fine grid, ln2 (0.693) vs fitted 0.646.

Pre-registered in docs/ROUND7_PREREG.md (written before this ran).
Replicates exp456 harness verbatim (exp453._make, exp448 DT/TAIL/
_amputate_rounds, clamp -20 with junctions at 0.05, success h>0.7),
on eps*T = 0.55..0.79 step 0.02 at eps=0.04, 20 fresh seeds/cell
(900-919). Gamma-invariance arm: gamma {0.25,1,4} x eps*T
{0.60,0.65,0.693,0.74} x 12 seeds. Reciprocity arm: eps {0.02,0.08} x
eps*T {0.62,0.693,0.76} x 12 seeds.

Primary: logistic 50% point of success on log(eps*T) (exp456 form),
95% bootstrap CI (resample seeds within cell, 2000 reps).
Gate: PASS(ln2) iff CI includes 0.693 and excludes 0.646;
PASS(0.646) iff reverse; else INCONCLUSIVE.

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp462_epsilonT_fine_grid
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import minimize

from experiments.exp448_p1_target_memory import DT, TAIL, _amputate_rounds
from experiments.exp453_p5_p1_robustness import _make, DEFAULTS

EPS0 = DEFAULTS["eps"]            # 0.04
GRID = [round(0.55 + 0.02 * i, 2) for i in range(13)]     # 0.55..0.79
SEEDS_MAIN = list(range(900, 920))
GAMMAS = [0.25, 1.0, 4.0]
GAMMA_ET = [0.60, 0.65, 0.693, 0.74]
SEEDS_GAMMA = list(range(920, 932))
RECIP_EPS = [0.02, 0.08]
RECIP_ET = [0.62, 0.693, 0.76]
SEEDS_RECIP = list(range(940, 952))
LN2 = float(np.log(2.0))
FIT646 = 0.646
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _run(args):
    """args: (tag, eps, gamma, epsT, seed) -> (tag, eps, gamma, epsT, seed, h)"""
    tag, eps, gamma, et, seed = args
    c = _make(seed, eps=eps, gamma=gamma)
    c.block_gap_junctions(0.05)
    c.clamp(TAIL, -20.0)
    c.run(et / eps, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    c.run(20, dt=DT)
    return tag, eps, gamma, et, seed, float(_amputate_rounds(c, 2))


def _logistic_et50(x_log, y):
    """Fit y ~ sigmoid(a+b*log ET); return (ET50, a, b)."""
    x_log = np.asarray(x_log, float); y = np.asarray(y, float)

    def nll(b):
        z = b[0] + b[1] * x_log
        return float(np.sum(np.logaddexp(0, z) - y * z))

    b = minimize(nll, [0.0, 5.0], method="Nelder-Mead",
                 options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 2000}).x
    if b[1] <= 0:
        return float("nan"), float(b[0]), float(b[1])
    return float(np.exp(-b[0] / b[1])), float(b[0]), float(b[1])


def _fit_with_ci(rows_by_et, n_boot=2000, seed=7):
    """rows_by_et: {et: [0/1,...]}. Bootstrap resamples within cell."""
    ets = np.array(sorted(rows_by_et))
    y = np.concatenate([np.asarray(rows_by_et[et], float) for et in ets])
    x = np.log(np.concatenate([np.full(len(rows_by_et[et]), et) for et in ets]))
    et50, a, b = _logistic_et50(x, y)
    rng = np.random.default_rng(seed)
    boots = []
    by_et = {et: np.asarray(v, float) for et, v in rows_by_et.items()}
    for _ in range(n_boot):
        yb = np.concatenate([
            by_et[et][rng.integers(0, len(by_et[et]), len(by_et[et]))] for et in ets])
        xb = np.log(np.concatenate([np.full(len(by_et[et]), et) for et in ets]))
        v, _, _ = _logistic_et50(xb, yb)
        if np.isfinite(v):
            boots.append(v)
    lo, hi = (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))) if boots else (float("nan"), float("nan"))
    return {"et50": et50, "intercept": a, "slope_log": b, "ci95": [lo, hi],
            "n_boot_ok": int(len(boots)),
            "displacement_frac_at_et50": float(1 - np.exp(-et50)) if np.isfinite(et50) else None,
            "cells": {str(et): {"n": int(len(by_et[et])), "success_frac": float(by_et[et].mean())}
                      for et in sorted(by_et)}}


def main():
    t0 = time.time()
    jobs = []
    for et in GRID:
        for s in SEEDS_MAIN:
            jobs.append(("main", EPS0, DEFAULTS["gamma"], et, s))
    for g in GAMMAS:
        for et in GAMMA_ET:
            for s in SEEDS_GAMMA:
                jobs.append((f"gamma{g}", EPS0, g, et, s))
    for e in RECIP_EPS:
        for et in RECIP_ET:
            for s in SEEDS_RECIP:
                jobs.append((f"recip_eps{e}", e, DEFAULTS["gamma"], et, s))
    print(f"jobs: {len(jobs)}", flush=True)
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_run, jobs))
    wall = time.time() - t0

    def by_et(tag):
        d = {}
        for r in rows:
            if r[0] == tag:
                d.setdefault(r[3], []).append(1.0 if r[5] > 0.7 else 0.0)
        return d

    main_fit = _fit_with_ci(by_et("main"))
    # raw-scale logistic (secondary): fit on ET directly
    ets = np.array(sorted(by_et("main")))
    y = np.concatenate([np.asarray(by_et("main")[et], float) for et in ets])
    xraw = np.concatenate([np.full(len(by_et("main")[et]), et) for et in ets])
    b_raw = minimize(lambda b: float(np.sum(np.logaddexp(0, b[0] + b[1] * xraw) - y * (b[0] + b[1] * xraw))),
                     [0.0, 10.0], method="Nelder-Mead").x
    et50_raw = float(-b_raw[0] / b_raw[1]) if b_raw[1] > 0 else float("nan")

    lo, hi = main_fit["ci95"]
    has_ln2 = lo <= LN2 <= hi
    has_646 = lo <= FIT646 <= hi
    if has_ln2 and not has_646:
        verdict = "PASS(ln2)"
    elif has_646 and not has_ln2:
        verdict = "PASS(0.646-law)"
    else:
        verdict = "INCONCLUSIVE"

    gamma_fits = {}
    for g in GAMMAS:
        gamma_fits[str(g)] = _fit_with_ci(by_et(f"gamma{g}"), n_boot=1000, seed=11)
    gamma_et50s = [v["et50"] for v in gamma_fits.values() if np.isfinite(v["et50"])]

    recip = {}
    for e in RECIP_EPS:
        d = by_et(f"recip_eps{e}")
        recip[str(e)] = {str(et): {"n": int(len(v)), "success_frac": float(np.mean(v))} for et, v in sorted(d.items())}

    res = {
        "experiment": "exp462_epsilonT_fine_grid", "prereg": "docs/ROUND7_PREREG.md",
        "design": {"grid_epsT": GRID, "seeds_main": SEEDS_MAIN, "eps_default": EPS0,
                   "gamma_arm": {"gammas": GAMMAS, "epsT": GAMMA_ET, "seeds": SEEDS_GAMMA},
                   "recip_arm": {"eps": RECIP_EPS, "epsT": RECIP_ET, "seeds": SEEDS_RECIP},
                   "n_jobs": len(jobs), "runtime_wall_s": wall,
                   "success_criterion": "head_likeness h > 0.7 after 2 amputation rounds (exp456)"},
        "deviations_from_prereg": [],
        "primary_fit_logscale": main_fit,
        "secondary_fit_rawscale_et50": et50_raw,
        "gate": {"ln2": LN2, "fitted_0.646": FIT646,
                 "ci95": [lo, hi], "ci_includes_ln2": bool(has_ln2),
                 "ci_includes_0.646": bool(has_646), "verdict": verdict},
        "gamma_arm_fits": gamma_fits,
        "gamma_et50_spread": (float(max(gamma_et50s) - min(gamma_et50s)) if len(gamma_et50s) >= 2 else None),
        "reciprocity_arm": recip,
        "raw_rows": [{"tag": r[0], "eps": r[1], "gamma": r[2], "epsT": r[3], "seed": r[4], "h": r[5]} for r in rows],
        "verdict": verdict,
    }
    print(f"exp462 wall {wall:.0f}s jobs={len(jobs)}")
    for et in GRID:
        c = main_fit["cells"][str(et)]
        print(f"  epsT={et:.2f} success {c['success_frac']*c['n']:.0f}/{c['n']}")
    print(f"ET50={main_fit['et50']:.4f} CI95=[{lo:.4f},{hi:.4f}] "
          f"disp={main_fit['displacement_frac_at_et50']:.3f} rawET50={et50_raw:.4f}")
    print(f"includes ln2={has_ln2} includes 0.646={has_646} -> {verdict}")
    for g, v in gamma_fits.items():
        print(f"  gamma={g}: ET50={v['et50']:.3f} CI={[round(x,3) for x in v['ci95']]}")
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "exp462_epsilonT_fine_grid.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("wrote results/exp462_epsilonT_fine_grid.json")
    return res


if __name__ == "__main__":
    main()
