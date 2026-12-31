"""exp472 - PRIMARY P11: is the model's mortality Gompertz-shaped?

Gates frozen in docs/PRIMARIES_ROUND9.md (commit b881868) before this file ran.
Run: python -m experiments.exp472_p11_mortality_form
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import binomtest

from cultivation.bioelectric.aging import AgingCohort, AgingParams, hazard_and_fits
from experiments._common import write_result

SEEDS = list(range(9200, 9220))
WINDOWS = {"35-100": (35.0, 100.0), "35-130": (35.0, 130.0), "0-130": (0.0, 130.0)}


def _job(seed):
    s = AgingCohort(K=400, params=AgingParams(), seed=seed).run(
        years=130.0, dt=0.25, record=False)
    ages = np.asarray(s["death_ages"], float)
    out = {}
    for w, (lo, hi) in WINDOWS.items():
        a = ages[ages >= lo].copy()
        a[a > hi] = np.inf
        f = hazard_and_fits(a, hi, entry=lo)["fits"]
        out[w] = {"aic": {k: v["aic"] for k, v in f.items()},
                  "beta": float(np.exp(f["gompertz"]["params"][1]))}
    return out


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_job, SEEDS))
    win = {}
    for w in WINDOWS:
        A = [r[w]["aic"] for r in rows]
        gap = [a["gompertz"] - min(a.values()) for a in A]
        win[w] = {"best_counts": {k: sum(min(a, key=a.get) == k for a in A) for k in A[0]},
                  "gompertz_within_2": int(sum(g <= 2 for g in gap)),
                  "gompertz_aic_gap_mean": float(np.mean(gap)),
                  "gompertz_aic_gap": gap,
                  "beta_mean": float(np.mean([r[w]["beta"] for r in rows])),
                  "beta_sd": float(np.std([r[w]["beta"] for r in rows], ddof=1)),
                  "aic": A}
        print(w, {k: v for k, v in win[w].items() if k not in ("aic", "gompertz_aic_gap")})
    n = win["35-100"]["gompertz_within_2"]
    p = float(binomtest(n, 20, 0.5, alternative="greater").pvalue)
    res = {"primary": "P11", "windows": win, "gates": {"G11": n >= 10},
           "p_value": p, "PASS": n >= 10}
    print(f"G11 {n}/20 p={p:.3g} -> P11", "PASS" if res["PASS"] else "FAIL")
    write_result("exp472_p11_mortality_form.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
