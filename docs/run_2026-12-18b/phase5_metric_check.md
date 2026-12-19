# Phase 5 — results skeleton against the draft metric list of amendment (t)

2026-12-18, run `docs/run_2026-12-18b/`. Read-only. Draft list: `docs/run_2026-12-18b/amendment_t_DRAFT.md` (308 rows). Skeleton: `docs/manuscript_results_skeleton.md` (SK), read as the working copy on 2026-12-18. That working copy carries uncommitted in-line edits made on 2026-12-18 at lines 191, 197, 225, 227, 251, 279, 310 and 502, so its line numbers equal those at HEAD `b12c57d` (`git diff -U0`). Abbreviations are those of the draft's legend. No script was run and no number was recomputed.

**Counts.** Direction (i), Aim 1b metrics in the skeleton that are not draft rows: **8** items (section 1). Of these, 5 are comparisons derived from draft rows and 3 are not performance metrics. Direction (ii), draft rows with no counterpart in the skeleton: **178** of 308 (section 3). A further **39** draft rows appear in the skeleton only partly, for example for some model rows or as a pending statement (section 4). **91** appear in full (section 5).

---

## 1. Direction (i) — in the skeleton, not a row of the draft list

| # | Skeleton line | Metric or quantity | Relation to the draft |
| --: | --- | --- | --- |
| i-1 | SK:223 | DEV out-of-fold AUROC "agree with TEST to within about 0.01" | a DEV-minus-TEST comparison; the draft has the two levels (S.A1, S.B1), not their difference |
| i-2 | SK:249, :275, :371 (also MD:190, :204) | between-feature-set AUROC point differences: FS-AVAIL 0.812 vs FS-B 0.787; FS-A minus FS-B 0.070 (full TEST) and 0.016 (imaging-observed) | arithmetic on point estimates of S.B1 and S.F1; the only paired FS-A minus FS-B difference in a results file is on the notes subsample (S.K13, FJ:218-240) |
| i-3 | SK:373 (also MD:268) | S14 fusion minus `cat\|FS-A\|U`, +0.006 AUROC; primary fusion 0.853 against 0.854 | point arithmetic; the paired version is draft row F.K11, never computed |
| i-4 | SK:375 (also MD:203) | AUROC and AUPRC "unchanged to three decimals" between W and C | a comparison of draft rows S.B1/S.B2 across variants |
| i-5 | SK:279, :376 | "AUROC broadly similar across strata" | a qualitative summary of S.D1 |
| i-6 | SK:225, :283 | tuning runtime (3,953 s); encoder pilot throughput (s per admission, tokens per second, budget ceiling); arm runtime (301 s) | compute quantities, not performance metrics |
| i-7 | SK:285 | encoder coverage (84.8% of the subsample) | coverage, not a performance metric |
| i-8 | SK:343-354 | lock audit: rows scored, columns, hashes, files | audit trail, not a performance metric (SK:341) |

### 1b. Skeleton metrics outside the Aim 1b arms (outside the scope of amendment t; not counted above)

Cohort counts (SK:19-29) and partition prevalence (SK:42-46). Recovery and corroboration shares (SK:56-61, :71-80, :84). Imaging rates and SMDs (SK:88). Stratum recovery and corroboration shares with intervals, and SMDs (SK:100-159). Adjusted odds ratios (SK:163). Level-2 weighted PPV by stratum (SK:165, :450). Under-capture, note-rule PPV and sensitivity, ICD PPV (SK:417-422). Kappas and minutes per chart (SK:430-437). Secondary adjudicated analyses (SK:443-450). Language-model counts, agreement and stability (SK:464-498, :513-524). Table 7 measures (SK:532-676).

---

## 2. How the matching was done

Each draft row was matched to the skeleton line that carries the same metric, level, subset and arm. "Present" means all model rows of the draft row are in the skeleton. "Partial" means some of the model rows, a summary only, or a pending or descriptive statement. "Absent" means no such statement is found. The classification is in the last column of each table.

---

## 3. Direction (ii) — draft rows absent from the skeleton (178)

By status: computed and reported elsewhere 62; computed, results JSON only 24; never computed 92. All amendment (q) rows are here. At HEAD the skeleton does not mention the hierarchical fusion. The working copy of SK:310 adds one sentence pointing to `docs/aim1b_hier_fusion.md` and `docs/aim1b_hier_fusion_S23.md`, with no metric. The amendment (j) code-negative rows and AUPRC differences are also here. The working copy of SK:502 says they are in `docs/aim1b_llm_label.md` and not in Table 6e.

| ID | Arm | Level · subset | Metric | Status in draft | Skeleton |
| --- | --- | --- | --- | --- | --- |
| S.A2 | Structured | DEV out-of-fold · all DEV (n 296,003) | AUPRC | Computed, reported | absent |
| S.A3 | Structured | DEV out-of-fold · all DEV (n 296,003) | Brier score | Computed, reported | absent |
| S.A4 | Structured | DEV out-of-fold · all DEV (n 296,003) | log loss | Never computed | absent |
| S.A5 | Structured | DEV out-of-fold · all DEV (n 296,003) | calibration intercept | Computed, reported | absent |
| S.A6 | Structured | DEV out-of-fold · all DEV (n 296,003) | calibration slope | Computed, reported | absent |
| S.A7 | Structured | DEV out-of-fold · all DEV (n 296,003) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| S.A8 | Structured | DEV out-of-fold · all DEV (n 296,003) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.B4 | Structured | TEST · all TEST (n 75,124) | log loss | Never computed | absent |
| S.B8 | Structured | TEST · all TEST (n 75,124) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.C3 | Structured | TEST · code-negative (n 74,109) | Brier score | Computed, reported | absent |
| S.C4 | Structured | TEST · code-negative (n 74,109) | log loss | Never computed | absent |
| S.C5 | Structured | TEST · code-negative (n 74,109) | calibration intercept | Computed, results JSON only | absent |
| S.C6 | Structured | TEST · code-negative (n 74,109) | calibration slope | Computed, results JSON only | absent |
| S.C7 | Structured | TEST · code-negative (n 74,109) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| S.C8 | Structured | TEST · code-negative (n 74,109) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.D2 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | AUPRC | Computed, reported | absent |
| S.D3 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | Brier score | Computed, reported | absent |
| S.D4 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | log loss | Never computed | absent |
| S.D7 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| S.D8 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.E1 | Structured | TEST · subgroups | all metrics | Never computed | absent |
| S.E3 | Structured | TEST · subgroup by laboratory availability | all metrics | Never computed | absent |
| S.F3 | Structured | TEST · imaging-observed population (n 27,602) | Brier score | Computed, reported | absent |
| S.F4 | Structured | TEST · imaging-observed population (n 27,602) | log loss | Never computed | absent |
| S.F8 | Structured | TEST · imaging-observed population (n 27,602) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.F9 | Structured | DEV out-of-fold · imaging-observed population | all metrics | Never computed | absent |
| S.H4 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | log loss | Never computed | absent |
| S.H7 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| S.H8 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | 95% interval, calibration intercept/slope | Never computed | absent |
| S.I3 | Structured | TEST · notes subsample, code-negative (n 6,057) | Brier score | Computed, results JSON only | absent |
| S.I4 | Structured | TEST · notes subsample, code-negative (n 6,057) | log loss | Never computed | absent |
| S.I5 | Structured | TEST · notes subsample, code-negative (n 6,057) | calibration intercept | Computed, results JSON only | absent |
| S.I6 | Structured | TEST · notes subsample, code-negative (n 6,057) | calibration slope | Computed, results JSON only | absent |
| S.I7 | Structured | TEST · notes subsample, code-negative (n 6,057) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| S.I8 | Structured | TEST · notes subsample, code-negative (n 6,057) | 95% interval, calibration intercept/slope | Never computed | absent |
| S.J1c | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, all (n 6,164) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| S.J1e | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, all (n 6,164) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| S.J2a | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, code-negative (n 6,057) | AUROC under each label | Computed, reported | absent |
| S.J2b | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, code-negative (n 6,057) | AUPRC under each label | Computed, reported | absent |
| S.J2c | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, code-negative (n 6,057) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| S.J2d | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, code-negative (n 6,057) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | absent |
| S.J2e | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, code-negative (n 6,057) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| S.J3 | Structured | TEST, LLM label (amendment j) · both subsets | Brier, log loss, calibration under the LLM label | Never computed | absent |
| S.K7 | Structured | operating point · all | operating-point measures | Never computed | absent |
| S.K12 | Structured | TEST · all | calibration plot by decile of predicted risk | Computed, reported | absent |
| S.K16 | Structured | operating point · all | operating point against chart review | Never computed | absent |
| S.G3 | Structured | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| S.G5 | Structured | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |
| T.A1 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | AUROC | Computed, reported | absent |
| T.A3 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | Brier score | Computed, reported | absent |
| T.A4 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | log loss | Never computed | absent |
| T.A5 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | calibration intercept | Computed, reported | absent |
| T.A6 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | calibration slope | Computed, reported | absent |
| T.A7 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| T.A8 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | 95% interval, calibration intercept/slope | Never computed | absent |
| T.B4 | TF-IDF | TEST · notes subsample TEST (n 6,164) | log loss | Never computed | absent |
| T.B8 | TF-IDF | TEST · notes subsample TEST (n 6,164) | 95% interval, calibration intercept/slope | Never computed | absent |
| T.C3 | TF-IDF | TEST · code-negative (n 6,057) | Brier score | Computed, results JSON only | absent |
| T.C4 | TF-IDF | TEST · code-negative (n 6,057) | log loss | Never computed | absent |
| T.C5 | TF-IDF | TEST · code-negative (n 6,057) | calibration intercept | Computed, results JSON only | absent |
| T.C6 | TF-IDF | TEST · code-negative (n 6,057) | calibration slope | Computed, results JSON only | absent |
| T.C7 | TF-IDF | TEST · code-negative (n 6,057) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| T.C8 | TF-IDF | TEST · code-negative (n 6,057) | 95% interval, calibration intercept/slope | Never computed | absent |
| T.J1c | TF-IDF | TEST, LLM label and rule label (amendment j) · all (n 6,164) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| T.J1e | TF-IDF | TEST, LLM label and rule label (amendment j) · all (n 6,164) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| T.J2a | TF-IDF | TEST, LLM label and rule label (amendment j) · code-negative (n 6,057) | AUROC under each label | Computed, reported | absent |
| T.J2b | TF-IDF | TEST, LLM label and rule label (amendment j) · code-negative (n 6,057) | AUPRC under each label | Computed, reported | absent |
| T.J2c | TF-IDF | TEST, LLM label and rule label (amendment j) · code-negative (n 6,057) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| T.J2d | TF-IDF | TEST, LLM label and rule label (amendment j) · code-negative (n 6,057) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | absent |
| T.J2e | TF-IDF | TEST, LLM label and rule label (amendment j) · code-negative (n 6,057) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| T.J3 | TF-IDF | TEST, LLM label (amendment j) · both subsets | all metrics | Never computed | absent |
| T.K6 | TF-IDF | operating point · all | operating-point measures | Never computed | absent |
| T.G3 | TF-IDF | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| T.G5 | TF-IDF | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |
| E.A3 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | Brier score | Computed, reported | absent |
| E.A4 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | log loss | Never computed | absent |
| E.A5 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | calibration intercept | Computed, reported | absent |
| E.A6 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | calibration slope | Computed, reported | absent |
| E.A7 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| E.A8 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | 95% interval, calibration intercept/slope | Never computed | absent |
| E.B4 | Embedding heads | TEST · embedded TEST (n 5,108) | log loss | Never computed | absent |
| E.B8 | Embedding heads | TEST · embedded TEST (n 5,108) | 95% interval, calibration intercept/slope | Never computed | absent |
| E.C3 | Embedding heads | TEST · code-negative (n 5,016) | Brier score | Computed, results JSON only | absent |
| E.C4 | Embedding heads | TEST · code-negative (n 5,016) | log loss | Never computed | absent |
| E.C5 | Embedding heads | TEST · code-negative (n 5,016) | calibration intercept | Computed, results JSON only | absent |
| E.C6 | Embedding heads | TEST · code-negative (n 5,016) | calibration slope | Computed, results JSON only | absent |
| E.C7 | Embedding heads | TEST · code-negative (n 5,016) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| E.C8 | Embedding heads | TEST · code-negative (n 5,016) | 95% interval, calibration intercept/slope | Never computed | absent |
| E.D2 | Embedding heads | all levels · text variant U | all metrics | Never computed | absent |
| E.D3 | Embedding heads | all levels · weighted and prior-corrected variants | all metrics | Never computed | absent |
| E.J1c | Embedding heads | TEST, LLM label and rule label (amendment j) · all (n 5,108) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| E.J1e | Embedding heads | TEST, LLM label and rule label (amendment j) · all (n 5,108) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| E.J2a | Embedding heads | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | AUROC under each label | Computed, reported | absent |
| E.J2b | Embedding heads | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | AUPRC under each label | Computed, reported | absent |
| E.J2c | Embedding heads | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| E.J2d | Embedding heads | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | absent |
| E.J2e | Embedding heads | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| E.J3 | Embedding heads | TEST, LLM label (amendment j) · both subsets | all metrics | Never computed | absent |
| E.K2 | Embedding heads | TEST, notes subsample · all | paired differences | Never computed | absent |
| E.K3 | Embedding heads | GOLD_HOLDOUT, within the adjudicated charts · repeated subject-level CV | weighted AUROC, AUPRC across repeats | Never computed | absent |
| E.K4 | Embedding heads | operating point · all | operating-point measures | Never computed | absent |
| E.G3 | Embedding heads | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| E.G5 | Embedding heads | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |
| A.A3 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | Brier score | Computed, reported | absent |
| A.A4 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | log loss | Never computed | absent |
| A.A5 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | calibration intercept | Computed, reported | absent |
| A.A6 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | calibration slope | Computed, reported | absent |
| A.A7 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| A.A8 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | 95% interval, calibration intercept/slope | Never computed | absent |
| A.B4 | Notes-augmented | TEST · embedded TEST (n 5,108) | log loss | Never computed | absent |
| A.B8 | Notes-augmented | TEST · embedded TEST (n 5,108) | 95% interval, calibration intercept/slope | Never computed | absent |
| A.C3 | Notes-augmented | TEST · code-negative (n 5,016) | Brier score | Computed, results JSON only | absent |
| A.C4 | Notes-augmented | TEST · code-negative (n 5,016) | log loss | Never computed | absent |
| A.C5 | Notes-augmented | TEST · code-negative (n 5,016) | calibration intercept | Computed, results JSON only | absent |
| A.C6 | Notes-augmented | TEST · code-negative (n 5,016) | calibration slope | Computed, results JSON only | absent |
| A.C7 | Notes-augmented | TEST · code-negative (n 5,016) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| A.C8 | Notes-augmented | TEST · code-negative (n 5,016) | 95% interval, calibration intercept/slope | Never computed | absent |
| A.J1c | Notes-augmented | TEST, LLM label and rule label (amendment j) · all (n 5,108) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| A.J1e | Notes-augmented | TEST, LLM label and rule label (amendment j) · all (n 5,108) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| A.J2a | Notes-augmented | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | AUROC under each label | Computed, reported | absent |
| A.J2b | Notes-augmented | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | AUPRC under each label | Computed, reported | absent |
| A.J2c | Notes-augmented | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | 95% interval, AUROC/AUPRC under each label | Computed, reported | absent |
| A.J2d | Notes-augmented | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | absent |
| A.J2e | Notes-augmented | TEST, LLM label and rule label (amendment j) · code-negative (n 5,016) | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | absent |
| A.J3 | Notes-augmented | TEST, LLM label (amendment j) · both subsets | all metrics | Never computed | absent |
| A.K4 | Notes-augmented | operating point · all | operating-point measures | Never computed | absent |
| A.G3 | Notes-augmented | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| A.G5 | Notes-augmented | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |
| F.A1 | Stacked fusion | DEV out-of-fold · notes subsample DEV | all metrics | Never computed | absent |
| F.B4 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | log loss | Computed, reported | absent |
| F.B7 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| F.B8 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | 95% interval, calibration intercept/slope | Never computed | absent |
| F.C3 | Stacked fusion | TEST · code-negative (n 6,057) | Brier score | Computed, results JSON only | absent |
| F.C4 | Stacked fusion | TEST · code-negative (n 6,057) | log loss | Computed, results JSON only | absent |
| F.C5 | Stacked fusion | TEST · code-negative (n 6,057) | calibration intercept | Computed, results JSON only | absent |
| F.C6 | Stacked fusion | TEST · code-negative (n 6,057) | calibration slope | Computed, results JSON only | absent |
| F.C7 | Stacked fusion | TEST · code-negative (n 6,057) | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| F.C8 | Stacked fusion | TEST · code-negative (n 6,057) | 95% interval, calibration intercept/slope | Never computed | absent |
| F.D2 | Stacked fusion | TEST · 8 availability strata (refit) | calibration in the large (observed rate, mean predicted) | Computed, reported | absent |
| F.D3 | Stacked fusion | TEST, LLM label (amendment j) · both subsets | all metrics | Never computed | absent |
| F.K2 | Stacked fusion | DEV fit · all | Layer-1 coefficients of the refit | Computed, results JSON only | absent |
| F.K12 | Stacked fusion | TEST · code-negative | paired differences | Never computed | absent |
| F.K13 | Stacked fusion | TEST · all | 95% intervals for the arm's own AUROC/AUPRC/Brier/calibration | Never computed | absent |
| F.K14 | Stacked fusion | operating point · all | operating-point measures | Never computed | absent |
| F.G3 | Stacked fusion | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| F.G5 | Stacked fusion | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |
| H.A1 | Hierarchical Bayesian fusion | DEV · notes subsample DEV | all performance metrics | Never computed | absent |
| H.B1 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | AUROC | Computed, reported | absent |
| H.B2 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | AUPRC | Computed, reported | absent |
| H.B3 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | Brier score | Computed, reported | absent |
| H.B4 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | log loss | Computed, reported | absent |
| H.B5 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | calibration intercept | Computed, reported | absent |
| H.B6 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | calibration slope | Computed, reported | absent |
| H.B7 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| H.B8 | Hierarchical Bayesian fusion | TEST · notes subsample TEST | 95% interval, calibration intercept/slope | Never computed | absent |
| H.C1 | Hierarchical Bayesian fusion | TEST · code-negative | AUROC | Computed, reported | absent |
| H.C2 | Hierarchical Bayesian fusion | TEST · code-negative | AUPRC | Computed, results JSON only | absent |
| H.C3 | Hierarchical Bayesian fusion | TEST · code-negative | Brier score | Computed, results JSON only | absent |
| H.C4 | Hierarchical Bayesian fusion | TEST · code-negative | log loss | Computed, results JSON only | absent |
| H.C5 | Hierarchical Bayesian fusion | TEST · code-negative | calibration intercept | Computed, results JSON only | absent |
| H.C6 | Hierarchical Bayesian fusion | TEST · code-negative | calibration slope | Computed, results JSON only | absent |
| H.C7 | Hierarchical Bayesian fusion | TEST · code-negative | 95% interval, AUROC/AUPRC/Brier | Never computed | absent |
| H.C8 | Hierarchical Bayesian fusion | TEST · code-negative | 95% interval, calibration intercept/slope | Never computed | absent |
| H.D1 | Hierarchical Bayesian fusion | TEST · 8 availability strata | calibration in the large (observed rate, mean predicted) | Computed, reported | absent |
| H.D2 | Hierarchical Bayesian fusion | DEV · 8 availability strata | calibration in the large | Never computed | absent |
| H.K1 | Hierarchical Bayesian fusion | DEV fit · all | convergence diagnostics (split R̂, ESS, divergences per attempt) | Computed, reported | absent |
| H.K2 | Hierarchical Bayesian fusion | DEV fit · 8 strata | posterior weights by stratum, μ and τ | Computed, reported | absent |
| H.K3 | Hierarchical Bayesian fusion | TEST · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | absent |
| H.K4 | Hierarchical Bayesian fusion | TEST · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | absent |
| H.K5 | Hierarchical Bayesian fusion | TEST · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | absent |
| H.K6 | Hierarchical Bayesian fusion | TEST · all | paired Δlog loss, Δcalibration intercept, Δcalibration slope | Never computed | absent |
| H.K7 | Hierarchical Bayesian fusion | TEST · code-negative | paired differences | Never computed | absent |
| H.K8 | Hierarchical Bayesian fusion | TEST · all | paired differences | Never computed | absent |
| H.K9 | Hierarchical Bayesian fusion | TEST · all and code-negative | 95% intervals for the arm's own measures | Never computed | absent |
| H.K10 | Hierarchical Bayesian fusion | TEST, LLM label (amendment j) · both subsets | all metrics | Never computed | absent |
| H.K11 | Hierarchical Bayesian fusion | operating point · all | operating-point measures | Never computed | absent |
| H.G3 | Hierarchical Bayesian fusion | GOLD_HOLDOUT vs chart review · silver label on the same charts | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed | absent |
| H.G5 | Hierarchical Bayesian fusion | GOLD_HOLDOUT vs chart review · subgroups (harness default insurance, gender; floor 20/20) | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed | absent |

## 4. Draft rows in the skeleton only partly (39)

| ID | Arm | Level · subset | Metric | Status in draft | Skeleton |
| --- | --- | --- | --- | --- | --- |
| S.A1 | Structured | DEV out-of-fold · all DEV (n 296,003) | AUROC | Computed, reported | SK:223 (partial: text only, not tabulated) |
| S.C1 | Structured | TEST · code-negative (n 74,109) | AUROC | Computed, reported | SK:229-237 (partial: 7 U rows of 21) |
| S.C2 | Structured | TEST · code-negative (n 74,109) | AUPRC | Computed, reported | SK:229-237 (partial: 7 U rows of 21) |
| S.D1 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | AUROC | Computed, reported | SK:279 (partial: summary only) |
| S.D5 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | calibration intercept | Computed, reported | SK:279 (partial: summary only) |
| S.D6 | Structured | TEST · subgroups: race, insurance, gender, age band (≥50/≥50) | calibration slope | Computed, reported | SK:279 (partial: summary only) |
| S.E2 | Structured | TEST · subgroup by language | all metrics | Never computed | SK:279 at HEAD says computed (partial); the working copy says no language stratum |
| S.F7 | Structured | TEST · imaging-observed population (n 27,602) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SK:266-273 (partial: no Brier interval) |
| S.J1b | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, all (n 6,164) | AUPRC under each label | Computed, reported | SK:506-508 (partial: no interval) |
| S.K2 | Structured | operating point (DEV threshold; TEST measures) · all | threshold at maximum DEV out-of-fold F1 | Computed, reported | SK:255-260 (partial: FS-AVAIL rows absent) |
| S.K3 | Structured | operating point (DEV threshold; TEST measures) · all | DEV out-of-fold F1 at that threshold | Computed, reported | SK:255-260 (partial: FS-AVAIL rows absent) |
| S.K4 | Structured | operating point (DEV threshold; TEST measures) · all | TEST sensitivity at that threshold | Computed, reported | SK:255-260 (partial: FS-AVAIL rows absent) |
| S.K5 | Structured | operating point (DEV threshold; TEST measures) · all | TEST specificity at that threshold | Computed, reported | SK:255-260 (partial: FS-AVAIL rows absent) |
| S.K6 | Structured | operating point (DEV threshold; TEST measures) · all | TEST PPV at that threshold | Computed, reported | SK:255-260 (partial: FS-AVAIL rows absent) |
| S.K10 | Structured | TEST (20,000-admission sample) · all | mean \|SHAP\|, top 25 features | Computed, reported | SK:239-249 (partial: top 5, FS-AVAIL absent) |
| S.G2 | Structured | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| S.G4 | Structured | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |
| T.A2 | TF-IDF | DEV out-of-fold · notes subsample DEV (n 23,816) | AUPRC | Computed, reported | SK:294 (partial: S unweighted only) |
| T.C1 | TF-IDF | TEST · code-negative (n 6,057) | AUROC | Computed, reported | SK:191 (partial: 3 U rows of 9) |
| T.C2 | TF-IDF | TEST · code-negative (n 6,057) | AUPRC | Computed, reported | SK:191 (partial: 3 U rows of 9) |
| T.D1 | TF-IDF | TEST · equity subgroups | all metrics | Never computed | SK:165, :378 (as pending) |
| T.G2 | TF-IDF | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| T.G4 | TF-IDF | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |
| E.D1 | Embedding heads | TEST · equity subgroups | all metrics | Never computed | SK:165, :378 (as pending) |
| E.G2 | Embedding heads | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| E.G4 | Embedding heads | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |
| A.D1 | Notes-augmented | TEST · equity subgroups | all metrics | Never computed | SK:165, :378 (as pending) |
| A.G2 | Notes-augmented | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| A.G4 | Notes-augmented | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |
| A.G6 | Notes-augmented | GOLD_HOLDOUT vs chart review · recovery zone | paired contrast (H1b-ii) | Never computed | SK:360, :372 (pending) |
| F.D1 | Stacked fusion | TEST · equity subgroups | all metrics | Never computed | SK:165, :378 (as pending) |
| F.K10 | Stacked fusion | TEST · all | paired differences | Never computed | SK:373 (point estimates only) |
| F.K11 | Stacked fusion | TEST · all | paired differences | Never computed | SK:373 (point difference +0.006 only) |
| F.G2 | Stacked fusion | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| F.G4 | Stacked fusion | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |
| F.G6 | Stacked fusion | GOLD_HOLDOUT vs chart review · all charts | paired contrast (H1b-iii) | Never computed | SK:337 (says the harness tests it) |
| H.D3 | Hierarchical Bayesian fusion | TEST · equity subgroups | all metrics | Never computed | SK:165 (pending, for 'fusion arms') |
| H.G2 | Hierarchical Bayesian fusion | GOLD_HOLDOUT vs chart review · recovery zone, code−/note+ charts | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed | SK:360 (partial: contrast named, no measures) |
| H.G4 | Hierarchical Bayesian fusion | GOLD_HOLDOUT vs chart review · silver minus gold | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed | SK:360, :377 (pending) |

## 5. Draft rows present in the skeleton (91)

| ID | Arm | Level · subset | Metric | Status in draft | Skeleton |
| --- | --- | --- | --- | --- | --- |
| S.B1 | Structured | TEST · all TEST (n 75,124) | AUROC | Computed, reported | SK:199-221 |
| S.B2 | Structured | TEST · all TEST (n 75,124) | AUPRC | Computed, reported | SK:199-221 |
| S.B3 | Structured | TEST · all TEST (n 75,124) | Brier score | Computed, reported | SK:199-221 |
| S.B5 | Structured | TEST · all TEST (n 75,124) | calibration intercept | Computed, reported | SK:199-221 |
| S.B6 | Structured | TEST · all TEST (n 75,124) | calibration slope | Computed, reported | SK:199-221 |
| S.B7 | Structured | TEST · all TEST (n 75,124) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SK:199-221 |
| S.F1 | Structured | TEST · imaging-observed population (n 27,602) | AUROC | Computed, reported | SK:266-273 |
| S.F2 | Structured | TEST · imaging-observed population (n 27,602) | AUPRC | Computed, reported | SK:266-273 |
| S.F5 | Structured | TEST · imaging-observed population (n 27,602) | calibration intercept | Computed, reported | SK:266-273 |
| S.F6 | Structured | TEST · imaging-observed population (n 27,602) | calibration slope | Computed, reported | SK:266-273 |
| S.H1 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | AUROC | Computed, reported | SK:317, :319 |
| S.H2 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | AUPRC | Computed, reported | SK:317, :319 |
| S.H3 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | Brier score | Computed, reported | SK:317, :319 |
| S.H5 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | calibration intercept | Computed, reported | SK:317, :319 |
| S.H6 | Structured | TEST · notes subsample (n 6,164), fusion Layer-0 rows | calibration slope | Computed, reported | SK:317, :319 |
| S.I1 | Structured | TEST · notes subsample, code-negative (n 6,057) | AUROC | Computed, reported | SK:317, :319 |
| S.I2 | Structured | TEST · notes subsample, code-negative (n 6,057) | AUPRC | Computed, reported | SK:317, :319 |
| S.J1a | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, all (n 6,164) | AUROC under each label | Computed, reported | SK:506-508 |
| S.J1d | Structured | TEST, LLM label and rule label (amendment j) · notes subsample, all (n 6,164) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | SK:506-508 |
| S.K1 | Structured | DEV out-of-fold (3 tuning folds) · FS-A U | mean AUPRC per configuration (tuning) | Computed, reported | SK:225 |
| S.K8 | Structured | TEST · subgroups | material calibration difference flag (\|Δintercept\| > 0.5 or \|Δslope\| > 0.25) | Computed, reported | SK:279 |
| S.K9 | Structured | TEST · subgroups | counts of stratum rows, estimable rows, flagged rows | Computed, reported | SK:279, :165, :376 |
| S.K11 | Structured | TEST (20,000-admission sample) · all | availability share of the top 25 | Computed, reported | SK:249 |
| S.K13 | Structured | TEST, notes subsample · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | SK:331 |
| S.K14 | Structured | TEST, notes subsample · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | SK:331 |
| S.K15 | Structured | TEST, notes subsample · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | SK:331 |
| S.G1 | Structured | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |
| T.B1 | TF-IDF | TEST · notes subsample TEST (n 6,164) | AUROC | Computed, reported | SK:179-189 |
| T.B2 | TF-IDF | TEST · notes subsample TEST (n 6,164) | AUPRC | Computed, reported | SK:179-189 |
| T.B3 | TF-IDF | TEST · notes subsample TEST (n 6,164) | Brier score | Computed, reported | SK:179-189 |
| T.B5 | TF-IDF | TEST · notes subsample TEST (n 6,164) | calibration intercept | Computed, reported | SK:179-189 |
| T.B6 | TF-IDF | TEST · notes subsample TEST (n 6,164) | calibration slope | Computed, reported | SK:179-189 |
| T.B7 | TF-IDF | TEST · notes subsample TEST (n 6,164) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SK:179-189 |
| T.J1a | TF-IDF | TEST, LLM label and rule label (amendment j) · all (n 6,164) | AUROC under each label | Computed, reported | SK:509 |
| T.J1b | TF-IDF | TEST, LLM label and rule label (amendment j) · all (n 6,164) | AUPRC under each label | Computed, reported | SK:509 |
| T.J1d | TF-IDF | TEST, LLM label and rule label (amendment j) · all (n 6,164) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | SK:509 |
| T.K1 | TF-IDF | full DEV fit · all | top 25 positive and negative coefficients | Computed, reported | SK:193 |
| T.K2 | TF-IDF | TEST, notes subsample · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | SK:332 |
| T.K3 | TF-IDF | TEST, notes subsample · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | SK:332 |
| T.K4 | TF-IDF | TEST, notes subsample · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | SK:332 |
| T.K5 | TF-IDF | DEV out-of-fold · all | AUPRC comparison used to choose the fusion notes input | Computed, reported | SK:294 |
| T.G1 | TF-IDF | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |
| E.A1 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | AUROC | Computed, reported | SK:287-290 |
| E.A2 | Embedding heads | DEV out-of-fold · embedded DEV (n 19,872) | AUPRC | Computed, reported | SK:287-290 |
| E.B1 | Embedding heads | TEST · embedded TEST (n 5,108) | AUROC | Computed, reported | SK:287-290 |
| E.B2 | Embedding heads | TEST · embedded TEST (n 5,108) | AUPRC | Computed, reported | SK:287-290 |
| E.B3 | Embedding heads | TEST · embedded TEST (n 5,108) | Brier score | Computed, reported | SK:287-290 |
| E.B5 | Embedding heads | TEST · embedded TEST (n 5,108) | calibration intercept | Computed, reported | SK:287-290 |
| E.B6 | Embedding heads | TEST · embedded TEST (n 5,108) | calibration slope | Computed, reported | SK:287-290 |
| E.B7 | Embedding heads | TEST · embedded TEST (n 5,108) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SK:287-290 |
| E.C1 | Embedding heads | TEST · code-negative (n 5,016) | AUROC | Computed, reported | SK:292 |
| E.C2 | Embedding heads | TEST · code-negative (n 5,016) | AUPRC | Computed, reported | SK:292 |
| E.J1a | Embedding heads | TEST, LLM label and rule label (amendment j) · all (n 5,108) | AUROC under each label | Computed, reported | SK:510 |
| E.J1b | Embedding heads | TEST, LLM label and rule label (amendment j) · all (n 5,108) | AUPRC under each label | Computed, reported | SK:510 |
| E.J1d | Embedding heads | TEST, LLM label and rule label (amendment j) · all (n 5,108) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | SK:510 |
| E.K1 | Embedding heads | DEV out-of-fold · all | head kept by higher AUPRC | Computed, reported | SK:283, :290 |
| E.G1 | Embedding heads | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |
| A.A1 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | AUROC | Computed, reported | SK:300-304 |
| A.A2 | Notes-augmented | DEV out-of-fold · embedded DEV (n 19,872) | AUPRC | Computed, reported | SK:300-304 |
| A.B1 | Notes-augmented | TEST · embedded TEST (n 5,108) | AUROC | Computed, reported | SK:300-304; SK:321-323 |
| A.B2 | Notes-augmented | TEST · embedded TEST (n 5,108) | AUPRC | Computed, reported | SK:300-304; SK:321-323 |
| A.B3 | Notes-augmented | TEST · embedded TEST (n 5,108) | Brier score | Computed, reported | SK:300-304; SK:321-323 |
| A.B5 | Notes-augmented | TEST · embedded TEST (n 5,108) | calibration intercept | Computed, reported | SK:300-304; SK:321-323 |
| A.B6 | Notes-augmented | TEST · embedded TEST (n 5,108) | calibration slope | Computed, reported | SK:300-304; SK:321-323 |
| A.B7 | Notes-augmented | TEST · embedded TEST (n 5,108) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SK:300-304 |
| A.C1 | Notes-augmented | TEST · code-negative (n 5,016) | AUROC | Computed, reported | SK:306, :321-323 |
| A.C2 | Notes-augmented | TEST · code-negative (n 5,016) | AUPRC | Computed, reported | SK:306, :321-323 |
| A.J1a | Notes-augmented | TEST, LLM label and rule label (amendment j) · all (n 5,108) | AUROC under each label | Computed, reported | SK:511 |
| A.J1b | Notes-augmented | TEST, LLM label and rule label (amendment j) · all (n 5,108) | AUPRC under each label | Computed, reported | SK:511 |
| A.J1d | Notes-augmented | TEST, LLM label and rule label (amendment j) · all (n 5,108) | LLM-minus-rule difference in AUROC, with interval | Computed, reported | SK:511 |
| A.K1 | Notes-augmented | TEST, notes subsample (embedded) · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | SK:333-335 |
| A.K2 | Notes-augmented | TEST, notes subsample (embedded) · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | SK:333-335 |
| A.K3 | Notes-augmented | TEST, notes subsample (embedded) · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | SK:333-335 |
| A.G1 | Notes-augmented | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |
| F.B1 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | AUROC | Computed, reported | SK:316, :318 |
| F.B2 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | AUPRC | Computed, reported | SK:316, :318 |
| F.B3 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | Brier score | Computed, reported | SK:316, :318 |
| F.B5 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | calibration intercept | Computed, reported | SK:316, :318 |
| F.B6 | Stacked fusion | TEST · notes subsample TEST (n 6,164) | calibration slope | Computed, reported | SK:316, :318 |
| F.C1 | Stacked fusion | TEST · code-negative (n 6,057) | AUROC | Computed, reported | SK:316, :318 |
| F.C2 | Stacked fusion | TEST · code-negative (n 6,057) | AUPRC | Computed, reported | SK:316, :318 |
| F.K1 | Stacked fusion | DEV fit · all | Layer-1 coefficients | Computed, reported | SK:310 |
| F.K3 | Stacked fusion | DEV out-of-fold · all | Layer-0 structured variant chosen by min \|intercept\| + \|slope − 1\| | Computed, reported | SK:310 |
| F.K4 | Stacked fusion | TEST, notes subsample · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | SK:329 |
| F.K5 | Stacked fusion | TEST, notes subsample · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | SK:329 |
| F.K6 | Stacked fusion | TEST, notes subsample · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | SK:329 |
| F.K7 | Stacked fusion | TEST, notes subsample · all | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | SK:330 |
| F.K8 | Stacked fusion | TEST, notes subsample · all | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | SK:330 |
| F.K9 | Stacked fusion | TEST, notes subsample · all | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | SK:330 |
| F.G1 | Stacked fusion | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |
| H.G1 | Hierarchical Bayesian fusion | GOLD_HOLDOUT vs chart review · all adjudicated charts (IPW) | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed | SK:360 |

---

## 6. Disagreements between skeleton, methods draft, scripts and plan

Each item is stated without a resolution. Where a decision follows, it is in "Decisions left to Kyle" of the draft.

1. **Subgroup variables.** The code loops over race, insurance, gender and age band (`scripts/run0919_aim1b_structured.py:151`). MD:299 and SK:279 at HEAD add language. The working copy of SK:279 was changed on 2026-12-18 to say there is no language stratum; MD:299 was not changed. The plan names race and insurance (plan:21). The gold harness default is insurance and gender (`scripts/aim1b_evaluate_gold.py:59`).
2. **Subgroup floor.** ≥50/≥50 in TEST (plan:65; `run0919_aim1b_structured.py:155`), against 20/20 in the gold harness (`aim1b_evaluate_gold.py:21`).
3. **Grid fitted.** "Every learner and feature set" (MD:194). The code fits 7 learner × feature-set cells (`run0919_aim1b_structured.py:115`). The embedding heads are unweighted only (`run0919_notes_embed_arm.py:64-67`), while plan:56 scopes amendment (b) to Phases 7–9. The working copies of SK:197 and NP:151 now state both facts; MD:194 is unchanged.
4. **Variants side by side** (plan:56; MD:194). The skeleton gives U only for TF-IDF code-negative (SK:191) and structured code-negative (SK:229-237), and omits the FS-AVAIL operating points (SK:255-260). The working copy adds pointers to the pages at SK:191, :227 and :251. MD:223-227 gives the TF-IDF TEST table for U only and with no calibration-intercept column.
5. **Brier, imaging-observed population.** Computed and on the page (SP:132; SJ:3946-4079). Not in SK:266-273 or MD:204.
6. **Code-negative Brier and calibration.** Structured code-negative Brier is on SP:90 and not in SK:229-237. Code-negative calibration intercept and slope are in SJ:773-963, TJ:106-134 (and M, S), EJ:42-51, :83-93, :134-143, :175-184, FJ:10-169 and HJ:333-343. At HEAD they are on no page.
7. **Fusion table columns.** SK:314-323 has code-negative AUPRC and the W and C augmented rows. MD:257-264 has neither.
8. **Amendment (q).** No skeleton table (SK:310, working copy) and no description in the methods draft ("hierarch" does not occur in MD as a model term; `grep -i hierarch`). At HEAD the page renders code-negative AUROC only (HP:36-39), although plan:176 lists six measures for code-negative admissions and HJ:333-343 holds them. The working copy of HP and H2P adds them below the TEST table (uncommitted, 2026-12-18).
9. **(q) differences.** plan:176-177 lists six measures, then "Differences: hierarchical minus stacked". The script computes AUROC, AUPRC and Brier differences on all admissions only (`run1127_hier_fusion.py:131-137`, `:187`).
10. **Amendment (j).** The re-scored embedding row is the logistic-regression head (plan:84; SK:510; JJ:335). The kept head is LightGBM (NP:151). The working copy of SK:502 now says so. SK:504-511 gives the AUROC difference with its interval and two AUPRC levels without a difference, and no code-negative rows; JP:9-27 has all of them. MD has no description of the re-scoring (`grep` for "label dependence", "amendment (j)", "aim1b_llm_label": no match).
11. **H1b-iii comparator.** plan:15 names "the better base learner". Paired differences are against the primary structured arm only (`run0919_fusion_lock.py:70`; SK:325-335; MD:266). SK:337 says the gold harness "is what tests H1b-iii properly". The harness computes no between-arm difference (`aim1b_evaluate_gold.py:52-64`).
12. **Recovery zone.** SP:88 calls the silver code-negative subset "the recovery-zone question in silver-label form". The harness defines the recovery zone as cell code−/note+ (`aim1b_evaluate_gold.py:54`). SK:360 describes a notes-augmented versus structured contrast within code−/note+ charts, which the harness does not compute as a contrast.
13. **H-calibration level.** plan:17 says "in development". SK:374 uses TEST intercepts. DEV values exist at SP:34-58.
14. **Laboratory-availability subgroup.** Named at plan:17. Not computed for any main arm (`run0919_aim1b_structured.py:151`). Only the (q) strata include an AST/ALT/platelets flag (plan:154).
15. **Intervals.** MD:315 says Aim 1b model metrics use a subject-cluster bootstrap on AUROC, AUPRC and Brier. That matches `run0919_aim1b_structured.py:88-95`. The stacked and hierarchical fusion measures have no own intervals (`run0919_fusion_lock.py:30-31`; `run1127_hier_fusion.py:118-124`). The gold harness uses a within-cell bootstrap and includes calibration (`aim1b_evaluate_gold.py:37-43`).
16. **Log loss.** In plan (q) only (plan:176). Computed only in `run1127_hier_fusion.py:122`. Absent from the skeleton and the methods draft (`grep -i "log loss"`: no match in either).
17. **Fusion notes input.** The documents describe the notes input as the better of TF-IDF and the embedding head by DEV out-of-fold AUPRC (MD:252; SK:310 at HEAD). The code fixes the unweighted TF-IDF variant (`run0919_fusion_lock.py:40`, `:46`). The working copies of SK:310 and FP:7 now state this; MD:252 is unchanged.
18. **Operating-point rule and calibration flag.** Both are defined in code only (`run0919_aim1b_structured.py:128-134`, `:156`). The plan has "post-hoc threshold tuning" (plan:17) and no flag. SP:143 and SK:279 call the flag an analyst threshold. MD:206 gives the U operating points for FS-A and FS-B only.
19. **Gold label definition.** The harness collapses Definite or Probable as a draft (`aim1b_evaluate_gold.py:8`, `:20`) and computes both Insufficient handlings (`:49-50`). Which is primary is pending (SK:424, P6-01; D1).
20. **Embedding code-negative.** SK:292 and MD:242 report the heads' code-negative AUROC and AUPRC. NP §8.2 (NP:147-160) has no code-negative table. The values are in EJ:42-51, :83-93.

## Not established

- Whether the uncommitted working-copy edits of 2026-12-18 to the skeleton and the Aim 1b pages will be committed. Section 3 counts rows against the skeleton's tables and statements as they stand in the working copy; at HEAD, S.E2 is also stated in the skeleton (as computed).
- The 414/225/34 subgroup counts (SK:279) were not recounted from SJ:964-3494.
- That the scripts as committed are the scripts as run. No script was run (`docs/run_2026-12-18/phase4_aim1b_prespec_audit.md:320`).
