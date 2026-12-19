# Phase 8.3 — triage of the 24 open items of the Aim 1b pre-specification audit

2026-12-18 (run_2026-12-18b). Source: "Open items surfaced by this audit", `docs/run_2026-12-18/phase4_aim1b_prespec_audit.md:288–315` (P4). Working-tree edits only; nothing staged or committed.

**Classes.**
- **(i) addressed by a draft of this run, needs Kyle to sign** — items 5 (draft amendment (s), `docs/run_2026-12-18b/amendment_s_DRAFT.md`), 14 and 23 (draft amendment (t), `docs/run_2026-12-18b/amendment_t_DRAFT.md`). Neither draft is in force. No item is fully "fixed by this run".
- **(ii) documentation-only** — wording that is wrong or missing and whose fix decides nothing. Fixed now in the working tree, except in files this run may not edit; for `docs/manuscript_methods_draft.md`, `docs/reference_standard.md` and `README.md` the edit is proposed at the end, within a single line.
- **(iii) needs Kyle** — the fix chooses between analyses, changes what is claimed as pre-specified, or depends on an open decision.

**Counts.** (i) 3 · (ii) 15 · (iii) 6 · total 24.

## Table of the 24 items

| # | Item (P4 wording, short) | Class | What was done |
| --: | --- | --- | --- |
| 1 | Results skeleton never names the Charlson variant | (ii) | Skeleton line 197 now names `charlson_noliver` for FS-A and FS-B and states that FS-AVAIL has none. |
| 2 | Charlson variant not named on the augmented-model, fusion, hierarchical-fusion and locked-prediction pages, or in amendment (q) | (ii) | Named on `docs/aim1b_notes.md:165`, `docs/aim1b_fusion.md:7`, `docs/aim1b_hier_fusion.md:7`, `docs/aim1b_hier_fusion_S23.md:7`, and skeleton line 310. Not edited: `docs/aim1b_locked_predictions.md` (lock record) and the plan's amendment (q) (`docs/analysis_plan_prespecified.md:148–183`), both protected. |
| 3 | "Label axis" used for the code axis | (ii) | `docs/aim1b_structured.md:20` annotated (the JSON wording is kept and the axis named). Proposed single-line edit for methods line 186 (below). Not edited: `scripts/run0919_features.py:88` and `docs/run_2026-09-19/results/feature_classification.json:101` (protected locations). |
| 4 | Liver-inclusive Charlson by cell shown without a pointer to the leak finding | (ii) | Pointer added to the table heading, `docs/predefinition_descriptives.md:550`. |
| 5 | `n_diagnoses` counts every diagnosis row, phenotype codes included, and is a feature | (i) | Addressed by draft amendment (s); needs Kyle to sign. Nothing edited. |
| 6 | Embedding heads have no weighted or prior-corrected variant | (ii) | Stated on `docs/aim1b_notes.md:151` and in checklist row M-14 (line 54). Proposed single-line edit for methods line 194 (shared with item 7). Whether this is recorded as a departure from amendment (b) is not stated anywhere by this run. |
| 7 | XGBoost and LightGBM not fitted on FS-AVAIL while three documents say every learner and feature set | (ii) | Checklist lines 54 (M-14) and 82 (R-5) corrected; skeleton line 197 states it. Proposed single-line edit for methods line 194. |
| 8 | Skeleton tables carrying the unweighted variant only, or omitting rows | (ii) | Labels and pointers added at skeleton lines 191, 227 and 251. Whether the W and C rows are added to those tables is not decided here. |
| 9 | Methods TF-IDF table is unweighted only | (ii) | Proposed single-line edit for methods line 221. |
| 10 | TF-IDF imbalance variant in fusion Layer 0 fixed in code; no document says so | (ii) | Stated at `docs/aim1b_fusion.md:7`, skeleton line 310 and checklist line 56 (M-16). Proposed single-line edit for methods line 253. |
| 11 | Mid-run selection-metric disclosure exists only in the embedding-arm paragraph | (ii) | Pointers to methods §10.5 at skeleton line 225 and checklist line 55 (M-15). Proposed single-line edits for methods lines 198 and 252. Skeleton line 294 ("pre-stated") is item 12 and was not touched. |
| 12 | "Pre-stated rule" and "specified before the arm was run" have no dated document other than a script commit | (iii) | Rewording changes a timing claim; open as `docs/run_2026-12-18/FINAL_REPORT.md` §2, row 8a, and depends on D-04 / N-07. Nothing edited. |
| 13 | Other in-run selection rules (calibration rule for the structured Layer-0 variant, maximum-F1 threshold, early stopping on log loss) not in the plan and not covered by the methods §10.5 sentence | (iii) | Adding a disclosure that these were fixed during the run changes what is claimed as pre-specified (same row 8a; D-04 / N-07). Nothing edited. |
| 14 | Metrics reported for the main arms without a plan entry | (i) | Addressed by draft amendment (t); needs Kyle to sign. Checklist line 57 names (t) as not in force. |
| 15 | Amendment (q) results absent from the skeleton, the methods draft and the checklist | (ii) | Checklist rows updated (Phase 8.1: lines 18, 35, 45, 53, 55, 56, 57, 58, 59, 80, 81, 82, 83, 84). Skeleton line 310 now points to the two (q) pages. Methods text drafted in `docs/run_2026-12-18b/methods_p_q_DRAFT.md` (Phase 8.2), not applied: it is a new subsection, so it cannot be a single-line edit. |
| 16 | Amendment (q)'s code-negative measures other than AUROC are in the JSON only | (ii) | Added from the JSON to `docs/aim1b_hier_fusion.md:43` and `docs/aim1b_hier_fusion_S23.md:41`, with file and keys cited. |
| 17 | Amendment (j) partly reported in the skeleton and not described in the methods draft | (ii) | Skeleton line 502 points to the code-negative results and the AUPRC differences in `docs/aim1b_llm_label.md`. Proposed single-line edit for methods line 371. Adding those rows to Table 6e is not done here. |
| 18 | Amendment (j) re-scores the logistic-regression embedding head; the kept head is LightGBM | (ii) | Skeleton line 502 states which head the row is. Which head amendment (j) should have named is not addressed. |
| 19 | "Language" listed as a subgroup variable in three documents, not in the code | (ii) | Checklist line 84 (R-7) and skeleton line 279 corrected. Proposed single-line edit for methods line 299. |
| 20 | Calibration by laboratory-availability subgroup, named in H-calibration, not reported for the main arms | (iii) | Needs either a new analysis or a statement of how the hypothesis row is read; that chooses between analyses. Nothing edited. |
| 21 | H-calibration says "in development"; the skeleton's hypothesis row uses TEST intercepts | (iii) | Which values the row uses (DEV or TEST) chooses between analyses. Nothing edited. |
| 22 | H1b-iii names "the better base learner"; paired differences exist against the structured arm only | (iii) | Needs a further paired comparison or a restatement of the row; that chooses between analyses. Nothing edited. |
| 23 | Gold-stage metrics and the subgroup floor of 20 are defined in the harness, not in the plan | (i) | Addressed by draft amendment (t); needs Kyle to sign. Nothing edited. |
| 24 | Amendment (r) is an unsigned draft | (iii) | Not fixed: decisions 2–5 of the draft are open (`docs/run_2026-12-18/FINAL_REPORT.md` §2, rows 9–12). Nothing edited. |

## Every edit made (outside the checklist rows of Phase 8.1)

Line numbers are after the edit. Every replacement is within one line except the two additions in the hierarchical-fusion pages, each a blank line plus one new paragraph line. In this table, `\|` stands for a literal pipe in the file.

| # | File | Line | Old text | New text | Evidence |
| --: | --- | --: | --- | --- | --- |
| 1, 7 | `docs/manuscript_results_skeleton.md` | 197 | "… FS-AVAIL = 42 availability/volume." | adds: "FS-A and FS-B include the liver-excluded Charlson index (`charlson_noliver`); FS-AVAIL has no Charlson variable; the full index is never a feature (`docs/charlson_validation.md`). XGBoost and LightGBM were not fitted on FS-AVAIL (`scripts/run0919_aim1b_structured.py:115`)." | `docs/run_2026-09-19/results/feature_classification.json:49`, `:56–99`, `:113`; `scripts/run0919_aim1b_structured.py:23–24`, `:115`; P4 §1.2 |
| 2 | `docs/aim1b_notes.md` | 165 | "DEV 19,872 · TEST 5,108." | adds: "FS-B includes the liver-excluded Charlson index (`charlson_noliver`); the full index is never a feature (`docs/charlson_validation.md`)." | `scripts/run0919_notes_embed_arm.py:78–79`; `feature_classification.json:49`; P4 §1.3 |
| 2, 10 | `docs/aim1b_fusion.md` | 7 | "notes model = `tfidf\|S\|unweighted` (tfidf). Layer 1:" | "notes model = `tfidf\|S\|unweighted` (tfidf; the unweighted TF-IDF variant is set in `scripts/run0919_fusion_lock.py:40`, and the DEV OOF AUPRC rule compares it with the embedding head only). Both structured inputs carry the liver-excluded Charlson index (`charlson_noliver`), not the full index (`docs/charlson_validation.md`). Layer 1:" | `scripts/run0919_fusion_lock.py:40`, `:46`; P4 §1.3, §2.3 |
| 2 | `docs/aim1b_hier_fusion.md` | 7 | "… partially pooled." | adds: "The structured input carries the liver-excluded Charlson index (`charlson_noliver`), not the full index (`docs/charlson_validation.md`); no Charlson variable defines a stratum." | `scripts/run1127_hier_fusion.py:82–83`, `:89–95`; P4 §1.3 |
| 2 | `docs/aim1b_hier_fusion_S23.md` | 7 | same | same | `scripts/run1127_hier_fusion.py:83`, `:310`; P4 §1.3 |
| 2, 10, 15 | `docs/manuscript_results_skeleton.md` | 310 | "… (selected as `tfidf\|S\|unweighted`, the better of TF-IDF and the embedding head on DEV out-of-fold AUPRC)." | "… on DEV out-of-fold AUPRC; the unweighted TF-IDF variant is set in `scripts/run0919_fusion_lock.py:40`, and the rule compares it with the embedding head only). Both structured inputs carry the liver-excluded Charlson index (`charlson_noliver`). The hierarchical Bayesian fusion of amendment (q) and its sensitivity S23 have no table in this file; they are in `docs/aim1b_hier_fusion.md` and `docs/aim1b_hier_fusion_S23.md`." | as above; `git show HEAD:docs/manuscript_results_skeleton.md \| grep -ci hierarch` = 0; README:69, :193 |
| 3 | `docs/aim1b_structured.md` | 20 | "code_positive — phenotype code (label axis);" | "code_positive — phenotype code (label axis; this is the code axis of the 2×2 — the model label is the note axis, `note_b`);" | `docs/analysis_plan_prespecified.md:58`; `docs/charlson_validation.md:7`; `scripts/run0919_aim1b_structured.py:30` |
| 4 | `docs/predefinition_descriptives.md` | 550 | "### Charlson Comorbidity Index by 2×2 cell (Quan 2005 crosswalk, Charlson weights)" | "### Charlson Comorbidity Index by 2×2 cell (Quan 2005 crosswalk, Charlson weights; full index, liver categories included — see `docs/charlson_validation.md` §2, where the code−/note+ SMD of −0.356 becomes +0.004 once both liver categories are removed)" | `docs/charlson_validation.md:38–44` (−0.3563 → +0.0037); `scripts/comorbid_cluster.py:95`, `:132–153` (full index); METH:186 |
| 6 | `docs/aim1b_notes.md` | 151 | "… head kept by DEV OOF AUPRC: **lgbm**." | adds: "Each head was fitted once, unweighted; no weighted or prior-corrected variant was fitted for the embedding heads (`scripts/run0919_notes_embed_arm.py:64-67`)." | `scripts/run0919_notes_embed_arm.py:64–67` |
| 8 | `docs/manuscript_results_skeleton.md` | 191 | "… S 0.833 / 0.352." | adds: "Weighted and prior-corrected values are not given here; all three imbalance variants are in `docs/aim1b_notes.md` §8.1." | `docs/aim1b_notes.md:43–53` (P4 §2.2) |
| 8 | `docs/manuscript_results_skeleton.md` | 227 | "#### 4b-i. Within code-negative TEST admissions only (n = 74,109, 4,555 positive)" | "… (n = 74,109, 4,555 positive; unweighted variants only — all three variants are in `docs/aim1b_structured.md`, "Within code-negative admissions only")" | skeleton :231–237 (U only); `docs/aim1b_structured.md:88–112` |
| 8 | `docs/manuscript_results_skeleton.md` | 251 | "#### 4b-iii. … (descriptive; no threshold is proposed for use)" | "… (descriptive; no threshold is proposed for use; FS-A and FS-B only — the FS-AVAIL rows are in `docs/aim1b_structured.md`, "Thresholds")" | skeleton :255–260; `docs/aim1b_structured.md:114–126` |
| 11 | `docs/manuscript_results_skeleton.md` | 225 | "… Runtime 3,953 s." | adds: "When the selection metric was fixed is stated in `docs/manuscript_methods_draft.md` §10.5." | METH:242 |
| 16 | `docs/aim1b_hier_fusion.md` | 42–43 (new) | — (blank line and paragraph inserted after line 41) | "Code-negative TEST admissions (n = 6,057, 286 positive; `docs/run_2026-11-27/results/hier_fusion.json`, keys `test.hierarchical.code_negative_only` and `test.stacked_refit.code_negative_only`; added 2026-12-18 from the JSON, the script was not rerun): hierarchical AUPRC 0.369, Brier 0.0380, log loss 0.1458, intercept -0.47, slope 0.92; stacked_refit AUPRC 0.353, Brier 0.0386, log loss 0.1481, intercept -0.47, slope 0.91. Code-negative AUROC is in the table above." | `hier_fusion.json:333–341`, `:355–363` |
| 16 | `docs/aim1b_hier_fusion_S23.md` | 40–41 (new) | — (inserted after line 39) | same form: hierarchical AUPRC 0.394, Brier 0.0370, log loss 0.1430, intercept -0.47, slope 0.95; stacked_refit AUPRC 0.384, Brier 0.0375, log loss 0.1450, intercept -0.48, slope 0.96. | `hier_fusion_S23.json:317–325`, `:339–347` |
| 17, 18 | `docs/manuscript_results_skeleton.md` | 502 | "TEST admissions of the subsample: 6,164. No model was retrained." | adds: "The embedding row is the logistic-regression head named in amendment (j), not the LightGBM head kept by the selection rule (`docs/aim1b_notes.md` §8.2). Amendment (j) also specifies results on code-negative TEST admissions and the AUPRC difference with its interval; both are in `docs/aim1b_llm_label.md` and not in this table." | PLAN:84, :86; `docs/aim1b_notes.md:151`; `docs/aim1b_llm_label.md:9–27`; skeleton :504–511 |
| 19 | `docs/manuscript_results_skeleton.md` | 279 | "Computed per race, insurance, language, sex and age-band stratum for all nine CatBoost rows," | "Computed per race, insurance, sex and age-band stratum (no language stratum; `scripts/run0919_aim1b_structured.py:151`) for all nine CatBoost rows," | `scripts/run0919_aim1b_structured.py:151`; P4 §4.4 |
| 6, 7 | `docs/tripod_ai_checklist.md` | 54 (M-14) | see `phase8_tripod_changes.md`, "Line 54" | see same | same |
| 7, 19 | `docs/tripod_ai_checklist.md` | 82, 84 | part of the Phase 8.1 row updates; see `phase8_tripod_changes.md` | | |

**Generated pages.** Several edited files are written by scripts; a rerun of the script would drop the edit: `docs/aim1b_structured.md`, `docs/aim1b_notes.md`, `docs/aim1b_fusion.md` (`scripts/run0919_aim1b_reports.py`); `docs/aim1b_hier_fusion.md`, `docs/aim1b_hier_fusion_S23.md` (`scripts/run1127_hier_fusion.py`); `docs/predefinition_descriptives.md` (`scripts/comorbid_cluster.py:137`); the skeleton's Tables 6–7 and the checklist's TRIPOD-LLM block (`scripts/run1110_manuscript_llm.py`). `scripts/` was not edited. `scripts/run0919_verify_doc_numbers.py` checks the numbers in the skeleton, the checklist, `aim1b_notes.md` and `aim1b_structured.md`; it was not run. The only new numbers in those four files are line references, seeds and the counts already listed in `phase8_tripod_changes.md`; the new numbers in the two hierarchical-fusion pages are copied from the JSON keys named on the page.

## Proposed single-line edits not applied

Each replaces text within one line; no line is added or removed. Each old substring was checked to occur exactly once in the file (`grep -o -F … | wc -l` = 1).

### `docs/manuscript_methods_draft.md`

| Item | Line | Exact old substring | Exact new substring | Evidence |
| --: | --: | --- | --- | --- |
| 3 | 186 | `(it is the label axis of the comparison)` | `(it defines the code axis of the comparison; the model label is the note axis)` | PLAN:58; `docs/charlson_validation.md:7`; `scripts/run0919_aim1b_structured.py:30` |
| 6, 7 | 194 | `Three imbalance variants are trained and reported side by side for every learner and feature set, rather than one being chosen:` | `Three imbalance variants are trained and reported side by side for every structured learner and feature set fitted (CatBoost on FS-A, FS-B and FS-AVAIL; XGBoost and LightGBM on FS-A and FS-B), for the three TF-IDF text variants and for the notes-augmented model, rather than one being chosen (the two embedding heads were fitted unweighted only):` | `scripts/run0919_aim1b_structured.py:115`; `scripts/run0919_notes_tfidf.py:44–65`; `scripts/run0919_notes_embed_arm.py:64–67`, `:101–112`; METH:293 ("21 learner × feature-set × variant combinations") |
| 11 | 198 | `ranked by mean DEV out-of-fold AUPRC on FS-A unweighted)` | `ranked by mean DEV out-of-fold AUPRC on FS-A unweighted; when this metric was fixed is stated in §10.5)` | METH:242 |
| 9 | 221 | `TEST performance (unweighted):` | ``TEST performance (unweighted; the weighted and prior-corrected rows for all three text variants are in `docs/aim1b_notes.md` §8.1 and results Table 4a):`` | `docs/aim1b_notes.md:17–25`; skeleton :179–189 |
| 11 | 252 | `the better of TF-IDF and the embedding head by DEV out-of-fold AUPRC)` | `the better of TF-IDF and the embedding head by DEV out-of-fold AUPRC, a metric fixed during the 19 September run, §10.5)` | METH:242 |
| 10 | 253 | see the block below the table (the substring contains pipe characters) | see below | `scripts/run0919_fusion_lock.py:40`, `:46` |
| 19 | 299 | `computed for race, insurance, language, sex and age band under all nine CatBoost model rows` | `computed for race, insurance, sex and age band under all nine CatBoost model rows` | `scripts/run0919_aim1b_structured.py:151`; `docs/aim1b_structured.md:141–553` |
| 17 | 371 | `Sentence-level validation by two credentialed annotators has not started.` | ``Sentence-level validation by two credentialed annotators has not started. Under amendment (j) (S17), the locked TEST predictions of six Aim 1b arms were re-scored against this arm's label (`docs/aim1b_llm_label.md`).`` | PLAN:84–88 (six arms named at :84); `docs/aim1b_llm_label.md:3–27` |

Item 10, line 253, exact old substring (one line):

```
The notes model was `tfidf|S|unweighted`:
```

Exact new substring (one line):

```
The notes model was `tfidf|S|unweighted` (the unweighted TF-IDF variant is set in `scripts/run0919_fusion_lock.py`, and the rule compares it with the embedding head only):
```

### `docs/reference_standard.md`

None. No documentation-only item among the 24 concerns this file.

### `README.md`

None. No documentation-only item among the 24 concerns this file. (README:69, :74 and :193 already describe amendment (q); README:80 lists language among the Aim 1c groups as a question, not as a computed subgroup of the structured arm.)

## Not settled

- Items 2 and 3 cannot be completed in the protected locations (plan, lock record, `scripts/`, `docs/run_*`); the wording there is unchanged.
- Item 15's methods text is a multi-line insertion and is left as a draft (Phase 8.2).
- Whether the skeleton's unweighted-only tables (item 8) and Table 6e (item 17) get the missing rows is not decided; only labels and pointers were added.
