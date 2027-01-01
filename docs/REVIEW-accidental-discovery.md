# Accidental discoveries: findings bigger than the claim they were attached to

> **Superseded in part, 2027-01-01.** Candidate 2's constants come from runs
> whose clamp applied ε twice per step, and its ε/γ cliff does not exist: with γ
> varied 64-fold the rewrite holds 10/10 from ε/γ = 0.02 to 1.28 (exp470). The
> threshold is ε·T, and its value depends on the pass mark: 0.84, 1.24 and 1.84
> at h > 0.5, 0.7 and 0.9 (exp471). The "≈ ln 2" reading goes with the 0.65.
> Candidate 1 stands and is strengthened (P3′, exp452). See CLAIMS_AUDIT A22, A24.

**Scope & method.** Read-only mine of `experiments/` (exp1–exp460),
`results/`, `docs/` (PRIMARY_RESULTS rounds 1–6, CLAIMS_AUDIT, FALSIFICATION
ledger L1–L338, FIDELITY_CLOCK, PRICE_MAP_V2, THEORY, SYNTHESIS_FINAL,
HISTORY), `research/` and `paper/`. Every number below attributed to a
results JSON was recomputed from that JSON with a short Python check (means,
elasticities already deposited, threshold accuracies), not copied from prose.
Two deposit gaps found during the mine are flagged where relevant
(exp437/exp443 and exp8 results JSONs are cited in the ledger but absent
from `results/` at HEAD).

**Evidence grades.** `DATA-BACKED` = the effect is in deposited numbers and
survives recomputation. `MIXED` = numbers are real but the interpretation
rests on a model-internal mapping. `SPECULATION` = a unifying claim I am
proposing; the cited observations alone do not prove it.

| # | Candidate | Grade |
|---|---|---|
| 1 | Gompertz anti-law: a faster aging engine makes the hazard *less* Gompertzian | DATA-BACKED |
| 2 | The half-way write law: memory writes iff ε·T ≈ 0.65 (≈ ln 2?) | DATA-BACKED (constant identity = SPECULATION) |
| 3 | Junctions are a conditional denoiser with an exact-zero main effect; noise is the clock | DATA-BACKED |
| 4 | The self-extinguishing reference: a hijacked tissue rewrites the variable that would detect the hijack | DATA-BACKED |
| 5 | Temporal vulnerability lives only in boundary-free geometry — and a U-shaped "law" that was protocol censoring | DATA-BACKED |
| 6 | Price is not a scalar: boundary/volume prices the ends, binary μ-silence prices the middle | DATA-BACKED |
| 7 | Memory is diffuse over ~n modes; there is no silent direction and no rank-one kernel | DATA-BACKED |
| 8 | The register's value is stress-blind while its action is stress-gated, and its two memories cannot be separated by schedule or read | MIXED |
| 9 | Protection is wound-local wiring, not a global graph invariant (and decode-residual structure, coda B) | DATA-BACKED |
| Coda A | d-02: the generator overprices writable contrast by ~25%, and the "repair" falsifier is tautological in silico | DATA-BACKED (numbers) / audit-overridden reading |

---

## 1. The Gompertz anti-law: speed up the engine, flatten the hazard

**Observed.** Across four independently pre-registered variants, the
Gompertz slope β *falls* as the inflammaging rate h_sys rises:
exp450 elasticity −0.157 ± 0.036 (elasticity SE deposited), β/h_sys
collapsing 1.19 → 0.24 over h_sys 0.05 → 0.20; exp451 (h0 = 0) −4.68
(SE ± 2.25, some seeds fit β ≈ 3×10⁻¹⁰ — degenerate fits, treat the
magnitude cautiously); exp452 (odds link) −0.316 ± 0.020, β/h_sys
1.68 → 0.27; exp455 (odds link, h0 = 0) −1.90 ± 0.20. Verified directly
from `results/exp447_beta_sensitivity.json`: across the κ_noise sweep the
median lifespan moves monotonically 91.3 → 86.8 → 70.6 → 55.9 → 44.2 yr
while β traces an inverted-U 0.011 → 0.041 → 0.054 → 0.045 → 0.022.
Across h_sys ×0.5–×2, β drifts only 0.0565 → 0.0494 (elasticity −0.099,
INERT) while median lifespan moves just 73.1 → 67.0 yr. The exploratory
diagnosis in PRIMARY_RESULTS_ROUND2 (homogeneous cohorts, heterogeneity
off) pins the mechanism: β still collapses 0.027 → 0.0007 as h_sys goes
0.05 → 0.20, death-age spread *widens* (p10–p90 = 37–114 yr at h_sys 0.2),
because once the first senescent cells seed, a fast engine completes the
contagion quickly and death time ≈ random onset time set by the constant
`seed_rate` — a constant-rate onset is a flat hazard.

**Claimed at the time.** P3 ("the engine sets the Gompertz rate") and its
repair P3′ (odds link) were both pre-registered and both REFUTED; the
headline recorded was the negative: "the model produces a Gompertz-shaped
hazard, but no mechanism in it sets its rate" (CLAIMS_AUDIT A2/A3, A12, A15;
the corrected baseline β = 0.054 ± 0.002/yr replaces the withdrawn
"human-range" 0.090, and the cross-species ρ = 1.00 was withdrawn as
constructed, A4).

**Why it is bigger than realized.** This is not a failed parameter tweak,
it is a *sign-flip theorem* about a whole class of aging models: for any
single-onset contagion process, increasing the propagation rate makes the
hazard asymptote to exponential (memoryless onset), i.e. **β decreases as
the engine strengthens**. Gompertz escalation therefore cannot come from
burden growth rate alone; it requires either (a) an accumulation/
reliability architecture — death only after k of N subsystems fail, so
death time is a sum of waiting times, not a minimum — or (b) a hazard
link that is unsaturated exponential in burden. The κ_noise inverted-U
adds a second, purely statistical lesson with teeth: β peaks when the
mortality wave sits inside the fitting window (35–100 yr), so fitted β
is partly a window-position artifact in *any* model whose wave moves —
a warning that applies to empirical Gompertz fitting whenever lifespan
shifts. The authors noted the reliability-theory remedy (Gavrilov &
Gavrilova) in one paragraph of ROUND2; they did not state the anti-law
as a general result or test the k-of-N cure.

**Greater framework.** Reliability theory of aging; first-passage vs
branching-process hazards; late-life mortality deceleration as the
signature of onset-dominated (frailty-mixed) cohorts.

**Cheapest decisive test.** Reliability variant inside the existing
engine: death when ≥ k of N organ subsystems cross the senescence
threshold, scan k = 1…8 at fixed h_sys ladder, measure
elasticity(β, h_sys). Prediction of the anti-law reading: elasticity
flips sign past a critical k* (β collapse under k=1 becomes β growth
under large k). One parameter added, reuses exp447's harness verbatim.

**Grade:** effect DATA-BACKED (four variants, recomputed exp447);
the k-of-N cure is the untested prediction.

## 2. The half-way write law: ε·T ≈ 0.65, suspiciously close to ln 2

**Observed.** exp456 (`results/exp456_p6_eps_time.json`, recomputed):
the 24-cell (ε-multiplier × duration) grid is separated by the single
product ε·T. Using the code default ε = 0.04/h (`cultivation/bioelectric/
collective.py`), a threshold at ε·T = 0.646 (deposited logistic fit,
slope 13.8) classifies 23/24 cells correctly at the ≥5/10-rewritten
criterion; the two cells sitting exactly on ε·T = 0.64 split 5/10 and
3/10 — i.e. the threshold is at the grid's resolution limit, and
ln 2 = 0.693 classifies identically (also 23/24) on this grid. All four
matched pairs at ε·T = 0.96 rewrite 10/10 (rescue by doubling duration
when plasticity is halved). P5/exp453 independently brackets the cliff at
ε/γ ≈ 0.12 (γ default 0.25; ×0.5 ε → 0/10, ×0.71 → 8/10), i.e. the same
×0.71–0.75 boundary from the rate-ratio side. At ε·T = 0.65 the slow
target θ has moved 1 − e^−0.65 ≈ 48% of the way to the imposed voltage.

**Claimed at the time.** P6 PASS: "the memory threshold depends on
plasticity × exposure time (ε·T ≈ 0.65)" with wet-lab prediction W5
(duration at fixed dose, right-shift under slower ε). That is a product
rule. It was not framed as a *half-displacement latch*: the write
succeeds iff θ crosses the midpoint between ground and clamp during the
exposure — equivalently ε·T = ln 2 exactly if the criterion is 50%
displacement of a first-order ODE.

**Why it may be much bigger.** (a) If the constant is exactly ln 2, this
is not a fitted number but the analytic midpoint of the θ equation —
a candidate *universal* write criterion for any slow homeostatic memory
variable, independent of dose magnitude (dose-response in exp448 arm D
is separately sigmoidal in voltage, half-effect ≈ −29 mV). (b) THEORY.md
already states the same ε term does double duty — forced depolarization
rewrites θ (memory) while unforced noise random-walks θ (aging) —
"reprogramming and aging are two regimes of one mechanism." The
half-way law quantifies the first regime; nobody has checked whether
the aging regime is the same integral wandering across the same
midpoint criterion in reverse. (c) It predicts the anchor result of
candidate 4: an identity anchor protects iff it moves *less* than half
way during a hijack window — the same dimensionless boundary, read
backwards.

**Greater framework.** Bunsen–Roscoe reciprocity with a sharp latch
(it is reciprocity in ε×T only, with a cliff, not graded dose);
first-order latch/phase-transition in homeostatic plasticity;
duration–dose equivalence in pharmacological reprogramming generally.

**Cheapest decisive test.** Fine grid ε·T ∈ [0.50, 0.85] in steps of
0.05 at ≥ 20 seeds/cell distinguishes 0.646 from ln 2 = 0.693;
repeat at γ ∈ {0.25, 1, 4} to test whether the constant is
γ-invariant (universal) or protocol-bound. Both are pure re-runs of
exp456's harness.

**Grade:** collapse DATA-BACKED; identity with ln 2 and cross-regime
unification SPECULATION until the fine grid is run.

## 3. Junctions do nothing alone; noise is the clock; partial repair is an AND-gate

**Observed.** exp454 (`results/exp454_p4_information_loss.json`,
recomputed means over 20 seeds): I(V;M) young 1.553 bits, full aging
0.482, noise-only 0.565, gap-junction-decay-only 1.570 — junction decay
alone costs nothing (+0.018 bits, i.e. no loss), while the
noise-present contrast costs 0.083 bits (full − noise-only). exp459 P9,
per seed: state+noise repair alive-at-300 = [0.845, 0.830, 0.875, 0.840,
0.860]; adding junction repair changes exactly one seed by +0.005
(0.865) — junction repair's marginal effect is zero in 4/5 seeds to
three decimals, and junction-only repair equals no repair (median
~70 yr, 0% alive). exp458 P8 (`results/exp458_p8_repair_frontier.json`):
escape (>50% alive at 300) occurs at exactly 3 of 20 cells
(R10/c0.75, R10/c1.0, R20/c1.0) with minimum completeness
{10 yr: 0.75, 20 yr: 1.0, ≥30 yr: impossible}. Dose-rate does *not*
collapse the frontier: R20/c1.0 and R10/c0.5 share dose rate 0.05/yr
but alive fractions are 0.757 vs 0.185. exp460 P10 (near miss, FAIL by
the frozen gate): state-only benefit as the damage-driven noise fraction
φ goes 0 → 0.5 → 0.9 is ~+11 yr → ~+20 yr (median 112.5 vs 93.4) →
~+190 yr (median 287.0, 47% alive, all 5 seeds just under the bar).

**Claimed at the time.** P4 narrowed the exp5 framing on the spot
("junction decay alone does nothing; it only hurts when noise is
present — gap junctions as denoiser"), P9 named the noise clock, P8
named the frontier, P10 recorded the φ-dependence as exploratory.
Each is reported at its own scale.

**Why it is bigger than realized.** Three separate primaries converge
on one hierarchy nobody stated as a headline: **the noise source is the
aging clock; coupling is a variance-reduction channel whose loss is
invisible until noise exists; and repair completeness and period are
separate AND-gates, not a dose.** exp8's two-bottleneck arms add the
inversion the primaries miss: ungated connexin restoration propagates
corruption (chan > blind only when verification-gated; THEORY.md:
connexin boost ×1.06 when noise binds, ×0.94 vs codec when corruption
binds; "gap-junction decay was accidentally protective" — quarantine).
Taken together: restoring junctions in corrupted, noisy tissue is
predicted *harmful* unless the noise source is reset and writes are
verified — the opposite of the naive connexin-enhancement therapy.
And P10's steep φ-curve says the fraction of age-noise that is
damage-*caused* (φ), a single measurable number, decides whether
senolytic-style clearance alone can ever escape — benefit grows
~10× between φ = 0.5 and φ = 0.9, suggesting a self-sustaining repair
threshold near φ ≈ 0.9–1.0 that the frozen 50% gate missed by 3 points.

**Greater framework.** Shannon capacity as noise-variance/spacing
(exp8's channel cliff at t≈50–60 under default parameters); source vs
channel separation in information theory; SENS-style multi-class repair
with a strict hierarchy (source > channel > state); percolation-style
quarantine in epidemiology (coupling loss as firewall).

**Cheapest decisive tests.** (i) 2-D surface I(noise × GJ-decay) from
exp454's harness: locate where the GJ term changes sign (harmful →
protective quarantine) as corruption fraction rises — one grid decides
whether unconditional junction restoration is contraindicated.
(ii) exp460 with φ ∈ {0.95, 0.98, 1.0}: does state-only repair cross
>50% alive? (Authors' caveat stands: φ variants are not like-for-like
in absolute lifespan since feedback lowers early noise; within-φ arm
contrasts are the valid read.)

**Grade:** DATA-BACKED for the exact-zero junction effect, the AND-gate
frontier (dose-rate non-collapse verified), and the φ steepness;
the sign-flip/quarantine surface is the untested prediction.

## 4. The self-extinguishing reference (exp75): the hijack rewrites the detector

**Observed.** exp75 (`results/exp75_drag_remodeling.json`, verified):
the homeostatic drag |V − θ| on the failing arms averages 1.9–2.1 mV
(scale_free|fixed 1.91, |bfs 1.96, torus 2.13, random3 2.10) against a
registered threshold of 8 mV — hot cells = 0 and shed = 0 in every arm,
wall arms never move (edges 197 → 197, static error stuck at 11.92/
11.44 mV), while the passing path arm shows drag 0.33 mV. Diagnosis
deposited in the ledger: θ is plastic (ε = 0.04, relaxation ≈ 25 t.u.
≈ the 24 t.u. write window), so while the junction field smears V, θ is
dragged after it — "the cell's reference frame moves with the hijack."

**Claimed at the time.** Rung 4 of the star search: 2/6 gates, branch
"the refutation IS the discovery" — coherence requires an anchor slower
than the hijack. The follow-on work (exp76–79) built exactly that
anchor and the two-channel law, capped by exp84's quadrature law
err = √(eV² + eθ²), Spearman 0.999, median relative error 2.7%,
torus holdout ρ = 1.000 (3.1%).

**Why it is bigger than realized.** exp75 is stated as a wiring result;
its content is a general impossibility theorem for adaptive detectors:
*a single-timescale homeostatic variable cannot locally detect its own
incoherence, because the incoherence corrupts the measuring variable.*
That structure — detector co-opted by the corruption it should detect —
recurs far outside bioelectricity (immune tolerance to chronic
inflammation, synaptic scaling under drift, self-training collapse in
ML, sensor drift in control systems). Inside this repo it also quietly
explains three other results: why θ-mediated memory needs a second,
non-diffusing spec layer (φ_spec) at all; why senescence semantics
(exp16/D3) had to be discrete (a corrupted domain *is* the consensus —
exp8's local arm, "invisible from inside," is the same theorem in
maintenance clothing); and, speculatively, candidate 2's anchor form
(protection iff the anchor moves < ~half way during the hijack). The
ledger never elevates the theorem to a headline, tests its timescale-
ratio boundary quantitatively, or connects it to the ε·T constant.

**Greater framework.** Timescale separation / adiabatic invariants;
non-reciprocal adaptation; "reference-frame corruption" as a failure
class in homeostatic systems.

**Cheapest decisive test.** Sweep the anchor ratio ε_slow/ε in exp76's
setup and find the scale_free flip boundary; then test whether the
boundary sits at ε_slow·T_write ≈ 0.65 (candidate 2's constant) or at
a different dimensionless number. One battery, decides whether two
buried results are the same law.

**Grade:** mechanism DATA-BACKED (drag numbers verified, controls
anchored); unification with ε·T SPECULATION.

## 5. A deadline that exists only without boundaries — and the U-shape that was censoring

**Observed.** exp124 reported a non-monotone mu-silence deadline
D(γ) (γ=16 latest at 72 h, γ=64 collapsing to 36 h) and a mechanism
story to match. exp125's pre-run audit found the right flank was
protocol censoring: `star_dt = min(0.1, 1.2/(γ+deg))` makes the
pre-settle duration γ-dependent (73-cell walkage shrinks 58.4 h at γ=1
to 10.3 h at γ=64; pre-settle ends 82.4/82.4/59.0/34.3 h), so the
"72 h edge" and "collapse" cells never fired the mu-silence at all —
they were never-silenced controls breaking at P = 1.0. The mechanism
story was withdrawn in the same entry. Repaired deadline: monotone
(edge(4) = 48 h, edge(16) = 52 h real, edge(64) > 34 h censored).
Headline of the repair: grid2d and path *never break at any γ × any
real onset* (P = 0.0 flat, 224 runs) — the temporal vulnerability is
torus-specific, i.e. a property of boundary-free geometry whose intact
reservoir has no boundary anchor.

**Claimed at the time.** Withdrawn and repaired honestly (exp125,
5/7 gates). The deposit kept both the artifact and its retraction.

**Why it is bigger than realized.** Two distinct lessons, neither
elevated. Methodological: an entire mechanistic narrative (pinning
opens the ε channel, optimum at intermediate γ) was fitted to a
γ-dependent discretization artifact — arguably the cleanest
exhibit in the repo that protocol parameters correlated with the
independent variable manufacture physics; it retro-explained three
earlier deposits (exp105's γ=16 halving, exp98's star pricing) before
anyone checked the clock. Physical: *boundaries anchor identity
temporally.* The same boundary logic prices the reader (candidate 6),
carries the wiring fingerprint (exp421/435: interior commits dilute
the signal, AUC union 0.598 < boundary 0.633), and closes the
zero-substrate question (exp162: a memoryless medium with a pure
schedule fails at every onset, best err 9.449 vs bar 6.0, monotone in
onset — timing alone writes a partial pattern nothing carries).
"Boundary as anchor" is a cross-module principle the repo demonstrates
at least four times and states zero times.

**Greater framework.** Boundary conditions as information reservoirs;
surface-vs-bulk scaling (the same reason exp104's DEFAULT price decays
with n: path 2.91 → 1.66 mV, n = 100 → 784); artifact forensics for
γ-dependent time-stepping.

**Cheapest decisive test.** Matched pair: take grid2d/path and wrap one
axis (torus-ify) at identical n, degree and γ ladder with γ-independent
dt. Prediction: a deadline appears only in the boundary-free member.
exp125 already supplies the γ-independent repair for torus; the
wrap/unwrap contrast is the untested half.

**Grade:** DATA-BACKED (censoring arithmetic and 224-run null deposited);
the generalized boundary-anchor principle is MIXED (convergent
evidence, never tested as one hypothesis).

## 6. Price is channel-specific: the oracle prices the ends, μ-silence is binary in magnitude *and* phase

**Observed.** exp100 mapped 19 substrates into 4 DEFAULT / 6 V_PRICED /
9 TWO_DIAL with zero refusals. exp102 (`results/exp102_r5_price_oracle.json`,
verified): the old boolean gate false-refused 16/19 substrates whose
minimal cells all verify (84%); boundary-to-volume ratio predicts dial
class at Spearman 0.73 raw, class-mean ratios monotone (0.07 / 0.358 /
0.501), and is degree-flat on stars (ratio 0.402–0.408, std 0.0022 over
degree 49–199) matching exp99's degree-invariant prices. On the
honest walk-tax-free map the oracle weakens: exp114 Spearman 0.63,
class monotonicity REFUTED (MU0 v2-mean 7.12 > GAMMA0 5.55 against
cost order) — PRICE_MAP_V2's own domain statement: "the oracle prices
the ends." exp116: there is no clean phase attribution because *both*
phases kill — window-μ-only refuses 6/6 (errs 6.09–6.93 mV) and
settle-μ-only refuses 6/6 (6.94–7.91) while the μ-free corner verifies
6/6 (5.16–5.94); exp115: the μ = 0.01 rung buys nothing anywhere (0/6).
exp123: the deadline is conjunctive — cutting either channel alone
leaves P(break) = 1.0 at every onset including 0; only the dual cut
rescues (and exp124's correction adds: bipartite/complete also need μ
silence, refusing at every γ at default μ).

**Claimed at the time.** R5 recalibrated from boolean gate to "price
oracle" (ratio names the price, dials pay it), then PRICE_MAP_V2 issued
as the compiler-facing artifact with the ends-only domain statement.

**Why it is bigger than realized.** The buried finding is not the
oracle (ρ = 0.63 on the honest map is modest) but the *regime
structure*: cost is not one scalar per substrate. The cheap band pays
nothing, the middle band pays total θ-diffusion silence — binary in
magnitude (0.01 buys nothing) and binary in phase combination (any
μ-on window anywhere in the protocol fails the middle band, 6/6 both
ways) — and the geometry pair pays in coupling structure. A diffusion
that runs for 24 h *before* amputation or 15 h *after* commitment
destroys identity equally: the middle band's memory survives only in a
diffusion-silent protocol. Read generally: pattern identity in this
dynamics class is a *non-equilibrium privilege* of suppressed transport
in the reference variable, not a default. The bench-facing corollary
deposited in PRICE_MAP_V2 (rebuild speed predicts fidelity; frozen
walk collapses the size trend, exp110–112) is arguably the most
wet-lab-portable sentence in the whole price arc.

**Greater framework.** Channel-specific pricing (each transport channel
has its own currency); boundary-flux cost functionals; "silence" as a
resource in pattern maintenance.

**Cheapest decisive test.** Phase-resolved μ ladder: μ ∈
{0, 0.0015, 0.005, 0.015} in window-only and settle-only arms on the
torus middle band. exp116 shows both phases kill at full μ; the fine
ladder decides binary-vs-graded per phase (and whether the two phases
share one μ threshold — if they do, "any μ-on anywhere" is one law,
not two).

**Grade:** DATA-BACKED (all numbers in deposited JSONs/ledger);
the channel-specific-pricing synthesis is the authors' V2 form,
strengthened here only in emphasis.

## 7. No silent direction: morphological memory is extensive, not rank-one

**Observed.** exp119 (`results/exp119_memory_spectrum.json`, verified):
per-Laplacian-mode identity sensitivity on grid2d/torus/path/star —
top-mode energy share 0.017 / 0.018 / 0.012 / 0.013 (TAS's claimed
≥ 0.8 rank-one concentration refuted by ~50×). The silence test at
matched norm: static predicted error top-mode 3.209 vs low-mode
2.287 mV (ratio 1.4, no 0.1 mV silent subspace); dynamic 3.48 vs
2.556. Instrument validated: static prediction matches the real 15 h
dynamic settle within 0.27 mV. Honest nuance the ledger underplays:
amplitude anisotropy is real — top/bottom sensitivity ratios are
1.98× (grid), 3.14× (torus), 1.35× (path), 3.26× (star) — so the
spectrum is energy-diffuse but not isotropic; low-k writes are
cheaper, there is just no privileged or silent direction.

**Claimed at the time.** TAS-P1's accessible core (rank-one/anisotropic
memory kernel with silent orthogonal directions) REFUTED in both
directions; scope note owned (the paper's exact K_mem form was
access-blocked; only the accessible core was tested).

**Why it is bigger than realized.** Buried as an external-claim
refutation, it is actually a positive statement about this dynamics
class: identity retention is an extensive diffusion property spread
over ~n modes — memory cannot be compressed into a low-rank kernel or
addressed through a quiet subspace. That forbids a whole design family
(low-rank memory prosthetics, spectral-addressed writes) for any
substrate sharing this diffusion structure, and it rhymes with
exp109 (clean geometry decays with n) and exp104 (default price decays
with size) — all three say the pattern is held by the bulk transport,
not by a special direction. The repo's own language calls memory a
"diffusion property"; the quantitative form (share ~ 1/n, amplitude
anisotropy 1.3–3.3×) is in the JSON and was never propagated into a
scaling prediction.

**Greater framework.** Extensive vs low-rank memory in distributed
dynamical systems; holography inverted (everything is bulk here).

**Cheapest decisive test.** Spectrum at n = 400 on one substrate:
extensive predicts top share ≈ 1/400 ≈ 0.0025; any finite-rank
alternative predicts a constant share. One run separates the classes.

**Grade:** DATA-BACKED within the tested accessible core; the exact
TAS form remains untested by the authors' own scope note.

## 8. The register forgets in its values what it remembers in its actions

**Observed.** exp407: at blend g = 1.0 the committed values are
bit-identical between stress and no-stress arms (verified in
`results/exp407_invisibility_mechanism.json`: the `1|False` and
`1|True` error lists are element-for-element equal) — the commit layer
bypasses the dynamics (`written = φ_history`), so stress is exactly
invisible in the written value. exp411: the invisibility dissolves as
a threshold, not a gradient — |Δ| stays ≤ 0.024 mV down to g ≈ 0.12
then jumps to 0.509 at g = 0; Hill fit n = 2.22, g* = 0.117,
R² = 0.9996 vs linear 0.6344. exp412: the bypass transfers bit-exactly
to the human connectome graph (400/400 cells, Δ = 0.0 on 5/5 seeds).
Meanwhile exp410: the register's rescue action is stress-*gated*
(R_FULL +1.28 mV vs R_EVENT +0.16, unstressed ≈ 0) and tracks both dose
axes equally with opposite signs (ρ_stress +0.596 vs ρ_correction
−0.604, gap 0.008 against a 0.2 bar). exp425: splitting the write
schedule into separate registers leaves both correlations invariant
(ρ ≈ −0.53 / +0.58, per-host spread < 0.03, all four arms). exp432:
changing the read face (boundary / interior / union) leaves them
again invariant (ρ_stress 0.583 on every face).

**Claimed at the time.** Invisibility mechanism explained (saturation
bypass), dissolution threshold deposited (g* ≈ 0.117, refresh below
g* recipe landed at exp422, scaled at exp433), register duality
declared "irreducibly plural and irreducibly entangled," read-side
`g_ctx` blend named as the only remaining decomposition target.

**Why it may be bigger.** Put the two halves together and they
contradict in an instructive way: the committed *value* carries no
trace of stress above g*, yet the register's *action* is a clean
function of stress dose — provenance is erased in the state variable
and retained in the rescue dynamics. And the duality that carries that
provenance cannot be un-pluralized by separating writes (exp425) or
reads (exp432): an unsigned scalar register entangles insult-memory
and correction-memory in its blend dynamics itself. As a general
statement about scalar memory registers in adaptive tissues: one
channel cannot attribute its own rescue. (Coincidence flag: g* ≈ 0.117
sits close to candidate 2's ε/γ cliff ≈ 0.12 — different variables,
listed here only so nobody over-reads it.)

**Greater framework.** Identifiability limits of scalar latent state;
provenance erasure under saturated writes (any saturating commit —
synaptic, transcriptional — is stress-blind above threshold).

**Cheapest decisive test.** Two-register (signed/vector) variant of
the register in exp425's harness: if the dose correlations un-pluralize
with a 2-channel register, the entanglement is architectural and the
fix is named; if they persist, the duality lives in the walk dynamics
and no register redesign helps.

**Grade:** MIXED — the bit-exact invisibility and correlation numbers
are DATA-BACKED; the "scalar registers cannot attribute rescue"
generalization is one architecture deep.

## 9. Protection is wound-local, not a graph invariant (and the floor moves)

**Observed.** exp418: minimum substrate for stress protection
S_min = 4, sharp across five topologies — then exp424's full census
(11 non-isomorphic 4-node graphs × every 1- and 2-cell wound) corrected
it: protection exists at n = 3 (cycle family; path3 does not protect),
n = 2 fails on every graph; the floor is wiring-dependent, and none of
the three pre-named carriers (min-cut, cycle, bridge) reaches 90%
both ways. exp427's 9-form census: protective forms are the sparse
ones; cycle/min-degree candidates are *anti*-correlated; a post-hoc
"triangle-free" separator fit perfectly. exp431 on 8 never-run forms:
the triangle rule fails out-of-sample (K2,3 and K3,3 are triangle-free
and non-protective, 0/5) — union table (17 forms) instead fits
cycle-rank ≤ 1 AND triangle-free. exp439: that conjunction predicts a
6-form floor census with zero contradictions, minimal carrier path3
(3 nodes, 2 edges, a tree). exp440 forward test at n = 6–7: the rule
breaks — c6chord (one triangle) and c7chords (two triangles) protect
5/5; double_ring4 (triangle-free, cycle-rank 2) does not (2/5). The
ledger's own reading: at equal cycle-rank and edge budget, what
separates them is *where* the redundancy sits relative to the wound —
c6chord's triangle lies inside the wound region, double_ring4's second
ring hangs outside it.

**Claimed at the time.** A small-n conjunction law (23 forms, zero
contradictions at n ≤ 5), then honestly demoted to "RULE-LIMITED" at
n = 6–7 with the local-wiring hypothesis as the named successor.

**Why it is bigger than realized.** The sequence is a compact
disproof of global-invariant thinking for this property: every
whole-graph candidate (count, density, triangle, cycle-rank,
conjunction) fits some census and breaks on the next, while the
surviving variable is the wound region's *local* wiring. Protection
begins at a 3-node tree — "the merest second neighbor" — so it needs
no redundancy, loop, or hub; it dies by local redundant short cycles
near the wound. That is a percolation/local-motif structure, not a
topological invariant, and it predicts in advance that any
global-graph classifier trained at small n will break exactly the way
exp440 broke. It also reframes exp418's "S_min = 4": the sharp
universal count was a 5-topology sampling artifact (exp424's owned
correction) — minimal size is a distribution over wirings, not a
number.

**Greater framework.** Local motif / percolation thresholds in
distributed maintenance; wound-relative (boundary-relative) graph
properties — cf. candidate 5's boundary-anchor principle: the relevant
geometry is always relative to the wound/boundary, never global.

**Cheapest decisive test.** Exhaustive n = 6 census (~112 unlabeled
graphs × wound placements, exp439's battery runs in seconds): fit
wound-local features (min-cut to register boundary, local cycle
presence inside the wound region) against the conjunction. The local
hypothesis makes a pre-registered prediction on the full census;
the conjunction is already known to fail it at 2/8 forms.

**Grade:** DATA-BACKED (census sequence deposited, controls bit-stable);
the local-feature form is the untested successor.

### Coda B (same shape, decode side): the corpus residual is structural at every granularity

exp415: data-side uncertainty W_data = 0.0207 vs model-side decode axis
0.0805 (~4×); runs test on residual signs |z| = 17.21 (321 runs vs ~447
expected). Each repair cuts MAE and leaves the clustering:
per-block bias 0.2989 → 0.2552 (|z| 9.10 → 6.72, exp423);
group × plane 0.2317 (|z| 5.15, exp428); species 5.54, cut_f 4.66,
limiting 5-field k-NN 6.82 (exp430 — the finest bias *raises* |z*);
two-component decode form-change deepens |z| 5.15 → 5.47 (exp436).
exp138: the entire current-stack upgrade moved corpus MAE only
0.2900 → 0.2895, and the delta is estimator-grade (3 → 12 seeds); the
flat-prior variant regresses (0.2934). exp118 supplies the candidate
cause from the other side: plain-cutting rows record 42% abnormal
outcomes while the sim restores wild-type 100% — unmodeled
technique/health covariates in the record. Two explanations remain
live — missing upstream sim semantics vs unrecorded covariates — and
exp436's form-change used only the corpus's existing five fields, so
the new-field test is genuinely unrun. **Cheapest decisive test:**
add the sign/phase/temporal read features (exp142/145/148) as decode
covariates on exp428's frozen split; |z| collapsing below 3 finds the
missing channel, MAE falling with |z| persisting supports the
unrecorded-covariate floor. Grade: DATA-BACKED ladder; cause OPEN.

---

## Coda A. d-02: a 25% overprice, and a falsifier that cannot fail

**Observed.** exp416 found only 3/10 generator anatomies realizable in
the wet lab ({d-01, d-02, d-06}). exp437 built the minimal falsifier
from d-02's *nominal* contrast (falsifier bar 9.42 = nominal 10.0 −
band 0.58) and its own simulated arms landed at 7.41 / 7.86 / 7.41 /
5.94 mV — every arm below the bar; the chain substrate's write physics
caps near 7.4–7.9 mV at this geometry, i.e. the generator's anatomy
table prices patterns the substrate cannot fully write (achieved/
nominal = 0.74). exp443 "repaired" the falsifier by calibrating the
kill window to the achieved contrast (7.4110 − 0.58 = 6.8310) and
recorded CALIBRATED-AND-ALIVE — a verdict CLAIMS_AUDIT (A6) correctly
flags as tautological: achieved ≥ achieved − band holds for every
achieved value whenever band > 0, so the in-silico test cannot fail,
while the original non-circular gate (exp437, bar 9.42) said DEAD.
exp438 decomposes the unrealizability: hyperpolarization block
(d-04/05/07 below the −50 mV floor, opened by optogenetic inhibition
class), resolution block (d-10, graft span 0.05 → 0.02), clamp opens
none, pharmacological lattice is a no-op on this predicate; d-03/d-08
resist all four extensions; reachable set 3/10 → 7/10.

**Why it matters beyond d-02.** (a) The nominal-vs-achieved gap is a
*systematic* generator property (anatomy table overprices writable
contrast by ~25% on the chain), not a d-02 idiosyncrasy — and no
discount factor has been estimated across the 10 anatomies. (b) The
audit/ledger discrepancy is itself the lesson: ledger L338 still
records the tautological verdict as a resolution, while the audit
overrides it; the wet-lab threshold 6.83 remains legitimate as a
*prediction* for an independent measurement, illegitimate as in-silico
evidence (CLAIMS_AUDIT process rule 2: no threshold may be a function
of the quantity it tests). (c) Deposit hygiene: the ledger cites
`results/exp437_d02_wetlab_test.json` and the exp443 deposit, but
neither file exists in `results/` at HEAD (glob-checked) — the numbers
above survive only in ledger prose and the exp443 module's inline
recomputation. **Cheapest decisive test:** achieved/nominal ratio for
all 10 exp150 anatomies on ≥ 2 substrates, regressed on zone geometry
(span, contrast, position). If the shortfall is predictable, nominal
specs can be discounted ex ante and falsifiers pre-registered from a
substrate model — never from the achieved value under test.

**Grade:** numbers DATA-BACKED as ledger-deposited (with the deposit
gap flagged); the "systematic overprice" generalization is MIXED
(one anatomy measured).

## Also noticed, already realized by the authors (excluded from ranking)

- **Two-layer capacity** (exp23): protected memory tier stores patterns
  for free (I_anchor ≈ 1.000, zero maintenance) while expression I_V is
  budget-bound — the authors did elevate this (FIDELITY_CLOCK M18:
  the clock lives in the expression layer). No allocation policy beat
  cell order under scarcity; that null was not elevated.
- **Directional light cone** (exp49): regen-window pulses propagate
  forward from the wound face only (2.44 vs 0.00 mV 5 cells anterior) —
  recorded as a novel wet-lab prediction at the time.
- **Inverse-design framing dominates optimizer choice** (exp19/25,
  `results/cem_vs_ga_benchmark.json`): the CEM-discovered policy failed
  held-out by 1.2% vs HAND in exp19's single-pattern world, then beat
  HAND by +0.125 hold (0.625 vs 0.500, +14.4 yr median) under pattern
  competition in exp25; GA reached 95% of final in 20 evals vs CEM's
  60 at an identical endpoint (93.94 vs 94.13). HISTORY.md notes the
  exp25 surprise; the benchmarking lesson (single-pattern benchmarks
  under-price competition-serving policies) was never promoted to a
  headline. Grade: DATA-BACKED, minor.

## Cross-cutting synthesis (SPECULATION, flagged as such)

Five motifs recur across modules that were never analyzed together:

1. **Half-way thresholds.** ε·T ≈ 0.65 ≈ ln 2 (candidate 2); the
   amplitude-axis dose threshold between d = 0.25 and 0.5 (exp91:
   rates [0, 0, 1, 1, 1]); the ε/γ ≈ 0.12 cliff. Whether these are one
   "midpoint latch" principle or three unrelated sigmoids is untested.
2. **Boundary concentration.** Reader price ∝ boundary/volume (ends);
   temporal vulnerability only in boundary-free geometry; wiring
   fingerprint diluted by interior commits; protection local to the
   wound region. In every case the bulk is inert and the boundary
   carries the cost, the risk, or the information.
3. **Reference corruption.** The detector is co-opted (candidate 4);
   the value is blind while the action remembers (candidate 8);
   consensus cannot see its own jumped domains (exp8 local arm).
4. **Source > channel > state hierarchy.** Noise source removal is
   necessary (candidates 3, 6); coupling is a conditional, sometimes
   protective, channel (candidates 3, 6); correctness only pays when
   mortality reads it (exp6's codec ≈ local under proximity mortality,
   0.984×, resolved only under fidelity mortality, ×1.09 in exp8).
5. **Artifacts that mimic laws.** The censored U-shape (candidate 5),
   the window-position β peak (candidate 1), the tautological falsifier
   (Coda A), the monotone-preset species ρ = 1.00 (A4), the
   slice-stable 0.290 that was estimator noise (exp138). The repo's
   audit apparatus caught all five; none is collected as a
   methodological result in its own right.

Each motif is individually DATA-BACKED at the level of its citations
above; the claim that they are *one* underlying principle (e.g.
"identity in this dynamics class is a boundary-anchored, half-latched,
reference-relative property") is SPECULATION and is stated here only
as the cheapest generator of the decisive tests listed per candidate.
