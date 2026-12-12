# Round 7 pre-registration (agent D) — written BEFORE any Round-7 run

Date frozen: 2026-12-12. Sources: `docs/REVIEW-new-concepts.md` C1 + GU-B
(and GU-C read for context), `docs/REVIEW-accidental-discovery.md`
candidates 1 (Gompertz anti-law / k-of-N cure) and 2 (half-way write law,
ln 2 vs 0.646), `docs/PRIMARY_RESULTS_ROUND3.md` P6,
`docs/CLAIMS_AUDIT.md` A1/A2/A3 (Gompertz slope, exp447). No Round-7
result had been seen when this was written. Compute budget per experiment
~10 min wall on this machine (8 cores); the pre-registered fallback for
every experiment is: if a timing probe (first parallel batch) projects
>480 s, reduce seeds/K as specified below, record the reduction in the
results JSON under `"deviations_from_prereg"`, and never silently drop
cells. Runtime and seeds actually used are recorded in each JSON.

Shared discipline: fresh seeds (never used by the cited primaries),
gates computed by code from the pre-registered rule, verdicts reported
exactly as computed. No existing file is edited; prototypes live inside
the experiment scripts (subclassing / parameter tricks only).

---

## exp461 — C1 / GU-B: senescence as syndrome (RS decode failure vs death)

Reuse: `FidelityAgingCohort` (`cultivation/bioelectric/fidelity.py`),
exp8 regime (`kappa_noise=0.020, lambda_gap=0.024, mu_theta=0.03,
h_sys=0.050, seed_rate=6e-5, h_inflam=0.030, mortality_k=0.10`,
`exp8_fidelity.fidelity_target`, n_cells=60, jump_rate=0.005,
f_crit=0.62 defaults), `ClusterRSCodec` / `rs_erase_decode`
(`cultivation/coding/reed_solomon.py`), `SemanticsCohort`
(`senescence_semantics.py`, latch="none") for the S3 arm.

Hypothesis (GU-B): imminent death in the fidelity regime sits on the RS
frontier `2e + s > n - k` (n=12 clusters), not on a senesced-burden or
fidelity threshold. s = number of clusters with >50% senesced cells
(known-location erasures); e = number of live clusters whose quantized
cluster-mean V (observable) differs from the quantized archived cluster
mean of theta0 (unknown-location errors).

Known code-forced clarification (recorded pre-run): on the natural
exp8 target the 12 cluster symbols are *not* an RS codeword (parity
clusters carry pattern, not RS parity), so `ClusterRSCodec.decode`
would fail vacuously. The PRIMARY test therefore follows the task
definition — frontier failure `2e+s > n-k` computed from (s, e) — and a
SECONDARY true-codec arm runs an RS-engineered target (exp6
`engineered_target` method generalised to the exp8 target, k=8,
levels=16) where `ClusterRSCodec.decode(observed, dead, digest)` is
meaningful, to check the actual decoder behaves the same way.

Protocol: seeds 1100–1104 (fallback 1100–1102), K=300, years=130,
dt=0.25, diagnostic only (no maintenance). Intervention snapshots at
ages {40,50,60,70} capturing per-individual: alive mask, senesced
fraction (baseline a), `global_fidelity()` (baseline b, risk score =
−fidelity), cluster senesced fractions (>0.5 → erasure), cluster-mean V.
Outcome per (individual, snapshot): death within the next 15 yr
(death_age in (t, t+15]; inf = censored = no).

Primary metric: AUC (Mann–Whitney with ties) of the BINARY frontier
failure indicator for that outcome, per cell = (k ∈ {6,8,10} × snapshot
age ∈ {40,50,60,70}) at RS levels=16, individuals pooled across seeds.
Baselines in the same cell: AUC(senesced fraction) and AUC(−fidelity).

Gate (PASS): binary-failure AUC ≥ baseline AUC + 0.05 against BOTH
baselines in a majority (>50%) of non-degenerate cells. A cell is
degenerate (reported, excluded from the denominator) if failure rate
∉ [0.02, 0.98] or outcome prevalence ∉ [0.05, 0.95]. Secondary
(continuous frontier excess `2e+s−(n−k)` AUC; levels=8; Spearman
vs remaining lifespan; true-codec engineered arm at k=8) are reported
but do not change the PASS/FAIL.

S3 secondary: `SemanticsCohort(latch="none")` stasis vs broadcast,
same seeds (fallback: 3 seeds). Broadcast should convert erasures to
errors. Pre-registered readout: median s at first frontier failure
(k=8) — "roughly halves correctable burden" supported if
median_s(broadcast) ≤ 0.65 × median_s(stasis) with mean e at failure
higher under broadcast. S3 is implemented in the fidelity model
(`SemanticsCohort`); no in-script invention needed.

Confounds declared: quantization mismatch (RS levels=16 ≈4 mV vs
fidelity 7 levels ≈10 mV — levels=8 secondary); binary-predictor AUC
ceiling; snapshot coarseness (10 yr).

## exp462 — epsilon*T fine grid: ln 2 (0.693) vs fitted 0.646

Reuse: exp456 harness verbatim (`experiments/exp456_p6_eps_time.py`
`_run` logic over `exp453._make` + `exp448._amputate_rounds`, DT=0.1,
TAIL clamp −20, junctions blocked 0.05 during clamp, success h>0.7
after 2 amputation rounds). Varied: duration T so that eps·T hits the
grid at fixed eps=0.04 (default gamma=0.25).

Hypothesis: the 50% success point of the logistic in log(eps·T)
(exp456's exploratory fit, eps·T50 = 0.65) is either exactly ln 2
(half-displacement latch of dθ/dt = eps(V−θ)) or the deposited fitted
value 0.646 (deposited slope 13.8 on the coarse grid).

Design: eps·T ∈ {0.55, 0.57, …, 0.79} (step 0.02, 13 cells), seeds
900–919 (20/cell). Gamma-invariance arm (secondary): gamma ∈
{0.25, 1.0, 4.0} × eps·T ∈ {0.60, 0.65, 0.693, 0.74} × 12 seeds
(9100-range fresh seeds 920–931). Reciprocity sanity (secondary):
eps ∈ {0.02, 0.08} × eps·T ∈ {0.62, 0.693, 0.76} × 12 seeds.
Fallback if timing projection >480 s: main seeds →12, gamma/reciprocity
seeds →8, recorded in JSON.

Primary metric: eps·T50 from logistic regression of success on
log(eps·T) (exp456 form), 95% CI by nonparametric bootstrap
(resample seeds with replacement within each cell, 2000 reps,
percentile CI).

Gate: PASS(ln2) iff the 95% CI includes 0.693 and excludes 0.646;
PASS(0.646-law) iff reverse; otherwise INCONCLUSIVE. Also report:
displacement fraction 1−exp(−eps·T50) (is it ≈48% midpoint?), the
raw-scale logistic fit (secondary), per-cell success fractions,
per-gamma thresholds (gamma-invariance readout: point-estimate spread
across gamma, reported descriptively).

Confounds declared: clamp is not a perfect voltage hold (junctions at
0.05, mu_theta laplacian during exposure); gamma changes post-release
readout dynamics as well as tracking; h>0.7 threshold inherited.

## exp463 — k-of-N reliability cure for the Gompertz anti-law

Reuse: `AgingCohort` / `AgingParams` (`cultivation/bioelectric/aging.py`)
and exp447's exact fit procedure (`hazard_and_fits(adult, 100,
entry=35)` on ages ≥35 capped at 100; elasticity = OLS slope of
log seed-mean beta vs log h_sys scale over scales
{0.5, 2^-0.5, 1, 2^0.5, 2} × default h_sys=0.10), imported, not copied.

Prototype (in-script only): subclass `AgingCohort` with
`mortality_k=0` (suppresses the hazard death in `step` after the
senescence draw, so senescence trajectories are bit-identical to the
base cohort at the same seed — paired design), then apply a
deterministic reliability death rule after each step: partition the
n=60 cells into N=12 subsystems of 5 cells; a subsystem has failed
when ≥50% of its cells are senesced; the individual dies at the first
step when ≥k subsystems have failed, k ∈ {1,…,6}. Reference arm:
unmodified base `AgingCohort` (hazard death, default mortality_k) at
the same h_sys ladder/seeds replicates exp447's h_sys elasticity.

Hypothesis (accidental-discovery anti-law): single-onset contagion
(k=1) cannot raise fitted Gompertz beta when h_sys rises (elasticity
≤ 0), but reliability accumulation (k≥2: death time = k-th subsystem
failure time, a sum of waiting times) can (elasticity > 0), while
lifespan still decreases in h_sys.

Seeds 1200–1202, K=400, years=130, dt=0.25 (exp447 budget; fallback
K=300 if timing projects >480 s — applied uniformly, recorded).

Primary metric: elasticity(beta, h_sys) per k from the exp447
procedure; median lifespan per (k, h_sys).

Gate (PASS): elasticity(k=1) < 0 AND exists k≥2 with elasticity > 0
(computed from ≥4 of 5 h_sys levels with finite beta) AND median
lifespan strictly decreasing across the h_sys ladder for that k
(seed-mean medians monotone non-increasing in ≥4 of 5 steps... recorded
as: seed-mean median at highest h_sys < at lowest h_sys). If
elasticity(k=1) ≥ 0 the flip claim fails regardless of k≥2 values.
Secondary: entry=0 (untruncated) fit elasticities to expose the
fitting-window artefact (CLAIMS_AUDIT A2/A3: beta peaks when the
mortality wave sits inside [35,100]); per-seed elasticities; censoring
fractions per cell (cells with <30 adult deaths → beta = NaN per
exp447 rule, reported, not dropped silently).

Confounds declared: deterministic threshold death removes hazard
noise (by design — pure reliability); subsystem failure threshold
(50%) is a chosen prototype constant; h_sys range ×0.5–×2 inherited
from exp447; window artefact expected to contaminate large-k cells
whose waves exit [35,100].
