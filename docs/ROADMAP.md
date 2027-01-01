# Roadmap (updated 2026-11-16, after phases 1–5)

> **Updated 2027-01-01 (third pass).** Round 11 followed the rewritten patch for
> 500 days: nothing holds a pattern, and the lifetime goes as the square of the
> patch, about 8 d² hours, as the equations predict
> ([PRIMARY_RESULTS_ROUND11.md](PRIMARY_RESULTS_ROUND11.md), audit A37). The
> untreated gradient washes out too. A bistable single-cell term is now the one
> change that would matter, and it has a figure to beat.
>
> **Updated 2027-01-01 (second pass).** Round 7 was merged from its branch with
> its verdicts unchanged, and Round 10 re-tested its 2-D result: the rewrite
> decays for a patch about 5 cells deep and holds at 10 or more, in a chain and
> a sheet alike ([PRIMARY_RESULTS_ROUND10.md](PRIMARY_RESULTS_ROUND10.md),
> audit A36). Next in the model: a bistable single-cell term, which is the only
> way a small patch could hold.
>
> **Updated 2027-01-01.** Round 9 corrected P1, P2, P5 and P6 and withdrew "Gompertz-shaped" ([PRIMARY_RESULTS_ROUND9.md](PRIMARY_RESULTS_ROUND9.md), [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) A21–A30). Ticks below record what was done at the time.

## Done
- [x] **Review fixes:** truncated Gompertz MLE, exp447, claims audit, honest README (PR #1)
- [x] **Phase 1:** primaries P1–P3 frozen before running (`docs/PRIMARIES.md`, commit 6d64990)
- [x] **Phase 2:** 20-seed runs with CIs, ablation (ε = 0), GJ control, dose arm and Holm correction. P1 PASS, P2 PASS (`docs/PRIMARY_RESULTS.md`)
- [x] **Phase 3:** P3 Gompertz repair tested: FAIL, cause diagnosed (saturating hazard). Units table (`docs/UNITS.md`). Dormant-channel decision recorded
- [x] **Phase 4:** data audit (no absolute planarian mV exists); four falsifiable wet-lab predictions W1–W4 (`docs/DATA_CONTACT.md`)
- [x] **Phase 5:** draft preprint (`paper/preprint.md`), `CITATION.cff`, `.zenodo.json`, `experiments/INDEX.md`

## Needs Jack (cannot be done from code)
- [x] **Paper's scope decided (2027-01-01):** the ageing cohort is out; the paper covers the tissue model alone (audit A31).
- [x] **Name, affiliation and an AI-use statement** are on the paper (2027-01-01).
- [ ] **Read the paper yourself** before it goes anywhere: `paper/preprint.md`, with `paper/preprint.pdf` beside it. Held by your decision of 2027-01-01 to keep it in the repository for now.
- [ ] **Post it, when you want to.** bioRxiv or arXiv (q-bio.TO). Both ask about affiliation and AI use; the statement is already in the paper.
- [ ] **Zenodo DOI.** Connect the GitHub repo at zenodo.org → GitHub, then publish a release `v0.3.0`. `.zenodo.json` is ready.
- [ ] **Wet-lab collaborator.** Send W1–W6 plus the protocol doc to a planarian lab. W5 separates this model from its closest relative; W6, small patch against large, is the sharpest test of whether real tissue is bistable; W4 needs a blocker-only control.
- [ ] **Shrink the repo.** Approve a history rewrite (`git filter-repo`) to move `results/` (54 MB) and `research/data` (18 MB) to a Zenodo record. Not started, and it would rewrite every commit id.
- [x] **Pull request 5 is in.** GitHub closed it as merged when Round 7 landed on main, 2027-01-01 (`docs/ROUND7_MERGE_MAP.md`).

## Round 2 done (docs/PRIMARY_RESULTS_ROUND2.md)
- [x] P5 robustness: PASS (ε cliff found)
- [x] P4 information loss: PASS, narrowed
- [x] P3′ odds link: FAIL, root cause = stochastic single-onset

- [x] **P7** (round 4): escape in the model needs state + clock repair; synergy found
- [x] README cut to 65 lines; the night-by-night log moved to docs/HISTORY.md; censoring-aware median added

- [x] **Round 7:** reliability model (650× faster), first real-data contact (Barbi 2018 plateau), repair with harm, 2D tissue. 5/5 FAIL as frozen; 2D memory decay found

## Next science (each must be pre-registered first)
- **TOP: bistable cells.** Add voltage-gated nonlinearity so rewritten patterns are true attractors; re-test P1 and P14 in 2D/3D.
- **Gompertz-regime reliability model:** small λ, many elements; match the plateau level of 0.7.
- **Optimal-control repair scheduling** on the fast model.
- [x] **P8/P9** (round 5): frontier = ≥75% every 10 yr; the noise clock carries the effect, junction loss is irrelevant
- [x] **P10** (round 6): FAIL, near miss. Damage repair alone reaches 47% alive at φ = 0.9; a noise reset is still needed
- **Key biological unknown:** the damage-driven fraction φ of age-related noise. Proposed measurement: does senolytic clearance slow epigenetic-clock drift, and by how much?
- [x] **P6** (round 3): ε × exposure-time threshold. PASS. *(The value 0.65 was the pass mark h > 0.5 under the double-ε clamp; under the published equations it is 1.24 at h > 0.7, exp471.)*
- **P3″:** a redundant-subsystem (reliability-theory) aging structure, as the only credible route to a rate-setting mechanism.
