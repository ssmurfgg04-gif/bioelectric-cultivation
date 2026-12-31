"""exp473 - EXPLORATORY (not a primary): what happens after the clamp ends?

Pezzulo et al. 2021 (doi 10.1098/rstb.2019.0765, Fig. 4) image worms one and
three weeks after a brief ionophore soak: the altered pattern persists, and
the caption says it becomes stronger. Does this model persist, strengthen or
fade over the same period, without any cut? Also deposits how far a 3 h
exposure (Durant et al. 2019) moves theta in the model.

Run: python -m experiments.exp473_exploratory_after_release
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result
from experiments.exp468_p1r_published_equations import DT, TAIL, make

SEEDS = list(range(9500, 9520))
AFTER = [0.0, 20.0, 168.0, 504.0]      # h after release: 0, 20 h, 1 wk, 3 wk


def _job(a):
    hours, seed = a
    c = make(seed)
    c.block_gap_junctions(0.05)
    c.clamp(TAIL, -20.0)
    c.run(hours, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    out, t = [], 0.0
    for goal in AFTER:
        c.run(goal - t, dt=DT)
        t = goal
        out.append([float(c.V[TAIL].mean()), float(c.theta[TAIL].mean()),
                    head_likeness(c.V, TAIL)])
    return out


def main() -> dict:
    res = {"exploratory": True, "hours_after_release": AFTER}
    for hours in (3.0, 48.0):
        with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
            A = np.array(list(ex.map(_job, [(hours, s) for s in SEEDS])))
        d = A[:, 3, 0] - A[:, 2, 0]
        res[f"clamp_{hours:g}h"] = {
            "V_tail_mean": A[:, :, 0].mean(axis=0).tolist(),
            "theta_tail_mean": A[:, :, 1].mean(axis=0).tolist(),
            "h_mean": A[:, :, 2].mean(axis=0).tolist(),
            "V_change_week1_to_week3_mV": float(d.mean()),
            "seeds_more_depolarised_at_week3": int((d > 0).sum())}
        print(hours, "h:", res[f"clamp_{hours:g}h"])
    write_result("exp473_exploratory_after_release.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
