"""exp482 - PRIMARY P14R: does the rewrite persist in a 2-D sheet under the
published equations?

Gates frozen in docs/PRIMARIES_ROUND10.md (commit 35f6198) before this file
ran. Successor of exp481 (Round 7's P14), whose clamp applied eps twice per
step and whose exposure was 24 h.

Run: python -m experiments.exp482_p14r_dimension
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import binomtest

from cultivation.bioelectric.collective import BioElectricCollective, line_adjacency
from cultivation.bioelectric.morphospace import head_likeness
from experiments._common import write_result

DT = 0.1
SEEDS = list(range(9500, 9520))
READ_H = [0.0, 20.0, 50.0, 100.0, 200.0, 504.0]
BASE = {"gamma": 0.25, "g_gap": 0.20, "eps": 0.04, "mu_theta": 0.015,
        "noise_std": 0.30}


def grid_adjacency(s: int) -> np.ndarray:
    A = np.zeros((s * s, s * s))
    for r in range(s):
        for c in range(s):
            i = r * s + c
            if r + 1 < s:
                A[i, i + s] = A[i + s, i] = 1.0
            if c + 1 < s:
                A[i, i + 1] = A[i + 1, i] = 1.0
    return A


def geometry(name: str):
    """(n, adjacency, target, tail index array)."""
    if name == "chain100":
        n = 100
        A = line_adjacency(n)
        head, tail = slice(0, n // 5), np.arange(3 * n // 4, n)
    elif name == "chain400":
        n = 400
        A = line_adjacency(n)
        head, tail = slice(0, n // 5), np.arange(3 * n // 4, n)
    elif name == "sheet20":
        s = 20
        n = s * s
        A = grid_adjacency(s)
        head, tail = slice(0, 4 * s), np.arange(15 * s, n)
    else:
        raise ValueError(name)
    target = np.full(n, -50.0)
    target[head] = -20.0
    return n, A, target, tail


def run_arm(geo: str, seed: int, clamp: bool, hours: float, eps: float,
            half_sheet: bool = False) -> list[float]:
    """Returns h of the measured tail at each time in READ_H after release."""
    n, A, target, tail = geometry(geo)
    c = BioElectricCollective(n=n, seed=seed, adjacency=A,
                              clamp_plasticity="single",
                              **{**BASE, "eps": eps})
    c.set_target(target)
    c.run(10, dt=DT)
    c.block_gap_junctions(0.05)
    if clamp:
        region = np.arange(10 * 20, n) if half_sheet else tail
        c.clamp(region, -20.0)
    c.run(hours, dt=DT)
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    out, last = [], 0.0
    for t in READ_H:
        if t > last:
            c.run(t - last, dt=DT)
            last = t
        out.append(float(head_likeness(c.V, tail)))
    return out


ARMS = (
    [(g, "A48", True, 48.0, 0.04, False) for g in ("chain100", "chain400", "sheet20")]
    + [(g, "A96", True, 96.0, 0.04, False) for g in ("chain100", "chain400", "sheet20")]
    + [(g, "B_block_only", False, 48.0, 0.04, False) for g in ("chain100", "sheet20")]
    + [(g, "C_eps0", True, 48.0, 0.0, False) for g in ("chain100", "sheet20")]
    + [("sheet20", "D_half_clamped", True, 48.0, 0.04, True)]
)


def _job(job):
    geo, arm, clamp, hours, eps, half, seed = job
    return (geo, arm, seed, run_arm(geo, seed, clamp, hours, eps, half))


def main() -> dict:
    jobs = [(*a, s) for a in ARMS for s in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs, chunksize=1))

    res: dict = {"primary": "P14R", "read_hours_after_release": READ_H, "arms": {}}
    at200 = READ_H.index(200.0)
    for geo, arm, *_ in ARMS:
        h = np.array([r[3] for r in rows if r[0] == geo and r[1] == arm])
        res["arms"][f"{geo}/{arm}"] = {
            "h_by_hour": h.tolist(),
            "mean_h": [float(x) for x in h.mean(axis=0)],
            "rewritten_at_200h": int((h[:, at200] > 0.7).sum()),
            "not_rewritten_at_200h": int((h[:, at200] < 0.35).sum()),
        }
        m = res["arms"][f"{geo}/{arm}"]
        print(f"{geo:9s} {arm:14s} mean h " +
              " ".join(f"{t:>5.0f}h {v:.2f}" for t, v in zip(READ_H, m["mean_h"])) +
              f" | rewritten at 200h {m['rewritten_at_200h']}/20")

    g = {
        "G10a": res["arms"]["chain100/A48"]["rewritten_at_200h"] >= 18,
        "G10b": res["arms"]["sheet20/A48"]["rewritten_at_200h"] >= 18,
        "G10c": res["arms"]["sheet20/A96"]["rewritten_at_200h"] >= 18,
        "G10d": all(res["arms"][k]["not_rewritten_at_200h"] >= 18 for k in
                    ("chain100/B_block_only", "sheet20/B_block_only",
                     "chain100/C_eps0", "sheet20/C_eps0")),
    }
    k = res["arms"]["sheet20/A48"]["rewritten_at_200h"]
    res["gates"] = {a: bool(b) for a, b in g.items()}
    res["p_value"] = float(binomtest(k, len(SEEDS), 0.5).pvalue)
    res["PASS"] = all(g.values())
    print(" | ".join(f"{a} {'PASS' if b else 'FAIL'}" for a, b in g.items()),
          f"-> P14R {'PASS' if res['PASS'] else 'FAIL'} (p={res['p_value']:.3g})")
    write_result("exp482_p14r_dimension.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
