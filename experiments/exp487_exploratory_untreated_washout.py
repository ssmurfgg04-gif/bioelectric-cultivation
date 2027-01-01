"""exp487 - EXPLORATORY: does the untreated head-trunk pattern wash out too?

Not pre-registered. exp485 and exp486 showed that a rewritten patch decays in
a time going as the square of its depth, and that a patch covering most of the
tissue does not decay at all. Both point at the same thing: these equations
have no force holding any pattern, so everything should relax toward one
uniform voltage equal to the spatial mean. If that is right, the untreated
animal's own head-trunk gradient washes out on the same kind of timescale,
which is a limit of the model and not a property of the treatment.

Run: python -m experiments.exp487_exploratory_untreated_washout
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.collective import BioElectricCollective, line_adjacency
from experiments._common import write_result
from experiments.exp482_p14r_dimension import BASE, DT, grid_adjacency

SEEDS = list(range(9950, 9960))
HOURS = 12000.0
SAMPLE = 200.0
GEOS = ["chain100", "chain400", "sheet20"]


def setup(geo: str):
    if geo == "sheet20":
        s = 20
        return s * s, grid_adjacency(s), s
    n = 100 if geo == "chain100" else 400
    return n, line_adjacency(n), 1


def run(geo: str, seed: int):
    n, A, unit = setup(geo)
    target = np.full(n, -50.0)
    target[: n // 5] = -20.0
    head, tail = np.arange(0, 5 * unit), np.arange(n - 5 * unit, n)
    c = BioElectricCollective(n=n, seed=seed, adjacency=A,
                              clamp_plasticity="single", **BASE)
    c.set_target(target)
    c.run(10, dt=DT)                      # no clamp, no block: untreated
    hs, ts = [], []
    for _ in range(int(round(HOURS / SAMPLE)) + 1):
        hs.append(float(c.V[head].mean()))
        ts.append(float(c.V[tail].mean()))
        c.run(SAMPLE, dt=DT)
    return hs, ts, float(target.mean())


def _job(j):
    geo, seed = j
    return (geo, *run(geo, seed))


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, [(g, s) for g in GEOS for s in SEEDS], chunksize=1))
    res = {"exploratory": True, "sample_hours": SAMPLE, "hours": HOURS, "arms": {}}
    for geo in GEOS:
        h = np.array([r[1] for r in rows if r[0] == geo]).mean(axis=0)
        t = np.array([r[2] for r in rows if r[0] == geo]).mean(axis=0)
        mean_target = rows[[r[0] for r in rows].index(geo)][3]
        gap = h - t
        half = None
        for i in range(1, len(gap)):
            if gap[i] < gap[0] / 2 <= gap[i - 1]:
                half = i * SAMPLE
                break
        res["arms"][geo] = {
            "head_mV": [round(x, 2) for x in h], "tail_mV": [round(x, 2) for x in t],
            "head_minus_tail_mV": [round(x, 2) for x in gap],
            "gap_halflife_h": half, "spatial_mean_target_mV": mean_target,
            "head_at_end_mV": float(h[-1]), "tail_at_end_mV": float(t[-1])}
        print(f"{geo:9s} head {h[0]:.1f} -> {h[-1]:.1f} mV | tail {t[0]:.1f} -> "
              f"{t[-1]:.1f} mV | gap {gap[0]:.1f} -> {gap[-1]:.1f} mV | "
              f"half-life {half} h | spatial mean of the pattern {mean_target:.1f} mV")
    write_result("exp487_exploratory_untreated_washout.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
