# bioelectric-cultivation

> ## Status (2027-01-01): exploratory simulation toolkit, claims audited twice
>
> This repository is a **simulation toolkit plus a set of open hypotheses**, not
> a completed result. **Canonical status: [docs/STATUS.md](docs/STATUS.md)**; if
> anything here disagrees with it, STATUS.md and
> [docs/CLAIMS_AUDIT.md](docs/CLAIMS_AUDIT.md) win.
>
> **What holds**
> - **Memory by exposure.** In a chain of coupled cells, a transient voltage clamp
>   leaves a lasting change once learning rate × exposure time is large enough
>   (ε·T ≈ 1.24 at the pass mark h > 0.7), provided regrown cells copy the stored
>   target. 20/20 seeds at 48 h, 0/20 at 24 h
>   ([Round 9](docs/PRIMARY_RESULTS_ROUND9.md)).
> - **Known disagreement with experiment.** Gap-junction block alone gives 0/20
>   here and 25% two-headed worms in Durant et al. 2017.
> - **Nothing holds it.** A rewritten patch decays in about 8 × depth² hours
>   (90 h at 5 cells, 719 h at 10, 5,081 h at 25), which is what the equations
>   give for a target that diffuses at εg/γ + μ = 0.047 cells² per hour. Even the
>   untreated head-to-tail gradient washes out, with a half-life of 800 h in a
>   20 × 20 sheet. Every result here is about a transient
>   ([Round 11](docs/PRIMARY_RESULTS_ROUND11.md)).
> - The RS/GF(256) codec layer, by unit tests.
>
> **Round 7** (reliability-theory ageing model, the fit to human mortality, costly
> repair, the first 2-D test) sat on its own branch from November 2026 and was
> merged on 2027-01-01 with its verdicts unchanged:
> `docs/PRIMARY_RESULTS_ROUND7.md`, renames in `docs/ROUND7_MERGE_MAP.md`.
>
> **Withdrawn on 2027-01-01** (audit A21–A36)
> - "Sustained maintenance beats the same dose given once": the doses were not
>   matched. With the same allowance, one early treatment wins (×1.049 against
>   ×1.010). Target correction alone does nothing (×0.9996); the gain comes from
>   clearing senesced cells.
> - "A slow target is necessary and sufficient", "threshold at ε/γ ≈ 0.12",
>   "sigmoidal dose response" and "Gompertz-shaped mortality".
>
> **Withdrawn earlier:** β ≈ 0.09/yr "in the human range" (corrected β = 0.054, and
> no parameter controls it), the cross-species ρ = 1.00, and the stage
> percentages. The "human extension" runs on HCP *functional connectivity*: it is
> a graph-robustness test, not evidence of human transfer. exp443's falsifier is
> tautological.
>
> **Ageing-cohort rounds 4–6** (negligible senescence needs state *and* noise
> repair; P7–P9 pass, P10 fails) are in `docs/PRIMARY_RESULTS_ROUND4–6.md`.
> They are statements about the model only.
>
> Draft preprint: [paper/preprint.md](paper/preprint.md), rewritten 2027-01-01.
> It covers the tissue model only; the ageing-cohort results were taken out of
> it (audit A31) and stay in `docs/PRIMARY_RESULTS_ROUND9.md`.
>
> Earlier status banners ("PROJECT COMPLETE", "101% PASSED") are retired.
> The roadmap is in [docs/ROADMAP.md](docs/ROADMAP.md).
> **Run:** `python3 -m tests.run_tests`.

**A computational research framework for bioelectric morphogenesis, aging-as-attractor-degradation, and inverse design of bioelectric interventions.**

## What's here
- `cultivation/`: the library. Coupled V/θ cell collectives, the aging cohort model, information measures, and the Reed–Solomon/GF(256) coding layer.
- `experiments/`: start from [experiments/INDEX.md](experiments/INDEX.md). The pre-registered primaries are exp448–exp460 and the corrections exp468–exp472. Everything below exp447 is the exploratory record.
- `docs/`:
  - [PRIMARIES*.md](docs/PRIMARIES.md): frozen hypotheses and gates.
  - [PRIMARY_RESULTS*.md](docs/PRIMARY_RESULTS.md): the results against those gates.
  - [CLAIMS_AUDIT.md](docs/CLAIMS_AUDIT.md): what stands and what was withdrawn.
  - [UNITS.md](docs/UNITS.md): units and scales.
  - [DATA_CONTACT.md](docs/DATA_CONTACT.md): wet-lab predictions W1–W5.
  - [ROADMAP.md](docs/ROADMAP.md): what's next.
- `paper/preprint.md`: draft preprint.
- [docs/STATUS.md](docs/STATUS.md): canonical current status (stands / withdrawn / narrowed + P1–P10 scoreboard).
- `human/`: human-FC ingestion layer (`human/substrate.py`) for the exp401+ human-graph runs.
- `data/`: tracked inputs — human Schaefer-400 functional-connectivity/parcellation `.npy`, PlanformDB `.edb` (PhysioNet data is gitignored/absent).
- `research/`: literature intake — data-mining notes and raw corpora, pre-experiment research material.
- `scripts/`: batch operations — fleet dispatch/merge matrices, W5 Node sweeps, figure batch.
- `scripts_dev/`: dev one-offs — probes/debug scripts, state JSONs and checkpoints, sweep artifacts (plus the load-bearing `verify_m26_bitexact.py`).
- `tools/`: `codegraph.py` (used by CI) + the `ai_scientist/` idea-generation toolkit.
- `helix-analysis/`: snapshot analysis of the sibling helix-codec repo + a live stress payload for CI.
- [docs/HISTORY.md](docs/HISTORY.md): the original night-by-night research log (historical, unaudited).
- [docs/FALSIFICATION.md](docs/FALSIFICATION.md): the falsification ledger (**historical and unaudited** — predates the 2026-11-16 audit; withdrawn claims may appear unannotated except where bracketed `[AUDIT …]` notes mark them. Check [docs/STATUS.md](docs/STATUS.md) / [docs/CLAIMS_AUDIT.md](docs/CLAIMS_AUDIT.md) before citing).

## Run
```bash
pip install -r requirements-lock.txt
python3 -m tests.run_tests
python3 -m experiments.exp468_p1r_published_equations   # any primary
```

## Rules
Confirmatory claims are pre-registered: gates are committed before the run and never edited afterwards. Everything else is exploratory. See docs/PRIMARIES.md.
