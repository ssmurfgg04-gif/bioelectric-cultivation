# REPO_INDEX — bioelectric-cultivation (generated 2026-12-12)

Programmatic index extracted from each module's first docstring line (exp prefix stripped).
Result flag: ● = `results/<stem>.json` exists · ◐ = related/bare/shard result by name · — = no name-match (see REVIEW-organization.md, Finding 5). Inbound refs = other `.py` files containing the dotted path.

## Top-level map (1,109 tracked files)

| Dir | Files | Role |
|---|---|---|
| `cultivation/` | 36 | Core library (the only importable science layer, with human/) |
| `experiments/` | 374 | 367 numbered experiment scripts + INDEX.md + 5 helpers; the exploratory record |
| `results/` | 440 | 415 JSON + 23 PNG + 2 ZIP deposits (55 MB); declared gitignored but fully tracked |
| `research/` | 107 | Literature/data-mining notes & raw corpora (20 MB); pre-experiment intake |
| `docs/` | 36 | Status/audit/ledger docs incl. 845 KB FALSIFICATION.md + 4 figures |
| `scripts_dev/` | 53 | Dev one-offs: probes, state JSONs, .ckpt checkpoints, sweep_artifacts/ |
| `scripts/` | 10 | Batch-dispatch + fleet-merge + W5 Node sweeps (3 files hardcode /home/z/…) |
| `tests/` | 13 | Custom harness (tests/run_tests.py) + 11 test_*.py, 5 not wired into the harness |
| `helix-analysis/` | 12 | Snapshot analysis of the sibling helix-codec repo + 1 live stress payload |
| `tools/` | 7 | codegraph.py (CI-used) + ai_scientist/ idea-generation toolkit |
| `human/` | 2 | Human-FC ingestion layer for exp401+ (in pyproject packages; absent from README map) |
| `data/` | 3 | Tracked inputs: human Schaefer-400 .npy ×2, PlanformDB .edb |
| `paper/` | 1 | Draft preprint (preprint.md) |
| `.github/` | 7 | ci.yml (tests) + 5 manualdispatch/sweep/nightly workflows |

## Core library — cultivation/ (+ human/)

| Module | Purpose (docstring) | Lines | Inbound refs |
|---|---|---|---|
| `cultivation/__init__.py` | cultivation — computational framework for bioelectric morphogenesis research. | 4 | 342 |
| `cultivation/bioelectric/__init__.py` | — (no module docstring) | 19 | 268 |
| `cultivation/bioelectric/aging.py` | Aging as bioelectric control-system degradation, cohort-simulated. | 398 | 37 |
| `cultivation/bioelectric/collective.py` | Gap-junction-coupled bioelectric cell collective with homeostatic target memory. | 834 | 185 |
| `cultivation/bioelectric/fidelity.py` | Pattern-fidelity-dependent mortality — the Level-3 gate. | 739 | 27 |
| `cultivation/bioelectric/morpho_engineering.py` | Phase A — engineering NOVEL morphologies (body tempering / vessel rewriting). | 420 | 21 |
| `cultivation/bioelectric/morphospace.py` | Morphospace utilities: target patterns, polarity and head-identity metrics. | 56 | 46 |
| `cultivation/bioelectric/senescence_semantics.py` | D3 — the write semantics of cell death (the tower's last open joint). | 365 | 9 |
| `cultivation/bioelectric/sheet.py` | 2D bioelectric sheet — the graft/lateral representation (night-eight). | 400 | 19 |
| `cultivation/coding/__init__.py` | — (no module docstring) | 12 | 4 |
| `cultivation/coding/belief_prop.py` | Gaussian belief propagation on the gap-junction graph. | 51 | 1 |
| `cultivation/coding/bio_channel.py` | Bioelectric channel presets — the ageing analogue of helix-codec's | 39 | 2 |
| `cultivation/coding/cultivation_codec.py` | The cultivation codec: read -> denoise -> verify -> write -> repeat. | 162 | 2 |
| `cultivation/coding/gf256.py` | GF(2^8) arithmetic — the field over which our Reed-Solomon code runs. | 80 | 1 |
| `cultivation/coding/reed_solomon.py` | Systematic Reed-Solomon over GF(256) for spatial cell clusters. | 227 | 2 |
| `cultivation/cognitive/__init__.py` | — (no module docstring) | 1 | 5 |
| `cultivation/cognitive/lightcone.py` | Stage 4 (Nascent Soul) — the cognitive light cone. | 320 | 5 |
| `cultivation/compiler/__init__.py` | — (no module docstring) | 1 | 106 |
| `cultivation/compiler/anatomy.py` | Stage 3 (Golden Core) — the anatomical compiler. | 482 | 106 |
| `cultivation/information/__init__.py` | — (no module docstring) | 5 | 4 |
| `cultivation/information/mutual_info.py` | Mutual information between bioelectric state and morphological outcome. | 42 | 4 |
| `cultivation/information/phi.py` | Integrated information for linear-Gaussian systems. | 164 | 2 |
| `cultivation/inverse/__init__.py` | — (no module docstring) | 5 | 10 |
| `cultivation/inverse/cem.py` | Cross-entropy-method search: the inverse problem solver. | 102 | 7 |
| `cultivation/inverse/design.py` | Inverse design of intervention POLICIES — let the search find the protocol. | 210 | 5 |
| `cultivation/inverse/ga.py` | Real-coded genetic algorithm — the inverse-design BASELINE. | 121 | 1 |
| `cultivation/inverse/mlp.py` | Minimal numpy MLP with manual backprop (no torch — keeps the science layer | 77 | 0 |
| `cultivation/neural/__init__.py` | — (no module docstring) | 5 | 3 |
| `cultivation/neural/connectome.py` | C. elegans connectome loader — REAL data. | 133 | 1 |
| `cultivation/neural/ctrnn.py` | Continuous-time recurrent neural network (the neural-side bioelectric sheet). | 61 | 1 |
| `cultivation/neural/interface.py` | Phase B — the consciousness-body interface (qi circulation / autonomic | 320 | 2 |
| `cultivation/substrate/__init__.py` | — (no module docstring) | 1 | 132 |
| `cultivation/substrate/graph.py` | Stage 5 (Ascension) — substrate independence. | 195 | 132 |
| `cultivation/validation/__init__.py` | — (no module docstring) | 1 | 20 |
| `cultivation/validation/stats.py` | Statistics helpers for validation experiments (M17 sloppiness fixes). | 132 | 15 |
| `cultivation/validation/vmem_inference.py` | Wet-lab-free validation layer: infer membrane potential (Vmem) from | 244 | 3 |
| `human/substrate.py` | The human substrate ingestion layer (real HCP data, zero knobs). | 113 | 12 |

Notes: `cultivation/inverse/mlp.py` is re-exported by `inverse/__init__.py` but referenced by no other file. `cognitive/`, `compiler/`, `substrate/`, `validation/` have empty `__init__.py` (0 bytes) while `coding/`, `bioelectric/`, `inverse/`, `neural/`, `information/` re-export symbols.

## Experiment helpers (experiments/, non-exp*)

| Script | Purpose |
|---|---|
| `__init__.py` | — (no module docstring) |
| `aggregate.py` | Aggregate sharded sweep results into landscape figures + report. |
| `aggregate_fidelity.py` | Aggregate the 24 exp8-sweep shard artifacts into the gate-robustness map. |
| `planform_mining.py` | PlanformDB mining for per-experiment Stage 2 validation (night two). |
| `scaffold_chinese_targets.py` | SCAFFOLD — gates per research/chinese_targets_gates.md; assign exp |
| `viz.py` | Shared experiment utilities: deterministic output dirs, JSON dump, plot style. |

## Experiments (367 scripts; grouped by number block)

Missing in 1–460: 30 (continuation lives in scripts_dev/), 107 (result with no script), 164, and the unassigned block 308–400. Duplicate numbers: exp8 (fidelity + sweep), exp53 (53/53b/53c).

### exp1–33 — foundations, tower, Stage-2/PlanformDB & M26

| Script | Purpose | Result |
|---|---|---|
| `exp1_regeneration.py` | Planarian reprogramming and stable morphological memory. | ● |
| `exp2_cancer.py` | Cancer normalization by bioelectric state restoration. | ● |
| `exp3_gompertz.py` | Does Gompertz-form mortality EMERGE from bioelectric degradation? | ● |
| `exp4_species.py` | Cross-species lifespan consistency check. | ● |
| `exp5_information.py` | Information metrics: I(V;M) and integration Phi. | ● |
| `exp6_error_correction.py` | The cultivation codec: does error-corrected maintenance extend life? | ● |
| `exp7_stress.py` | Sharded stress sweep over the aging-parameter space. | — |
| `exp8_fidelity.py` | Pattern-fidelity mortality: does VERIFIED maintenance finally win? | — |
| `exp8_sweep.py` | SWEEP — the Level-3 gate robustness landscape, sharded for the runners. | — |
| `exp9_feasibility.py` | Feasibility audits for the cultivation-tier claims. | — |
| `exp10_inverse_design.py` | Inverse design: the CEM search discovers intervention policies. | ● |
| `exp11_novel_morphology.py` | Phase A: engineering novel morphologies (body tempering). | ● |
| `exp12_interface.py` | Phase B: the consciousness-body interface (qi circulation) — v2. | ● |
| `exp13_scaling.py` | Phase C: scaling laws and robustness of the open gate. | ● |
| `exp14_stack.py` | Phase D: the integrated stack, end-to-end on a HELD-OUT corpus. | ● |
| `exp15_falsification.py` | Phase E: falsification controls. | — |
| `exp16_d3_semantics.py` | THE WRITE SEMANTICS OF DEATH (D3, the tower's last open joint). | ● |
| `exp17_anchored_target.py` | D3b: the anchored target (novel-pattern maintenance). | ● |
| `exp18_psca_ingest.py` | THE PSCA INGEST: the first real-data test of the vmem_inference | ● |
| `exp19_anchored_cem.py` | CEM on the ANCHORED STACK: hold the target over a century. | ● |
| `exp20_prista4d_spatial.py` | PRISTA4D: the SPATIAL Vm time-course (V3's transient and V4's | ● |
| `exp21_planform_benchmark.py` | THE PLANFORM BENCHMARK: real recorded regeneration outcomes vs | ● |
| `exp22_tas_crossval.py` | TAS cross-validation: the memory co-metric on OUR ensemble. | ● |
| `exp23_multi_pattern.py` | multi-pattern allocation: competing bioelectric memories. | ● |
| `exp24_potentiation.py` | memory POTENTIATION: attacking the corruption side of the | ● |
| `exp25_cem_competition.py` | does the century-hold policy survive COMPETITION? | ● |
| `exp26_equilibrium.py` | EQUILIBRIUM ATTRIBUTION: what is the death-restoration balance | ● |
| `exp27_stage2_pilot.py` | STAGE 2 PILOT: first per-experiment SIMULATION validation against | ● |
| `exp28_cem_search_competition.py` | CEM SEARCH UNDER COMPETITION: search where the search found | — |
| `exp29_stage2_repair.py` | STAGE 2 REPAIR: the coupling-dependent regeneration mechanism. | ● |
| `exp31_stage2_widened.py` | STAGE 2 WIDENING (night two): ion_channel + morphogen classes, | ● |
| `exp32_m26_repairs.py` | NIGHT THREE: M26 repair candidates + S2W3b re-registration. | ● |
| `exp33_s2r3_timing.py` | S2R3a: drug-TIMING response (the dose axis PlanformDB actually has). | ● |

### exp34–96 — candidates, compiler v1–v5, night-6/8 research, gene layer

| Script | Purpose | Result |
|---|---|---|
| `exp34_m27_candidates.py` | M27 candidates: whole-fragment positional fit + repertoire clip | ● |
| `exp35_novel_predictions.py` | QUEST task 6: novel-prediction sweep over recorded-NO cells. | ● |
| `exp36_m28_phi_scan.py` | M28 DUAL-FIELD: phi positional-layer scan (night-four queue, | ● |
| `exp37_full_sweep.py` | FULL-CORPUS SWEEP (QUEST task 4 completed): every outcome-bearing | ● |
| `exp38_m30_spec_expression.py` | M30 STOCHASTIC SPEC EXPRESSION (night-five queue #1, L19). | ● |
| `exp39_levin_voltage.py` | DIRECT COMPARISON TO THE PUBLISHED VOLTAGE RECORD (Levin lab). | ● |
| `exp40_channel_dose_scan.py` | CHANNEL-SLICE DOSE SCAN + S2R3c literature closure (night-five | ● |
| `exp41_anatomical_compiler.py` | STAGE 3 (GOLDEN CORE): the anatomical compiler, first run. | ● |
| `exp42_cognitive_lightcone.py` | STAGE 4 (NASCENT SOUL): the cognitive light cone. | ● |
| `exp43_substrate_independence.py` | STAGE 5 (ASCENSION): substrate independence of the formalism. | ● |
| `exp44_night6_research.py` | exp44 (night-six, phase 0) — RESEARCH WAVE for the night-six queue. | ● |
| `exp45_m31_anchor_history.py` | M31 STORED-HISTORY ANCHOR (night-six queue #1, ledger L27). | ● |
| `exp46_m33_neural_channel.py` | M33 NON-JUNCTIONAL NEURAL/MUSCLE POLARITY CHANNEL | ● |
| `exp47_compiler_v1.py` | COMPILER v1: the hybrid latch+spec rule (R1''+R2'') and the | ● |
| `exp48_m32_threshold_fit.py` | M32 RECORD-CALIBRATED THRESHOLD FIT (night-six queue #4, | ● |
| `exp49_regen_lightcone.py` | REGEN-WINDOW LIGHT CONE (night-six queue #5, ledger L31; | ● |
| `exp50_m33_oos_m31a_structure.py` | NIGHT SEVEN, part 1: M33 out-of-sample corpus test + | ● |
| `exp51_m34_decomposition.py` | NIGHT SEVEN, part 2: M34 — the corpus residual DECOMPOSED | ● |
| `exp52_r5_calibration.py` | NIGHT SEVEN, part 3: R5 per-substrate calibration + the | ● |
| `exp53_night8_research.py` | exp53 (night-eight, phase 0) — RESEARCH WAVE, MULTI-SOURCE. | ● |
| `exp53b_verification.py` | targeted verification pass (night-eight research wave, part 2). | ● |
| `exp53c_final.py` | final verification pass (part 3): corrected EXT_ID syntax + | ● |
| `exp54_pulse_timing.py` | PULSE-TIMING CRITICAL WINDOW (night-eight queue #1; ledger L35). | ● |
| `exp55_sheet_graft.py` | GRAFT/LATERAL 2D REPRESENTATION (night-eight queue #3; ledger L36). | ● |
| `exp56_reader_perturbation.py` | THE READER PERTURBATION TEST (night-eight; ledger L37; | ● |
| `exp57_night8_closing.py` | NIGHT-EIGHT CLOSING BATCH (ledger L38): four registered items. | ● |
| `exp58_msheet_repair.py` | M-SHEET REPAIR: the corrected M-L intercalation front (night nine). | ● |
| `exp59_m35_arz_domain.py` | M35 ARZ DOMAIN READOUT (night nine queue #2; ledger L40). | ● |
| `exp60_gene_layer.py` | M37 GENE LAYER (night nine continuous batch; ledger L41). | ● |
| `exp61_compiler_v2.py` | COMPILER V2 (night nine continuous batch; ledger L42). | ● |
| `exp62_signal_range_dial.py` | STAGE 4: THE SIGNAL-RANGE DIAL (night nine continuous batch; | ● |
| `exp63_blueprint_transfer.py` | STAGE 5: BLUEPRINT TRANSFER (night nine continuous batch; | ● |
| `exp64_m37_candidates.py` | M37-A/M37-B: CLOSING THE GENE LAYER'S REGISTERED CANDIDATES | ● |
| `exp65_m38a_cotuning.py` | M38-A: DIAL-COMPILER CO-TUNING (night nine continuous batch; | ● |
| `exp66_corpus_semantics.py` | CORPUS SEMANTICS CORRECTION: the gj_block protocols decoded | ● |
| `exp67_compiler_v3_corpus.py` | COMPILER V3: THE CORPUS-COMPILATION LOOP (night nine | ● |
| `exp68_coherence_search.py` | THE COHERENCE-FORMALIZATION SEARCH (the star-search step 1; | ● |
| `exp69_m40_commitment_delay.py` | M40: COMMITMENT-RATE COUPLING (night nine continuous batch; | ● |
| `exp70_onset_corpus.py` | ONSET-AWARE CORPUS RE-PASS (night nine continuous batch; | ● |
| `exp71_minimality.py` | STAGE 3 MINIMALITY: THE FEWEST-INTERVENTION PROGRAM (night | ● |
| `exp72_cross_tissue_dial.py` | STAGE 4 CROSS-TISSUE DIAL (night nine continuous batch; | ● |
| `exp73_active_renormalization.py` | ACTIVE SUBSTRATE RENORMALIZATION (the star-search step 2; | ● |
| `exp74_renormalization_ladder.py` | THE RENORMALIZATION LADDER (the star-search step 3; continuous | ● |
| `exp75_drag_remodeling.py` | RUNG 4: DRAG-DRIVEN REMODELING (the star-search step 4; | ● |
| `exp76_slow_anchor.py` | RUNG 5: THE SLOW ANCHOR (the star-search step 5; continuous | ● |
| `exp77_conductance_remodeling.py` | RUNG 6: CONDUCTANCE REMODELING (the star-search step 6; | ● |
| `exp78_phase_diagram.py` | THE COHERENCE PHASE DIAGRAM (the star-search step 7; | ● |
| `exp79_two_channel_law.py` | THE TWO-CHANNEL LAW AND THE UNIVERSAL READER (the star-search | ● |
| `exp80_external_storage.py` | THE EXTERNAL STORAGE PROTOCOL (Stage-5 90% item; continuous | ● |
| `exp81_compiler_v4.py` | COMPILER V4: THE GENERATOR (Stage-3's 101% star; continuous | ● |
| `exp82_maintenance_map.py` | THE MAINTENANCE-DUTY MAP (Stage-4 full characterization; | ● |
| `exp83_gene_residual.py` | THE GENE-LAYER RESIDUAL CLOSURE (GL-G3/GL-G4; continuous | ● |
| `exp84_interaction_term.py` | THE TWO-CHANNEL INTERACTION TERM (the star's quantitative | ● |
| `exp85_plane_anchors.py` | M37-A' THE PER-PLANE COIN ANCHORS, PUT ON TRIAL (the gene | ● |
| `exp86_regen_read.py` | THE REGEN-READ UPGRADE (M33's non-junctional spec read on | ● |
| `exp87_compiler_v5.py` | COMPILER V5: THE READER CONNECTED (the graph-native | ● |
| `exp88_corpus_rewire.py` | THE CORPUS RE-WIRING (the Stage-2 residual closure attempt; | ● |
| `exp89_universal_compiler.py` | THE UNIVERSAL COMPILER (the substrate-conditioned | ● |
| `exp90_two_source_read.py` | THE TWO-SOURCE READ (the canon-source repair for the exp89 | ● |
| `exp91_dose_axis_wiring.py` | THE DOSE-AXIS REFUTATION + THE AMPLITUDE AXIS (ledger L73; | — |
| `exp92_fine_ladder_rowmap.py` | THE FINE LADDER + THE ROW-LEVEL DOSE MAPPING (ledger L74; | — |
| `exp93_refusal_price.py` | THE REFUSAL PRICE BATTERY (ledger L75; R5' characterized | — |
| `exp94_multizone_scale.py` | THE MULTI-ZONE REGEN SCALE-UP (ledger L76; the handoff's | — |
| `exp95_star_boundary.py` | THE STAR-BOUNDARY PRICING (ledger L77; exp94's named | — |
| `exp96_hub_anchor.py` | THE HUB ANCHOR (ledger L78; the exp75-77 slow-anchor | — |

### exp97–118 — price-map ladders & corpus mining

| Script | Purpose | Result |
|---|---|---|
| `exp97_coverage_repair.py` | THE COVERAGE REPAIR (ledger L79; the probe that REFUTES | ● |
| `exp98_star_price_ladder.py` | THE STAR'S TRUE PRICE LADDER (ledger L80; exp97's | ● |
| `exp99_degree_ladder.py` | THE DEGREE LADDER (ledger L81; exp98's registered map: | ● |
| `exp100_reader_price_map.py` | THE READER'S PRICE MAP (ledger L82; exp99's registered | ● |
| `exp101_zone_count_ladder.py` | THE ZONE-COUNT LADDER (ledger L83; exp100's registered | ● |
| `exp102_r5_price_oracle.py` | R5 RECALIBRATED: FROM BOOLEAN GATE TO PRICE ORACLE | ● |
| `exp103_resolution_ladder.py` | THE RESOLUTION LADDER, CONTINUED (ledger L85; exp102's | ● |
| `exp104_size_axis.py` | THE SIZE AXIS (ledger L86; exp103's registered probe: | ● |
| `exp105_torus_rising_price.py` | THE TORUS'S RISING PRICE (ledger L87; exp104's | ● |
| `exp106_drift_and_oracle_v2.py` | WALK-DURATION DRIFT + THE ORACLE'S SIZE NORMALIZATION | ● |
| `exp108_mean_field_decomposition.py` | THE MEAN-FIELD DECOMPOSITION (ledger L89's registration: | ● |
| `exp109_static_field_map.py` | THE STATIC FIELD MAP (ledger L90's registration: the | ● |
| `exp110_frozen_walk_probe.py` | THE FROZEN-WALK PROBE (ledger L91's registration: | ● |
| `exp111_protocol_calibration.py` | THE PROTOCOL CALIBRATION (ledger L92's arc closed into a | ● |
| `exp112_walk_speed_ladder.py` | THE WALK-SPEED LADDER (ledger L92's registration: the | ● |
| `exp113_repriced_map.py` | THE RE-PRICED MAP (ledger L93's registration: exp112 | ● |
| `exp114_corrected_oracle.py` | THE CORRECTED ORACLE REPLICA (ledger L94's registration: | ● |
| `exp115_middle_pricer.py` | WHAT PRICES THE MIDDLE (ledger L95's registration: the | ● |
| `exp116_mu_phase_localization.py` | THE MU-PHASE LOCALIZATION (ledger L96's registration: | ● |
| `exp117_price_map_v2.py` | THE PRICE MAP V2 RE-ISSUE (ledger L97's registration: | — |
| `exp118_corpus_full_mine.py` | THE PLANFORMDB FULL-CORPUS MINE (Stage-2 corpus integration; | ◐ related |

### exp119–200 — readers, corpus repass, deposits

| Script | Purpose | Result |
|---|---|---|
| `exp119_memory_spectrum.py` | THE MEMORY CO-METRIC SPECTRUM TEST (ledger L99's | ● |
| `exp120_kernel_shape.py` | THE WRITE-SUCCESS KERNEL SHAPE TEST (ledger L100's | ● |
| `exp121_closure_edge.py` | THE CLOSURE EDGE (ledger L101's registration: exp120 | ● |
| `exp122_settle_rescue.py` | THE SETTLE-RESCUE TEST (ledger L102's registration: | ● |
| `exp123_channel_split.py` | THE CHANNEL SPLIT (ledger L103's registration: exp122 | ● |
| `exp124_deadline_curve.py` | THE DEADLINE CURVE D(gamma) (ledger L103-L104's arc: | ● |
| `exp125_u_shape_generalization.py` | THE U-SHAPE GENERALIZATION + THE ANALYTIC DEADLINE TEST | ● |
| `exp126_plateau_coin.py` | THE PLATEAU SPLIT (CG-P3; ledger L106's registration from | ● |
| `exp127_onset_oracle.py` | THE ORACLE-ONSET ORDER TEST (CG-P4; ledger L107's | ● |
| `exp128_anterior_read_knockout.py` | THE ANTERIOR-READ KNOCKOUT (H-P2; ledger L111's | ● |
| `exp129_chinese_targets.py` | THE CHINESE TARGETS GATES (finalized from | ● |
| `exp130_octanol_kernel_fit.py` | THE OCTANOL KERNEL FIT (Task 5-g / T1 of the Levin-series | ● |
| `exp131_ion_plane_ordering.py` | THE ION-ARM PLANE ORDERING (Task 5-g / T2 of the Levin-series | ● |
| `exp132_dirichlet_deadline.py` | THE DIRICHLET DEADLINE (ledger L112's registration: the | ● |
| `exp133_wound_domain_readout.py` | THE WOUND-DOMAIN READOUT TEST (the M35 inherited gate; ledger | ● |
| `exp134_theta_exposure_deadline.py` | THE THETA-EXPOSURE DEADLINE (ledger L113.s registration: the | ● |
| `exp135_walk_chain.py` | THE WALK-CHAIN ACCUMULATION (ledger L114's registered | ● |
| `exp136_generator_v6.py` | GENERATOR V6: NOVEL-ANATOMY INVENTION (the 101% Stage-3 | ● |
| `exp137_universal_reader.py` | THE UNIVERSAL READER: OUT-OF-DOMAIN MEDIA (the 101% target | ● |
| `exp138_corpus_repass.py` | THE CORPUS RE-PASS WITH THE CURRENT STACK (workstream E; | ● |
| `exp139_levin_voltage.py` | LEVIN T5: VOLTAGE-SERIES CROSS-VALIDATION (Workstream A; the | ● |
| `exp140_state_space.py` | THE STATE-SPACE DEADLINE (joint-threshold reduction; ledger | ● |
| `exp141_generator_wide.py` | GENERATOR V6, WIDENED DOMAIN (the L119-registered repair | ● |
| `exp142_sign_read.py` | THE SIGN-CARRYING READ (the L115-registered SEMANTICS-CARRYING | ● |
| `exp143_late_state.py` | THE LATE-CONTROL STATE (collapsed-state repair; ledger L120's | ● |
| `exp144_audit_operating_points.py` | THE AUDIT AT OFF-POLE OPERATING POINTS (workstream J; the | ● |
| `exp145_phase_read.py` | THE PHASE-NATIVE READ (the reactive sin(phi) channel). | ● |
| `exp146_splice_bar.py` | THE SPLICE BAR (family-internal re-derivation; workstream L; | ● |
| `exp147_noise_state.py` | THE NOISE-CARRYING STATE (stochastic chain deadline; L123's | ● |
| `exp148_temporal_read.py` | THE TEMPORAL READ (the flip-clock channel). | ● |
| `exp149_mirror_audit.py` | THE MIRROR AUDIT (harness-implementation re-read, workstream O). | ● |
| `exp150_generator_complete.py` | THE GENERATOR COMPLETION (diversity corpus + emission | ● |
| `exp151_self_expansion.py` | THE SELF-EXPANSION PROTOCOL (the cone reads its own frontier). | ● |
| `exp152_temporal_frontier.py` | THE TEMPORAL FRONTIER (self-expansion on flip-clock media). | ● |
| `exp153_decode_anatomy.py` | THE DECODE-ANATOMY FAMILY SCAN (workstream U; the L130 | ● |
| `exp154_law_formal.py` | THE DEADLINE LAW, FORMALIZED (repaired-base re-quotes; | ● |
| `exp155_junction_flip.py` | THE JUNCTION-FLIP FRONTIER DISCIPLINE (repair of the L134 | ● |
| `exp156_write_path.py` | THE WRITE-PATH DISSECTION (workstream B; the L132 registered | ● |
| `exp157_ghk_immune.py` | THE GHK IMMUNE-WEIGHT RECALIBRATION (Workstream A; registered | ● |
| `exp158_octanol_plane.py` | THE OCTANOL-DH PLANE SERIES, RE-TESTED ON ITS DEPOSITED ARM | ● |
| `exp159_hyperedge_walk.py` | exp159 THE HYPEREDGE-NATIVE WALK (Task C1S). | ● |
| `exp160_any_medium.py` | THE UNIVERSAL READER AT ANY MEDIUM (Stage 5 path 1, the | ● |
| `exp161_universal_substrate.py` | THE UNIVERSAL SUBSTRATE TEST (Stage 5 path 2; the ~5% | ● |
| `exp162_zero_substrate.py` | THE ZERO-SUBSTRATE PROBE (the blocked path, one new mechanism; | ● |
| `exp163_grouping_contrast.py` | - THE GROUPING CONTRAST (err-level hyperedge semantics). | ● |
| `exp165_generator_cf1.py` | THE GENERATOR AT CF-1 (C3 re-run at the repaired floor). | ● |
| `exp166_leading_edge.py` | THE LEADING EDGE: hyper x oriented x temporal corner pricing. | ● |
| `exp167_rt_adopted.py` | R_T ADOPTED (the temporal read at T > 1 media). | ● |
| `exp168_cf1_production.py` | CF-1 TO PRODUCTION (core patch + fresh-search end-to-end). | ● |
| `exp169_rt_scoping.py` | R_T SCOPED (the per-media diagnostic exp167 registered). | ● |
| `exp170_rt_x_rh_corner011.py` | R_T x R_H CROSS-CHECK ON THE 011 CELL (L145's follow-up). | ● |
| `exp171_m33_widened_regime.py` | M33'S NEW [-60, -35) REGIME (first exercise + audit). | ● |
| `exp172_deep_band_sweep.py` | DEEP-BAND INVENTION SWEEP (the widened repertoire's frontier). | ● |
| `exp173_pooled_grouping.py` | THE POOLED GROUPING STATISTIC (L144's registered repair (b)). | ● |
| `exp174_replication_cohort.py` | THE REPLICATION COHORT (the ensemble's second 12). | ● |
| `exp175_m33_split.py` | THE M33 SPLIT (one constant, one gate branch, to production). | ● |
| `exp176_deep_band_search.py` | DEEP-BAND GENERATOR SEARCH (the search sent to the band). | ● |
| `exp177_grid_residual.py` | THE GRID RESIDUAL DECOMPOSITION (what R_T cannot reach). | ● |
| `exp178_scoped_production.py` | THE SCOPED READ TO PRODUCTION (the adoption, closed). | ● |
| `exp179_target_aware_delivery.py` | TARGET-AWARE DELIVERY (the clause exp176 registered). | ● |
| `exp180_scale_anatomy.py` | THE SCALE ANATOMY (the n=400 residual, mechanism first). | ● |
| `exp181_adversarial_reader.py` | UNIVERSAL READER: ADVERSARIAL MEDIA (path 1's closer). | ● |
| `exp182_substrate_100.py` | UNIVERSAL SUBSTRATE: 100 MORE TARGETS (path 2's scale-up). | ● |
| `exp183_k_controlled_cohort.py` | THE K-CONTROLLED COHORT (is the ensemble's sign a density | ● |
| `exp184_deep_library.py` | THE DEEP-PROGRAM LIBRARY COHORT (the library sent to the band). | ● |
| `exp185_n_scaling.py` | THE N-SCALING LADDER (the read's size law). | ● |
| `exp186_pole_feature_price.py` | THE POLE-FEATURE PRICE (does any substrate WANT the deep | ● |
| `exp187_corpus_at_sstar.py` | THE CORPUS AT S* (the substrate vs the mined planform | ● |
| `exp188_density_conditioned.py` | THE DENSITY-CONDITIONED ENSEMBLE (the grouping read's | ● |
| `exp189_funnel_exclusion_anatomy.py` | THE FUNNEL EXCLUSION ANATOMY (which stage kills the deep | ● |
| `exp190_scaling_mechanism.py` | THE SCALING LAW'S MECHANISM (boundary vs interior). | ● |
| `exp191_pole_envelope.py` | THE DEEP POLE READOUT'S OPERATING ENVELOPE (blockade | ● |
| `exp192_corpus_decode_export.py` | THE CORPUS DECODE EXPORT (the empirical bank built, then | ● |
| `exp193_conditioned_ensemble_production.py` | THE CONDITIONED ENSEMBLE TO PRODUCTION (the adoption). | ● |
| `exp194_diverse_deep_cohort.py` | THE DIVERSE DEEP COHORT (novelty-proof deep members). | ● |
| `exp195_zone_count_axis.py` | THE SCALING LAW'S SECOND AXIS (zone-count dose-response). | ● |
| `exp196_armed_core_prices.py` | THE ARMED-CORE GENERATOR PRICES (the feature's value in | ● |
| `exp197_corpus_upstream_specs.py` | THE UPSTREAM SPECS EXPORT (the corpus leg's last resort). | ● |
| `exp198_adversarial_reader_n400.py` | THE UNIVERSAL READER AT SCALE (adversarial media x the | ● |
| `exp199_ro_n400_tail.py` | R_O AT n=400 ON THE C6 TAIL (the reader's residual map). | ● |
| `exp200_canon_boundary_grouping.py` | THE CANON-BOUNDARY RESIDUAL PRICED BY THE PRODUCTION | ● |

### exp201–260 — W5/wetlab, deep carriage, sharded fleets (exp241/242)

| Script | Purpose | Result |
|---|---|---|
| `exp201_rt_aperiodic_scoping.py` | R_T APERIODIC SCOPING (L147's registered next). | ● |
| `exp202_cross_organism_carriage.py` | CROSS-ORGANISM CARRIAGE (Stage 4's cross-organism edge). | ● |
| `exp203_wetlab_scaffold.py` | THE WETLAB COMPANION DEPOSIT SCAFFOLD (L170's registered | ● |
| `exp204_rh_rt_n400_tail.py` | R_H AND R_T AT n=400 ON THE C6 TAIL (L174's registered next). | ● |
| `exp205_plane_resolved_repair.py` | THE PLANE-RESOLVED REPAIR AT THE CANON-BOUNDARY RING | ● |
| `exp206_w5_dose_pass.py` | THE W5 DOSE-IDENTITY LITERATURE PASS (L176's registered | ● |
| `exp207_multifamily_deep_cohort.py` | THE MULTI-FAMILY DEEP COHORT (L179's registered next). | ● |
| `exp208_c6_tail_ablation.py` | THE C6 TAIL ABLATION (L177's registered next). | ● |
| `exp209_deep_carriage_hosts.py` | THE DEEP-BAND CARRIAGE ACROSS THE 12 HOSTS (L181's | ● |
| `exp210_boundary_aware_frontier.py` | THE COMPOSED BOUNDARY-AWARE FRONTIER RULE (L178's | ● |
| `exp211_w5_second_pass.py` | THE W5 SECOND PASS (L182's registered next). | ● |
| `exp212_jda_census_sweep.py` | THE JD-A CENSUS SWEEP (L183's registered next). | ● |
| `exp213_boundary_arm_n400.py` | THE BOUNDARY ARM AT n=400 (L185's registered next). | ● |
| `exp214_union_carriage.py` | THE 110-TARGET UNION CARRIAGE (L186's registered next). | ● |
| `exp215_w5_figure_pass.py` | THE W5 FIGURE-PASS (L184's registered next). | ● |
| `exp216_context_shell_arm.py` | THE CONTEXT-SHELL ARM AT n=400 (L189's registered next). | ● |
| `exp217_not_in_literature_census.py` | THE NOT-IN-LITERATURE CENSUS (L191's registered next). | ● |
| `exp218_autocatalytic_axis.py` | THE AUTOCATALYTIC AXIS (L190's registered next). | ● |
| `exp219_f1_composition_armed.py` | THE F1 COMPOSITION ARMED (L187's registered next). | ● |
| `exp220_spread_cohort_selection.py` | THE SPREAD-COHORT SELECTION ORDER (L188's registered next). | ● |
| `exp221_write_path_boundary_arm.py` | THE WRITE-PATH BOUNDARY ARM AT n=400 (L194's registered | ● |
| `exp222_counterfactual_funnel.py` | THE COUNTERFACTUAL FUNNEL (L196's registered next). | ● |
| `exp223_self_fed_walk.py` | THE SELF-FED WALK (L195's registered next). | ● |
| `exp224_series_final_form.py` | THE LEVIN VOLTAGE SERIES FINAL-FORM DEPOSIT (L193's | ● |
| `exp225_structured_media_reader.py` | THE STRUCTURED-MEDIA ADVERSARIAL READER (L189/L194's | ● |
| `exp226_boundary_dynamics_test.py` | THE BOUNDARY RESIDUAL'S DYNAMICS TEST (L198's registered | ● |
| `exp227_reader_n1000.py` | THE READER AT n=1000 (L199's registered next). | ● |
| `exp228_window_implied_walk.py` | THE WINDOW-IMPLIED SELF-FED WALK (L200's registered next). | ● |
| `exp229_curvature_test.py` | THE CURVATURE TEST (L202's registered next). | ● |
| `exp230_reader_size_cost_curve.py` | THE READER SIZE-COST CURVE (L204's registered next). | ● |
| `exp231_chinese_targets_deposit.py` | THE CHINESE-TARGETS GATES DEPOSIT (L201's registered | ● |
| `exp232_sephirotic_channels.py` | THE SEPHIROTIC 8-CHANNEL TEST (the user's OVERRIDE directive, | ● |
| `exp233_field_third_channel.py` | THE FIELD-MEDIATED THIRD CHANNEL (Manicka & Levin 2025; the | ● |
| `exp234_theta_offset_gauge.py` | THE THETA-OFFSET GAUGE TEST (exp232's registered next (b); | ● |
| `exp235_vmem_transcription.py` | THE VMEM->TRANSCRIPTION GROUNDING (Cervera, Levin & Mafe 2026, | ● |
| `exp236_microrna_regionalization.py` | THE microRNA THIRD REGIONALIZATION (Egea-Carro 2026, J. Chem. | ● |
| `exp237_nca_clone_bound.py` | THE NCA CLONE BOUND (Hansali 2025, IEEE TMBMC — the direct | ● |
| `exp238_ingressing_minds.py` | THE INGRESSING MINDS TEST (the Section 6 item; "Ingressing | ● |
| `exp239_coupling_plasticity.py` | THE COUPLING-PLASTICITY FAILURE MODE (the Section 6 item; | ● |
| `exp240_autocatalytic_reread.py` | THE AUTOCATALYTIC RE-READ FIX (the Section 6 item; exp218's | ● |
| `exp241_cross_organism_scale.py` | CROSS-ORGANISM AT SCALE (the Section 6 item; the Stage 4 | — |
| `exp242_reader_n5000.py` | THE READER AT n=5000+ (the Section 6 item; the Stage 5 | ◐ related |
| `exp243_structured_adversarial.py` | STRUCTURED ADVERSARIAL MEDIA (the Section 6 item; the Stage 5 | ● |
| `exp244_zero_substrate_7th.py` | THE ZERO-SUBSTRATE 7TH FORMALIZATION (the Section 6 item; | ● |
| `exp245_boundary_gauge.py` | THE BOUNDARY RESIDUAL'S GAUGE-AWARE RE-DECOMPOSITION (the | ● |
| `exp246_quadrature_reread.py` | THE QUADRATURE THREE-CHANNEL RE-READ (exp233's registered | ● |
| `exp247_slaving_correction.py` | THE THETA-TERM'S SLAVING CORRECTION (exp246's registered | ● |
| `exp248_conflict_grid.py` | THE CONFLICT-GRID PASS (exp238's registered next; the M3 | ● |
| `exp249_gene_range_repair.py` | THE GENE-RANGE REPAIR RE-READ (exp235's registered next; | ● |
| `exp250_interference_anatomy.py` | THE M33/miRNA INTERFERENCE ANATOMY (exp236's registered | ● |
| `exp251_population_theta_term.py` | THE THETA-TERM'S AGGREGATION FORM (exp247's registered | ◐ bare/shard |
| `exp252_deep_band_cost.py` | THE DEEP-BAND SUBSTITUTION'S COST (exp243's registered | ◐ bare/shard |
| `exp253_deg_weighted_aggregation.py` | THE DEG-WEIGHTED AGGREGATION (exp251's registered next; the | ◐ bare/shard |
| `exp254_pair_junction_geometry.py` | THE PAIR-JUNCTION GEOMETRY UNDER SUBSTITUTION (exp252's | ◐ bare/shard |
| `exp255_pair_count_regression.py` | THE PAIR-COUNT COST REGRESSION (exp254's registered next; | ◐ bare/shard |
| `exp256_row_pair_regression.py` | THE ROW-LEVEL PAIR REGRESSION (exp255's registered next, L233; | ● |
| `exp257_native_8channel_schema.py` | THE NATIVE MULTI-CHANNEL WRITE-PATH SCHEMA (THE | ● |
| `exp258_interior_context_coupling.py` | INTERIOR-CONTEXT BOUNDARY WRITE COUPLING (batch 22 item 3; | ● |
| `exp259_pair_geometry_compensation.py` | PAIR-CELL GEOMETRY COMPENSATION (batch 22 item 4; the SECOND | ● |
| `exp260_pair_structure_lever.py` | THE PAIR-STRUCTURE LEVER (batch 23 item 1; exp259's | ● |

### exp261–307 — premium/history/transport faces

| Script | Purpose | Result |
|---|---|---|
| `exp261_ca2_activation_betse.py` | THE CA2 CHANNEL ACTIVATION, BETSE-GROUNDED (batch 23 | ● |
| `exp262_variance_components.py` | THE RESIDUAL VARIANCE COMPONENTS (batch 24 item 1; L239's | ● |
| `exp263_sht_activation.py` | THE SHT CHANNEL ACTIVATION (batch 24 item 2; L239's | ● |
| `exp264_apop_activation.py` | THE APOP CHANNEL ACTIVATION (batch 24 item 3; L239's | ● |
| `exp265_target_geometry.py` | THE TARGET-GEOMETRY REGRESSION (batch 25 item 1; L242's | ● |
| `exp266_law_structural_term.py` | THE LAW'S STRUCTURAL TERM (batch 25 item 2; L242's | ● |
| `exp267_read_stage_attribution.py` | THE READ-STAGE ATTRIBUTION (batch 26; L244's registered | ● |
| `exp268_joint_hold.py` | THE JOINT HOLD (batch 26 item 2; L245's registered next — | ● |
| `exp269_response_surface.py` | THE RESPONSE-SURFACE SAMPLE (batch 27; L246's registered | ● |
| `exp270_structural_dose.py` | THE STRUCTURAL DOSE (batch 28; L247's registered next — | ● |
| `exp271_one_zone_premium.py` | THE ONE-ZONE PREMIUM (batch 29; L248's registered next — | ● |
| `exp272_host_premium_structure.py` | THE HOST PREMIUM STRUCTURE (batch 30; L249's registered | ● |
| `exp273_outlier_hosts.py` | THE OUTLIER HOSTS (batch 31; L250's registered next (a) — | ● |
| `exp274_premium_mechanism.py` | THE PREMIUM MECHANISM (batch 32; L251's registered next | ● |
| `exp275_audit_direction.py` | THE AUDIT'S DIRECTION (batch 33; L252's registered next | ● |
| `exp276_audit_own_face.py` | THE AUDIT'S OWN FACE (batch 34; batch-33's derived next | ● |
| `exp277_deep_band_break_face.py` | THE DEEP-BAND BREAK FACE (batch 35; batch-34's derived next | ● |
| `exp278_amplification_factor.py` | THE AMPLIFICATION FACTOR (batch 36; batch-35's derived item, | ● |
| `exp279_audit_error_origin.py` | THE AUDIT ERROR'S ORIGIN (batch 37; batch-36's derived next | ● |
| `exp280_chain_head.py` | THE CHAIN'S HEAD: THE DEEP-BAND READ vs THE HOSTS' OWN | ● |
| `exp281_antialigned_face.py` | THE ANTI-ALIGNED FACE TESTED AT THE SIGNED BAR: THE | ● |
| `exp282_trajectory_structure.py` | THE TRAJECTORY INSTRUMENT: THE DEEP-BAND READ'S OWN WALK | ● |
| `exp283_early_commit_face.py` | THE EARLY-COMMIT FACE: exp282's AUDIT-ONLY LEAD PROMOTED TO | ● |
| `exp284_endpoint_composition.py` | THE ENDPOINT COMPOSITION: THE END-RMS CARRIER DECOMPOSED BY | ● |
| `exp285_pure_ring_grain.py` | THE PURE RING GRAIN: THE END-RMS CARRIER'S MASS IN THE RING | ● |
| `exp286_endpoint_dose.py` | THE ENDPOINT'S DOSE: THE END-RMS CARRIER'S OWN PARAMETER, | ● |
| `exp287_fixed_point_identity.py` | THE FIXED POINT'S IDENTITY: IS THE WALK'S ERROR THE EXECUTED | ● |
| `exp288_spec_layer_face.py` | THE SPEC LAYER'S FACE: WHAT MAKES THE COMPILER'S SPEC-LAYER | ● |
| `exp289_history_register.py` | THE HISTORY-REGISTER PORT: GIVING THE DORMANT CHANNELS A | ● |
| `exp290_stress_timing.py` | THE STRESS-TIMING SPLIT: WRITE-TIME VS READ-TIME IONIC | ● |
| `exp291_sephirotic_p1.py` | THE P1 SEPHIROTIC TEST: THE RECORD'S OWN ARITHMETIC | ● |
| `exp292_history_dose_source.py` | THE HISTORY DOSE AND SOURCE: WHERE THE CARRIER BREAKS, AND | ● |
| `exp293_history_stress.py` | THE HISTORY x STRESS INTERACTION: DOES THE REGISTER | ● |
| `exp294_premium_under_history.py` | THE PREMIUM UNDER THE HISTORY CARRIER: DOES THE SPEC-LAYER | ● |
| `exp295_dose_curve_leak_repair.py` | THE DOSE CURVE REFINED AND THE NBOR LEAK REPAIR (batch 48; | ● |
| `exp296_channel_sweep.py` | THE CROSS-CHANNEL HISTORY SWEEP: DOES THE CARRIER | ● |
| `exp297_site_dose_ladders.py` | THE CARRIER'S DOSE-RESPONSE ON THE NEW SITES: DO THE THREE | ● |
| `exp298_combined_site_carrier.py` | THE COMBINED-SITE CARRIER: WHAT DOES THE UNION OF THE | ● |
| `exp299_subsaturation_faces.py` | THE CARRIER AT THE SUB-SATURATION FACES: DO THE TWO FORMS | ● |
| `exp300_composed_optimum.py` | THE COMPOSED OPTIMUM: WHERE IS THE UNION'S DOSE PEAK? | ● |
| `exp301_write_side_face.py` | THE CARRIER'S WRITE-SIDE FACE: DOES THE COMPOSED CARRIER | ● |
| `exp302_composed_stress_face.py` | THE COMPOSED STRESS FACE: IS THE ~29x PROTECTION | ● |
| `exp303_zero_substrate_8th.py` | THE ZERO-SUBSTRATE 8TH FORMALIZATION: THE TRANSPORT FORM | ● |
| `exp304_transport_rescoped.py` | THE TRANSPORT FACE RE-SCOPED: THE DEGENERACY REPAIR + THE | ● |
| `exp305_ca2_unblock.py` | THE LAST DORMANT CHANNEL: CAN THE REGISTER UNBLOCK ca2? | ● |
| `exp306_premium_under_union.py` | THE PREMIUM UNDER THE COMPOSED CARRIER: DOES THE UNION'S | ● |
| `exp307_zone_indexed_transport.py` | THE ZONE-INDEXED TRANSPORT FORM: THE 9TH FORMALIZATION OF | ● |

### exp401–446 — human extension & instrument diagnostics

| Script | Purpose | Result |
|---|---|---|
| `exp401_human_substrate.py` | THE HUMAN SUBSTRATE INGESTION (batch HU-1; the first | ● |
| `exp402_fidelity_eeg.py` | THE FIDELITY–EEG STABILITY MAPPING (batch HU-2; ledger | ● |
| `exp403_history_preconditioning.py` | THE HISTORY REGISTER ON THE HUMAN SUBSTRATE ↔ THE | ● |
| `exp404_composition_combined.py` | THE COMPOSED CARRIER ↔ THE COMBINED-INTERVENTION | ● |
| `exp405_twochannel_autonomic.py` | THE TWO-CHANNEL LAW ↔ THE AUTONOMIC SUBSTRATE (batch HU-5; | ● |
| `exp406_deadline_dosetiming.py` | THE DEADLINE LAW ↔ THE DOSE-TIMING LITERATURE (batch HU-6; | ● |
| `exp407_invisibility_mechanism.py` | THE STRESS-INVISIBILITY MECHANISM: WHY IS THE COMPOSED | ● |
| `exp408_refinement_loop.py` | THE REFINEMENT LOOP: DOES THE REGISTER'S MEMORY KEEP THE | ● |
| `exp409_zone_phase_door.py` | THE ZONE-PHASE ADDRESSING DOOR: THE 10TH FORMALIZATION OF | ● |
| `exp410_register_decomposition.py` | THE REGISTER'S MEMORY CONTENT: WHAT ACCUMULATES? (batch | ● |
| `exp411_invisibility_dissolution.py` | THE DISSOLUTION SHAPE AND THE MEMORY-DISCIPLINE FACE | ● |
| `exp412_invisibility_human.py` | THE STRESS-INVISIBILITY ON THE HUMAN CONNECTOME (batch | ● |
| `exp413_indexation_identity.py` | THE PATTERN IN THE WIRING: IDENTITY UNDER VALUE VS WIRING | ● |
| `exp414_wiring_from_history.py` | WIRING RECOVERABLE FROM THE COMMIT STREAM ALONE (batch | ● |
| `exp415_mae_decomposition.py` | THE MAE 0.290 RESIDUAL: DATA-SIDE OR MODEL-SIDE? (batch | ● |
| `exp416_generator_wetlab_path.py` | THE GENERATOR'S WET-LAB PATH: WHICH NOVEL ANATOMY IS | ● |
| `exp417_zone_phase_door2.py` | THE ZONE-PHASE DOOR, DISCRIMINATING ATTEMPT: THE 10TH | ● |
| `exp418_minimal_substrate.py` | THE MINIMAL SUBSTRATE: THE SMALLEST COHERENT CARRIER | ● |
| `exp419_composition_determinant.py` | WHAT FIXES THE COMPOSITION CLASS? (batch HU-10; the | ● |
| `exp420_amputation_identity.py` | THE IDENTITY ASYMMETRY, AMPUTATION FORM: THE REPAIR (batch | ● |
| `exp421_union_stream_reconstruction.py` | THE UNION-BLEND STREAM'S WIRING RECONSTRUCTION: THE | — |
| `exp422_refresh_below_gstar.py` | THE REFRESH BELOW g*: THE DISCIPLINE RECIPE TESTED (batch | ● |
| `exp423_decode_bias_repair.py` | THE PER-BLOCK DECODE BIAS: THE NAMED GAP TESTED (batch | ● |
| `exp424_protective_motif_n4.py` | THE n=4 PROTECTIVE MOTIF: WHAT STRUCTURE CARRIES | ● |
| `exp425_register_channel_split.py` | THE REGISTER'S DUALITY UNDER CHANNEL SEPARATION (batch | — |
| `exp426_long_chain_stream.py` | THE LONG-CHAIN STREAM: ROUNDS AS THE FINGERPRINT LEVER | — |
| `exp427_protection_motif_census.py` | WHAT WIRING CARRIES THE PROTECTION? THE MOTIF CENSUS | ● |
| `exp428_two_key_bias.py` | THE TWO-KEY DECODE BIAS: GROUP x PLANE (batch HU-12; | ● |
| `exp429_wound_geometry_door.py` | THE ZONE-PHASE DOOR, THE WOUND-GEOMETRY AXIS (batch | ● |
| `exp430_residual_grain.py` | THE RESIDUAL'S GRAIN: THE LIMITING DECODE BIAS (batch HU-12; | — |
| `exp431_triangle_independent.py` | THE TRIANGLE HYPOTHESIS ON AN INDEPENDENT SAMPLE (batch | — |
| `exp432_read_face_decomposition.py` | THE ENTANGLED REGISTER'S READ FACE (batch HU-13; | — |
| `exp433_recipe_on_connectome.py` | THE INVISIBILITY RECIPE ON THE HUMAN CONNECTOME (batch | — |
| `exp434_amputation_tightened.py` | THE IDENTITY ASYMMETRY, THE TIGHTENED BAR (batch HU-13; | — |
| `exp435_commit_stream_content.py` | WHAT THE COMMIT STREAM CARRIES: THE CONTENT DECOMPOSITION | — |
| `exp436_structural_residual.py` | THE STRUCTURAL RESIDUAL'S SHAPE, AND THE MODEL CHANGE | — |
| `exp437_d02_wetlab_test.py` | THE MINIMAL FALSIFIABLE WET-LAB TEST FOR d-02 (batch HU-13; | — |
| `exp438_toolbox_extension.py` | THE TOOLBOX EXTENSION: THE SEVEN UNREALIZABLE ANATOMIES | — |
| `exp439_conjunction_floor.py` | THE CONJUNCTION'S FLOOR: THE SMALLEST PROTECTED STRUCTURE | — |
| `exp440_conjunction_forward.py` | THE CONJUNCTION'S FORWARD TEST AT n = 6-8 (batch HU-13; | — |
| `exp441_composition_determinant.py` | WHAT FIXES THE COMPOSITION CLASS? (batch HU-13; exp419's | — |
| `exp442_wound_coupled_invariant.py` | THE WOUND-COUPLED GLOBAL INVARIANT (batch HU-14; | — |
| `exp443_substrate_calibrated_falsifier.py` | REVIEW NOTE (2026-11-16, docs/CLAIMS_AUDIT.md A6): this gate is | — |
| `exp444_battery_variance_corpus.py` | THE BATTERY-VARIANCE CORPUS (batch HU-14; exp441's | — |
| `exp445_local_wiring_instrument.py` | THE WOUND-REGION LOCAL-WIRING INSTRUMENT (batch HU-14; | — |
| `exp446_dose_coverage_instrument.py` | THE DOSE-AXIS COVERAGE INSTRUMENT (batch HU-14; exp438's | — |

### exp447–460 — audit diagnostics & pre-registered primaries P1–P10

| Script | Purpose | Result |
|---|---|---|
| `exp447_beta_sensitivity.py` | WHAT SETS THE GOMPERTZ SLOPE? (review fix C2 / Phase-2 sensitivity) | ● |
| `exp448_p1_target_memory.py` | PRIMARY P1: bioelectric target memory (docs/PRIMARIES.md). | ● |
| `exp449_p2_maintenance.py` | PRIMARY P2: sustained vs dose-matched one-shot maintenance. | ● |
| `exp450_p3_engine_variant.py` | PRIMARY P3: does the engine-dominant variant set the Gompertz rate? | ● |
| `exp451_exploratory_h0_zero.py` | EXPLORATORY (not a primary): P3 failed; does removing the | ● |
| `exp452_p3prime_odds_link.py` | PRIMARY P3': odds hazard link (docs/PRIMARIES_ROUND2.md, commit 6d2231c). | ● |
| `exp453_p5_p1_robustness.py` | PRIMARY P5: is P1 target memory robust to parameter change? | ● |
| `exp454_p4_information_loss.py` | PRIMARY P4: does aging lose information beyond added noise? | ● |
| `exp455_exploratory_odds_h0_zero.py` | EXPLORATORY (post-hoc, not a primary): P3' failed. Remove the | ● |
| `exp456_p6_eps_time.py` | PRIMARY P6: memory threshold depends on eps x exposure time. | ● |
| `exp457_p7_escape.py` | PRIMARY P7: what must be repaired for negligible senescence? | ● |
| `exp458_p8_repair_frontier.py` | PRIMARY P8: repair-budget frontier. | ● |
| `exp459_p9_which_clock.py` | PRIMARY P9: which clock (junction loss vs noise growth) carries the synergy? | ● |
| `exp460_p10_noise_feedback.py` | PRIMARY P10: with damage->noise feedback, does state repair alone escape? | ● |

## scripts/ · scripts_dev/ · tools/ (one-offs & ops)

| File | Purpose |
|---|---|
| `scripts/dispatch_batch.py` | Dispatch a workstream batch to the Experiment Batch runner fleet. |
| `scripts/exp211_w5_sources_sweep2.mjs` | — (no module docstring) |
| `scripts/exp215_w5_sources_sweep3.mjs` | — (no module docstring) |
| `scripts/fig_batch2.py` | Batch-2 figures: fig97 (the coverage repair) + fig100 (the |
| `scripts/merge_b16_fleets.py` | Merge the b16-hosts and b16-reader runner fleets' artifacts into the |
| `scripts/probe_exp288.py` | Probe for exp288's body: verify the pre-registered assertions hold |
| `tools/__init__.py` | — (no module docstring) |
| `tools/ai_scientist/ai_scientist_100ideas.py` | AI-Scientist background driver: 100 new ideas, generated + pooled. |
| `tools/ai_scientist/pareto_vet_ideas.py` | Pareto-vet the AI-Scientist's pooled ideas (the 100-idea deliverable). |
| `tools/ai_scientist/run_round.py` | One AI-Scientist idea-generation round (run as a subprocess by the driver). |
| `tools/ai_scientist/zai_openai_proxy.mjs` | — (no module docstring) |
| `tools/codegraph.py` | codegraph — project structure analyzer (AST-based for Python, regex-based |

`scripts_dev/` (53 files) is intentionally not itemised line-by-line here: it holds debug_* / *_probe one-offs, exp*_state.json checkpoints, exp*.ckpt binaries and sweep_artifacts/ cells — see REVIEW-organization.md Phases 0–2 for its proposed split into `scripts_dev/probes/` (archive candidates) vs state files (gitignore/regenerate). Its one load-bearing file is `verify_m26_bitexact.py` (referenced by .github/copilot-instructions.md).

