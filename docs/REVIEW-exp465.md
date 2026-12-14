# exp465 — eps*T threshold vs junction leak (leak -> 0 limit)

Status: **PRE-REGISTERED before any exp465 run.** Gates and constants
below were fixed from code reading and the exp462 record only; no
exp465 data had been seen when this section was written. Results will
be appended under "Results (appended after run)" without editing the
preregistration above that heading.

## Question

exp462 (`docs/REVIEW-round7.md`, exp462 section) fitted
eps*T50 = 0.605, 95% CI [0.592, 0.618], excluding both ln2 = 0.693
and the previously deposited 0.646, with (nominal, single-rate)
displacement at the fit of 1 - e^-0.605 = 45.4% (not the 50%
midpoint). exp462's named confound: the clamp is leaky (gap
junctions blocked only to 0.05 during exposure, mu_theta Laplacian
on), so realised theta displacement during the clamp need not be
1 - e^{-eps*T}.

Hypothesis under test: junction leak during the clamp shifts the
effective displacement, and as leak -> 0 the success threshold
eps*T50 should approach the clean-limit constant of the theta ODE
(with a perfect clamp), rather than staying at the leak-shifted
0.605.

## Clean-limit derivation (from code, before running)

Two different constants must be distinguished. Both are derived
here, before any run; the primary gate uses the code-exact one.

### (a) Docstring / idealised ODE: ln 2

`cultivation/bioelectric/collective.py` lines 17-18 state
`dtheta/dt = eps*(V - theta) + mu * sum_j A_ij (theta_j - theta_i)`.
With a perfect clamp V = -20 mV on the tail (theta0 ~ -50 mV there,
`wildtype_target` trunk) and mu term dropped (leak -> 0), a single
application of the eps term per unit time gives displacement
fraction D(eps*T) = 1 - e^{-eps*T}, so D = 0.5 at eps*T = ln2 =
0.693147. This is the constant exp462 tested against.

### (b) Actual `step()` code: eps*T ~= 0.348 for 50% displacement

The experiment runs `BioElectricCollective.step()` directly
(`exp453._make` constructs it; `fidelity.py`'s cohort stepper,
lines 199-201, is a different code path not used here). In
`collective.py` lines 790-809, per step of length dt:

1. `dtheta = eps*(V - theta) + mu*gap_scale*lap_theta`, then
   `theta += dt*dtheta` (line 790-801). For clamped cells V_prev
   is the clamped value -20 from the end of the previous step
   (except the very first step, where V_prev is the pre-clamp V,
   ~theta_start, so this term is ~0 there).
2. Then, for clamped cells only, a **second** eps application in
   the same step: `theta[idx] += dt*eps*(vals - theta[idx])`
   (line 809), where `vals` is the clamp voltage -20.

So a clamped cell receives two sequential Euler eps-updates per
step. With k = eps*dt = 0.04*0.1 = 0.004, the distance to the clamp
voltage is multiplied by (1-k) twice per step, i.e. by `(1-k)^2`
per step after the first step (which contributes only one effective
factor). Ignoring the Laplacian and noise (the leak -> 0 limit
removes the Laplacian term; see below), after N steps

    remaining fraction = (1-k)^{2N-1},  D = 1 - (1-k)^{2N-1}.

D = 0.5 at `(2N-1)*ln(1-k) = ln(0.5)`, i.e. N = 86.97 steps,
eps*T = N*k = **0.3479** (continuous double-rate approximation
ln2/2 = 0.3466). On this code path the half-displacement point is
therefore ~0.348, not ln2. (For comparison, a single Euler eps
application per step would give 0.6918, matching (a).)

Predicted realised displacement at eps*T = 0.605 under (b):
1 - (1-k)^{271.5} = 70.1%, vs 45.4% under (a). The probe arm below
measures D directly to settle which the code realises.

### Where the leak actually enters (and how big it can be)

`gap_scale` (set by `block_gap_junctions(scale)`) enters only:

- the theta Laplacian: `mu * gap_scale * lap_theta` (line 791),
  mu = 0.015 (exp453 DEFAULTS mu_theta);
- the V coupling matrix G for unclamped cells (line 780) — clamped
  cells' V is overwritten each step (line 807), so this affects tail
  theta only indirectly, via neighbour cell 74's theta in the
  Laplacian.

It does **not** enter either eps term. At the exp462 baseline
(gap_scale = 0.05), mu*gap_scale/eps = 0.015*0.05/0.04 = 0.0187:
the Laplacian drive is at most ~2% of the eps drive, and for
interior tail cells (uniform theta) the Laplacian is ~0; only the
boundary cell (index 75, neighbour 74 in the trunk) is dragged
appreciably. **Pre-run analytic expectation:** removing the leak
removes a <=~2% drag, so eps*T50 should shift *down* slightly
(toward the code half-displacement side, opposite to ln2) by at
most ~0.01-0.02 — it cannot move +0.088 to ln2, nor -0.257 to the
code half-displacement point, unless the Laplacian channel is
somehow much stronger in the full coupled system than in the
theta equation read here. The gate below is nevertheless applied
exactly as frozen; this expectation is recorded so that an
invariant result is recognised as consistent with the code, not
as a surprise null.

Note also: the success latch (h > 0.7 after release + 2 amputation
rounds) is not identified by the theta ODE alone — head_likeness
0.5 sits at mean V = -32.5 mV and h = 0.7 at -29.5 mV, i.e. theta
displacement fractions 0.583 / 0.683 from -50 toward -20, before
post-release dynamics. The gate therefore tests the hypothesis as
posed (success threshold -> clean half-displacement constant),
and the displacement-at-threshold readout (below) tests the
alternative invariant directly.

## Design (frozen)

Replicates the exp462 core harness verbatim (`exp453._make`,
`exp448` DT=0.1 / TAIL / `_amputate_rounds`, clamp TAIL to -20 mV,
success h > 0.7 after 2 amputation rounds), importing
`_fit_with_ci` from `experiments/exp462_epsilonT_fine_grid.py`
(logistic on log(eps*T), percentile bootstrap CI, 2000 reps,
resampling seeds within cell). Changes vs exp462 `_run` only:
(1) the during-clamp `block_gap_junctions` scale is the leak arm
variable instead of fixed 0.05; (2) realised theta displacement at
clamp end is recorded per job before junctions are restored.

- **Leak arms** (absolute gap_scale during clamp; multiplier x
  exp462 baseline 0.05): 1.0x (0.05), 0.5x (0.025), 0.25x (0.0125),
  0.1x (0.005), ~0 (0.0).
- **Main success grid:** eps*T in {0.55, 0.57, ..., 0.75} (step
  0.02, 11 points; duration T = eps*T/eps at fixed eps = 0.04).
  Fixed gamma arm: gamma = 0.25 (exp453 DEFAULTS) for all cells.
- **Seeds:** 20/cell, seeds 2000-2019 (fresh vs exp456 700-709,
  exp462 main 900-919 / gamma 920-931 / recip 940-951).
  Jobs: 5 leaks x 11 eps*T x 20 = 1100.
- **Displacement per main job:** theta_tail_mean just before the
  clamp (after `_make`) and at clamp end (after
  `run(eps*T/eps)`, before restore/release);
  `D = (theta_end - theta_start) / (-20 - theta_start)` on tail
  means (TAIL = slice(75, 100)).
- **Displacement probe arm** (locates the 50%-displacement point,
  which under (b) lies below the main grid): per (leak, seed), one
  continuous clamp to eps*T = 0.60 with snapshots at
  eps*T in {0.10, 0.15, ..., 0.60} (step 0.05); D at each snapshot
  from the tail mean vs the same theta_start definition.
  5 leaks x 20 seeds = 100 probe jobs (no post-release/amputation).
  50%-displacement eps*T per leak: linear interpolation of the
  seed-mean D(eps*T) curve across D = 0.5 between bracketing
  checkpoints (pre-registered method; if unbracketed,
  log(1-D) linear-fit extrapolation, flagged as such).
- **Fallback (recorded in JSON if invoked):** if a timing
  projection exceeds ~480 s, reduce main seeds to 12 (2000-2011).
  Never silently drop cells. (exp462's 476 jobs took ~12 s wall on
  this 8-core machine per REVIEW-round7.md; runtimes are reported
  in prose in the results section, never as JSON keys.)

## Primary gate (frozen)

Let eps*T50(leak) and its 95% bootstrap CI come from the exp462
fit, per leak arm, ordered by leak multiplier 1.0 -> 0.5 -> 0.25 ->
0.1 -> 0. Let C_clean = **0.3479** (code-exact half-displacement
constant derived above; ln2 = 0.6931 is reported as a secondary
constant, per (a)).

**PASS(leak-explains)** iff all three hold:
1. eps*T50 shifts monotonically toward C_clean as leak decreases
   (the sequence 1.0x -> 0x is monotonic in the direction of
   C_clean, i.e. non-increasing here since C_clean < 0.605);
2. the leak~0 (0.0x) CI includes C_clean;
3. the leak~0 CI excludes 0.605 (the exp462 baseline value).

**FAIL** otherwise. Secondary, pre-registered classifications
reported alongside (do not change the primary verdict):
- FAIL-invariant: max-min of eps*T50 across the five leak arms
  <= 0.04 (about 3x the exp462 CI half-width) — the constant is
  intrinsic to the protocol elsewhere than junction leak.
- vs ln2: whether eps*T50 moves monotonically toward 0.6931 and
  the leak~0 CI includes 0.6931 while excluding 0.605 (the (a)
  version of the same gate).
- Displacement curves D(eps*T) per leak (main + probe arms),
  50%-displacement eps*T per leak, and the measured D at each
  leak's fitted eps*T50 (interpolated on that leak's D curve):
  if eps*T50 is leak-invariant but D-at-threshold is the invariant
  across leaks, that is reported as the surviving invariant.

## Outputs

- `experiments/exp465_epsT_leak_limit.py`
- `results/exp465_epsT_leak_limit.json` (no wall-clock / runtime /
  elapsed / duration keys anywhere in the JSON)
- this file, with results appended after the run.

## Results (appended after run)

Run completed with the frozen design (20 seeds/cell, no fallback
invoked, no dropped cells; 1100 main + 100 probe jobs on 8 cores,
well within the 10-minute budget). Results JSON contains no
wall-clock/runtime/elapsed/duration keys.

**Verdict: FAIL(leak-explains)** — on the primary (code-exact)
gate and on the secondary ln2 gate. Classification:
**FAIL-invariant**.

### eps*T50 per leak level

| Leak (x baseline 0.05) | abs gap_scale | eps*T50 | 95% CI |
|---|---|---|---|
| 1.0 | 0.05 | 0.6167 | [0.6075, 0.6265] |
| 0.5 | 0.025 | 0.6173 | [0.6078, 0.6273] |
| 0.25 | 0.0125 | 0.6173 | [0.6078, 0.6273] |
| 0.1 | 0.005 | 0.6173 | [0.6078, 0.6273] |
| 0.0 | 0.0 | 0.6173 | [0.6078, 0.6273] |

Range across leaks = 0.0006 (<= 0.04 invariant criterion by two
orders of magnitude). Binary outcomes differ in only 1 of 220 jobs
between the baseline leak and any reduced leak (the same borderline
job at eps*T = 0.75, success 19/20 -> 18/20). Primary gate:
monotonic toward C_clean = 0.3479 fails (sequence is flat, ticking
*up* 0.0006, away from 0.3479); leak~0 CI excludes 0.3479 (and
excludes 0.605, as required, but inclusion of the clean constant is
the failing conjunct). Secondary ln2 gate: sequence is formally
non-decreasing, but the leak~0 CI [0.6078, 0.6273] excludes
ln2 = 0.6931 by a wide margin. Junction leak therefore does **not**
explain the exp462 offset from either candidate constant.

Note on the internal baseline: with fresh seeds 2000-2019 the
baseline-leak fit is 0.6167 [0.6075, 0.6265] vs exp462's
0.605 [0.592, 0.618] on seeds 900-919 — a ~0.012 seed-bank shift
with overlapping CIs. The leak comparison here is within-experiment
(same seeds at every leak), so the invariance conclusion is
unaffected.

### Measured displacement (the invariant that survives)

Realised tail-mean displacement D at clamp end, probe arm
(seed-mean; baseline leak vs leak~0 curves are identical to three
decimals at every checkpoint):

eps*T: 0.10  0.15  0.20  0.25  0.30  0.35  0.40  0.45  0.50  0.55  0.60
D:     0.178 0.260 0.328 0.389 0.450 0.500 0.550 0.591 0.631 0.668 0.698

50%-displacement eps*T per leak (interpolated, bracketed):

| Leak (x baseline) | eps*T at D = 0.5 | measured D at eps*T50 |
|---|---|---|
| 1.0 | 0.34794 | 0.7077 |
| 0.5 | 0.34791 | 0.7081 |
| 0.25 | 0.34790 | 0.7082 |
| 0.1 | 0.34789 | 0.7082 |
| 0.0 | 0.34789 | 0.7082 |

- The measured half-displacement point at leak~0, **0.34789**,
  matches the pre-registered code derivation **0.34788** to
  1e-5, and the baseline-leak value differs by only 5e-5.
  Derivation (b) is confirmed empirically: clamped cells really
  do receive two eps updates per step in `collective.step()`, so
  realised displacement at eps*T = 0.605 is ~70%, not the nominal
  single-rate 45.4% quoted for exp462. Main-arm D agrees
  (e.g. leak 1.0 and leak 0.0 both give D = 0.668 at eps*T = 0.55
  and D = 0.777-0.778 at 0.75).
- **Displacement-at-threshold is the invariant:** D at each leak's
  eps*T50 is 0.708 across all five arms (range 0.0005), while
  eps*T50 itself is leak-invariant at ~0.617. The success latch
  in this protocol sits at ~71% realised displacement toward the
  clamp voltage — not at the 50% midpoint of either the idealised
  ODE (ln2) or the code-exact double-update ODE (0.3479) — and
  junction leak during the clamp (mu*gap/eps <= 0.019 at baseline)
  moves neither the displacement curve nor the threshold.

### Interpretation

The leak hypothesis is dead in its stated form: perfect clamp
(gap_scale = 0) changes eps*T50 by +0.0006 and D50 by -0.00005.
The 0.605-vs-ln2 discrepancy is not a leak shift. Two protocol
facts now explain the numbers instead: (i) the code's double eps
application per step puts half-displacement at eps*T ~= 0.348,
so exp462's "45.4% displacement" understates realised
displacement (~70% at its fit); (ii) the write latch (release +
amputation readout, success h > 0.7) triggers at ~71% realised
displacement in this protocol, wherever that comes from
(post-release dynamics — the next place to look, since leak is
now excluded). Deposit recommendation: retire both ln2 and the
single-rate displacement accounting for this protocol; report
eps*T50 ~= 0.61-0.62 (leak-invariant, seed-bank dependent at the
~0.01 level) with realised D-at-threshold ~= 0.71.
