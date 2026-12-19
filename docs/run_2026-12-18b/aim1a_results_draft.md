# Aim 1a — results section, draft (run_2026-12-18b, Phase 2: every D-01 number both ways)

Written by `docs/run_2026-12-18b/scripts/phase2_render.py` from tracked results files and this run's `results/phase2_d01_both_ways.json`. It replaces yesterday's draft, which left six groups of numbers under the current code set only. Nothing has been adjudicated, so this draft holds the computable-stage results and the design of the chart review, and marks every sentence that has to wait.

**Conventions.**
- `⟦D-01 · keep … · drop …⟧` gives both values of a number that depends on the open decision about ICD-9 571.9. "Keep" is the code set as pre-specified; "drop" is with 571.9 removed.
- `⟦ADJ⟧` marks a sentence that cannot be written until adjudication exists. Its blanks are not to be filled from any computable-stage number.
- The source of each paragraph's numbers is named in the line beneath it. Section 8 lists every number with its file and field.
- Counts from 1 to 10 are written `<11`. Suppression is applied to keep and drop **jointly**: a drop value that would differ from its keep value by a count of 1–10 (in any group it is built from, or by subtraction from another published table) is withheld, and the range that public numbers alone allow is given instead.

## 1. Population

MIMIC-IV v3.1 held 546,028 hospital admissions of 223,452 patients. After removing 531 admissions with no diagnosis row, 545,497 remained. Requiring at least one linked discharge summary or radiology report removed 171,505 more: 100,029 whose patient does not appear in the note module at all, and 71,476 whose patient has notes for other admissions only. The analysis population is 373,992 admissions of 161,119 patients.

*Source: `docs/run_2026-09-19/results/cohort_flow.json`.*

Of these, ⟦D-01 · keep 5,740 · drop 5,700⟧ carried a diagnosis code from the phenotype's code set. 40 admissions are code-positive through 571.9 alone.

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`.*

Before the note restriction, ⟦D-01 · keep 9,143 · drop 9,093 to 9,102 (exact value withheld: it would disclose a count below 11)⟧ admissions were code-positive. The note restriction removed ⟦D-01 · keep 37.2% · drop 37.3% to 37.4% (exact value withheld: it would disclose a count below 11)⟧ of code-positive admissions against 31.4% of all admissions. In the population restricted to admissions with a discharge summary, ⟦D-01 · keep 5,552 · drop 5,512⟧ were code-positive.

*Source: `docs/run_2026-12-18b/results/phase2_d01_both_ways.json` (`G1`); keep values equal `docs/run_2026-09-19/results/cohort_flow.json`. Of the admissions code-positive through 571.9 alone, a count below 11 was removed by the note restriction; that is why the drop count before the restriction is given as a range.*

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

**Sensitivity of the share, primary definition.**

- Hedged mentions counted positive: ⟦D-01 · keep 82.23% · drop 82.27% to 82.37% (exact value withheld: it would disclose a count below 11)⟧ (23,353 uncoded of 28,401 under keep).
- Population restricted to admissions with a discharge summary (331,604 admissions): ⟦D-01 · keep 81.06% · drop 81.11%⟧ (21,134 uncoded of 26,072 under keep).
- Admissions with liver-inclusive imaging (138,603): ⟦D-01 · keep 83.73% · drop 83.73% to 83.79% (exact value withheld: it would disclose a count below 11)⟧ (19,248 uncoded of 22,987 under keep).
- Steatosis excluding alcohol-related codes: ⟦D-01 · keep 80.95% · drop 80.95% to 81.00% (exact value withheld: it would disclose a count below 11)⟧ (18,673 uncoded of 23,068 under keep).
- Steatosis with at least one cardiometabolic criterion: ⟦D-01 · keep 81.43% · drop 81.43% to 81.48% (exact value withheld: it would disclose a count below 11)⟧ (21,593 uncoded of 26,517 under keep).
- Steatosis excluding all competing causes: ⟦D-01 · keep 83.45% · drop 83.45% to 83.51% (exact value withheld: it would disclose a count below 11)⟧ (15,646 uncoded of 18,749 under keep).

*Source: `docs/run_2026-12-18b/results/phase2_d01_both_ways.json` (`G3`). Every keep value was recomputed and equals the published one (`loose_ends_43_44.json`, `docs/imaging_denominator.md`, `docs/sld_subclassification.md`). Hedged-positive and cardiometabolic drop values are withheld although their own mover counts clear 11: each differs from the primary table's movers (12 and 28) by a count below 11.*

**At patient level** (a patient is positive on an axis if any admission is), definition (b): 3,292 code+/note+, 11,709 code−/note+, 383 code+/note−, 145,735 code−/note− of 161,119 patients under keep. The patient-level share with no code is ⟦D-01 · keep 78.05% · drop 78.05% to 78.13% (exact value withheld: it would disclose a count below 11)⟧; the code-positive patients with a positive note ⟦D-01 · keep 89.58% · drop 89.54% to 90.27% (exact value withheld: it would disclose a count below 11)⟧.

*Source: `G2` of the same file. The drop table is withheld: fewer than 11 patients move from code+/note+ to code−/note+.*

## 3. The uncoded note-positive admissions, described

Compared with admissions that were both coded and note-positive, the uncoded note-positive admissions were similar in age (median 58 against 59 years under both code sets; standardized difference ⟦D-01 · keep -0.009 · drop -0.010⟧) and sex (53.0% against 50.4% male under keep; +0.052; the drop percentages are withheld because the 12 admissions that change group would be recoverable from them). They carried fewer diagnoses (median 12 against 15 under both; ⟦D-01 · keep -0.334 · drop -0.335⟧) and differed in admission type (⟦D-01 · keep +0.268 · drop +0.269⟧) and recorded race (⟦D-01 · keep +0.214 · drop +0.215⟧). No test of significance was made.

The admissions that were coded but note-negative (⟦D-01 · keep 713 · drop 685⟧) all had a linked note: ⟦D-01 · keep 86.1% · drop 85.5%⟧ a discharge summary and ⟦D-01 · keep 78.5% · drop withheld (it would disclose a count below 11)⟧ a radiology report. The phenotype code was never the principal diagnosis under either code set; its median position was ⟦D-01 · keep 8 (IQR 4 to 13) · drop 7 (IQR 4 to 13)⟧. Under drop the position is that of the first remaining phenotype code.

**Laboratory availability, the two note-positive groups.** Drop values are given where the 12 admissions that change group cannot be recovered from them (all or none of them carry the trait); otherwise withheld.

| analyte | code−/note+ keep | code+/note+ keep | SMD keep | drop |
| --- | --: | --: | --: | --- |
| ALT | 62.0% | 64.8% | -0.058 | withheld |
| AST | 62.0% | 64.8% | -0.058 | withheld |
| Platelets | 89.5% | 88.3% | +0.039 | withheld |
| Triglycerides | 10.5% | 9.7% | +0.026 | withheld |
| HDL | 4.7% | 5.2% | -0.023 | withheld |
| HbA1c | 7.3% | 9.4% | -0.079 | 7.3% / 9.5%; SMD -0.080 |
| Glucose | 89.1% | 88.1% | +0.032 | 89.1% / 88.1%; SMD +0.033 |
| Albumin | 44.5% | 47.5% | -0.062 | withheld |
| Bilirubin total | 61.4% | 64.3% | -0.061 | withheld |
| Alkaline phosphatase | 61.4% | 64.3% | -0.061 | withheld |

*Source: `G4` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`; keep values equal `docs/aim1a_crosstab.md`, Step 2.*

## 4. The chart-review sample

Four hundred admissions were drawn at random within the four cells of the primary definition: 80 code+/note+, 150 code−/note+, 70 code+/note− and 100 code−/note−. Each chart stands for 62.8375, 151.9933, 10.1857 and 3,454.53 admissions respectively. 100 charts are assigned to both of 2 reviewers and 300 to one, 500 adjudications in all.

*Source: `docs/run_2026-09-19/results/integrity_gate.json`, `reviewer_assignment.json`.*

**D-01 and the sample.** The cells above are the cells under the current code set. With 571.9 removed, 0 sampled charts move from code+/note+ to code−/note+ and <11 move from code+/note− to code−/note−. No chart's weight changes under either option: each keeps the weight of the cell it was drawn from.

*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`; `docs/sensitivity_5719_v2.md`.*

**What a reviewer will have.** A discharge summary is available for 89.25% of the 400 charts, any radiology report for 95.75%, a liver-inclusive imaging report for 60.5%, in-admission laboratory values for 86.25% and medication orders for 92.5%. A dry run on 18 December 2026 produced all 420 packets (400 sample, 20 practice) with no error.

*Source: `docs/run_2026-09-19/results/packet_feasibility.json` (`sample_overall`); `docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json`.*

## 5. What the sample can resolve (design stage; simulated, no patient data)

Across the 15 design scenarios the true under-capture would lie between ⟦D-01 · keep 76.91 to 88.35% · drop 77.03 to 88.41%⟧. If the true rate of positives in the code−/note− cell is zero, the 95% interval averages ⟦D-01 · keep 1.88 to 3.74 · drop 1.86 to 3.72⟧ points wide. At one to five per 100 it averages ⟦D-01 · keep 5.24 to 10.41 · drop 5.20 to 10.37⟧ points, because each chart in that cell stands for 3,454.53 admissions: one more positive there moves the estimate by ⟦D-01 · keep 0.85 to 3.10 · drop 0.84 to 3.10⟧ points. At one true positive per 100 in that cell the bootstrap interval covered the truth in only ⟦D-01 · keep 63.2 to 65.1% · drop 62.6 to 67.4%⟧ of simulations; at three or more, ⟦D-01 · keep 91.5 to 92.8% · drop 90.5 to 93.5%⟧.

*Sources: keep, `docs/run_2026-09-19/results/aim1a_precision_forecast.json`. Drop, `G5` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`: the domain estimator on the drawn design, design weights kept, with k code+/note− charts in the code−/note− domain. The sample's own k is below 11, so each drop figure is the range over k = 1 to 10 and k cannot be read back from it. The drop truth counts the 12 and 28 reclassified population admissions at their own cells' rates. Note-rule PPV and sensitivity do not involve the code axis and are the same under both. This run's own keep simulation (other random draws) is in the same file and agrees with the published figures within Monte Carlo error.*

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
- The estimator now has a domain path (run_2026-12-18b, Phase 1): the drop version of sentences 2, 3, 6, 7, 8 and 11 is computed with `--domain` and a file giving each chart's cell under drop. Each chart keeps its design weight.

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

## 9. D-01 numbers: what is now both ways

Yesterday's draft listed six groups of numbers that existed under the current code set only. All six are now computed under both code sets (`docs/run_2026-12-18b/results/phase2_d01_both_ways.json`), and every keep value was checked against the value already published. Where a drop value is withheld, the reason is a count below 11, and the range from public numbers is given:

| group | where in this draft | drop values written | drop values given as a range |
| --- | --- | --- | --- |
| code-positive before the note restriction; the differential fall; discharge-only code-positive | section 1 | discharge-only count | pre-restriction count, fall |
| patient-level cross-tabulation | section 2 | none | both shares |
| sensitivity variants of the share | section 2 | discharge-only | hedged, liver imaging, the three etiology variants |
| descriptive comparison; the coded note-negative cell | section 3 | continuous measures, SMDs, two availability rows, discharge-summary share, code position | binary percentages where the 12 or 28 admissions that change group would be recoverable (withheld, no range) |
| design-stage precision | section 5 | true under-capture | simulated widths, shifts, coverage (range over k = 1 to 10) |
| code-positive by partition; GOLD_HOLDOUT by cell | section 10 | DEV | GOLD_HOLDOUT and TEST counts (withheld); GOLD_HOLDOUT shares (range) |

## 10. Modelling partitions

| partition | code-positive, keep | code-positive, drop |
| --- | --: | --: |
| GOLD_HOLDOUT | 479 | withheld |
| TEST | 1,015 | withheld |
| DEV | 4,246 | 4,217 |

GOLD_HOLDOUT by sampling cell under definition (b), keep: code+/note+ 387, code−/note+ 774, code+/note− 92, code−/note− 1,612. Under drop, fewer than 11 admissions move in each direction; the cells are withheld and the GOLD_HOLDOUT share with no code lies between 66.75% and 67.53% (keep 66.67%).

*Source: `G6` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`; keep values equal `docs/manuscript_results_skeleton.md` Table 1b. Two partition counts are withheld, not one, so that neither follows from the public total of 40. Counts of the partition file and the frame only; no GOLD_HOLDOUT outcome, label or prediction was read.*

