# Bioelectric Cultivation — Recent Literature Review (2023–2026)

**Scope/verification:** `websearch` was unavailable in this session; all citations below were verified live against PubMed E-utilities, Crossref, or arXiv APIs. DOIs are given only where retrieved for that exact work. Items marked ◆ are pre-2024 but directly load-bearing. 2026 items are indexed as in-press/future-dated — re-check before external citation.

Repo concepts referenced: **[A]** aging-as-attractor-degradation · **[E]** error-correcting bioelectric codes · **[I]** IIT metrics · **[D]** inverse-design of interventions · **[S]** sharded stress sweeps.

---

## A. Confirms / extends the framework

### Aging as attractor degradation

**1. Aging as a Loss of Goal-Directedness: An Evolutionary Simulation and Analysis Unifying Regeneration with Anatomical Rejuvenation** — Pio-Lopez, Hartl & Levin, *Adv Sci* 2025. DOI:10.1002/advs.202509872
Neuroevolved neural-cellular-automata (NCA) model of multiscale homeostatic morphogenesis. Aging emerges *after developmental goals are completed, even without noise or programmed degeneration*; misdifferentiation, reduced competency, communication failure, and genetic damage accelerate aging but are not its primary cause. Spatial information persists after organ loss and can be reactivated; rejuvenation works best when regenerative information is a *differential* pattern of affected cells plus neighbours.
→ **[A][S][D]** Closest existing implemention of this repo. Adopt its sweep axes (the four stressors above) verbatim, and its readouts: distance-to-target-morphology (goal-directedness), spatial entropy decomposed into *structural loss* vs *morphological noise*, active information storage, transfer entropy. Falsifiable prediction to import: rejuvenation pulses targeting only damaged cells underperform pulses targeting damaged+neighbour pattern.

**2. The Bioelectrics of Immortality and Mortality in Cold-Sensitive *Hydra oligactis*** — Kapsetaki, Pimkina, McMillen, Tayyebi, Erickson & Levin, *Bioelectricity* 2025;7(3):166–179. DOI:10.1089/bioe.2025.0002
First whole-body Vmem atlas (FluoVolt/VF2.1.Cl) in young/immort­al vs old/mortal hydra. Immortal animals are on average *more depolarised* with *less sharply defined* patterns and a sharper foot:central-body ratio; old mortal animals show sharper, more distinct patterns.
→ **[A][E]** Validation dataset for pattern-sharpness metrics. Critical lesson: the aging signal is *spatial pattern sharpness/ratio*, not mean depolarisation (see contradiction B2). Repo simulator should be required to reproduce the foot-pole atlas before any aging claim.

**3. Bioelectric characterization of senescing human keratinocytes** — Sediqi & Levin, *iScience* 2025. DOI:10.1016/j.isci.2025.113275
Senescence = depolarisation + increased inter-culture heterogeneity + reduced intra-culture variability + loss of spatial Vmem organisation. SASP activation is partial (IL-6 only, not IL-1α/IL-8); senescent cells respond poorly to the hyperpolarising drug pinacidil; hyperpolarisation attenuates, depolarisation exacerbates senescence phenotypes.
→ **[A][S]** Defines a senescence attractor operationally: *disorganised + perturbation-resistant*. Add a recovery assay to stress sweeps: pulse with hyperpolarising input, measure relaxation time/return fraction — attractor stability = resilience, not static Vmem. Predicts drug-resistance as a measurable aging readout.

**4. Transcriptional Profiling of Planarian Regeneration Habituating to Physiological Stressor…** — Kapsetaki, Landsberger & Levin, *bioRxiv* 2026 (preprint). DOI:10.64898/2026.07.28.741268
Title-verified only: planarian regeneration habituating to a physiological stressor, individual and collective dynamics. → **[A][S]** If confirmed, habituation is a second, learning-like attractor trajectory in the classic pattern-memory system; repo sweeps should include repeated-stressor (habituation) protocols, not only single perturbations. Treat as preprint until peer-reviewed.

### Bioelectric codes, pattern memory, information capacity

**5. ◆ Information integration during bioelectric regulation of morphogenesis of the embryonic frog brain** — Manicka, Pai & Levin, *iScience* 2023. DOI:10.1016/j.isci.2023.108398
Transcriptional/morphogenetic state is determined by *distributions* of voltage across cell sheets, not single-cell levels. A minimal dynamical model plus causal integration analysis revealed a higher-order integration mechanism with division of labour between bioelectric and genetic components; model predictions were tested and confirmed in *Xenopus* embryonic brain.
→ **[E][I]** The strongest existing bridge from "bioelectric code" to a computable integration metric: causal (interventional/time-lagged) integration from Vmem-pattern nodes to gene-expression modules — not observational Φ. Repo should replicate this bipartite analysis as its IIT-metric template.

**6. Nonlocal Decoding of Positional and Correlational Information during Development** — Zhang, Hoyos, Brückner & Tkačik, *Phys Rev Lett* 2026. DOI:10.1103/mbjk-v4ym
Bayes-optimal framework: precision of morphogen readout is fundamentally noise-limited; nonlocal (cell–cell) readout gains depend on morphogen spatial correlations and a "structural prior" encoding lattice geometry. Derives upper bounds on positional-information gain and gives algorithms and chemical reaction schemes approaching optimal inference.
→ **[E]** This is the rigorous replacement for the repo's ECC metaphor: compute mutual information between Vmem pattern and cell fate/position, and test it against this theoretical upper bound. Falsifiable: measured information exceeding the bound implies missing channels/model misspecification. Add "nonlocal information gain ΔI" as a first-class metric.

**7. ◆ Positional information, in bits** — Dubuis, Tkačik & Wieschaus, *PNAS* 2013. DOI:10.1073/pnas.1315642110
Seminal method paper quantifying positional information (bits) decodable from morphogen expression. → **[E]** Baseline estimator (with #6) for expressing bioelectric pattern capacity in bits, enabling channel-capacity claims that can be compared across systems.

**8. Multicellular adaptation to electrophysiological perturbations analyzed by deterministic and stochastic bioelectrical models** — Cervera, Levin & Mafe, *Sci Rep* 2024. DOI:10.1038/s41598-024-79087-7
Blocking a cation channel depolarises cells (toxic Ca²⁺ via voltage-gated Ca channels); simulated aggregates compensate by up-regulating a compensatory channel, resetting Vmem to a physiological window. Adaptation analysed in both deterministic and stochastic versions.
→ **[E][S]** Nature's concrete error-correction mechanism: channel redundancy + compensatory expression. Directly implementable as a repo sweep: block each channel in silico, predict the compensatory profile, measure failure rate (stochastic version) → basin size = quantitative "code distance" (perturbation needed to flip pattern memory).

**9. ◆ Stability and robustness properties of bioelectric networks: A computational approach** (2021, DOI:10.1063/5.0062442) and **A Computational Approach to Explaining Bioelectrically Induced Persistent, Stochastic Changes of Axial Polarity** (2022, DOI:10.1089/bioe.2021.0036) — Grodstein & Levin, *Biophys Rev* / *Bioelectricity*; with **Bistability of somatic pattern memories** — Pezzulo et al., *Phil Trans R Soc B* 2021, DOI:10.1098/rstb.2019.0765
Seminal load-bearing trio: bioelectric circuits are bistable pattern memories, robust to perturbations, yet stochastically switchable between states (explaining persistent polarity changes in planarian regeneration).
→ **[A][E]** Basin stability / mean-first-passage-time between pattern memories is the natural formal analogue of ECC minimum distance. Add these quantities to every stress sweep; a code claim without a switching-rate measurement is incomplete.

**10. Bioelectrical regionalization of multicellular aggregates by microRNAs** — Egea-Carro, Mafe, Levin & Cervera, *J Chem Phys* 2026. DOI:10.1063/5.0345058
Theory: miRNAs modulate ion-channel expression, producing regionalised Vmem patterns in aggregates; distributed genetic–bioelectric control establishes instructive maps for development/regeneration.
→ **[E][D]** New control lever for inverse design: miRNA nodes as inputs. Falsifiable prediction: specific miRNA perturbations should create/shift Vmem domains in aggregates; repo's intervention search should include miRNA-like (expression-level, slow) controls alongside acute channel blockers (fast).

**11. Lifetime imaging reveals long-distance non-neural bioelectric patterns on timescales from seconds to hours** — McMillen & Levin, *Dev Biol* 2026. DOI:10.1016/j.ydbio.2026.08.001
Quantitative fluorescent-lifetime imaging (FLIM) estimation of Vmem (Vmemoe) maps long-distance bioelectric patterns over seconds-to-hours, linked to cell/tissue outcomes; framed explicitly around "translating the bioelectric code."
→ **[E][S]** Calibration target: repo simulator outputs should be exported in lifetime/Vmemoe units at these timescales, and long-range pattern predictions (not just local Vmem) become testable against FLIM data.

### IIT / information architectures in non-neural tissue

**12. Identification of brain-like complex information architectures in embryonic tissue of *Xenopus laevis* organoids** — Varley, Pai, Grasso, Lunshof, Levin & Bongard, *Commun Integr Biol* 2025;18(1):2568307. DOI:10.1080/19420889.2025.2568307
Neuroscience-developed statistics of coordinated activity are also present in aneural embryonic *Xenopus* tissue (basal Xenobots). Authors explicitly offer three interpretations: independent origin, epiphenomenological byproduct of conserved dynamics, or direct support of adaptive behaviour.
→ **[I]** Use as the repo's null-model warning: brain-like statistics in tissue are *already published*, so novelty must come from predicting behaviour/manipulation outcomes, not from detecting such patterns. Every IIT metric in the repo needs surrogate/shuffled baselines and a behavioural readout.

**13. ◆ Integrated information theory (IIT) 4.0** — Albantakis, Barbosa, Findlay et al., *PLoS Comput Biol* 2023. DOI:10.1371/journal.pcbi.1011465
Formal statement of IIT 4.0 in physical terms. → **[I]** Defines the exact Φ the repo would need to approximate; exact Φ is intractable beyond tiny systems, so the repo must state its approximation and causal-grain choice explicitly (see B5). No "IIT 5.0" was found in PubMed/Crossref searches — do not cite one.

### Synthetic morphogenesis, inverse design

**14. Basal Xenobot transcriptomics reveals changes and novel control modality in cells freed from organismal instruction** — Pai, Pio-Lopez, Sperry et al., *Commun Biol* 2025. DOI:10.1038/s42003-025-08086-9
Basal (unengineered) Xenobots vs age-matched embryos: larger inter-individual gene variability, ≥537 non-epidermal transcripts uniquely up-regulated, shifts toward evolutionarily ancient transcripts (motility, multicellularity, stress/immune, metabolism, sound/mechanical sensing); acoustic responsiveness confirmed behaviourally. No genomic editing, transgenes, drugs, or sculpting.
→ **[D][A]** Validation dataset: repo morphospace states ("freed from organismal signals") should predict this transcriptomic shift; the 537-gene signature is a candidate readout node-set for Vmem-pattern decoding. Also narrows bioelectric-supremacy claims (B6).

**15. Motile Living Biobots Self-Construct from Adult Human Somatic Progenitor Seed Cells** — Gumuskaya, Srivastava, Cooper et al., *Adv Sci* 2024 (online 2023). DOI:10.1002/advs.202303575
Anthrobots: human lung progenitor cells self-construct into motile ciliated spheroids (30–500 µm, 5–50 µm/s); behaviour correlates significantly with morphology (polarised vs fully ciliated, spherical vs ellipsoidal); they traverse and rapidly repair scratches in human neural cell sheets. Novel structures emerge from controlling microenvironmental cues in bulk, without genetic editing or manual sculpting.
→ **[D]** Inverse-design existence proof at human-cell level: morphology↔behaviour mapping is learnable. Repo proposal: train the morphology→behaviour predictor on anthrobot morphospace, then test whether *in silico*-designed cue sequences (bulk microenvironment, not per-cell sculpting) hit novel behaviours.

**16. Neural cellular automata: Applications to biology and beyond classical AI** — Hartl, Levin & Pio-Lopez, *Phys Life Rev* 2026 (online 2025). DOI:10.1016/j.plrev.2025.11.010
Review: trainable/evolvable NCA update rules as a multiscale-competency architecture spanning evolution, development, regeneration, aging, morphogenesis, and robotic control; NCAs generalise to novel conditions and show perturbation robustness.
→ **[A][D][S]** Platform justification: NCA is currently the only modelling class demonstrated across all five repo concepts. Benchmark repo sweeps against published NCA regeneration/aging behaviours before claiming novelty.

**17. ◆ Morphoceuticals: Perspectives for discovery of drugs targeting anatomical control mechanisms in regenerative medicine** — Pio-Lopez & Levin, *Drug Discov Today* 2023. DOI:10.1016/j.drudis.2023.103585
Seminal roadmap: drugs that target anatomical-control (bioelectric/network) mechanisms rather than single molecular pathways. → **[D]** Screening-library design principle for the repo: score candidate interventions by induced pattern-memory change (basin occupancy), not by single-target binding.

**18. AI-driven control of bioelectric signalling for real-time topological reorganization of cells** — Hora de Carvalho, *arXiv:2503.13489* (2025, preprint, proposal)
Proposes a deep-reinforcement-learning closed-loop experiment to predict/control spatiotemporal Vmem dynamics (planaria/frog regeneration context). Abstract frames it as a *proposed experiment* — no validated results. → **[D]** Competing/complementary architecture to benchmark the repo's inverse-design reward function against; cite as preprint, never as evidence. Related review: Cadinu et al., *arXiv:2504.00872* (2025), bioelectrical interfaces beyond excitable cells in cancer/aging.

**19. Mind Everywhere: A Framework for Conceptualizing Goal-Directedness… Parts One & Two** — Levin, *Biol Philos* 2025. DOIs:10.1007/s13752-025-00523-6 / 10.1007/s13752-025-00524-5
Framework (not empirical) papers defining multiscale goal-directedness/competency. → **[A][I]** Use only as a definitions source for competency metrics; carries no evidential weight for any specific metric choice.

**20. Meeting Review: "National Cancer Institute Conference on Cancer Bioelectricity"** — Mathews, Erickson, Kuchling et al., *Bioelectricity* 2025. DOI:10.1089/bioe.2024.0049
Field-consensus summary (Sep 2024 NCI conference) of cancer-as-disordered-cell-collective-information. → **[E][A]** Venue/consensus reference for cancer claims; primary data must still come from #8/#9-style models plus experiment, not from this review.

---

## B. Contradicts / narrows the framework — must be addressed

**B1. Information does not simply "decrease" with aging.** Pio-Lopez et al. 2025 (#1) find active information storage and transfer entropy *increase* with aging, while spatial entropy distinguishes two different aging modes (structural loss vs noise accumulation). A scalar "attractor degradation = information loss" metric will fail. Aging readout must be multivariate (goal-distance + entropy decomposition + AIS/TE jointly).

**B2. Mean depolarisation points in opposite directions across systems.** Hydra immortal = more depolarised (#2); senescent keratinocytes = depolarised with senescence (#3). There is no universal "aging = depolarisation" law. Any repo aging metric based on mean Vmem is falsified by this pair; pattern sharpness, spatial organisation, and perturbation-resilience survive both datasets.

**B3. IIT's core tenet was challenged in its home domain (brain).** Cogitate Consortium et al., *Nature* 2025, DOI:10.1038/s41586-025-08888-1 — pre-registered adversarial test of IIT vs GNWT: results "substantially challenging key tenets of both"; for IIT, lack of sustained posterior-cortex synchronisation contradicts the claim that network connectivity specifies consciousness.
→ **[I]** Repo Φ-style metrics are at best exploratory descriptors. Require pre-registered divergent predictions and causal perturbation tests (as in Manicka #5), not observational Φ, before any competency/consciousness language is used.

**B4. Epigenetic-information aging is supportive but confounded.** ◆ Yang et al., *Cell* 2023, "Loss of epigenetic information as a cause of mammalian aging," DOI:10.1016/j.cell.2022.12.027 (ICE mice: induced double-strand breaks → epigenetic-clock acceleration and aging phenotypes; a 2024 correction entry is also indexed, DOI:10.1016/j.cell.2024.01.049 — check it before using as ground truth).
→ **[A]** DSB induction confounds "information loss" with DNA-damage signalling; epigenetic-clock acceleration ≠ proven causal aging-rate change. The repo should treat ICE as motivation, not validation, and must separate damage-signalling from information-erasure channels in its models. See also ◆ López-Otín et al., *Cell* 2023 (expanded hallmarks), DOI:10.1016/j.cell.2022.11.001, and Cipriano et al., *Nat Aging* 2024 (reprogramming strategies), DOI:10.1038/s43587-023-00539-2: reprogramming interventions carry identity-loss/teratoma-type trade-offs — add an identity-preservation penalty term to any rejuvenation optimisation.

**B5. Exact IIT is computationally out of reach for cell sheets, and grain choice is load-bearing.** IIT 4.0 (#13) plus Marshall, Findlay & Albantakis, "Intrinsic units: identifying a system's causal grain," *Neurosci Conscious* 2026, DOI:10.1093/nc/niag013 (title-verified). → **[I]** Repo must (i) name its Φ approximation, (ii) report sensitivity to spatial/temporal grain, and (iii) avoid implying exact IIT 4.0 computation at tissue scale.

**B6. Bioelectric signals are not the sole instructive channel.** Basal Xenobots change transcriptome and behaviour with *no* electrical manipulation (#14: morphology/life-history/context alone), and anthrobot behaviour emerges from bulk microenvironmental cues (#15). Mechanical, morphogen, and metabolic channels are live competing explanations. → **[E][D]** Every repo bioelectric-code claim needs a non-bioelectric control channel in the same simulation, or the code claim is untestable.

**B7. Observational "brain-like" statistics may be epiphenomenal.** Varley et al. themselves (#12) list epiphenomenology as a leading interpretation. → **[I][E]** Detection of integration/complexity in Vmem data is not evidence of function; only perturbation→outcome experiments (Manicka-style) license functional claims.

---

## C. Gaps found (negative results of this search)

- **No established "bioelectric error-correcting code" / channel-capacity literature exists** in PubMed/Crossref/arXiv: ECC searches return unrelated coding-theory papers. The repo's ECC framing is a novel analogy that must be *formalised* via #6 (Bayes-optimal bounds), #8 (compensatory redundancy), and #9 (bistable basin switching) — it currently has no direct literature support under that name.
- **No IIT 5.0** found; current formal statement is IIT 4.0 (#13).
- **No 2024–2026 peer-reviewed "computational discovery of ectopic-eye-inducing drugs" paper** was found in indexed databases searched. Closest verified anchors remain ◆ Pai et al. 2012 (Vmem controls embryonic eye patterning, *Development*, DOI:10.1242/dev.073759) and Morphoceuticals (#17). Do not cite a specific ectopic-eye ML paper without a retrieved DOI.

---

## Top 5 highest-leverage additions, ranked

1. **Adopt the Pio-Lopez 2025 NCA metric suite as the repo's aging readout** (#1): goal-directedness distance, spatial-entropy decomposition (structural loss vs noise), AIS/transfer entropy, and its four stressor axes for sharded sweeps. Highest leverage because it simultaneously fixes B1, gives [A][S] a validated simulation benchmark, and supplies the differential-pattern rejuvenation prediction for [D].
2. **Formalise error-correction via Zhang et al. 2026 bounds + Dubuis bits** (#6, #7): report every bioelectric pattern's information (bits) against the nonlocal-decoding upper bound, with lattice-geometry priors. Converts [E] from metaphor into a falsifiable quantity.
3. **Calibrate aging metrics on the Hydra atlas + keratinocyte senescence pair** (#2, #3): require pattern-sharpness and perturbation-recovery (pinacidil-response) metrics that fit *both* datasets despite opposite mean-Vmem directions. Directly resolves B2 and gives [A] empirical ground truth.
4. **Replace observational Φ with causal-integration + COGITATE guardrails** (#5, #12, B3/B5/B7): Manicka-style interventional Vmem→gene integration, surrogate nulls, pre-registered divergent predictions, and explicit grain-sensitivity reporting. Prevents the repo's [I] claims from being invalidated by the 2025 Nature result.
5. **Define code distance experimentally in silico: channel-block compensation sweeps** (#8, #9): for each channel, block it, measure compensatory-expression recovery and stochastic pattern-flip rate (mean first passage time). This unifies [E] (redundancy as error correction) with [A] (basin erosion) and is immediately sharded-sweep-friendly.
