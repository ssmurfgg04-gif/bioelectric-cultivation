# Stats fixes — exact Spearman p-values (agent A, 2026-12-12)

Scope owned and touched by this fix: `cultivation/validation/stats.py`,
`experiments/exp4_species.py`, new `tests/test_stats_exact.py`, and this
report. `results/exp4_species.json` was **not** regenerated in place
(parent integrates the corrected deposit, avoiding races with parallel
agents); the corrected copy is `/tmp/opencode/exp4_species.fixed.json`.
No other files were edited; nothing was git-committed.

## 1. The bug

`results/exp4_species.json` stored `spearman_p = 1.4042654220543672e-24`
for the cross-species test (finite species only: mouse, rat,
naked_mole_rat, human, bowhead_whale — hydra is excluded because its
predicted lifespan is infinite). The deposited rho is a perfect ranking
(`spearman_rho = 0.9999999999999999`).

Cause: `scipy.stats.spearmanr`'s default p-value is an asymptotic
t approximation, `t = rho*sqrt((n-2)/(1-rho^2))`. At `|rho| = 1` the
denominator vanishes, `t` explodes, and the tail probability
underflows to ~1e-24 — a value no permutation/rank test at n=5 can
produce. `docs/REVIEW-claims-verification.md` §1 flags this as the
worst single discrepancy (~22 orders of magnitude).

Exact attainable minima at n=5 (5! = 120 permutations of the ranks):

- one-sided (`greater`, perfect rho): **1/120 = 0.008333…**
- two-sided (`|rho|` at least the perfect 1.0: identity and reverse
  permutations qualify): **2/120 = 0.016667…**

The claims review quotes the one-sided 1/120 as the smallest attainable
p. exp4 originally used scipy's default two-sided alternative, so the
fix below preserves two-sided semantics (the like-for-like replacement)
and also exposes the one-sided value via `alternative="greater"`.

## 2. Fix: `cultivation/validation/stats.py`

New helpers; the existing `spearman_ties(a, b) -> float` API is
unchanged (still wraps scipy's statistic only):

- `spearman_exact(a, b, alternative="two-sided", n_perm=20000, seed=0)`
  returns `{"rho", "p", "n", "alternative", "method"}`.
- `spearman_exact_p(a, b, alternative="two-sided", ...)` returns just
  the float p (drop-in replacement for the spearmanr p-value).

Method selection:

- **No ties and n ≤ 12 — exact.** Permutations of the b-ranks are
  counted by squared rank difference D = Σ(ra−rb)² (rho is an affine
  function of D when there are no ties). An assignment DP over subsets
  (mask → {D: count}) aggregates the n! permutations without listing
  them, so n=12 (479M listings) runs in ~0.2 s.
- **Ties present, or n > 12 — Monte Carlo permutation** of the
  observed b values/ranks with a fixed seed (`n_perm` draws, default
  20000, reported as `(count+1)/(n_perm+1)` so p is never the
  impossible 0). Exact enumeration with ties is not the simple
  factorial count, and n! listings are infeasible above n=12; the
  returned `method` string says so.

`alternative` is `"two-sided"` (default, matching scipy), `"greater"`,
or `"less"`; anything else raises `ValueError`. Constant inputs and
n<2 return NaN rho/p with an explanatory method.

## 3. Fix: `experiments/exp4_species.py`

The rho computation is identical to before (`rho, _ = spearmanr(...)`,
same arguments); only the deposited p-value changes source:

- `pval` now comes from `spearman_exact(..., alternative="two-sided")`
  (exact at n=5, no ties).
- New deposit keys (existing keys unchanged, same names/types):
  `spearman_n` (5), `spearman_alternative` (`"two-sided"`),
  `spearman_p_method` (the helper's method string).
- The ±20% jitter loop already used rho only (`rj, _ = spearmanr(...)`)
  and is untouched. The honest-framing docstring is untouched.
  `experiments/viz.py:dump_json` writes into `results/`, so `main()`
  was not run here (it would overwrite the deposit in place); see §4.

## 4. Corrected exp4 deposit

Written to `/tmp/opencode/exp4_species.fixed.json` by a /tmp driver
(`/tmp/opencode/fix_exp4_driver.py`) that recomputes from the
deposited finite predicted/observed arrays (no simulation rerun):

- `spearman_rho` **unchanged, bit-identical**: `0.9999999999999999`
  (recomputed scipy statistic diff vs deposit = 0.0).
- `spearman_p`: `1.4042654220543672e-24` → **`0.016666666666666666`**
  (= 2/120, the exact two-sided minimum; one-sided would be 1/120).
- Added `spearman_n=5`, `spearman_alternative="two-sided"`,
  `spearman_p_method="exact permutation enumeration over ranks
  (assignment DP; n=5<=12, no ties)"`.
- All other keys/values preserved, including the deposited
  `Infinity` token for hydra's predicted lifespan.
- `results/exp4_species.json` in the repo is untouched (clean in
  `git status`). Parent integration: copy the /tmp file over it, or
  rerun exp4 (now writes the same p and keys).

## 5. Audit of all `results/*.json`

Scan script: `/tmp/opencode/scan_stats_audit.py` (in /tmp, not the
repo; output `/tmp/opencode/scan_stats_audit.out`). It walks every
deposit recursively and checks, with whitelist/contextual key rules
(see script docstring):

- p-values in [0,1] (whitelist keys — `p_value`, `spearman_p`,
  `*_two_sided_p`, `*_mwu_p`, … — plus a contextual bare `p` when a
  rho sibling sits in the same dict, e.g. `{rho, p}` blocks);
- rho values in [−1,1] (count-like keys `n_*`, `*_ok` excluded);
- negative variances / std / se; percentages >100 and fractions >1
  (bounded-name keys; `sc_frac` in exp302 excluded — by its source
  `sc_frac = sc_rms/err_exact`, a ratio that may exceed 1);
- rank-test attainability where n is recoverable in the same dict
  (explicit `n` sibling, finite predicted/observed list, or agreeing
  numeric-array lengths): flag `p < 1/n!`, and separately flag
  `p <` the exact no-ties two-sided p for the sibling rho at n≤8.

A naive first pass flagged parameter keys that are not p-values at
all (`p` = exponent in the exp163-family `pairs` blocks, `tau_p`,
`mean_P`, `p_keep`, …); each was inspected in source and excluded.
`sc_frac` > 1 rows (exp302) and `n_*_ok` count keys are likewise
not violations.

### Results

`files_scanned=408  p_checked=36  rho_checked=7125  var_checked=2
pct_or_frac_checked=874  rankmin_checked=19`

Total offender lines: **5**, i.e. 3 distinct issues:

| # | Category | File / key | Value | Detail |
|---|----------|-----------|-------|--------|
| 1 | `p_below_1_over_n_factorial` | `exp4_species.json`, `spearman_p` | 1.404e-24 | n=5 recoverable (5 finite of 6 predicted); 1/5! = 0.008333. **Fixed by §3/§4.** |
| 2 | `p_below_exact_conditional_no_ties` | `exp11_novel_morphology.json` `.scaling.p` | 0.0723965 | n=6 (arrays in same dict), rho=0.7714; exact two-sided p = 0.10278. Asymptotic understates p by ~30% relative; **not** below the absolute 1/720 minimum. For the exp11 owner. |
| 3 | `p_zero` ×3 (same value, 3 paths) | `exp264_apop_activation.json`, `fisher_two_sided_p` | 0.0 | Fisher exact at n_points=30000: true p > 0 but underflows float → 0.0. Representation issue only; recommend a log10p / `<1e-300` deposit in future. Not a rank test. |

No other violations: no p outside [0,1] under the whitelist/contextual
rules, no rho outside [−1,1], no negative variance (only 2
variance-named keys exist in the deposits), no percentage >100 and no
bounded fraction >1.

Manual addition (n not recoverable inside the deposit dict itself,
confirmed from code): `exp13_scaling.json` `.C3.survival_vs_difficulty_spearman`
carries the same rho/p pair as exp11 at n=6 (`rho=-0.7714, p=0.0724`,
6 targets in `.C3.targets`) — same asymptotic-vs-exact discrepancy
(exact 0.10278), for the exp13 owner.

## 6. Other `spearmanr(` sites (not edited — for other agents)

Grep of `experiments/*.py` for `spearmanr(`: 29 call sites. Split by
whether the p-value is actually used.

### A. p-value used / deposited (asymptotic — fix priority order)

| Site | Use | n | Note |
|------|-----|---|------|
| `exp4_species.py:55` (original) | deposited `spearman_p` | 5 | **Fixed here** (now rho-only call + `spearman_exact`). |
| `exp11_novel_morphology.py:173` | deposits `scaling.p` | 6 | Deposited 0.0724 vs exact 0.1028 (§5 #2). |
| `exp13_scaling.py:343` | deposits `C3…spearman.p` | 6 | Same values as exp11. |
| `exp8_fidelity.py:196` | deposits `{rho, p, n=keep.sum()}` per age | varies | `results/exp8_fidelity.json` is currently absent despite the `dump_json` call at :413. Use `spearman_exact_p` when n≤12. |
| `exp177_grid_residual.py:278-280, 377-381` | wrapper returns `pvalue`; deposits `{rho, p, n}` | 10 (scopes) / 20 (pooled) | Deposit discloses `spearman_impl=scipy.stats.spearmanr`; asymptotic at n=10/20 differs from exact — moderate priority. |
| `exp31_stage2_widened.py:357, 378, 398, 402` | `.pvalue` deposited | 153 | Asymptotic defensible at n=153; low priority (exact would be Monte Carlo). |
| `exp405_twochannel_autonomic.py:214-219` | p printed; `detail["spearman_p"]` set but not transferred into the deposit (`.model` carries rho only) | per-node arrays | Current deposit is clean re p; low priority. |

### B. Rho only (no p-value misuse)

P-value discarded (`rho, _ =`), statistic `[0]`, `.statistic`, or
`float(... .statistic)` — the asymptotic p is never read:

`exp4_species.py` jitter loop (now :94), `exp54_pulse_timing.py:235`,
`exp67_compiler_v3_corpus.py:272`, `exp72_cross_tissue_dial.py:163,193`;
`exp36_m28_phi_scan.py:153`, `exp37_full_sweep.py:294,311`,
`exp38_m30_spec_expression.py:153`, `exp42_cognitive_lightcone.py:76,84`,
`exp50_m33_oos_m31a_structure.py:135`, `exp406_deadline_dosetiming.py:198`;
`exp130_octanol_kernel_fit.py:146`, `exp131_ion_plane_ordering.py:210`,
`exp139_levin_voltage.py:342` (`[0]`);
`exp113_repriced_map.py:133,135`, `exp114_corrected_oracle.py:119`,
`exp115_middle_pricer.py:119,122,125` (`float(result.statistic)`).

## 7. Tests

- New regression suite `tests/test_stats_exact.py` (8 tests): perfect
  n=5 two-sided 2/120 and one-sided 1/120, reversed-rho less-than,
  brute-force cross-check at n=4/5/6, n=12 perfect = 2/12!, rho
  agreement with `spearman_ties`, ties → seeded Monte Carlo
  determinism, invalid-input handling, and exp4's deposited arrays
  recomputing to rho-identical / p=2/120.
- `python -m cultivation.validation.stats` self-check prints
  `spearman_exact_p perfect n=5 (two-sided): 0.016666666666666666`.
- Prescribed run:
  `pytest tests/test_falsification.py tests/ -k "stat or spearman" -q`
  → **9 passed, 87 deselected**.
- Broader sanity:
  `pytest tests/test_stats_exact.py tests/test_units.py tests/test_review_fixes.py -q`
  → **31 passed**.
