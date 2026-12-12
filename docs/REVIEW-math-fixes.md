# Math/code review — proven-bug fixes

Scope audited: `cultivation/**/*.py` (bioelectric, coding, cognitive, compiler,
information, inverse, neural, substrate, validation) and `tests/`. Every item
below was first reproduced with a small hand-checked snippet, then fixed with a
minimal diff, then covered by a regression test in `tests/test_review_fixes.py`
(one test per item; `tests/test_deposits_and_safety.py` also had a copied-bug
reference corrected, item 3). Line numbers are post-fix.

Test baseline (venv at `/tmp/opencode/bio-venv`, system python lacked
scipy/sklearn/matplotlib; `python -m pytest tests/ -q`):
**before: 73 passed, 1 failed** — the failure is pre-existing and unrelated
(`test_d2_no_wall_clock_fields_in_the_frozen_era`: `exp457_p7_escape.json`
contains a `table.M2_clock_10yr` key in a deposited results file, out of scope).
**After fixes: see §3** (the classify bit-equality test initially failed because
its reference loop duplicated item 3's bug; the reference was corrected).

## 1. Bugs fixed

### 1. `cultivation/coding/bio_channel.py:37` — `corrupt_symbols` always raised on partial dropout
Wrong: `observed[dead] = rng.integers(0, 256, size=n)` assigns `n` values to
the `dead.sum()` masked slots. Evidence: n=20, aged preset →
`ValueError: cannot assign 20 input values to the 5 output values`.
Fix: `size=int(dead.sum())`. Impact: none on deposited numbers — the function
was never called anywhere in `experiments/` or `tests/` (dead, broken API).

### 2. `cultivation/neural/ctrnn.py:52` — Jacobian double-divides coupling by tau
Dynamics `dV = (-V + W tanh(V) + I)/tau` have Jacobian
`(-I + W·diag(sech²))/tau`. The code put `/tau` on the sech² diagonal **and**
on the whole matrix, so the coupling term carried `1/tau²`. Evidence: finite
differences at tau=2.5, max error 0.151; at tau=1.0, 3e-11 (bug invisible at
the default). Fix: remove `/tau` from `D`.
Impact: exp5's CTRNN coherence/Phi arm uses `tau=1.0` via `MindBodyInterface`,
so deposited numbers there are unchanged; any tau≠1 consumer was wrong.

### 3. `cultivation/substrate/graph.py:192` — `classify_vectorized` never emits class 2 (interior)
Docstring promises classes "0 boundary / 1 junction / 2 interior", but the code
only assigns `cls[pj]=1; cls[bnd]=0` — interior cells keep class 0 (boundary).
Evidence: sparse 6-node example, interior cells 3,4 got class 0 not 2. The bug
originated in exp208's inline `classify` (comment "# 2 = INTERIOR", never
assigned; its `decompose` then counts interior error as boundary error) and was
copied into both the library function and the test reference.
Fix: `cls[~(bnd | pj)] = 2` before the boundary override; the deposits test's
reference loop was corrected the same way (it previously passed *because* it
duplicated the bug). Impact: masks (`boundary/junction/interior`) were always
correct; only the integer `class` array changes. Frozen exp208-family deposits
inline their own copy and are untouched; future `classify_vectorized` users
get the documented labelling.

### 4. `cultivation/bioelectric/sheet.py:74` — `_lap` wrong at every boundary cell
The slice accumulation omitted the inward neighbour on boundary rows/cols, and
the degree array gave left/right edge cells degree 2 instead of 3 (top/bottom
interior cells got deg 3 with only 2 terms summed). Evidence vs brute-force
graph Laplacian on a 5×4 grid: max error 33.0 (boundary rows entirely wrong).
Fix: add the missing inward-neighbour terms and set degree = actual neighbour
count (interior 4 / edge 3 / corner 2). Interior cells bit-unchanged.
Impact: `settle`/`intercalate`/`intercalate_regen` diffusion at sheet boundary
rows/cols changes; interior dynamics identical. Pinned top row (AP) was masked
by pins, ML top/bottom rows were not.

### 5. `cultivation/cognitive/lightcone.py:68` — `measure_lightcone` pulse never ends
The clamp was released only after the whole `total_hours` loop; `pulse_hours`
only masked the pulse cell out of the divergence. Evidence: `pulse_hours=0`
and `pulse_hours=2` (total 6h) produced *identical* final influence with max
17.2 mV — a zero-duration pulse still clamped for 6h. Sibling functions
`regen_lightcone`/`regen_pulse_timing` release correctly.
Fix: release clamps at `t == steps_pulse` before stepping.
Impact: exp-stage light-cone horizons/residues from this instrument were
measuring a sustained clamp, not a brief pulse; brief-pulse results will differ.

### 6. `cultivation/inverse/design.py:131,153` — policy scheduler double-fires
Tolerance `<= 0.26` with `dt=0.25` steps hits twice per scheduled time
(t=start and t=start+0.25 both satisfy it), doubling the effective maintenance
budget (and double-applying regen) per checkup. Evidence: counting
`FidelityCodec.maintain` calls over t∈{30,30.25,30.5,35,35.25} gave
[30.0, 30.25, 35.0, 35.25] instead of [30.0, 35.0]. The same idiom in frozen
experiments (exp8/15/19/23…) is out of scope and unchanged.
Fix: tolerance `0.125` (= dt/2, the pattern exp457 already uses).
Impact: library `policy_intervention` users (exp10/exp14-style searches) now get
one maintenance per scheduled checkup at the stated budget; their effective
budget roughly halves vs the buggy behaviour, and procedure-risk draws halve.

### 7. `cultivation/bioelectric/fidelity.py:727` — latch pin uses stale deviation
In `LatchingAgingCohort._integrate`, after moving the anchor
(`theta_anchor = theta - new_dev`), the pin step computed
`theta = theta_anchor + dev*decay_k` with the **pre-update** `dev` instead of
`new_dev = theta - theta_anchor_new`. With dev=10, decay_a=e^-5, decay_k=e^-1:
correct theta−anchor = 0.025, code produced 3.68 (theta pushed *past* its
old value, away from the new anchor). The v2 implementation in
`senescence_semantics.py` does this step correctly. Fix: use `new_dev`.
Impact: small in most regimes (both decays ≈0 or ≈1 at the extremes) but
wrong at intermediate gap fractions; latch-layer cohorts (exp11-family) shift
slightly where junctions are half-decayed.

### 8. `cultivation/bioelectric/fidelity.py:247` — fidelity cohorts ignore the gap-junction clock
`FidelityAgingCohort.step` computed `g_nat = exp(-lam * self.t) * g0`,
ignoring `clock_offset`/`gap_offset` that `AgingCohort.step` applies to the
same quantity (sigma respected them; g did not — only in this subclass, via
its `g_override`). Evidence (kappa=0 to isolate g): cohort at t=10 with
clock_offset=10 differed from a t=0 cohort by 0.01 mV in one step (expected
identical), i.e. rejuvenation never restored conductance in fidelity cohorts.
Fix: `t_bio = self.t - self.clock_offset - self.gap_offset` in the exponent,
mirroring the base class. Impact: any fidelity-cohort experiment using
clock-offset rejuvenation (gap arm of P9-style interventions) was silently
half-rejuvenated (noise clock only).

### 9. `cultivation/bioelectric/collective.py:663` — backward regrow gradient extrapolation mirrored
`walk` computed `extrap = anchor + slope*d` for both directions, but `slope`
is d(theta)/d(index) while a backward walk moves to *decreasing* indices.
Evidence on a linear pattern theta=-50+0.3i, `length_gradient=1`, noise=0:
backward got [-45.22 … -44.0] (continuing *up* the index axis) vs the true
continuation [-45.8 … -47.0]; forward was exact. Fix: `anchor - sign*slope*d`
(sign=-1 forward ⇒ unchanged, bit-exact; sign=+1 backward ⇒ corrected).
Impact: backward/`both` regrow arms with length_gradient>0 (exp32-family
head-plane and trunk posterior halves) extrapolated the wrong way; forward
arms unchanged.

### 10. `cultivation/bioelectric/morphospace.py:28` — `twoheaded_target` fills the whole axis for small n
When `int(n*head_fraction)==0` (n<4), `t[-0:]` is `t[0:]`, painting every cell
head-valued. Evidence: `twoheaded_target(3)` returned all -20. Fix: guard
`if h > 0`. Impact: none at realistic n (default uses n≥60); edge-case only.

### 11. `cultivation/compiler/anatomy.py:262` — partition ratio mixes units on weighted graphs
Docstring defines boundary-to-volume as "crossing edges / total edges", but
`total = sum(triu(adjacency,1))` sums *weights* while `crossing` counts edges.
Evidence: 4-node path with weight 5 per edge → reported total 15, ratio 0.067
("compilable") instead of 1/3 (refusal). Fix: count edges,
`sum(triu(adjacency > 0, 1))`. Impact: none for the binary substrates in
`substrate/graph.py` (all graphs there are 0/1); weighted adjacency inputs
now get the documented ratio.

### 12. `cultivation/neural/connectome.py:31` — Cook loader reads Weight/Type swapped, silently falls back to OpenWorm
The Cook edgelist header is `Source,Target,Weight,Type`, but the loader read
type from column 2 (the weight) and weight from column 3 (the type string,
→weight 1 fallback). No row ever matched "electrical", so `prefer="cook2019"`
silently returned the OpenWorm fallback: 271 nodes / 552 edges instead of the
Cook electrical subgraph. Evidence: file scan gives 2698 electrical rows
(4681 chemical — matching the module docstring), loader returned (271,271).
Fix: locate columns from the header; strip name whitespace; aggregate the
mirrored directional reports of each undirected junction (1339 reciprocal
pairs, 1326 with identical weights, 13 near-equal) by their **mean** rather
than summing both directions into one adjacency entry (≈2× the reported
synapse count). Result: 443 nodes, 1345 undirected electrical edges.
Impact: exp5's connectome-motif Phi section now samples motifs from the Cook
network it always claimed to use — its motif numbers will change on re-run
(the suite's regenerated `exp5_information.json` did change; the deposited
file in-tree was left untouched). Tests that returned-but-didn't-assert exp5
booleans still pass.

### 13. `cultivation/information/phi.py:110` — `linearized_phi` Euler-steps instead of expm
Docstring specifies `x(t+dt) = exp(J dt) x + noise`; code used `I + dt*J`
(first-order Euler). Fix: `scipy.linalg.expm(dt*J)`. Impact: none on deposited
numbers — `linearized_phi` has no callers in `experiments/` or `tests/`. (The
`phi_integration` core itself was verified correct: bits via `/log(2)`,
two-independent-modules Phi = 0.0 exactly, chain Phi > 0.)

### 14. `cultivation/coding/gf256.py:63,74` — poly convention docstrings contradicted the code (doc-only)
`poly_mul` claimed "highest degree last" while `poly_eval` and
`rs_generator_poly` use descending (highest-first) order; `poly_eval`'s own
docstring flagged the confusion. Verified empirically that descending is the
consistent convention: `poly_eval(poly_mul([1,a],[1,b]),x) = (x^a)(x^b)` in GF
arithmetic. Docstrings corrected; no numeric change. RS encode/check/erasure
round-trips verified correct (syndromes, Vandermonde erasure solve, CRC-gated
decode probing).

## 2. Audited and found correct (no change)

- `information/mutual_info.py`: sklearn MI is in nats; `/log(2)` → bits is
  right in both estimators. Perfect-correlation probe gives exactly 1.0 bit.
- `information/phi.py` core: Lyapunov fixed point, joint covariance block
  order (`C1=A·Sigma` = cov(x_{t+1},x_t), transposed block correct), severed
  bipartition MI subtraction; independent modules → Phi 0.
- `bioelectric/aging.py` survival fits: Gompertz/Weibull/lognormal/Gompertz–
  Makeham log-likelihoods (incl. censoring terms) and the left-truncation
  correction (`fn - n_tot*H(entry)` on the negative log-likelihood =
  conditioning every term on S(entry)) are correct; KM median index correct.
  The exp447 caveat (slope not controlled by `h_sys`) is documented in-code
  and is a modelling finding, not a code error.
- `validation/stats.py`: `perm_rank_pvalue` exact ranks (r/n, (n-r+1)/n);
  `bootstrap_ci` percentile with seeded rng; `mean_se` ddof=1; `spearman_ties`
  delegates to scipy (proper tie handling). `floor_sensitivity` restores the
  patched function in `finally`.
- `validation/vmem_inference.py` GHK: Cl terms correctly inverted
  (anion), pure-ion limits give E_K/E_Na/E_Cl. (Constant flagged in §4.)
- `coding/gf256.py` arithmetic: mul/div/inv/pow tables correct (field-axiom
  tests pass); `coding/reed_solomon.py` encode/syndrome/erasure-decode verified
  by round-trip probes incl. beyond-capacity refusal.
- `inverse/cem.py` / `inverse/ga.py`: elite mean/std update, smoothing,
  tournament (argmin on cost), BLX-α interval, elitism and eval counting all
  match their docstrings; checkpoint/resume preserves rng state.
- `inverse/mlp.py`: Xavier scales, softmax cross-entropy gradient
  `(p-onehot)/m`, MSE gradient `2(out-y)/m` all correct.
- `neural/interface.py`: Oja term `post²·W` per output column, reward tags in
  u-space, L2 decay and saturation ordering as documented.
- `bioelectric/fidelity.py` codec: two-read consensus, archive detection,
  per-cell writes, `_alloc_ranks` policies (rank = 1 + #strictly-better
  writable) verified against their docstrings.
- `bioelectric/senescence_semantics.py`: transcription neighbour-mean,
  broadcast drive/decay, v2 consensus pin (uses post-update anchor correctly —
  the contrast that exposed item 7).
- `bioelectric/collective.py` `step`: coupling `G@V − V·deg`, theta Laplacian,
  clamp plasticity as documented. `line_adjacency` ring only adds the corner
  edge (see §4).
- `substrate/graph.py` topologies (grid/path/BA degrees) and
  `compiler/anatomy.py` compilation rules R1–R4/R6, zone→clamp rounding.
- `neural/ctrnn.py` dynamics/step (Euler–Maruyama `noise·sqrt(dt)` correct);
  only the Jacobian was wrong (item 2).
- `bioelectric/morpho_engineering.py` latch step, clamp first-wins claiming,
  CEM fitness baseline subtraction as documented.

## 3. Test results

- Baseline (before fixes): `73 passed, 1 failed` (pre-existing deposit
  wall-clock failure, above).
- Regression file alone: `14 passed` (`tests/test_review_fixes.py`).
- Full suite after fixes (final run): **87 passed, 1 failed** (73 baseline
  passing + 14 new regression tests; the sole failure is the pre-existing
  `exp457` deposit wall-clock key above). An intermediate run showed
  `test_classify_vectorized_bit_equals_reference` failing because its
  reference loop duplicated item 3's bug; correcting that reference
  resolved it.
- Note: running the falsification suite regenerates `results/exp3/4/5*.json`
  and figures as side effects; those regenerations were reverted
  (`git checkout -- results/`) so the working tree contains only code/test
  fixes plus this report.

## 4. Suspected but left unfixed (unproven / convention-dependent)

- **`coding/belief_prop.py` objective factor.** The stated objective
  `Σ m(x−y)²/(2σ²) + Σ_ij a_ij(x_i−x_j)²` differentiates (unordered-edge
  reading) to `(λ·m + 2·deg)x = λ·m·y + 2·neighbour_sum` (ordered reading:
  factor 4). The code solves the coefficient-1 system exactly (verified:
  converges to the fac=1 optimum to 0.0000; fac=2 optimum differs by 0.61 mV
  max on a probe). So code and docstring disagree on relative
  data-vs-smoothness weight by 2–4×, but which convention the author meant is
  not decidable from the repo — left as-is rather than silently re-tuning
  every codec local-mode result. Flagging for an author decision.
- **`validation/vmem_inference.py` RTF constant.** `RTF_MV = 26.7` is the
  ~37 °C value (R·310/F); at the commented ~30 °C it is 26.1 mV. All inferred
  Vm magnitudes are ~2% high; rankings (the downstream use) are invariant
  under the positive rescaling. Left unfixed — absolute-value claims in
  exp18/19 would shift ~2% if corrected, and the intended temperature is an
  author choice.
- **`bioelectric/fidelity.py` organ fidelity edge handling.** `_correct_mask`
  sets pattern-edge cells `True` (counted correct) while `global_fidelity`
  excludes them from the denominator; organ deficits are therefore shrunk by
  roughly the edge fraction (1/15 per affected organ). The "excluded" intent
  is stated in-code, but whether "counted correct" vs "removed" was intended
  for the *organ* hazard is ambiguous; effect ≤0.005/yr on death hazard.
- **`compiler/anatomy.py` `crosspiece` plane.** `validate()` accepts
  `amputate_plane="crosspiece"` and `compile_anatomy` emits a regen entry,
  but `execute_and_verify`/`recut_stability` have no `crosspiece` key in
  their planes dicts (KeyError). The correct crosspiece semantics (presumably
  `cut_f`-based) are defined only inside exp32's own code, so fixing here
  would invent semantics.
- **`inverse/mlp.py` shuffle seeding.** `train` permutations use
  `default_rng(ep)` per epoch — reproducible but independent of the
  constructor seed; two differently-seeded MLPs share shuffle sequences.
  No documented contract is violated.
- **`bioelectric/collective.py` `line_adjacency(ring=True, k>1)`** adds only
  the (0, n−1) corner edge, not the full k-wide ring wrap. `ring=True` is
  never used with k>1 anywhere in the repo.
- **`sheet.py` graft source list:** `BioelectricSheet.graft` resets
  `_graft_sources` on every graft (a second graft erases the first's frozen
  source) while `IntercalationSheet`'s maintenance lists accumulate. Single-
  graft usage everywhere makes this moot today.
- **`gf256.gf_pow(0, 0)`** returns 0 (polynomial convention would be 1); no
  caller ever evaluates it at (0, 0).
- **`neural/connectome.py` OpenWorm fallback path** keeps the old
  directional-summing aggregation; it is now only reached when the Cook file
  is absent, and its column handling was already header-based.

## 5. Impact summary on deposited claims

Frozen experiment files and `results/` deposits were not edited. Items that
would change numbers *if the owning experiments are re-run against the fixed
library*: 3 (exp208-family class decomposition — inline copies in frozen
experiments keep the bug until they are themselves patched), 4 (sheet
boundary diffusion), 5 (light-cone pulse horizons/residues), 6 (exp10/14
policy-search budgets — the inline copies in exp15/19/23/24/25/28 keep the
double-fire), 7 (latch cohorts at intermediate gap fraction), 8 (fidelity-
cohort gap-clock rejuvenation arms), 9 (backward length-gradient arms,
exp32-family), 12 (exp5 connectome-motif Phi). Items 1, 2 (at tau=1), 10, 11
(binary substrates), 13, 14 change no deposited number.
