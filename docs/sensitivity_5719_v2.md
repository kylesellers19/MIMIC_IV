# Sensitivity — ICD-9 571.9 treated as a domain of the drawn sample (v2, run_2026-12-18)

Produced by `docs/run_2026-12-18/scripts/phase1_domain_estimate.py` and `phase1_render.py`; every number below is read from `docs/run_2026-12-18/results/phase1_domain_5719.json`. `docs/sensitivity_5719.md` (v1, 19 September) is not edited and not withdrawn; this page stands beside it. **The primary definition is unchanged and D-01 is not decided here.** The options are in `docs/run_2026-12-18/D-01_decision_memo.md`.

Counts from 1 to 10 are written `<11`. Where a figure would give such a count back by subtraction it is written *withheld*. Withheld values were computed in memory and are stored nowhere.

## 1. What v1 did with the sample, and why that does not hold

- **The design.** The 400 charts were drawn once (seed 20260818, `scripts/aim1a_report.py`), stratified by the four cells of definition (b) with the current code set. Sizes 80 / 150 / 70 / 100 for A / B / C / D. A chart's inclusion probability is its stratum's n ÷ N, and its design weight is N ÷ n. Both were fixed at the draw.
- **What v1 computed.** Its "revised allocation and weights" table moved the reclassified charts into their new cells and set weight = new population ÷ new sample size.
- **Why that is wrong for these charts.** That is the weight they would carry if the sample had been drawn with the 571.9-removed cells as strata. It was not. A chart drawn from code+/note− was drawn at a rate of 1 in 10.2. A chart drawn from code−/note− was drawn at 1 in 3,454.5. Pooling the two under one weight treats the first kind as if it were the second.
- **Size of the error per chart.** With between 1 and 10 charts reclassified, the pooled weight for code−/note− lies in the range 3,140.7–3,420.6. That is 308 to 336 times the weight the chart was drawn with. The reclassified charts stand for 28 admissions in the population (the C→D movers under definition (b)).
- **Where it would have shown.** Not in the 2×2, which is a census. It would have shown in the adjudicated estimate, where each chart's label is multiplied by its weight (section 5).

## 2. The domain estimate

Every sampled chart keeps the design weight it was drawn with. Dropping 571.9 changes only which domain a chart is counted in.

- Domain total: N̂(domain) = Σ wᵢ · 1[chart i is in the domain], summed over the 400 charts.
- Any share is a ratio of two such totals. With adjudicated labels yᵢ, under-capture is Σ wᵢ yᵢ 1[code-negative] ÷ Σ wᵢ yᵢ, where "code-negative" is evaluated under whichever code set is being reported.
- Weights changed by the reclassification: 0. The weights still sum to the population (373,992).
- Variance: stratified subject-cluster: subjects resampled within design stratum, design weights unchanged; 500 replicates, seed 20260919.

## 3. Recovery and corroboration shares, both ways, four definitional variants (population)

Recovery share = B ÷ (A + B). Corroboration share = A ÷ (A + C). These are census quantities over the 373,992 admissions (161,119 subjects); the sample is not needed for them. Intervals: subject-cluster bootstrap, 500 replicates, seed 20260919, 95% percentile, as in `scripts/run1110_common.py`.

Admissions code-positive solely through 571.9: 40. Code-positive: 5,740 now, 5,700 with 571.9 removed.

| definition | code set | A code+/note+ | B code−/note+ | C code+/note− | D code−/note− | recovery % (95% CI) | corroboration % (95% CI) |
| --- | --- | --: | --: | --: | --: | --: | --: |
| (a) v1.1.0 inpatient | current | 4,805 | 13,612 | 935 | 354,640 | 73.91 (72.92–74.83) | 83.71 (82.70–84.80) |
| (a) v1.1.0 inpatient | 571.9 removed | withheld | withheld | withheld | withheld | withheld | withheld |
| (a) v1.1.0 inpatient | 571.9 removed, range implied by public numbers | 4,795–4,804 | 13,613–13,622 | 896–905 | 354,670–354,679 | 73.92–73.96 | 84.12–84.28 |
| (b) PRIMARY -365/+30 | current | 5,027 | 22,799 | 713 | 345,453 | 81.93 (81.22–82.66) | 87.58 (86.61–88.55) |
| (b) PRIMARY -365/+30 | 571.9 removed | 5,015 | 22,811 | 685 | 345,481 | 81.98 (81.26–82.69) | 87.98 (87.06–88.94) |
| (c) -90/+30 | current | 4,908 | 17,851 | 832 | 350,401 | 78.43 (77.55–79.25) | 85.51 (84.57–86.53) |
| (c) -90/+30 | 571.9 removed | withheld | withheld | withheld | withheld | withheld | withheld |
| (c) -90/+30 | 571.9 removed, range implied by public numbers | 4,898–4,907 | 17,852–17,861 | 793–802 | 350,431–350,440 | 78.44–78.48 | 85.93–86.09 |
| (d) v1.0.0 inpatient | current | 4,850 | 22,443 | 890 | 345,809 | 82.23 (81.49–82.91) | 84.49 (83.48–85.60) |
| (d) v1.0.0 inpatient | 571.9 removed | withheld | withheld | withheld | withheld | withheld | withheld |
| (d) v1.0.0 inpatient | 571.9 removed, range implied by public numbers | 4,840–4,849 | 22,444–22,453 | 851–860 | 345,839–345,848 | 82.23–82.27 | 84.91–85.07 |

Paired difference under definition (b), 571.9 removed minus current: recovery +0.05 points (0.02–0.07); corroboration +0.40 points (0.26–0.60).

Solely-571.9 admissions by the cell they leave:

| definition | from A (to B) | from C (to D) |
| --- | --: | --: |
| (a) v1.1.0 inpatient | <11 | withheld |
| (b) PRIMARY -365/+30 | 12 | 28 |
| (c) -90/+30 | <11 | withheld |
| (d) v1.0.0 inpatient | <11 | withheld |

### The rows marked withheld in v1

- **Filled in:** none.
- **Still suppressed:** (a) v1.1.0 inpatient, (c) -90/+30, (d) v1.0.0 inpatient.
- **Why.** In each of these, fewer than 11 of the solely-571.9 admissions are note-positive. Cells A and B of the removed row differ from the public current row by exactly that count. Cells C and D differ by 40 minus that count, and 40 is public. So no cell, share or interval of the removed row can be published without giving the count back.
- **What can be said.** The count is between 1 and 10, so each removed row lies in the range shown, which uses public numbers only. The ranges are at most 0.04 points wide for the recovery share and 0.16 points wide for the corroboration share.

## 4. The 400 charts under the domain approach

- Sampled charts that change cell if 571.9 is removed (definition b): A→B 0; C→D <11.
- Design weights, unchanged under either code set:

| design stratum | charts | design weight |
| --- | --: | --: |
| code+/note+ | 80 | 62.8375 |
| code−/note+ | 150 | 151.9933 |
| code+/note− | 70 | 10.1857 |
| code−/note− | 100 | 3,454.5300 |

- The stored stratum and weight of every chart match definition (b) with the current code set: yes.
- Sampled charts beyond the first from the same subject: <11.

**Sample-based estimates of the same shares.** These check the weights; they add nothing to section 3, which is exact.

| definition | code set | recovery % (HT, design weights) | corroboration % (HT, design weights) |
| --- | --- | --: | --: |
| (a) v1.1.0 inpatient | current | withheld | withheld |
| (a) v1.1.0 inpatient | 571.9 removed | withheld | withheld |
| (b) PRIMARY -365/+30 | current | 81.93 | 87.58 |
| (b) PRIMARY -365/+30 | 571.9 removed | 81.93 | withheld |
| (c) -90/+30 | current | withheld | withheld |
| (c) -90/+30 | 571.9 removed | withheld | withheld |
| (d) v1.0.0 inpatient | current | withheld | withheld |
| (d) v1.0.0 inpatient | 571.9 removed | withheld | withheld |

- Written: 3 of 16. Withheld: 13.
- **Rule applied.** A sample-based estimate is written only if every design stratum that contributes a chart to it splits across the four cells with no count from 1 to 10. Definitions (a), (c) and (d) cut the design strata into pieces of fewer than 11 charts, so all of their sample-based estimates are withheld.
- **Definition (b), recovery.** The same under both code sets, because no sampled chart moves into B. The census value with 571.9 removed is 81.98: the 12 admissions that move from A to B in the population have no sampled representative.
- **Definition (b), corroboration with 571.9 removed.** Withheld. Public numbers alone place it in the range 87.73–89.16; the census value is 87.98.
- **Intervals.** Not written for any sample-based estimate. Stratum totals are fixed by the design, so the only bootstrap variation comes from the fewer than 11 charts that share a subject.

## 5. What the domain approach leaves D-01 able to move in the adjudicated estimates

Nothing has been adjudicated. The statements below follow from the estimator's form and from public numbers; the ranges are over the 15 design scenarios of docs/aim1a_precision_forecast.md (weighted adjudicated-positive total in the range 22,231–44,064 admissions).

- **Note-rule PPV and sensitivity.** Neither involves the code axis. With design weights kept they are identical under both code sets.
- **Under-capture.** Removing 571.9 changes it by the summed design weights of the sampled reclassified charts that are adjudicated positive, divided by the weighted positive total. The change is never negative.
  - Per reclassified chart adjudicated positive: 0.023–0.046 points.
  - Largest change the drawn sample can produce (every reclassified chart positive, at most 10 of them): 0.23–0.46 points.
  - Largest change in the population (all 40 solely-571.9 admissions positive): 0.09–0.18 points.
- **The same chart under v1's pooled weight.** One reclassified chart adjudicated positive would count as 3,140.7–3,420.6 admissions, which is 7.1–15.4% of the weighted positive total. Under its design weight it counts as 10.2 admissions, 0.023–0.046% of that total. v1's pooled weight would also have lowered the weight of all 100 code−/note− charts. That moves the note rule's sensitivity, a quantity the code set cannot logically affect.

## 6. Does the domain approach remove the need to settle D-01 before adjudication?

**For the weights and the sample: yes, it removes it.** **For what the manuscript may call primary: no, it only reduces it to one item.**

What no longer depends on D-01:

- **Weights.** They are a property of the draw, not of the code set. Neither option changes any chart's weight.
- **The sample.** No chart is added, removed or redrawn under either option.
- **What reviewers see.** Packets strip ICD codes and cell membership (`docs/adjudication/packet_specification.md:18`). The reviewer assignment and the double-review flags are set by design stratum (`scripts/assign_reviewers.py`). None of it changes.
- **Order of events.** Both versions of every adjudicated estimate can be computed after review from the same 400 labels. Removing 571.9 after review is a re-tabulation by domain, not a post-hoc reweighting.

What still depends on the definition being fixed in advance:

1. **Which code set is named primary.** This is a statement of pre-specification, not an input to the estimator. The plan as it stands names the current set primary and the removal a sensitivity analysis (`docs/analysis_plan_prespecified.md:33`, S7; `:55`, amendment (a)). If that stays, nothing further has to be fixed. If the removal is to become primary, the amendment that says so is dated either before or after adjudicated results exist, and the manuscript has to say which.
2. **Precision under the removed definition.** The allocation was chosen for the current cells. With 571.9 removed, the reporting cells code−/note+ and code−/note− contain charts with very different design weights, and the 12 population admissions that move from A to B have no sampled chart. This cannot be changed after the draw under either option; its size is bounded in section 5.
3. **The estimator code.** `scripts/aim1a_estimator.py:365` takes one weight per cell and its bootstrap resamples within cells. As written it cannot compute a domain estimate in which charts of one reporting cell carry different weights. That is a code change with tests, outside this run. No adjudication input waits on it.

Documents that still state D-01 blocks the start of adjudication because of the weights (not edited by this run): `docs/sensitivity_5719.md` ("What this means"), `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md` (D-01, "Blocked until decided"), `docs/run_2026-11-10/DECISIONS_FOR_KYLE.md:238` and `:252`, `docs/tripod_ai_checklist.md:122`, `README.md:318`, `docs/run_2026-09-19/phase10_drafts_notes.md:79`.
