# exp464 — independent per-subsystem clocks: does decoupling flip the Gompertz elasticity sign?

Agent B, round-8 follow-up to exp463 (`docs/REVIEW-round7.md`).
Status: **PRE-REGISTERED** (this section written before any exp464 run;
verdict section appended after the run, prereg text unedited).

## Background / hypothesis under test

exp463 verdict: k-of-N reliability death did **not** flip the sign of
elasticity(β, h_sys). Entry-35 elasticities: k=1 −0.039, k=2…6
−0.081…−0.139 (monotonically more negative), while β's *level* rose
with k. exp463's stated mechanism hypothesis: h_sys acts systemically
(`h_sys * global senesced burden` added to every cell's hazard in
`aging.py:step`), so subsystem failure times stay strongly coupled —
all subsystems fail together when the shared burden crosses, and
death stays onset-dominated regardless of k. Its prescribed follow-up:
decouple the subsystems so failure times are near-independent sums,
predicting elasticity flips positive.

**Hypothesis (H464):** replacing the systemic term with independent
per-subsystem clocks — each subsystem driven by its **own** burden
with its **own** subsystem-specific h_sys_i — decorrelates subsystem
failure times, and then k-of-N death (k≥2) makes elasticity(β, h_sys)
**positive** while median lifespan still decreases with h_sys.

## Variant (in-script only, frozen here)

Cleanest variant chosen: **localized systemic term + per-subsystem
lognormal jitter**, implemented as an `AgingCohort` subclass in
`experiments/exp464_independent_clocks.py` only (no edits to
`cultivation/`, `_common.py`, or any existing file):

- Subclass `step()` replicates `AgingCohort.step` exactly (same RNG
  call order) with **one** change: the term
  `h_sys * global_burden` (same for every cell of an individual) is
  replaced by `h_sys_i * own_subsystem_burden`, where
  own_subsystem_burden = senesced fraction inside the cell's own
  subsystem (N=12 subsystems × 5 cells, n=60, as exp463).
- `h_sys_i = h_sys_scaled * jitter_i`, jitter_i fixed per
  (individual, subsystem) for the whole run, drawn from a **separate**
  RNG stream (`default_rng(seed + 900001)`, main cohort stream
  untouched): mean-1 lognormal, `exp(N(−σ²/2, σ))`, **σ = 1.0**
  (pre-registered; CV ≈ 1.31).
- mortality_k = 0 (hazard death suppressed, as exp463); death is
  deterministic: age at k-th subsystem failure, subsystem failure =
  ≥50% of its 5 cells senesced (exp463 thresholds verbatim).
- Coupled control arm in the same script: exp463's global-burden
  cohort (mortality_k=0, subsystem failure ages recorded), same
  seeds/scales. In both arms senescence is unconditional on alive
  and `noise_kappa_damage=0` (default), so trajectories do not depend
  on k: one run per (arm, scale, seed) yields every k exactly as the
  k-th order statistic of the 12 subsystem failure ages (this is the
  same trajectory-reuse exp463's per-k jobs redundantly recomputed).
  Subsystem failure ages are latent clock ages to 130 yr regardless
  of when k-of-N death would have occurred.

## Design (frozen)

- Scales: h_sys × {0.5, 2^−0.5, 1, 2^−0.5⁻¹=2^0.5, 2} × base 0.10
  (exp463/447 grid).
- Arms: coupled (control), independent (test). k ∈ {1, 2, 3, 6}
  (6 = N/2; k=1 included in both arms as harness sanity).
- Seeds: {1200, 1201, 1202, 1203, 1204} (5 seeds — exp463's three
  plus two fresh), K = 400 individuals/run (exp463/447 base),
  `AgingParams(n_cells=60)`, years=130, dt=0.25.
- Jobs: 2 arms × 5 scales × 5 seeds = 50 cohort runs (each run gives
  all k). Runtime budget <10 min wall; if exceeded, shrink is allowed
  only by dropping to seeds {1200,1201,1202} and must be disclosed in
  the verdict section and JSON `deviations_from_prereg`.
- Fit (exp447 verbatim): ages ≥35 kept, ages >100 capped to inf,
  `hazard_and_fits(sample, 100, entry=35)`, β = exp(Gompertz slope);
  cell NaN if <30 finite adult deaths. Elasticity = OLS slope of
  log(seed-mean β) vs log(scale), needs ≥4 finite levels.
- Median: exp463 Kaplan–Meier-style median (inf if <half died);
  "median decreasing" = seed-mean median at ×2 < at ×0.5.
- Correlation metric (primary, pre-registered): per run, mean over
  the 66 subsystem pairs of the pairwise-complete Pearson correlation
  of subsystem failure ages across the K individuals (pairs where
  both ages ≤130); then averaged over the 10 runs (5 scales × 5
  seeds) per arm. Pooled-across-runs correlation reported secondary.

## Gates (frozen)

**Harness sanity (INCONCLUSIVE if failed):** coupled-arm
elasticity(k=1) < 0 and inside [−0.25, −0.005] (exp463: −0.039;
exp447 base hazard: −0.099/−0.113). Outside ⇒ INCONCLUSIVE.

**Primary gate — PASS iff ALL of:**
1. ∃ k ∈ {2,3,6} in the independent arm with elasticity > 0, ≥4
   finite levels, and median decreasing lo→hi at that k;
2. correlation drop: mean-pairwise-r(independent) ≤
   mean-pairwise-r(coupled) − 0.10 (primary metric above).

**FAIL** iff sanity passes and the primary gate does not.
**INCONCLUSIVE** iff sanity fails, or <4 finite levels for every
k≥2, or medians non-finite at the extremes.

Prediction recorded now: if H464's mechanism is right, elasticity
should rise with k and flip at k=3 or 6 in the independent arm only.

## Known confounds (declared now)

- Localization changes more than correlation: segment-local positive
  feedback (a segment that gets ahead self-catalyses) spreads failure
  ages even without jitter; the jitter arm therefore tests
  "localized + jittered clocks" jointly, not jitter alone.
- Residual coupling remains by design: per-individual frailty,
  λ/κ heterogeneity, and the shared time-driven error clock
  (σ(t), g(t)) still act on all subsystems of an individual — hence
  correlation is predicted to *drop*, not vanish.
- The [35,100] entry-35 window may itself flatten fitted β even for
  ideal independent clocks (exp463's analytic-companion caveat);
  a FAIL here does not distinguish dynamics vs fitting artefact.
- h_sys competes with the error-driven term `h0·exp(excess/soft)`,
  which dominates senescence at defaults (exp447); h_sys is a weak
  lever, so effects may be small relative to seed noise at K=400.

## Results JSON deposit rule

`results/exp464_independent_clocks.json` contains **no**
wall-clock/runtime/elapsed/duration keys (frozen-era D2 test).
Elapsed time, if mentioned, lives only in prose here and the /tmp log.

---

## Verdict (appended after the run)

**FAIL** — gate conjunct 1 fails, conjunct 2 passes. Full design as
preregistered (50 jobs, K=400, seeds 1200–1204, no reductions; a
K=80 1-seed `--quick` smoke test preceded it for bug-catching only
and contributed no verdict data). Elapsed ≈320 s in the /tmp log
(prose only; the JSON carries no runtime keys — audited below).

**Harness sanity: passed, bit-exact.** Coupled k=1 elasticity
(entry-35) = **−0.038** over seeds 1200–1204, inside the prereg
window [−0.25, −0.005]. Stronger: restricting to exp463's seeds
1200–1202 reproduces exp463's k=1 β-by-scale to 5 decimals
(0.05934 / 0.05749 / 0.05535 / 0.05493 / 0.05670) and its elasticity
−0.039404 exactly — the trajectory-reuse/order-statistic
implementation is identical to exp463's per-k cohorts.

**Mechanism check — coupling really was removed (conjunct 2 ✓):**
mean pairwise subsystem failure-age correlation (primary metric):
coupled **0.892** → independent **0.659**, drop **0.232** (gate ≥0.10).
Coupled r rises with scale (0.81 @×0.5 → 0.96 @×2 — the systemic term
tightens the coupling as it grows); independent r is flat-to-falling
(0.71 → 0.60). Residual 0.66 is the declared shared per-individual
clocks (frailty, λ/κ heterogeneity, error clock), as expected.

**Elasticity — moved to zero, not flipped (conjunct 1 ✗):**

| arm | k=1 | k=2 | k=3 | k=6 |
|---|---|---|---|---|
| coupled (entry-35) | −0.038 | −0.066 | −0.089 | −0.139 |
| independent (entry-35) | −0.055 | −0.041 | −0.017 | **−0.009** |
| independent (entry-0, secondary) | −0.094 | −0.038 | −0.002 | −0.002 |

No independent k≥2 elasticity is positive (all 5 levels finite;
per-seed k=3 values straddle zero: +0.014, −0.044, −0.021, +0.004,
−0.039; k=6: −0.029…+0.007). Median lifespan decreases with h_sys in
every cell ✓ (independent k=6: 71.1 → 69.5 yr; coupled k=6:
68.6 → 61.9). At independent k=6, β is essentially flat across a 4×
h_sys range (0.0719 → 0.0709) where coupled k=6 falls 0.0694 → 0.0579.

**Interpretation.** exp463's coupling hypothesis is half right:
decoupling subsystems removes ~90% of the negative elasticity slope
at k=6 (−0.139 → −0.009) and ~100% in the entry-0 fit — the negative
slope was largely a coupled-waits artefact — but it lands on **zero,
not positive**. The remaining explanation is lever weakness, not
coupling: subsystem failure here is driven mostly by the seed +
error-driven terms, whose clocks h_sys does not scale, and the
localized `h_sys_i · own-burden` term starts from zero burden and
stays a minority contributor. Independent accumulation therefore
makes β *insensitive* to h_sys rather than positively sloped. Both
fits (entry-35 and entry-0) agree, so this is not solely the
[35,100] window artefact; the window caveat from the prereg is
downgraded but not eliminated (a pure-Erlang analytic companion
remains the clean way to isolate it).

**Follow-up if pursued:** make h_sys the *dominant* subsystem clock
(suppress seed/error terms or scale all subsystem hazard components
by h_sys_i) with independent clocks — the preregistered prediction
then is a genuine positive elasticity; at default term weights the
anti-law's slope is dead but its replacement is inertness, not a cure.

**Deposit audit:** `results/exp464_independent_clocks.json` contains
no runtime/elapsed/duration/wall-clock keys (recursive key scan:
zero hits); elapsed time appears only in this prose and
`/tmp/opencode/exp464_full.log`. No existing file was edited
(`cultivation/`, `_common.py`, exp447/463 untouched; other dirty
files in `git status` predate this session); nothing was git-added.
