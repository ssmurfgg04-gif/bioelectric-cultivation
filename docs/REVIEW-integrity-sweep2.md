# REVIEW — integrity sweep 2 (agent F, read-only)

Scope: post-`c43da2a` / `75da6ee` state of `bioelectric-cultivation`
(HEAD `75da6ee` at sweep time). Pure reads; nothing regenerated, nothing
edited except this file. Snapshot note: the working tree was clean when
Sections 1–3 were first run; parallel agents then landed untracked
exp464–467 scripts/reviews and `results/exp466_decode_margin.json`
mid-sweep (results count 411 → 412). Section 1 was therefore re-verified
against committed HEAD content (`git show HEAD:<path>`), and exp466 was
checked separately in Sections 3–4. Counts below state which snapshot
they come from.

## 1. Docstring audit notes — PASS (16/16)

Searched `experiments/*.py` for the three note strings added in
`c43da2a` and AST-checked (`ast.get_docstring`) that each note sits in
the module docstring, except exp443 whose note is, by design, a code
comment. Result at HEAD: exactly 16 files carry exactly one note;
none missing, none duplicated, none misplaced.

| Note | Files | Location |
|---|---|---|
| `[AUDIT 2026-11-16: '101%' stage framing withdrawn (CLAIMS_AUDIT A7) …]` | exp68_coherence_search.py:14, exp81_compiler_v4.py:4, exp136_generator_v6.py:5, exp137_universal_reader.py:4, exp141_generator_wide.py:4, exp150_generator_complete.py:4, exp151_self_expansion.py:12, exp162_zero_substrate.py:12, exp218_autocatalytic_axis.py:14 (9 files) | module docstring (AST ✓, raw count 1, doc count 1 each) |
| `[SCOPE: data are HCP group-average FUNCTIONAL connectivity, not a structural human connectome; …]` | exp401_human_substrate.py:11, exp402_fidelity_eeg.py:10, exp403_history_preconditioning.py:12, exp404_composition_combined.py:16, exp412_invisibility_human.py:16, exp433_recipe_on_connectome.py:11 (6 files) | module docstring (AST ✓, raw 1, doc 1 each) |
| `AUDIT: this branch is tautological (G3 hard-coded PASS; kill window derived from achieved) … verdict WITHDRAWN per CLAIMS_AUDIT A6` | exp443_substrate_calibrated_falsifier.py:98 (1 file) | `#` comment inside the G3 branch — **not** in docstring (AST doc count 0), as specified |

The 9 + 6 + 1 = 16 files match the `c43da2a` diff for `experiments/`
exactly (verified against the commit's added lines). No other
experiment file contains any of the three strings.

**Verdict: PASS.** Notes OK = 16/16 (15 in module docstring, exp443
comment-only by design).

## 2. Lingering withdrawn claims — FAIL (minor): 1 live location + 2 line-unannotated ledger lines

Method: repo-wide grep over git-tracked text files (results/*.json
excluded for claim patterns — numeric coincidences such as
`err_exact: 0.0909…` are data, not claims; verdict-string keys were
checked in Section 3), excluding `docs/REVIEW-*.md` and the
`docs/STATUS.md` withdrawn-claims table as instructed. Each hit was
classified by reading its context:

- **Annotated** = same-line `[AUDIT …]` bracket, same-paragraph
  correction, or a file banner that explicitly names that claim.
- **Live** = asserts the withdrawn claim as current truth with no such
  correction.
- **Ledger-banner-only** = inside `docs/FALSIFICATION.md` /
  `docs/HISTORY.md` / `docs/NIGHT_LOG.md` (files carrying an
  "unaudited historical ledger" banner) but with no bracket on the
  line itself, despite the FALSIFICATION banner's promise that a
  bracketed correction is annotated "at the specific line".

### Live / lingering hits (the fix list)

| # | Location | Claim | Why it counts |
|---|---|---|---|
| L1 | `docs/RESEARCH_MAP.md:225-226` (§5, answer A1): "…matches the human β, ranks five species correctly, and measures the information decay (1.55 → 0.83 bits)" | 1.55 → 0.83 bits; bundled restatements of the withdrawn human-range β and cross-species ρ = 1.00 | Present-tense summary, no correction in the paragraph. Contradicts the corrected passage in the *same file* at `:65-74` (β = 0.054 withdrawn, ρ = 1.00 withdrawn, 0.83 → 0.44). This is the one clearly **live** location. |
| L2 | `docs/FALSIFICATION.md:4097` (ledger L294, re-close entry): "THE PROJECT IS COMPLETE — FOR REAL THIS TIME, WITH THE SEARCH DOCUMENTED. … **STOP.**" | PROJECT COMPLETE as verdict | Line-unannotated (AUDIT count on the line = 0). Mitigated by the file header banner (`:3-14`, "do not cite ledger entries as current verdicts"), but the banner lists stage-% only, not this verdict, and the sibling completion entry L290b (`:4087`) *is* bracket-annotated — so this line breaks the banner's own specific-line promise. |
| L3 | `docs/FALSIFICATION.md:4104` (ledger L301, human-extension closure): "the outcome determination: **OUTCOME B — PARTIAL TRANSFER** … Outcome B fired … THE HUMAN EXTENSION IS CLOSED — OUTCOME B." | Outcome B PARTIAL TRANSFER | Line-unannotated (AUDIT count = 0); the header banner does not name Outcome B. Same banner mitigation / broken specific-line promise as L2. |

**Live-lingering count: 3 locations** (1 current-document live +
2 historical-ledger line-unannotated). Everything else found is
annotated; per-pattern adjudication follows.

### β ≈ 0.090 / "human range" — annotated everywhere (except L1's bundled restatement)

- `README.md:16-18`, `docs/CLAIMS_AUDIT.md:14,53,55`, `docs/STATUS.md:31`
  (excluded table): withdrawal + corrected β = 0.054 ± 0.002.
- `docs/HISTORY.md:109`: same-line `*[WITHDRAWN 2026-11-16 …]*`.
- `docs/RESEARCH_MAP.md:67-68` and `:440`: "original β ≈ 0.090
  'human range' figure is **WITHDRAWN**".
- `experiments/exp447_beta_sensitivity.py:6,23`: docstring narrates the
  old claim only to withdraw it ("the 'human-range beta' claim is
  withdrawn"); `:93` deposit verdict string agrees.
- Correction sentence (acceptable, verified): `docs/PRIMARIES.md:72`
  — "it does **not** license a 'human-range β' claim".
- Width-schedule 0.090 (acceptable, verified): `docs/FALSIFICATION.md:3478`
  "width schedule 0.100/0.090/0.075" and `experiments/exp103_resolution_ladder.py:8,63`
  (`SCHEDULE = {8: 0.100, 10: 0.090, 12: 0.075}`) — zone widths, not β.
- The only other "0.090" hits outside REVIEW files are these two
  width schedules plus the annotated lines above.

### Cross-species ρ = 1.00 — annotated everywhere

- Withdrawn-in-place: `docs/FALSIFICATION.md:42` (T2.2a same-line
  `[AUDIT … WITHDRAWN as evidence …]`), `docs/HISTORY.md:110`
  (`*[WITHDRAWN as evidence …]*`), `docs/RESEARCH_MAP.md:69-71` and
  `:440`, `README.md:18`, `docs/CLAIMS_AUDIT.md:16,61-63`,
  `docs/STATUS.md:33` (excluded table).
- Internal ρ = 1 gates (acceptable, verified — dose-monotonicity /
  identity checks, not the cross-species claim): exp42 in
  `docs/FALSIFICATION.md:1241,1253`, `docs/HISTORY.md:727,732`,
  `docs/NIGHT_LOG.md:226` (light-cone horizon monotone in gap_scale);
  `experiments/exp62_signal_range_dial.py:22,104` (Spearman ρ = 1.0
  gate on seed-mean dial response); `experiments/exp72_cross_tissue_dial.py:18,164`
  (ρ = 1.0 per tissue); `experiments/exp157_ghk_immune.py:99,326,487`
  (ρ = 1 complement identity); `experiments/exp239_coupling_plasticity.py:421`
  (raw stacked map carries ρ = 1, internal); `docs/FALSIFICATION.md:1726,2506`,
  `docs/HISTORY.md:1046` (internal fit ρ = 1.000). `cultivation/validation/stats.py:16,40`
  and `tests/test_stats_exact.py:4` use ρ = 1 as the documented
  degenerate case for the exact-p implementation — not a claim.

### 1.55 → 0.83 bits — annotated everywhere except L1

- `docs/FALSIFICATION.md:46` (T2.3b same-line `[AUDIT … 0.83 figure
  corrected — deposit stores 0.44 bits …]`),
  `docs/HISTORY.md:111` (same-line `[AUDIT 2026-11-16: … corrected …]`).
- Corrected current statements: `docs/THEORY.md:54-60` now reads
  "1.55 bits young → 0.44 bits aged (exp5 deposit … the older '0.83
  bits' figure matches no deposit) **[Correction: … superseded by P4 …]**";
  `docs/RESEARCH_MAP.md:71-74` likewise corrected to 0.44.
- Demotion sentence (acceptable, verified): `docs/PRIMARIES.md:78`
  lists "Aging = information loss (1.55 → 0.83 bits)" under
  "Demoted to exploratory" with the no-null caveat — a critique, not
  an assertion.
- **Live:** `docs/RESEARCH_MAP.md:226` only (L1 above).

### PROJECT COMPLETE — annotated except L2

- `README.md:47` ("Earlier status banners ('PROJECT COMPLETE',
  '101% PASSED') are retired"), `docs/STATUS.md:10,34` (withdrawn table).
- `docs/PROJECT_COMPLETE.md:1-9`: SUPSEDED/ARCHIVED banner explicitly
  withdraws "The 'PROJECT COMPLETE' verdict and all stage percentages"
  before the retained title at `:11`. Title is therefore
  banner-annotated historical text, not a live verdict.
- `docs/FALSIFICATION.md:4087` (L290b): "THE PROJECT IS COMPLETE."
  carries a same-line `[AUDIT 2026-11-16: stage percentages / 101%
  framing in this historical entry WITHDRAWN …]` bracket. Annotated.
- `experiments/exp307_zone_indexed_transport.py:8`: filename mention
  ("PROJECT_COMPLETE's next-researcher #1"), not a verdict.
- Phase-scoped variants (not repo verdicts): `docs/FALSIFICATION.md:4098`
  "The planarian project is COMPLETE (L1–L294 …); a NEW CHAPTER opens"
  and the copied frozen docstring line `experiments/exp401_human_substrate.py:4`
  — both describe the pre-human-extension phase closing, in historical
  ledger / frozen-docstring context; exp401's docstring also carries
  the `[SCOPE: …]` note at `:11`. Not counted as live repo verdicts,
  but noted here for completeness.
- **Line-unannotated:** L2 (`:4097`, L294 re-close) only.

### Outcome B PARTIAL TRANSFER — annotated except L3

- `docs/HUMAN_EXTENSION.md`: file banner `:1-11` explicitly names the
  "Outcome B — PARTIAL TRANSFER" language and narrows it (CLAIMS_AUDIT
  A5); §5 verdict at `:119` is immediately followed by the inline
  correction block `:120-124`. The §0 restatement at `:23` and the
  narrative at `:234` sit under that banner. Annotated.
- Register mentions (acceptable): `experiments/exp402…:62`,
  `exp403…:87`, `exp404…:58`, `exp405…:66`, `exp406…:62` — "Outcome
  B/D territory" is pre-registered branch-lattice vocabulary in frozen
  docstrings, not a transfer assertion; exp402–404 docstrings also
  carry the `[SCOPE: …]` note from Section 1.
- `docs/CLAIMS_AUDIT.md:17` / `docs/STATUS.md:43` (excluded table):
  the narrowing itself.
- **Line-unannotated:** L3 (`docs/FALSIFICATION.md:4104`, L301) only.

### CALIBRATED-AND-ALIVE — annotated everywhere

- `docs/FALSIFICATION.md:4156` (L338): the historical entry carries a
  same-line `[AUDIT 2026-11-16: POST-HOC/tautological (CLAIMS_AUDIT
  A6) … hard-codes G3 PASS … Do not cite CALIBRATED-AND-ALIVE as a
  live result … deposit … is ABSENT]`.
- `experiments/exp443_substrate_calibrated_falsifier.py`: REVIEW NOTE
  at `:2-6` ("TAUTOLOGICAL … carries no evidential weight"), the
  pre-registered lattice at `:33,40` (frozen docstring, historical),
  the AUDIT comment at `:98` (Section 1), and the branch assignment
  at `:101` — the code still computes the string, but every in-file
  annotation marks the verdict withdrawn / do-not-cite. Not a live
  document claim.
- `docs/CLAIMS_AUDIT.md:18` (A6) and `docs/FALSIFICATION.md:10`
  (header list): the audit record itself.
- (`docs/REVIEW-*.md` hits excluded as instructed; git commit `53b9d84`
  message retains the phrase — immutable history, already noted in
  REVIEW-claims-verification.)

**Verdict (Section 2): FAIL, minor.** 1 live location
(`RESEARCH_MAP.md:225-226`) + 2 line-unannotated ledger lines
(`FALSIFICATION.md:4097`, `:4104`). All other hits for all six patterns
are annotated, withdrawn-in-place, correction sentences, internal
gates, or the width-schedule 0.090 — each verified by reading context,
not by the exclusion rule alone.

## 3. Impossible-value scan over results/*.json — PASS (0 genuine offenders)

Method: recursive walk of every deposit, classifying keys by name
*and* by census/adjudication, because the corpus reuses `p`/`P` names
for pattern scores, probabilities, grid parameters and voltages. A
loose first pass found 149 `p == 0.0` hits and hundreds of
`p > 1` hits; **all** of them are in non-p-value keys (adjudication
table below). The genuine-p-value scan was then rerun with an
explicit key definition. Scan snapshot: 411 files (0 parse failures);
`exp466_decode_margin.json` landed mid-sweep and was checked
separately — clean (its Spearman ρ values are 0.31–0.53, verdict DEAD).

### Genuine p-values: 37 values, 0 impossible

Definition: keys `p_value`, `p_value_per_gate`, `spearman_p`,
`fisher_two_sided_p`, `PB1_mwu_p`, `PB2_mwu_p`, plus bare `p` **only**
where the same object carries `rho`/`spearman_rho`/`p_method`
(exp11, exp13, exp31, exp177).

- `p == 0.0` exactly: **0**. (`p` outside [0,1]: **0**.)
- Below attainable minimum (rank tests, n recoverable): **0**.
  - exp4 `spearman_p = 0.016667` with `spearman_n = 5`,
    two-sided exact — exactly the 2/5! floor (the old bogus 1.4e-24
    is gone).
  - exp11/13 `p = 0.10278`, `p_method` states n = 6 exact
    enumeration; floor 2/6! = 0.00278 < p. OK.
  - exp177 Spearman rows: n = 10 (min p 0.0247 ≫ 2/10!) and n = 20
    (min p 6.1e-4 ≫ 2/20!). OK. exp31: n = 153, p = 0.0429. OK.
  - Binomial/permutation primaries recomputed exactly and attainable:
    exp448 `p_value = 9.5367e-07` = 2⁻²⁰ floor (binomtest n=20,
    all success); exp453 `p_value = 3.9845e-27` recomputes exactly as
    binomtest(98, 100, greater), floor 2⁻¹⁰⁰ = 7.9e-31;
    exp456 `p_value = 9.09e-13` = 2⁻⁴⁰ (binomtest 40/40);
    exp449 permutation p = 1/10001 (sign-flip +1 smoothing floor);
    exp454 p = 2/10001. exp457 `p_value_per_gate = 0.03125` = 2⁻⁵.
  - exp21 `PB1_mwu_p = 0.987`, `PB2_mwu_p = 0.731` — in range; no
    small-n sibling, nothing impossible recoverable.
- exp264 (the underflow fix): **0 keys with p == 0.0.** Its three
  `fisher_two_sided_p` values (`sections/a1/a2_readout`, `readout`,
  `gates/A2`) are `5e-324` (`math.nextafter(0,1)` sentinel), each
  paired with `fisher_two_sided_p_log10 = -324.75` and an explanatory
  `…_p_note`. Positive, in [0,1], documented. (The `_p_log10` keys
  are log-values, correctly excluded from the p-value range check.)

### Loose-name zeros / out-of-range — all adjudicated non-p-values

The 149 loose `p == 0.0` hits break down by key as: `p_neg` ×105
(exp160 — negative-fraction, sibling `n_neg`; 0 when no negatives),
`P_break` ×22 (break probability, exp147/122), bare `p` ×9 (grid
parameter p = 0 in the exp163-family `pairs` objects, siblings
`n`/`k`; the same objects' p = 2…11 explain the loose "p > 1" hits),
`P_single` ×5 (pattern score, can be negative/>1 — exp418/302/403),
`P` ×3 and `P_union` ×2 (pattern scores, exp261/302), `p_iverm_anterior_failure`
×1 + `p_sch_ectopic_anterior` ×1 (exp131 seed proportions 0/1),
`boost_p_unverified` ×1 (exp10 boost parameter 0). Related
non-p-value keys: `tau_p`/`tau_p_star` (schedule parameter, up to
1e9), `boost_p_verified/unverified` (boost pattern/factor, up to
87.5), `mean_P`/`bnd_mean_P`/`P_human`/`P_comp` (pattern scores),
`p_keep`/`rewire_p`/`dim_p` (probabilities/dimension),
`p_author_denominator`/`p_null`/`p_conditional` (exp232 modelled null
probabilities), `fisher_two_sided_p_log10` (log value). None is a
p-value; none is reported as an offender.

### ρ, percentages, variances

- **ρ outside [−1,1]: 0.** 6,192 genuine ρ values under keys
  `rho` (6,154, range −0.771…1.0), `spearman_rho` (8, −0.164…1.0)
  and 13 suffixed variants — all within [−1,1]. The single loose
  substring hit is the *count* key `n_rhos_ok = 6`
  (`exp283…/gates/G1_grids_integrity_read_only/counts/`) — a count,
  not a correlation.
- **Percentages > 100 (bounded keys): 0.** Only 15 `*pct*`/`*percent*`
  key names exist corpus-wide; numeric values max out at
  `drop_pct = 5.56` (range −75.8…5.6 — signed drops, so negatives
  are legitimate signed changes, not bounded proportions) and
  `combined_pct = 41.3`, `additive_prediction_pct = 44.5`,
  `pns_single_pct = 25.9`. `improvement_pct` reaches −674.8 (signed
  percent change against a near-zero denominator — not a bounded
  proportion, and not >100). Nothing exceeds +100.
- **Negative variances: 0.** The only genuine variance-valued key is
  `gauge_share_of_residual_rank_variance` (2 values, ≥ 0). All other
  `*var*` substring hits are `variant`/`invariance` gate names or
  differences (`pooled_minus_max_variant`, legitimately negative) —
  adjudicated non-variances.

**Verdict (Section 3): PASS.** No impossible values under the
genuine-key definitions; exp264's p == 0.0 underflow is fixed
(0 such keys, sentinel + log10 + note in all 3 locations). The 149
loose-name zeros and loose out-of-range hits are documented above so
the adjudication is auditable. Nothing was fixed, per instructions.

## 4. Deposits vs scripts / provenance — PASS with observation

`results/exp46*.json` at snapshot (6 files, incl. mid-sweep exp466):

| Deposit | Matching script |
|---|---|
| exp460_p10_noise_feedback.json | experiments/exp460_p10_noise_feedback.py ✓ |
| exp461_syndrome_decode.json | experiments/exp461_syndrome_decode.py ✓ |
| exp462_epsilonT_fine_grid.json | experiments/exp462_epsilonT_fine_grid.py ✓ |
| exp463_kofn_gompertz.json | experiments/exp463_kofn_gompertz.py ✓ |
| exp466_decode_margin.json | experiments/exp466_decode_margin.py ✓ (landed mid-sweep) |
| exp46_m33_neural_channel.json | experiments/exp46_m33_neural_channel.py ✓ |

exp464/465/467: scripts present
(`exp464_independent_clocks.py`, `exp465_epsT_leak_limit.py`,
`exp467_codec_bakeoff.py`, untracked), deposits **absent** at
snapshot — per instructions this is recorded as *agent still
running*, not a failure. Every exp46* deposit present has a matching
script: **6/6**.

Provenance spot-check (10 random deposits, `random.seed(42)` sample:
exp450, exp145, exp104, exp77, exp218, exp205, exp196, exp158,
exp75, exp140), searching all nested keys:

- Experiment-identifier key (`exp`): **9/10** (all but exp450, whose
  top level carries `primary`/`variant` instead).
- Seed-ish keys (`seed`, `seeds`, `*_seed*`, `per_seed*`, …):
  **5/10** (exp145 `probe_seed`/`seeds`, exp218 `seeds`/`walk_seeds`,
  exp205 `seeds`, exp196 `decode_stable_seeds`, exp158 `hl_per_seed`).
  The other 5 carry no seed key in the deposit — seeds live only in
  the script for those.
- Genuine `script` key: **0/10** (the one substring hit is
  `description`). Fingerprint/SHA keys: **3/10** (exp218
  `f_sha256`/`sha256_16`, exp205 `window_sha256_16`, exp196
  `fingerprint`/`f_sha256`).

Observation (not a failure): provenance inside older deposits is
uneven — the `exp` id is near-universal, but seed/script/fingerprint
keys are present in only a minority. Contrast exp466's deposit,
which carries `script`, `seeds`, `argv` and `git_commit` top-level
keys — the stronger current standard.

**Verdict (Section 4): PASS with observation.** Traceability 6/6 for
present exp46* deposits; exp464/465/467 deposits pending (agents
running); deposit-internal provenance keys are sparse in the older
corpus sample (seed 5/10, script 0/10, fingerprint 3/10).

## Summary

| Section | Verdict |
|---|---|
| 1. Docstring audit notes | **PASS** — 16/16 (15 docstring + exp443 comment), none missing/duplicated/misplaced |
| 2. Lingering withdrawn claims | **FAIL (minor)** — 1 live location (`docs/RESEARCH_MAP.md:225-226`) + 2 line-unannotated ledger lines (`docs/FALSIFICATION.md:4097`, `:4104`); all other hits annotated/verified-acceptable |
| 3. Impossible values | **PASS** — 37 genuine p-values: 0 zero, 0 outside [0,1], 0 below rank-test floors; exp264 fisher p = 5e-324 sentinel (0 × p==0.0); ρ 0 outside [−1,1]; percentages 0 >100; variances 0 negative |
| 4. Deposits vs scripts | **PASS w/ observation** — exp46* deposits 6/6 with scripts; exp464/465/467 deposits absent = agents still running; provenance keys in 10-sample: exp-id 9/10, seed 5/10, script 0/10, fingerprint 3/10 |
