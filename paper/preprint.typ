#set page(paper: "a4", margin: (x: 2.2cm, y: 2.2cm), numbering: "1")
#set text(font: ("Liberation Serif", "DejaVu Serif"), size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.62em)
#set table(stroke: 0.4pt + luma(170))
#show raw: set text(font: ("DejaVu Sans Mono",), size: 9pt)
#show heading.where(level: 1): set text(size: 15pt)
#show heading.where(level: 2): set text(size: 12pt)
#show heading: set block(above: 1.2em, below: 0.7em)
= Exposure time writes a bioelectric pattern memory, and its lifetime grows as the square of the rewritten patch
<exposure-time-writes-a-bioelectric-pattern-memory-and-its-lifetime-grows-as-the-square-of-the-rewritten-patch>
#strong[Draft preprint (q-bio.TO), revised 2027-01-01.] Jack Kimani, independent researcher · Code: github.com/ssmurfgg04-gif/bioelectric-cultivation

Every number below comes from a stored result file named beside it. Claims in earlier drafts that did not survive re-checking are listed in `docs/CLAIMS_AUDIT.md`, entries A21–A37.

== Abstract
<abstract>
A planarian whose bioelectric state is briefly disturbed can regenerate two heads, and keep doing so after later cuts without further treatment. Several models store this change in bistable voltage, in a slow tissue-memory variable, or in a hidden state. We take the simplest version, a voltage V that relaxes to a plastic target θ, and ask which of its assumptions actually do the work.

We simulate a 1-D chain of gap-junction-coupled cells under pre-registered gates with 20 seeds per arm. A 48 h depolarising clamp of the tail rewrites the regenerated pattern in 20/20 seeds and the rewrite survives two cuts. The same clamp for 24 h rewrites 0/20. Gap-junction block alone rewrites 0/20, which #strong[disagrees with experiment]: a gap-junction blocker alone makes lasting two-headed worms.

Two assumptions carry the result. θ must be able to learn, which is true by construction, and regrown cells must copy θ from their neighbour: without copying, 0/20. Two others do not matter. θ need not be slow: at matched exposure, a target four times faster than voltage gives 20/20. The gap-junction block is not needed either.

What decides whether the pattern is written is learning rate times exposure. The rewrite appears at ε·T ≈ 1.24 (95% CI 1.20–1.27) if it is scored at a head-likeness above 0.7, and that value moves from 0.84 to 1.84 with the pass mark. The ratio ε/γ does not matter.

How long it then lasts is a separate question, and nothing lasts for ever. Left alone after the clamp, a rewritten patch decays with a lifetime that grows as the square of its depth: the tail falls below h 0.7 after about 8 d² hours for a patch d cells deep, so 90 h at 5 cells, 700 h at 10 and 5,000 h at 25. That is what the equations predict, since after release the target diffuses with D \= εg/γ + μ \= 0.047 cells² per hour. A chain and a 20 × 20 sheet agree for small patches. A patch covering most of the tissue does not decay, but only because the uniform state the tissue is heading for is itself depolarised. The model holds no pattern at all: even an untreated head-to-tail gradient washes out, with a half-life of 800 h in the sheet. The rewritten state is a transient, not an attractor, and a model of lasting memory needs something this one does not have.

== 1. Introduction
<introduction>
Patterns of membrane voltage carried by gap-junction-coupled tissue help instruct large-scale anatomy (Levin 2021). In planaria, three days in the gap-junction blocker octanol gives 25% two-headed worms (N \= 593). Cut again in plain water, two-headed worms stayed two-headed in 100 of 100 cases, and worms that looked normal gave two heads in 23% (N \= 155) (Durant et al. 2017; first shown by Oviedo et al. 2010). The altered voltage pattern itself is still present three weeks after a three-day ionophore soak (Pezzulo et al. 2021).

Many models address this:

- #strong[Bistable voltage circuits] and voltage-to-transcription feedback (Pietak & Levin 2017; Cervera et al. 2020; Pezzulo et al. 2021), and a two-system model of the random outcomes (Grodstein & Levin 2022).
- #strong[Stress passed through gap junctions] as the driver of repair (Blattner & Levin 2023).
- #strong[A slow memory variable.] Cortés-Poza (2026) couples bistable voltage, a gene network and adaptive gap junctions to an explicit slow tissue-memory variable, and lets the target pattern emerge instead of prescribing it. That paper proves three results for reduced subsystems and compares slow memory with near-instant memory in simulation.
- #strong[A hidden state carried between regenerations.] Blattner (2026) treats memory geometrically, fits a one-dimensional latent state to published octanol counts, and predicts a cryptic band of worms that look normal but give two heads when cut again.

#strong[What this paper adds.] The idea of a plastic or slow memory variable is not new and we do not claim it. Our model is simpler than those above and prescribes more: the head and trunk voltages are put in by hand. What we add is a test of that simple version, including how long what it writes survives on its own. The gates were fixed before the runs, though not blind, since exploratory runs on other seeds had already shown the likely direction of most of them (Section 3). Each assumption is removed in turn, the threshold is measured together with what it depends on, and the failures are reported, including one against published data.

#strong[What this paper does not test.] Only the clamp route. The model has no link from gap-junction block to voltage, so it does not reproduce the octanol experiment described above, and Section 5 reports that as a failure.

== 2. Model
<model>
For cells i on a chain with adjacency A and coupling G \= g·A:

$ frac(d V_i, d t) eq gamma thin lr((theta_i minus V_i)) plus sum_j G_(i j) thin lr((V_j minus V_i)) plus eta_i lr((t)) $

$ frac(d theta_i, d t) eq epsilon thin lr((V_i minus theta_i)) plus s thin mu sum_j A_(i j) thin lr((theta_j minus theta_i)) $

Here s is the gap-junction scale (1 normally, 0.05 under block), which also multiplies G. Defaults: $gamma eq 0.25 thin upright(h)^(minus 1)$, $g eq 0.20 thin upright(h)^(minus 1)$, $epsilon eq 0.04 thin upright(h)^(minus 1)$, $mu eq 0.015 thin upright(h)^(minus 1)$, $sigma_eta eq 0.3 thin upright(m V) thin upright(h)^(minus 1 slash 2)$, $N eq 100$ cells, $d t eq 0.1$ h. The starting pattern is −20 mV in the head quarter and −50 mV elsewhere. Units are in `docs/UNITS.md`.

#strong[Clamp.] V is held at the clamp voltage in cells 75–99 and θ follows the equation above. #emph[Earlier drafts stated this equation, but the code applied the ε term twice per step to clamped cells. All collective runs here use the corrected form (`clamp_plasticity="single"`).]

#strong[Cutting and regrowth.] Cells 85–99 are removed. New cells are added one at a time, and #strong[each copies θ from the neighbour it grows from], plus small noise. This rule is an assumption, and Section 4.1 shows that the memory rests on it.

#strong[Readout.] Tail head-likeness $h eq upright(c l i p) lr((lr((overline(V)_(t a i l) plus 40)) slash 15 comma 0 comma 1))$. It is a clipped straight line. "Rewritten" means h \> 0.7.

#strong[Geometry.] Sections 4.1 and 4.2 use the 100-cell chain, where the clamped tail quarter is 25 cells deep. Section 4.3 also uses a 400-cell chain and a 20 × 20 sheet, both with a head fifth and a clamped tail quarter, so the sheet’s clamped region is 5 rows deep.

#strong[No pattern-holding term.] Nothing in these equations pulls θ back toward a stored anatomy. Both V and θ diffuse, so any pattern relaxes toward a single uniform voltage equal to its spatial mean, in a time that grows with the square of the distance involved. Section 4.3 measures that, for the rewritten patch and for the untreated animal.

== 3. Methods
<methods>
#strong[Pre-registration.] Gates were committed before each round: `docs/PRIMARIES_ROUND2.md` (P4) and `docs/PRIMARIES_ROUND9.md` (P1R, P5R, P6R; commit b881868) and `docs/PRIMARIES_ROUND10.md` (P14R; commit 35f6198) and `docs/PRIMARIES_ROUND11.md` (P14S; commit b6ebf50). Round 9 replaces earlier versions of P1, P5 and P6 after errors were found. Its gates were #strong[not blind]: exploratory runs on other seeds had already shown the likely direction of most of them. It uses fresh seeds and Holm–Bonferroni correction over its five primaries, two of which (P2R and P11) concern the ageing-cohort model reported separately (`docs/PRIMARY_RESULTS_ROUND9.md`). P-values describe seed noise in a simulation, not evidence about animals.

#strong[P1R (exp468, 20 seeds per arm).] Clamp at −20 mV with the block at 0.05 for 48 h, then two rounds of cutting. Variants: 24 h; block only; ε \= 0; no block; regrowth without copying; ε \= γ and ε \= 4γ with the clamp shortened to keep ε·T at 1.92; clamp voltages from −40 to −10 mV; 1, 2, 5 and 10 cuts.

#strong[P5R (exp470, 10 seeds per cell).] γ, g, ε, μ and noise at ×0.5 to ×2; γ alone from ×1/8 to ×8; ε and γ scaled together.

#strong[P6R (exp471, 800 runs).] Four values of ε, ten durations from 3 to 96 h, 20 seeds. Logistic fit on log(ε·T), with confidence intervals from resampling seeds.

#strong[P14R (exp482, 20 seeds per arm) and P14S (exp485, 10 seeds per arm).] Clamp and release as in P1R but with no cut, in a 100-cell chain, a 400-cell chain and a 20 × 20 sheet. P14R reads h out to 504 h, P14S every 50 h out to 12,000 h (500 days), with arms at four clamp depths. Four exploratory runs go with them: exp483 varies θ diffusion and the depth of the clamped block; exp484 holds the measured region fixed and varies only depth, in a chain and a sheet; exp486 varies the fraction of tissue rewritten; exp487 follows an untreated animal for 12,000 h.

#strong[P4 (exp454, 20 seeds).] Mutual information between mid-course voltage and the final pattern, with rising noise and gap-junction loss switched on separately. This runs the same equations on a shorter chain (60 cells, three target patterns, no cutting), so its numbers are not comparable with P1R’s.

== 4. Results
<results>
=== 4.1 Which assumptions carry the memory (P1R, `results/exp468_p1r_published_equations.json`)
<which-assumptions-carry-the-memory-p1r-resultsexp468_p1r_published_equations.json>
#align(center)[#table(
  columns: 3,
  align: (col, row) => (auto,auto,auto,).at(col),
  inset: 6pt,
  [Arm], [Rewritten (h \> 0.7)], [Mean h],
  [Clamp 48 h, block, 2 cuts],
  [20/20],
  [0.93],
  [Clamp 24 h],
  [0/20],
  [0.57],
  [Block only],
  [0/20],
  [0.00],
  [No block],
  [20/20],
  [0.94],
  [Regrowth does not copy θ],
  [0/20],
  [0.42],
  [ε \= γ, same ε·T],
  [20/20],
  [0.92],
  [ε \= 4γ, same ε·T],
  [20/20],
  [0.91],
  [ε \= 0 (check, true by construction)],
  [0/20],
  [0.00],
)
]

- #strong[Time-scale separation is not needed.] The target only has to be plastic.
- #strong[ε \= 0 is a check, not evidence.] With ε \= 0 the clamp cannot reach θ, so failure is guaranteed.
- #strong[Persistence rests on the copying rule.] The model assumes that regrown tissue inherits stored state. It does not explain it.
- #strong[The dose response is a straight line with a ceiling, not a sigmoid.] Mean h rises by 0.052 per mV from −37.5 to −20 mV, with no mean more than 0.006 from the line, and passes one half at −28.9 mV. That is 70% of the way from trunk (−50) to head (−20). The #emph[number of worms] rewritten is much steeper: 0/20 at −30 mV, 7/20 at −25 and 20/20 at −22.5.
- #strong[The rewrite fades.] Mean h falls from 0.93 after two cuts to 0.78 after ten (difference 0.15, CI 0.12–0.17). With no cuts, the tail drifts back by 1.1 mV between one and three weeks after release (`results/exp473_exploratory_after_release.json`, exploratory). The rewritten state is long-lived but is not an attractor.

=== 4.2 What sets the threshold (P5R and P6R, `results/exp470_p5r_threshold_control.json`, `results/exp471_p6r_eps_time.json`)
<what-sets-the-threshold-p5r-and-p6r-resultsexp470_p5r_threshold_control.json-resultsexp471_p6r_eps_time.json>
- #strong[It is not ε/γ.] With γ changed 64-fold, so that ε/γ runs from 1.28 down to 0.02, the rewrite is still there at the end of the protocol in 10/10 at every value. With ε/γ fixed at 0.16, halving both rates drops it to 1/10.
- #strong[It is ε·T.] All four pairs with ε·T \= 1.92 give 20/20. At 48 h, half the learning rate gives 0/20 and 1.5 times gives 20/20.
- #strong[The value depends on the pass mark:]

#align(center)[#table(
  columns: 3,
  align: (col, row) => (auto,auto,auto,).at(col),
  inset: 6pt,
  [Rewritten means], [ε·T at 50%], [95% CI],
  [h \> 0.5],
  [0.84],
  [0.82–0.87],
  [h \> 0.7],
  [1.24],
  [1.20–1.27],
  [h \> 0.9],
  [1.84],
  [1.79–1.91],
)
]

- #strong[Other parameters matter little.] γ, g, μ and noise at ×0.5 to ×2 give 10/10 in all 16 cells. ε at ×0.71 gives 8/10 and at ×0.5 gives 1/10.
- #strong[Voltage trades against time] (`results/exp475_exploratory_voltage_duration.json`, exploratory). The exposure needed falls from 53 h at −25 mV to 11 h at 0 mV. The formula $epsilon T_50 eq ln lr([lr((V_c plus 50)) slash lr((V_c plus 28.7))])$, with nothing refitted, is within 28% at all seven voltages.

=== 4.3 How long the rewrite lasts (P14R and P14S both fail, `results/exp482_p14r_dimension.json`, `results/exp485_p14s_patch_lifetime.json`)
<how-long-the-rewrite-lasts-p14r-and-p14s-both-fail-resultsexp482_p14r_dimension.json-resultsexp485_p14s_patch_lifetime.json>
Left alone after the clamp, with no cut, nothing is permanent. Over the first three weeks the 100-cell chain looks stable (h 0.97 at 200 h, 0.91 at 504 h) while a 20 × 20 sheet whose tail quarter was clamped falls to 0.53 and then 0.30. Followed out to 12,000 h (500 days), every small patch goes, and what differs is the time it takes:

#align(center)[#table(
  columns: 7,
  align: (col, row) => (auto,auto,auto,auto,auto,auto,auto,).at(col),
  inset: 6pt,
  [Geometry], [Depth of the patch], [h at 200 h], [h at 2,000 h], [h at 12,000 h], [Time to h \< 0.7], [Time to h \< 0.35],
  [chain, 400 cells],
  [5],
  [0.52],
  [0.00],
  [0.00],
  [90 h],
  [373 h],
  [chain, 400 cells],
  [10],
  [0.99],
  [0.30],
  [0.00],
  [719 h],
  [1,787 h],
  [chain, 400 cells],
  [15],
  [1.00],
  [0.64],
  [0.03],
  [1,680 h],
  [4,193 h],
  [chain, 400 cells],
  [25],
  [1.00],
  [0.97],
  [0.34],
  [5,081 h],
  [11,897 h],
  [sheet, 20 × 20],
  [5],
  [0.53],
  [0.14],
  [0.12],
  [91 h],
  [403 h],
)
]

- #strong[The lifetime grows as the square of the depth.] Fitting the chain over depths 10 to 25 gives an exponent of 2.14, and the time to h \< 0.7 is 7.2 to 8.1 × depth² hours. At depth 5 the measured region is the patch itself, so it starts losing at once and sits off that line.

- #strong[The equations say the same.] After release the voltage settles onto the slow target, V ≈ θ − (g/γ)Lθ with L the graph Laplacian, so θ diffuses: dθ/dt ≈ −D·Lθ with

  D \= ε·g/γ + μ \= 0.047 cells² per hour.

  A patch of depth d loses its slowest mode at D(π/2d)², an e-folding time of 4d²/(π²D) \= 8.6 d² hours, beside the measured 7.2 to 8.1 d². Relaxation in a time proportional to the square of a domain is ordinary diffusion and is not a finding of this paper; the measured constant for these equations is.

- #strong[θ diffusion is part of it.] μ is about a third of D. Setting μ \= 0 slows the loss (h 0.62 against 0.53 at 200 h) and does not stop it (`results/exp483_exploratory_leak_mechanism.json`, exploratory).

- #strong[Chain and sheet agree for small patches] (91 h against 90 h at depth 5), so the dimension enters only through the depth and the fraction of tissue involved (`results/exp484_exploratory_depth.json`).

- #strong[A patch covering most of the tissue does not decay], because the uniform state the tissue is heading for is itself depolarised: in a 400-cell chain, 25%, 50% and 75% rewritten all stand at h 1.00 after 500 days (`results/exp486_exploratory_patch_fraction.json`). That is the trunk being outnumbered, not a memory.

- #strong[The untreated pattern washes out too] (`results/exp487_exploratory_untreated_washout.json`). With no clamp and no block, the head-to-tail gap of a 20 × 20 sheet falls from 19 mV to 0.1 mV with a half-life of 800 h, settling at −44.9 mV, the pattern’s own spatial mean of −44.0. In a 100-cell chain the gap halves over 500 days; in a 400-cell chain it has barely moved, because washout time grows with the square of the tissue.

So this model holds no pattern, treated or untreated. What it offers is a clock: a rewritten patch survives for about 8 d² hours, and the animal’s own gradient survives for as long as its size allows. Sections 4.1 and 4.2 are about writing, and their cuts all fall inside the first day or two, which is why they never see this.

=== 4.4 What degradation costs the pattern (P4, `results/exp454_p4_information_loss.json`)
<what-degradation-costs-the-pattern-p4-resultsexp454_p4_information_loss.json>
On a 60-cell chain with no cutting, rising noise together with gap-junction loss cuts the information that mid-course voltage carries about the final pattern from 1.55 to 0.48 bits. Noise alone explains 92% of that. Junction loss adds 0.08 bits (CI 0.06–0.10), and only when noise is present. So the chain loses its pattern mainly to noise, and the junctions matter only once noise is there.

== 5. Discussion
<discussion>
In this model a transient voltage change is written if it is held long enough for a plastic target to follow it, and survives cutting if new tissue copies that target. Nothing else we varied was needed for the writing, including a separation of time scales. Keeping it is a different matter, and the model cannot: a rewritten patch diffuses away in about 8 d² hours, and so, more slowly, does the animal’s own head-to-tail gradient.

#strong[Not an attractor, and no stored anatomy.] This is the clearest limit of the model, and it is structural: nothing in the equations pulls the tissue back toward a pattern, so the only stable state is uniform. A bistable single-cell term, such as the voltage-gated channel feedback of Pietak & Levin (2017) or Cervera et al. (2020), would hold a rewritten region at any size and would also hold the untreated pattern. What this paper offers such a model is a quantitative target: beat a lifetime of 8 d² hours, and keep a gradient that here washes out with the square of the tissue.

#strong[Where the model disagrees with experiment.]

+ #strong[Block alone.] Octanol alone gives 25% two-headed worms (Durant et al. 2017). Here, block alone gives 0/20. Octanol-treated worms also develop a depolarised tail, and the model has no link from block to voltage. Without such a link it does not reproduce the founding experiment.
+ #strong[Short exposures.] Three hours of ionophore gave 12–13% two-headed worms (Durant et al. 2019). Here 3 h gives 0/20. To rewrite in 3 h at −20 mV, ε would have to be about ten times larger. That study did not, as far as we could tell, cut those worms again, so it does not show that the change lasted.
+ #strong[Random outcomes.] Worms give a stable mixture. This model gives nearly all or nothing, and has no cryptic state. Blattner (2026), Pezzulo et al. (2021) and Grodstein & Levin (2022) address that; we do not.

#strong[Against other models.] Cortés-Poza (2026) finds that the forcing strength needed to switch the tissue is nearly independent of duration beyond a short minimum, and reads this as an energy threshold and not time integration. In our model the two trade off continuously. That is a difference an experiment can see (W5). The same paper finds that slow memory matters most near the switching threshold, while in our model its speed does not matter once exposure is matched.

#strong[Persistence.] Pezzulo et al. (2021) report that the altered pattern was present at one and three weeks after treatment. They describe it as stronger at three weeks, but the two time points did not differ significantly. Our model matches that only for a deep rewritten region: a patch 10 cells or more across fades slightly over three weeks, while a 5-cell patch is gone (h 0.25–0.30). Since the worms’ altered region is most of the tail, the observation is consistent with the model, but it also shows what the model cannot do, which is hold a small patch.

#strong[Limitations.] Prescribed head and trunk voltages, a regrowth rule that assumes inheritance, a clipped readout with an arbitrary pass mark, and no absolute voltage data from planaria to fit. The 2-D runs have no cutting, because the regrowth rule is written for a chain, so persistence across cuts is tested in one dimension only. This paper is about the tissue model only. Its most serious weakness is the one Section 4.3 measures: with no term holding a pattern, even the untreated animal’s gradient decays, so every result here is about a transient. The repository also holds an ageing-cohort model whose results were withdrawn from this paper (`docs/CLAIMS_AUDIT.md`, A31), and its human-graph, cross-species and "human-range" claims from earlier work are withdrawn.

== 6. Predictions
<predictions>
Details and designs are in `docs/DATA_CONTACT.md`.

- #strong[W1.] At fixed exposure, mean tail voltage after regeneration rises in a straight line with the imposed depolarisation, while the fraction of two-headed worms switches from none to all over a narrow range (under 8 mV here). #emph[Refuted by] a plateau at an intermediate fraction across a wide dose range. The octanol data already hint at such a plateau.
- #strong[W2.] The rewritten tail depolarisation weakens with each further cut. #emph[Refuted by] a voltage pattern that stays constant over ten cuts. That two-headed worms stay two-headed when cut again is already known (Durant et al. 2017) and is not a prediction.
- #strong[W3.] #emph[Replaces the earlier W3, which existing data contradict.] If gap-junction block rewrites only by depolarising the tail, then preventing that depolarisation during octanol treatment should prevent lasting two-headedness. #emph[Refuted by] lasting two heads without depolarisation. This adds a link the present model does not contain.
- #strong[W4.] Blocking the re-setting of resting potential during exposure abolishes the lasting change. We found no report of this experiment, but the idea follows from any model with voltage-to-expression feedback. It needs a #strong[blocker-only arm], because the synthesis inhibitor chloramphenicol makes two-headed planarians by itself (Kohl & Flickinger 1966). Knocking down specific channels would be cleaner than a general inhibitor.
- #strong[W5.] Weaker depolarisation can be made up for by longer exposure, along the curve in Section 4.2. #emph[Refuted by] a voltage threshold that does not move with duration, as Cortés-Poza (2026) would suggest.
- #strong[W6.] #emph[New, from Section 4.3, and the sharpest test of whether real tissue is bistable.] Rewrite patches of several sizes and follow each until it reverts. In this model the time to revert grows as the square of the patch, so doubling the patch should roughly quadruple it. A bistable circuit predicts no dependence on size: every patch should hold. #emph[Refuted by] lifetimes that do not grow with size, or that grow linearly. The model’s clock is not calibrated to planaria: one cell and one hour here are model units, so the test is the shape of the curve, not the hours.

== Use of AI
<use-of-ai>
AI agents wrote and ran much of the code and experiments under the author’s direction. Claude (Anthropic) set the gates for the correction rounds 9 to 11, made those runs and drafted this text. The author is responsible for every claim.

== References
<references>
- Blattner M. (2026) Hidden regenerative state in planarians: a geometric model of bioelectric memory using Tangential Action Spaces. #emph[bioRxiv] 2026.04.01.715890. doi:10.64898/2026.04.01.715890
- Blattner M., Levin M. (2023) Long range communication via gap junctions and stress in planarian morphogenesis: a computational study. #emph[Bioelectricity] 5(3):196–209. doi:10.1089/bioe.2023.0032
- Cervera J., Levin M., Mafe S. (2020) Bioelectrical coupling of single-cell states in multicellular systems. #emph[J Phys Chem Lett] 11(9):3234–3241. doi:10.1021/acs.jpclett.0c00641
- Cortés-Poza Y. (2026) A hybrid mathematical framework for morphogenesis and regeneration. #emph[J Math Biol] 93(3). doi:10.1007/s00285-026-02459-2
- Durant F. et al. (2017) Long-term, stochastic editing of regenerative anatomy via targeting endogenous bioelectric gradients. #emph[Biophys J] 112(10):2231–2243. doi:10.1016/j.bpj.2017.04.011
- Durant F. et al. (2019) The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity. #emph[Biophys J] 116(5):948–961. doi:10.1016/j.bpj.2019.01.029
- Grodstein J., Levin M. (2022) A computational approach to explaining bioelectrically induced persistent, stochastic changes of axial polarity in planarian regeneration. #emph[Bioelectricity] 4(1):18–30. doi:10.1089/bioe.2021.0036
- Kohl D.M., Flickinger R.A. (1966) The role of DNA synthesis in the determination of axial polarity of regenerating planarians. #emph[Biol Bull] 131(2):323–330. doi:10.2307/1539759
- Levin M. (2021) Bioelectric signaling: reprogrammable circuits underlying embryogenesis, regeneration, and cancer. #emph[Cell] 184(8):1971–1989. doi:10.1016/j.cell.2021.02.034
- Oviedo N.J. et al. (2010) Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. #emph[Dev Biol] 339(1):188–199. doi:10.1016/j.ydbio.2009.12.012
- Pezzulo G., LaPalme J., Durant F., Levin M. (2021) Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration. #emph[Phil Trans R Soc B] 376(1821):20190765. doi:10.1098/rstb.2019.0765
- Pietak A., Levin M. (2017) Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation. #emph[J R Soc Interface] 14(134):20170425. doi:10.1098/rsif.2017.0425
