"""exp476 - DIAGNOSTIC: what dose did exp449 and exp469 really deliver?

Counts applications and cells cleared for exp449's own `sustained` and
`one_shot` functions on its own seeds, and who left their allowance unused
in exp469's spread-out arm. Supports CLAIMS_AUDIT.md A21.

Run: python -m experiments.exp476_realised_dose_exp449
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import experiments.exp449_p2_maintenance as E
from cultivation.bioelectric.aging import AgingCohort, AgingParams
from experiments._common import write_result
from experiments.exp469_p2r_matched_dose import Arm, PULL


def _old(a):
    name, seed = a
    fires, cells = [], [0]
    orig = E._apply

    def counted(c, pull, clear):
        before = int(c.senesced[c.alive].sum())
        orig(c, pull, clear)
        fires.append(c.t)
        cells[0] += before - int(c.senesced[c.alive].sum())
    E._apply = counted
    try:
        s = AgingCohort(K=E.K, params=AgingParams(), seed=seed).run(
            years=E.YEARS, dt=E.DT, intervention=getattr(E, name), record=False)
    finally:
        E._apply = orig
    return name, seed, len(fires), fires[:4], cells[0], s["median_lifespan"]


def _unused(seed):
    arm = Arm("sustained", PULL, "budget")
    c = AgingCohort(K=400, params=AgingParams(), seed=seed)
    start = {}

    def hook(t, c):
        if t >= 48 and not start:
            start["alive"] = c.alive.copy()
        arm(t, c)
    c.run(years=130.0, dt=0.25, intervention=hook, record=False)
    B = np.where(start["alive"], arm.budget, 0)
    left = B - arm.used
    early = start["alive"] & (c.death_age < 60)
    late = c.death_age >= 80
    return [int(B.sum()), int(left.sum()), int(left[c.death_age < 96].sum()),
            float(B[early].mean()), float(B[late].mean())]


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        old = list(ex.map(_old, [(n, s) for n in ("sustained", "one_shot")
                                 for s in E.SEEDS]))
        un = list(ex.map(_unused, [9200, 9201, 9202]))
    res = {"diagnostic": True}
    for n in ("sustained", "one_shot"):
        r = [x for x in old if x[0] == n]
        res[n] = {"applications": sorted({x[2] for x in r}), "first_applications_h": r[0][3],
                  "cells_cleared_per_cohort": float(np.mean([x[4] for x in r])),
                  "median_lifespan": [x[5] for x in r]}
        print(n, {k: v for k, v in res[n].items() if k != "median_lifespan"})
    res["S_match_allowance"] = {
        "seeds": [9200, 9201, 9202],
        "allowance": sum(u[0] for u in un), "unused": sum(u[1] for u in un),
        "unused_of_people_dead_before_96": sum(u[2] for u in un),
        "mean_cells_at_48_died_before_60": float(np.mean([u[3] for u in un])),
        "mean_cells_at_48_lived_past_80": float(np.mean([u[4] for u in un]))}
    print(res["S_match_allowance"])
    write_result("exp476_realised_dose_exp449.json", res, seeds=E.SEEDS)
    return res


if __name__ == "__main__":
    main()
