"""exp471 - PRIMARY P6R: the eps*T threshold under the published equations.

Gates frozen in docs/PRIMARIES_ROUND9.md (commit b881868) before this file ran.
Run: python -m experiments.exp471_p6r_eps_time
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import minimize
from scipy.stats import binomtest

from experiments._common import write_result
from experiments.exp468_p1r_published_equations import BASE, make, protocol

EPS_M = [0.5, 0.75, 1.0, 1.5]
TIMES = [3, 6, 12, 16, 24, 32, 40, 48, 64, 96]
SEEDS = list(range(9400, 9420))
PAIRS = [(0.5, 96), (0.75, 64), (1.0, 48), (1.5, 32)]
MARKS = [0.5, 0.7, 0.9]


def _job(a):
    m, T, seed = a
    return protocol(make(seed, eps=BASE["eps"] * m), hours=float(T))[0]


def epsT50(H, mark, rows=None):
    """Logistic fit of (h > mark) on log(eps*T); H is (eps, T, seed)."""
    rows = range(len(EPS_M)) if rows is None else rows
    x = np.array([np.log(BASE["eps"] * EPS_M[i] * T) for i in rows for T in TIMES])
    k = np.array([(H[i, j] > mark).sum() for i in rows for j in range(len(TIMES))], float)
    n = H.shape[2]

    def nll(b):     # centre and log-slope; slope capped for separable data
        z = min(np.exp(b[1]), 200.0) * (x - b[0])
        return np.sum(n * np.logaddexp(0, z) - k * z)
    f = k / n
    start = x[np.argmin(np.abs(f - 0.5))]
    b = min((minimize(nll, [start, s], method="Nelder-Mead") for s in (1.5, 3.0)),
            key=lambda r: r.fun).x
    return float(np.exp(b[0]))


def main() -> dict:
    jobs = [(m, T, s) for m in EPS_M for T in TIMES for s in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        h = list(ex.map(_job, jobs, chunksize=8))
    H = np.array(h).reshape(len(EPS_M), len(TIMES), len(SEEDS))
    cnt = (H > 0.7).sum(axis=2)
    at = lambda m, T: int(cnt[EPS_M.index(m), TIMES.index(T)])
    rng = np.random.default_rng(471)
    thr = {}
    for mark in MARKS:
        boot = [epsT50(H[:, :, rng.integers(0, len(SEEDS), len(SEEDS))], mark)
                for _ in range(500)]
        thr[str(mark)] = {"epsT50": epsT50(H, mark),
                          "ci95": np.percentile(boot, [2.5, 97.5]).tolist(),
                          "per_eps": {str(m): epsT50(H, mark, [i])
                                      for i, m in enumerate(EPS_M)}}
    t7 = thr["0.7"]
    pairs = [at(*q) for q in PAIRS]
    gates = {"G6Ra": min(pairs) >= 18,
             "G6Rb": at(0.5, 48) <= 2 and at(1.5, 48) >= 18,
             "G6Rc": all(abs(v / t7["epsT50"] - 1) <= 0.15
                         for v in t7["per_eps"].values())}
    p = float(binomtest(sum(pairs), 80, 0.5, alternative="greater").pvalue)
    res = {"primary": "P6R", "eps_multipliers": EPS_M, "exposure_hours": TIMES,
           "h": H.tolist(), "rewritten_of_20": cnt.tolist(),
           "matched_pairs": dict(zip(map(str, PAIRS), pairs)),
           "threshold_by_pass_mark": thr, "gates": gates, "p_value": p,
           "PASS": all(gates.values())}
    print("T(h)     ", TIMES)
    for m, row in zip(EPS_M, cnt):
        print(f"eps x{m:<5}", row.tolist())
    for k, v in thr.items():
        print("pass mark h >", k, v)
    print("pairs", pairs, "gates:", gates, f"p={p:.3g} -> P6R", "PASS" if res["PASS"] else "FAIL")
    write_result("exp471_p6r_eps_time.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
