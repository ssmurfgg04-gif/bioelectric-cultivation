"""exp484 - EXPLORATORY: is it the dimension, or the depth of the rewritten
region?

Not pre-registered. exp482 found the rewrite holding in a chain and decaying
in a sheet; exp483 found that mu (theta diffusion) barely matters, while a
deeper clamped block holds. Both geometries are compared here at a matched
measured region (the last 5 cells, or the last 5 rows) and matched clamp
depths, so depth and dimension are separated.

Run: python -m experiments.exp484_exploratory_depth
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.collective import BioElectricCollective, line_adjacency
from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result
from experiments.exp482_p14r_dimension import BASE, DT, READ_H, grid_adjacency

S, SEEDS = 20, list(range(9700, 9710))
DEPTHS = [5, 10, 15, 25]
A_SHEET = grid_adjacency(S)
A_CHAIN = line_adjacency(400)


def run(kind: str, depth: int, seed: int) -> list[float]:
    if kind == "sheet":
        n, A, unit = S * S, A_SHEET, S      # depth counts rows
    else:
        n, A, unit = 400, A_CHAIN, 1        # depth counts cells
    target = np.full(n, -50.0)
    target[: n // 5] = -20.0
    measured = np.arange(n - 5 * unit, n)   # last 5 cells or rows
    c = BioElectricCollective(n=n, seed=seed, adjacency=A,
                              clamp_plasticity="single", **BASE)
    c.set_target(target)
    c.run(10, dt=DT)
    c.block_gap_junctions(0.05)
    c.clamp(np.arange(n - depth * unit, n), -20.0)
    c.run(48.0, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    out, last = [], 0.0
    for t in READ_H:
        if t > last:
            c.run(t - last, dt=DT)
            last = t
        out.append(float(head_likeness(c.V, measured)))
    return out


def _job(j):
    kind, depth, seed = j
    return kind, depth, run(kind, depth, seed)


def main() -> dict:
    jobs = [(k, d, s) for k in ("chain", "sheet") for d in DEPTHS for s in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs, chunksize=1))
    res = {"exploratory": True, "read_hours_after_release": READ_H,
           "note": "measured region is the last 5 cells (chain) or last 5 rows "
                   "(sheet) in every arm; depth is how far the clamped region "
                   "reaches back from the end",
           "arms": {}}
    for kind in ("chain", "sheet"):
        for d in DEPTHS:
            h = np.array([r[2] for r in rows if r[0] == kind and r[1] == d])
            key = f"{kind}/depth{d}"
            res["arms"][key] = {
                "mean_h": [float(x) for x in h.mean(axis=0)],
                "rewritten_at_200h": int((h[:, READ_H.index(200.0)] > 0.7).sum()),
                "rewritten_at_504h": int((h[:, READ_H.index(504.0)] > 0.7).sum())}
            m = res["arms"][key]
            print(f"{key:14s} mean h " +
                  " ".join(f"{t:>4.0f}h {v:.2f}" for t, v in zip(READ_H, m["mean_h"])) +
                  f" | 200h {m['rewritten_at_200h']}/10  504h {m['rewritten_at_504h']}/10")
    write_result("exp484_exploratory_depth.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
