"""exp485 - PRIMARY P14S: does every rewritten patch decay, with a lifetime
that grows as the square of its depth?

Gates frozen in docs/PRIMARIES_ROUND11.md (commit b6ebf50) before this file
ran. Successor of exp482/exp484, which only looked out to 504 h.

Run: python -m experiments.exp485_p14s_patch_lifetime
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from cultivation.bioelectric.collective import BioElectricCollective, line_adjacency
from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result
from experiments.exp482_p14r_dimension import BASE, DT, grid_adjacency

SEEDS = list(range(9800, 9810))
HORIZON_H = 12000.0
SAMPLE_H = 50.0
CLAMP_H = 48.0
ARMS = ([("chain100", d) for d in (5, 10, 15, 25)]
        + [("chain400", d) for d in (5, 10, 15, 25, 40)]
        + [("sheet20", d) for d in (5, 10, 15)])
# the predicted effective diffusion of the slow mode, cells^2 per hour
D_PRED = BASE["eps"] * BASE["g_gap"] / BASE["gamma"] + BASE["mu_theta"]


def setup(geo: str):
    if geo == "sheet20":
        s = 20
        return s * s, grid_adjacency(s), s
    n = 100 if geo == "chain100" else 400
    return n, line_adjacency(n), 1


def run(geo: str, depth: int, seed: int) -> tuple[list[float], list[float]]:
    n, A, unit = setup(geo)
    target = np.full(n, -50.0)
    target[: n // 5] = -20.0
    measured = np.arange(n - 5 * unit, n)
    c = BioElectricCollective(n=n, seed=seed, adjacency=A,
                              clamp_plasticity="single", **BASE)
    c.set_target(target)
    c.run(10, dt=DT)
    c.block_gap_junctions(0.05)
    c.clamp(np.arange(n - depth * unit, n), -20.0)
    c.run(CLAMP_H, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    hs, vs = [float(head_likeness(c.V, measured))], [float(c.V[measured].mean())]
    steps = int(round(HORIZON_H / SAMPLE_H))
    for _ in range(steps):
        c.run(SAMPLE_H, dt=DT)
        hs.append(float(head_likeness(c.V, measured)))
        vs.append(float(c.V[measured].mean()))
    return hs, vs


def crossing(mean_h: list[float], level: float) -> float | None:
    """First time (h) at which the mean curve falls below level, interpolated."""
    for i in range(1, len(mean_h)):
        if mean_h[i] < level <= mean_h[i - 1]:
            span = mean_h[i - 1] - mean_h[i]
            frac = (mean_h[i - 1] - level) / span if span else 0.0
            return (i - 1 + frac) * SAMPLE_H
    return None


def _job(j):
    geo, depth, seed = j
    return geo, depth, run(geo, depth, seed)


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, [(g, d, s) for g, d in ARMS for s in SEEDS],
                           chunksize=1))
    res: dict = {"primary": "P14S", "sample_hours": SAMPLE_H,
                 "horizon_hours": HORIZON_H, "D_predicted": D_PRED, "arms": {}}
    for geo, depth in ARMS:
        hs = np.array([r[2][0] for r in rows if r[0] == geo and r[1] == depth])
        vs = np.array([r[2][1] for r in rows if r[0] == geo and r[1] == depth])
        mean_h = hs.mean(axis=0).tolist()
        t07, t035 = crossing(mean_h, 0.7), crossing(mean_h, 0.35)
        # late-time decay rate of the tail's distance from trunk (-50 mV)
        v = vs.mean(axis=0) + 50.0
        t = np.arange(len(v)) * SAMPLE_H
        fit = (v > 0.5) & (v < 25.0)
        rate = float(-np.polyfit(t[fit], np.log(v[fit]), 1)[0]) if fit.sum() > 3 else float("nan")
        res["arms"][f"{geo}/depth{depth}"] = {
            "mean_h": [round(x, 4) for x in mean_h],
            "t_below_0.7_h": t07, "t_below_0.35_h": t035,
            "ever_below_0.35": bool(min(mean_h) < 0.35),
            "late_decay_rate_per_h": rate,
            "predicted_slowest_mode_rate_per_h": D_PRED * (np.pi / (2 * depth)) ** 2,
            "t07_over_depth_squared": (t07 / depth ** 2) if t07 else None}
        a = res["arms"][f"{geo}/depth{depth}"]
        print(f"{geo:9s} depth {depth:>2} | h0 {mean_h[0]:.2f} "
              f"200h {mean_h[4]:.2f} 504h {mean_h[10]:.2f} "
              f"2000h {mean_h[40]:.2f} 12000h {mean_h[-1]:.2f} | "
              f"T(0.7) {t07} T(0.35) {t035} | T/d2 "
              f"{a['t07_over_depth_squared'] and round(a['t07_over_depth_squared'],2)} | "
              f"rate {rate:.2e} vs predicted {a['predicted_slowest_mode_rate_per_h']:.2e}")

    c4 = [(d, res["arms"][f"chain400/depth{d}"]["t_below_0.7_h"]) for d in (5, 10, 15, 25, 40)]
    slope = float(np.polyfit(np.log([d for d, t in c4]), np.log([t for d, t in c4]), 1)[0]) \
        if all(t for _, t in c4) else float("nan")
    agree = []
    for d in (5, 10, 15):
        a = res["arms"][f"sheet20/depth{d}"]["t_below_0.7_h"]
        b = res["arms"][f"chain400/depth{d}"]["t_below_0.7_h"]
        agree.append(abs(a - b) / b if a and b else float("inf"))
    g = {"G11a": all(v["ever_below_0.35"] for v in res["arms"].values()),
         "G11b": 1.8 <= slope <= 2.2,
         "G11c": max(agree) <= 0.25}
    res.update({"depth_exponent_chain400": slope,
                "sheet_vs_chain_relative_gap": agree,
                "gates": {k: bool(v) for k, v in g.items()},
                "PASS": all(g.values())})
    print(f"depth exponent (chain400) {slope:.3f} | sheet vs chain gaps "
          f"{[round(x,3) for x in agree]}")
    print(" | ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in g.items()),
          f"-> P14S {'PASS' if res['PASS'] else 'FAIL'}")
    write_result("exp485_p14s_patch_lifetime.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
