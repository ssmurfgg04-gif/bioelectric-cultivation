"""exp464 — independent per-subsystem clocks vs Gompertz anti-law (round 8).

Pre-registered in docs/REVIEW-exp464.md (written before this ran).
Question: exp463's k-of-N cure failed (elasticity stays negative,
k=1..6) under the hypothesis that systemic h_sys coupling keeps
subsystem failure times correlated. Cure tested here: localize the
systemic term per subsystem with its own jittered h_sys_i.

Prototype (in-script only): AgingCohort subclasses with mortality_k=0
(hazard death suppressed; senescence draws unchanged). Coupled arm =
global-burden h_sys, exp463 verbatim. Independent arm = step() copied
from aging.py with ONE change: h_sys*global_burden replaced by
h_sys_i * own_subsystem_burden, h_sys_i = h_sys * jitter_i, jitter_i
mean-1 lognormal (sigma=1.0) fixed per (individual, subsystem) from a
separate RNG stream. Death = k-th subsystem failure age (>=50% of 5
cells senesced), k in {1,2,3,6}, N=12. Since senescence never depends
on the k-of-N death rule (mortality_k=0, noise_kappa_damage=0), one
run per (arm, scale, seed) yields every k as an order statistic.

Fit: exp447 procedure verbatim -- hazard_and_fits(adult capped at
100, entry=35); elasticity = OLS slope log(beta) vs log(scale).
Scales {0.5,2^-0.5,1,2^0.5,2} x 0.10, seeds 1200-1204, K=400.

Gate (prereg): PASS iff coupled k=1 elasticity in [-0.25,-0.005]
(sanity) AND some independent k>=2 elasticity > 0 (>=4 levels) with
median lifespan decreasing in h_sys AND mean pairwise subsystem
failure-age correlation drops >=0.10 vs coupled.

Run: /tmp/opencode/bio-venv/bin/python -m experiments.exp464_independent_clocks [--quick]
"""
from __future__ import annotations

import argparse
import json
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from experiments._common import write_result

from cultivation.bioelectric.aging import AgingCohort, AgingParams, hazard_and_fits

SCALES = [0.5, 2 ** -0.5, 1.0, 2 ** 0.5, 2.0]
SEEDS = [1200, 1201, 1202, 1203, 1204]
K_INDIV = 400
N_CELLS = 60
N_SUB = 12                          # subsystems of 5 cells
SEG = N_CELLS // N_SUB
SUB_FRAC = 0.5                      # subsystem failure threshold
SIGMA_J = 1.0                       # lognormal jitter sigma (prereg)
KS = [1, 2, 3, 6]
ENTRY, END = 35.0, 100.0


def _record_subsystem_failures(coh):
    seg_frac = coh.senesced.reshape(coh.K, N_SUB, coh.n // N_SUB).mean(axis=2)
    hit = (seg_frac >= SUB_FRAC) & np.isinf(coh.seg_fail_age)
    if hit.any():
        coh.seg_fail_age[hit] = coh.t


class CoupledCohort(AgingCohort):
    """exp463 coupled cohort + subsystem failure-age recording."""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.seg_fail_age = np.full((self.K, N_SUB), np.inf)

    def step(self, dt=0.25, g_override=None, theta_pull=None):
        super().step(dt, g_override, theta_pull)
        _record_subsystem_failures(self)


class IndependentCohort(AgingCohort):
    """Step copied from aging.py; only the systemic term differs:
    h_sys*global_burden -> h_sys_i * own-subsystem burden, with
    per-(individual, subsystem) mean-1 lognormal jitter."""

    def __init__(self, K=400, params=None, seed=0, **kw):
        super().__init__(K=K, params=params, seed=seed, **kw)
        self.seg_fail_age = np.full((self.K, N_SUB), np.inf)
        jrng = np.random.default_rng(seed + 900001)  # separate stream
        jitter_seg = np.exp(jrng.normal(-SIGMA_J ** 2 / 2.0, SIGMA_J,
                                        (self.K, N_SUB)))
        self._jitter_cell = np.repeat(jitter_seg, self.n // N_SUB, axis=1)

    def step(self, dt=0.25, g_override=None, theta_pull=None):
        p = self.p
        t = self.t
        t_bio = t - self.clock_offset
        g = (np.exp(-self.lam * (t_bio - self.gap_offset)) * p.g0
             if g_override is None else g_override)
        sigma = p.sigma0 * np.exp(self.kap * (t_bio - self.noise_offset)
                                  + p.noise_kappa_damage * self.damage_dose)
        self._integrate(dt, g, sigma)
        if theta_pull is not None:
            self.theta += dt * theta_pull[:, None] * (self.theta0 - self.theta)
        self.t += dt
        err = np.abs(self.V - self.theta)
        excess = err - self.base_err - p.margin
        local_burden = (self.senesced @ self.A.T + self.senesced) / (self.degA + 1.0)
        seg_burden = self.senesced.reshape(self.K, N_SUB, self.n // N_SUB).mean(axis=2)
        sys_term = p.h_sys * self._jitter_cell * np.repeat(seg_burden, self.n // N_SUB, axis=1)
        hazard = (
            p.seed_rate * self.frailty[:, None]
            + sys_term
            + p.h_inflam * local_burden
            + np.where(excess > 0,
                       p.h0 * np.exp(np.clip(excess, 0.0, 60.0) / p.soft), 0.0)
        )
        hb = getattr(self, "hazard_boost", None)
        if hb is not None:
            hazard = hazard * np.asarray(hb, float)
        draw = self.rng.random((self.K, self.n))
        newly = (~self.senesced) & (draw < dt * hazard)
        self.senesced |= newly
        self._newly_senesced = newly
        sen_frac = self.senesced.mean(axis=1)
        self.damage_dose += dt * sen_frac * self.alive
        if p.hazard_link == "odds":
            s_c = np.minimum(sen_frac, 0.995)
            death_hazard = p.mortality_k * s_c / (1.0 - s_c)
        else:
            death_hazard = p.mortality_k * sen_frac
        dd = self.rng.random(self.K)
        died = self.alive & (dd < dt * death_hazard)
        if died.any():
            self.death_age[died] = t
            self.alive &= ~died
        _record_subsystem_failures(self)


def _beta_from_ages(ages, entry=ENTRY):
    """exp447's exact procedure (parameterised entry for the secondary fit)."""
    ages = np.asarray(ages, float)
    if entry > 0:
        sample = ages[ages >= entry].copy()
        sample[sample > END] = np.inf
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


def _mean_pairwise_r(fail_age):
    """Mean pairwise-complete Pearson r over subsystem pairs (one run)."""
    rs, ns = [], []
    for i in range(N_SUB):
        for j in range(i + 1, N_SUB):
            a, b = fail_age[:, i], fail_age[:, j]
            m = np.isfinite(a) & np.isfinite(b)
            ns.append(int(m.sum()))
            if m.sum() >= 30 and np.std(a[m]) > 0 and np.std(b[m]) > 0:
                rs.append(float(np.corrcoef(a[m], b[m])[0, 1]))
    return (float(np.mean(rs)) if rs else float("nan"), len(rs),
            int(np.min(ns)) if ns else 0)


def _job(args):
    arm, scale, seed, K = args
    base = AgingParams(n_cells=N_CELLS)
    h = base.h_sys * scale
    p = base.with_updates(h_sys=h, mortality_k=0.0)
    cls = IndependentCohort if arm == "independent" else CoupledCohort
    ch = cls(K=K, params=p, seed=seed)
    ch.run(years=130.0, dt=0.25, record=False)
    fail = np.asarray(ch.seg_fail_age, float)
    ordered = np.sort(fail, axis=1)
    per_k = {}
    for k in KS:
        ages = ordered[:, k - 1]
        per_k[str(k)] = {
            "beta_entry35": _beta_from_ages(ages, entry=ENTRY),
            "beta_entry0_secondary": _beta_from_ages(ages, entry=0.0),
            "median_km": _median_km(ages),
            "n_adult_deaths_lt100": int(np.isfinite(ages[(ages >= ENTRY) & (ages <= END)]).sum()),
            "n_failed_subsystems_by130": int(np.isfinite(ages).sum()),
        }
    mean_r, n_pairs, min_pair_n = _mean_pairwise_r(fail)
    fail_list = [[None if not np.isfinite(v) else float(v) for v in row] for row in fail]
    return {"arm": arm, "scale": scale, "h_sys": h, "seed": seed, "K": K,
            "per_k": per_k, "mean_pairwise_r": mean_r, "n_pairs": n_pairs,
            "min_pair_n": min_pair_n,
            "n_subsystems_failed_by130": int(np.isfinite(fail).sum()),
            "segment_failure_ages": fail_list}


def _elasticity(rows, beta_key):
    """exp447: OLS log(seed-mean beta) vs log(scale); + per-seed elasticities."""
    xs, ys = [], []
    for sc in SCALES:
        bs = [r[beta_key] for r in rows if r["scale"] == sc and np.isfinite(r[beta_key])]
        if bs:
            xs.append(np.log(sc)); ys.append(np.log(np.mean(bs)))
    e = float(np.polyfit(xs, ys, 1)[0]) if len(xs) >= 3 else float("nan")
    per_seed = {}
    for sd in sorted({r["seed"] for r in rows}):
        xs2, ys2 = [], []
        for sc in SCALES:
            bs = [r[beta_key] for r in rows if r["scale"] == sc and r["seed"] == sd and np.isfinite(r[beta_key])]
            if bs:
                xs2.append(np.log(sc)); ys2.append(np.log(np.mean(bs)))
        per_seed[str(sd)] = float(np.polyfit(xs2, ys2, 1)[0]) if len(xs2) >= 3 else None
    return e, per_seed, len(xs)


def _clean(obj):
    if isinstance(obj, float):
        return obj if np.isfinite(obj) else None
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean(v) for v in obj]
    return obj


def main(quick: bool = False) -> dict:
    seeds = [1200] if quick else SEEDS
    K = 80 if quick else K_INDIV
    jobs = [(arm, sc, sd, K) for arm in ("coupled", "independent")
            for sc in SCALES for sd in seeds]
    print(f"exp464 jobs: {len(jobs)} K={K} seeds={seeds}", flush=True)
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs))

    summary, corr_summary = {}, {}
    for arm in ("coupled", "independent"):
        arm_rows = [r for r in rows if r["arm"] == arm]
        rs = [r["mean_pairwise_r"] for r in arm_rows if np.isfinite(r["mean_pairwise_r"])]
        by_scale = {}
        for sc in SCALES:
            v = [r["mean_pairwise_r"] for r in arm_rows if r["scale"] == sc and np.isfinite(r["mean_pairwise_r"])]
            by_scale[str(sc)] = float(np.mean(v)) if v else None
        corr_summary[arm] = {
            "mean_pairwise_r_primary_mean_over_runs": float(np.mean(rs)) if rs else None,
            "mean_pairwise_r_by_scale": by_scale,
            "per_run_mean_pairwise_r": {f"{r['scale']}|{r['seed']}": r["mean_pairwise_r"] for r in arm_rows},
            "min_pair_n_over_runs": int(min(r["min_pair_n"] for r in arm_rows)) if arm_rows else None,
        }
        summary[arm] = {}
        for k in KS:
            krows = [{"scale": r["scale"], "seed": r["seed"],
                      "beta_entry35": r["per_k"][str(k)]["beta_entry35"],
                      "beta_entry0_secondary": r["per_k"][str(k)]["beta_entry0_secondary"],
                      "median_km": r["per_k"][str(k)]["median_km"]}
                     for r in arm_rows]
            e35, ps35, nl35 = _elasticity(krows, "beta_entry35")
            e0, ps0, nl0 = _elasticity(krows, "beta_entry0_secondary")
            beta_by, med_by = {}, {}
            for sc in SCALES:
                bs = [x["beta_entry35"] for x in krows if x["scale"] == sc and np.isfinite(x["beta_entry35"])]
                ms = [x["median_km"] for x in krows if x["scale"] == sc]
                beta_by[str(sc)] = float(np.mean(bs)) if bs else None
                med_by[str(sc)] = float(np.mean(ms)) if ms and np.all(np.isfinite(ms)) else None
            med_lo, med_hi = med_by[str(SCALES[0])], med_by[str(SCALES[-1])]
            summary[arm][f"k{k}"] = {
                "elasticity_entry35": e35, "n_levels_entry35": nl35,
                "per_seed_elasticity_entry35": ps35,
                "elasticity_entry0_secondary": e0, "n_levels_entry0_secondary": nl0,
                "beta_by_scale_entry35": beta_by,
                "median_km_by_scale": med_by,
                "median_decreasing_lo_to_hi": bool(med_lo is not None and med_hi is not None and med_hi < med_lo),
                "rows": krows}

    e_sanity = summary["coupled"]["k1"]["elasticity_entry35"]
    sanity_ok = bool(np.isfinite(e_sanity) and -0.25 <= e_sanity <= -0.005)
    flip_ks = [k for k in KS if k >= 2
               and np.isfinite(summary["independent"][f"k{k}"]["elasticity_entry35"])
               and summary["independent"][f"k{k}"]["elasticity_entry35"] > 0
               and summary["independent"][f"k{k}"]["n_levels_entry35"] >= 4
               and summary["independent"][f"k{k}"]["median_decreasing_lo_to_hi"]]
    r_coup = corr_summary["coupled"]["mean_pairwise_r_primary_mean_over_runs"]
    r_ind = corr_summary["independent"]["mean_pairwise_r_primary_mean_over_runs"]
    corr_drop = (r_coup - r_ind) if (r_coup is not None and r_ind is not None) else None
    corr_ok = bool(corr_drop is not None and corr_drop >= 0.10)
    enough_levels = any(summary["independent"][f"k{k}"]["n_levels_entry35"] >= 4 for k in KS if k >= 2)

    if not sanity_ok or not enough_levels:
        verdict = "INCONCLUSIVE"
    elif flip_ks and corr_ok:
        verdict = "PASS"
    else:
        verdict = "FAIL"

    res = {
        "experiment": "exp464_independent_clocks", "prereg": "docs/REVIEW-exp464.md",
        "design": {"arms": ["coupled", "independent"], "scales_hsys": SCALES,
                   "h_sys_default": 0.10, "seeds": seeds, "K": K,
                   "n_cells": N_CELLS, "n_subsystems": N_SUB, "subsystem_fail_frac": SUB_FRAC,
                   "ks": KS, "sigma_jitter": SIGMA_J, "years": 130.0, "dt": 0.25,
                   "fit": "exp447 procedure (hazard_and_fits, window [35,100], entry=35)",
                   "n_jobs": len(jobs),
                   "independent_variant": "h_sys_i*h_sys jitter lognormal mean-1 sigma=1.0 fixed per (individual,subsystem), own-subsystem burden replaces global burden; mortality_k=0; death=k-th subsystem failure age"},
        "deviations_from_prereg": ["quick smoke run only; no verdict data" ] if quick else [],
        "summary_by_arm_k": summary,
        "correlation_subsystem_failure_ages": {**corr_summary,
            "drop_coupled_minus_independent_primary": corr_drop,
            "primary_metric": "per-run mean pairwise-complete Pearson r over 66 subsystem pairs, averaged over runs"},
        "gate": {"coupled_k1_elasticity_entry35_sanity": e_sanity, "sanity_ok_window[-0.25,-0.005]": sanity_ok,
                 "flip_ks_independent_k>=2_positive_elast_median_decreasing": flip_ks,
                 "corr_drop_primary": corr_drop, "corr_drop_ge_0.10": corr_ok,
                 "enough_levels_k>=2": enough_levels, "PASS": verdict == "PASS"},
        "verdict": verdict,
        "rows": rows,
    }
    res = _clean(res)
    for arm in ("coupled", "independent"):
        for k in KS:
            s = summary[arm][f"k{k}"]
            print(f"exp464 {arm:11s} k={k} elast35={s['elasticity_entry35']:+.3f} "
                  f"elast0={s['elasticity_entry0_secondary']:+.3f} "
                  f"beta lo->hi {s['beta_by_scale_entry35'][str(SCALES[0])]} -> {s['beta_by_scale_entry35'][str(SCALES[-1])]} "
                  f"median lo->hi {s['median_km_by_scale'][str(SCALES[0])]} -> {s['median_km_by_scale'][str(SCALES[-1])]}")
    print(f"exp464 corr coupled={r_coup} independent={r_ind} drop={corr_drop}")
    print(f"exp464 sanity_elast_coupled_k1={e_sanity:+.3f} sanity_ok={sanity_ok} flip_ks={flip_ks} corr_ok={corr_ok}")
    print(f"exp464 VERDICT: {verdict}")
    if not quick:
        write_result("exp464_independent_clocks.json", res)
        print("wrote results/exp464_independent_clocks.json")
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    main(ap.parse_args().quick)
