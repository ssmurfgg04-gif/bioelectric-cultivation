# Phase 4: Contact with Data

*Revised 2027-01-01 (audit A29, A30). The earlier W1–W5 are kept at the end.*

## What the data allows
`research/levin_voltage_series.json` holds 119 entries. Of these, 99 are PlanformDB outcome records; two absolute mV values exist, both from adjacent models (*Xenopus*, BETSE), and **none from planarian tissue**. The planarian record is DiBAC₄(3) *relative* polarity, outcome frequencies, and timing.

A held-out **quantitative** voltage fit is therefore impossible with the data in hand. Fitting the mV parameters to it would be fitting noise. Earlier claims to have matched these data (exp39) are direction matches on 6 pairs that were chosen with the model in view, so they are not held out.

## Where published data already disagree with the model

| Observation | Source | Model |
|---|---|---|
| Octanol alone, 3 days: 25% two-headed (N = 593), and these stay two-headed when cut again (100 of 100) | Durant 2017, doi:10.1016/j.bpj.2017.04.011 | block alone: 0/20 |
| Ionophore for 3 h: 12–13% two-headed | Durant 2019, doi:10.1016/j.bpj.2019.01.029 | 3 h: 0/20 |
| Normal-looking worms give two heads in 23% when cut again (N = 155) | Durant 2017 | no such hidden state |

The model has no link from gap-junction block to voltage and no source of a stable mixture. Any paper using it has to say so.

## Predictions

| # | Prediction | Refuted if | Already known? |
|---|---|---|---|
| W1 | At fixed exposure, mean tail voltage after regeneration rises in a **straight line** with the imposed depolarisation (half-effect −28.9 mV, 70% of the way from trunk, −50, to head, −20). The **fraction** of two-headed worms goes from none to all over under 8 mV | the fraction sits at an intermediate plateau over a wide dose range | the 25% octanol plateau is a warning sign |
| W2 | The rewritten tail depolarisation **weakens with each further cut** (model mean h 0.95, 0.93, 0.87, 0.78 after 1, 2, 5, 10 cuts) | the pattern stays constant over ten cuts | no. That two-headed worms stay two-headed on recutting is known, and is no longer listed as a prediction |
| W3 | If block acts only by depolarising the tail, **preventing that depolarisation during octanol treatment** prevents lasting two heads | lasting two heads appear with the tail kept polarised | partly: after treatment, a hyperpolarising drug reset 34% of two-headed worms (Durant 2017) |
| W4 | Blocking the re-setting of resting potential **during** the exposure abolishes the lasting change | the change lasts despite the block | no report found as of 2027-01-01 (PubMed and web; bioRxiv has no word search here) |
| W5 | Weaker depolarisation is **made up for by longer exposure**: in the model 53 h at −25 mV, 30 h at −20, 11 h at 0 | the voltage needed does not change with duration, as the model of Cortés-Poza 2026 (doi:10.1007/s00285-026-02459-2) would suggest | no |
| W6 | **Every rewritten patch reverts, and the time grows as the square of its size**: doubling the patch should roughly quadruple how long it lasts (in the model, 90 h at 5 cells, 719 h at 10, 5,081 h at 25) | lifetimes that do not grow with size, which is what a bistable circuit predicts, or that grow linearly | no |

W3 rests on a link the present model does not contain. The other four follow from it as it stands.

### W4 needs these arms
The synthesis inhibitor chloramphenicol makes two-headed planarians **by itself** (Kohl & Flickinger 1966, doi:10.2307/1539759). A general inhibitor can therefore create the outcome it is meant to abolish.

| | No blocker | Blocker |
|---|---|---|
| No depolarisation | normal regeneration | **blocker-only control: must not give two heads** |
| Depolarisation | lasting two heads | the test |

- Score the first regeneration and a second cut in plain water after washout. The prediction is about the second.
- Confirm that the blocker did not stop the depolarisation itself, by voltage dye at the end of the exposure.
- Prefer RNAi against the specific channels that respond over a general transcription or translation inhibitor.
- If the blocker-only arm gives two heads, the experiment cannot be read either way.

W6 comes from exp482 to exp487 and is the sharpest test of whether real tissue is bistable, which this model is not. The model's clock is not calibrated to planaria, so the test is the shape of the curve and not the hours: measure several patch sizes in the same animals and fit the exponent.

W4 is not unique to this model. Any model with voltage-to-expression feedback implies it. **W5 is the one that separates this model from its closest relative.**

## Concrete next steps
1. **Calibration:** DiBAC₄(3) imaging of posterior fragments across 5 doses of a depolarising agent. This maps dose to relative depolarisation and replaces the mV axis of W1 with a measured one.
2. **Collaborator:** take `docs/STAGE5_WETLAB_COMPANION_PROTOCOL.md` plus W1–W5 to a planarian lab. Lead with the disagreements above.
3. **Cross-species:** retired (CLAIMS_AUDIT A4) until presets come from blind-sourced measurements.

## Superseded wording (before 2027-01-01)
- **W1:** the fraction of two-headed regenerates is sigmoidal in dose, half-effect −28.6 mV, "about 57% of the way from the trunk potential (−40 mV)". *Wrong trunk value, and the shape is a clipped line.*
- **W2:** a rewrite that survives one re-cut survives the next. *Already known.*
- **W3:** GJ block alone does not rewrite. *Contradicted by Durant 2017.*
- **W4:** as now, without the blocker-only control, and described as the one prediction the experiments did not contain.
- **W5:** a steep function of duration, with collapse at ε·T ≈ 0.65. *The value is 1.24 at h > 0.7 under the published equations.*
