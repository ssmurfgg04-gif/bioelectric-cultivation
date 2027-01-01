"""Regression tests for docs/REVIEW-math-fixes.md (one test per proven fix)."""

from __future__ import annotations

import numpy as np


def test_bio_channel_dead_assignment():
    from cultivation.coding.bio_channel import CHANNEL_PRESETS, corrupt_symbols
    rng = np.random.default_rng(0)
    syms = np.arange(200) % 256
    obs, dead = corrupt_symbols(syms, CHANNEL_PRESETS["aged"], rng)
    assert 0 < int(dead.sum()) < len(syms)   # partial dropout: used to raise
    assert obs.shape == syms.shape
    assert np.all((obs >= 0) & (obs < 256))


def test_ctrnn_jacobian_tau():
    from cultivation.neural.ctrnn import CTRNN
    rng = np.random.default_rng(1)
    W = rng.normal(0, 0.5, (4, 4))
    tau = 2.5
    net = CTRNN(W, tau=tau, noise=0.0, seed=3)
    V0 = rng.normal(0, 0.7, 4)
    net.set_state(V0.copy())

    def f(V):
        return (-V + W @ np.tanh(V)) / tau

    eps = 1e-6
    Jfd = np.column_stack([
        (f(V0 + eps * e) - f(V0 - eps * e)) / (2 * eps) for e in np.eye(4)])
    assert np.max(np.abs(net.jacobian(V0) - Jfd)) < 1e-8


def test_classify_vectorized_interior_class():
    from cultivation.substrate.graph import classify_vectorized
    T = np.array([0., 0, 1, 1, 1, 1])
    r = classify_vectorized(T, np.zeros((6, 6)))
    assert r["class"][3] == 2 and r["class"][4] == 2
    # class array must agree with the masks on a random battery
    rng = np.random.default_rng(0)
    for _ in range(20):
        n = int(rng.integers(4, 15))
        T = rng.integers(0, 3, n).astype(float)
        W = (rng.random((n, n)) > 0.7).astype(float)
        W = np.maximum(W, W.T)
        np.fill_diagonal(W, 0)
        r = classify_vectorized(T, W)
        assert np.all(r["class"][r["boundary"]] == 0)
        assert np.all(r["class"][r["junction"]] == 1)
        assert np.all(r["class"][r["interior"]] == 2)


def test_twoheaded_target_small_n():
    from cultivation.bioelectric.morphospace import twoheaded_target
    assert np.all(twoheaded_target(3) == -50.0)  # h=0: t[-0:] would fill all
    t = twoheaded_target(10)
    assert t[0] == -20.0 and t[-1] == -20.0 and t[5] == -50.0


def test_sheet_laplacian_boundaries():
    from cultivation.bioelectric.sheet import BioelectricSheet
    rng = np.random.default_rng(0)
    for h, w in [(5, 4), (2, 2), (1, 4), (4, 1), (3, 7)]:
        sh = BioelectricSheet(h=h, w=w, seed=0)
        f = rng.normal(size=(h, w))
        brute = np.zeros_like(f)
        for i in range(h):
            for j in range(w):
                nb = []
                if i > 0:
                    nb.append(f[i - 1, j])
                if i < h - 1:
                    nb.append(f[i + 1, j])
                if j > 0:
                    nb.append(f[i, j - 1])
                if j < w - 1:
                    nb.append(f[i, j + 1])
                brute[i, j] = sum(nb) - len(nb) * f[i, j]
        assert np.allclose(sh._lap(f), brute), (h, w)


def test_lightcone_pulse_duration():
    from cultivation.cognitive.lightcone import measure_lightcone
    r0 = measure_lightcone(seed=0, n=30, pulse_hours=0.0, total_hours=6.0,
                           dt=0.1, pulse_v=0.0)
    assert np.max(np.abs(r0["final_influence"])) == 0.0  # no pulse, no influence
    r2 = measure_lightcone(seed=0, n=30, pulse_hours=2.0, total_hours=6.0,
                           dt=0.1, pulse_v=0.0)
    assert np.max(np.abs(r2["final_influence"])) > 1.0


def _small_fidelity_cohort(t=0.0, clock_offset=0.0):
    from cultivation.bioelectric.aging import AgingParams
    from cultivation.bioelectric.fidelity import FidelityAgingCohort
    p = AgingParams(n_cells=24, target0=np.full(24, -40.0), kappa_noise=0.0,
                    lambda_gap=0.05, gamma=0.25, eps=0.0, mu_theta=0.0,
                    theta_drift=0.0, seed_rate=0.0, h_sys=0.0, h_inflam=0.0,
                    mortality_k=0.0)
    ch = FidelityAgingCohort(K=3, params=p, seed=7, jump_rate=0.0)
    ch.t = t
    ch.clock_offset[:] = clock_offset
    ch.V[:] = np.linspace(-45, -35, 24)
    ch.theta[:] = np.linspace(-44, -36, 24)
    ch.senesced[:] = False
    ch.alive[:] = True
    ch.rng = np.random.default_rng(99)
    return ch


def test_design_schedule_fires_once_per_period():
    import cultivation.bioelectric.fidelity as F
    from cultivation.inverse.design import (HAND_CODEC, decode_policy,
                                            policy_intervention)
    orig = F.FidelityCodec.maintain
    calls = []
    def counting(self, cohort, preset, mode="codec", alloc=None):
        calls.append(round(float(cohort.t), 3))
        return orig(self, cohort, preset, mode, alloc)
    F.FidelityCodec.maintain = counting
    try:
        pol = decode_policy(HAND_CODEC)
        ch = _small_fidelity_cohort()
        intervene, _ = policy_intervention(
            pol, n_cells=24,
            age_preset=lambda t: {"meas_noise_mV": 1.0, "dropout": 0.0,
                                  "symbol_err": 0.0})
        for tt in [30.0, 30.25, 30.5, 35.0, 35.25]:
            ch.t = tt
            intervene(tt, ch)
        assert calls == [30.0, 35.0], calls
    finally:
        F.FidelityCodec.maintain = orig


def test_fidelity_gap_clock_offset():
    a = _small_fidelity_cohort(t=10.0, clock_offset=10.0)
    a.step(0.25)
    b = _small_fidelity_cohort(t=0.0, clock_offset=0.0)
    b.step(0.25)
    # rejuvenated clock (effective age 0) must reproduce the t=0 trajectory
    assert np.max(np.abs(a.V - b.V)) < 1e-12


def test_latching_pin_uses_updated_deviation():
    from cultivation.bioelectric.aging import AgingParams
    from cultivation.bioelectric.fidelity import LatchingAgingCohort
    p = AgingParams(n_cells=24, target0=np.full(24, -40.0), kappa_noise=0.0,
                    lambda_gap=0.0, gamma=0.0, eps=0.0, mu_theta=0.0,
                    theta_drift=0.0, seed_rate=0.0, h_sys=0.0, h_inflam=0.0,
                    mortality_k=0.0, sigma0=0.0)
    ch = LatchingAgingCohort(K=2, params=p, seed=5, jump_rate=0.0)
    ch.theta[:] = -30.0
    ch.theta_anchor[:] = -40.0
    ch.V[:] = -30.0
    ch.senesced[:] = False
    ch.rng = np.random.default_rng(3)
    dt = 0.25
    g = np.full(ch.K, 0.92 * ch.p.g0)   # gap_frac .92: dz_eff .4, k_eff 4/yr
    ch._integrate(dt, g, np.zeros(ch.K))
    new_dev = 10.0 * np.exp(-20.0 * dt)
    anchor_new = -30.0 - new_dev
    theta_expected = anchor_new + new_dev * np.exp(-4.0 * dt)
    assert np.allclose(ch.theta_anchor, anchor_new)
    assert np.allclose(ch.theta, theta_expected)


def test_backward_gradient_extrapolation():
    from cultivation.bioelectric.collective import BioElectricCollective
    pat = -50 + 0.3 * np.arange(30)
    for direction, order in [("forward", list(range(10, 15))),
                             ("backward", list(range(14, 9, -1)))]:
        c = BioElectricCollective(n=30, seed=0, noise_std=0.0, theta_drift=0.0)
        c.theta[:] = pat
        c.V[:] = pat
        c.regrow(slice(10, 15), direction=direction, length_gradient=1.0,
                 noise=0.0, cell_period=0.8, dt=0.1)
        got = [c.theta[i] for i in order]
        exp = [pat[i] for i in order]
        assert np.allclose(got, exp, atol=0.02), (direction, got, exp)


def test_partition_check_weighted_edges():
    from cultivation.compiler.anatomy import (AnatomySpec, Zone,
                                              substrate_partition_check)
    spec = AnatomySpec(zones=[Zone(0, 0.5, -20, "head")])
    A = np.zeros((4, 4))
    for i in range(3):
        A[i, i + 1] = A[i + 1, i] = 5.0
    r = substrate_partition_check(spec, A)
    assert r["total_edges"] == 3 and r["crossing_edges"] == 1
    assert abs(r["boundary_to_volume"] - 1 / 3) < 1e-4
    assert r["substrate_compilable"] is False


def test_linearized_phi_uses_expm():
    import cultivation.information.phi as PHI
    from scipy.linalg import expm
    captured = {}
    orig = PHI.phi_integration
    def fake(A, Q):
        captured["A"] = np.array(A, float)
        return {"phi": 0.0}
    PHI.phi_integration = fake
    try:
        J = np.diag([-1.0, -2.0, -0.5])
        PHI.linearized_phi(J, dt=0.1)
        assert np.allclose(captured["A"], expm(0.1 * J), atol=1e-12)
        assert np.allclose(np.diag(captured["A"]),
                           np.exp(0.1 * np.diag(J)), atol=1e-12)
    finally:
        PHI.phi_integration = orig


def test_gf_poly_convention_descending():
    from cultivation.coding.gf256 import gf_mul, poly_eval, poly_mul
    a, b, x = 3, 5, 7
    p = poly_mul([1, a], [1, b])
    assert poly_eval(p, x) == gf_mul(x ^ a, x ^ b)


def test_connectome_loader_cook_columns():
    import os
    from cultivation.neural.connectome import DATA_DIR, load_celegans_gap_junctions
    if not os.path.exists(os.path.join(DATA_DIR, "herm_full_edgelist.csv")):
        return  # data-dependent: Cook file not vendored in this checkout
    A, names = load_celegans_gap_junctions()
    # Cook electrical subgraph (the old column swap silently fell back to
    # the 271-node OpenWorm network instead)
    assert A.shape == (443, 443)
    assert int((A > 0).sum()) // 2 == 1345
    assert np.allclose(A, A.T)
    i, j = names.index("PVPL"), names.index("hyp")
    assert A[i, j] == 44.0  # mirrored reports 47 and 41 -> mean, not sum 88


def test_clamped_eps_double_application_characterization():
    # Characterization (exp465 audit): clamped cells receive the eps
    # theta-update TWICE per step (toward pre-clamp V, then toward the
    # forced voltage), i.e. effective rate 2*eps. This is corpus-defining
    # semantics since the file's creation commit; changing it would
    # invalidate clamp-based deposits. Pin the behavior so any future
    # change is a deliberate, visible decision.
    from cultivation.bioelectric.collective import BioElectricCollective

    def make(clamped):
        c = BioElectricCollective(n=5, gamma=0.0, g_gap=0.0, eps=0.1,
                                  mu_theta=0.0, noise_std=0.0,
                                  theta_drift=0.0, seed=0)
        c.theta[:] = -50.0
        c.V[:] = -50.0
        if clamped:
            c.clamps = {0: -20.0}
        return c

    held = make(False)      # V[0] held at -20 manually: single eps term/step
    clamped = make(True)    # clamp path: eps term twice/step
    held.V[0] = -20.0
    for _ in range(2):
        held.step(0.25)
        held.V[0] = -20.0   # re-hold after step (no clamp code ran)
        clamped.step(0.25)
    # held: -50 + 0.75 + 0.73125 (single application)
    assert abs(held.theta[0] - (-48.51875)) < 1e-9
    # clamped: second application uses post-first-update theta
    #   step1: -49.25 ; step2: +0.73125 (pre-clamp V) +0.71296875 (forced V)
    assert abs(clamped.theta[0] - (-47.80578125)) < 1e-9
    assert clamped.theta[0] > held.theta[0]


def test_clamp_plasticity_single_matches_published_equation():
    # Round 9: clamp_plasticity="single" is dtheta/dt = eps*(V_clamp - theta)
    # while clamped, once per step, so after N Euler steps the distance to
    # the clamp voltage is (1 - eps*dt)^N of what it was.
    from cultivation.bioelectric.collective import BioElectricCollective

    kw = dict(n=5, gamma=0.0, g_gap=0.0, eps=0.04, mu_theta=0.0,
              noise_std=0.0, theta_drift=0.0, seed=0)
    c = BioElectricCollective(clamp_plasticity="single", **kw)
    c.theta[:] = -50.0
    c.V[:] = -50.0
    c.clamp(slice(0, 1), -20.0)
    c.run(24, dt=0.1)
    assert abs(c.theta[0] - (-20.0 - 30.0 * (1 - 0.004) ** 240)) < 1e-9
    assert c.V[0] == -20.0
    # the legacy default is unchanged and moves about twice as far in log terms
    d = BioElectricCollective(**kw)
    d.theta[:] = -50.0
    d.V[:] = -50.0
    d.clamp(slice(0, 1), -20.0)
    d.run(24, dt=0.1)
    assert abs(d.theta[0] - (-20.0 - 30.0 * (1 - 0.004) ** 479)) < 1e-9
    try:
        BioElectricCollective(clamp_plasticity="other", **kw)
    except ValueError:
        pass
    else:
        raise AssertionError("unknown clamp_plasticity must be rejected")


def test_p2r_schedule_fires_once_per_visit():
    # Round 9 (audit A21): exp449's window test was true at t and t + dt, so
    # "13 visits" were 28. exp469 must fire exactly 13 times.
    import numpy as np
    from experiments.exp449_p2_maintenance import DT, YEARS
    from experiments.exp469_p2r_matched_dose import Arm, VISITS, visit_index

    times = np.arange(1, int(YEARS / DT) + 1) * DT
    hits = [float(t) for t in times if visit_index(t) is not None]
    assert hits == VISITS and len(hits) == 13
    old = [t for t in times if t > 47 and abs((t - 48.0) % 4.0) < 0.26 and t < 100.5]
    assert len(old) == 28

    class Cohort:   # two people: 5 and 0 senesced cells at 48
        K = 2

        def __init__(self):
            self.theta0 = np.zeros(8)
            self.theta = np.ones((2, 8))
            self.V = np.ones((2, 8))
            self.alive = np.ones(2, bool)
            self.senesced = np.zeros((2, 8), bool)
            self.senesced[0, :5] = True

    def run(mode):
        arm, c = Arm(mode, 0.1, "budget"), Cohort()
        for t in times:
            arm(t, c)
            if t >= 60:         # new cells after 48 never raise the allowance
                c.senesced[:] = True
        return arm

    once, spread = run("once"), run("sustained")
    assert (once.applications, once.cells) == (1, 5)
    assert (spread.applications, spread.cells) == (13, 5)
    assert list(spread.used) == [5, 0]


def test_common_pin_restore_floor():
    # Parameterized lift (experiments._common): identical semantics to the
    # 17 copy-pasted pin_floor/restore_floor originals.
    import types

    from experiments._common import pin_floor, restore_floor, snapshot_floor

    m1 = types.ModuleType("fake_a")
    m1.NEURAL_SPEC_MIN = -60.0
    m2 = types.ModuleType("fake_b")  # no attribute: must be skipped
    m3 = types.ModuleType("fake_c")
    m3.NEURAL_SPEC_MIN = -45.0
    modules = (m1, m2, m3)

    save = snapshot_floor(modules)
    assert save == {"fake_a": -60.0, "fake_b": None, "fake_c": -45.0}
    pin_floor(modules, -35.0, save)
    assert m1.NEURAL_SPEC_MIN == -35.0 and m3.NEURAL_SPEC_MIN == -35.0
    assert not hasattr(m2, "NEURAL_SPEC_MIN")
    # re-pin must not overwrite the original snapshot
    pin_floor(modules, -30.0, save)
    assert save["fake_a"] == -60.0
    restore_floor(modules, save)
    assert m1.NEURAL_SPEC_MIN == -60.0 and m3.NEURAL_SPEC_MIN == -45.0
