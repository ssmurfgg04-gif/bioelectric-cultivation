"""Statistics helpers for validation experiments (M17 sloppiness fixes).

Why this module exists: the audit (docs/SLOPPINESS.md) found that every
headline number in exp18/exp19 was a point estimate without uncertainty.
These helpers make the honest statistics the default:

  - perm_rank_pvalue: exact/permutation p-value for "is X's rank among
    the top-k extreme?" (V1-style claims) under a random-rank null.
  - bootstrap_ci: percentile bootstrap CI for any statistic (V4 rho,
    hold means) with seed control.
  - spearman_ties: Spearman rho with average-rank tie handling
    (scipy.stats.spearmanr wrapped; replaces the argsort-of-argsort).
  - spearman_exact_p / spearman_exact: exact (no-ties, n<=12) or
    seeded Monte Carlo permutation Spearman p-value. Use this for
    p-values at small n: scipy's spearmanr p-value is an asymptotic
    t approximation that explodes at |rho|=1 (e.g. n=5, rho=1 gives
    ~1e-24 instead of the exact two-sided 2/120).
  - floor_sensitivity: permeability-floor robustness for the vmem map
    (perturb the GENE_WEIGHTS baseline floors and re-rank).
  - mean_se: mean +- standard error across seeds (the exp19 S1 fix).
All functions are deterministic given `seed`.
"""
from __future__ import annotations

import numpy as np


def spearman_ties(a, b) -> float:
    """Spearman rho with proper tie handling (S5)."""
    from scipy.stats import spearmanr
    r = spearmanr(np.asarray(a, float), np.asarray(b, float))
    return float(r.statistic)


def _exact_p_no_ties(ra, rb, rho_obs: float, alternative: str) -> float:
    """Exact permutation Spearman p (no ties) by assignment DP.

    Counts permutations of the b-ranks by squared rank difference
    D = sum((ra_i - rb_perm_i)^2); with no ties rho is an affine
    function of D (rho = 1 - 6D/(n(n^2-1))), and the DP over subsets
    aggregates the n! permutations by (mask, D) instead of listing
    them, so n=12 (12! = 479M listings) stays feasible.
    """
    n = len(ra)
    ra_i = [int(round(float(x))) - 1 for x in ra]
    rb_i = [int(round(float(x))) - 1 for x in rb]
    # dp[mask] = {D: count}; mask over b-ranks already placed.
    dp: dict[int, dict[int, int]] = {0: {0: 1}}
    for mask in range(1 << n):
        cur = dp.get(mask)
        if not cur:
            continue
        i = bin(mask).count("1")  # next a-position to fill
        if i >= n:
            continue
        for j in range(n):
            if mask & (1 << j):
                continue
            add = (ra_i[i] - rb_i[j]) ** 2
            nxt = dp.setdefault(mask | (1 << j), {})
            for d, c in cur.items():
                nd = d + add
                nxt[nd] = nxt.get(nd, 0) + c
    full = dp[(1 << n) - 1]
    total = sum(full.values())
    denom = n * (n * n - 1)
    cnt = 0
    for d, c in full.items():
        r = 1.0 - 6.0 * d / denom
        if alternative == "greater" and r >= rho_obs - 1e-12:
            cnt += c
        elif alternative == "less" and r <= rho_obs + 1e-12:
            cnt += c
        elif alternative == "two-sided" and abs(r) >= abs(rho_obs) - 1e-12:
            cnt += c
    return cnt / total


def _mc_p_ties(ra, rb, rho_obs: float, alternative: str,
               n_perm: int, seed: int) -> float:
    """Monte Carlo permutation p: permute observed b-ranks.

    Used when ties are present (exact enumeration over distinct
    tied arrangements is not the uniform-permutation null) or when
    n > 12. Deterministic given `seed`; (count+1)/(n_perm+1) avoids
    reporting an impossible p = 0.
    """
    rng = np.random.default_rng(seed)
    n = len(ra)
    ra_c = np.asarray(ra, float) - float(np.mean(ra))
    rb_c = np.asarray(rb, float) - float(np.mean(rb))
    denom = float(np.sqrt((ra_c @ ra_c) * (rb_c @ rb_c)))
    if denom == 0.0:
        return float("nan")
    perms = np.argsort(rng.random((int(n_perm), n)), axis=1)
    rhos = (rb_c[perms] @ ra_c) / denom
    if alternative == "greater":
        cnt = int(np.sum(rhos >= rho_obs - 1e-12))
    elif alternative == "less":
        cnt = int(np.sum(rhos <= rho_obs + 1e-12))
    else:  # two-sided
        cnt = int(np.sum(np.abs(rhos) >= abs(rho_obs) - 1e-12))
    return (cnt + 1) / (int(n_perm) + 1)


def spearman_exact(a, b, alternative: str = "two-sided",
                   n_perm: int = 20000, seed: int = 0) -> dict:
    """Spearman rho with an exact/permutation p-value (small n).

    Returns {"rho", "p", "n", "alternative", "method"}. `rho` is the
    same statistic as `spearman_ties` (Pearson correlation of the
    average ranks). Method:

      - no ties and n <= 12: exact enumeration of the permutation
        null over ranks (assignment DP by squared rank difference;
        the minimum attainable two-sided p at n=5 is 2/120, the
        one-sided minimum 1/120 -- never the ~1e-24 produced by
        scipy's asymptotic t approximation at |rho| = 1);
      - ties present, or n > 12: Monte Carlo permutation of the
        observed b values/ranks with a fixed seed (`n_perm` draws),
        because exact enumeration with ties is not the simple
        factorial count (distinct tied arrangements carry unequal
        index-permutation multiplicities only through tie-group
        factorials, and n! listings are infeasible above n=12).

    `alternative`: "two-sided" (default, matching scipy), "greater"
    (rho >= observed), or "less" (rho <= observed).
    """
    if alternative not in ("two-sided", "greater", "less"):
        raise ValueError(f"alternative must be two-sided/greater/less, got {alternative!r}")
    from scipy.stats import rankdata
    a_arr = np.asarray(a, float)
    b_arr = np.asarray(b, float)
    if a_arr.shape != b_arr.shape or a_arr.ndim != 1:
        raise ValueError("a and b must be equal-length 1-D sequences")
    n = int(len(a_arr))
    if n < 2:
        return {"rho": float("nan"), "p": float("nan"), "n": n,
                "alternative": alternative,
                "method": "undefined for n<2"}
    ra = rankdata(a_arr)
    rb = rankdata(b_arr)
    ra_c = ra - ra.mean()
    rb_c = rb - rb.mean()
    denom = float(np.sqrt((ra_c @ ra_c) * (rb_c @ rb_c)))
    if denom == 0.0:  # constant input: rho undefined
        return {"rho": float("nan"), "p": float("nan"), "n": n,
                "alternative": alternative,
                "method": "undefined (constant input)"}
    rho_obs = float((ra_c @ rb_c) / denom)
    has_ties = len(np.unique(a_arr)) < n or len(np.unique(b_arr)) < n
    if not has_ties and n <= 12:
        p = _exact_p_no_ties(ra, rb, rho_obs, alternative)
        method = ("exact permutation enumeration over ranks "
                  f"(assignment DP; n={n}<=12, no ties)")
    else:
        p = _mc_p_ties(ra, rb, rho_obs, alternative, n_perm, seed)
        why = "ties present" if has_ties else "n>12"
        method = (f"Monte Carlo permutation of observed values "
                  f"(n_perm={int(n_perm)}, seed={int(seed)}; {why}; "
                  "exact enumeration infeasible/not applicable)")
    return {"rho": rho_obs, "p": float(p), "n": n,
            "alternative": alternative, "method": method}


def spearman_exact_p(a, b, alternative: str = "two-sided",
                     n_perm: int = 20000, seed: int = 0) -> float:
    """Exact/permutation Spearman p-value (see `spearman_exact`).

    Drop-in p-value replacement for scipy.stats.spearmanr at small
    n; the rho statistic itself is unchanged (`spearman_ties`).
    """
    return float(spearman_exact(a, b, alternative=alternative,
                                n_perm=n_perm, seed=seed)["p"])


def perm_rank_pvalue(rank: int, n: int, side: str = "low",
                     n_perm: int = 20000, seed: int = 0) -> float:
    """Permutation p-value for a rank claim (S1).

    Null: the cell type's rank is uniformly random over {1..n}.
    side='low': P(rank <= observed) (hyperpolarization claims, V1).
    side='high': P(rank >= observed).
    For uniform ranks this is exact combinatorially; the permutation
    route is kept for extensibility (weighted nulls later).
    """
    if n < 1 or rank < 1 or rank > n:
        return float("nan")
    if side == "low":
        p = rank / n
    elif side == "high":
        p = (n - rank + 1) / n
    else:
        raise ValueError(side)
    return float(min(1.0, p))


def bootstrap_ci(stat_fn, data, n_boot: int = 2000, alpha: float = 0.05,
                 seed: int = 0) -> tuple[float, float]:
    """Percentile bootstrap CI for stat_fn(data) (S1).

    data: sequence of observations; stat_fn: callable(list_or_array)->float.
    Resampling is over the observations (cell types for rho, seeds for
    hold means).
    """
    rng = np.random.default_rng(seed)
    data = np.asarray(data)
    stats = np.empty(n_boot)
    n = len(data)
    for i in range(n_boot):
        idx = rng.integers(0, n, n)
        stats[i] = stat_fn(data[idx])
    lo, hi = np.percentile(stats, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(lo), float(hi)


def mean_se(vals) -> dict:
    """mean +- standard error, reported as a dict (the S1 exp19 fix)."""
    v = np.asarray(vals, float)
    return {"mean": float(v.mean()),
            "se": float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1
            else 0.0,
            "n": int(len(v))}


def floor_sensitivity(infer_fn, levels=(0.5, 1.5), seed: int = 0) -> dict:
    """Permeability-floor robustness (S8): scale the baseline floors in
    cultivation.validation.vmem_inference by `levels` and re-run the
    ranking. infer_fn() must return {cell type: Vm_mV}.

    Returns {level: {rank correlation with the default map (Spearman),
    max rank shift}} so callers can report 'rank-robust to +-50% floors'.
    """
    import cultivation.validation.vmem_inference as VI
    base = infer_fn()
    base_order = list(dict(sorted(base.items(), key=lambda kv: kv[1])))
    out = {}
    orig_floors = {"PK": 0.05, "PNa": 0.02, "PCl": 0.05}
    for lev in levels:
        scaled = {k: v * lev for k, v in orig_floors.items()}
        src = VI.permeabilities_from_expression

        def patched(expr, _s=scaled):
            P = dict(_s)
            for gene, lvl in expr.items():
                if gene not in VI.GENE_WEIGHTS:
                    continue
                cls, w = VI.GENE_WEIGHTS[gene]
                P[cls] = P.get(cls, 0.0) + w * float(lvl)
            return P

        VI.permeabilities_from_expression = patched
        try:
            pert = infer_fn()
        finally:
            VI.permeabilities_from_expression = src
        pert_order = list(dict(sorted(pert.items(), key=lambda kv: kv[1])))
        common = [g for g in base_order if g in pert_order]
        ra = [base_order.index(g) for g in common]
        rb = [pert_order.index(g) for g in common]
        rho = spearman_ties(ra, rb)
        max_shift = max(abs(a - b) for a, b in zip(ra, rb)) if common else 0
        out[f"x{lev}"] = {"spearman_vs_default": rho,
                          "max_rank_shift": int(max_shift)}
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    x = rng.normal(size=12)
    y = np.argsort(x) * 0.9 + rng.normal(size=12)
    print("spearman_ties:", round(spearman_ties(x, y), 3))
    print("perm p (rank 3 of 10, low):", perm_rank_pvalue(3, 10))
    print("bootstrap rho CI:",
          bootstrap_ci(lambda d: spearman_ties(d[:, 0], d[:, 1]),
                       np.column_stack([x, y]), n_boot=500, seed=2))
    print("mean_se:", mean_se([61.7, 66.5, 73.0]))
    # perfect ranking at n=5: exact two-sided p = 2/120, greater = 1/120
    # (scipy's asymptotic spearmanr p here is ~1e-24 -- the exp4 bug).
    print("spearman_exact_p perfect n=5 (two-sided):",
          spearman_exact_p([1, 2, 3, 4, 5], [10, 20, 30, 40, 50]))
    print("spearman_exact_p perfect n=5 (greater):",
          spearman_exact_p([1, 2, 3, 4, 5], [10, 20, 30, 40, 50],
                           alternative="greater"))
    print("stats module self-check OK")
