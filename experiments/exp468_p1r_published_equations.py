"""exp468 - PRIMARY P1R: target memory under the published equations.

Gates frozen in docs/PRIMARIES_ROUND9.md (commit b881868) before this file ran.
Successor of exp448, whose clamp applied eps twice per step.
Run: python -m experiments.exp468_p1r_published_equations
"""
from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import binomtest

from cultivation.bioelectric.collective import BioElectricCollective
from cultivation.bioelectric.morphospace import head_likeness, wildtype_target
from experiments._common import write_result

N, DT, T_CLAMP = 100, 0.1, 48.0
SEEDS = list(range(9100, 9120))
TAIL, CUT = slice(3 * N // 4, N), slice(85, 100)
DOSES = [float(v) for v in np.arange(-40.0, -9.9, 2.5)]
BASE = {"gamma": 0.25, "g_gap": 0.20, "eps": 0.04, "mu_theta": 0.015,
        "noise_std": 0.30}


def make(seed: int, **kw) -> BioElectricCollective:
    c = BioElectricCollective(n=N, seed=seed, clamp_plasticity="single",
                              **{**BASE, **kw})
    c.set_target(wildtype_target(N))
    c.run(10, dt=DT)
    return c


def protocol(c, clamp_v=-20.0, hours=T_CLAMP, rounds=2, gj=0.05,
             copy_theta=True, settle=15.0):
    """Clamp, release, cut and regrow. Returns (h, tail theta at release)."""
    c.block_gap_junctions(gj)
    if clamp_v is not None:
        c.clamp(TAIL, clamp_v)
    c.run(hours, dt=DT)
    theta = float(c.theta[TAIL].mean())
    c.restore_gap_junctions(1.0)
    c.release_clamps()
    c.run(20, dt=DT)
    for _ in range(rounds):
        c.amputate(CUT, wound_voltage=-30.0, blastema_theta=-40.0)
        if copy_theta:
            c.regrow(CUT, cell_period=0.8, dt=DT, noise=0.6)
        c.run(settle, dt=DT)
    return head_likeness(c.V, TAIL), theta


def _seed_job(s):
    p = protocol
    out = {"A": p(make(s)), "A24": p(make(s), hours=24.0),
           "B": p(make(s), clamp_v=None), "C_eps0": p(make(s, eps=0.0)),
           "E_no_block": p(make(s), gj=1.0),
           "F_no_copy": p(make(s), copy_theta=False),
           "G_eps_eq_gamma": p(make(s, eps=0.25), hours=7.7),
           "G_eps_4gamma": p(make(s, eps=1.0), hours=1.9),
           "H_rounds1": p(make(s), rounds=1),
           "H_rounds5": p(make(s), rounds=5),
           "H_rounds10": p(make(s), rounds=10),
           "H_14days": p(make(s), settle=336.0)}
    return out, [p(make(s), clamp_v=v, rounds=1)[0] for v in DOSES]


def main() -> dict:
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 1) as ex:
        rows = list(ex.map(_seed_job, SEEDS))
    arms = {}
    for a in rows[0][0]:
        h = np.array([r[0][a][0] for r in rows])
        arms[a] = {"h": h.tolist(), "rewritten": int((h > 0.7).sum()),
                   "not_rewritten": int((h < 0.35).sum()),
                   "mean_h": float(h.mean()),
                   "theta_release_mean": float(np.mean([r[0][a][1] for r in rows]))}
    D = np.array([r[1] for r in rows])
    m = D.mean(axis=0)
    x = np.array(DOSES)
    lin = (m > 0.02) & (m < 0.98)
    slope, icpt = np.polyfit(x[lin], m[lin], 1)
    dev = np.abs(m[lin] - (slope * x[lin] + icpt))
    r = {a: v["rewritten"] for a, v in arms.items()}
    gates = {"G1Ra": r["A"] >= 18, "G1Rb": r["A24"] <= 2,
             "G1Rc": arms["B"]["not_rewritten"] >= 18,
             "G1Rd": r["E_no_block"] >= 18, "G1Re": r["F_no_copy"] <= 2,
             "G1Rf": min(r["G_eps_eq_gamma"], r["G_eps_4gamma"]) >= 18,
             "G1Rg": bool(dev.max() <= 0.03)}
    p = float(binomtest(r["A"], 20, 0.5, alternative="greater").pvalue)
    fade = np.array(arms["A"]["h"]) - np.array(arms["H_rounds10"]["h"])
    idx = np.random.default_rng(468).integers(0, len(fade), (10000, len(fade)))
    res = {"primary": "P1R", "arms": arms, "doses_mV": DOSES,
           "dose_h": D.tolist(), "dose_mean_h": m.tolist(),
           "dose_rewritten": (D > 0.7).sum(axis=0).tolist(),
           "dose_linear": {"slope_per_mV": float(slope), "intercept": float(icpt),
                           "doses_used": x[lin].tolist(),
                           "max_abs_deviation": float(dev.max()),
                           "half_effect_mV": float((0.5 - icpt) / slope)},
           "fade_2_to_10_rounds": {
               "mean": float(fade.mean()),
               "ci95": np.percentile(fade[idx].mean(axis=1), [2.5, 97.5]).tolist()},
           "gates": gates, "p_value": p,
           "PASS": bool(gates["G1Ra"] and gates["G1Rc"])}
    for a, v in arms.items():
        print(f"{a:16s} rewritten {v['rewritten']:2d}/20  h<.35 {v['not_rewritten']:2d}/20"
              f"  mean h {v['mean_h']:.3f}  theta {v['theta_release_mean']:.1f}")
    print("dose:", [f"{d:g}:{v:.3f}" for d, v in zip(DOSES, m)])
    print("linear:", res["dose_linear"], "fade:", res["fade_2_to_10_rounds"])
    print("gates:", gates, f"p={p:.3g} -> P1R {'PASS' if res['PASS'] else 'FAIL'}")
    write_result("exp468_p1r_published_equations.json", res, seeds=SEEDS)
    return res


if __name__ == "__main__":
    main()
