"""exp483 - EXPLORATORY: what makes the rewrite leak away in a 2-D sheet?

Not pre-registered. Follows exp482 (P14R), which found the rewrite holding in
a chain and decaying in a 20x20 sheet. Two candidate causes, separated here:
theta diffusion between cells (mu), and the length of the boundary between
the clamped region and the rest, relative to the region's area.

Run: python -m experiments.exp483_exploratory_leak_mechanism
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.collective import BioElectricCollective
from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result
from experiments.exp482_p14r_dimension import BASE, DT, READ_H, grid_adjacency

S = 20
N = S * S
SEEDS = list(range(9600, 9610))
A2 = grid_adjacency(S)
MEASURED = np.arange(15 * S, N)          # rows 15-19, as in exp482


def run(seed: int, first_row: int, mu: float) -> list[float]:
    target = np.full(N, -50.0)
    target[: 4 * S] = -20.0
    c = BioElectricCollective(n=N, seed=seed, adjacency=A2,
                              clamp_plasticity="single",
                              **{**BASE, "mu_theta": mu})
    c.set_target(target)
    c.run(10, dt=DT)
    c.block_gap_junctions(0.05)
    c.clamp(np.arange(first_row * S, N), -20.0)
    c.run(48.0, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    out, last = [], 0.0
    for t in READ_H:
        if t > last:
            c.run(t - last, dt=DT)
            last = t
        out.append(float(head_likeness(c.V, MEASURED)))
    return out


ARMS = [("mu_0", 15, 0.0), ("mu_half", 15, 0.0075), ("mu_default", 15, 0.015),
        ("mu_double", 15, 0.030), ("rows_10_19", 10, 0.015),
        ("rows_5_19", 5, 0.015)]


def _job(j):
    name, row, mu, seed = j
    return name, run(seed, row, mu)


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, [(*a, s) for a in ARMS for s in SEEDS]))
    res = {"exploratory": True, "read_hours_after_release": READ_H, "arms": {}}
    for name, first_row, mu in ARMS:
        h = np.array([r[1] for r in rows if r[0] == name])
        # clamped cells, and how many of them touch an unclamped cell
        clamped = np.zeros(N, bool)
        clamped[first_row * S:] = True
        edge = int(((A2[clamped][:, ~clamped]).sum(axis=1) > 0).sum())
        res["arms"][name] = {
            "mu_theta": mu, "clamped_cells": int(clamped.sum()),
            "clamped_cells_touching_free_tissue": edge,
            "mean_h": [float(x) for x in h.mean(axis=0)],
            "rewritten_at_200h": int((h[:, READ_H.index(200.0)] > 0.7).sum())}
        m = res["arms"][name]
        print(f"{name:12s} mu {mu:<6} clamped {m['clamped_cells']:>3} "
              f"edge {edge:>3} | mean h " +
              " ".join(f"{t:>4.0f}h {v:.2f}" for t, v in zip(READ_H, m["mean_h"])) +
              f" | 200h {m['rewritten_at_200h']}/10")
    write_result("exp483_exploratory_leak_mechanism.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
