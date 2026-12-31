"""exp474 - EXPLORATORY (not a primary): P2R compared at equal DELIVERED dose.

exp469 gave both arms the same per-person allowance, but the spread-out arm
delivered about a third of it, because many of the people with the most
senesced cells die before their allowance is used. This follow-up, designed
after seeing that, gives the spread-out arm larger allowances (multiples of
B, the cells carried at 48) and the one-shot smaller ones, and reads both
schedules against the cells actually cleared.

Run: python -m experiments.exp474_exploratory_delivered_dose
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.aging import AgingCohort, AgingParams
from experiments._common import write_result
from experiments.exp469_p2r_matched_dose import Arm, DT, K, YEARS

SEEDS = list(range(9600, 9610))
# (schedule, multiple of B, cap on cells per person in total)
ARMS = {"none": None,
        "spread_1xB": ("sustained", 1.0), "spread_2xB": ("sustained", 2.0),
        "spread_4xB": ("sustained", 4.0), "spread_8xB": ("sustained", 8.0),
        "once_0.25xB": ("once", 0.25), "once_0.5xB": ("once", 0.5),
        "once_1xB": ("once", 1.0)}


class ScaledArm(Arm):
    """Arm with the budget multiplied by `scale`; clearing only, no pull."""

    def __init__(self, mode, scale):
        super().__init__(mode, 0.0, "budget")
        self.scale = scale

    def __call__(self, t, c):
        if self.budget is None and abs(t - 48.0) < DT / 2:
            self.budget = np.ceil(c.senesced.sum(axis=1) * self.scale).astype(int)
            self.used = np.zeros(c.K, dtype=int)
        super().__call__(t, c)


def _job(a):
    name, seed = a
    arm = ScaledArm(*ARMS[name]) if ARMS[name] else None
    s = AgingCohort(K=K, params=AgingParams(), seed=seed).run(
        years=YEARS, dt=DT, intervention=arm, record=False)
    return name, seed, s["median_lifespan_km"], arm.cells if arm else 0


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, [(a, s) for a in ARMS for s in SEEDS]))
    med = {a: np.array([r[2] for r in rows if r[0] == a]) for a in ARMS}
    rng = np.random.default_rng(474)
    out = {}
    for a in ARMS:
        q = med[a] / med["none"]
        b = q[rng.integers(0, len(q), (10000, len(q)))].mean(axis=1)
        out[a] = {"ratio_mean": float(q.mean()),
                  "ratio_ci95": np.percentile(b, [2.5, 97.5]).tolist(),
                  "cells_cleared_per_cohort":
                      float(np.mean([r[3] for r in rows if r[0] == a])),
                  "median_km": med[a].tolist()}
        print(f"{a:12s} cells {out[a]['cells_cleared_per_cohort']:6.0f}  "
              f"x{q.mean():.4f} ({out[a]['ratio_ci95'][0]:.4f}-{out[a]['ratio_ci95'][1]:.4f})")
    res = {"exploratory": True, "arms": out}
    write_result("exp474_exploratory_delivered_dose.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
