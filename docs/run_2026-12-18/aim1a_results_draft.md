# Aim 1a — results section, draft (run_2026-12-18, Phase 5)

Written by `docs/run_2026-12-18/scripts/phase5_render.py` from tracked results files. Nothing has been adjudicated, so this draft holds the computable-stage results and the design of the chart review, and marks every sentence that has to wait.

**Conventions.**
- `⟦D-01 · keep … · drop …⟧` gives both values of a number that depends on the open decision about ICD-9 571.9. "Keep" is the code set as pre-specified; "drop" is with 571.9 removed.
- `⟦ADJ⟧` marks a sentence that cannot be written until adjudication exists. Its blanks are not to be filled from any computable-stage number.
- The source of each paragraph's numbers is named in the line beneath it. Section 8 lists every number with its file and field.
- Counts from 1 to 10 are written `<11`.

## 1. Population

MIMIC-IV v3.1 held 546,028 hospital admissions of 223,452 patients. After removing 531 admissions with no diagnosis row, 545,497 remained. Requiring at least one linked discharge summary or radiology report removed 171,505 more: 100,029 whose patient does not appear in the note module at all, and 71,476 whose patient has notes for other admissions only. The analysis population is 373,992 admissions of 161,119 patients.

*Source: `docs/run_2026-09-19/results/cohort_flow.json`.*

Of these, ⟦D-01 · keep 5,740 · drop 5,700⟧ carried a diagnosis code from the phenotype's code set. 40 admissions are code-positive through 571.9 alone.

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`.*

## 2. Codes against notes

Under the primary note definition, 27,826 admissions (7.44%) had a note documenting hepatic steatosis by the frozen rule. Of those, ⟦D-01 · keep 22,799 · drop 22,811⟧ had no code: ⟦D-01 · keep 81.93% (95% CI 81.22–82.66) · drop 81.98% (81.26–82.69)⟧. In the other direction, of the code-positive admissions, ⟦D-01 · keep 5,027 · drop 5,015⟧ also had a positive note: ⟦D-01 · keep 87.58% (86.61–88.55) · drop 87.98% (87.06–88.94)⟧. Removing 571.9 moves the first share by +0.05 points (0.02–0.07) and the second by +0.40 points (0.26–0.60).

These are comparisons of two computable definitions. Neither share is an estimate of missed disease.

| | code+/note+ | code−/note+ | code+/note− | code−/note− |
| --- | --: | --: | --: | --: |
| Primary definition (b), keep | 5,027 | 22,799 | 713 | 345,453 |
| Primary definition (b), drop | 5,015 | 22,811 | 685 | 345,481 |

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json` (cells, shares, subject-cluster bootstrap intervals, 500 replicates); the current-definition cells equal `docs/run_2026-09-19/results/integrity_gate.json`.*

**Other note definitions.** The share of note-positive admissions with no code was:

| note definition | keep, % (95% CI) | drop, % |
| --- | --: | --: |
| (a) v1.1.0 inpatient | 73.91 (72.92–74.83) | 73.92 to 73.96 (exact value withheld: it would disclose a count below 11) |
| (c) -90/+30 | 78.43 (77.55–79.25) | 78.44 to 78.48 (exact value withheld: it would disclose a count below 11) |
| (d) v1.0.0 inpatient | 82.23 (81.49–82.91) | 82.23 to 82.27 (exact value withheld: it would disclose a count below 11) |

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`.*

**Sensitivity of the share, primary definition, current code set.**

- Hedged mentions counted positive: 82.23% (23,353 uncoded of 28,401).
- Population restricted to admissions with a discharge summary (331,604 admissions): 81.06% (21,134 of 26,072).
- Admissions with liver-inclusive imaging (138,603): 83.7%. Steatosis excluding alcohol-related codes: 80.9%. Steatosis with at least one cardiometabolic criterion: 81.4%. Steatosis excluding all competing causes: 83.4%.

*Sources: `docs/run_2026-09-19/results/loose_ends_43_44.json` for the first two; `docs/imaging_denominator.md` and `docs/sld_subclassification.md` for the third line. None of these has been recomputed with 571.9 removed (section 9).*

**At patient level** (a patient is positive on an axis if any admission is), definition (b), current code set: 3,292 code+/note+, 11,709 code−/note+, 383 code+/note−, 145,735 code−/note−, of 161,119 patients.

*Source: `docs/aim1a_crosstab.md`, Step 1. Not recomputed with 571.9 removed (section 9).*

## 3. The uncoded note-positive admissions, described

Compared with admissions that were both coded and note-positive, the uncoded note-positive admissions were similar in age (median 58 against 59 years; standardized difference −0.009) and sex (53.0% against 50.4% male; +0.052). They carried fewer diagnoses (median 12 against 15; −0.334) and differed in admission type (+0.268) and recorded race (+0.214). No test of significance was made.

The admissions that were coded but note-negative (713) all had a linked note: 86.1% a discharge summary and 78.5% a radiology report. The phenotype code was never the principal diagnosis; its median position was 8 (interquartile range 4 to 13).

*Source: `docs/aim1a_crosstab.md`, Step 2. Current code set only. With 571.9 removed, 12 admissions leave the coded comparison group and 28 leave the coded note-negative group; the descriptive figures were not recomputed (section 9).*

## 4. The chart-review sample

Four hundred admissions were drawn at random within the four cells of the primary definition: 80 code+/note+, 150 code−/note+, 70 code+/note− and 100 code−/note−. Each chart stands for 62.8375, 151.9933, 10.1857 and 3,454.53 admissions respectively. 100 charts are assigned to both of 2 reviewers and 300 to one, 500 adjudications in all.

*Source: `docs/run_2026-09-19/results/integrity_gate.json`, `reviewer_assignment.json`.*

**D-01 and the sample.** The cells above are the cells under the current code set. With 571.9 removed, 0 sampled charts move from code+/note+ to code−/note+ and <11 move from code+/note− to code−/note−. No chart's weight changes under either option: each keeps the weight of the cell it was drawn from.

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`; `docs/sensitivity_5719_v2.md`.*

**What a reviewer will have.** A discharge summary is available for 89.25% of the 400 charts, any radiology report for 95.75%, a liver-inclusive imaging report for 60.5%, in-admission laboratory values for 86.25% and medication orders for 92.5%. A dry run on 18 December 2026 produced all 420 packets (400 sample, 20 practice) with no error.

*Source: `docs/run_2026-09-19/results/packet_feasibility.json` (`sample_overall`); `docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json`.*

## 5. What the sample can resolve (design stage; simulated, no patient data)

Across the 15 design scenarios the true under-capture would lie between 76.91% and 88.35%. If the true rate of positives in the code−/note− cell is zero, the 95% interval averages 1.88 to 3.74 points wide. At one to five per 100 it averages 5.24 to 10.41 points, because each chart in that cell stands for 3,454.53 admissions: one more positive there moves the estimate by 0.85 to 3.10 points. At one true positive per 100 in that cell the bootstrap interval covered the truth in only 63.2% to 65.1% of simulations; at three or more, 91.5% to 92.8%.

*Source: `docs/run_2026-09-19/results/aim1a_precision_forecast.json` (`scenarios`). These figures assume the current cells. They were not rerun for the 571.9-removed definition.*

## 6. Adjudicated results — sentences that cannot be written yet

Every sentence in this section is `⟦ADJ⟧`. The D-01 column says whether the number will also need both values once it exists.

| # | sentence | depends on D-01? |
| --- | --- | --- |
| 1 | ⟦ADJ⟧ Of the 400 sampled charts, […] were adjudicated; […] were resolved after disagreement and […] remained unresolved. | No |
| 2 | ⟦ADJ⟧ Reviewers judged steatosis definite or probable in […] of 80, […] of 150, […] of 70 and […] of 100 charts in the four cells. | Yes, the cell a chart is reported in. The counts per chart do not change |
| 3 | ⟦ADJ⟧ **Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was […]% (95% CI […] to […]). | Yes. Drop is higher than keep by at most 0.23 to 0.46 points with this sample |
| 4 | ⟦ADJ⟧ The note rule's positive predictive value was […]% ([…] to […]). | No. It does not involve the code axis |
| 5 | ⟦ADJ⟧ The note rule's sensitivity was […]% ([…] to […]). | No, for the same reason |
| 6 | ⟦ADJ⟧ The diagnosis codes' positive predictive value was […]% ([…] to […]). | Yes |
| 7 | ⟦ADJ⟧ […] code−/note− charts were adjudicated positive; the cell's prevalence is at most […]% with 95% confidence. | Yes, slightly: with drop the reporting cell also holds the reclassified charts, at their own weight |
| 8 | ⟦ADJ⟧ Results with "insufficient information" excluded and counted negative were […]% and […]%. | Yes, as the headline |
| 9 | ⟦ADJ⟧ Agreement between reviewers on the 100 double-reviewed charts: kappa […] (binary), […] (four levels, weighted). | No |
| 10 | ⟦ADJ⟧ Reviewers spent a median of […] minutes per chart. | No |
| 11 | ⟦ADJ⟧ By subgroup, the adjudicated share with no code was […] (each stratum with at least 11 adjudicated charts). | Yes, as the headline |
| 12 | ⟦ADJ⟧ Under the steatotic liver disease subclassification, […] of adjudicated-positive charts met […]. | No |

Also waiting, and not on adjudication alone:

- Which handling of "insufficient information" is primary (P6-01), which kappa weighting is reported (P6-03), and how disagreements are resolved (D8, P6-02). Sentences 3, 8 and 9 take their final form from these.
- Whether "possible" counts as positive in a secondary analysis (D1).
- The estimator as written takes one weight per cell. The drop version of sentences 2, 3, 6, 7, 8 and 11 needs it to take a weight per chart (`docs/sensitivity_5719_v2.md`, section 6).

## 7. Sentences in the computable stage that carry a caveat

- Any sentence built on the recovery share must keep the statement that it compares two computable definitions (section 2). The results skeleton makes this mandatory caption text.
- The interval on a census share is a subject-cluster bootstrap interval. It expresses variation between patients, not sampling error.
- The withheld drop values for definitions (a), (c) and (d) can be given only as ranges.

## 8. Where each number comes from

| number | file | field |
| --- | --- | --- |
| 546,028; 223,452; 531; 545,497; 171,505; 100,029; 71,476; 373,992; 161,119 | `docs/run_2026-09-19/results/cohort_flow.json` | `all_admissions`, `all_subjects`, `zero_dx_excluded`, `analysis_population`, `note_restriction.*`, `locked_population`, `locked_subjects` |
| 5,740; 5,700; 40 | `docs/run_2026-12-18/results/phase1_domain_5719.json` | `code_positive_current`, `code_positive_no5719`, `solely_5719_admissions` |
| 27,826 | `docs/run_2026-09-19/results/integrity_gate.json` | `reproduced.note_pos_primary` |
| cells, shares and intervals for (b), keep and drop; paired differences | `docs/run_2026-12-18/results/phase1_domain_5719.json` | `population.b.current`, `.no5719`, `.paired_difference_no5719_minus_current` |
| shares and ranges for (a), (c), (d) | same | `population.<d>.current`, `.no5719_range_from_public_numbers` |
| 82.23%; 23,353 | `docs/run_2026-09-19/results/loose_ends_43_44.json` | `tierC_positive.b.tierC_counted_positive` |
| 81.06%; 21,134; 331,604 | same | `discharge_only.b`, `discharge_only.admissions` |
| 83.7%; 138,603 | `docs/imaging_denominator.md` | document |
| 80.9%; 81.4%; 83.4% | `docs/sld_subclassification.md` | document |
| patient-level cells; section 3 figures | `docs/aim1a_crosstab.md` | Steps 1 and 2 |
| 80 / 150 / 70 / 100 and the four weights | `docs/run_2026-09-19/results/integrity_gate.json` | `reproduced.alloc`, `.weights` |
| 100; 300; 500; 2 | `docs/run_2026-09-19/results/reviewer_assignment.json` | `double_review_total`, `single_review_total`, `adjudications_total`, `n_reviewers` |
| charts changing cell | `docs/run_2026-12-18/results/phase1_domain_5719.json` | `sample.sampled_charts_changing_cell_if_dropped` |
| availability percentages | `docs/run_2026-09-19/results/packet_feasibility.json` | `sample_overall.availability_pct` |
| 420 packets | `docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json` | `files_generated` |
| section 5 figures | `docs/run_2026-09-19/results/aim1a_precision_forecast.json` | `scenarios[*]`, `admissions_per_D_chart` |
| bound on the D-01 shift in the headline | `docs/run_2026-12-18/results/phase1_domain_5719.json` | `adjudicated_bounds.sample_realised_max_shift_pp_if_all_reclassified_charts_positive` |

## 9. Numbers that depend on D-01 and exist under the current code set only

The prompt asks for both values wherever a number depends on D-01. For the numbers below no 571.9-removed value has been computed anywhere, and this run computed only what Phase 1 names. They are given above under the current code set and marked.

- Code-positive admissions before the note restriction (9,143) and the differential fall it shows (`cohort_flow.json`; Table 1 of the results skeleton).
- The patient-level cross-tabulation (section 2).
- The sensitivity variants of the share other than the 571.9 one (section 2).
- The descriptive comparison of cells and the description of the coded note-negative cell (section 3).
- The design-stage precision figures (section 5).
- Code-positive counts by partition (GOLD_HOLDOUT, TEST, DEV) in the results skeleton's Table 1b.

The Aim 1c stratum shares already exist both ways (`docs/aim1c_level1.md`, S12) and are outside this section.
