"""exp475 - EXPLORATORY (not a primary): the voltage/duration trade-off.

If the clamp works by moving theta, the exposure needed at clamp voltage Vc is
    eps * T50 = ln((Vc - theta0) / (Vc - theta_c)),
with theta0 = -50 mV and theta_c the target the tail must reach. theta_c is
taken from P6R (exp471, pass mark h > 0.7, Vc = -20 mV) and nothing is fitted
here, so the other voltages are a check of the formula.

Run: python -m experiments.exp475_exploratory_voltage_duration
"""
from __future__ import annotations

import json
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from experiments._common import RESULTS_DIR, write_result
from experiments.exp468_p1r_published_equations import BASE, make, protocol

SEEDS = list(range(9700, 9710))
VOLTS = [-25.0, -22.5, -20.0, -15.0, -10.0, -5.0, 0.0]
TIMES = [6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 28, 32, 36, 40, 44, 48, 56, 64, 80, 96]


def _job(a):
    v, T, s = a
    return protocol(make(s), clamp_v=v, hours=float(T))[0]


def main() -> dict:
    with open(os.path.join(RESULTS_DIR, "exp471_p6r_eps_time.json")) as f:
        x20 = json.load(f)["threshold_by_pass_mark"]["0.7"]["epsT50"]
    theta_c = -20.0 - 30.0 * np.exp(-x20)
    jobs = [(v, T, s) for v in VOLTS for T in TIMES for s in SEEDS]
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        h = np.array(list(ex.map(_job, jobs, chunksize=8)))
    frac = (h.reshape(len(VOLTS), len(TIMES), len(SEEDS)) > 0.7).mean(axis=2)
    rows = {}
    for v, f in zip(VOLTS, frac):
        i = int(np.argmax(f >= 0.5))
        T50 = (None if f.max() < 0.5 or i == 0 else
               float(np.interp(0.5, f[i - 1:i + 1], TIMES[i - 1:i + 1])))
        pred = float(np.log((v + 50.0) / (v - theta_c)) / BASE["eps"])
        rows[str(v)] = {"T50_measured_h": T50, "T50_formula_h": pred,
                        "fraction_rewritten": f.tolist()}
        print(f"{v:6.1f} mV  measured {T50 if T50 is None else round(T50, 1)} h"
              f"  formula {pred:.1f} h")
    res = {"exploratory": True, "theta_c_mV": float(theta_c), "exposure_hours": TIMES,
           "by_voltage": rows}
    print("theta_c", round(float(theta_c), 2))
    write_result("exp475_exploratory_voltage_duration.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
