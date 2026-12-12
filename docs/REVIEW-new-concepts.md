# New concepts — inventions grounded in this repo's modules, ranked by leverage/effort

*Read-only invention exercise. Nothing here is implemented, run, or claimed.
Every concept names the existing module/function to reuse, a concrete setup,
and a pre-registered-style pass/fail gate in the house style of
`docs/PRIMARIES*.md` (gates frozen before the run, fresh seeds, verdict
computed by code). "Near-term" = runnable with at most a thin adapter;
"wild" = the framing would reframe the repo if true and may well die.*

## 0. Grounding audit (how these were chosen — and what was deliberately not re-proposed)

Grepped all 373 `experiments/exp*.py` for the repo's own machinery. The
non-obvious gaps are mostly *un-crossed axes*, not missing code:

| Machinery | Experiments using it | Consequence |
|---|---|---|
| `ClusterRSCodec` / `rs_erase_decode` (`coding/reed_solomon.py`) | **1** (`exp6`, proximity mortality) | The true RS erasure decoder has **never run under fidelity mortality** — the one regime where exp6's own negative says correctness can pay. exp8's winning "codec" is `FidelityCodec`, a different (consensus+archive) device. |
| `bp_smooth` (`coding/belief_prop.py`) | **0 direct** (only inside `CultivationCodec`, exp6/exp7) | Gaussian BP has never been benchmarked standalone against RS/local under *correlated* (regional-jump) errors, the error shape BP's independence assumptions handle worst. |
| `phi_integration` / `linearized_phi` (`information/phi.py`) | **1** (`exp5`, static, young) | Φ has never been tracked along an aging trajectory, never correlated with remaining lifespan, and never computed on an aged Jacobian. The documented negative T2.3d (linearized Φ is coherence-blind) is still open. |
| `measure_lightcone` / `regen_lightcone` (`cognitive/lightcone.py`) | 6, all young `BioElectricCollective` (hours) | Lightcone speed has never been measured *in an aging cohort* (decaying G, growing σ over years), nor tied to codec read deadlines. |
| `MLP` (`inverse/mlp.py`) | **0** | The repo owns a surrogate-model module that no experiment has ever imported. |
| `basin_escape` (`bioelectric/morphospace.py`) | **0** | Attractor-escape has never been measured as a rate vs noise. |
| `AgingCohort.A` | hardwired 1-D line (`aging.py`: `diag(ones(n-1))`) | Aging + codec + senescence semantics have **only ever run on a chain**, while substrate/price/compiler axes span path→grid→torus→scale-free→connectome (`substrate/graph.py`, exp100–exp189 price maps). Aging on a graph needs one adapter (parameterize `A`); nobody has paid it. |
| `SemanticsCohort` (S0–S3 death semantics) | exp16–exp28, short/composition scale | Death-as-write was tested at composition scale (exp16 arm C/D, K=300, 170 yr) but never crossed with *true RS erasure decoding* — which is where S3 "broadcast" (death creates neighbouring **errors**, not just erasures) should bite hardest: errors cost RS 2× erasures. |
| `compile_anatomy` (price/oracle maps) | 68 experiments | The price oracle (boundary-to-volume → reader dial cost, exp102/114/117, ρ≈0.63–0.81) has never been asked to predict anything about *aging or lifespan* — only simulation dial cost. |
| `pattern_fidelity` (function, `fidelity.py`) | 0 direct in experiments (cohort `global_fidelity()` used instead) | Minor; the fidelity *clock* (ρ≈0.45 vs remaining life, exp8) exists, but see C1/C4: nobody has tested whether fidelity predicts death in the **proximity** cohort (`AgingCohort`), where it is epiphenomenal by construction. |

Already done and **not** re-proposed: ε·T memory threshold (P6), repair-frontier
monotonicity (P8), noise-clock necessity (P9), damage→noise feedback φ (P10,
FAIL near-miss), senescence-shape discrimination (exp16 arm A), pattern-ledger
migration (exp16 arm D), universal/adversarial *reader* media (exp137/181 —
adversarial substrates for the compiler read, **not** adversarial corruption
against the codec; see C7), deadline/settle dials on the price map
(exp110–exp134), memory-spectrum anisotropy (exp119), novel-target
*discoverability* in young collectives (exp11; aging them is C2).

**Two grand-unification hypotheses** are formalized where they can be killed
cheapest: **GU-A "price is aging"** (C10) and **GU-B "death is decode
failure"** (C1). Two secondary unifications: **GU-C "temperature explains
Gompertz"** (C8) and **GU-D "three clocks, one collapse"** (C4+C5, shared
lead–lag protocol in §3).

Ranking is leverage ÷ effort. C1–C3 are near-term and cheap; C10 has the
highest ceiling and the highest adapter cost, hence last.

---

## C1 — Senescence as syndrome: death is RS decode failure *(GU-B; near-term; Rank 1)*

**Idea.** In `FidelityAgingCohort` the senesced mask `cohort.senesced` is a
*known-location erasure pattern* and live-cell cluster jumps are *errors*.
That is exactly the input alphabet of `ClusterRSCodec.decode(observed, dead)`.
So: at each snapshot age, quantize each individual's cluster means, hand the
codec (n=12 clusters, sweep k) the observed symbols + the true senesced
erasure mask, and ask whether **decode success/failure predicts imminent
death better than the senesced fraction s(t) or raw fidelity** — i.e. whether
mortality onset sits on the RS frontier `2e + s ≤ n − k` rather than on a
burden threshold. Senescence-as-syndrome-decoding-failure: the tissue dies
not when enough cells are dead but when the *remaining pattern is
unrecoverable in principle* from the survivors. The S3 "broadcast" semantics
(`SemanticsCohort`, death writes depolarization into neighbours) then has a
sharp coding-theoretic meaning: broadcast converts erasures (cost 1) into
errors (cost 2), halving the correctable senesced burden — a prediction no
one has tested because RS decoding and death semantics have never met.

**Why this repo.** It is the only codebase holding, simultaneously, a true
GF(256) RS erasure decoder (`coding/reed_solomon.py: ClusterRSCodec`,
`rs_erase_decode`, `rs_syndromes`), a fidelity-mortality cohort whose hazard
is *not* s(t) (`bioelectric/fidelity.py`), a senescence-semantics cohort
with four death-write modes (`bioelectric/senescence_semantics.py:
SemanticsCohort`, `DEATH_SEMANTICS`), and pre-registered gate discipline.
exp6 already proved the complementary negative (RS cannot pay when mortality
ignores correctness) — C1 runs the decoder as a *diagnostic* precisely where
correctness is the hazard.

**Experiment sketch.**
- *Reuse:* `FidelityAgingCohort` (exp8 regime: `kappa_noise=0.032`,
  `lambda_gap=0.024` via `AgingParams.with_updates`, `jump_rate=0.005`,
  `f_crit=0.62`), `ClusterRSCodec(n=12, k∈{6,8,10}, levels=16)`,
  `quantize`/`_cluster_means` pattern from `FidelityCodec`, `validation/stats.py`
  (`spearman_ties`, `bootstrap_ci`). Drive the cohort with
  `run(years=130, intervention=probe)` where `probe` fires at snapshot ages
  {30,40,50,60,70,80} (the cohort already snapshots at 30/40/50/60).
- *Arms:* (i) diagnostic-only, no maintenance (does decode failure *lead*
  death?); (ii) same cohort under `SemanticsCohort` S0 vs S3 (does broadcast
  move the frontier to half the burden, as 2e+s predicts?).
- *Primary metric:* per-individual decode success (syndromes zero after
  `rs_erase_decode` with senesced-as-erasure mask) vs (a) time-to-death,
  (b) s(t), (c) `global_fidelity()`. Frontier alignment: logistic boundary in
  the (e,s) plane (e = fraction of live clusters whose quantized mean ≠
  archive symbol) vs the f_crit hazard onset.
- *Pre-registered gates (proposed):* **G1a** decode success ≥80% at age ≤40
  in ≥4/5 seeds; **G1b** ≥60% of deaths are preceded (within 10 yr) by first
  decode failure, and decode failure leads death by median ≥5 yr;
  **G1c** Spearman(decode-success, remaining lifespan) exceeds
  Spearman(fidelity, remaining lifespan) by >0.10 (paired bootstrap CI
  excludes 0) — i.e. the syndrome beats the clock it would replace;
  **G1d (S3 arm)** the (e,s) frontier under broadcast sits at ≤0.65× the
  stasis frontier's correctable burden. PASS = G1a+G1b+G1c (G1d reported
  confirmatory for the semantics claim).
- *Compute:* cohort runs are vectorized (K=300×60, 520 steps); decode is
  12-symbol GF(256) Gaussian elimination per individual per snapshot —
  trivial. ≈1–3 min/seed; 5 seeds × 2 arms ≈ <30 min total.

**Amazing either way.** If G1c passes, "aging" in the fidelity regime is
literally the approach to a decoding-theoretic boundary, and the fidelity
clock (exp8, ρ≈0.45) is a shadow of syndrome weight — the repo's coding and
aging axes become one theorem. If decode success stays >80% right up to
death, GU-B is dead in its sharpest form and mortality is *not*
information-theoretic recoverability — equally clarifying, and it would
redirect the codec programme from erasure tolerance to error tolerance.

**Risks/confounds.** Quantization mismatch: RS uses 16 levels (~4 mV) over
[−70,−10] while fidelity mortality uses 7 levels (`level_span` ≈10 mV) — the
decoder may fail on sub-quantum drift the biology ignores; mitigate by also
running `levels=8` and reporting both, pre-declared. Archive circularity:
decoding against `theta0` assumes the archive is intact; under S1/S2 the
archive itself is written by deaths, so G1d must use the *cohort's current*
anchor/ledger, not `theta0` (use `SemanticsCohort.pattern_ledger`). Snapshot
coarseness (10-yr grid) can manufacture "lead time"; use 2-yr probes near
deaths in a confirmatory sub-arm.

---

## C2 — Novel morphologies senesce faster: boundary count is a lifespan dial *(near-term; Rank 2)*

**Idea.** All novel-target work (`morpho_engineering.target_third_eye /
target_ladder / target_mirror / target_dual_zone`, `novel_boundary_count`)
asked whether a novel morphology can be *written* (young collective, exp11).
Nobody asked whether it can be *kept*: does a tissue whose target pattern
has more internal boundaries (more level discontinuities) lose fidelity
faster under the aging engines and die earlier under fidelity mortality?
`AgingParams.target0` already accepts an arbitrary target, the fidelity
cohort already excludes pattern-edge cells from its metric (`_fid_keep`),
and `eval_policy(..., target0=...)` already threads a custom target through
the inverse-design stack. The prediction to kill: **KM median lifespan
under fidelity mortality decreases monotonically with `novel_boundary_count`**
(after matching mean target level), because every extra boundary is extra
edge-guard-excluded, jump-exposed, codec-write-hungry surface.

**Why this repo.** Nowhere else do "engineer a morphology nobody evolved"
(CEM clamp discovery, `discover_protocol`) and "age that morphology"
(`FidelityAgingCohort`) coexist as interchangeable target vectors. In
biology this is the untested claim that *de novo* patterns are intrinsically
fragile — a morphogenetic senescence risk factor, invisible to chronological
age.

**Experiment sketch.**
- *Reuse:* `morpho_engineering` target constructors (adapted n=100→60 by
  resampling zone fractions; all are fraction-based), `FidelityAgingCohort`
  with `AgingParams(target0=...)`, `novel_boundary_count`, `quantize` to the
  cohort's 7 levels; `AgingCohort.summary()` KM median.
- *Arms:* targets {wildtype, dual_zone, third_eye, ladder, mirror} ×
  {no maintenance, `FidelityCodec` exp8 handschedule} × 5 fresh seeds,
  K=300, 130 yr, exp8 reduced-noise regime. Include a *boundary-matched
  control*: a wildtype-geometry target with the same boundary count but
  archive-native levels (separates "novelty" from "boundary count").
- *Primary metric:* KM median lifespan and fidelity-decay slope
  (Spearman ρ of `global_fidelity` vs age, already the exp8 clock readout),
  per target; correlation with `novel_boundary_count`.
- *Gates (proposed):* **G2a** Spearman(boundary_count, KM median) ≤ −0.8
  across the 5 targets (seed-mean); **G2b** the boundary-matched control's
  lifespan lies within 10% of the novel target at the same boundary count
  (boundary, not novelty, is the dial) — or its failure is the result,
  reported as "novelty per se". PASS = G2a.
- *Compute:* 5 targets × 2 arms × 5 seeds = 50 cohort runs ≈ 25–75 min.

**Amazing either way.** A boundary→lifespan law would mean the compiler's
price map (exp102: boundary-to-volume prices the *reader*) and mortality
share one geometric dial — feeding GU-A (C10) from the aging side, with zero
new code. A null (all targets age identically once level-matched) kills a
seductive intuition cleanly and certifies novel morphologies as
maintenance-equivalent citizens — big for the morpho-engineering programme.

**Risks/confounds.** Edge-guard interaction: `_fid_keep` excludes boundary
cells, so high-boundary targets get *flattered* fidelity — pre-declare a
secondary metric without the guard (`pattern_fidelity` on all cells; the
function exists in `fidelity.py` even though no experiment calls it).
Target-mean confounding (novel targets sit at different mean voltages →
different jump destinations); the boundary-matched control is the guard.
n=100→60 resampling must keep zones cluster-aligned (12 clusters × 5 cells)
or jumps and zones misalign artefactually.

---

## C3 — The RS decoder that never ran where it matters: RS vs BP vs local under fidelity mortality *(near-term; Rank 3)*

**Idea.** exp6's verdict ("codec ≈ local") was fully explained by its
mortality model ignoring written-value correctness, and exp8 then crowned a
*non-RS* codec. The actual RS erasure decoder (`ClusterRSCodec.decode`:
dead clusters reconstructed from parity, `rs_check` gate) has still never
been run as maintenance under fidelity mortality, and Gaussian BP
(`bp_smooth`) has never been run at all as a standalone maintenance read.
Three decoders, one physics, matched parity/write budget: **local**
(consensus only), **BP** (graph-smoothed read → archive verify → write),
**RS** (erasure-decode dead clusters from parity → verify → write),
**FidelityCodec** (exp8 incumbent). The non-obvious part: parity in this
repo was previously found to fail when stored *as tissue setpoints*
(smoothing erodes it, `cultivation_codec.py` header) — but that test stored
parity in the *channel*. Here parity lives in the archive (theta0-derived
symbols, as designed) and the tissue only carries data clusters. Sweep the
parity budget (n−k ∈ {2,4,6} of 12) as the experimental dial: the claim is a
**parity cliff** — RS maintenance gain is ~0 below the (e,s) frontier of C1
and jumps above it, a shape neither BP nor local can produce.

**Why this repo.** `CultivationCodec.maintain(cohort, preset, mode)` already
implements read→denoise→verify→write with modes; `FidelityCodec.maintain`
is vectorized batch-mode with the same signature shape; `bio_channel.py`
channel presets (`young…ancient`: meas_noise/dropout/symbol_err) give the
degraded-channel axis along which exp8 found verification pays (×1.06).
This is the bake-off exp6 and exp8 each did halfway, on the only mortality
model where the answer is not predetermined.

**Experiment sketch.**
- *Reuse:* `FidelityAgingCohort` run-loop with `intervention=` callable
  (exp8 pattern), `ClusterRSCodec`, `bp_smooth` (`coding/belief_prop.py`),
  `CHANNEL_PRESETS`/`corrupt_symbols` for the read channel,
  `FidelityCodec` as incumbent arm, `validation/stats.py` bootstrap CIs,
  exp8's isolated-fidelity regime + its ×2.5 degraded-channel regime.
- *Arms (matched write budget, 6 cells/cycle, every 5 yr from 30 — exp8
  handschedule):* none / local / BP / RS(k=10,8,6) / FidelityCodec.
  5 fresh seeds, K=300, 130 yr.
- *Primary metric:* median-lifespan ratio vs none and vs local (the exp8
  gate quantities, T3.1a/b), per decoder; parity-cliff shape = gain vs n−k.
- *Gates (proposed):* **G3a** RS(k=8) beats local by ≥1.03 median ratio in
  ≥4/5 seeds (exp8's own gate bar, now for the real RS); **G3b** RS gain is
  non-decreasing in parity (n−k: 2→4→6) with a jump ≥0.05 between
  consecutive rungs (the cliff); **G3c** in the degraded channel RS ≥ BP
  (correlated jumps favour archive parity over graph smoothing). PASS =
  G3a+G3b.
- *Compute:* RS decode per cycle is Gaussian elimination on ≤12 symbols ×
  K individuals — the expensive direction is cohort stepping, not decoding.
  8 arms × 5 seeds ≈ 40–80 min.

**Amazing either way.** If RS finally wins where exp6 said it couldn't
matter and exp8 never asked, the repo's founding codec claim (THEORY §4,
"RS across spatial clusters") gets its first honest confirmation *and* the
parity cliff becomes a designable quantity (how much redundancy buys how
much life). If BP or the incumbent still wins at matched budget, the RS
layer is ornamental in this physics — a result worth more than another
positive, because it would retire a decade of framing in one run.

**Risks/confounds.** Budget fairness is everything: RS parity clusters are
not tissue cells — pre-declare that parity is archive-side (free storage,
costed only via write budget, identical across arms) or the comparison is
unfair by construction. `CultivationCodec` is per-individual loop code
(slow at K=300); write the RS arm vectorized like `FidelityCodec.maintain`
or drop K to 150 and say so. The 16-vs-7 level mismatch (C1) applies to
maintenance too — a failed RS arm could be a quantization artefact; include
the levels=8 arm pre-declared.

---

## C4 — Φ as an aging clock: does integration collapse before fidelity? *(GU-D, half 1; near-term/med; Rank 4)*

**Idea.** Φ has only ever been measured on young, static linearizations
(exp5: peaks at intermediate coupling, ~0 modular, real connectome motifs).
Aging in this repo is a *scheduled walk of the Jacobian*: G(t)=G₀e^(−λt),
σ(t)=σ₀e^(κt) (`AgingParams`). So compute `linearized_phi(J(t))` along that
walk and ask the clock question the fidelity clock (exp8) answered for
pattern fidelity: **does Φ decline monotonically with age, and does it lead
or lag fidelity/senescence?** If Φ collapses *before* fidelity crosses
f_crit, integration loss is the early-warning variable and the "cognitive"
axis (Stage 4) becomes a prognostic instrument for the aging axis. If Φ is
flat while fidelity falls, the IIT axis is decoration on this physics —
also a publishable kill.

**Why this repo.** `information/phi.py` already provides
`phi_integration` (exact ≤12 cells, sampled bipartitions beyond),
`linearized_phi(J, dt, Q)`, and `connectivity_family_phi`; the aging
Jacobian is analytic from `BioElectricCollective.step` dynamics
(dV/dt = γ(θ−V)+ΣG(Vⱼ−Vᵢ); dθ/dt = ε(V−θ)+μΣA(θⱼ−θᵢ)) — blocks are
γ, ε, μ and the graph Laplacian scaled by G(t). No other toolkit has an
aging schedule *and* an exact small-system Φ in one process.

**Experiment sketch.**
- *Reuse:* `linearized_phi`, `phi_integration`; construct J(a) at age a from
  `AgingParams` (γ=0.25, ε=0.04, μ_θ=0.003, G(a)=g0·e^(−λa), Q from σ(a));
  `FidelityAgingCohort` for the fidelity/senescence traces on the same
  seeds; `validation/stats.py` Spearman/bootstrap. Use n=12 cells for the Φ
  arm (exhaustive bipartitions, 2^11) and n=60 for the fidelity arm, with the
  size-transfer caveat pre-declared; add one n=16 sampled-bipartition arm
  (`max_bipartitions=512`) as bridge.
- *Arms:* age grid a∈{0,10,…,100}; dial decomposition ×3 {full aging,
  noise-only (G frozen), GJ-only (σ frozen)} — mirroring P4's decomposition
  (`docs/PRIMARIES_ROUND2.md`, exp454) so Φ inherits an attribution.
- *Primary metric:* Φ(a) per dial-arm; lead–lag Δ = age at Φ→50% of Φ(0)
  minus age at fidelity→50% (from the cohort arm) and vs s(t)=50%.
- *Gates (proposed):* **G4a** Φ declines monotonically (Spearman ρ(age,Φ)<−0.9,
  pooled seeds) under full aging; **G4b** |Δ| is reported with CI and the
  sign is decisive: Φ-half-life − fidelity-half-life excludes 0 (either
  direction is a result; *non-monotonicity* is the failure); **G4c** the
  P4-pattern holds for Φ too (full-aging drop > noise-only drop, paired
  bootstrap) or Φ is a pure noise thermometer.
- *Compute:* dominant cost is Φ per (age × arm × seed): exhaustive n=12
  Lyapunov solves are seconds each; budget ≈ 11 ages × 3 arms × 5 seeds ×
  ~5–20 s ≈ 15–60 min. The n=60 fidelity arm is minutes.

**Amazing either way.** A leading Φ makes integration a *prognostic* —
the first bridge between the repo's IIT axis and its mortality axis, and a
concrete target for wet-lab proxies (integration measures on aged-tissue
recordings). A flat Φ under proven fidelity collapse would be the cleanest
 demonstration that linear-Gaussian Φ cannot see aging — forcing the
time-resolved instrument (C9) or retiring Φ from the aging story.

**Risks/confounds.** Subsystem Φ (n=12 window of a 60-cell tissue) is not
whole-tissue Φ; the n=16 bridge arm only partially covers this — state it.
`linearized_phi` discretizes with `A=I+dt·J` (Euler, dt=0.1 default): at
aged (small-G) Jacobians this is benign, at young large-G it may distort;
pre-declare a dt sensitivity check. Φ's known blindness to *coherence*
(T2.3d) means a null here does not kill trajectory-Φ (C9) — the gates above
are written so the null is interpretable, not ambiguous.

---

## C5 — Horizon collapse: the lightcone shrinks with age, and the codec goes blind cell-by-cell *(GU-D, half 2; near-term/med; Rank 5)*

**Idea.** `measure_lightcone` gives the paired-trajectory causal horizon:
how far (cells) and how fast a one-cell pulse influences the collective —
junction-carried, collapses under blockade (exp42). Aging is a slow
lane-closure: G(t) decays, σ(t) grows. So the horizon is a *function of age*,
and it should cross a functionally important length: the codec cluster
(5 cells at n=60/12 clusters) and the BP neighbourhood. **Hypothesis: the
influence horizon falls below cluster size at a predictable age, after which
consensus reads inside a cluster are causally disconnected — maintenance
writes become unverifiable-by-consensus even while the archive is intact.**
That would explain, mechanistically, *when* exp8's codec stops paying and
*when* channel boost turns harmful (T3.1e: un-quarantining corrupted tissue)
— boosting G re-opens the cone into corrupted regions. Nobody has measured
the cone in an aging cohort; exp42/49 are young collectives over 24 h.

**Why this repo.** The paired-trajectory instrument exists
(`cognitive/lightcone.py`, same-seed identical RNG ⇒ divergence *is*
influence, zero averaging), the aging dials exist as explicit schedules
(`AgingParams.lambda_gap/kappa_noise`), and the functional lengths exist
(cluster_len, BP graph). The deadline literature (exp124/132: settle/walk
deadlines on the price map) is the same physics at compile time — C5 is its
aging-time twin.

**Experiment sketch.**
- *Reuse:* `measure_lightcone` protocol adapted to `AgingCohort`:
  clone a settled cohort (same seed ⇒ identical RNG streams; **gate: a
  null-pulse clone must diverge by exactly 0**), clamp one cell in clone B
  at target age a (apply the age-a G/σ dials first: run clone to age a,
  then pulse), track per-cell |ΔV| horizon + θ-residue over the following
  window — `measure_lightcone`'s return dict shape. Cross-check on
  `BioElectricCollective` with manually decayed `gap_scale`/`noise_std`
  (hours-dial version, cheaper, existing code path verbatim).
- *Arms:* ages {0,20,40,60,80} × gap_scale {aged-schedule, frozen-young} ×
  5 seeds; pulse at chain centre and at a cluster boundary.
- *Primary metric:* horizon(a) in cells, time-to-cluster-span, and the
  crossing age a* where horizon < cluster_len; secondary: θ-residue
  `cells_above_1mv` (the memory the cone leaves, exp42 LC-G4).
- *Gates (proposed):* **G5a** horizon(a) non-increasing in a (pooled
  Spearman <−0.8) under the aged schedule and flat under frozen-young;
  **G5b** a* exists within [20,100] and precedes the fidelity-clock
  half-life by a CI-excluding margin (lead) *or* follows it (lag) — either
  ordering is the result, no-crossing is the failure; **G5c** under
  GJ-blockade-at-pulse (gap_scale=0.05) horizon collapses at every age
  (exp42 replication inside the aging instrument).
- *Compute:* paired n=60–100 runs over ≤24 h windows are seconds;
  cohort-clone arm needs K small (use K=20 probe cohorts, not 300) —
  ≈10–20 min total.

**Amazing either way.** A horizon crossing that precedes fidelity collapse
gives the repo a *causal* early-warning variable with a mechanism (reads go
blind before patterns go wrong) and a design rule (maintenance period must
beat cone transit time — connecting P2's sustained-beats-one-shot to causal
reach). No crossing (horizon stays ≫ cluster at all survivable ages) kills
the "codec goes blind" story and certifies consensus reads as causally safe
throughout life — also decision-relevant for every codec result since exp6.

**Risks/confounds.** Clone fidelity is the whole instrument: `AgingCohort`
draws one RNG stream for the whole (K,n) array, so a deepcopy clone stepped
in lockstep *should* stay bit-identical pre-pulse — the zero-divergence
null gate is mandatory and cheap; if it fails, fall back to the
`BioElectricCollective` dial version only and say so. Pulse amplitude
(0 mV clamp = +20–50 mV excursion) interacts with aged θ drift; pre-declare
pulse_v and a half-amplitude arm. Horizon threshold ε=0.5 mV (exp42) vs aged
σ: at old ages background divergence from *any* desync swamps ε — the
paired design is exactly the defence, provided the null gate passes.

---

## C6 — Adversarial morphogenesis: the minimum flip is a measurable margin, and aging eats it *(near-term; Rank 6)*

**Idea.** `discover_protocol` CEM-searches clamp protocols u that *achieve*
a target; the inverse problem nobody ran is the margin: **what is the
smallest protocol perturbation δu that flips the outcome** (settled
fidelity below bar / head-likeness crossing)? That minimum-flip energy is a
morphogenetic adversarial margin — the distance from "written pattern" to
"nearest wrong attractor" in intervention space. Two predictions: (i) novel
targets (third_eye, ladder) have *smaller* margins than wildtype at equal
settled fidelity (they are shallower attractors — C2's mechanism, measured
directly); (ii) the margin shrinks with the noise dial σ, i.e. aging as
margin erosion, giving `basin_escape` (currently used by **zero**
experiments) a quantitative job: escape rate ∝ exp(−margin²/2σ²)-style
scaling.

**Why this repo.** `morpho_engineering.evaluate_protocol` /
`ClampProtocol` / `discrete_fidelity` / `regeneration_test` are a complete
force→release→settle→score pipeline; `cem_optimize` exists twice over
(`inverse/cem.py`, and inside `discover_protocol`); `morphospace.basin_escape`
is sitting unused with exactly the tol-based escape semantics needed.

**Experiment sketch.**
- *Reuse:* `discover_protocol(target, seed)` to get u* per target (2 seeds,
  pop=50, iters=15 as deposited); then `cem_optimize` with flipped objective:
  minimize ‖δu‖₂ (site-voltage × duration metric, pre-declared) subject to
  `evaluate_protocol(u*+δu)` settled fidelity < 0.5·(u* fidelity) or
  `basin_escape` True; warm-start from u*. Noise arm: `LatchingCollective`
  with `noise_std` ∈ {0.3 (default), 1.0, 2.0, 3.0} mV.
- *Arms:* targets {wildtype, third_eye, ladder, mirror} × 3 seeds;
  noise ladder on wildtype + smallest-margin target.
- *Primary metric:* margin ‖δu*‖ (and its site/duration decomposition);
  margin(σ) curve.
- *Gates (proposed):* **G6a** a flip is found within the CEM budget for every
  target/seed (the margin exists and is finite); **G6b** mean margin ordering
  novel < wildtype (paired by seed, CI excludes 0) *or* the null is reported;
  **G6c** margin(σ) is non-increasing and log-margin vs 1/σ² is linear
  (R²>0.8) — the Kramers-shaped signature that feeds C8.
- *Compute:* `evaluate_protocol` ≈ 3000 steps × n=100 ≈ ≤1 s; atrocity
  budget: 4 targets × 3 seeds × (discover ≈750 evals + margin ≈750 evals)
  ≈ 18k evals ≈ 20–40 min. Noise ladder adds ~10 min.

**Amazing either way.** A finite, target-ordered margin turns "basin depth"
from metaphor into a number with units (mV·h of clamp), comparable across
targets and substrates — and if margins order as C2 predicts, C2 gains a
mechanism. If wildtype margins are *not* larger, attractor shallowness is
not what makes novel patterns hard to keep, and C2's result (either sign)
needs a different explanation. The margin(σ) shape, win or lose, is the
first empirical handle on the temperature axis (C8).

**Risks/confounds.** CEM on a flip objective can exploit simulator quirks
(e.g. clamp-site artefacts at n=100 boundary cells) — held-out-seed
validation of every reported δu* (fresh seeds, exp10-style) is mandatory;
report only flips that replicate. The ‖δu‖ metric choice (voltage vs
duration weighting) can manufacture orderings; pre-declare the metric and
report the Pareto set (min-voltage-flip, min-duration-flip) alongside.
`evaluate_protocol` settle=300 may be short for aged/noisy collectives —
report fidelity-vs-time traces for the flip verdicts.

---

## C7 — Red queen: evolve the corruption against the codec *(med; wild-ish; Rank 7)*

**Idea.** Every corruption in the repo is hand-preset: `bio_channel`
presets, fixed `jump_rate`, uniform wrong-level jumps (`_apply_jumps`).
Exp8's headline (codec beats local ≥1.03 under fidelity mortality) is
therefore a claim about *random* corruption. Run the arms race the repo is
uniquely tooled for: a GA (`inverse/ga_optimize`) evolves the *corruption
policy* — per-cluster jump rates and destination-level choices, i.e. shaped
adversarial senescence — to minimize lifespan under a **fixed** `FidelityCodec`;
then re-optimize the maintenance policy (CEM over `design.POLICY_NAMES`,
`eval_policy`) against the evolved corruption; iterate 3 rounds. The
question: **does verification still pay against corruption that has seen
the verifier?** Adversarial reader media exist (exp181) but they attack the
*compiler read on substrates*; nobody has attacked the *codec in life*.

**Why this repo.** `ga_optimize` + `cem_optimize` + `eval_policy` +
`FidelityCodec`/`FidelityAgingCohort` form a closed loop already proven at
exp10/exp14 scale (CEM policy search with procedure-risk cost, held-out
validation, regime transfer). The corruption genotype is small (12 clusters ×
{rate, destination bias}) — GA-sized, not hopeless.

**Experiment sketch.**
- *Reuse:* `ga_optimize(fitness, bounds, pop=28, gens=10)` with fitness =
  −median lifespan (via `eval_policy`-style cohort runs, K=150, 110 yr,
  common seed — exp10 protocol); `FidelityAgingCohort` with per-cluster
  jump overrides (constructor already exposes `jump_rate`; per-cluster
  rates/destinations need a subclass hook in `_apply_jumps` — the one
  adapter); `cem_optimize` + `decode_policy` for the blue re-optimization;
  exp10's held-out-seed + perturbed-regime transfer checks verbatim.
- *Rounds:* R0 random corruption (exp8 baseline gate must replicate:
  codec/local ≥1.03 or stop and report); R1 GA-corruption vs frozen codec;
  R2 CEM-policy vs R1 corruption; R3 GA-corruption vs R2 policy.
- *Primary metric:* codec−local gap and median lifespan per round, on
  held-out seeds (never the GA's fitness seeds).
- *Gates (proposed):* **G7a** under R1 corruption the codec/local gap falls
  below 1.03 on held-out seeds (verification broken by shaped corruption)
  *or* survives ≥1.03 (robustness certified — either is the headline);
  **G7b** any R2 recovery must transfer to perturbed regime (exp10 T4.3
  bar) or it is overfitting to the adversary, reported as such.
- *Compute:* the expensive one. One fitness eval ≈ one cohort run
  (K=150, 110 yr ≈ 20–60 s with codec cycles). GA pop28×gens10=280 evals
  ≈ 2–5 h per round naive; mitigate with K=100 screening + 2-seed fitness,
  full K only for round verdicts → ≈1–2 h/round. State this honestly in
  the pre-registration; it is the reason this ranks below C1–C6.

**Amazing either way.** If shaped corruption breaks verification, every
codec claim since exp8 becomes regime-bound ("pays against nature's random
jumps, not against an adversary") — and the *shape* of the evolved
corruption (which clusters, which destination levels) is itself a discovery
about what senescence would look like if it were optimizing against repair.
If the gap survives 3 rounds, verification is robust in a sense no preset
could certify. Red-queen dynamics (oscillation vs stable scoring) would be
visible either way.

**Risks/confounds.** GA reward hacking: evolved corruption may exploit
simulator artefacts (e.g. jump-destination levels that are quantization
edge cases) rather than maintenance weaknesses — held-out-seed + regime
transfer gates are the defence, plus manual inspection of the R1 genotype.
Co-adaptation can chase its tail (each round overfits the last opponent);
the frozen-incumbent held-out evaluation per round is mandatory. Compute
creep is real; a reduced-budget R1-only version (break the gate or certify
it) is the minimum viable experiment and should be pre-registered as the
primary, R2/R3 as conditional.

---

## C8 — Noise is temperature: Kramers escape from the morphogenetic attractor, and Gompertz for free? *(GU-C; wild/med; Rank 8)*

**Idea.** P3/P3′ failed to make any single parameter set the Gompertz slope
β (exp447: β≈0.077–0.082 regardless of `h_sys`; odds-link repair also FAIL).
Unused candidate mechanism sitting in the repo: **thermally-activated basin
escape**. The collective is a noisy dynamical system with attractors at target
patterns; `sigma(t)=sigma0·e^{kappa·t}` is literally a rising temperature.
Kramers/Arrhenius phenomenology says escape rate over a barrier ΔU scales as
exp(−ΔU/T_eff) with T_eff set by σ²/γ (OU stationary variance). If escape
events (pattern loss → jump-like corruption → fidelity death) are
temperature-activated, then a rising σ(t) produces a *doubly-exponential*
hazard — Gompertz-shaped by temperature alone, no inflammaging engine
required. This would retrospectively explain P3's failure (β is set by κ and
ΔU, not h_sys) and unify exp8's "channel cliff" (noise crossing level
spacing) with hazard *shape*, not just onset.

**Why this repo.** `BioElectricCollective` noise is explicit
(`noise_std`, Euler `η√dt` injection, collective.py), `basin_escape(V,
target, tol)` is implemented and unused, `pattern_error` gives a barrier
proxy landscape, and `hazard_and_fits` (aging.py) already fits truncation-
corrected Gompertz/Weibull to death ages — the exact downstream measurement
Gompertz emergence needs. P9 established the noise clock `carries` escape
(PASS): C8 asks whether it carries the *shape* too.

**Experiment sketch.**
- *Reuse:* `BioElectricCollective` at target (wildtype + twoheaded),
  `noise_std` ladder σ∈{0.3,0.6,1.0,1.5,2.0,3.0} (stationary OU spread
  measured, not assumed), `basin_escape` + `pattern_error` crossing times →
  mean first-escape time per σ; fit log(rate) vs 1/σ²_eff and vs 1/σ
  (competing scalings, pre-declared); barrier ΔU estimated independently
  from the deterministic landscape (min-energy path proxy: max pattern_error
  along clamp-relaxation trajectories, or C6 margins as ΔU estimator).
  *Second stage (only if stage 1 fits):* `FidelityAgingCohort` with
  hazard_link variants... no — cleaner: `AgingCohort` with `h_sys=0`
  (inflammaging engine off, `AgingParams.with_updates(h_sys=0.0)`) and
  noise-clock-driven senescence only; fit β (`hazard_and_fits`) and test
  β/κ constancy across κ∈{0.03,0.048,0.07}.
- *Primary metrics:* stage 1: Arrhenius R² and ΔU_fit vs ΔU_landscape;
  stage 2: β(κ) elasticity d lnβ/d lnκ.
- *Gates (proposed):* **G8a** escape rate vs 1/σ²_eff linear with R²≥0.9
  over ≥1.5 decades of rate (else Kramers scaling is dead in this system);
  **G8b** ΔU_fit within 30% of landscape ΔU; **G8c (stage 2)** with h_sys=0,
  β>0.04 and elasticity ≥0.5 (the P3′ bar, G3′a, finally met by temperature).
- *Compute:* stage 1: 6 σ × 2 targets × 20 seeds × (escape runs ≤2000 h,
  n=100) — escape times can be long at low σ; cap and use censored-rate
  estimation (pre-declare). ≈30–90 min. Stage 2: 3 κ × 4 seeds cohort runs
  ≈30 min.

**Amazing either way.** If G8a–c pass, the repo's oldest open wound (what
sets β?) closes with a mechanism that also explains P9 (noise clock carries
synergy) and P10's feedback sensitivity (damage raises T_eff). If escape
rates refuse Arrhenius scaling at any barrier, the attractor-escape
metaphor for aging is quantitatively wrong in this physics — killing a
whole class of hand-waving, and forcing the hazard to live in the
threshold/envelope machinery where P1–P10 already put it.

**Risks/confounds.** The collective is not a gradient system (ε plasticity
moves θ during escape — the landscape deforms as you climb it); stage 1
must freeze θ learning (ε=0 arm) for the clean Kramers test, then unfreeze
as the realism arm. Escape definition (tol=8 mV in `basin_escape`) vs level
spacing (10 mV): pre-declare tol sensitivity {4,8,12}. Low-σ censored runs
bias rates down; use survival (KM) rate estimation, not naive means.
OU T_eff mapping (σ²/2γ per-dimension) is exact only for the uncoupled
limit — coupled case needs measured stationary variance per σ (already in
the sketch).

---

## C9 — A Φ that can see coherence: trajectory-Φ for the CTRNN (fixing documented negative T2.3d) *(near-term/med; Rank 9)*

**Idea.** FALSIFICATION.md records T2.3d NEGATIVE: linearized fixed-point Φ
cannot distinguish coherent from incoherent drive because the Jacobian sees
activation magnitude, not coherence — while exp5's own prediction was that
Φ *rises* under coherent drive. The missing instrument is Φ computed from
**trajectories**: empirical lag-0/lag-1 covariances (Σ, C₁) from CTRNN runs
fed into the same Gaussian-MI machinery (`_gauss_mi` in `phi.py` takes
Σ, C₁, A, Q — nothing forces A to come from a Jacobian). `CTRNN.coherent_drive`
already exists as the experimental knob and has been used in exactly one
experiment (exp5). Test: trajectory-Φ rises under coherent drive where
`linearized_phi(ctrnn.jacobian())` is flat — resurrecting or burying the
repo's consciousness-axis instrument definitively.

**Why this repo.** All parts exist: `CTRNN` (tanh, `coherent_drive`,
`jacobian`), `_gauss_mi`/`phi_integration` Gaussian machinery,
`estimate_mi_joint` as a non-Gaussian cross-check (`information/mutual_info.py`,
also nearly unused), and a documented negative with its root cause named —
the rarest starting point for an instrument paper: the failure mode is
pre-diagnosed.

**Experiment sketch.**
- *Reuse:* `CTRNN` (`make_small_world(n=8)`, `coherent_drive(strength,
  subset)`), `ctrnn.jacobian(V)`, `phi_integration` bipartition loop with
  empirical (Σ, C₁) substituted, `estimate_mi_joint` for a discrete-MI
  Φ-analogue as sanity arm; `connectivity_family_phi` families (chain/ER/
  small-world/all-to-all/modular) as the known-answer calibration set.
- *Arms:* drive ∈ {none, coherent-all, coherent-subset, incoherent-iid
  matched power} × strength ladder {0.5,1,2,4} × 10 seeds; trajectory
  length pre-declared (≥2000 steps post-transient, dt=0.05).
- *Primary metric:* trajectory-Φ(coherent) − trajectory-Φ(incoherent,
  power-matched) vs linearized-Φ difference on identical systems.
- *Gates (proposed):* **G9a** calibration: trajectory-Φ reproduces the
  connectivity-family ordering (intermediate peak, modular≈0) within
  tolerance — else the instrument is wrong, stop; **G9b** coherent−incoherent
  ΔΦ > 0 with paired-seed CI excluding 0 at ≥2 strengths; **G9c** linearized
  ΔΦ ≈ 0 on the same systems (replicating T2.3d as the control that proves
  the instrument, not the system, changed).
- *Compute:* CTRNN n=8 runs are trivial; Φ bipartitions: 127 partitions ×
  Gaussian MI on 8×8 covariances — seconds per condition. ≈10–20 min.

**Amazing either way.** Passing G9 turns the repo's most honest negative
into its consciousness-axis instrument — every downstream Φ claim (exp5
motifs, and C4's aging clock if it needs coherence sensitivity) gets a
valid tool. Failing G9b with a calibrated instrument (G9a pass) buries
linear-Gaussian Φ for drive-coherence questions in this system class —
permanently, and redirects the axis to discrete/trajectory MI measures.

**Risks/confounds.** Empirical C₁ estimation noise at n=8 with strong drive
(nonstationarity during transients — enforce discard window and split-half
C₁ stability check). Gaussian-mi on tanh-saturated trajectories understates
MI; the `estimate_mi_joint` arm bounds this. Bipartition minimum Φ is
notoriously subset-sensitive; report the full partition distribution, not
only the minimum (pre-declare).

---

## C10 — Price is aging: the substrate that is expensive to read is expensive to live on *(GU-A; med, adapter needed; Rank 10)*

**Idea.** The price maps (exp100–exp189) established that a substrate's
boundary-to-volume ratio prices the *reader's* dial cost (γ, μ) to verify a
pattern (ρ≈0.63 v2, exp114; cheap band and geometry pair priced, middle band
refuted as monotone). Compiler gates are simulation-time costs. Aging is
the same pattern being held in the same substrate against noise for a
lifetime. **GU-A: boundary-to-volume (or v2 price class) also predicts
aging rate, fidelity-clock slope, and codec maintenance gain across
substrates** — one geometric number governing compile-time price,
lightcone span, and lifespan. If true, the repo's two biggest programmes
(price-map compiler arc and aging/codec arc) are one law read at two timescales.

**Why this repo.** Substrate generators exist (`substrate/graph.py`: path,
grid_2d, random_regular, scale_free; `BioelectricSheet` 2-D; `GraphCollective`
already runs collective dynamics + `regrow_graph` on arbitrary adjacency;
connectome loader `neural/connectome.py`), price data deposited
(exp100/102/114/117 maps), and the aging cohort's adjacency is a single
hardwired line (`aging.py self.A`) — the *only* missing piece is
parameterizing `A` (and cluster/jump geometry on irregular graphs), a
bounded adapter, honestly costed below. No other codebase has both a
19-substrate price map and a fidelity-mortality aging model.

**Experiment sketch.**
- *Adapter (pre-declared, bit-exactness gate):* `AgingParams` gains optional
  `adjacency` (default None ⇒ current line, bit-exact regression vs exp8);
  `FidelityAgingCohort` cluster partition on irregular graphs via
  `substrate_partition_check` zones / spectral partition (reuse
  `compiler/anatomy.subscan`-style partition + R5 ratio from exp102).
- *Reuse:* substrates {path, cycle, grid2d, ladder, torus(grid ring),
  random3, scale_free, star, tree, barbell} at n≈60–100 (price-map members
  with deposited v2 prices); `compile_anatomy`/`verify` dial costs as the
  price x-variable (use deposited exp117 cells, do not re-derive);
  `FidelityAgingCohort` (none + codec arms); `validation/stats.spearman_ties`.
- *Primary metric:* Spearman(v2 price rank, KM median lifespan) and
  Spearman(boundary/volume, fidelity half-life), across ≥8 substrates with
  identical aging params (G normalized per-degree — pre-declare: coupling
  mass per cell held fixed across substrates, since `degA` varies).
- *Gates (proposed):* **G10a** ρ(price, lifespan) ≤ −0.6 (expensive
  substrates die younger); **G10b** codec gain (codec/none median ratio) is
  non-decreasing in price class (expensive substrates benefit most from
  verified maintenance — the design payoff); **G10c** the star outlier
  behaves as exp102 pre-declared (hub inflates ratio, post-repair price
  cheapest) — if star breaks G10a, it must break it in the predicted
  direction or GU-A is weakened, reported as such.
- *Sharpest falsifier:* ρ(price, lifespan) > −0.3 across ≥8 substrates
  (with the cheap/geometry extremes included) — price predicts dials but
  not death ⇒ the axes are decoupled and GU-A is dead.
- *Compute:* adapter + tests ≈ half a day of careful work (not compute);
  runs: 10 substrates × 2 arms × 3 seeds ≈ 60 cohort runs ≈ 1–2 h.

**Amazing either way.** A positive unifies the repo: substrate geometry ->
compile price -> lifespan -> maintenance prescription, one oracle. A null
is almost as valuable: it proves the price map is a *simulation-economics*
fact with no biological shadow, quarantining the compiler arc from the
aging claims — preventing a category error the field (and this repo's
synthesis docs) might otherwise commit.

**Risks/confounds.** Degree normalization is the make-or-break confound:
un-normalized G makes high-degree substrates trivially smoother (longer
lived for reasons unrelated to boundary geometry) — pre-declare per-degree
normalization and report un-normalized as sensitivity. Cluster/jump
geometry on irregular graphs is a modelling choice, not a fact — freeze it
before runs, sensitivity-arm a second partitioner. n mismatch with price-map
members (n=100–784 there, n≈60 here): use deposited *classes*, not raw
cells, as the x-variable. `GraphCollective.regrow_graph` is not bit-exact
with chain `regrow` (documented) — aging arms must not mix the two walks.

---

## C11 — The regen race: corrupt one wound-face cell mid-walk, commit a whole wrong regenerate *(med; Rank 11)*

**Idea.** Regeneration re-derives pattern from the archive (`regenerate()`
rebuilds θ,V from theta0; `regen_lightcone` shows a pulse *during* the walk
propagates through the commitment chain — each committing cell inherits from
a committed neighbour, M25). Maintenance verifies *between* regenerations.
Nobody has raced them: **corrupt a single wound-face cell during the walk**
(simulating a bystander-broadcast death, S3, at the worst possible moment),
and ask whether one bad commit poisons the whole regenerate faithfully —
and whether any verification *timing* (verify-before-walk, verify-mid-walk
pause, verify-after) catches it. `regenerate()` as implemented snapshots the
archive at call time; a mid-walk corruption of the *source* cells is
invisible to before/after checks by construction.

**Why this repo.** `regen_lightcone` already implements the paired
during-walk pulse with bit-exact walk-matching gates (exp49 LC5-G0);
`FidelityAgingCohort.regenerate` + `SemanticsCohort` broadcast give the
aging-context corruption source; `regeneration_test` (morpho_engineering)
has partial/full novel-zone removal arms. The race is staged entirely with
existing hooks.

**Experiment sketch.**
- *Reuse:* `regen_pulse_timing`/`regen_lightcone`
  (`cognitive/lightcone.py`), `BioElectricCollective.amputate/regrow`,
  `FidelityAgingCohort.regenerate`, `SemanticsCohort(broadcast)` deaths as
  the mid-walk corruptor arm; `discrete_fidelity` scoring.
- *Arms:* pulse timing {before walk, at 25/50/75% of walk, after walk} ×
  pulse site {wound-face source cell, distal cell} × gap_scale {1.0, 0.05}
  × 10 seeds (collective scale) + aging-cohort arm (regenerate() cycles
  with S3 broadcast deaths injected during the cycle window).
- *Primary metric:* settled fidelity of the regenerate vs pulse-free
  control; fraction of regenerate cells committed wrong (per-cell θ
  divergence profile along the walk).
- *Gates (proposed):* **G11a** mid-walk wound-face pulses reduce settled
  fidelity by ≥0.2 vs before/after pulses (timing is the vulnerability);
  **G11b** under gap blockade the mid-walk effect persists via the blind-guess
  path (exp49 semantics) — the cone is chain-carried, not junction-carried,
  during walks; **G11c** verify-after catches ≥90% of poisoned regenerates
  (fidelity < bar) but verify-before catches ≤10% (timing theorem: only
  post-hoc verification sees mid-walk corruption).
- *Compute:* collective arm seconds×100 runs; aging arm ≈20 cohort runs.
  ≈30–60 min total.

**Amazing either way.** A timing theorem (only post-walk verification works)
is an immediately actionable protocol rule for any regeneration-based
therapy in this programme — and a new failure mode (faithful regeneration of
a corrupted source) that reframes exp8's regen triumph (×1.25) as
conditional on source integrity. A null (mid-walk pulses wash out; the walk
self-corrects from the archive/spec layer, φ_readout) would demonstrate
walk-level error correction nobody designed — arguably more interesting.

**Risks/confounds.** `regen_lightcone`'s walk mirrors `regrow` verbatim
with its own RNG draw order — the poisoned-walk arm must use the same
mirrored walk or the comparison is apples-to-oranges (exp49's equivalence
gate is the template). `regenerate()` in the cohort is instantaneous
(no walk) — the aging arm is therefore a *stylized* race (broadcast deaths
concurrent with the regen call), and must be labelled as such; the honest
walk-level test is the collective arm. Pulse amplitude/duration interact
with ε·T (P6): a 2 h pulse may simply be sub-threshold — include the P6
matched-pair durations.

---

## C12 — The unused MLP as oracle sieve: surrogate-first policy search *(near-term, cheap; Rank 12)*

**Idea.** `inverse/mlp.py` (numpy MLP, manual backprop) is imported by zero
experiments, while policy search burns cohort runs at CEM rates (exp10:
pop × iters × seeds × full 110-yr cohorts). Use the MLP as a **surrogate
sieve**: train it on the (u → median lifespan) cloud CEM already generated
(exp10 archive / fresh screening runs at K=50), screen 100× more policy
candidates than the live budget allows, then spend live runs only on the
surrogate's top decile — with exp10's held-out + regime-transfer protocol as
the honesty gate. The scientific question riding along: is the policy
landscape (8-dim `POLICY_NAMES`) smooth enough that a 2-layer MLP ranks it
(Spearman ≥0.8 on held-out policies)? If yes, inverse design gets ~100×
cheaper everywhere (also feeds C7's GA fitness). If no, the landscape is
rugged in a way that itself explains why CEM+restarts was needed.

**Why this repo.** The module exists, is dependency-free (house rule: no
torch in the science layer), `eval_policy(u, seed, ...)` is picklable
top-level (parallel screening by design), and exp10 deposited the protocol
(fitness seeds vs held-out 21/22/23, regime transfer, h_proc sensitivity)
that a surrogate paper must reuse verbatim to be believed.

**Experiment sketch.**
- *Reuse:* `MLP` (`train(X,Y,epochs)`, `predict`), `decode_policy`/
  `eval_policy`/`eval_policy_seeds`, `cem_optimize` (for the live-search
  comparison arm), exp10's `HAND_*` reference policies as landmarks.
- *Arms:* training cloud = CEM archive points + LHS fill (screening cost
  pre-declared: e.g. 300 live evals at K=50); surrogate-search arm (top-20
  by MLP, live-validated K=150, held-out seeds) vs live-CEM arm at matched
  *live* budget (exp10 budget) — the honest comparison is performance per
  live run, screening runs counted separately and reported.
- *Primary metric:* held-out Spearman(MLP prediction, live median lifespan)
  on 100 fresh policies; best-validated median lifespan per live-run spent.
- *Gates (proposed):* **G12a** held-out ρ ≥0.8; **G12b** surrogate arm's
  best policy ≥ live-CEM arm's best (matched live budget, held-out seeds)
  or ≥ HAND best ×1.03 (exp10 T4.2 bar); **G12c** transfer: surrogate-top
  policy under perturbed regime ≥ best-hand ×1.0 (exp10 T4.3 shape).
- *Compute:* screening 300 × K=50 cohort runs ≈ 30–60 min; MLP training
  seconds; validation ≈20 min.

**Amazing either way.** A working sieve changes the economics of every
search in the repo (C6, C7 especially) and certifies landscape smoothness —
a structural fact about the policy space. A failing sieve (ρ<0.5) proves
the landscape is rugged/adversarial at screening fidelity, warning every
future search claim. Either way the orphan module earns its keep or gets
deleted with cause.

**Risks/confounds.** Screening fidelity (K=50, 1 seed) noise may dominate
the signal the MLP learns (seed noise vs policy effect) — use common random
numbers (exp10's seed-11 trick) and report the noise floor. Surrogate
overconfidence off-support: constrain screening to the CEM-visited hull.
Must not benchmark against a weakened CEM — matched-budget means matched
*total* live runs including screening, reported both ways.

---

## 3. GU-D — Three clocks, one collapse (shared protocol for C4 + C5)

C4 (Φ) and C5 (horizon) plus the existing fidelity clock (exp8) and MI
(exp5/454) are four candidate clocks driven by two dials (G(t), σ(t)). The
unification worth testing *jointly*, on shared seeds/snapshots rather than
in separate papers: **all four clocks cross their half-points within a
common age window** (pairwise half-life differences <10 yr with CIs), i.e.
one collapse event wearing four instruments. *Sharpest falsifier:* any pair
of half-lives separated by >25 yr with CI excluding overlap (e.g. horizon
collapses at age 30 while fidelity holds to 70) ⇒ clocks are decoupled
mechanisms, and each future claim must say *which* clock it means. The
shared-protocol cost is small: C4 and C5 both already produce age traces on
the same dials; freeze a common snapshot grid {0,10,…,100} and the Δ-matrix
as a pre-registered secondary analysis of both.

## 4. Honest triage

| Concept | Class | Cheapest kill | If it dies, we learn |
|---|---|---|---|
| C1 syndrome frontier (GU-B) | near-term | decode success ≠ death predictor (G1c) | mortality is not recoverability |
| C2 novel targets age faster | near-term | G2a null | novelty is maintenance-free |
| C3 RS-vs-BP bake-off | near-term | G3a null at all parity | RS layer is ornamental here |
| C12 MLP sieve | near-term | G12a ρ<0.5 | policy landscape is rugged |
| C6 adversarial margin | near-term | G6c non-Arrhenius | margin is not basin depth |
| C9 trajectory-Φ | near-term/med | G9b null with G9a pass | ℓ-Gaussian Φ dead for coherence |
| C4 Φ clock | near-term/med | G4a non-monotone | Φ is not an aging variable |
| C5 horizon collapse | near-term/med | G5b no crossing | consensus reads stay causal |
| C11 regen race | med | G11a null (walk self-corrects) | walk-level EC exists undesigned |
| C8 Kramers→Gompertz (GU-C) | wild/med | G8a Arrhenius fail | hazard is threshold, not escape |
| C7 red queen | wild-ish/med | G7a either sign decides | verification robustness bound |
| C10 price=aging (GU-A) | med (adapter) | ρ>−0.3 (stated falsifier) | price map is sim-economics only |

**Suggested order of attack:** C2 + C1 (both reuse deposited machinery with
no adapter; C1's diagnostic also de-risks C3's intervention), then C3, then
the C4/C5 shared-snapshot pair (§3), then C6/C9 (instruments), C12 (economics),
C11, C8, C7, and C10 last-but-biggest. Every concept above is stated so that
its failure is a result the repo's own ledger format (FALSIFICATION.md,
CAPS negatives) already knows how to record.
