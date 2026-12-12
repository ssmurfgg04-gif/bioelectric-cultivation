"""exp463 — Round 7: k-of-N reliability cure for the Gompertz anti-law.

Pre-registered in docs/ROUND7_PREREG.md (written before this ran).
Prototype (in-script only): AgingCohort subclass with mortality_k=0
(hazard death suppressed inside step(); senescence draws unchanged,
so trajectories are paired with the base cohort at the same seed),
then deterministic death when >=k of N=12 subsystems (5 cells each,
n=60) have >=50% senesced cells. k=1..6, h_sys scales
{0.5,2^-0.5,1,2^0.5,2} x default 0.10, seeds 1200-1202, K=400.
Fit: exp447 procedure verbatim -- hazard_and_fits(adult capped at
100, entry=35); elasticity = OLS slope log(beta) vs log(scale).

Gate: PASS iff elasticity(k=1) < 0 AND some k>=2 has elasticity > 0
(>=4 finite levels) AND seed-mean median lifespan at highest h_sys
< at lowest h_sys for that k. Reference arm: unmodified AgingCohort.

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp463_kofn_gompertz
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.aging import AgingCohort, AgingParams, hazard_and_fits

SCALES = [0.5, 2 ** -0.5, 1.0, 2 ** 0.5, 2.0]
SEEDS = [1200, 1201, 1202]          # prereg; fallback K=300 (uniform)
K_INDIV = 400
N_CELLS = 60
N_SUB = 12                          # subsystems of 5 cells
SUB_FRAC = 0.5                      # subsystem failure threshold
KS = [1, 2, 3, 4, 5, 6]
ENTRY, END = 35.0, 100.0
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class KofNCohort(AgingCohort):
    """In-script prototype: reliability (k-of-N) death, subclass only."""

    def __init__(self, *a, k_sub=1, **kw):
        self.k_sub = int(k_sub)
        super().__init__(*a, **kw)
        self._seg = N_CELLS // N_SUB
        self._dead_done = np.zeros(self.K, bool)

    def step(self, dt=0.25, g_override=None, theta_pull=None):
        # mortality_k=0 in params suppresses hazard death inside super step
        super().step(dt, g_override, theta_pull)
        cand = self.alive & (~self._dead_done)
        if not cand.any():
            return
        seg_frac = self.senesced.reshape(self.K, N_SUB, self._seg).mean(axis=2)
        n_failed = (seg_frac >= SUB_FRAC).sum(axis=1)
        die = cand & (n_failed >= self.k_sub)
        if die.any():
            self.death_age[die] = self.t
            self.alive &= ~die
            self._dead_done |= die


def _beta_from_ages(ages, entry=ENTRY):
    """exp447's exact procedure (parameterised entry for the secondary fit)."""
    ages = np.asarray(ages, float)
    if entry > 0:
        adult = ages[ages >= entry].copy()
        adult[adult > END] = np.inf
        sample = adult
        if np.isfinite(sample).sum() < 30:
            return float("nan")
        fit = hazard_and_fits(sample, END, entry=entry)
    else:
        sample = ages.copy()
        sample[sample > END] = np.inf
        if np.isfinite(sample).sum() < 30:
            return float("nan")
        fit = hazard_and_fits(sample, END, entry=0.0)
    return float(np.exp(fit["fits"]["gompertz"]["params"][1]))


def _median_km(death_ages):
    d = np.sort(np.asarray(death_ages, float)[np.isfinite(death_ages)])
    K = len(death_ages)
    if d.size < K / 2.0:
        return float("inf")
    return float(d[int(np.ceil(K / 2.0)) - 1])


def _job(args):
    kind, k, scale, seed = args
    t0 = time.time()
    base = AgingParams(n_cells=N_CELLS)
    h = base.h_sys * scale
    if kind == "base":
        p = base.with_updates(h_sys=h)
        ch = AgingCohort(K=K_INDIV, params=p, seed=seed)
        ch.run(years=130.0, dt=0.25)
    else:
        p = base.with_updates(h_sys=h, mortality_k=0.0)
        ch = KofNCohort(K=K_INDIV, params=p, seed=seed, k_sub=k)
        ch.run(years=130.0, dt=0.25)
    ages = np.asarray(ch.death_age, float)
    adult_finite = int(np.isfinite(ages[ages >= ENTRY]).sum())
    censored = int(np.isinf(ages).sum())
    return {"kind": kind, "k": k, "scale": scale, "h_sys": h, "seed": seed,
            "beta_entry35": _beta_from_ages(ages, entry=ENTRY),
            "beta_entry0": _beta_from_ages(ages, entry=0.0),
            "median_km": _median_km(ages),
            "median_deaths_only": float(np.nanmedian(np.where(np.isinf(ages), np.nan, ages))) if np.isfinite(ages).any() else float("inf"),
            "n_adult_deaths_lt100": adult_finite, "n_censored_inf": censored,
            "runtime_s": time.time() - t0}


def _elasticity(rows, key="beta_entry35"):
    """exp447: OLS log(seed-mean beta) vs log(scale); + per-seed elasticities."""
    xs, ys = [], []
    per_seed = {}
    for sc in SCALES:
        bs = [r[key] for r in rows if r["scale"] == sc and np.isfinite(r[key])]
        if bs:
            xs.append(np.log(sc)); ys.append(np.log(np.mean(bs)))
    e = float(np.polyfit(xs, ys, 1)[0]) if len(xs) >= 3 else float("nan")
    for sd in sorted({r["seed"] for r in rows}):
        xs2, ys2 = [], []
        for sc in SCALES:
            bs = [r[key] for r in rows if r["scale"] == sc and r["seed"] == sd and np.isfinite(r[key])]
            if bs:
                xs2.append(np.log(sc)); ys2.append(np.log(np.mean(bs)))
        per_seed[str(sd)] = float(np.polyfit(xs2, ys2, 1)[0]) if len(xs2) >= 3 else None
    return e, per_seed, len(xs)


def main():
    t0 = time.time()
    jobs = [("base", 0, sc, sd) for sc in SCALES for sd in SEEDS]
    jobs += [("kofn", k, sc, sd) for k in KS for sc in SCALES for sd in SEEDS]
    print(f"jobs: {len(jobs)}", flush=True)
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs))
    wall = time.time() - t0

    out_rows = {"base_hazard_death": [r for r in rows if r["kind"] == "base"]}
    for k in KS:
        out_rows[f"k{k}"] = [r for r in rows if r["kind"] == "kofn" and r["k"] == k]

    summary = {}
    for name, rs in out_rows.items():
        e35, ps35, nl35 = _elasticity(rs, "beta_entry35")
        e0, ps0, nl0 = _elasticity(rs, "beta_entry0")
        med_by_scale = {}
        beta_by_scale = {}
        for sc in SCALES:
            ms = [r["median_km"] for r in rs if r["scale"] == sc]
            med_by_scale[str(sc)] = float(np.mean(ms)) if ms else None
            bs = [r["beta_entry35"] for r in rs if r["scale"] == sc and np.isfinite(r["beta_entry35"])]
            beta_by_scale[str(sc)] = float(np.mean(bs)) if bs else None
        med_lo = med_by_scale[str(SCALES[0])]; med_hi = med_by_scale[str(SCALES[-1])]
        summary[name] = {
            "elasticity_entry35": e35, "n_levels_entry35": nl35,
            "per_seed_elasticity_entry35": ps35,
            "elasticity_entry0_secondary": e0, "n_levels_entry0": nl0,
            "beta_by_scale_entry35": beta_by_scale,
            "median_km_by_scale": med_by_scale,
            "median_decreasing_lo_to_hi": bool(med_lo is not None and med_hi is not None and med_hi < med_lo),
            "rows": rs}

    e_k1 = summary["k1"]["elasticity_entry35"]
    flip_ks = [k for k in KS if k >= 2
               and np.isfinite(summary[f"k{k}"]["elasticity_entry35"])
               and summary[f"k{k}"]["elasticity_entry35"] > 0
               and summary[f"k{k}"]["n_levels_entry35"] >= 4
               and summary[f"k{k}"]["median_decreasing_lo_to_hi"]]
    passed = bool(np.isfinite(e_k1) and e_k1 < 0 and flip_ks)

    res = {
        "experiment": "exp463_kofn_gompertz", "prereg": "docs/ROUND7_PREREG.md",
        "design": {"scales_hsys": SCALES, "h_sys_default": 0.10, "seeds": SEEDS,
                   "K": K_INDIV, "n_cells": N_CELLS, "n_subsystems": N_SUB,
                   "subsystem_fail_frac": SUB_FRAC, "ks": KS, "years": 130.0, "dt": 0.25,
                   "fit": "exp447 procedure (hazard_and_fits, window [35,100], entry=35)",
                   "n_jobs": len(jobs), "runtime_wall_s": wall},
        "deviations_from_prereg": [],
        "summary_by_arm": summary,
        "reference_base_elasticity_entry35": summary["base_hazard_death"]["elasticity_entry35"],
        "gate": {"elasticity_k1_entry35": e_k1, "flip_ks_k>=2_positive_elast_and_median_decreasing": flip_ks,
                 "PASS": passed},
        "verdict": "PASS" if passed else "FAIL",
    }
    print(f"exp463 wall {wall:.0f}s jobs={len(jobs)}")
    for name in ["base_hazard_death"] + [f"k{k}" for k in KS]:
        s = summary[name]
        print(f"  {name:18s} elast35={s['elasticity_entry35']:+.3f} elast0={s['elasticity_entry0_secondary']:+.3f}"
              f" beta lo->hi {s['beta_by_scale_entry35'][str(SCALES[0])]} -> {s['beta_by_scale_entry35'][str(SCALES[-1])]}"
              f" median lo->hi {s['median_km_by_scale'][str(SCALES[0])]} -> {s['median_km_by_scale'][str(SCALES[-1])]}")
    print(f"elasticity(k=1)={e_k1:+.3f} flip_ks={flip_ks} -> {'PASS' if passed else 'FAIL'}")
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "exp463_kofn_gompertz.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("wrote results/exp463_kofn_gompertz.json")
    return res


if __name__ == "__main__":
    main()
