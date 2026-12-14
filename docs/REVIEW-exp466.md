# exp466 — GU-B rescue attempt: decode margin (PRE-REGISTERED before run)

Status: pre-registration written BEFORE exp466 was run. Results will be
appended below the gate; the gate and definitions above are frozen.

## Context (exp461, the failure to rescue)

GU-B / C1 "death is RS decode failure" failed in binary frontier form
(exp461, `docs/REVIEW-round7.md` exp461 section; concept in
`docs/REVIEW-new-concepts.md` C1): at levels=16, n=12 clusters,
binary failure `2e+s > n-k` has AUC 0.51–0.52 vs −fidelity 0.75–0.77
because the error count `e` (live clusters whose quantized cluster-mean
symbol ≠ archived symbol) saturates the frontier by age 40
(fail rate 0.95–1.00) long before death. exp461's own continuous
secondary, frontier excess `2e+s-(n-k)`, reached only AUC 0.65–0.69.

Rescue hypothesis (this experiment): the *continuous* frontier slack
(margin) — and its trajectory — carry mortality signal that the binary
frontier threw away.

## Frozen definitions (levels=16 primary, matching exp461)

Per individual, per snapshot age (40/50/60/70), alive individuals only.
Clusters j=0..11, archive = quantized cluster means of `theta0`
(exp461 harness). Per-cluster cost:

- `cost_j = 1` if cluster is senesced-majority (erasure, `cl_sen>0.5`);
- `cost_j = 2` if live and quantized observed symbol ≠ archive symbol (error);
- `cost_j = 0` if live and symbol correct.

`s = #{cost=1}`, `e = #{cost=2}` (exp461's counts), burden `B = 2e+s`.

- **Primary margin** (k=8 canonical): `m = (n-k) - B = 4 - B`.
  Death score = `−m` (= B−4, i.e. exactly exp461's continuous excess
  up to a constant — pre-registered here as the algebraic identity it
  is; AUC is invariant to k and to averaging over the 12 clusters).
- **Margin averaged over clusters**: per-cluster slack `u_j = 1-cost_j`;
  `mean_u = mean_j u_j = (n-B)/12`, death score `−mean_u` (affine in B,
  hence identical AUC to primary — verified numerically as a sanity check).
- **Margin min over clusters** (secondary): `min_u = min_j u_j ∈ {1,0,−1}`,
  death score `−min_u`.
- **Margin slope / time-to-frontier** (landmarks A ∈ {50,60,70}):
  per-individual OLS slope of `m` over snapshot ages 40..A (yr^-1);
  death score `−slope`. Time-to-frontier `t_front` = age at which the
  OLS line crosses `m=0` (slope<0), else +∞ (capped 999 for ranking);
  death score `−t_front`. Baselines at the same landmark: `−fid_A`,
  `sen_frac_A`, and `−slope_fid` (OLS slope of fidelity 40..A).

Secondary/exploratory (NOT gate-eligible; would need a fresh prereg):
levels=8 margin; distance-weighted continuous margins
`B_sym = s + 2·Σ_live |sym_idx_obs − sym_idx_arch|` (levels=16 idx units)
and `B_volt = s + 2·Σ_live |cl_meanV − arch_mean| / 4 mV`;
Spearman(margin, remaining lifespan); per-seed ΔAUC summaries.

## Data / reuse

Same cells/seeds as exp461 base arm "where feasible": reuse exp461's
harness by import (`experiments.exp461_syndrome_decode._run_cohort`,
`_cell_rows`, `auc`) — base arm only, seeds 1100–1104, K=300,
`YEARS=130`, snapshots 40/50/60/70, horizon 15 yr, exp8 regime.
No `cultivation/` edits. Outcome at age A: death in (A, A+15].

Non-degenerate cross-sectional cell: n≥100 alive, outcome prevalence
in [0.05, 0.95], score variance > 0 (binary-fail-rate degeneracy from
exp461 does not apply to the continuous margin; prevalence rule kept).

## Frozen gate

- **RESCUED** iff, in a majority (>half) of non-degenerate
  cross-sectional cells (ages 40/50/60/70, primary margin, pooled seeds,
  paired on the same individuals), `AUC(−m) ≥ AUC(−fidelity) + 0.03`.
- **DEAD** otherwise (`AUC(−m) ≤ AUC(−fidelity)+0.03` in the majority
  sense above) — then GU-B should be parked: continuous margin does not
  rescue the frontier form and no further frontier re-runs are warranted.
- Slope/TTF/min/distance variants are supporting diagnostics: they
  cannot flip DEAD→RESCUED post hoc (multiplicity); a passing variant
  under a DEAD primary is recorded as a new hypothesis requiring its
  own pre-registration.

## Trajectory / renaming diagnostics (required reporting)

Per age (pooled, alive): mean m, B, e, s, fidelity; Pearson and
Spearman corr(m, fidelity). Pooled margin-vs-age and fidelity-vs-age
slopes. Per-individual slope(m) vs slope(fidelity) Spearman
(individuals alive at 70). Reading pre-declared: |Spearman(m,fid)|
≥0.90 at a majority of ages ⇒ margin is essentially a monotone
reparametrisation of fidelity (a renaming, not a rescue) regardless
of AUC ties; 0.75–0.90 ⇒ largely a reparam with coarse (integer,
tie-heavy) information loss; <0.75 ⇒ margin carries materially
different ordering than fidelity (which, if AUC still loses, means it
carries different-but-worse information).

## RESULTS (appended after run — nothing below the gate was pre-registered)

**Verdict: DEAD — GU-B should be parked.** Primary margin passes
0/4 non-degenerate cells (gate needed a majority at ≥ fidelity+0.03);
median paired ΔAUC vs −fidelity = **−0.091** (per-seed median −0.089,
all 20 seed×age deltas negative). Runtime: a few minutes total
including one in-script indexing bug fix and rerun (prose only; no
timing keys in the deposited JSON). Deposit:
`results/exp466_decode_margin.json`; script:
`experiments/exp466_decode_margin.py` (imports exp461 base arm,
seeds 1100–1104; sanity `max|B−(2e+s)| = 0`).

| age | n | AUC(−m) | AUC(−fid) | AUC(sen) | Δ vs fid | AUC(−min_u) | Spearman(m,fid) | mean m |
|---|---|---|---|---|---|---|---|---|
| 40 | 1320 | 0.650 | 0.749 | 0.593 | −0.098 | 0.500 | 0.601 | −8.27 |
| 50 | 1175 | 0.655 | 0.758 | 0.610 | −0.103 | 0.500 | 0.600 | −9.23 |
| 60 | 1004 | 0.685 | 0.766 | 0.624 | −0.081 | 0.500 | 0.623 | −9.83 |
| 70 | 848 | 0.691 | 0.773 | 0.581 | −0.083 | 0.500 | 0.613 | −10.36 |

These reproduce exp461's continuous-excess AUCs exactly — necessarily:
`−m = B−(n−k)` is exp461's excess up to a constant, and the deposited
sanity checks confirm AUC invariance to k ∈ {6,8,10}, to averaging over
clusters, and to the excess recheck (all max diffs 0.0). The continuous
margin therefore *is* the readout exp461 already tested as a secondary,
and it loses by ~0.09, not by a little. `min_u` is worse: AUC 0.500 at
every age, consistent with ≥1 error cluster for essentially every
alive individual (the same saturation that killed the binary frontier).

Slope / time-to-frontier (landmarks 50/60/70, supporting only):
AUC(−slope_m) = 0.54/0.53/0.56 and AUC(−TTF) = 0.55/0.58/0.56, versus
AUC(−fid) = 0.76–0.77 and AUC(−slope_fid) = 0.61/0.64/0.70. The fitted
margin is already below the frontier (m<0) for 99.7–100% of individuals
at every landmark — mean m is −8.3 at age 40, i.e. the "approach to the
frontier" happened before the first snapshot — so TTF extrapolates a
crossing in the distant past, and 25–40% of individual margin slopes
are ≥0 (non-monotone noise). Spearman vs remaining lifespan tells the
same story: margin ρ = 0.31–0.36 vs fidelity ρ = 0.48–0.53.

Trajectory shape / renaming check: margin does **not** decay linearly
with fidelity. Mean margin falls −8.27 → −9.23 → −9.83 → −10.36
(interval decrements shrink: −0.96, −0.60, −0.52 per decade; pooled
slope −0.070/yr) as the integer burden B saturates, while mean fidelity
falls 0.756 → 0.716 → 0.685 → 0.657 (≈steady). Cross-sectional
corr(m, fid) is only Pearson 0.61–0.62 / Spearman 0.60–0.62 at every age
(0/4 ages ≥0.75, let alone ≥0.90), and per-individual slope(m) vs
slope(fid) Spearman is 0.385. Per the pre-declared bands this is *not*
a monotone reparametrisation of fidelity — it is a materially different
ordering that is simply worse: a coarsened, tie-heavy (integer B)
cluster-mean readout of the same underlying drift, which discards the
per-cell 7-level information the mortality hazard actually reads.

Exploratory variants (not gate-eligible, recorded for completeness):
distance-weighted continuous burdens do better than binary-error margin
(AUC B_sym 0.70–0.71, B_volt 0.71–0.72) and levels=8 margin reaches
0.68–0.71, but every variant still trails −fidelity by 0.03–0.06 at
every age. Even the most favourable continuous reweighting of the same
cluster symbols does not reach the fidelity clock, let alone beat it
by +0.03.

**Conclusion:** the rescue fails on its primary readout and on every
supporting variant. Margin/TTF/slope are not a hidden clock; the
frontier is saturated before observation begins (mean m ≈ −8 at age
40). Per the pre-registered gate: DEAD — park GU-B in frontier form.
The only remaining GU-B-shaped question is the one REVIEW-round7
already posed (redefine e at the mortality's own 7-level per-cell
alphabet) — which is expected to collapse into fidelity by identity and
should be treated as a new concept with its own pre-registration, not
as a continuation of the RS-frontier claim.

