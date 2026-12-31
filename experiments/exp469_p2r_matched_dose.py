"""exp469 - PRIMARY P2R: maintenance with the dose actually matched.

Gates frozen in docs/PRIMARIES_ROUND9.md (commit b881868) before this file ran.
Successor of exp449, whose sustained arm fired 28 times instead of 13.
Run: python -m experiments.exp469_p2r_matched_dose
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.aging import AgingCohort, AgingParams
from experiments._common import write_result

SEEDS = list(range(9200, 9220))
K, YEARS, DT = 400, 130.0, 0.25
VISITS = [48.0 + 4.0 * j for j in range(13)]   # 48, 52, ..., 96
PULL, ONE_PULL = 0.10, 1.0 - 0.9 ** 13


def visit_index(t: float) -> int | None:
    """Index of the visit at time t, or None. Tolerance dt/2: one hit each."""
    for j, v in enumerate(VISITS):
        if abs(t - v) < DT / 2:
            return j
    return None


class Arm:
    """One schedule. `cap(j, i)` is how many cells person i may have at visit j."""

    def __init__(self, mode: str, pull: float, clear):
        self.mode, self.pull, self.clear = mode, pull, clear
        self.applications = self.cells = self.persons = 0
        self.budget = None

    def __call__(self, t, c):
        j = visit_index(t)
        if j is None or (self.mode == "once" and j > 0):
            return
        if self.budget is None:      # senesced cells carried at 48
            self.budget = c.senesced.sum(axis=1).astype(int)
            self.used = np.zeros(c.K, dtype=int)
        self.applications += 1
        for i in np.where(c.alive)[0]:
            self.persons += 1
            c.theta[i] += self.pull * (c.theta0 - c.theta[i])
            if self.clear == "budget":
                share = 1.0 if self.mode == "once" else (j + 1) / len(VISITS)
                n = int(np.ceil(self.budget[i] * share)) - self.used[i]
            else:
                n = self.clear
            if n <= 0:
                continue
            take = np.where(c.senesced[i])[0][:n]
            c.senesced[i, take] = False
            c.theta[i, take] = c.theta0[take]
            c.V[i, take] = c.theta0[take]
            self.used[i] += len(take)
            self.cells += len(take)


ARMS = {"none": None,
        "S13": ("sustained", PULL, 3), "O39": ("once", ONE_PULL, 39),
        "S_match": ("sustained", PULL, "budget"),
        "O_match": ("once", ONE_PULL, "budget"),
        "S13_pull_only": ("sustained", PULL, 0),
        "S13_clear_only": ("sustained", 0.0, 3),
        "O39_pull_only": ("once", ONE_PULL, 0)}


def _job(a):
    name, seed = a
    arm = Arm(*ARMS[name]) if ARMS[name] else None
    s = AgingCohort(K=K, params=AgingParams(), seed=seed).run(
        years=YEARS, dt=DT, intervention=arm, record=False)
    return (name, seed, s["median_lifespan_km"],
            arm.applications if arm else 0, arm.cells if arm else 0)


def _ci(x, rng, n=10000):
    m = x[rng.integers(0, len(x), (n, len(x)))].mean(axis=1)
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


def main() -> dict:
    jobs = [(a, s) for a in ARMS for s in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs))
    med = {a: np.array([r[2] for r in rows if r[0] == a]) for a in ARMS}
    rng = np.random.default_rng(469)
    arms = {}
    for a in ARMS:
        q = med[a] / med["none"]
        arms[a] = {"median_km": med[a].tolist(), "ratio_mean": float(q.mean()),
                   "ratio_ci95": _ci(q, rng),
                   "applications": sorted({r[3] for r in rows if r[0] == a}),
                   "cells_cleared_per_cohort":
                       float(np.mean([r[4] for r in rows if r[0] == a]))}

    def diff(a, b):
        d = (med[a] - med[b]) / med["none"]
        f = rng.choice([-1.0, 1.0], (10000, len(d)))
        two = (np.abs((f * d).mean(axis=1)) >= abs(d.mean()) - 1e-15).sum()
        return {"mean": float(d.mean()), "ci95": _ci(d, rng),
                "p_two_sided": float((two + 1) / 10001),
                "seeds_positive": int((d > 0).sum())}

    dd, dm = diff("S13", "O39"), diff("S_match", "O_match")
    pull = [arms["S13_pull_only"]["ratio_ci95"], arms["O39_pull_only"]["ratio_ci95"]]
    gates = {"G2Ra": dd["ci95"][0] > 0, "G2Rb": dm["ci95"][0] > 0,
             "G2Rc": all(lo >= 0.99 and hi <= 1.01 for lo, hi in pull)}
    verdict = ("sustained better" if dm["ci95"][0] > 0 else
               "one-shot better" if dm["ci95"][1] < 0 else "no difference shown")
    res = {"primary": "P2R", "arms": arms, "S13_minus_O39": dd,
           "S_match_minus_O_match": dm, "matched_dose_verdict": verdict,
           "gates": gates, "p_value": dm["p_two_sided"], "PASS": gates["G2Rb"]}
    for a, v in arms.items():
        print(f"{a:15s} x{v['ratio_mean']:.4f} ({v['ratio_ci95'][0]:.4f}-{v['ratio_ci95'][1]:.4f})"
              f"  visits {v['applications']}  cells {v['cells_cleared_per_cohort']:.0f}")
    print("as described S13-O39:", dd)
    print("dose matched S-O    :", dm, "->", verdict)
    print("gates:", gates, "-> P2R", "PASS" if res["PASS"] else "FAIL")
    write_result("exp469_p2r_matched_dose.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
