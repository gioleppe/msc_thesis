# Master's thesis: outline and writing guide

**Central question:** To what extent can LoRa signal strength measurements collected by a moving rescuer provide directional guidance towards a buried transmitter during the initial phase of avalanche search and rescue?

Organize the thesis around the evidence, not the implementation timeline. Start with what the measurements reveal about body shadowing. Show why a straight walk can leave two mirror locations plausible. Explain how a sequential estimator combines observations from different headings. Test whether turns, a second receiver and an ESN help, then investigate errors and whether the uncertainty estimates identify unreliable bearings.

The LaTeX chapters contain the concise proposal. This document records the reasoning, proposed figures, evidence and reporting decisions. Subtopics below need not all become numbered headings. Keep the title page, abstract, contents, list of figures and bibliography. Write the abstract last, using the primary comparison and its main limitation.

## Scientific scope and reporting rules

- **Claim:** estimate direction, not distance, excavation position, successful recovery or reduced rescue time. LoRa may complement standard equipment during initial search. No field comparison with standard rescue outcomes is implied.
- **Experimental sequence:** for each question give the motivation, hypothesis, conditions, reference, metric, result with variability, interpretation and limitations. Put definitions in Chapter 6, observations in Chapter 7 and implications in Chapter 8.
- **Evidence hierarchy:** primary = frozen two-receiver ensemble, cold start, one transmitter at a time, fitted on the other cross. Secondary = turn angles and single receivers. Supporting = individual ensemble members, no signal, whole-run memory and three simultaneous transmitters. Exploratory = spatial explanations developed after inspection. Supplementary = synthetic sensitivity, not field validation.
- **Chronology:** distinguish the protocol written before scoring from changes requested after the results, including the revised reporting metric. Do not describe post-hoc explanations as predictions. The final path protocol replaces the earlier proposed six-pair test.
- **One metric:** use the shortest angle between estimated and true world bearings. Do not mix in errors against an ideal leg heading. Check older validation tables before reusing them; recompute consistently or label incompatible values separately. Signed distributions diagnose bias, not a second headline score.
- **Repetition:** seven runs yield 392 reconstructed paths, not 392 independent field trials. Paths share legs; seconds share paths. Show per-run variability, describe remaining dependence and avoid overstating precision or generalization.
- **Scope decisions:** keep GRU/MLP work out of the thesis unless supervisors explicitly reopen it. Do not revive the paused simulator. Existing synthetic sensitivity work belongs in Appendix E, with at most a short cross-reference in 7.8.

See the [experimental gap checklist](#experimental-gap-checklist) for outstanding evidence, figures and reporting decisions by section.

## 1. Introduction

### 1.1 Motivation and Research Context

Keep the opening brief: avalanche risk, urgency, standard transceivers, a possible complementary role for LoRa and the field data needed to assess it. Source any statement about climate trends. Leave the full operational definition to 6.1.

### 1.2 Research Objectives and Questions

Introduce the central question above and two supporting questions. Distinguish the original rescue problem from the specific methods and comparisons developed during the research.

| Question | Comparison or evidence | Results |
|---|---|---|
| Main question: directional guidance during the initial search | Frozen ensemble against the same walk without radio observations | 7.2-7.3 |
| RQ1. How can spatial and temporal variations in received LoRa signal strength be used to estimate the direction of a buried transmitter? | Body shadowing, temporal averaging, ESN processing and sequential estimation | 5.4-5.6, 7.1-7.3 |
| RQ2. How do rescuer movement and receiver configuration influence the accuracy and reliability of directional estimates? | Turn angles, matched receiver comparisons, geometry, calibration and robustness | 7.4-7.8 |

### 1.3 Main Contributions

Present the field dataset and signal analysis, sequential Bayesian estimator, comparison of ESN processing with averaging, and evaluation of movement, receiver placement and uncertainty as contributions.

### 1.4 Thesis Organization

Connect rescue requirements, field evidence, model design, evaluation and limitations.

## 2. Avalanche Search and Rescue

### 2.1 The Avalanche Rescue Scenario

Explain burial, time pressure, excavation time, uncertain search area, limited surface clues, terrain, snow cover, access and secondary hazards. Introduce snow and burial as physical constraints on propagation here, not as a second scenario chapter.

### 2.2 Standard SAR Procedures and Equipment

Follow companions and organized teams from alarm to recovery. Distinguish ARTVA signal acquisition, coarse and fine search, probing and excavation. Locate dogs, drones and other sensors in that workflow. Explain range and coverage limits without claiming LoRa replaces any step.

## 3. State of the Art

Keep this a critical literature review, not a description of the campaign or the implementation.

1. **LoRa Technology and Signal Strength Measurements:** radio principles, range/data-rate/energy trade-offs, RSSI interpretation and propagation variability. Distinguish LoRa from LoRaWAN if relevant.
2. **RSSI-Based Localization Techniques:** ranging, fingerprinting, directional estimation, mobile receivers, body shadowing and receiver diversity.
3. **Sequential Estimation and Learning Methods:** Bayesian localization, grid filters, reservoir computing, ESNs and hybrid observation models.
4. **LoRa Applications in Search and Rescue:** mountain path loss, snow studies, Bianco and colleagues, avalanche decision support and the research group's previous work.
5. **Research Gap:** compare what existing studies actually measure, then identify the unanswered question about mobile bearing estimation. Do not assume novelty or lack of datasets without evidence.

Build a table with columns **Study | Environment | Receivers | Measurements | Method | Output | Evaluation**. Compare accuracy only where targets and metrics agree. Read both local LoRa papers in full and incorporate the supervisor's survey when received. Verify references before adding BibTeX entries; these are literature tasks, not completed citations.

## 4. Data Collection and Dataset

1. **Measurement Site and Experimental Scenario:** Fuciade, earlier campaigns, artificial snow mound, terrain, elevation and conditions. Draw one annotated map showing both crosses and transmitter location; reuse its orientation and arm labels in Chapter 7.
2. **Hardware and Sensor Configuration:** tabulate A1, B2 and C3 burial depths and antenna orientations. Show the two front-mounted receivers (shoulder and waist), custom devices and smartphone GPS. Do not describe the pair as front/back.
3. **Measurement Protocol:** two days, one operator, seven runs, north and south crosses, eight arms per cross, checkpoints, walking order and inbound/outbound legs. Separate recorded walks from the later path reconstruction.
4. **Dataset Construction:** raw logs, timestamps, synchronization, integration, cleaning, sampling rates and missing observations. Distinguish the 112 legs in early campaign summaries from the 100 development legs (6.2).
5. **Recorded Variables and Ground Truth:** list units, measured versus derived quantities, reference positions and bearings, uncertainties and what was not recorded. Mark inputs available online versus labels used only for scoring.

## 5. Exploratory Data Analysis

Use development data to motivate the method. Identify any prior exposure to measurements later reused in evaluation. Separate descriptive patterns from tests of hypotheses.

1. **Dataset Overview and Measurement Quality:** coverage and sampling intervals by run/device, missing packets, gaps and selection bias.
2. **LoRa Signal Statistics:** RSSI distributions and temporal variability by transmitter, receiver and run. Include representative aligned traces.
3. **Signal Strength and Distance:** plot path loss and spread at comparable distances. Bound claims about range estimation to the observed distances.
4. **Body Shadowing and Directional Information:** plot shoulder and waist levels and their contrast against relative bearing. Explain front/back information and why absolute level and contrast are different inputs.
5. **Directional Ambiguity and Rescuer Movement:** sketch a straight path, a transmitter and its mirror, then add a second heading. Explain the predicted effect before showing turn results.
6. **Implications for Model Design:** connect observations to feature selection, temporal aggregation, sequential Bayesian inference and the ESN. State expectations for one versus two receivers. Do not use final test outcomes to justify feature selection.

## 6. Methodology and Experimental Design

### 6.1 Problem Formulation

Specify a stationary buried transmitter, a moving operator and online observations. Draw world bearing, walking heading and relative direction in the same figure. Define the world-bearing target, estimator output and reference direction before any errors are reported.

### 6.2 Dataset Partitioning and Data Leakage Prevention

The original split assigned 56 same-run inbound/outbound pairs to six reserved test pairs and 50 development pairs (five folds, 40 training and 10 validation pairs per fold). The six-pair test was never scored. Exclude its 12 legs and touching transitions from filter fitting. Early descriptive summaries included all 112 legs, so exclusion from fitting does not imply no prior exposure.

### 6.3 Signal Preprocessing and Normalization

Average single-receiver levels or the two-receiver contrast over a causal ten-second window for S3 or M9 respectively. M10 instead divides the contrast by a fixed 10 dB, with zero and a separate indicator for missing inputs. No dataset-wide mean or standard deviation is fitted.

Describe per-second median RSSI, single-receiver level and shoulder minus waist contrast. Document missing-data treatment, GPS course validity, speed gate, segment averaging, turn detection and state resets. Distinguish GPS use in filter geometry from learned signal features; audit inputs for truth, site and trajectory identifiers.

### 6.4 Bayesian Grid Filter

Explain the static position grid, prior around the first fix, body-shadow likelihood, rotation, segment bias and sequential updates. Define the posterior map, circular direction estimate and uncertainty arcs. Show a worked update; put detailed parameter tables in Appendix B.

### 6.5 Echo State Network (ESN)

Describe the input history, reservoir, readout target, fitting procedure and reset on turns. Explain how its output enters the observation model. Contrast direct fitting with iterative training; report fit diagnostics rather than inventing an epoch loss curve.

### 6.6 Model Configurations and Parameter Estimation

| Configuration | Receivers | Signal processing | Role |
|---|---|---|---|
| M9 | Both | Ten-second trailing mean of contrast | Bayesian component |
| M10 | Both | Per-transmitter ESN | Bayesian component |
| M9 + M10 | Both | Equal-weight combination of component estimates | Frozen primary model |
| S3_O | Shoulder | Single-receiver level | Secondary comparison |
| S3_W | Waist | Single-receiver level | Secondary comparison |

Draw both branches feeding the final estimate. Explain parameter fitting, hyperparameters, selection criterion and freeze point. The ESN is not an independent competitor to Bayes. Include single-receiver ESN comparisons at validation where tested, not as an assumed full factorial final test.

### 6.7 Training, Cross-Validation and Model Selection

Compare leave-one-run-out validation (six runs for fitting, one for validation) and cross-transfer on the development data. Explain inner leave-one-run-out ESN leak-rate selection, cross-fitted readouts, leakage checks, selection history and what was frozen.

### 6.8 Final Experimental Protocol

Fit on the four north runs to evaluate south and the three south runs to evaluate north, retaining the exclusions in 6.2. Both crosses informed model development. Of 392 reconstructed paths, 78 include a reserved leg and 314 use only development legs. This is not an independent campaign.

- **Construction:** join inbound and outbound legs from the same run, excluding U-turns. Eight starts times seven exits times seven runs gives 392 paths. Opposite arms give the straight control. Show the path clock, omitted centre observations and instantaneous turn. Check the 49 consecutive cases against continuous recordings.
- **Conditions:** reset the prior and model memory at each start. Use one transmitter's readings at a time, with the other readings absent. Distinguish fitting on three transmitters from observing only one. Compare both turn directions and magnitudes.
- **References:** remove all signals to isolate prior and motion information; use whole-run memory to quantify cold-start cost; use simultaneous transmitters as a reference, not the primary result. Match seconds, paths and transmitter for receiver and component comparisons.
- **Predictions:** state the expected straight-line ambiguity, improvement after turning and transmitter ordering. Report departures from expectations, including any improvement on straight paths. No retrospective pass threshold.

### 6.9 Evaluation Metrics and Statistical Analysis

- Define absolute wrapped bearing error, signed error convention, mean, median and threshold fractions. Specify whether a distribution counts seconds or paths. Use common initial, last pre-turn and final ten-second windows.
- Final error: average the last ten seconds of each path, average paths within each run, then equally weight seven run means. For turn benefit subtract final from pre-turn error and compare against straight passages.
- Define the two half-planes relative to walking direction. Score correct side only 30 to 150 degrees off heading, name the denominator and compare with 50% chance. Resolution starts at the first post-turn second from which the side stays correct to the end. Report resolution within 10, 20 and 30 seconds and never.
- Distinguish the 95% interval for the mean from predictive arcs. The deck uses a run-level t interval (`mean +/- 2.447 * s / sqrt(7)`) and run-resampling intervals. Choose a consistent primary display and label both methods wherever retained.
- Define nominal 50% and 90% arcs, empirical coverage and sharpness (width). Test whether narrow arcs correspond to smaller errors. A wide arc can cover the truth often without being useful.

## 7. Results

The slide numbers below refer to the 7 December 2026 presentation (33 main slides, 24 backup). Slides 1-3 explain revisions, 4-9 motivate Sections 6.1 and 6.7-6.8. Use the same transmitter order, time axis, angle units and references throughout. Label the sample unit, exclusions and interval method on every figure. Give results for A1, B2 and C3 separately, not just averages.

### 7.1 Model Validation and Selection (RQ1; slides 30-32)

Which model proceeds to the final test? Compare averaging, ESN and the ensemble on matched validation observations; report single-receiver development experiments separately. Show fitting and held-out residuals for each learned component, then angular error across runs and crosses. The deck's 16.5 versus 16.7 degrees concerns the fitting check, not cold-start path accuracy. Similar values are evidence against a large observed gap, not proof of no overfitting.

### 7.2 Direction Estimation Along a Search Path (RQ1; slides 10-14)

1. Illustrate one path (the deck uses run 8, south, west to north). Show true and estimated bearing, the map, turn and three scoring windows. Explain why it illustrates the method rather than proving performance.
2. Plot all paths from start and aligned on the turn. Use ten-second bins and a finer five-second view near the turn. Show run-level intervals and the initial, pre-turn and final windows.
3. Plot signed errors in ten-degree bins counting seconds. Separately report final path means, medians and fractions within 30 and 45 degrees. Do not confuse an interval for a mean with the spread of individual errors.

### 7.3 Final Direction Estimation Performance (RQ1; slide 15)

Use one headline table. These are reporting checkpoints from the December deck and path-test README, in degrees, not new computations. Check final values and intervals against the exported tables before submission.

| Cold-start condition | Final mean angular error |
|---|---:|
| A1 alone | 35.5 |
| B2 alone | 57.5 |
| C3 alone | 47.0 |
| Average of the three separate single-transmitter tests | 46.6 |
| Three transmitters observed simultaneously | 36.9 |
| No radio signal | 76.7 |

Add the individual filter components as supporting rows. Do not substitute the best transmitter or simultaneous observations for the primary single-transmitter result.

### 7.4 Effect of Rescuer Movement and Turn Angle (RQ2; slides 7, 12, 21-22)

Does turning resolve a geometric ambiguity rather than simply add time? Compare correct-side accuracy before and after the centre, against chance and against straight passages. Plot pre-turn minus final error by angle, transmitter and turn direction where supported. Include time to resolution and unresolved cases. Do not infer that the largest turn must be best.

### 7.5 Effect of Receiver Configuration (RQ2; slides 23-24)

Compare shoulder only, waist only and both on the same paths, times and transmitter. The rounded deck means are about 58, 62 and 47 degrees respectively, versus 77 without signal. Show correct-side accuracy and turn benefit for each configuration, not only overall error. Reserve equipment trade-offs for 8.3.

### 7.6 Spatial and Geometrical Analysis of Localization Errors (RQ2; slides 16-20)

Show the start-by-exit matrices, best and worst paths and marginal patterns by arm. Draw the errors on the site map. Compare crosses in the original orientation and after the exploratory half-turn alignment. Report correlations, uncertainty and what was chosen after inspection. Explore transmitter direction relative to the first leg, mirror predictions, angular separation, signal level, rotation, heading uncertainty and left/right asymmetry. Separate evidence supporting an explanation from unresolved clues. The protocol planned the matrices; the explanations on slides 17-20 were post-hoc.

### 7.7 Uncertainty Quantification and Calibration (RQ2; slides 25-28)

Follow the probability map through three moments on one path. Draw the bearing and arc, then compare 50% and 90% nominal coverage with observed coverage by device and phase. Plot error against arc width. For A1, a final 90% arc about 156 degrees wide is not a 156-degree prediction error; compare with the 35.5-degree final mean error. Discuss how coverage and sharpness can disagree.

### 7.8 Robustness and Generalization (RQ2; slides 5, 29 and backup)

Compare the 78 paths touching at least one of the 12 legs held out from fitting with the other 314. Show matched comparisons and their spread. Check consistency by run and cross, the 49 joined versus continuously recorded paths (64.7 versus 64.0 degrees in the deck), and cold start versus whole-run memory. Do not claim equivalence from a small difference or external validation from two crosses at one site.

### 7.9 Summary of Experimental Findings (slide 33)

Use a table with one row per RQ: **question | decisive comparison | finding and uncertainty | main limitation**. Cover available direction information, turn benefit, receiver benefit, ESN contribution and calibration. Report mixed or negative findings. Leave mechanisms and recommendations to Chapter 8.

## 8. Discussion

1. **Interpretation of the Main Findings:** revisit each hypothesis, compare like-for-like literature and explain the physical and statistical limits of the evidence.
2. **Implications for Rescuer Movement:** explain when a heading change may help, and why a stitched turn is not yet a tested field maneuver.
3. **Practical Implications for Avalanche SAR:** weigh receiver benefit against additional hardware, latency, GPS availability, uncertainty display and integration into standard procedures. Separate real-time feasibility from demonstrated deployment.
4. **Threats to Validity:** address the four categories below and state which conclusions survive each limitation.
5. **Recommendations for Future Field Campaigns:** vary sites, operators, receiver placement, burial depths and orientations independently. Record continuous angled paths and assess operational outcomes in independent trials.

| Validity | Questions to address |
|---|---|
| Internal | Could model selection, leakage, prior exposure, heading errors or instantaneous joins explain the effect? |
| External | What transfers beyond one operator, two days, one site, two crosses and an artificial mound? Three co-located devices confound identity, depth and orientation. |
| Construct | What does bearing accuracy measure, and what evidence would actual victim recovery or reduced search time require? |
| Statistical | Each leg occurs in seven paths. Discuss shared runs, repeated seconds, the limited precision of seven-run intervals and exploratory comparisons. |

## 9. Conclusions

1. **Answers to the Research Questions:** use RQ1 and RQ2 to answer the central question about directional guidance, with the strongest supported result and one qualification each.
2. **Main Scientific Contributions:** field characterization, directional ambiguity, sequential estimation and evidence about motion, receiver configuration and reliability. Distinguish contributions from reused methods.
3. **Future Research Directions:** prioritize independent validation, then deployment and search outcomes. No new experiments or detailed result tables here.

## Appendices and evidence trail

| Appendix | Material |
|---|---|
| A | Dataset schema, units, acquisition details, synchronization and checkpoints |
| B | Filter and ESN parameters, priors and hyperparameters |
| C | Supplementary validation and component ablations by run and cross |
| D | Full matrices, per-transmitter site maps and additional paths |
| E | Synthetic sensitivity to violated assumptions; the generator shares model assumptions, so matched conditions are optimistic |
| F | Software versions, data partitions, frozen configurations, manifests and instructions to reproduce figures |

Source files under the workspace's `ms_thesis_drafts` directory:

- `presentation_path_test\BRIEF.md`, `SPEAKER_NOTES.md` and `README.md`: presentation order, December corrections, definitions and backup material. Slide 35 explains the retired error definition.
- `10_path_test\PROTOCOL.md` and `README.md`: original design, dependencies among paths, checks, amendments and updated world-bearing results. Use the December metric rather than copying the original relative-heading tables.
- `08_filter\FREEZE.md` and `README.md`: architecture, fitting, model selection and single-receiver experiments. The later path protocol supersedes the old test design.
- `01_dataset_creation` through `06_feature_selection`: campaign processing, exploratory analyses, sampling, splits and feature rationale.
- `09_sensitivity\README.md`: scope and limitations of synthetic analysis.

## Experimental gap checklist

**Audit: 27 December 2026.** The five original analyses have experimental evidence. Writing can start now. The open items below require field-record checks, analysis of saved data, figure preparation or reporting, not a new campaign or model training. Check an item when its evidence is recorded in the thesis or, if unavailable, its absence and consequences are explicit.

Paths below are relative to `ms_thesis_drafts` unless noted. **Final** means `10_path_test\data\output\20261129T131721Z_path_test_final`; **Fit** means `10_path_test\data\output\20261203T233633Z_fit_check`. Use `Final\stats` and `Final\figures`, not the rehearsal, temporary copies or slide transcriptions. The numerical checks below are for reproducing the proposed tables, not additional independent experiments.

### Chapter 4 and Appendix A: recover or qualify field information

- [ ] **4.1 Site and conditions.** Use the workspace's `dataset lorasnow 2026\Note di campo` and `Posizione TARGET` for the 17-18 March Fuciade runs. Separate other sites, later equipment changes and drone tests. Confirm elevation, terrain, mound dimensions and any recorded weather, snow state or temperature. Mark unrecorded conditions as unknown; do not infer them from signal strength. Adapt `02_plots\output_slides\slide_map.png` with scale, north, both crosses, arm labels and target positions consistent with 7.6.
- [ ] **4.2 Hardware.** Draw or source a photograph of both front-mounted receivers, phone and buried transmitters. Label vertical depth separately from lateral distance. Field-note checks: A1 120 cm vertical up, B2 270 cm horizontal pointing north, C3 165 cm vertical down. Confirm the receiver ID-to-placement mapping, device and antenna models, mounting, transmit power, frequency, bandwidth, spreading factor, coding rate and packet schedule against the configuration actually used. Firmware defaults alone are not evidence of field settings.
- [ ] **4.3 Protocol.** Build a run table with day, run ID, cross, walking order, duration, checkpoints and corrections. Explain the recorded arm-label rotation and how the correction was applied. Distinguish 112 recorded legs from the 392 later reconstructions; identify the 49 consecutive pairs.
- [ ] **4.4 Processing.** Reconcile `01_dataset_creation\data\processed\validation_report.json`, `checkpoints.csv` and the analysis inputs. Of 574,242 log rows, 403,803 fell outside selected segments and 170,439 were retained. Break the latter down by leg/transition and explain the 396 invalid distances and 14,895 invalid angles. Do not subtract overlapping flags as separate exclusions. Document clock offsets, interpolation, checkpoint corrections, missing values and the final usable count for each analysis.
- [ ] **4.5 Reference accuracy.** Document target survey method, coordinate systems, phone horizontal accuracy, timing precision and how heading and bearing are derived. Separate reported GPS accuracy from measured position error. State whether independent heading or body orientation was measured and how uncertain headings affect labels and scoring. Add a schema with units, source, online availability and label-only fields.

### Chapter 5: establish the provenance of each exploratory figure

- [ ] **5.1 Split and exposure.** `02_plots\output\leg_box_statistics.csv` and `04_sampling_rates\data\output\lora_streams.csv` cover all 112 legs. `08_filter\data\processed\seconds.csv` excludes the 12 held-out leg IDs. Use `05_split\splits\split.csv` to regenerate or verify model-motivating figures on the 100 development legs, excluding adjoining transitions where relevant. Record the input IDs and counts. Full-campaign quality summaries are appropriate if labeled as such. Regeneration cannot undo earlier exposure.
- [ ] **5.1 Reception.** Adapt `sampling_rates.png` and `gap_histograms.png`. Report coverage, gap distributions and missing one-second bins by run, receiver and transmitter. Give the gap threshold and denominator. Without a verified transmission schedule or packet counters, report observed reception gaps, not a packet-loss percentage.
- [ ] **5.2 Signal variability.** Consolidate the RSSI distributions by receiver and transmitter with run-level variation. Add aligned shoulder and waist traces for the same transmitter and leg, with raw readings, aggregation window, gaps and movement landmarks. State why the example was chosen.
- [ ] **5.3 Distance.** Adapt the existing violin and run heatmap figures. Show spread and sample support at comparable distances, with common bins and axes across receivers and transmitters. Identify sparse bins and confounding by direction or cross. Keep measured and simulated path loss separate.
- [ ] **5.4 Body shadow.** Extend `presentation_advancement\public\figures\body_shadow.png` to aligned panels for shoulder RSSI, waist RSSI and shoulder minus waist versus relative bearing. Use matched seconds, common angle bins, dispersion and counts; distinguish absolute level (dBm) from contrast (dB). Show whether patterns persist across crosses and transmitters.
- [ ] **5.5-5.6 Ambiguity and feature choice.** Reuse `mirror.svg` and show how a second heading changes the mirror prediction. Select a before/after averaging trace and the relevant feature ablations from `03_statistical_analysis` and `06_feature_selection`. Explain the window choice using development evidence, not the final path ranking.

### Chapter 6 and Appendices B-C: make the protocol reproducible

- [ ] **6.1-6.5 Figures and parameter tables.** Adapt `slide_relative_direction.svg`, `slide_processing_pipeline.svg`, `build_steps.png`, `front_ends.png` and `esn_ensemble.svg` from the presentation folders. Include a worked prior-likelihood-posterior update. Specify grid, prior, likelihood, bias, speed and heading gates, missing-data rules, reset conditions, ESN inputs, targets, seeds, reservoir and readout settings. Separate fixed choices from fold-fitted parameters in `Final\fold_parameters*.csv`.
- [ ] **6.6-6.8 Selection chronology.** Reconcile `08_filter\FREEZE.md`, its single-transmitter addendum, `10_path_test\PROTOCOL.md` and the final manifest. Name the actual selection criterion, code revision and amendments. Separate the unscored six-pair proposal, frozen path test and December reporting changes. Verify exclusion of held-out legs and touching transitions from fits, and that identifiers and truth labels do not enter prediction. Explain which GPS inputs are available online.
- [ ] **6.9 Metric audit.** Use wrapped world-bearing error throughout. In `per_path.csv` use `world_final`, `world_gain`, `world_within30`, `world_within45`, `lrw_*` and `resolvedw_*`; check each other table's schema. Do not substitute `err_final`, `gain`, `lr_*` or figures ending in `_protocol`. For older validation outputs use `world_err_mean` where available, otherwise recompute from saved bearings or explicitly separate incompatible scores.
- [ ] **6.9 Statistical conventions.** Use seven equally weighted run means for the primary display, with 95% t intervals (6 degrees of freedom); label run-resampling intervals separately. Give eligible seconds, paths and runs for each subset, especially side resolution and matched comparisons. Distinguish a mean interval from path dispersion and predictive arc width. Report paired differences on common observations, not differences between endpoints of separate intervals.

### Chapter 7: complete two analyses from saved predictions

#### Paired comparisons (7.1, 7.3 and 7.5)

- [ ] Export a reproducible paired table or interval plot from `Final\stats\per_path.csv`. Match run, path, final ten seconds and transmitter for the radio models. Average the three separate transmitter scores, not the simultaneous `all` condition. Compare that average with the single `none` baseline on the same paths. For each run calculate reference error minus ensemble error, then report the mean difference, its 95% t interval and the number of positive run differences. Round only at the end. Include per-transmitter results in the supplement.

Cold-start checks in degrees; positive means lower ensemble error. These are not the whole-run validation results for RQ1.

| Reference | Mean difference | 95% paired interval | Runs favoring ensemble |
|---|---:|---:|---:|
| No signal | 30.1 | 21.4 to 38.8 | 7/7 |
| Shoulder only | 11.7 | -7.5 to 30.9 | 3/7 |
| Waist only | 15.5 | 3.5 to 27.6 | 7/7 |
| M9 | -0.2 | -0.8 to 0.4 | 3/7 |
| M10 | 0.6 | -0.2 to 1.4 | 5/7 |

The shoulder comparison varies substantially by run. Neither component comparison establishes a clear cold-start ensemble advantage. An interval spanning zero does not demonstrate equivalence.

#### Signed turns (7.4 and 7.6)

- [ ] Plot ensemble `world_gain` by `turn_deg` rather than only `turn_abs`. Positive angles are right turns. Show separate A1, B2 and C3 panels and their balanced mean, with straight passages as the common control. Each signed angle has eight paths per run, each scored separately for three transmitters. Average within run before calculating intervals. For claims about differences, compute paired left-minus-right and turn-minus-straight contrasts within runs.

Checks in degrees: last ten seconds before the turn minus final ten seconds, with 95% run-level t intervals. Straight passages improved by **8.5 (3.5 to 13.5)** without a heading change.

| Magnitude | Left gain (95% interval) | Right gain (95% interval) |
|---|---:|---:|
| 45 degrees | 26.8 (21.2 to 32.5) | 13.7 (9.5 to 17.9) |
| 90 degrees | 24.2 (15.9 to 32.5) | 19.8 (12.3 to 27.4) |
| 135 degrees | 11.8 (3.5 to 20.1) | 23.3 (13.3 to 33.2) |

Treat the asymmetry as exploratory. Check the start and exit arms, transmitter bearing and cross before interpreting it. Do not recommend a preferred turn direction from this site.

### Chapter 7: assemble existing results

- [ ] **7.1 Validation.** Use `Fit\FIT_REPORT.md`, `model_per_run.csv`, `dip_losses.csv`, `esn_losses.csv` and the fit figures. Present matched M9, M10 and ensemble results by run and cross, plus single-receiver development variants from `08_filter`. Distinguish fit residuals from bearing error, and whole-run transfer from cold starts. Report the original selection history even if the final ranking differs.
- [ ] **7.2-7.3 Path and headline results.** Select the example with map, bearing arrows and windows, start- and turn-aligned curves, five-second zoom, signed histogram and final path distribution. Use `summary.csv` for means, intervals, medians and threshold fractions. The primary 46.6-degree result has a 95% run-level t interval of 37.4 to 55.9 degrees. Label seconds versus paths and keep the simultaneous and no-signal references distinct.
- [ ] **7.4-7.5 Movement and receivers.** Combine the two new exports above with `summary_by_turn_abs.csv`, `leftright_receivers.png`, `leftright_resolved.png` and `receivers_turn.png`. Include eligibility, chance, unresolved cases and the 10/20/30-second cutoffs. Distinguish the receiver comparison from the effect of a turn within each configuration.
- [ ] **7.6 Spatial explanation.** Select a main-text matrix and matching map; put full device matrices, maps and example paths in Appendix D. Use `GEOMETRY.md` and `matrix_correlation.csv` for unrotated and rotated comparisons, intervals and the post-hoc choice of alignment. State which patterns remain unexplained.
- [ ] **7.7 Calibration.** Pair `arc_moments.png` and `arc_how.png` with `arc_summary.csv` and `arc_by_width.csv`. Report nominal versus observed 50% and 90% coverage, width and error by phase and device. Check whether each statistic refers to the posterior region or the displayed arc; do not mix their coverage columns.
- [ ] **7.8 Robustness.** Distinguish the raw 78/314 split from the matched start/exit comparison in `unseen_matched.csv`. Report contributing runs and spread. Use the world-bearing columns of `stitch_check.csv` for the 49 consecutive pairs and `whole_run_final_seconds.csv` for matched memory comparisons. Do not interpret the 49-pair mean as the primary last-ten-second score.
- [ ] **7.9, Chapters 8-9.** Write the five-row evidence table before drafting conclusions. Retain mixed findings on ESN and shoulder-only performance, improvement on straight paths and broad arcs. Address prior exposure, shared legs, seven runs, GPS uncertainty, instantaneous joins and confounded device properties. Reserve independent sites, operators, continuous turns and rescue outcomes for future work.

### Before submission: figures and evidence archive

- [ ] **Figure review.** Record each figure's section, source table, script, split, metric, units, exclusions and interval method. Check rendered figures at thesis column width for legibility, clipping, consistent arm names, transmitter order, colors, axes and legends. Prefer vector originals where available. Replace slide-only wording, including claims that held-out legs were never examined.
- [ ] **Appendices A-E.** Cross-reference the schema and correction log, fitted parameter tables, validation ablations, full spatial results and existing `09_sensitivity` outputs. Label synthetic findings separately and state the assumptions shared by generator and estimator.
- [ ] **Appendix F.** `10_path_test\data` is not tracked in the drafts repository. Preserve the final and fit outputs outside the working copy with checksums, including manifests, supplements, split files, frozen configurations, fitted parameters, predictions, posterior files and figure sources. Record software versions, exact revisions, input locations and commands for the two new analyses as well as existing figures. Verify that the headline table and a representative figure can be regenerated from the archive.
