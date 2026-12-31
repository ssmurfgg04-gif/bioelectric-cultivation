"""exp470 - PRIMARY P5R: what does the memory threshold depend on?

Gates frozen in docs/PRIMARIES_ROUND9.md (commit b881868) before this file ran.
Run: python -m experiments.exp470_p5r_threshold_control
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import binomtest

from experiments._common import write_result
from experiments.exp468_p1r_published_equations import BASE, make, protocol

SEEDS = list(range(9300, 9310))
SCALES = [0.5, 2 ** -0.5, 2 ** 0.5, 2.0]
GAMMA_SCALES = [0.125, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
JOINT = [0.25, 0.5, 1.0, 2.0]


def _job(a):
    kind, key, scale, seed = a
    kw = ({k: BASE[k] * scale for k in ("eps", "gamma")} if kind == "joint"
          else {key: BASE[key] * scale})
    return kind, key, scale, seed, protocol(make(seed, **kw))[0]


def main() -> dict:
    cells = ([("sweep", p, s) for p in BASE for s in SCALES]
             + [("gamma", "gamma", s) for s in GAMMA_SCALES]
             + [("joint", "eps+gamma", s) for s in JOINT])
    jobs = [(*c, sd) for c in cells for sd in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, jobs, chunksize=4))
    out = {k: {} for k in ("sweep", "gamma", "joint")}
    for kind, key, s in cells:
        h = [r[4] for r in rows if r[:3] == (kind, key, s)]
        out[kind][f"{key}@{s:.3g}"] = {"rewritten": int(sum(x > 0.7 for x in h)),
                                       "mean_h": float(np.mean(h)), "h": h}
    for s in GAMMA_SCALES:
        out["gamma"][f"gamma@{s:.3g}"]["eps_over_gamma"] = (
            BASE["eps"] / (BASE["gamma"] * s))
    non_eps = [v["rewritten"] for k, v in out["sweep"].items() if not k.startswith("eps")]
    gates = {"G5Ra": min(non_eps) >= 8,
             "G5Rb": min(v["rewritten"] for v in out["gamma"].values()) >= 8,
             "G5Rc": out["joint"]["eps+gamma@0.5"]["rewritten"] <= 2
             and out["joint"]["eps+gamma@1"]["rewritten"] >= 8}
    p = float(binomtest(sum(non_eps), 160, 0.5, alternative="greater").pvalue)
    res = {"primary": "P5R", **out, "gates": gates, "p_value": p,
           "PASS": all(gates.values())}
    for kind in out:
        print(kind, {k: f"{v['rewritten']}/10 h{v['mean_h']:.2f}" for k, v in out[kind].items()})
    print("gates:", gates, f"p={p:.3g} -> P5R", "PASS" if res["PASS"] else "FAIL")
    write_result("exp470_p5r_threshold_control.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
