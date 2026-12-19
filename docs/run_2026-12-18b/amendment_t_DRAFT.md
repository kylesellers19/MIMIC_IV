# Draft amendment (t): metric list for the Aim 1b arms

> **Draft, not committed, not signed. Nothing here is in force.**
>
> Written by Claude Code on 2026-12-18 in the unattended run whose outputs go to `docs/run_2026-12-18b/` (Phase 5), while Kyle is away. Nothing below governs until Kyle approves it and it is appended to `docs/analysis_plan_prespecified.md`. No section number is proposed: draft amendment (r) is meant to become section 9 (`docs/run_2026-11-29/AMENDMENT_r_DRAFT.md:11`) and is uncommitted. No amendment (s) was found in the documents read; the letter (t) is the one the run prompt assigned.
>
> **What had been seen when this was written:**
> - every Aim 1b DEV and TEST result in the tracked results files, listed in the legend below with the commit that first added each file and its date. The latest is 2026-11-27 (`docs/run_2026-11-27/results/hier_fusion.json`, `hier_fusion_S23.json`, commit `ae99aa3`). The 27 November commits were rewritten before their push with dates kept (`docs/run_2026-12-18/FINAL_REPORT.md:30`), so that date is the recorded commit date;
> - the amendment (j) re-scoring against the language-model label (commit `5ead665`, 2026-10-27);
> - the results skeleton, the methods draft, the plan through amendment (q), draft amendment (r), and the Phase 4 audit of 2026-12-18 (`docs/run_2026-12-18/phase4_aim1b_prespec_audit.md`, section 4);
> - working-copy edits made on 2026-12-18 by another part of this run, uncommitted, to `docs/manuscript_results_skeleton.md` (lines 191, 197, 225, 227, 251, 279, 310, 502), `docs/aim1b_hier_fusion.md` and `docs/aim1b_hier_fusion_S23.md` (two lines added after the paired-difference line), and to `docs/aim1b_structured.md:20`, `docs/aim1b_notes.md:151`, `:165` and `docs/aim1b_fusion.md:7` (`git diff`, 2026-12-18).
>
> No GOLD_HOLDOUT metric has been computed for any arm, because no adjudication exists (`docs/manuscript_results_skeleton.md:3`, `:360`; `docs/run_2026-12-18/FINAL_REPORT.md:30`). No file under `data/`, `models/`, `logs/` or `runs/` was opened for this draft, and no script was run.
>
> **What this amendment post-dates.** 188 of its 308 rows were computed before it was written: on 2026-09-19 (structured, TF-IDF, embedding, notes-augmented and stacked-fusion results), 2026-10-27 (amendment j) and 2026-11-27 (amendment q). For those rows it is a listing made after the results, not a pre-specification. The other 120 rows have never been computed.

Proposed text, to append to the plan as "## <n>. Amendment dated <date committed>":

---

- **(t) Metric list for the Aim 1b arms.**
  - **Why.** The plan names no metric list for the main Aim 1b arms (`docs/run_2026-12-18/phase4_aim1b_prespec_audit.md:215`). It names AUROC once, in a subgroup clause (plan:17), calibration slope and intercept (plan:17, :56), SHAP attributions (plan:11), and a subgroup floor (plan:65). AUPRC, Brier score, log loss, paired differences and code-negative subsets appear only inside amendments (j) and (q) (plan:86, :176-178). This amendment lists every metric, level and subset for each arm. For each row it records whether the metric has already been computed, where, and when.
  - **Arms.** Structured (CatBoost, XGBoost, LightGBM; FS-A, FS-B, FS-AVAIL; unweighted U, weighted W, weighted with prior correction C). TF-IDF (text variants U, M, S × U, W, C). Embedding heads (variant S; logistic regression and LightGBM). Notes-augmented CatBoost (U, W, C). Stacked fusion (primary FS-B + notes; S14 FS-A + notes). Hierarchical Bayesian fusion of amendment (q) (primary; S23).
  - **Levels.** Admission level only. DEV out-of-fold. TEST, scored once. TEST against the language-model label (amendment j). GOLD_HOLDOUT against chart review. No note-level or patient-level metric exists for these arms. Draft amendment (r) names those levels for its own arm only (`AMENDMENT_r_DRAFT.md:79`).
  - **Subsets.** All admissions of the level. Code-negative admissions. Subgroup strata. The imaging-observed population (structured arm, plan:39, :59). The eight data-availability strata (amendment q, plan:151-154). Operating points. At GOLD_HOLDOUT: all adjudicated charts, the recovery zone (code−/note+ charts), the silver label on the same charts, silver minus gold, and subgroups, as defined in `scripts/aim1b_evaluate_gold.py:5-8`, `:49-63`.
  - **Status, one of three.**
    - *Computed, reported:* the value is in a tracked results file and on a tracked page (an Aim 1b page, the results skeleton or the methods draft).
    - *Computed, results JSON only:* the value is in a tracked results file and on no page at HEAD `b12c57d`.
    - *Never computed:* no tracked file holds it. The reason or the code line is given.
  - **Counting rule.** A row is one metric at one level and one subset for one arm, covering the model rows named. Where a whole level or subset was never computed, one row covers all its metrics. Every GOLD_HOLDOUT row is never computed.
  - **Line numbers.** Results files and Aim 1b pages are cited at HEAD `b12c57d`. The skeleton and the methods draft are cited as working copies. Their working-copy edits are made within lines, so the line numbers are the same as at HEAD (`git diff -U0`). On the two hierarchical-fusion pages the working copy has two extra lines after the paired-difference line. The calibration-in-the-large table, cited below as HP:43-56 and H2P:41-56, is two lines lower in the working copy.
  - **Interval method as computed.** At TEST: a 500-replicate subject-cluster percentile bootstrap for AUROC, AUPRC and Brier only (`scripts/run0919_aim1b_structured.py:88-95`; `scripts/run0919_notes_tfidf.py:31-37`; `scripts/run0919_notes_embed_arm.py:36-42`). No interval for calibration intercept or slope at any silver level. No interval for the fusion arms' own measures, only for paired differences (`scripts/run0919_fusion_lock.py:30-31`, `:70-79`; `scripts/run1127_hier_fusion.py:118-139`). At GOLD_HOLDOUT, as written in the harness: a within-cell stratified bootstrap, including the calibration measures (`scripts/aim1b_evaluate_gold.py:37-43`).
  - **Calibration as computed.** Intercept from a logistic model with the logit as offset. Slope from a logistic regression on the logit (`scripts/run0919_aim1b_structured.py:77-83`; methods draft :315).
  - **Labels.** At DEV and TEST, the silver label (`note_b`; `scripts/run0919_aim1b_structured.py:30`). Rows involving the notes input carry the circularity caveat (plan:13, :181).
  - **GOLD_HOLDOUT.** No GOLD_HOLDOUT metric has been computed for any arm. Locked GOLD_HOLDOUT predictions exist for 37 columns: the structured, TF-IDF, embedding, notes-augmented and stacked-fusion arms (`docs/manuscript_results_skeleton.md:345-354`). No GOLD_HOLDOUT prediction exists for the hierarchical fusion: its script reads DEV and TEST only (`scripts/run1127_hier_fusion.py:87-88`), and plan:183 says scoring it would need a further amendment, committed before any adjudication exists.
  - **What it does not change.** No stored label, prediction, lock or result. No arm is added, refit or rescored. Draft amendment (r) is not affected.

### Legend of file abbreviations (first commit, date)

| Abbreviation | Path | First commit, date |
| --- | --- | --- |
| SJ | `docs/run_2026-09-19/results/aim1b_structured.json` | 877ead3, 2026-09-19 (not changed since) |
| SP | `docs/aim1b_structured.md` | 877ead3, 2026-09-19 |
| TJ | `docs/run_2026-09-19/results/aim1b_notes_tfidf.json` | c95028c, 2026-09-19 (not changed since) |
| NP | `docs/aim1b_notes.md` | c95028c, 2026-09-19; §8.2–8.3 added 92eaa88, 2026-09-19; last committed change a9e26da, 2026-09-19 |
| EJ | `docs/run_2026-09-19/results/aim1b_notes_arm.json` | 92eaa88, 2026-09-19 (not changed since) |
| FJ | `docs/run_2026-09-19/results/aim1b_fusion.json` | 92eaa88, 2026-09-19 (not changed since) |
| FP | `docs/aim1b_fusion.md` | 92eaa88, 2026-09-19; last committed change a9e26da, 2026-09-19 |
| JJ | `docs/run_2026-10-27/results/aim1b_llm_label.json` | 5ead665, 2026-10-27 |
| JP | `docs/aim1b_llm_label.md` | 5ead665, 2026-10-27 |
| HJ, H2J | `docs/run_2026-11-27/results/hier_fusion.json`, `hier_fusion_S23.json` | ae99aa3, 2026-11-27 |
| HP, H2P | `docs/aim1b_hier_fusion.md`, `docs/aim1b_hier_fusion_S23.md` | ae99aa3, 2026-11-27 |
| SK | `docs/manuscript_results_skeleton.md` | 877ead3, 2026-09-19; last commit a865907, 2026-11-11; working copy edited 2026-12-18 (uncommitted) |
| MD | `docs/manuscript_methods_draft.md` | 877ead3, 2026-09-19; last commit 646a027, 2026-11-11; working copy differs at line 5 |
| plan | `docs/analysis_plan_prespecified.md` | through amendment (q) |

Dates are from `git log --diff-filter=A --format='%h %ad' --date=short -- <path>`. Scripts named in the rows were first committed at db5a460, 2026-09-19 (`run0919_*`, `aim1b_evaluate_gold.py`, `aim1b_gold_cv.py`) and b21098b, 2026-11-27 (`run1127_hier_fusion.py`).

### Metric rows by arm

"Plan text" gives the plan line that names the metric or the subset for that arm, or "none". U, W and C are the imbalance variants.

### Structured

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S.A1 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUROC | Computed, reported | SJ:139-329 (877ead3, 2026-09-19) | SP:34-58 | plan:17 (subgroup clause), :11 |
| S.A2 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUPRC | Computed, reported | SJ:139-329 (877ead3, 2026-09-19) | SP:34-58 | none |
| S.A3 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | Brier score | Computed, reported | SJ:139-329 (877ead3, 2026-09-19) | SP:34-58 | none |
| S.A4 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | log loss | Never computed | — | — | none |
| S.A5 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration intercept | Computed, reported | SJ:139-329 (877ead3, 2026-09-19) | SP:34-58 | plan:17, :56 |
| S.A6 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration slope | Computed, reported | SJ:139-329 (877ead3, 2026-09-19) | SP:34-58 | plan:17, :56 |
| S.A7 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| S.A8 | DEV out-of-fold | all DEV (n 296,003) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| S.B1 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUROC | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | plan:17 (subgroup clause), :11 |
| S.B2 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUPRC | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | none |
| S.B3 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | Brier score | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | none |
| S.B4 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | log loss | Never computed | — | — | none |
| S.B5 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration intercept | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | plan:17, :56 |
| S.B6 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration slope | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | plan:17, :56 |
| S.B7 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SJ:330-772 (877ead3, 2026-09-19) | SP:60-86 | none |
| S.B8 | TEST | all TEST (n 75,124) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| S.C1 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUROC | Computed, reported | SJ:773-963 (877ead3, 2026-09-19) | SP:88-112 | none (code-negative subset named only in plan:86, :176) |
| S.C2 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | AUPRC | Computed, reported | SJ:773-963 (877ead3, 2026-09-19) | SP:88-112 | none (code-negative subset named only in plan:86, :176) |
| S.C3 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | Brier score | Computed, reported | SJ:773-963 (877ead3, 2026-09-19) | SP:88-112 | none (code-negative subset named only in plan:86, :176) |
| S.C4 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | log loss | Never computed | — | — | none (code-negative subset named only in plan:86, :176) |
| S.C5 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration intercept | Computed, results JSON only | SJ:773-963 (877ead3, 2026-09-19) | — | none (code-negative subset named only in plan:86, :176) |
| S.C6 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | calibration slope | Computed, results JSON only | SJ:773-963 (877ead3, 2026-09-19) | — | none (code-negative subset named only in plan:86, :176) |
| S.C7 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none (code-negative subset named only in plan:86, :176) |
| S.C8 | TEST | code-negative (n 74,109) | 21 (CatBoost FS-A/FS-B/FS-AVAIL; XGBoost, LightGBM FS-A/FS-B; × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | none (code-negative subset named only in plan:86, :176) |
| S.D1 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | AUROC | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 | plan:17, :21, :65 |
| S.D2 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | AUPRC | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 | plan:17, :21, :65 |
| S.D3 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | Brier score | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 | plan:17, :21, :65 |
| S.D4 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | log loss | Never computed | — | — | plan:17, :21, :65 |
| S.D5 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | calibration intercept | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 | plan:17, :21, :65 |
| S.D6 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | calibration slope | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 | plan:17, :21, :65 |
| S.D7 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | plan:17, :21, :65 |
| S.D8 | TEST | subgroups: race, insurance, gender, age band (≥50/≥50) | CatBoost 9 | 95% interval, calibration intercept/slope | Never computed | — | — | plan:17, :21, :65 |
| S.E1 | TEST | subgroups | XGBoost, LightGBM 12 | all metrics | Never computed — `structured.py:149` limits subgroups to CatBoost | — | — | plan:65 |
| S.E2 | TEST | subgroup by language | all | all metrics | Never computed — `structured.py:151` loops race, insurance, gender, age band | — | — | none |
| S.E3 | TEST | subgroup by laboratory availability | all | all metrics | Never computed — not a subgroup variable in `structured.py:151` | — | — | plan:17 |
| S.F1 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | AUROC | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F2 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | AUPRC | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F3 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | Brier score | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F4 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | log loss | Never computed | — | — | plan:39, :59 (population only) |
| S.F5 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | calibration intercept | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F6 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | calibration slope | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F7 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | SJ:3946-4079 (877ead3, 2026-09-19) | SP:128-139 | plan:39, :59 (population only) |
| S.F8 | TEST | imaging-observed population (n 27,602) | CatBoost FS-A/FS-B × U, W, C (6) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:39, :59 (population only) |
| S.F9 | DEV out-of-fold | imaging-observed population | CatBoost 6 | all metrics | Never computed — `structured.py:173-181` fits on DEV and scores TEST only | — | — | none |
| S.H1 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | AUROC | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | plan:15, :40 |
| S.H2 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | AUPRC | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | plan:15, :40 |
| S.H3 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | Brier score | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | plan:15, :40 |
| S.H4 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | log loss | Never computed | — | — | plan:15, :40 |
| S.H5 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | calibration intercept | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | plan:15, :40 |
| S.H6 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | calibration slope | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | plan:15, :40 |
| S.H7 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | plan:15, :40 |
| S.H8 | TEST | notes subsample (n 6,164), fusion Layer-0 rows | cat\|FS-B\|U, cat\|FS-A\|U | 95% interval, calibration intercept/slope | Never computed | — | — | plan:15, :40 |
| S.I1 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | AUROC | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | none |
| S.I2 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | AUPRC | Computed, reported | FJ:30-89 (92eaa88, 2026-09-19) | FP:18, :20 | none |
| S.I3 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | Brier score | Computed, results JSON only | FJ:30-89 (92eaa88, 2026-09-19) | — | none |
| S.I4 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | log loss | Never computed | — | — | none |
| S.I5 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | calibration intercept | Computed, results JSON only | FJ:30-89 (92eaa88, 2026-09-19) | — | none |
| S.I6 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | calibration slope | Computed, results JSON only | FJ:30-89 (92eaa88, 2026-09-19) | — | none |
| S.I7 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| S.I8 | TEST | notes subsample, code-negative (n 6,057) | cat\|FS-B\|U, cat\|FS-A\|U | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| S.J1a | TEST, LLM label and rule label (amendment j) | notes subsample, all (n 6,164) | CatBoost FS-A/FS-B/FS-AVAIL U | AUROC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:11-13 | plan:84-88 |
| S.J1b | TEST, LLM label and rule label (amendment j) | notes subsample, all (n 6,164) | CatBoost FS-A/FS-B/FS-AVAIL U | AUPRC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:11-13 | plan:84-88 |
| S.J1c | TEST, LLM label and rule label (amendment j) | notes subsample, all (n 6,164) | CatBoost FS-A/FS-B/FS-AVAIL U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:11-13 | plan:86 |
| S.J1d | TEST, LLM label and rule label (amendment j) | notes subsample, all (n 6,164) | CatBoost FS-A/FS-B/FS-AVAIL U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:11-13 | plan:86 |
| S.J1e | TEST, LLM label and rule label (amendment j) | notes subsample, all (n 6,164) | CatBoost FS-A/FS-B/FS-AVAIL U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:11-13 | plan:86 |
| S.J2a | TEST, LLM label and rule label (amendment j) | notes subsample, code-negative (n 6,057) | CatBoost FS-A/FS-B/FS-AVAIL U | AUROC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:22-24 | plan:84-88 |
| S.J2b | TEST, LLM label and rule label (amendment j) | notes subsample, code-negative (n 6,057) | CatBoost FS-A/FS-B/FS-AVAIL U | AUPRC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:22-24 | plan:84-88 |
| S.J2c | TEST, LLM label and rule label (amendment j) | notes subsample, code-negative (n 6,057) | CatBoost FS-A/FS-B/FS-AVAIL U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:22-24 | plan:86 |
| S.J2d | TEST, LLM label and rule label (amendment j) | notes subsample, code-negative (n 6,057) | CatBoost FS-A/FS-B/FS-AVAIL U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:22-24 | plan:86 |
| S.J2e | TEST, LLM label and rule label (amendment j) | notes subsample, code-negative (n 6,057) | CatBoost FS-A/FS-B/FS-AVAIL U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:15-254 (5ead665, 2026-10-27) | JP:22-24 | plan:86 |
| S.J3 | TEST, LLM label (amendment j) | both subsets | CatBoost U | Brier, log loss, calibration under the LLM label | Never computed — amendment (j) names AUROC and AUPRC only (plan:86) | — | — | none |
| S.K1 | DEV out-of-fold (3 tuning folds) | FS-A U | 4 configurations × 3 learners | mean AUPRC per configuration (tuning) | Computed, reported | SJ:4-138 (877ead3, 2026-09-19) | SP:28-32 | none |
| S.K2 | operating point (DEV threshold; TEST measures) | all | CatBoost 9 | threshold at maximum DEV out-of-fold F1 | Computed, reported | SJ:3881-3945 (877ead3, 2026-09-19) | SP:114-126 | plan:17 ('post-hoc threshold tuning'; no rule) |
| S.K3 | operating point (DEV threshold; TEST measures) | all | CatBoost 9 | DEV out-of-fold F1 at that threshold | Computed, reported | SJ:3881-3945 (877ead3, 2026-09-19) | SP:114-126 | plan:17 ('post-hoc threshold tuning'; no rule) |
| S.K4 | operating point (DEV threshold; TEST measures) | all | CatBoost 9 | TEST sensitivity at that threshold | Computed, reported | SJ:3881-3945 (877ead3, 2026-09-19) | SP:114-126 | plan:17 ('post-hoc threshold tuning'; no rule) |
| S.K5 | operating point (DEV threshold; TEST measures) | all | CatBoost 9 | TEST specificity at that threshold | Computed, reported | SJ:3881-3945 (877ead3, 2026-09-19) | SP:114-126 | plan:17 ('post-hoc threshold tuning'; no rule) |
| S.K6 | operating point (DEV threshold; TEST measures) | all | CatBoost 9 | TEST PPV at that threshold | Computed, reported | SJ:3881-3945 (877ead3, 2026-09-19) | SP:114-126 | plan:17 ('post-hoc threshold tuning'; no rule) |
| S.K7 | operating point | all | XGBoost, LightGBM 12 | operating-point measures | Never computed — `structured.py:130` limits thresholds to CatBoost | — | — | none |
| S.K8 | TEST | subgroups | CatBoost 9 | material calibration difference flag (\|Δintercept\| > 0.5 or \|Δslope\| > 0.25) | Computed, reported | SJ:964-3494 (877ead3, 2026-09-19) | SP:141-603 (definition SP:143) | none |
| S.K9 | TEST | subgroups | CatBoost 9 | counts of stratum rows, estimable rows, flagged rows | Computed, reported | derived from SJ:964-3494; not recomputed here | SK:279; MD:299 (first in skeleton a9e26da, 2026-09-19) | none |
| S.K10 | TEST (20,000-admission sample) | all | CatBoost U × FS-A/FS-B/FS-AVAIL | mean \|SHAP\|, top 25 features | Computed, reported | SJ:3495-3880 (877ead3, 2026-09-19) | SP:604-695 | plan:11 ('top SHAP attributions') |
| S.K11 | TEST (20,000-admission sample) | all | CatBoost U × 3 feature sets | availability share of the top 25 | Computed, reported | SJ:3495-3880 (877ead3, 2026-09-19) | SP:606, :636, :666 | plan:11 |
| S.K12 | TEST | all | CatBoost 9 | calibration plot by decile of predicted risk | Computed, reported | docs/figures/aim1b_cal_*.png, 9 files (877ead3, 2026-09-19) | SP:710-712 | none |
| S.K13 | TEST, notes subsample | all | cat\|FS-A\|U minus cat\|FS-B\|U | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | FJ:218-240 (92eaa88, 2026-09-19) | FP:32 | none |
| S.K14 | TEST, notes subsample | all | cat\|FS-A\|U minus cat\|FS-B\|U | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | FJ:218-240 (92eaa88, 2026-09-19) | FP:32 | none |
| S.K15 | TEST, notes subsample | all | cat\|FS-A\|U minus cat\|FS-B\|U | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | FJ:218-240 (92eaa88, 2026-09-19) | FP:32 | none |
| S.K16 | operating point | all | all | operating point against chart review | Never computed — not defined in `aim1b_evaluate_gold.py` | — | — | none |
| S.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | 37 locked columns include all 21 | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — locked predictions exist (SK:345-354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| S.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | 37 locked columns include all 21 | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — locked predictions exist (SK:345-354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| S.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | 37 locked columns include all 21 | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — locked predictions exist (SK:345-354) | — | — | none |
| S.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | 37 locked columns include all 21 | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — locked predictions exist (SK:345-354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| S.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | 37 locked columns include all 21 | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — locked predictions exist (SK:345-354) | — | — | none |

### TF-IDF

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T.A1 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | AUROC | Computed, reported | TJ:12-40, :394-422, :776-804 (c95028c, 2026-09-19) | NP:27-39 | plan:60 (variants only) |
| T.A2 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | AUPRC | Computed, reported | TJ:12-40, :394-422, :776-804 (c95028c, 2026-09-19) | NP:27-39 | plan:60 (variants only) |
| T.A3 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | Brier score | Computed, reported | TJ:12-40, :394-422, :776-804 (c95028c, 2026-09-19) | NP:27-39 | plan:60 (variants only) |
| T.A4 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | log loss | Never computed | — | — | plan:60 (variants only) |
| T.A5 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | calibration intercept | Computed, reported | TJ:12-40, :394-422, :776-804 (c95028c, 2026-09-19) | NP:27-39 | plan:60 (variants only) |
| T.A6 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | calibration slope | Computed, reported | TJ:12-40, :394-422, :776-804 (c95028c, 2026-09-19) | NP:27-39 | plan:60 (variants only) |
| T.A7 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | plan:60 (variants only) |
| T.A8 | DEV out-of-fold | notes subsample DEV (n 23,816) | 9 (text U/M/S × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:60 (variants only) |
| T.B1 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | AUROC | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B2 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | AUPRC | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B3 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | Brier score | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B4 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | log loss | Never computed | — | — | plan:60 (variants only) |
| T.B5 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | calibration intercept | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B6 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | calibration slope | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B7 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | TJ:41-105, :423-487, :805-869 (c95028c, 2026-09-19) | NP:15-25 | plan:60 (variants only) |
| T.B8 | TEST | notes subsample TEST (n 6,164) | 9 (text U/M/S × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:60 (variants only) |
| T.C1 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | AUROC | Computed, reported | TJ:106-134, :488-516, :870-898 (c95028c, 2026-09-19) | NP:41-53 | none |
| T.C2 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | AUPRC | Computed, reported | TJ:106-134, :488-516, :870-898 (c95028c, 2026-09-19) | NP:41-53 | none |
| T.C3 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | Brier score | Computed, results JSON only | TJ:106-134, :488-516, :870-898 (c95028c, 2026-09-19) | — | none |
| T.C4 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | log loss | Never computed | — | — | none |
| T.C5 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | calibration intercept | Computed, results JSON only | TJ:106-134, :488-516, :870-898 (c95028c, 2026-09-19) | — | none |
| T.C6 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | calibration slope | Computed, results JSON only | TJ:106-134, :488-516, :870-898 (c95028c, 2026-09-19) | — | none |
| T.C7 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| T.C8 | TEST | code-negative (n 6,057) | 9 (text U/M/S × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| T.D1 | TEST | equity subgroups | all | all metrics | Never computed | — | — | plan:17, :21 |
| T.J1a | TEST, LLM label and rule label (amendment j) | all (n 6,164) | tfidf\|S\|U | AUROC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:14 | plan:84-88 |
| T.J1b | TEST, LLM label and rule label (amendment j) | all (n 6,164) | tfidf\|S\|U | AUPRC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:14 | plan:84-88 |
| T.J1c | TEST, LLM label and rule label (amendment j) | all (n 6,164) | tfidf\|S\|U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:14 | plan:84-88 |
| T.J1d | TEST, LLM label and rule label (amendment j) | all (n 6,164) | tfidf\|S\|U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:14 | plan:84-88 |
| T.J1e | TEST, LLM label and rule label (amendment j) | all (n 6,164) | tfidf\|S\|U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:14 | plan:84-88 |
| T.J2a | TEST, LLM label and rule label (amendment j) | code-negative (n 6,057) | tfidf\|S\|U | AUROC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:25 | plan:84-88 |
| T.J2b | TEST, LLM label and rule label (amendment j) | code-negative (n 6,057) | tfidf\|S\|U | AUPRC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:25 | plan:84-88 |
| T.J2c | TEST, LLM label and rule label (amendment j) | code-negative (n 6,057) | tfidf\|S\|U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:25 | plan:84-88 |
| T.J2d | TEST, LLM label and rule label (amendment j) | code-negative (n 6,057) | tfidf\|S\|U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:25 | plan:84-88 |
| T.J2e | TEST, LLM label and rule label (amendment j) | code-negative (n 6,057) | tfidf\|S\|U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:255-334 (5ead665, 2026-10-27) | JP:25 | plan:84-88 |
| T.J3 | TEST, LLM label (amendment j) | both subsets | 8 other TF-IDF columns | all metrics | Never computed — only tfidf\|S\|U is an arm of (j) (plan:84) | — | — | none |
| T.K1 | full DEV fit | all | U model per text variant | top 25 positive and negative coefficients | Computed, reported | TJ:135, :517, :899 (c95028c, 2026-09-19) | NP:55-145 | none |
| T.K2 | TEST, notes subsample | all | tfidf\|S\|U minus cat\|FS-B\|U | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | FJ:241-263 (92eaa88, 2026-09-19) | FP:33 | none |
| T.K3 | TEST, notes subsample | all | tfidf\|S\|U minus cat\|FS-B\|U | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | FJ:241-263 (92eaa88, 2026-09-19) | FP:33 | none |
| T.K4 | TEST, notes subsample | all | tfidf\|S\|U minus cat\|FS-B\|U | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | FJ:241-263 (92eaa88, 2026-09-19) | FP:33 | none |
| T.K5 | DEV out-of-fold | all | tfidf\|S\|U vs kept embedding head | AUPRC comparison used to choose the fusion notes input | Computed, reported | FJ:3-8 (92eaa88, 2026-09-19); rule `fusion_lock.py:46` | FP:7; MD:244 | none |
| T.K6 | operating point | all | all | operating-point measures | Never computed | — | — | none |
| T.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | 9 locked columns | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| T.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | 9 locked columns | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| T.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | 9 locked columns | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |
| T.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | 9 locked columns | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| T.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | 9 locked columns | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |

### Embedding heads

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E.A1 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | AUROC | Computed, reported | EJ:12-20, :53-61 (92eaa88, 2026-09-19) | NP:155, :157 | plan:60 (heads named; no metric) |
| E.A2 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | AUPRC | Computed, reported | EJ:12-20, :53-61 (92eaa88, 2026-09-19) | NP:155, :157 | plan:60 (heads named; no metric) |
| E.A3 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | Brier score | Computed, reported | EJ:12-20, :53-61 (92eaa88, 2026-09-19) | NP:155, :157 | plan:60 (heads named; no metric) |
| E.A4 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | log loss | Never computed | — | — | plan:60 (heads named; no metric) |
| E.A5 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | calibration intercept | Computed, reported | EJ:12-20, :53-61 (92eaa88, 2026-09-19) | NP:155, :157 | plan:60 (heads named; no metric) |
| E.A6 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | calibration slope | Computed, reported | EJ:12-20, :53-61 (92eaa88, 2026-09-19) | NP:155, :157 | plan:60 (heads named; no metric) |
| E.A7 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | plan:60 (heads named; no metric) |
| E.A8 | DEV out-of-fold | embedded DEV (n 19,872) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:60 (heads named; no metric) |
| E.B1 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | AUROC | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B2 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | AUPRC | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B3 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | Brier score | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B4 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | log loss | Never computed | — | — | plan:60 |
| E.B5 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | calibration intercept | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B6 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | calibration slope | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B7 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | EJ:21-41, :62-82 (92eaa88, 2026-09-19) | NP:156, :158 | plan:60 |
| E.B8 | TEST | embedded TEST (n 5,108) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:60 |
| E.C1 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | AUROC | Computed, reported | EJ:42-51, :83-93 (92eaa88, 2026-09-19) | SK:292; MD:242 (not on NP) | none |
| E.C2 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | AUPRC | Computed, reported | EJ:42-51, :83-93 (92eaa88, 2026-09-19) | SK:292; MD:242 (not on NP) | none |
| E.C3 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | Brier score | Computed, results JSON only | EJ:42-51, :83-93 (92eaa88, 2026-09-19) | — | none |
| E.C4 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | log loss | Never computed | — | — | none |
| E.C5 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | calibration intercept | Computed, results JSON only | EJ:42-51, :83-93 (92eaa88, 2026-09-19) | — | none |
| E.C6 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | calibration slope | Computed, results JSON only | EJ:42-51, :83-93 (92eaa88, 2026-09-19) | — | none |
| E.C7 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| E.C8 | TEST | code-negative (n 5,016) | 2 (variant S: L2 logistic regression, LightGBM) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| E.D1 | TEST | equity subgroups | all | all metrics | Never computed | — | — | plan:17, :21 |
| E.D2 | all levels | text variant U | 2 heads | all metrics | Never computed — no variant-U embeddings (NP:160) | — | — | none |
| E.D3 | all levels | weighted and prior-corrected variants | 2 heads | all metrics | Never computed — `embed_arm.py:64-67` fits unweighted only | — | — | plan:56 |
| E.J1a | TEST, LLM label and rule label (amendment j) | all (n 5,108) | logistic-regression head | AUROC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:15 | plan:84-88 |
| E.J1b | TEST, LLM label and rule label (amendment j) | all (n 5,108) | logistic-regression head | AUPRC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:15 | plan:84-88 |
| E.J1c | TEST, LLM label and rule label (amendment j) | all (n 5,108) | logistic-regression head | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:15 | plan:84-88 |
| E.J1d | TEST, LLM label and rule label (amendment j) | all (n 5,108) | logistic-regression head | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:15 | plan:84-88 |
| E.J1e | TEST, LLM label and rule label (amendment j) | all (n 5,108) | logistic-regression head | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:15 | plan:84-88 |
| E.J2a | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | logistic-regression head | AUROC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:26 | plan:84-88 |
| E.J2b | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | logistic-regression head | AUPRC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:26 | plan:84-88 |
| E.J2c | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | logistic-regression head | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:26 | plan:84-88 |
| E.J2d | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | logistic-regression head | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:26 | plan:84-88 |
| E.J2e | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | logistic-regression head | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:335-414 (5ead665, 2026-10-27) | JP:26 | plan:84-88 |
| E.J3 | TEST, LLM label (amendment j) | both subsets | LightGBM head (the kept head) | all metrics | Never computed — (j) names the logistic-regression head (plan:84); kept head is LightGBM (NP:151) | — | — | none |
| E.K1 | DEV out-of-fold | all | 2 heads | head kept by higher AUPRC | Computed, reported | EJ:94 (92eaa88, 2026-09-19) | NP:151 | none |
| E.K2 | TEST, notes subsample | all | head minus cat\|FS-B\|U | paired differences | Never computed — heads are not arms of `fusion_lock.py:61-65` | — | — | none |
| E.K3 | GOLD_HOLDOUT, within the adjudicated charts | repeated subject-level CV | light head on variant-S embeddings | weighted AUROC, AUPRC across repeats | Never computed — defined in `aim1b_gold_cv.py:1-6`; a training option (D-07) | — | — | none |
| E.K4 | operating point | all | all | operating-point measures | Never computed | — | — | none |
| E.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | 2 locked columns | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| E.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | 2 locked columns | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| E.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | 2 locked columns | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |
| E.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | 2 locked columns | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| E.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | 2 locked columns | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |

### Notes-augmented

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A.A1 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUROC | Computed, reported | EJ:104-112, :145-153, :186-194 (92eaa88, 2026-09-19) | NP:167, :169, :171 | plan:13 (gold only), :60 |
| A.A2 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUPRC | Computed, reported | EJ:104-112, :145-153, :186-194 (92eaa88, 2026-09-19) | NP:167, :169, :171 | plan:13 (gold only), :60 |
| A.A3 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | Brier score | Computed, reported | EJ:104-112, :145-153, :186-194 (92eaa88, 2026-09-19) | NP:167, :169, :171 | plan:13 (gold only), :60 |
| A.A4 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | log loss | Never computed | — | — | plan:13 (gold only), :60 |
| A.A5 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration intercept | Computed, reported | EJ:104-112, :145-153, :186-194 (92eaa88, 2026-09-19) | NP:167, :169, :171 | plan:13 (gold only), :60 |
| A.A6 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration slope | Computed, reported | EJ:104-112, :145-153, :186-194 (92eaa88, 2026-09-19) | NP:167, :169, :171 | plan:13 (gold only), :60 |
| A.A7 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | plan:13 (gold only), :60 |
| A.A8 | DEV out-of-fold | embedded DEV (n 19,872) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:13 (gold only), :60 |
| A.B1 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUROC | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B2 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUPRC | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B3 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | Brier score | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B4 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | log loss | Never computed | — | — | plan:60 |
| A.B5 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration intercept | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B6 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration slope | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B7 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Computed, reported | EJ:113-133, :154-174, :195-214 (92eaa88, 2026-09-19); FJ:110-169 | NP:168, :170, :172; FP:22-24 | plan:60 |
| A.B8 | TEST | embedded TEST (n 5,108) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | plan:60 |
| A.C1 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUROC | Computed, reported | EJ:134-143, :175-184 (U, W); FJ:110-169 (U, W, C) (92eaa88, 2026-09-19) | FP:22-24 | none |
| A.C2 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | AUPRC | Computed, reported | EJ:134-143, :175-184 (U, W); FJ:110-169 (U, W, C) (92eaa88, 2026-09-19) | FP:22-24 | none |
| A.C3 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | Brier score | Computed, results JSON only | EJ:134-143, :175-184 (U, W); FJ:110-169 (U, W, C) (92eaa88, 2026-09-19) | — | none |
| A.C4 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | log loss | Never computed | — | — | none |
| A.C5 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration intercept | Computed, results JSON only | EJ:134-143, :175-184 (U, W); FJ:110-169 (U, W, C) (92eaa88, 2026-09-19) | — | none |
| A.C6 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | calibration slope | Computed, results JSON only | EJ:134-143, :175-184 (U, W); FJ:110-169 (U, W, C) (92eaa88, 2026-09-19) | — | none |
| A.C7 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| A.C8 | TEST | code-negative (n 5,016) | 3 (CatBoost FS-B + 64 components × U, W, C) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| A.D1 | TEST | equity subgroups | all | all metrics | Never computed | — | — | plan:17, :21 |
| A.J1a | TEST, LLM label and rule label (amendment j) | all (n 5,108) | aug\|FS-B+notes\|U | AUROC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:16 | plan:84-88 |
| A.J1b | TEST, LLM label and rule label (amendment j) | all (n 5,108) | aug\|FS-B+notes\|U | AUPRC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:16 | plan:84-88 |
| A.J1c | TEST, LLM label and rule label (amendment j) | all (n 5,108) | aug\|FS-B+notes\|U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:16 | plan:84-88 |
| A.J1d | TEST, LLM label and rule label (amendment j) | all (n 5,108) | aug\|FS-B+notes\|U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:16 | plan:84-88 |
| A.J1e | TEST, LLM label and rule label (amendment j) | all (n 5,108) | aug\|FS-B+notes\|U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:16 | plan:84-88 |
| A.J2a | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | aug\|FS-B+notes\|U | AUROC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:27 | plan:84-88 |
| A.J2b | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | aug\|FS-B+notes\|U | AUPRC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:27 | plan:84-88 |
| A.J2c | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | aug\|FS-B+notes\|U | 95% interval, AUROC/AUPRC under each label | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:27 | plan:84-88 |
| A.J2d | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | aug\|FS-B+notes\|U | LLM-minus-rule difference in AUROC, with interval | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:27 | plan:84-88 |
| A.J2e | TEST, LLM label and rule label (amendment j) | code-negative (n 5,016) | aug\|FS-B+notes\|U | LLM-minus-rule difference in AUPRC, with interval | Computed, reported | JJ:415-495 (5ead665, 2026-10-27) | JP:27 | plan:84-88 |
| A.J3 | TEST, LLM label (amendment j) | both subsets | W and C variants | all metrics | Never computed — only U is an arm of (j) (plan:84) | — | — | none |
| A.K1 | TEST, notes subsample (embedded) | all | U, W, C minus cat\|FS-B\|U | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | FJ:264-333 (92eaa88, 2026-09-19) | FP:34-36 | none |
| A.K2 | TEST, notes subsample (embedded) | all | U, W, C minus cat\|FS-B\|U | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | FJ:264-333 (92eaa88, 2026-09-19) | FP:34-36 | none |
| A.K3 | TEST, notes subsample (embedded) | all | U, W, C minus cat\|FS-B\|U | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | FJ:264-333 (92eaa88, 2026-09-19) | FP:34-36 | none |
| A.K4 | operating point | all | all | operating-point measures | Never computed | — | — | none |
| A.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | 3 locked columns | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| A.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | 3 locked columns | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| A.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | 3 locked columns | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |
| A.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | 3 locked columns | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — locked predictions exist (SK:351, :354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| A.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | 3 locked columns | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — locked predictions exist (SK:351, :354) | — | — | none |
| A.G6 | GOLD_HOLDOUT vs chart review | recovery zone | notes-augmented minus structured | paired contrast (H1b-ii) | Never computed — the harness scores each arm separately (`aim1b_evaluate_gold.py:52-64`); no between-arm difference is defined | — | — | plan:13, :19 |

### Stacked fusion

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F.A1 | DEV out-of-fold | notes subsample DEV | 2 (primary FS-B + notes; S14 FS-A + notes) | all metrics | Never computed — Layer 1 is fitted on DEV (`fusion_lock.py:57-58`); metrics are computed on TEST only (`:67-68`) | — | — | none |
| F.B1 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | AUROC | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | plan:15 (H1b-iii) |
| F.B2 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | AUPRC | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | none |
| F.B3 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | Brier score | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | none |
| F.B4 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | log loss | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | plan:176 (as (q) comparator) |
| F.B5 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | calibration intercept | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | plan:15 |
| F.B6 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | calibration slope | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss only from the 2026-11-27 refit, HJ:345-354, H2J:329-338 (ae99aa3, 2026-11-27) | FP:17, :19; log loss HP:39, H2P:37 | plan:15 |
| F.B7 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| F.B8 | TEST | notes subsample TEST (n 6,164) | 2 (primary FS-B + notes; S14 FS-A + notes) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| F.C1 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | AUROC | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | FP:17, :19; refit code-negative AUROC HP:39, H2P:37 | none |
| F.C2 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | AUPRC | Computed, reported | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | FP:17, :19; refit code-negative AUROC HP:39, H2P:37 | none |
| F.C3 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | Brier score | Computed, results JSON only | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | — | none |
| F.C4 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | log loss | Computed, results JSON only | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | — | plan:176 (as (q) comparator) |
| F.C5 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | calibration intercept | Computed, results JSON only | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | — | none |
| F.C6 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | calibration slope | Computed, results JSON only | FJ:10-29, :50-69 (92eaa88, 2026-09-19); log loss HJ:355-364, H2J:339-348 (ae99aa3, 2026-11-27) | — | none |
| F.C7 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| F.C8 | TEST | code-negative (n 6,057) | 2 (primary FS-B + notes; S14 FS-A + notes) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| F.D1 | TEST | equity subgroups | all | all metrics | Never computed | — | — | plan:17, :21 |
| F.D2 | TEST | 8 availability strata (refit) | 2 (primary FS-B + notes; S14 FS-A + notes) | calibration in the large (observed rate, mean predicted) | Computed, reported | HJ:394-460, H2J:378-444 (ae99aa3, 2026-11-27) | HP:43-56; H2P:41-56 | plan:178 (as (q) comparator) |
| F.D3 | TEST, LLM label (amendment j) | both subsets | 2 (primary FS-B + notes; S14 FS-A + notes) | all metrics | Never computed — not an arm of (j) (plan:84) | — | — | none |
| F.K1 | DEV fit | all | 2 (primary FS-B + notes; S14 FS-A + notes) | Layer-1 coefficients | Computed, reported | FJ:334-345 (92eaa88, 2026-09-19) | FP:9 | none |
| F.K2 | DEV fit | all | refit, primary and S23 input | Layer-1 coefficients of the refit | Computed, results JSON only | HJ:365-370, H2J:349-354 (ae99aa3, 2026-11-27) | — | none |
| F.K3 | DEV out-of-fold | all | cat\|FS-B\|* and cat\|FS-A\|* | Layer-0 structured variant chosen by min \|intercept\| + \|slope − 1\| | Computed, reported | FJ:3-8 (92eaa88, 2026-09-19); rule `fusion_lock.py:35-38` | FP:7 | none |
| F.K4 | TEST, notes subsample | all | primary minus cat\|FS-B\|U | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | FJ:172-194 (92eaa88, 2026-09-19) | FP:30 | plan:15 |
| F.K5 | TEST, notes subsample | all | primary minus cat\|FS-B\|U | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | FJ:172-194 (92eaa88, 2026-09-19) | FP:30 | plan:15 |
| F.K6 | TEST, notes subsample | all | primary minus cat\|FS-B\|U | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | FJ:172-194 (92eaa88, 2026-09-19) | FP:30 | plan:15 |
| F.K7 | TEST, notes subsample | all | S14 minus cat\|FS-B\|U | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | FJ:195-217 (92eaa88, 2026-09-19) | FP:31 | plan:15 |
| F.K8 | TEST, notes subsample | all | S14 minus cat\|FS-B\|U | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | FJ:195-217 (92eaa88, 2026-09-19) | FP:31 | plan:15 |
| F.K9 | TEST, notes subsample | all | S14 minus cat\|FS-B\|U | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | FJ:195-217 (92eaa88, 2026-09-19) | FP:31 | plan:15 |
| F.K10 | TEST | all | fusion minus notes arm (the other base learner) | paired differences | Never computed | — | — | plan:15 ('better base learner') |
| F.K11 | TEST | all | S14 fusion minus cat\|FS-A\|U | paired differences | Never computed | — | — | none |
| F.K12 | TEST | code-negative | any pair | paired differences | Never computed | — | — | none |
| F.K13 | TEST | all | 2 (primary FS-B + notes; S14 FS-A + notes) | 95% intervals for the arm's own AUROC/AUPRC/Brier/calibration | Never computed — `fusion_lock.py:30-31` computes point estimates; intervals only for paired differences | — | — | none |
| F.K14 | operating point | all | all | operating-point measures | Never computed | — | — | none |
| F.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | 2 locked fusion columns | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — locked predictions exist (`fusion_lock.py:84-86`; SK:354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| F.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | 2 locked fusion columns | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — locked predictions exist (`fusion_lock.py:84-86`; SK:354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| F.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | 2 locked fusion columns | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — locked predictions exist (`fusion_lock.py:84-86`; SK:354) | — | — | none |
| F.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | 2 locked fusion columns | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — locked predictions exist (`fusion_lock.py:84-86`; SK:354) | — | — | plan:13, :19 (hypotheses; no metric named) |
| F.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | 2 locked fusion columns | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — locked predictions exist (`fusion_lock.py:84-86`; SK:354) | — | — | none |
| F.G6 | GOLD_HOLDOUT vs chart review | all charts | fusion minus each base learner | paired contrast (H1b-iii) | Never computed — no between-arm difference in `aim1b_evaluate_gold.py:52-64` | — | — | plan:15 |

### Hierarchical Bayesian fusion

| ID | Level | Subset | Model rows | Metric | Status | Results file (first commit, date) | Shown in | Plan text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H.A1 | DEV | notes subsample DEV | 2 (primary FS-B + notes; S23 FS-A + notes) | all performance metrics | Never computed — DEV is used for the posterior only (`hier.py:155-172`) | — | — | plan:174 (evaluation on TEST only) |
| H.B1 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | AUROC | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B2 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | AUPRC | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B3 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | Brier score | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B4 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | log loss | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B5 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration intercept | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B6 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration slope | Computed, reported | HJ:323-332, H2J:307-316 (ae99aa3, 2026-11-27) | HP:36-39; H2P:34-37 | plan:176 |
| H.B7 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| H.B8 | TEST | notes subsample TEST | 2 (primary FS-B + notes; S23 FS-A + notes) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| H.C1 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | AUROC | Computed, reported | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | HP:38-39; H2P:36-37 | plan:176 |
| H.C2 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | AUPRC | Computed, results JSON only — at HEAD on no page; an uncommitted working-copy edit dated 2026-12-18 adds the values below the TEST table of HP and H2P | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | — | plan:176 |
| H.C3 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | Brier score | Computed, results JSON only — at HEAD on no page; an uncommitted working-copy edit dated 2026-12-18 adds the values below the TEST table of HP and H2P | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | — | plan:176 |
| H.C4 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | log loss | Computed, results JSON only — at HEAD on no page; an uncommitted working-copy edit dated 2026-12-18 adds the values below the TEST table of HP and H2P | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | — | plan:176 |
| H.C5 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration intercept | Computed, results JSON only — at HEAD on no page; an uncommitted working-copy edit dated 2026-12-18 adds the values below the TEST table of HP and H2P | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | — | plan:176 |
| H.C6 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration slope | Computed, results JSON only — at HEAD on no page; an uncommitted working-copy edit dated 2026-12-18 adds the values below the TEST table of HP and H2P | HJ:333-343, H2J:317-327 (ae99aa3, 2026-11-27) | — | plan:176 |
| H.C7 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | 95% interval, AUROC/AUPRC/Brier | Never computed | — | — | none |
| H.C8 | TEST | code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | 95% interval, calibration intercept/slope | Never computed | — | — | none |
| H.D1 | TEST | 8 availability strata | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration in the large (observed rate, mean predicted) | Computed, reported | HJ:394-460, H2J:378-444 (ae99aa3, 2026-11-27) | HP:43-56; H2P:41-56 (four strata withheld by suppression) | plan:178 |
| H.D2 | DEV | 8 availability strata | 2 (primary FS-B + notes; S23 FS-A + notes) | calibration in the large | Never computed | — | — | none |
| H.D3 | TEST | equity subgroups | 2 (primary FS-B + notes; S23 FS-A + notes) | all metrics | Never computed | — | — | plan:157 (equity variables never inputs) |
| H.K1 | DEV fit | all | 2 (primary FS-B + notes; S23 FS-A + notes) | convergence diagnostics (split R̂, ESS, divergences per attempt) | Computed, reported | HJ:33-92, H2J:33-76 (ae99aa3, 2026-11-27) | HP:9-17; H2P:9-15 | plan:167 |
| H.K2 | DEV fit | 8 strata | 2 (primary FS-B + notes; S23 FS-A + notes) | posterior weights by stratum, μ and τ | Computed, reported | HJ:93-320, H2J:77-304 (ae99aa3, 2026-11-27) | HP:19-32; H2P:17-30 | plan:158 |
| H.K3 | TEST | all | hierarchical minus stacked refit | paired ΔAUROC, subject-cluster bootstrap interval | Computed, reported | HJ:371-393, H2J:355-377 (ae99aa3, 2026-11-27) | HP:41; H2P:39 | plan:177 |
| H.K4 | TEST | all | hierarchical minus stacked refit | paired ΔAUPRC, subject-cluster bootstrap interval | Computed, reported | HJ:371-393, H2J:355-377 (ae99aa3, 2026-11-27) | HP:41; H2P:39 | plan:177 |
| H.K5 | TEST | all | hierarchical minus stacked refit | paired ΔBrier, subject-cluster bootstrap interval | Computed, reported | HJ:371-393, H2J:355-377 (ae99aa3, 2026-11-27) | HP:41; H2P:39 | plan:177 |
| H.K6 | TEST | all | hierarchical minus stacked refit | paired Δlog loss, Δcalibration intercept, Δcalibration slope | Never computed — `hier.py:131-137` computes three differences | — | — | plan:176-177 (reading open) |
| H.K7 | TEST | code-negative | hierarchical minus stacked refit | paired differences | Never computed — `hier.py:187` passes all admissions only | — | — | plan:176-177 (reading open) |
| H.K8 | TEST | all | hierarchical minus cat\|FS-B\|U | paired differences | Never computed | — | — | none |
| H.K9 | TEST | all and code-negative | 2 (primary FS-B + notes; S23 FS-A + notes) | 95% intervals for the arm's own measures | Never computed — `hier.py:118-124` returns point estimates | — | — | none |
| H.K10 | TEST, LLM label (amendment j) | both subsets | 2 (primary FS-B + notes; S23 FS-A + notes) | all metrics | Never computed | — | — | none |
| H.K11 | operating point | all | 2 (primary FS-B + notes; S23 FS-A + notes) | operating-point measures | Never computed | — | — | none |
| H.G1 | GOLD_HOLDOUT vs chart review | all adjudicated charts (IPW) | none: no GOLD_HOLDOUT prediction exists | IPW AUROC, AUPRC, Brier, calibration intercept and slope, within-cell bootstrap interval, both Insufficient handlings (`aim1b_evaluate_gold.py:5-8`, `:27-43`, `:49-53`) | Never computed — no prediction exists: `hier.py:87-88` reads DEV and TEST only; plan:183 | — | — | plan:13, :19 (hypotheses; no metric named) |
| H.G2 | GOLD_HOLDOUT vs chart review | recovery zone, code−/note+ charts | none: no GOLD_HOLDOUT prediction exists | the same measures restricted to cell code−/note+ (`aim1b_evaluate_gold.py:54-55`) | Never computed — no prediction exists: `hier.py:87-88` reads DEV and TEST only; plan:183 | — | — | plan:13, :19 (hypotheses; no metric named) |
| H.G3 | GOLD_HOLDOUT vs chart review | silver label on the same charts | none: no GOLD_HOLDOUT prediction exists | IPW measures against `note_b` on the adjudicated charts (`aim1b_evaluate_gold.py:56`) | Never computed — no prediction exists: `hier.py:87-88` reads DEV and TEST only; plan:183 | — | — | none |
| H.G4 | GOLD_HOLDOUT vs chart review | silver minus gold | none: no GOLD_HOLDOUT prediction exists | differences in AUROC, AUPRC, Brier (`aim1b_evaluate_gold.py:57`) | Never computed — no prediction exists: `hier.py:87-88` reads DEV and TEST only; plan:183 | — | — | plan:13, :19 (hypotheses; no metric named) |
| H.G5 | GOLD_HOLDOUT vs chart review | subgroups (harness default insurance, gender; floor 20/20) | none: no GOLD_HOLDOUT prediction exists | IPW measures per stratum (`aim1b_evaluate_gold.py:21`, `:58-63`) | Never computed — no prediction exists: `hier.py:87-88` reads DEV and TEST only; plan:183 | — | — | none |

| Arm | Rows | Computed, reported | Computed, results JSON only | Never computed |
| --- | --: | --: | --: | --: |
| Structured | 92 | 56 | 5 | 31 |
| TF-IDF | 47 | 28 | 3 | 16 |
| Embedding heads | 47 | 24 | 3 | 20 |
| Notes-augmented | 46 | 26 | 3 | 17 |
| Stacked fusion | 40 | 17 | 5 | 18 |
| Hierarchical Bayesian fusion | 36 | 13 | 5 | 18 |
| **All** | **308** | **164** | **24** | **120** |

"Computed" here means present in a tracked results file. No number was recomputed for this draft.

---

Registry rows: **none.** The amendment adds no analysis.

---

## Decisions left to Kyle

Where the documents disagree, both readings are listed. No option is preferred.

1. **Whether to commit this amendment at all, and how already-computed rows are labelled.** 188 of 308 rows are dated before this draft (2026-09-19, 2026-10-27, 2026-11-27). The plan's amendments state what had been seen (plan:69, :146).
2. **Subgroup variables for the main arms.** (a) Race, insurance, gender, age band, as computed (`scripts/run0919_aim1b_structured.py:151`). (b) Race, insurance, language, sex, age band, as written in the methods draft (:299) and in the skeleton at HEAD (:279; the working copy of :279 now says there is no language stratum). The plan names race and insurance (plan:21) and lists no variables at plan:65. The gold harness default is insurance and gender (`aim1b_evaluate_gold.py:59`).
3. **Subgroup floor.** (a) ≥50 positives and ≥50 negatives in TEST (plan:65). (b) 20 and 20 at GOLD_HOLDOUT, as written in the harness (`aim1b_evaluate_gold.py:21`).
4. **Laboratory-availability subgroup.** H-calibration names calibration "particularly where laboratory availability differs" (plan:17). No such subgroup exists for the structured arm (`run0919_aim1b_structured.py:151`). The hierarchical fusion has an AST/ALT/platelets stratum flag (plan:154). Whether rows S.E3 and the equity-subgroup rows of the other arms (T.D1, E.D1, A.D1, F.D1, H.D3) enter the list.
5. **"In development" for H-calibration.** (a) DEV out-of-fold calibration (plan:17; values at SP:34-58). (b) TEST calibration, as used in the skeleton's hypothesis row (SK:374).
6. **Log loss.** Named only for amendment (q) (plan:176) and in draft (r) (`AMENDMENT_r_DRAFT.md:78`). Computed only by `run1127_hier_fusion.py:122`, so for the stacked fusion only through the 2026-11-27 refit. Whether log loss is a listed metric for every arm, or for (q) only.
7. **Differences under amendment (q).** (a) Three differences (AUROC, AUPRC, Brier), all admissions only, as computed (`run1127_hier_fusion.py:131-137`, `:187`). (b) plan:176-177 read as differences for all six measures and for both subsets (rows H.K6, H.K7).
8. **The comparator for H1b-iii.** (a) "The better base learner" (plan:15). (b) The primary structured arm, the only comparator of the paired differences (`run0919_fusion_lock.py:70`; SK:325-335). Rows F.K10 and F.K11.
9. **The embedding head in amendment (j).** (a) The logistic-regression head, as written and run (plan:84; JJ:335-414). (b) The LightGBM head kept by the selection rule (NP:151). Row E.J3.
10. **Recovery zone at GOLD_HOLDOUT.** (a) Code−/note+ charts only (`aim1b_evaluate_gold.py:54`; SK:360). (b) All code-negative charts, the analogue of the silver code-negative subset that SP:88 calls "the recovery-zone question in silver-label form". Also whether a between-arm contrast is a listed metric (rows A.G6, F.G6). The harness scores each arm separately (`aim1b_evaluate_gold.py:52-64`), while SK:337 and SK:360 describe the harness as testing the contrasts.
11. **Positive label and Insufficient handling at GOLD_HOLDOUT.** The harness uses Definite or Probable as a "draft collapse" and computes both Insufficient handlings (`aim1b_evaluate_gold.py:8`, `:20`, `:49-50`). Which handling is primary is pending P6-01, and collapsing Possible is pending D1 (SK:424).
12. **Interval method at GOLD_HOLDOUT.** (a) The within-cell stratified bootstrap of the harness (`aim1b_evaluate_gold.py:37-43`). (b) The subject-cluster bootstrap that the methods draft states for Aim 1b model metrics (MD:315). The harness also gives intervals for calibration intercept and slope; no silver level does.
13. **Intervals for the fusion arms' own measures.** Point estimates only (`run0919_fusion_lock.py:30-31`; `run1127_hier_fusion.py:118-124`), against intervals for every other arm at TEST. Rows F.K13 and H.K9.
14. **Operating points.** The rule (maximum F1 on DEV out-of-fold over a quantile grid from 0.5 to 0.995, CatBoost only; `run0919_aim1b_structured.py:128-134`) is not in the plan (plan:17 says "post-hoc threshold tuning"). Whether operating-point rows apply to the other arms (rows *.K "operating-point measures") and to GOLD_HOLDOUT (S.K16). Draft (r) names F1 at a DEV threshold for its own arm (`AMENDMENT_r_DRAFT.md:82`).
15. **The calibration-difference flag** (|Δintercept| > 0.5 or |Δslope| > 0.25), an analyst threshold (`run0919_aim1b_structured.py:156`; SP:143). Whether it is a listed metric.
16. **Variants at each level.** Amendment (b) says the three variants are "reported side by side" (plan:56). Embedding heads have only one fit each (`run0919_notes_embed_arm.py:64-67`; row E.D3). XGBoost and LightGBM were not fitted on FS-AVAIL (`run0919_aim1b_structured.py:115`). At GOLD_HOLDOUT, the harness scores every column of the prediction file given to it (`aim1b_evaluate_gold.py:48`).
17. **Code-negative measures shown.** Brier and calibration on code-negative admissions are in the results files for every arm and on no page at HEAD (rows marked "results JSON only"). Plan (q) lists all six measures for code-negative admissions (plan:176).
18. **GOLD_HOLDOUT rows for the hierarchical fusion** (H.G1–H.G5). Under plan:183, scoring it needs a further amendment committed before any adjudication exists. Whether this amendment lists those rows, or they are left out.
