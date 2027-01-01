"""exp486 - EXPLORATORY: does a patch that covers most of the tissue decay at
all?

Not pre-registered. exp485 found every small patch decaying with a lifetime
that grows as the square of its depth, but two sheet arms never decayed: there
the clamp had covered half and three quarters of the tissue, leaving almost no
un-rewritten trunk. This asks whether that is about the fraction rewritten,
not about the geometry, by doing the same thing in a chain.

Run: python -m experiments.exp486_exploratory_patch_fraction
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.collective import BioElectricCollective, line_adjacency
from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result
from experiments.exp482_p14r_dimension import BASE, DT
from experiments.exp485_p14s_patch_lifetime import (CLAMP_H, HORIZON_H,
                                                    SAMPLE_H, crossing)

N, SEEDS = 400, list(range(9900, 9910))
DEPTHS = [40, 100, 200, 300]       # 10%, 25%, 50%, 75% of the chain
A = line_adjacency(N)


def run(depth: int, seed: int) -> list[float]:
    target = np.full(N, -50.0)
    target[: N // 5] = -20.0
    measured = np.arange(N - 5, N)
    c = BioElectricCollective(n=N, seed=seed, adjacency=A,
                              clamp_plasticity="single", **BASE)
    c.set_target(target)
    c.run(10, dt=DT)
    c.block_gap_junctions(0.05)
    c.clamp(np.arange(N - depth, N), -20.0)
    c.run(CLAMP_H, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    hs = [float(head_likeness(c.V, measured))]
    for _ in range(int(round(HORIZON_H / SAMPLE_H))):
        c.run(SAMPLE_H, dt=DT)
        hs.append(float(head_likeness(c.V, measured)))
    return hs


def _job(j):
    d, s = j
    return d, run(d, s)


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, [(d, s) for d in DEPTHS for s in SEEDS],
                           chunksize=1))
    res = {"exploratory": True, "n_cells": N, "sample_hours": SAMPLE_H,
           "horizon_hours": HORIZON_H, "arms": {}}
    for d in DEPTHS:
        h = np.array([r[1] for r in rows if r[0] == d]).mean(axis=0).tolist()
        t07 = crossing(h, 0.7)
        res["arms"][f"depth{d}"] = {
            "rewritten_fraction": d / N, "mean_h": [round(x, 4) for x in h],
            "h_at_12000h": h[-1], "t_below_0.7_h": t07,
            "t07_over_depth_squared": (t07 / d ** 2) if t07 else None}
        print(f"depth {d:>3} ({d/N:.0%} of the tissue) | 200h {h[4]:.2f} "
              f"2000h {h[40]:.2f} 12000h {h[-1]:.2f} | T(0.7) "
              f"{t07 and round(t07)} | T/d2 "
              f"{res['arms'][f'depth{d}']['t07_over_depth_squared'] and round(res['arms'][f'depth{d}']['t07_over_depth_squared'],2)}")
    write_result("exp486_exploratory_patch_fraction.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
