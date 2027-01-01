# Claims Verification — independent re-check (2026-12-12)

> **Partly superseded, 2027-01-01.** This re-check confirmed that the stored
> numbers matched the documents, which they do. It did not count the treatments
> an experiment actually delivered, or run the equations as printed. Both checks
> failed later: P2's arms were not dose-matched and P1's clamp applied ε twice
> per step. The P1, P2, P5 and P6 rows below are superseded by
> PRIMARY_RESULTS_ROUND9.md; A1 and the W-predictions are superseded by
> CLAIMS_AUDIT A21–A30.

**Scope.** Every headline claim in `README.md`, `docs/PRIMARY_RESULTS.md`,
`docs/PRIMARY_RESULTS_ROUND2–6.md`, `docs/CLAIMS_AUDIT.md` (A1–A20),
`paper/preprint.md`, and `CITATION.cff` (no numeric claims — version/date
only), plus the numbered predictions W1–W5. For each claim the evidence
chain (frozen gate → experiment script → stored results file) was located
and the headline number **recomputed from the stored results data**
(per-seed values where deposited). P2/P4 bootstrap CIs and sign-flip
p-values were additionally replicated bit-exactly by re-running the
scripts' own seeded RNG sequences (429/454) over the stored per-seed
values — no experiments were re-run. Pre-registration commits cited in
the results docs (6d64990, 6d2231c, 3053b8c, 09bcd48, 3111615, a5d7f39)
all exist with matching messages.

**Verdict key.** SUPPORTED = recomputation confirms the claimed number
and the PASS/FAIL grading follows from the frozen gates. PARTIALLY
SUPPORTED = core claim holds but a stated number/precision or framing
does not. NOT SUPPORTED = claim overturned by the evidence (in every
such case the current README/audit already grade it FAIL/withdrawn).
UNVERIFIABLE-BY-RERUN = no stored artifact or the environment lacks a
dependency; used for sub-numbers below.

**Bottom line.** Of 20 graded headline claims: **9 SUPPORTED,
3 PARTIALLY SUPPORTED, 8 NOT SUPPORTED.** All 8 NOT SUPPORTED claims are
already correctly graded FAIL/withdrawn in the current README,
CLAIMS_AUDIT and paper. The residual problems are (a) unretracted copies
of the withdrawn claims in older docs (Section 2), and (b) a few
over-precise or mis-sourced numbers inside otherwise-correct claims
(Section 3). Worst single discrepancy: the stored cross-species
`spearman_p = 1.4e-24` in `results/exp4_species.json`, ~22 orders of
magnitude below the smallest p attainable at n = 5 (exact one-sided
1/120 ≈ 0.0083).

---

## 1. Claim-by-claim verification

### 1a. Pre-registered primaries P1–P10 (gates frozen before runs)

| # | Claim | Verdict | Claimed | Recomputed from stored data | Evidence |
|---|---|---|---|---|---|
| P1 | Transient clamp rewrites target in 20/20; ε=0 abolishes; monotone dose-response | **SUPPORTED** | A 20/20 rewritten, B 20/20 not, C 20/20 not; dose means −35→0.17 … −15→1.00; half-effect ≈ −29 mV (PRIMARY_RESULTS) / −28.6 (paper) | A(h>0.7) = 20/20 (min h 0.830, mean 0.917), B(h<0.35) = 20/20, C = 20/20; dose means 0.166/0.425/0.684/0.938/1.000 — all match; linear interp to h=0.5 gives **−28.55 mV**; stored p = 9.54e-7 = exact binomial tail | `experiments/exp448_p1_target_memory.py`, `results/exp448_p1_target_memory.json` (per-seed h deposited). Script arms/gates match `docs/PRIMARIES.md` exactly |
| P2 | Sustained maintenance beats dose-matched one-shot | **SUPPORTED** | ×1.087 (1.081–1.093) vs ×1.044 (1.041–1.048), diff +0.043 (0.038–0.047), p=1e-4; "roughly doubles the lifespan benefit" | Means from stored per-seed medians: Rs=1.0866, Ro=1.0442, diff=0.0425; CIs and p **replicate bit-exactly** from stored values with the script's `default_rng(449)` sequence; benefit ratio (Rs−1)/(Ro−1) = **1.96×** ✓ | `experiments/exp449_p2_maintenance.py`, `results/exp449_p2_maintenance.json`. Caveat (already in audit): uses legacy deaths-only `median_lifespan`, not KM; no sustained median nears the 130-yr censoring bound, so grading unaffected |
| P3 | Engine-dominant variant: h_sys sets Gompertz β | **NOT SUPPORTED** (docs' FAIL grading is correct) | FAIL (0/2 gates); elasticity −0.16 ± 0.04; β/h_sys 1.19 → 0.24 | OLS on stored rows recomputes elasticity **−0.157** (stored −0.157); β/h_sys = 1.187/0.795/0.529/0.350/0.241; gates G3a (≥0.5) and G3b ([0.5,1.5] all levels) both fail as recorded | `experiments/exp450_p3_engine_variant.py`, `results/exp450_p3_engine_variant.json`; exploratory `exp451` (h0=0, elasticity −4.68) also recomputes exactly |
| P3′ | Odds hazard link lets h_sys set β | **NOT SUPPORTED** (FAIL correct) | FAIL; elasticity −0.32 ± 0.02 | OLS recomputed **−0.316** (stored −0.316); β/h_sys falls 1.68 → 0.27 across levels | `experiments/exp452_p3prime_odds_link.py` (+ exploratory `exp455`, −1.90, recomputes exactly), `results/exp452_*.json`, `results/exp455_*.json` |
| P5 | P1 memory robust to ×0.5–×2 parameter changes (only ε matters) | **SUPPORTED** | γ/g/μ/noise 10/10 everywhere (mean h 0.86–0.96); ε×0.5 → 0/10 (h=0.54), ×0.71 → 8/10; ε=0 ablation fails in all 20 cells; p=4e-27 | All 16 non-ε cells 10/10, mean-h range **0.863–0.956** ✓; ε cells exactly as claimed; C_not = 10/10 in all 20 cells ✓; binomial p recomputed over the 98/100 G5a successes = **3.98e-27** ✓. Minor wording: the "cliff at ε/γ ≈ 0.12" is the first *passing* scan point (rate 0 at 0.08, 0.8 at 0.12); the bracket is (0.08, 0.12] and P6's pooled fit puts the 50% point at ε/γ ≈ 0.108 for T=24 h | `experiments/exp453_p5_p1_robustness.py`, `results/exp453_p5_p1_robustness.json` |
| P4 | Aging loses information beyond noise alone | **SUPPORTED** (small, as narrowed in docs) | Young 1.553, full 0.482, noise-only 0.565, GJ-only 1.570 bits; GJ decay adds +0.083 bits (CI 0.060–0.104); noise explains 92% | From stored per-seed rows (n=20): means match to 3 dp; extra drop = **0.0828 bits**; noise share = 0.988/1.071 = **92.3%** ✓; all CIs + p=2e-4 replicate bit-exactly with `default_rng(454)`. Note: GJ-only "drop" is −0.018 bits (MI slightly *rises*, CI −0.028…−0.008 excludes 0) — docs' "no loss / does nothing" is a fair simplification of a −0.018-bit effect, but strictly the sign is opposite | `experiments/exp454_p4_information_loss.py`, `results/exp454_p4_information_loss.json` |
| P6 | Memory threshold = plasticity × exposure time; collapse at ε·T ≈ 0.65 | **PARTIALLY SUPPORTED** | Gates PASS (3/3); matched ε·T=0.96 pairs all 10/10; "at every ε the 50% point sits at ε·T ≈ 0.64–0.72"; pooled logistic 50% at 0.65 | Gates/matched pairs exact: (0.5,48)=(0.75,32)=(1,24)=(1.5,16)=10/10 ✓, p=9.09e-13 ✓. Pooled logistic εT₅₀ stored = **0.646** ✓. But per-ε linear interpolation of the stored grid gives 50% points **0.64 / 0.63 / 0.73 / 0.56** for ×0.5/×0.75/×1.0/×1.5 — the ×1.5 row crosses 50% somewhere in (0.24, 0.72] and ×1.0 in (0.64, 0.96], so "0.64–0.72 at every ε" is tighter than the per-row grid supports; it holds only as the pooled-fit statement | `experiments/exp456_p6_eps_time.py`, `results/exp456_p6_eps_time.json` (counts only; per-seed h not deposited, counts suffice for gates) |
| P7 | Escape (negligible senescence) needs state + clock repair together | **SUPPORTED** | Both every 10 yr → 83% alive at 300 yr, KM median ∞; every 20 yr → 77%; either alone adds ~25–30 yr; gates PASS 5/5 seeds | Per-seed stored values: M3 alive@300 mean **83.1%** (seeds 0.805–0.885, all >50% ✓ G7b), M4 **77.2%**, M2 7.0%, M1 0% (KM medians 95.8–101.3 <200 ✓ G7a); residual-hazard arithmetic in ROUND4 (−ln0.83/252 ≈ 7e-4/yr) checks out. Minor: `PRIMARIES_ROUND4.md` defines M3 as "M1 and M2 together, both every 10 yr" while the script (and ROUND4 results table) apply state repair every 10 yr, not yearly — results doc matches script, gate text is ambiguous | `experiments/exp457_p7_escape.py`, `results/exp457_p7_escape.json` |
| P8 | Escape needs ≥75% repair every 10 yr (or 100% every 20 yr); partial repair sub-proportional | **SUPPORTED** (on stored means) | Frontier table R10: c0.75→0.66, c1.0→0.84; c0.5→0.19 (<½ of full); nothing at ≥30-yr spacing escapes; full-repair medians 60yr→~94, 40yr→~125, 30yr→~250, 20yr→∞ | All 20 cell means match the ROUND5 table (e.g. R10c0.5=0.185 vs 0.5×R10c1.0=0.422 ✓ G8b); monotone-in-R and monotone-in-c both hold at tol 0.05 ✓ G8a; stored frontier {10:0.75, 20:1.0, 30/40/60:None} ✓; medians: R30c1.0 seeds [248, 249, 285] (cross-seed median 249 ≈ docs' "~250"; mean 261), R40 mean 125.3, R60 mean 93.8 ✓. Weakness: JSON stores cell **means over 3 seeds only** — per-seed alive fractions not deposited, so per-seed escape at the frontier cannot be re-checked (gates, however, are defined on means, and those verify) | `experiments/exp458_p8_repair_frontier.py`, `results/exp458_p8_repair_frontier.json` |
| P9 | Synergy is state × **noise** clock; junction-loss repair irrelevant | **SUPPORTED** | State+noise → 85% alive@300 (all seeds escape); state+junction → 0%; junction-only = no repair (~70 yr) | Stored per-seed: S+N mean **85.0%**, S+GN **85.1%**, S+G **0.0%** (KM ~81), G-only 0.0% (KM ~70 = P7 none), N-only 6.7% ✓ gates G9a/G9b follow. Note exp459 has no state-only or none arm; "junction adds nothing" rests on S+GN≈S+N and G-only≈none-from-P7 — sound, but indirect | `experiments/exp459_p9_which_clock.py`, `results/exp459_p9_which_clock.json` |
| P10 | With damage→noise feedback (φ=0.9), state repair alone escapes | **NOT SUPPORTED** (FAIL/near-miss grading correct) | FAIL: 47% alive at 300 yr, 0/5 seeds escape, medians 279–298 yr; κ_dam = 1.49 (φ=0.5), 2.69 (φ=0.9); state+noise escapes at all φ (80–85%) | Stored per-seed: φ0.9 state-only mean **47.0%**, seeds [0.445…0.500] → **0/5 > 50%** ✓ G10a fails as recorded; KM medians 278.8–298.5 ✓; gains +19 yr (φ0.5) and +187 yr (φ0.9) vs docs' ~+20/~+190 ✓; κ_dam values consistent with the frozen calibration rule (implies base κ_noise = 0.048, matches `AgingParams`). Minor label conflation: ROUND6's φ=0 "state-only ~81 yr" row is P9's S+G arm relabelled (numerically equivalent given P9, but not literally a state-only arm) | `experiments/exp460_p10_noise_feedback.py`, `results/exp460_p10_noise_feedback.json` |

### 1b. Pre-audit headline claims (CLAIMS_AUDIT A1–A9)

| # | Claim | Verdict | Claimed | Recomputed / checked | Evidence |
|---|---|---|---|---|---|
| A1 | Gompertz-form mortality emerges | **PARTIALLY SUPPORTED** | Audit: STANDS (form only), "exp3 AIC comparison" | `results/exp3_gompertz.json`: in the adult (≥35) window the best model is **Weibull in 3/3 seeds**; Gompertz AIC gaps are +16.6/+31.8/+23.3 (passes exp3's own lax C1 bar of "within 60"). Gompertz wins only the narrow 35–70 window (C1b=true), whose construction (`exp3_gompertz.py:41-42`) sets survivors (inf) to exactly age 70 — i.e. treats censored individuals as deaths at 70. So "Gompertz form" holds under a within-60-AIC criterion and in a censoring-distorted window; the unqualified STANDS overstates the adult-window evidence | `experiments/exp3_gompertz.py`, `results/exp3_gompertz.json` |
| A2 | Mean fitted β = 0.090/yr, "the empirical human range" | **NOT SUPPORTED** (withdrawal correct) | Withdrawn; corrected β = 0.054 ± 0.002 | exp447 deposit: baseline β mean **0.0537, sd 0.0016** (scale-1.0 rows) ✓ audit's 0.054 ± 0.002. The original 0.090 is **not reproducible from any deposit**: exp3's uncorrected adult-window betas average **0.078** (narrow-window ≈0.16); HISTORY traces 0.090 to a "162-run sweep" whose deposit (`results/sweep/`) does not exist in the repo. Truncation-fix sub-claim (MLE recovers β within 6% on synthetic data): test code present (`tests/test_survival_fit.py`) but **UNVERIFIABLE-BY-RERUN in this environment** (scipy not installed); the audit's illustrative "true 0.05 → 0.058 uncorrected" is not asserted by any test | `experiments/exp447_beta_sensitivity.py`, `results/exp447_beta_sensitivity.json`, `tests/test_survival_fit.py` |
| A3 | β is set by the inflammaging engine h_sys | **NOT SUPPORTED** (withdrawal correct) | exp3 C2=False; exp447 elasticity −0.10 (INERT) | Stored exp447 elasticity for h_sys = **−0.099** ✓; no parameter reaches the script's \|e\|≥0.5 CONTROLS bar (largest: kappa_noise 0.439, non-monotone — β peaks at the default scale then falls both ways, consistent with the audit's fitting-window-artefact reading) ✓ | `results/exp447_beta_sensitivity.json`; `results/exp3_gompertz.json` (`C2_beta_tracks_engine: false`) |
| A4 | Cross-species Spearman ρ = 1.00 as model evidence | **NOT SUPPORTED as evidence** (withdrawal correct) | Withdrawn: presets ordered by lifespan by construction; exact n=5 p = 1/120 | Verified directly from `SPECIES_PRESETS`: `seed_rate`, `h_sys`, `mortality_k` are each strictly monotone (decreasing) in observed lifespan — ρ=1 is forced by construction ✓. **Stored `spearman_p = 1.4e-24` is itself bogus**: exp4 computes ρ on the 5 finite species (hydra's predicted median is inf, excluded, then narrated as "immortal by preset"); the smallest exact one-sided p at n=5 is 1/120 ≈ 0.0083, so the deposited p understates by ~22 orders of magnitude (scipy asymptotic approx. evaluated at ρ=1). Predicted medians also compress lifespan ~100× (human 5.87 yr predicted vs 80 observed; stored `ratio_compression_limitation: true`) | `experiments/exp4_species.py:53-55`, `cultivation/bioelectric/aging.py` (`SPECIES_PRESETS`), `results/exp4_species.json` |
| A5 | Model "runs on the real HCP connectome"; human transfer (Outcome B) | **PARTIALLY SUPPORTED only as narrowed** | Narrowed: input is HCP **functional** connectivity; graph-robustness test, not human transfer | `data/human_fc_schaefer400.npy` is FC by name; `human/substrate.py:3-7` now carries the scope note (BOLD correlations used as conductance, top-6 sparsified). The narrowed claim (qualitative behaviour robust to graph topology) is the most the data support. The original "real human connectome / PARTIAL TRANSFER" framing (HUMAN_EXTENSION.md, exp401–406 docstrings) is **not supported** — see Section 2 | `human/substrate.py`, `data/human_fc_schaefer400.npy`, `docs/HUMAN_EXTENSION.md` |
| A6 | exp443 substrate-calibrated falsifier: d-02 CALIBRATED-AND-ALIVE | **NOT SUPPORTED** (audit's tautology verdict correct) | POST-HOC/tautological: kill window = achieved − band, tested achieved ≥ window | Verified in code, stronger than the audit states: `exp443_substrate_calibrated_falsifier.py:92,98` sets `kill_cal = achieved - band` then `alive = achieved >= kill_cal` (true for any achieved when band>0), and line 99 hard-codes `verdicts["G3"] = "PASS"` regardless; G2/G4 are likewise assigned PASS unconditionally (lines 91, 107). The test cannot fail. The numbers (achieved 7.4110, band 0.58, window 6.8310, nominal bar 9.42) have **no stored artifact**: `results/exp443_substrate_calibrated_falsifier.json` and `results/exp437_d02_wetlab_test.json` are both absent from the repo (scripts write them; the ledger/commit claim a "local credited run") — the figures survive only in `docs/FALSIFICATION.md:4143` and commit 53b9d84's message. exp437's original DEAD reading (arms 7.41–7.86 < bar 9.42) is consistent with its script logic but equally deposit-free | `experiments/exp443_substrate_calibrated_falsifier.py:91-105`, `experiments/exp437_d02_wetlab_test.py`; deposits **missing** |
| A7 | Stage scores "95% / 101% PASSED" | **NOT SUPPORTED** (withdrawal correct) | Withdrawn: no definition of the percentages exists | Confirmed: no metric definition found anywhere; percentages appear only as status banners (Section 2). Nothing to recompute — the claim was never operationalised | `docs/PROJECT_COMPLETE.md`, `docs/HISTORY.md` scoreboards |
| A8 | Level-1 planarian memory + cancer-normalisation reproductions | **SUPPORTED** (qualitative) | Stands: tests green, structure matches Durant 2017 / Chernet & Levin 2015 | `results/exp1_regeneration.json`: wt_stable, twoheaded_achieved, memory_persists (tail h 0.856→0.954 over 2 rounds), GJ-block control no-reprogram — all true as stored. `results/exp2_cancer.json`: untreated persists, GJ-restore normalises, depolarising fails, locked not normalisable — all true as stored. Evidence is single-run per case (n=1); the memory half was later upgraded to 20-seed confirmatory status by P1 | `experiments/exp1_regeneration.py`, `exp2_cancer.py`, `results/exp1_*.json`, `results/exp2_*.json` |
| A9 | RS/GF(256) codec layer | **SUPPORTED** | Stands: unit tests | Codec modules present (`cultivation/coding/gf256.py`, `reed_solomon.py`, `cultivation_codec.py`); in a partial test run here, the GF(256) axioms, RS erasure-capacity/refusal, double-corruption (10/10) and BP denoising checks in `tests/test_units.py` printed OK before the harness stopped on a missing `sklearn` import (environment dependency, not a codec failure); `test_fidelity`, `test_d3_semantics`, `test_vmem_inference` pass outright. Full `python3 -m tests.run_tests` could not complete in this environment (missing scipy/sklearn) — **UNVERIFIABLE-BY-RERUN as a whole here**, with all codec-specific checks that did execute passing | `cultivation/coding/`, `tests/test_units.py`, `tests/run_tests.py` |

### 1c. Paper (`paper/preprint.md`) and predictions

- Every number in the paper's abstract/results traces to the recomputations
  above (P1 20/20 + ε=0 ablation, half-effect −28.6 mV ✓, P2 ×1.087/×1.044
  with CIs ✓, P3 elasticity −0.16 ✓, P5 400 runs ✓, P4 92%/+0.08 bits ✓,
  P6 ε·T ≈ 0.65 pooled fit ✓). Two presentational issues: (i) the paper
  **predates rounds 4–6** — P7–P10 (the 83%/47%-at-300-yr results) are
  absent, so the preprint understates the current claims rather than
  overstating them; (ii) "ε below ×0.71 abolishes memory" is imprecise —
  ×0.71 itself gives 8/10 (passes gate G5a); ×0.5 gives 0/10. The
  Limitations section correctly lists the withdrawn claims.
- **W1–W5** (`docs/DATA_CONTACT.md`): **SUPPORTED as model predictions** —
  W1 half-effect −28.6 mV ✓ (recomputed −28.55), W2/W3/W4 trace to P1
  arms ✓, W5 ε·T ≈ 0.65 traces to P6's pooled fit ✓ (with P6's per-row
  precision caveat). Correctly labelled predictions; no wet-lab data
  exist (DATA_CONTACT:4-6 is candid about this).

---

## 2. Lingering withdrawn claims (still in the repo, by file:line)

The current README banner, CLAIMS_AUDIT, paper, HISTORY:109-110,
`human/substrate.py:3-7` and `exp443`'s header note correctly retract the
withdrawn claims **in place**. The following instances remain
**unretracted** (no withdrawal annotation at or near the line). Ledger
docs (`HISTORY.md`, `FALSIFICATION.md`, `NIGHT_LOG.md`) are historical
records, which mitigates but does not eliminate the problem — README
links them without an "unaudited" warning on the FALSIFICATION ledger.

**β ≈ 0.09 / "human range" (A2):**
- `docs/RESEARCH_MAP.md:66` — "(β ≈ 0.090, the human range)" as a live finding
- `docs/RESEARCH_MAP.md:433` — table row "Gompertz emergence (β=0.090), species ranking | exp3, exp4…"
- `docs/HISTORY.md:109` — annotated WITHDRAWN in place ✓ (listed for completeness; this one is handled)

**Cross-species ρ = 1.00 (A4):**
- `docs/RESEARCH_MAP.md:67` — "cross-species lifespan ordering ρ = 1.00"
- `docs/FALSIFICATION.md:29` — "T2.2a … **PASS** | exp4: rho = 1.00, hydra negligible senescence"
- `docs/HISTORY.md:110` — annotated WITHDRAWN in place ✓

**Stage percentages / "PROJECT COMPLETE" (A7):**
- `docs/PROJECT_COMPLETE.md:1` — title "PROJECT COMPLETE"; `:22` Stage 1 "(~95%, complete)"; `:25` Stage 2 "(~90%, complete)"; `:28-29` Stage 3 "(~95%, 101% PASSED) … 101% of the target set reached"; `:31` Stage 4 "(~90%, closed)"; `:33` Stage 5 "(~90%, 2 of 3 paths CLOSED)". No retraction banner anywhere in the file.
- `docs/HISTORY.md:760` — "Stage 1 (炼气) ~95%"; stage scoreboards at `:947, :959, :989, :1017, :1053, :1118`
- `docs/NIGHT_LOG.md:241, :259` — stage scoreboards
- `docs/FALSIFICATION.md` — "101% path" framing at `:1904, :2284, :2397, :3692, :3749, :3760` (historical ledger entries)
- Code docstrings still using the 101% frame as a live design target: `experiments/exp81_compiler_v4.py:2`, `exp136_generator_v6.py:2`, `exp137_universal_reader.py:2`, `exp141_generator_wide.py:3`, `exp150_generator_complete.py:15,120,619,630`, `exp151_self_expansion.py:4,9`, `exp162_zero_substrate.py:10`, `exp218_autocatalytic_axis.py:4`, `exp68_coherence_search.py:10`

**exp443 tautological falsifier as a live PASS (A6):**
- `docs/FALSIFICATION.md:4143` (final line) — L338 presents exp443 as "5/5, branch **CALIBRATED-AND-ALIVE** … keeps the d-02 claim alive in silico" and asserts a deposit that is not in the repo. No tautology note.
- `experiments/exp443_substrate_calibrated_falsifier.py:31-35, 40-41, 100-105` — body still computes/prints the CALIBRATED-AND-ALIVE branch as a live result (header lines 2–6 do carry the review note ✓)
- git commit `53b9d84` message — "exp443 LANDED … CALIBRATED-AND-ALIVE 5/5" (history, not editable; noted for completeness)

**Human "connectome" transfer / Outcome B (A5):**
- `docs/HUMAN_EXTENSION.md` — zero retraction mentions in the file. `:11-18` "Outcome B — PARTIAL TRANSFER … findings transfer to real human data"; `:29-30` "extend the model to real human connectome"; `:91` "The machinery runs on a real human connectome"; `:93-96` transfer verdicts per experiment; `:107` "Outcome B — PARTIAL TRANSFER" determination; `:113,118,139,227` connectome-transfer conclusions. (Ironically `:41` correctly names the data "HCP group-average functional connectome" — the conclusions still overreach the input.)
- Experiment docstrings: `experiments/exp401_human_substrate.py:9-10` "extend the model to a REAL human connectome" (though `:13-14` correctly says "functional connectome"); `exp402_fidelity_eeg.py:5`, `exp403_history_preconditioning.py:9`, `exp404_composition_combined.py:5`, `exp412_invisibility_human.py:2,9`, `exp433_recipe_on_connectome.py:2,6,10` — all frame the FC graph as "the human connectome" without the scope note that `human/substrate.py` now carries.
- Not lingering claims (checked): `cultivation/neural/connectome.py` is the *C. elegans* structural connectome loader (Cook et al. 2019) — a legitimate distinct usage. The ρ=1.0 instances in `exp42/62/72` are internal dose-monotonicity gate checks, not the cross-species claim.

**Aged-MI figure 1.55 → 0.83 bits (pre-P4 exp5 framing; see §3):**
- `docs/HISTORY.md:111` — unannotated (unlike :109-110 beside it)
- `docs/FALSIFICATION.md:33` — "T2.3b PASS | exp5: 1.55 -> 0.83 bits (>45% loss)"
- `docs/RESEARCH_MAP.md:67` — "I(V;M) decaying 1.55 → 0.83 bits"
- `docs/THEORY.md:54-55` — "Measured: 1.55 bits young → 0.83 bits aged (exp5)" presented as current theory; no withdrawal mention in file

---

## 3. Missing / weak evidence and internal inconsistencies

1. **Missing deposits — exp437 and exp443.** Both scripts write a results
   JSON as a formal gate (exp443 G5), both commit/ledger entries claim a
   deposit, and neither file exists in the repo at HEAD
   (`results/exp437_d02_wetlab_test.json`, `results/exp443_*.json` absent;
   "7.4110" occurs in exactly one file, `docs/FALSIFICATION.md:4143`).
   The tautology (A6) is provable from code alone, but every number in
   the d-02 episode (7.41 / 0.58 / 6.83 / 9.42) is **UNVERIFIABLE** from
   stored artifacts. Rerunning the scripts was not done here — they
   write deposits, which this review's read-only mandate forbids.
2. **Missing deposit — the β = 0.090 sweep.** HISTORY:109 attributes
   0.090/yr to a "162-run sweep"; `exp8_sweep.py` writes to
   `results/sweep/cell_*.json`, a directory that does not exist in the
   repo. The exp3 deposit that does exist gives 0.078 (adult) / ≈0.16
   (narrow). The original headline β was therefore never reproducible
   from the repo's own artifacts — independent of the truncation issue.
3. **Bogus stored p-value — exp4.** `spearman_p = 1.4e-24` at n=5
   (exact floor 0.0083). Any downstream citation of exp4's p inherits a
   ~22-orders-of-magnitude error. The audit's replacement (1/120) is
   correct.
4. **MI aged value mismatch.** Docs quoting exp5 say aged MI = 0.83 bits
   (HISTORY:111, FALSIFICATION:33, THEORY:55, RESEARCH_MAP:67,
   PRIMARIES:78); `results/exp5_information.json` stores **0.44 bits** at
   age 1.0 (0.77 at 0.8), and the pre-registered P4 pipeline gives 0.48
   for full aging. The 0.83 figure matches no deposit. P4's own
   confirmatory numbers are unaffected (they supersede exp5), but the
   0.83 instances should be corrected or struck.
5. **Gompertz-form evidence is thinner than STANDS implies.** A1's
   adult-window result is Weibull-best in 3/3 seeds; the Gompertz win is
   confined to the 35–70 window with survivors recoded as deaths at 70
   (`exp3_gompertz.py:41-42`). "Competitive within 60 AIC" is exp3's own
   C1 criterion — defensible, but "STANDS (form only)" in the audit
   should carry that qualifier wherever quoted.
6. **P8 per-seed data not deposited** (cell means over 3 seeds only) and
   **P6 per-seed h not deposited** (counts only). Gates for both are
   defined on the deposited aggregates, so verdicts verify; but
   seed-level robustness statements at the P8 frontier (e.g. "escape in
   all seeds at c=0.75") cannot be re-checked. P1/P2/P4/P5(partially)/
   P7/P9/P10 deposits are per-seed and fully recomputable — the standard
   the other rounds should match.
7. **P6 precision overstatement** (see §1a): per-ε 50% brackets from the
   stored grid are (0.48,0.64] / (0.48,0.72] / (0.64,0.96] / (0.24,0.72]
   in ε·T; the "0.64–0.72 at every ε" phrasing in ROUND3 exceeds what
   the grid resolves. The pooled logistic (0.646) and all gates are fine.
8. **P4 GJ-only sign:** stored drop is −0.018 bits (CI excludes 0 on the
   negative side). ROUND2's "GJ decay alone does nothing" glosses a
   small *increase* in MI under GJ decay alone. Immaterial to P4's PASS
   (G4a concerns the noise-present contrast), worth a one-line correction.
9. **Label conflations (minor, numbers unaffected):** ROUND6's φ=0
   "state-only" row reuses P9's S+G arm; PRIMARIES_ROUND4's M3 definition
   text ("M1 and M2 together, both every 10 yr") vs the script's
   state-every-10-yr; CLAIMS_AUDIT lists A15 out of order (after A20);
   paper presents P5/P4 after P2 in Results and omits P7–P10 entirely.
10. **Environment:** `python3 -m tests.run_tests` cannot complete in a
    clean environment without scipy/sklearn (test_survival_fit needs
    scipy; test_units needs sklearn for a non-codec check). All checks
    that did execute passed, but the survival-fit recovery claim (A2's
    fix) and the full-suite green badge are **UNVERIFIABLE-BY-RERUN**
    here; requirements-lock should be the arbiter outside this sandbox.

---

## 4. Summary counts

| Verdict | Count | Claims |
|---|---|---|
| SUPPORTED | 9 | P1, P2, P4, P5, P7, P8, P9, A8 (Level-1), A9 (codec) |
| PARTIALLY SUPPORTED | 3 | P6 (ε·T per-ε precision), A1 (Gompertz form), A5 (human — narrowed only) |
| NOT SUPPORTED | 8 | P3, P3′, P10 (all correctly graded FAIL in docs), A2 (β=0.090), A3 (h_sys sets β), A4 (ρ=1.00), A6 (exp443), A7 (stage %) |
| UNVERIFIABLE (whole-claim) | 0 | — (sub-numbers unverifiable: exp437/443 figures, β=0.090 sweep, survival-fit <6% rerun, full test suite in this env) |

Every FAIL/withdrawal grading in the current README, CLAIMS_AUDIT table
and preprint was independently confirmed against stored data — no
PASS in the current headline accounting was found to be wrong, and no
FAIL was found to be mis-graded. The actionable residue is documentary:
unretracted copies in `RESEARCH_MAP.md`, `PROJECT_COMPLETE.md`,
`HUMAN_EXTENSION.md`, `THEORY.md`, the FALSIFICATION ledger and exp401–
433 docstrings (§2), the missing exp437/443 deposits and β-sweep (§3),
and the exp4 p-value / 0.83-bits figures (§3.3–3.4).

**Worst discrepancy found:** `results/exp4_species.json` stores
`spearman_p = 1.4e-24` for a five-species perfect ranking whose exact
one-sided p cannot be smaller than 1/120 ≈ 8.3e-3 — an overstatement of
significance by ~22 orders of magnitude in a deposited artifact
(runner-up, claim-scale: β = 0.090/yr vs the truncation-corrected
0.054/yr, +67%, with the 0.090 figure itself irreproducible from any
deposit in the repo).
