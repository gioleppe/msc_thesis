# Master's thesis: outline and writing guide

**Central question:** How accurately can a moving rescuer estimate the bearing of a buried LoRa transmitter, and when is that estimate informative?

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

## 1. Introduction

Keep the opening brief: avalanche risk, urgency, standard transceivers, a possible complementary role for LoRa and the field data needed to assess it. Source any statement about climate trends. Leave the full operational definition to 6.1. End with contributions and a roadmap.

| Question | Comparison or evidence | Results |
|---|---|---|
| RQ1 (primary). How accurately can a moving rescuer estimate the bearing of a buried transmitter from LoRa measurements? | Frozen ensemble against the same walk without radio observations | 7.2-7.3 |
| RQ2. How does changing walking direction affect accuracy and the ability to distinguish left from right? | Straight versus 45, 90 and 135 degree turns; before versus after | 7.4-7.6 |
| RQ3. What does a second receiver add compared with either receiver alone? | Shoulder, waist and both on matched observations | 7.5 |
| RQ4. To what extent can learning-based signal processing improve Bayesian direction estimation? | Compare ESN processing with temporal averaging and their ensemble on matched validation observations | 7.1 |
| RQ5. How reliable are estimates and uncertainty measures across observed conditions? | Coverage, width, geometry, cross-transfer and previously unseen legs | 7.6-7.8 |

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
4. **Dataset Construction:** raw logs, timestamps, synchronization, integration, cleaning, sampling rates and missing observations. Give counts before and after exclusions.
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

### 6.2 Data Preprocessing and Feature Construction

Describe per-second median RSSI, single-receiver level and shoulder minus waist contrast. Document missing-data treatment, GPS course validity, speed gate, segment averaging, turn detection and state resets. Distinguish GPS use in filter geometry from learned signal features; audit inputs for truth, site and trajectory identifiers.

### 6.3 Bayesian Grid Filter

Explain the static position grid, prior around the first fix, body-shadow likelihood, rotation, segment bias and sequential updates. Define the posterior map, circular direction estimate and uncertainty arcs. Show a worked update; put detailed parameter tables in Appendix B.

### 6.4 Echo State Network (ESN)

Describe the input history, reservoir, readout target, fitting procedure and reset on turns. Explain how its output enters the observation model. Contrast direct fitting with iterative training; report fit diagnostics rather than inventing an epoch loss curve.

### 6.5 Model Configurations and Fitting with One and Two Receivers

| Configuration | Receivers | Signal processing | Role |
|---|---|---|---|
| M9 | Both | Ten-second trailing mean of contrast | Bayesian component |
| M10 | Both | Per-transmitter ESN | Bayesian component |
| M9 + M10 | Both | Equal-weight combination of component estimates | Frozen primary model |
| S3_O | Shoulder | Single-receiver level | Secondary comparison |
| S3_W | Waist | Single-receiver level | Secondary comparison |

Draw both branches feeding the final estimate. Explain parameter fitting, hyperparameters, selection criterion and freeze point. The ESN is not an independent competitor to Bayes. Include single-receiver ESN comparisons at validation where tested, not as an assumed full factorial final test.

### 6.6 Validation Strategy

Separate leave-one-run-out development checks from cross-transfer. Fit north to evaluate south and conversely in the final test. Exclude the 12 held-out legs and adjacent transitions from fitting. Explain leakage checks, selection history and what was frozen. The runs informed development; only a subset of paths contains previously unseen legs.

### 6.7 Final Experimental Protocol

- **Construction:** join inbound and outbound legs from the same run, excluding U-turns. Eight starts times seven exits times seven runs gives 392 paths. Opposite arms give the straight control. Show the path clock, omitted centre observations and instantaneous turn. Check the 49 consecutive cases against continuous recordings.
- **Conditions:** reset the prior and model memory at each start. Use one transmitter's readings at a time, with the other readings absent. Distinguish fitting on three transmitters from observing only one. Compare both turn directions and magnitudes.
- **References:** remove all signals to isolate prior and motion information; use whole-run memory to quantify cold-start cost; use simultaneous transmitters as a reference, not the primary result. Match seconds, paths and transmitter for receiver and component comparisons.
- **Predictions:** state the expected straight-line ambiguity, improvement after turning and transmitter ordering. Report departures from expectations, including any improvement on straight paths. No retrospective pass threshold.

### 6.8 Evaluation Metrics and Statistical Analysis

- Define absolute wrapped bearing error, signed error convention, mean, median and threshold fractions. Specify whether a distribution counts seconds or paths. Use common initial, last pre-turn and final ten-second windows.
- Final error: average the last ten seconds of each path, average paths within each run, then equally weight seven run means. For turn benefit subtract final from pre-turn error and compare against straight passages.
- Define the two half-planes relative to walking direction. Score correct side only 30 to 150 degrees off heading, name the denominator and compare with 50% chance. Resolution starts at the first post-turn second from which the side stays correct to the end. Report resolution within 10, 20 and 30 seconds and never.
- Distinguish the 95% interval for the mean from predictive arcs. The deck uses a run-level t interval (`mean +/- 2.447 * s / sqrt(7)`) and run-resampling intervals. Choose a consistent primary display and label both methods wherever retained.
- Define nominal 50% and 90% arcs, empirical coverage and sharpness (width). Test whether narrow arcs correspond to smaller errors. A wide arc can cover the truth often without being useful.

## 7. Results

The slide numbers below refer to the 7 December 2026 presentation (33 main slides, 24 backup). Slides 1-3 explain revisions, 4-9 motivate Sections 6.1 and 6.7-6.8. Use the same transmitter order, time axis, angle units and references throughout. Label the sample unit, exclusions and interval method on every figure. Give results for A1, B2 and C3 separately, not just averages.

### 7.1 Model Validation and Selection (RQ4; slides 30-32)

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

### 7.5 Effect of Receiver Configuration (RQ2-RQ3; slides 23-24)

Compare shoulder only, waist only and both on the same paths, times and transmitter. The rounded deck means are about 58, 62 and 47 degrees respectively, versus 77 without signal. Show correct-side accuracy and turn benefit for each configuration, not only overall error. Reserve equipment trade-offs for 8.3.

### 7.6 Spatial and Geometrical Analysis of Localization Errors (RQ2, RQ5; slides 16-20)

Show the start-by-exit matrices, best and worst paths and marginal patterns by arm. Draw the errors on the site map. Compare crosses in the original orientation and after the exploratory half-turn alignment. Report correlations, uncertainty and what was chosen after inspection. Explore transmitter direction relative to the first leg, mirror predictions, angular separation, signal level, rotation, heading uncertainty and left/right asymmetry. Separate evidence supporting an explanation from unresolved clues. The protocol planned the matrices; the explanations on slides 17-20 were post-hoc.

### 7.7 Uncertainty Quantification and Calibration (RQ5; slides 25-28)

Follow the probability map through three moments on one path. Draw the bearing and arc, then compare 50% and 90% nominal coverage with observed coverage by device and phase. Plot error against arc width. For A1, a final 90% arc about 156 degrees wide is not a 156-degree prediction error; compare with the 35.5-degree final mean error. Discuss how coverage and sharpness can disagree.

### 7.8 Robustness and Generalization (RQ5; slides 5, 29 and backup)

Compare the 78 paths touching at least one of the 12 previously unseen legs with the other 314. Show matched comparisons and their spread. Check consistency by run and cross, the 49 joined versus continuously recorded paths (64.7 versus 64.0 degrees in the deck), and cold start versus whole-run memory. Do not claim equivalence from a small difference or external validation from two crosses at one site.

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

1. **Answers to the Research Questions:** answer RQ1-RQ5 in order with the strongest supported result and one qualification each.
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
