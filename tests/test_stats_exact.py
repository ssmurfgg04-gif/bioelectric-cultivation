"""Regression tests for the exact/permutation Spearman p-value.

Bug (docs/REVIEW-stats-fixes.md): scipy.stats.spearmanr's p-value is
an asymptotic t approximation; at n=5, rho=1 it returns ~1e-24,
below the smallest attainable exact p (two-sided 2/120, one-sided
1/120). exp4_species deposited that value. `spearman_exact_p` must
never return a p below the attainable permutation minimum.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, ".")

from cultivation.validation.stats import (
    spearman_exact,
    spearman_exact_p,
    spearman_ties,
)


def _brute_two_sided_p(a, b):
    """Independent brute-force exact two-sided p (no ties only)."""
    n = len(a)
    ra = sorted(range(n), key=lambda i: a[i])
    rb = sorted(range(n), key=lambda i: b[i])
    rank_a = [0] * n
    rank_b = [0] * n
    for r, i in enumerate(ra):
        rank_a[i] = r + 1
    for r, i in enumerate(rb):
        rank_b[i] = r + 1
    denom = n * (n * n - 1)

    def rho_of(perm_b):
        d2 = sum((x - y) ** 2 for x, y in zip(rank_a, perm_b))
        return 1 - 6 * d2 / denom

    rho_obs = rho_of(rank_b)
    cnt = tot = 0
    for perm in itertools.permutations(range(1, n + 1)):
        tot += 1
        if abs(rho_of(list(perm))) >= abs(rho_obs) - 1e-12:
            cnt += 1
    return rho_obs, cnt / tot


def test_perfect_n5_exact_p():
    a, b = [1, 2, 3, 4, 5], [10, 20, 30, 40, 50]
    assert spearman_exact_p(a, b) == pytest.approx(2 / 120)  # two-sided
    assert spearman_exact_p(a, b, alternative="greater") == pytest.approx(1 / 120)
    assert spearman_exact_p(a, b, alternative="less") == pytest.approx(1.0)


def test_perfect_reversed_n5_exact_p():
    a, b = [1, 2, 3, 4, 5], [50, 40, 30, 20, 10]
    assert spearman_exact_p(a, b, alternative="less") == pytest.approx(1 / 120)
    assert spearman_exact_p(a, b) == pytest.approx(2 / 120)


def test_exact_matches_brute_force_small_n():
    cases = [
        ([1, 2, 3, 4], [1, 3, 2, 4]),
        ([3, 1, 4, 2, 5], [2, 5, 1, 4, 3]),
        ([10, 40, 20, 60, 30, 50], [6, 1, 5, 2, 4, 3]),
    ]
    for a, b in cases:
        rho_b, p_b = _brute_two_sided_p(a, b)
        out = spearman_exact(a, b)
        assert out["rho"] == pytest.approx(rho_b)
        assert out["p"] == pytest.approx(p_b)


def test_n12_perfect_p_is_two_over_factorial():
    n = 12
    p = spearman_exact_p(list(range(n)), list(range(n)))
    assert p == pytest.approx(2 / math.factorial(n))


def test_rho_matches_spearman_ties_and_spearman_ties_unchanged():
    a, b = [3, 1, 4, 1, 5, 9, 2], [2, 7, 1, 8, 2, 8, 4]
    assert spearman_exact(a, b)["rho"] == pytest.approx(spearman_ties(a, b))


def test_ties_use_seeded_monte_carlo():
    a, b = [1, 2, 3, 4, 5, 6], [1, 1, 2, 3, 3, 6]
    out1 = spearman_exact(a, b, seed=0)
    out2 = spearman_exact(a, b, seed=0)
    assert out1 == out2  # deterministic given seed
    assert "Monte Carlo" in out1["method"]
    assert 0.0 < out1["p"] <= 1.0
    assert out1["rho"] == pytest.approx(spearman_ties(a, b))


def test_invalid_inputs():
    with pytest.raises(ValueError):
        spearman_exact_p([1, 2, 3], [1, 2, 3], alternative="sideways")
    with pytest.raises(ValueError):
        spearman_exact_p([1, 2, 3], [1, 2])
    assert math.isnan(spearman_exact_p([1, 1, 1], [1, 2, 3]))


def test_exp4_deposit_arrays_recompute_to_exact_p():
    """exp4's finite (non-hydra) species: recomputed exact p is sane.

    The stored deposit still carries the superseded asymptotic value
    until the parent integrates the corrected deposit; this test
    guards the recomputation from the deposited arrays (rho must
    also reproduce the deposited rho exactly via scipy's statistic).
    """
    from scipy.stats import spearmanr

    path = Path("results/exp4_species.json")
    data = json.loads(path.read_text())
    finite = [e for e in data["predicted_vs_observed"]
              if isinstance(e["predicted_yr"], (int, float))
              and math.isfinite(e["predicted_yr"])]
    assert len(finite) == 5
    pred = [e["predicted_yr"] for e in finite]
    obs = [e["observed_yr"] for e in finite]
    rho_scipy, _ = spearmanr(pred, obs)
    assert float(rho_scipy) == data["spearman_rho"]
    p_exact = spearman_exact_p(pred, obs)
    assert p_exact == pytest.approx(2 / 120)
    assert p_exact >= 1 / 120
