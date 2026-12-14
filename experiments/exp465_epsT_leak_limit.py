"""exp465 — eps*T threshold vs junction leak (leak -> 0 limit).

Pre-registered in docs/REVIEW-exp465.md (written before this ran;
see that file for the frozen gate and the clean-limit derivation).

Replicates the exp462 core harness verbatim (exp453._make, exp448
DT/TAIL/_amputate_rounds, clamp -20, gamma=0.25, eps=0.04, success
h>0.7 after 2 amputation rounds, logistic-on-log(eps*T) fit via
exp462._fit_with_ci), except:
  - during-clamp block_gap_junctions scale is the leak arm variable
    (multipliers x baseline 0.05: 1.0, 0.5, 0.25, 0.1, 0.0);
  - realised theta displacement at clamp end is recorded per job;
  - a displacement probe arm snapshots tail-mean theta during one
    continuous clamp per (leak, seed) at eps*T checkpoints
    0.10..0.60, to locate the 50%-displacement eps*T per leak.

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp465_epsT_leak_limit
"""
from __future__ import annotations

import math
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from experiments._common import write_result
from experiments.exp448_p1_target_memory import DT, TAIL, _amputate_rounds
from experiments.exp453_p5_p1_robustness import _make, DEFAULTS
from experiments.exp462_epsilonT_fine_grid import _fit_with_ci

EPS0 = DEFAULTS["eps"]                 # 0.04
GAMMA0 = DEFAULTS["gamma"]             # 0.25 fixed arm
BASELINE_LEAK = 0.05                   # exp462 during-clamp scale
LEAK_MULTS = [1.0, 0.5, 0.25, 0.1, 0.0]
GRID = [round(0.55 + 0.02 * i, 2) for i in range(11)]   # 0.55..0.75
SEEDS = list(range(2000, 2020))
CLAMP_V = -20.0
LN2 = float(np.log(2.0))
BASELINE_605 = 0.605
K_EPS_DT = EPS0 * DT                   # 0.004
# Code-exact half-displacement eps*T (two eps updates/step for clamped
# cells; derivation in docs/REVIEW-exp465.md):
_N_HALF = (1.0 + math.log(0.5) / math.log(1.0 - K_EPS_DT)) / 2.0
C_CLEAN_CODE = float(K_EPS_DT * _N_HALF)               # ~= 0.3479
PROBE_ETS = [round(0.10 + 0.05 * i, 2) for i in range(11)]  # 0.10..0.60
# cumulative step targets for probe checkpoints (match a continuous run)
PROBE_STEPS = [int(round(et / K_EPS_DT)) for et in PROBE_ETS]
PROBE_ETS_EFF = [s * K_EPS_DT for s in PROBE_STEPS]


def _disp(theta_start: float, theta_end: float) -> float:
    return float((theta_end - theta_start) / (CLAMP_V - theta_start))


def _run_main(args):
    """args: (leak_mult, leak_abs, epsT, seed) -> row tuple."""
    mult, leak_abs, et, seed = args
    c = _make(seed, eps=EPS0, gamma=GAMMA0)
    theta_start = float(np.mean(c.theta[TAIL]))
    c.block_gap_junctions(leak_abs)
    c.clamp(TAIL, CLAMP_V)
    c.run(et / EPS0, dt=DT)
    theta_end = float(np.mean(c.theta[TAIL]))
    disp = _disp(theta_start, theta_end)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    c.run(20, dt=DT)
    h = float(_amputate_rounds(c, 2))
    return (mult, leak_abs, et, seed, h, disp, theta_start, theta_end)


def _run_probe(args):
    """args: (leak_mult, leak_abs, seed) -> (mult, seed, theta_start, [theta_means])"""
    mult, leak_abs, seed = args
    c = _make(seed, eps=EPS0, gamma=GAMMA0)
    theta_start = float(np.mean(c.theta[TAIL]))
    c.block_gap_junctions(leak_abs)
    c.clamp(TAIL, CLAMP_V)
    targets = {s: i for i, s in enumerate(PROBE_STEPS)}
    means = [None] * len(PROBE_STEPS)
    for step in range(1, PROBE_STEPS[-1] + 1):
        c.step(dt=DT)
        if step in targets:
            means[targets[step]] = float(np.mean(c.theta[TAIL]))
    return mult, seed, theta_start, means


def _interp_crossing(xs, ys, level=0.5):
    """First crossing of level by (xs, ys); linear interp, else log(1-y) fit."""
    xs = np.asarray(xs, float); ys = np.asarray(ys, float)
    for i in range(len(xs) - 1):
        if ys[i] == level:
            return float(xs[i]), "bracket"
        if (ys[i] - level) * (ys[i + 1] - level) < 0:
            x = xs[i] + (level - ys[i]) * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i])
            return float(x), "bracket"
    ok = np.isfinite(ys) & (ys < 1.0)
    if ok.sum() >= 2:
        b, a = np.polyfit(xs[ok], np.log(1.0 - ys[ok]), 1)  # log(1-y)=a+b*x (polyfit order)
        # np.polyfit returns [slope, intercept]
        slope, intercept = float(b), float(a)
        if slope != 0:
            return float((math.log(1.0 - level) - intercept) / slope), "extrapolated_logfit"
    return None, "unresolved"


def _interp_at(xs, ys, x):
    xs = np.asarray(xs, float); ys = np.asarray(ys, float)
    order = np.argsort(xs)
    return float(np.interp(x, xs[order], ys[order]))


def main() -> dict:
    jobs = [(m, m * BASELINE_LEAK, et, s) for m in LEAK_MULTS for et in GRID for s in SEEDS]
    probe_jobs = [(m, m * BASELINE_LEAK, s) for m in LEAK_MULTS for s in SEEDS]
    print(f"main jobs: {len(jobs)} probe jobs: {len(probe_jobs)}", flush=True)
    workers = os.cpu_count() or 1
    with ProcessPoolExecutor(max_workers=workers) as ex:
        rows = list(ex.map(_run_main, jobs))
        probes = list(ex.map(_run_probe, probe_jobs))

    fits = {}
    disp_main = {}
    for m in LEAK_MULTS:
        by_et = {}
        dmap = {}
        for r in rows:
            if r[0] == m:
                by_et.setdefault(r[2], []).append(1.0 if r[4] > 0.7 else 0.0)
                dmap.setdefault(r[2], []).append(r[5])
        fit = _fit_with_ci(by_et, n_boot=2000, seed=7)
        fits[str(m)] = {
            "leak_mult": m, "leak_abs_gap_scale": m * BASELINE_LEAK,
            "epsT50": fit["et50"], "ci95": fit["ci95"],
            "intercept": fit["intercept"], "slope_log": fit["slope_log"],
            "cells": fit["cells"],
        }
        disp_main[str(m)] = {
            str(et): {"n": int(len(v)), "mean_disp_frac": float(np.mean(v)),
                      "sd_disp_frac": float(np.std(v))}
            for et, v in sorted(dmap.items())
        }

    probe_curve = {}
    probe_rows = []
    for m in LEAK_MULTS:
        mat = []
        for r in probes:
            if r[0] == m:
                ds = [_disp(r[2], tm) for tm in r[3]]
                mat.append(ds)
                probe_rows.append({"leak_mult": m, "seed": int(r[1]),
                                   "theta_start_tail_mean": float(r[2]),
                                   "disp_frac_by_checkpoint": [float(x) for x in ds],
                                   "theta_tail_mean_by_checkpoint": [float(x) for x in r[3]]})
        mat = np.asarray(mat, float)
        probe_curve[str(m)] = {
            et: {"epsT_effective": float(PROBE_ETS_EFF[i]),
                 "mean_disp_frac": float(np.mean(mat[:, i])),
                 "sd_disp_frac": float(np.std(mat[:, i]))}
            for i, et in enumerate(PROBE_ETS)
        }

    disp50 = {}
    disp_at_thr = {}
    for m in LEAK_MULTS:
        xs = PROBE_ETS_EFF
        ys = [probe_curve[str(m)][et]["mean_disp_frac"] for et in PROBE_ETS]
        x50, how = _interp_crossing(xs, ys, 0.5)
        disp50[str(m)] = {"leak_mult": m, "epsT_at_50pct_displacement": x50,
                          "method": how}
        # merged D curve: probe (<=0.60) + main cell means (>0.60)
        mx = list(xs) + [et for et in GRID if et > 0.60]
        my = list(ys) + [disp_main[str(m)][str(et)]["mean_disp_frac"]
                         for et in GRID if et > 0.60]
        et50 = fits[str(m)]["epsT50"]
        disp_at_thr[str(m)] = {
            "leak_mult": m, "epsT50": et50,
            "measured_disp_frac_at_epsT50": _interp_at(mx, my, et50) if np.isfinite(et50) else None,
        }

    seq = [fits[str(m)]["epsT50"] for m in LEAK_MULTS]
    lo0, hi0 = fits[str(LEAK_MULTS[-1])]["ci95"]
    mono_down = all(np.isfinite(seq[i]) and np.isfinite(seq[i + 1]) and seq[i + 1] <= seq[i]
                    for i in range(len(seq) - 1))
    mono_up = all(np.isfinite(seq[i]) and np.isfinite(seq[i + 1]) and seq[i + 1] >= seq[i]
                  for i in range(len(seq) - 1))

    def _gate(constant, mono):
        inc = bool(np.isfinite(lo0) and lo0 <= constant <= hi0)
        exc = bool(np.isfinite(lo0) and not (lo0 <= BASELINE_605 <= hi0))
        return {"constant": float(constant), "monotonic_toward_constant": bool(mono),
                "leak0_ci_includes_constant": inc, "leak0_ci_excludes_0.605": exc,
                "PASS": bool(mono and inc and exc)}

    gate_code = _gate(C_CLEAN_CODE, mono_down)
    gate_ln2 = _gate(LN2, mono_up)
    verdict = "PASS(leak-explains)" if gate_code["PASS"] else "FAIL(leak-explains)"
    et50_range = float(max(seq) - min(seq)) if all(np.isfinite(seq)) else None

    res = {
        "experiment": "exp465_epsT_leak_limit",
        "prereg": "docs/REVIEW-exp465.md",
        "design": {
            "leak_mults_x_baseline_0.05": LEAK_MULTS,
            "leak_abs_gap_scales": [m * BASELINE_LEAK for m in LEAK_MULTS],
            "grid_epsT": GRID, "seeds": SEEDS, "eps": EPS0, "gamma": GAMMA0,
            "n_jobs_main": len(jobs), "n_jobs_probe": len(probe_jobs),
            "success_criterion": "head_likeness h > 0.7 after 2 amputation rounds (exp456/462)",
            "displacement_definition": "tail-mean theta: (theta_end-theta_start)/(-20-theta_start), theta_start just before clamp, theta_end at clamp end",
            "probe_checkpoints_epsT_nominal": PROBE_ETS,
            "probe_checkpoints_epsT_effective": PROBE_ETS_EFF,
            "disp50_method": "linear interpolation of seed-mean probe D curve across 0.5; log(1-D) fit extrapolation only if unbracketed",
            "fit_method": "exp462 _fit_with_ci: logistic on log(epsT), 2000 within-cell seed bootstrap reps, seed 7",
        },
        "constants": {
            "ln2_docstring_ideal": LN2,
            "code_half_displacement_epsT": C_CLEAN_CODE,
            "k_eps_dt": K_EPS_DT,
            "baseline_0.605_exp462": BASELINE_605,
            "mu_gap_over_eps_at_baseline": float(DEFAULTS["mu_theta"] * BASELINE_LEAK / EPS0),
        },
        "fits_by_leak": fits,
        "epsT50_sequence_by_leak_descending": {str(m): fits[str(m)]["epsT50"] for m in LEAK_MULTS},
        "epsT50_range_across_leaks": et50_range,
        "invariant_le_range_le_0.04": bool(et50_range is not None and et50_range <= 0.04),
        "displacement_main_by_leak": disp_main,
        "displacement_probe_curve_by_leak": probe_curve,
        "disp50_by_leak": disp50,
        "disp_at_epsT50_by_leak": disp_at_thr,
        "gates": {
            "primary_code_clean": gate_code,
            "secondary_ln2": gate_ln2,
            "verdict": verdict,
        },
        "raw_rows_main": [
            {"leak_mult": r[0], "leak_abs_gap_scale": r[1], "epsT": r[2], "seed": int(r[3]),
             "h": float(r[4]), "success": bool(r[4] > 0.7), "disp_frac": float(r[5]),
             "theta_start_tail_mean": float(r[6]), "theta_end_tail_mean": float(r[7])}
            for r in rows
        ],
        "raw_rows_probe": probe_rows,
    }
    print(f"verdict: {verdict}")
    for m in LEAK_MULTS:
        f = fits[str(m)]
        print(f"leak x{m}: epsT50={f['epsT50']:.4f} CI=[{f['ci95'][0]:.4f},{f['ci95'][1]:.4f}] "
              f"D50={disp50[str(m)]['epsT_at_50pct_displacement']} "
              f"D@thr={disp_at_thr[str(m)]['measured_disp_frac_at_epsT50']}")
    print(f"range={et50_range} gate_code={gate_code} gate_ln2={gate_ln2}")
    os.makedirs("results", exist_ok=True)
    write_result("exp465_epsT_leak_limit.json", res, seeds=SEEDS)
    print("wrote results/exp465_epsT_leak_limit.json")
    return res


if __name__ == "__main__":
    main()
