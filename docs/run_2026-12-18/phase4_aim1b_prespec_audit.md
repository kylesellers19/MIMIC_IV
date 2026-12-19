# Phase 4 — Aim 1b pre-specification audit

2026-12-18. Read-only cross-reference of the plan, the Aim 1b documents, the scripts and the tracked aggregate JSONs; no refit, no computation, no script run, no file under `data/`, `models/`, `logs/`, `runs/`, `diagnostics/` or `notebooks/` opened.
No recommendation is made and no preferred answer is stated; decisions are listed as open items only. "The plan" means `docs/analysis_plan_prespecified.md` through amendment (q); `docs/run_2026-11-29/AMENDMENT_r_DRAFT.md` is an unsigned draft and is not counted.

Abbreviations for file names used below:
`plan` = `docs/analysis_plan_prespecified.md` · `methods` = `docs/manuscript_methods_draft.md` · `skeleton` = `docs/manuscript_results_skeleton.md` · `structured.md` = `docs/aim1b_structured.md` · `notes.md` = `docs/aim1b_notes.md` · `tripod` = `docs/tripod_ai_checklist.md` · `structured.py` = `scripts/run0919_aim1b_structured.py` · `features.py` = `scripts/run0919_features.py` · `validation.py` = `scripts/run0919_charlson_validation.py` · `embed_arm.py` = `scripts/run0919_notes_embed_arm.py` · `tfidf.py` = `scripts/run0919_notes_tfidf.py` · `fusion_lock.py` = `scripts/run0919_fusion_lock.py` · `hier.py` = `scripts/run1127_hier_fusion.py` · `fc.json` = `docs/run_2026-09-19/results/feature_classification.json`.
Variants: U = unweighted, W = weighted, C = weighted+corrected (prior-corrected).

---

## 1. Charlson

**Verified with exceptions: in the code, every structured model of record takes `charlson_noliver` (FS-A, FS-B) or no Charlson variable at all (FS-AVAIL), and no liver-inclusive index enters any model; the exceptions are in the documents — the results skeleton and five Aim 1b result pages never name the Charlson variant, and the code axis is called the "label axis" in four places while the plan names the note axis as the label.**

### 1.1 How the repository states the leakage path

The path as documented runs from the **code axis** into the features; the model label is the note-rule output (`df["y"] = df.note_b.astype(int)`, `structured.py:30`). No document describes the Charlson liver categories as leaking the label itself.

- `plan:58` — "**(d) Liver-excluded Charlson index for modeling (Phase 4.2).** Reason: the Quan mild-liver category contains K76.0 and 571.x, the phenotype's own codes, so the full index leaks the code axis into a model whose label is the note axis. `charlson_noliver` removes both liver categories. No result from this analysis had been seen when it was added."
- `plan:37` — registry row S11, "Charlson index validated against comorbidipy; liver-excluded index for modeling".
- `docs/charlson_validation.md:7` — "A second, separate concern: the Quan *mild liver disease* category contains K76.0 and the whole 571.x block — the phenotype's own codes — so the full index would leak the code axis into a model whose label is the note axis."
- `docs/charlson_validation.md:46-57` — the leak check per code (K76.0, 571.8, 571.9 inside mild-liver; K75.81 not); `:61` — "The full index is never a feature (Phase 7 exclusion list)."
- `docs/run_2026-09-19/results/charlson_validation.json:2-7` (leak check), `:146-149` (SMD with and without the liver categories), `:239-242` (share of admissions whose score changes).
- `structured.md:13` — "Never a feature: the four phenotype codes or anything derived from them; the full Charlson index (contains K76.0/571.x — `docs/charlson_validation.md`)"; `structured.md:20` — "charlson (full) — contains K76.0/571.x — leaks the code axis".
- `methods:182` — FS-B contains "the liver-excluded Charlson index"; `methods:186` — the full index is excluded "because Quan's mild-liver category contains K76.0, 571.8 and 571.9 and therefore leaks the code axis into a model whose label is the note axis" and "`charlson_noliver` is the variable used for modelling."
- `tripod:45` (item M-10) — names the full Charlson index among the leakage exclusions.
- Code: `features.py:2-3` (docstring), `features.py:91` (exclusion reason), `fc.json:113`, `validation.py:24-28` (leak check), `scripts/run0919_aim1b_reports.py:18` (the sentence rendered at `structured.md:13`).
- Tests: `tests/test_run0919_invariants.py:72-73` (no feature named `charlson`; `charlson_noliver` is in the clinical list), `:102-105` (the three codes fall in the mild-liver category).
- Run records: `docs/run_2026-09-19/RUN_LOG.md:85`, `:156`; `docs/run_2026-09-19/FINAL_REPORT.md:32`.

### 1.2 Which Charlson variable enters each feature set (from the code)

| Step | Evidence |
| --- | --- |
| The liver-excluded index is built by dropping both liver categories | `validation.py:23` — `cats["charlson_noliver"] = sum(CH[c][0] * cats[c] for c in CH if c not in ("mild_liver", "severe_liver"))` |
| The same parquet also stores the full index (`charlson_project`) | `validation.py:22`, `:94` |
| The feature builder selects only the liver-excluded column from that parquet | `features.py:49` — `SELECT hadm_id, charlson_noliver FROM read_parquet(...)` |
| `charlson_noliver` is classified clinical; the full index is on the exclusion list | `features.py:83`, `:91`; `fc.json:49`, `:113` |
| The feature table written to disk holds only identifiers, the three equity strata and the classified lists | `features.py:92` |
| Feature sets are read from the classification JSON, nothing else | `structured.py:23-24` — `FS = {"FS-A": cls["clinical"] + cls["availability"], "FS-B": cls["clinical"], "FS-AVAIL": cls["availability"]}` |
| `features.py` and `fc.json` are unchanged since their first commit (`db5a460`, 2026-09-19 13:00:51 −04:00); `structured.py` changed once afterwards, adding only the lock guard (`fcd572b`) | `git log`, `git diff db5a460 HEAD` |

| Feature set | Charlson variable in it | Where |
| --- | --- | --- |
| FS-A (clinical + availability) | `charlson_noliver` | `fc.json:49`; `structured.py:24` |
| FS-B (clinical) | `charlson_noliver` | `fc.json:49`; `structured.py:24`; `methods:182` |
| FS-AVAIL (availability/volume) | none | `fc.json:56-99` (no Charlson entry); `structured.py:24` |

### 1.3 Structured models of record and their Charlson input

| Model(s) of record | Feature input | Charlson variable | Code reference |
| --- | --- | --- | --- |
| CatBoost × FS-A, FS-B, FS-AVAIL × U, W, C (9 rows) | `FS[fs]` | `charlson_noliver` (FS-A, FS-B); none (FS-AVAIL) | `structured.py:115-126`, `:137-143` |
| XGBoost × FS-A, FS-B × U, W, C (6 rows) | `FS[fs]` | `charlson_noliver` | same |
| LightGBM × FS-A, FS-B × U, W, C (6 rows) | `FS[fs]` | `charlson_noliver` | same |
| (C rows are the W model's logit shifted by −log(w), no extra fit; 14 fitted structured model files) | — | — | `structured.py:75`, `:122`, `:141`; `docs/run_2026-09-19/results/locked_predictions.json:54-106` |
| Hyperparameter tuning fits (FS-A, unweighted) | `FS["FS-A"]` | `charlson_noliver` | `structured.py:104-112` |
| Secondary population S13, imaging-observed: CatBoost × FS-A, FS-B × U, W, C | `FS[fs]` | `charlson_noliver` | `structured.py:173-180` |
| Notes-augmented model: CatBoost on FS-B + 64 embedding components × U, W, C | `FSB = cls["clinical"]` | `charlson_noliver` | `embed_arm.py:78-79`, `:93-112` |
| Stacked fusion, Layer 0 primary: `cat\|FS-B\|unweighted` + `tfidf\|S\|unweighted` | stored predictions of the FS-B model; Layer 1 sees two logits only | `charlson_noliver`, through the FS-B model | `fusion_lock.py:33-40`, `:56-59`; `docs/run_2026-09-19/results/aim1b_fusion.json:3-8` |
| Stacked fusion, sensitivity S14: `cat\|FS-A\|unweighted` + notes | stored predictions of the FS-A model | `charlson_noliver`, through the FS-A model | same |
| Hierarchical Bayesian fusion, primary (amendment q): `cat\|FS-B\|unweighted` + `tfidf\|S\|unweighted` | same stored predictions; strata from `n_notes_dc`, `liver_imaging_any_pre`, `first_val_AST/ALT/Platelets` | `charlson_noliver`, through the FS-B model; no Charlson variable among the strata | `hier.py:82-83`, `:89-95`; `docs/run_2026-11-27/results/hier_fusion.json:4-8` |
| Hierarchical Bayesian fusion, S23: `cat\|FS-A\|unweighted` + notes | same | `charlson_noliver`, through the FS-A model | `hier.py:83`, `:310`; `docs/run_2026-11-27/results/hier_fusion_S23.json:4-8` |

Corroboration in the aggregate results: `charlson_noliver` appears in the SHAP lists of FS-A and FS-B (`docs/run_2026-09-19/results/aim1b_structured.json:3593`, `:3731`; `structured.md:629`, `:661`); no feature named `charlson` or `charlson_project` appears in `aim1b_structured.json`, `aim1b_fusion.json`, `aim1b_notes_arm.json`, `locked_predictions.json` or the two `hier_fusion*.json` files.

### 1.4 Places where a liver-inclusive Charlson is used

| Where | What | Enters a model? |
| --- | --- | --- |
| `scripts/comorbid_cluster.py:95`, `:132-153` | full index by 2×2 cell with SMDs (descriptive) | no |
| `docs/predefinition_descriptives.md:550-557` | the table that script writes, including the −0.356 SMD; the page has no other occurrence of "Charlson" and no pointer to `docs/charlson_validation.md` | no |
| `validation.py:22`, `:48-54`, `:80-82` | `charlson_project`, for the comparison with comorbidipy and the SMD comparison | no |

No structured model, augmented model or fusion input reads a liver-inclusive index in the scripts read.

### 1.5 Code and documents: disagreements and wording differences

- **"Label axis".** `features.py:88` — `"code_positive": "phenotype code (label axis)"` — repeated in `fc.json:101` and `structured.md:20`; `methods:186` — "the phenotype code itself (it is the label axis of the comparison)". `plan:58` and `docs/charlson_validation.md:7` name the note axis as the label, and the fitted label is `note_b` (`structured.py:30`).
- **"The phenotype's own codes".** `plan:58` says the mild-liver category contains "K76.0 and 571.x, the phenotype's own codes" and `structured.md:13` says "K76.0/571.x"; `docs/charlson_validation.md:50-57` shows three of the four phenotype codes inside it and K75.81 outside. Not a contradiction; the plan sentence does not mention K75.81.
- No disagreement was found between the code and the documents on which Charlson variable is a model feature.

### 1.6 Where a reader would look and the Charlson variant is not stated

| Place | State |
| --- | --- |
| `skeleton`, Table 4b header (`:195-197`) and the whole file | "Charlson" occurs 0 times in the skeleton |
| `notes.md:161-174` (§8.3, notes-augmented model on FS-B) | not mentioned |
| `docs/aim1b_fusion.md` | not mentioned |
| `docs/aim1b_hier_fusion.md`, `docs/aim1b_hier_fusion_S23.md` | not mentioned |
| `plan:148-183` (amendment q) | not mentioned (inputs are named as model columns, `plan:150`) |
| `docs/aim1b_locked_predictions.md` | not mentioned |
| `methods` §10.8 deviations (`:277-295`) and §13 limitations (`:323-339`) | not mentioned (it is in §10.3, `:182`, `:186`) |
| `README.md` | one occurrence, the pipeline table row (`:185`); the Aim 1b description does not name the variant |

### 1.7 Adjacent fact, outside the Charlson question

`n_diagnoses` is a feature of FS-A and FS-AVAIL (`fc.json:85`; `features.py:85`). It is defined as a count of all diagnosis rows of the admission (`scripts/masld_config.py:61`, `:68`), which includes a phenotype code when one is present. `structured.md:13` says "Never a feature: the four phenotype codes or anything derived from them". No document read discusses `n_diagnoses` in relation to the code axis. The etiology flags in FS-B (`etio_*`) are built from code lists that do not contain the four phenotype codes (`scripts/cmrf.py:108-115`).

---

## 2. Imbalance variants

**Verified with exceptions: U, W and C are all tabulated for every structured learner × feature set that was fitted, for TF-IDF U/M/S and for the notes-augmented model, in `structured.md`, `notes.md` and the skeleton's main TEST tables; the exceptions are that the embedding heads have no weighted variant in the code or in any document, XGBoost and LightGBM were not fitted on FS-AVAIL, both fusions take unweighted inputs only, and the skeleton's and the methods draft's secondary tables are in several places unweighted only.**

What the plan says — `plan:56`: "**(b) Competing calibration expectation (Phases 7–9).** Class weighting inflates predicted risk for the same reason synthetic oversampling does, so the 7 September expectation (slope near 1, intercept near 0 under weighting) is tested, not assumed: unweighted, weighted, and weighted-with-analytic-prior-correction variants are all trained and reported side by side."

What the documents claim — `methods:194`: "Three imbalance variants are trained and reported side by side for every learner and feature set, rather than one being chosen"; `tripod:54`: "Three variants reported side by side for every learner and feature set"; `tripod:82`: "three learners × three feature sets × three imbalance variants".

### 2.1 What was fitted (code)

| Arm | Variants fitted | Code |
| --- | --- | --- |
| Structured: CatBoost × FS-A, FS-B, FS-AVAIL | U, W, C | `structured.py:115-126` |
| Structured: XGBoost, LightGBM × FS-A, FS-B | U, W, C | `structured.py:115` |
| Structured: XGBoost, LightGBM × FS-AVAIL | not fitted | `structured.py:115` — `(["FS-A", "FS-B", "FS-AVAIL"] if l == "cat" else ["FS-A", "FS-B"])` |
| TF-IDF × text variants U, M, S | U, W, C | `tfidf.py:44-65` |
| Embedding heads (logistic regression, LightGBM; text variant S) | one unweighted fit per head; no class weight, no correction | `embed_arm.py:64-67` |
| Notes-augmented (FS-B + 64 components) | U, W, C (code-negative metrics for U and W only) | `embed_arm.py:101-112`, `:108`, `:111` |
| Stacked fusion | one fit per structured input; Layer-0 inputs are the U columns | `fusion_lock.py:38-40`, `:56-59` |
| Hierarchical Bayesian fusion | one fit per structured input; inputs are the U columns | `plan:150`; `hier.py:82-83` |

The 21 structured rows, 9 TF-IDF rows, 2 embedding heads, 3 augmented rows and 2 fusion arms are the 37 locked columns (`docs/aim1b_locked_predictions.md:9`; `skeleton:354`).

### 2.2 Which variants appear in each document

"all" = U, W and C. "—" = the arm or table is not in that document. Line numbers are the table rows.

| Arm · table | `structured.md` | `notes.md` | `skeleton` | `methods` |
| --- | --- | --- | --- | --- |
| Structured, TEST main metrics (7 learner × feature-set cells) | all (`:66-86`) | — | all (`:201-221`) | no table (points to the skeleton, `:200`); prose gives U values (`:202-203`), W and C intercepts for CatBoost on the three feature sets, W slopes for LightGBM and XGBoost (`:203`) |
| Structured, DEV out-of-fold | all (`:38-58`) | — | not tabulated; pointer to the JSON (`:223`) | not tabulated |
| Structured, code-negative TEST | all (`:92-112`) | — | **U only** (`:231-237`) | U only, CatBoost FS-A and FS-B (`:202`) |
| Structured, max-F1 operating points (CatBoost) | all, three feature sets (`:118-126`) | — | all for FS-A and FS-B (`:255-260`); **FS-AVAIL rows absent** | U only, FS-A and FS-B (`:206`) |
| Structured, imaging-observed population (CatBoost FS-A, FS-B) | all (`:134-139`) | — | all (`:268-273`) | U only (`:204`) |
| Structured, subgroups (CatBoost) | all, nine model sections (`:145-553`) | — | summary over nine rows, no table (`:279`) | summary (`:206`, `:299`) |
| Structured, SHAP | U only, by design of the script (`structured.py:164`; `:604`) | — | U only (`:239`) | U only (`:190`) |
| TF-IDF U/M/S, TEST | — | all (`:17-25`) | all (`:181-189`) | **U only** in the table (`:223-227`); for S only, the W slope and the W and C intercepts in prose (`:229`); W and C for U and M absent |
| TF-IDF U/M/S, DEV out-of-fold | — | all (`:31-39`) | not tabulated (S unweighted AUPRC quoted at `:294`) | not tabulated (S unweighted AUPRC quoted at `:244`, `:253`) |
| TF-IDF U/M/S, code-negative TEST | — | all (`:45-53`) | **U only** (`:191`) | U only (`:229`) |
| Embedding heads (S) | — | two heads, no imbalance variants (`:155-158`) | two heads, no imbalance variants (`:289-290`) | two heads, no imbalance variants (`:239-240`) |
| Notes-augmented, DEV out-of-fold and TEST | — | all (`:169-174`) | all (`:302-304`) | all in prose (`:246`: U in full; W TEST metrics; C intercept and Brier) |
| Notes-augmented, code-negative TEST | — | not in this page | U in prose (`:306`); all in Table 4d (`:321-323`) | U only (`:246`) |
| Notes-augmented, paired differences | — | — | all (`:333-335`) | U only (`:266`) |
| Stacked fusion | — | — | one variant per structured input (`:316`, `:318`); structured and notes rows U only (`:317`, `:319`, `:320`) | same (`:257-264`); the augmented row is U only (`:261`) |
| Hierarchical Bayesian fusion | — | — | not in the skeleton | not in the methods draft |

`docs/aim1b_fusion.md:22-24`, `:34-36` also carries all three augmented variants.

### 2.3 Points where code and documents differ, or a selection is not described

- `methods:194` and `tripod:54` say "every learner and feature set"; `tripod:82` says "three learners × three feature sets × three imbalance variants". The code fits 7 learner × feature-set cells, not 9 (`structured.py:115`). `methods:273` says "where fitted", `methods:293` says "21 learner × feature-set × variant combinations", `skeleton:354` says "as fitted (21)". No document read states in words that XGBoost and LightGBM were not fitted on FS-AVAIL.
- `plan:56` scopes amendment (b) to "Phases 7–9". The embedding heads (Phase 8.2) have no W or C variant (`embed_arm.py:64-67`). No document read says so explicitly.
- The structured Layer-0 input of the stacked fusion is chosen among the three FS-B variants by a calibration rule (`fusion_lock.py:35-38`; `methods:252`). The notes Layer-0 column is set in code to the unweighted TF-IDF variant (`fusion_lock.py:40` — `notes_col = "tfidf|S|unweighted"`), and the comparison with the embedding head reads the unweighted TF-IDF value (`fusion_lock.py:46`). The documents describe the notes choice as "the better of TF-IDF and the embedding head by DEV out-of-fold AUPRC" (`methods:252`; `skeleton:310`); none describes how the unweighted TF-IDF variant was taken rather than W or C. The DEV out-of-fold AUPRC values of the three S variants are at `notes.md:37-39`.

---

## 3. Average precision as the selection metric

**Verified with exceptions: the mid-run selection is disclosed in exactly one place, `methods:242` (inside the embedding-arm results paragraph of §10.5), and is not stated in the §10.4 tuning paragraph, the §10.6 fusion paragraph, the §10.8 deviations list, the plan or any amendment, `structured.md`, the results skeleton, the TRIPOD checklist, or the run log, final report and decisions file of run_2026-09-19.**

### 3.1 The disclosure, verbatim

`methods:242` — "LightGBM was kept because it had the higher DEV out-of-fold AUPRC, which is the selection rule specified before the arm was run. The selection metric itself, development out-of-fold AUPRC, was fixed during the 19 September 2026 run and not in the 7 September plan: it appears neither in the hypotheses recorded on 7 September nor in the pre-specification commit (`e2a4e1e`). *(Sentence added 2026-11-10.)*"

How it got there: `docs/run_2026-11-10/RUN_FILE.md:126` — "Confirm the methods draft says the model-selection metric (development out-of-fold AUPRC) was fixed during the 19 September run and not in the 7 September plan. If it does not, add that sentence."; `docs/run_2026-11-10/RUN_LOG.md:89` — "**Selection metric.** The methods draft said the rule was specified before the arm was run, but not when. One sentence now says the metric was fixed during the 19 September run and is not in the 7 September plan or the pre-specification commit."; inserted by `scripts/run1110_manuscript_llm.py:227-230`.

### 3.2 What the git history shows

| Fact | Evidence |
| --- | --- |
| The plan as committed contains no occurrence of "AUPRC", "average precision" or "precision-recall" | `git show e2a4e1e:docs/analysis_plan_prespecified.md` (commit dated 2026-09-19 12:24:16 −04:00) |
| The plan as it now stands names AUPRC only as an evaluation measure of amendments (j) and (q) | `plan:86`, `plan:176` |
| The scripts that use it as a selection criterion were first committed 36 minutes after the plan | `db5a460`, 2026-09-19 13:00:51 −04:00 |
| The structured-arm results were committed after that | `877ead3`, 2026-09-19 13:51:41 −04:00 |
| No run file for run_2026-09-19 is among the tracked files of `docs/run_2026-09-19/` | `git ls-files docs/run_2026-09-19` |

### 3.3 Where development out-of-fold AUPRC is used to select (code)

| Selection | Code | Stated in |
| --- | --- | --- |
| Hyperparameter configuration per learner (FS-A, unweighted, 3 folds) | `structured.py:110-112` | `structured.md:26`; `methods:198`; `skeleton:225` |
| Embedding head kept (logistic regression vs LightGBM) | `embed_arm.py:75` | `notes.md:151`; `methods:231`, `:242`; `skeleton:283` |
| Notes model of fusion Layer 0 (TF-IDF vs embedding head) | `fusion_lock.py:46` | `methods:244`, `:252-253`; `skeleton:294`, `:310`; `tripod:55-56` |

Other selection rules that are in the scripts, are not AUPRC, are not in the plan, and are not covered by the `methods:242` sentence: the structured Layer-0 variant by smallest |intercept| + |slope − 1| on DEV out-of-fold (`fusion_lock.py:35-38`; `methods:252`); the operating threshold by maximum F1 on DEV out-of-fold (`structured.py:128-134`; `structured.md:114`); early stopping on log loss (`structured.py:50`, `:54`).

### 3.4 Places a reader would look where the mid-run timing is not stated

| Place | What it says instead |
| --- | --- |
| `methods:196`, `:198` (§10.4, tuning and selected configurations) | names the metric ("ranked by mean DEV out-of-fold AUPRC on FS-A unweighted"); no statement of when it was fixed |
| `methods:252-253` (§10.6, Layer 0) | names the metric; no timing |
| `methods:277-295` (§10.8, "Every deviation from the plan") | item 15 (`:293`) covers the shortened tuning and quotes AUPRC values; no item on the selection metric |
| `plan`, all sections and amendments (a)–(q) | not stated; `plan:60` says of the notes-arm variants "None of these selects a training strategy" |
| `structured.md:26` | "the best configuration per learner (by OOF AUPRC) was reused for every feature set and variant (Tier 1)."; "Tier 1" is not defined in that page; no statement that the metric is absent from the plan |
| `notes.md:151` | "head kept by DEV OOF AUPRC"; no timing |
| `docs/aim1b_fusion.md:7` | does not name the selection metric |
| `skeleton:225`, `:283`, `:310` | name the metric; no timing |
| `skeleton:294` | "Layer 0's notes model was chosen as TF-IDF by the pre-stated DEV out-of-fold rule, not by hand (Table 4d)." |
| `tripod:55` (M-15), `:56` (M-16) | name the rule; no timing |
| `docs/run_2026-09-19/RUN_LOG.md:156`, `:175` (Phase 7) | "tuned on DEV by subject-level cross-validation"; the metric is not named |
| `docs/run_2026-09-19/RUN_LOG.md:236`, `:247` (Phase 8.2/8.3) | name the metric; no timing |
| `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md:169` | "The selection itself was made by the pre-stated rule on measured DEV out-of-fold AUPRC, not by hand" |
| `docs/run_2026-09-19/FINAL_REPORT.md:41` | tuning shortened; metric not named |
| `README.md` | "AUPRC" does not occur |

The phrases "pre-stated" (`skeleton:294`; `DECISIONS_FOR_KYLE.md:169`) and "specified before the arm was run" (`methods:242`) are not accompanied by a reference to a dated document; the tracked artefact that precedes the results is the script commit `db5a460` (§3.2).

---

## 4. Metrics: plan against results skeleton

**Not verified: the plan as it now stands has no metric list for the main Aim 1b arms — it names calibration slope and intercept, AUROC (once, in a subgroup clause), SHAP attributions and a subgroup floor, and it names AUPRC, Brier score, log loss, paired differences and code-negative subsets only inside amendments (j) and (q) — so the skeleton reports several metrics for the structured, notes, augmented and stacked-fusion arms that the plan does not pre-specify, and it omits everything amendment (q) specifies and part of amendment (j).**

### 4.1 What the plan names for Aim 1b

| Plan text | Line |
| --- | --- |
| "discriminates … at a moderate level"; "top SHAP attributions"; "excluding them costs discrimination and shifts attribution toward clinical values" (H1b-i) | `plan:11` |
| "outperforms the structured baseline specifically in the recovery zone" against the gold standard (H1b-ii) | `plan:13` |
| "at least as discriminating as the better base learner and better calibrated than either" (H1b-iii) | `plan:15` |
| "Under class weighting with post-hoc threshold tuning, calibration slope near 1 and intercept near 0 in development; calibration differs by subgroup even where AUROC does not, particularly where laboratory availability differs." (H-calibration) | `plan:17` |
| "Every gold-standard performance estimate is lower than its silver-label counterpart" (H-silver-vs-gold) | `plan:19` |
| model calibration less uniform across "race and insurance strata" (H1c) | `plan:21` |
| S13 imaging-observed population; S14 FS-A as fusion input; S17; S23 | `plan:39`, `:40`, `:43`, `:49` |
| three imbalance variants "all trained and reported side by side" (b); imaging-observed population (e); notes-arm variants (f) | `plan:56`, `:59`, `:60` |
| "BOOTSTRAP_REPS = 500"; "Subgroup metrics in Aim 1b are reported only where the subgroup has ≥50 positives and ≥50 negatives in TEST." | `plan:65` |
| Amendment (j): "AUROC and AUPRC, with the paired difference (LLM label minus rule label) and subject-cluster bootstrap intervals (500 replicates, seed 20260919). Computed on all TEST admissions and on code-negative TEST admissions." | `plan:84-88` |
| Amendment (p): language-model arm reported as a classifier (sensitivity, specificity, predictive values); no AUROC, AUPRC or calibration for it | `plan:136-139` |
| Amendment (q): "AUROC, AUPRC, Brier score, log loss, and calibration intercept and slope, for all admissions and for code-negative admissions only"; "hierarchical minus stacked, with paired subject-cluster bootstrap intervals (500 replicates)"; "Per stratum: calibration in the large"; S23 | `plan:174-180` |

### 4.2 List (i) — reported in the skeleton's Aim 1b sections, not pre-specified in the plan for that arm

| # | Metric | Skeleton lines | In the plan | First defined |
| --- | --- | --- | --- | --- |
| 1 | AUPRC (average precision), with 95% CI, for the structured, TF-IDF, embedding, augmented and stacked-fusion arms | `:179-189`, `:199-221`, `:229-237`, `:266-273`, `:287-290`, `:300-304`, `:314-323` | only for amendments (j) and (q) (`plan:86`, `:176`) | `structured.py:86` (script first committed `db5a460`, after the plan); rendered `structured.md:36` |
| 2 | Brier score, with 95% CI | `:179-189`, `:199-221`, `:287-290`, `:300-304`, `:314-323` | only for amendment (q) (`plan:176`) | `structured.py:86` |
| 3 | Paired bootstrap differences ΔAUROC, ΔAUPRC, ΔBrier against the primary structured arm | `:325-335` | paired differences only for (j) and (q) (`plan:86`, `:177`); `plan:15` names no interval and no paired design | `fusion_lock.py:5-6`, `:69-79`; `docs/aim1b_fusion.md:26-36` |
| 4 | Code-negative-subset AUROC and AUPRC on the silver label | `:191`, `:227-237`, `:292`, `:306`, `:314-323` (last two columns) | the recovery zone is named against the gold standard (`plan:13`, `:19`); a code-negative TEST subset only for (j) and (q) (`plan:86`, `:176`) | `structured.py:144`; `structured.md:88` ("the recovery-zone question in silver-label form") |
| 5 | Operating point at the maximum-F1 threshold: threshold, DEV out-of-fold F1, TEST sensitivity, specificity, PPV | `:251-260` | `plan:17` has "post-hoc threshold tuning" only; no threshold rule, no operating-point measure | `structured.py:128-134`, `:145-147`; `structured.md:114-126` |
| 6 | "Material calibration difference" flag (intercept differing by more than 0.5, slope by more than 0.25) and the counts of flagged rows | `:165`, `:279`, `:376` | not in the plan | `structured.py:156`; `structured.md:143` calls it "(analyst threshold)" |
| 7 | Availability share of the top 25 SHAP features; mean absolute SHAP on a 20,000-admission TEST sample | `:239-249`, `:371` | `plan:11` names "top SHAP attributions" without a summary statistic or a sample | `structured.py:164-170` |
| 8 | Subject-cluster percentile bootstrap as the interval method for the main arms | `:197`, `:179-189`, `:199-221` | `plan:65` fixes the number of replicates; the resampling unit is stated only for amendments (i), (j), (q) (`plan:81`, `:86`, `:177`) | `structured.py:88-95` |
| 9 | Subgroup variables sex and age band (and "language" as written at `skeleton:279`) | `:279` | `plan:21` names race and insurance; `plan:65` lists no variables | `structured.py:151` |
| 10 | DEV out-of-fold AUROC and AUPRC columns; tuning AUPRC per learner | `:225`, `:287-290`, `:300-304` | not in the plan | `structured.py:110-112`, `:124` |
| 11 | Fitted Layer-1 coefficients of the stacked fusion (descriptive) | `:310` | not in the plan | `fusion_lock.py:59` |

Named in the plan inside a hypothesis but without a definition as a reported metric:

| Metric | Skeleton lines | Plan | Where the definition is |
| --- | --- | --- | --- |
| AUROC with 95% CI | all Table 4 sub-tables | named at `plan:17` in the subgroup clause; "discriminates"/"discriminating" at `plan:11`, `:15` | `structured.py:86` |
| Calibration intercept and slope | `:179-189`, `:199-221`, `:266-273`, `:287-290`, `:300-304`, `:314-323` | `plan:17`, `:56` | estimation by logistic recalibration at `structured.py:77-83`; `methods:315` |
| Per-stratum AUROC and calibration with the ≥50/≥50 floor | `:277-279` | `plan:17`, `:65` | `structured.py:149-159` |

Metrics in neither the plan nor the skeleton, for the record: expected calibration error (no occurrence in the documents or scripts read); net benefit / decision curves (`tripod:57` — "**No decision-curve or net-benefit analysis is performed**"); NPV for any model arm; log loss for any arm in the skeleton (it appears only in `docs/aim1b_hier_fusion.md:36` and `docs/aim1b_hier_fusion_S23.md:34`); reliability diagrams are in `structured.md:710-712`, not in the skeleton.

Gold stage: `skeleton:360` describes Table 4f as "discrimination and calibration against adjudicated labels" (pending). The harness that will fill it defines inverse-probability-weighted AUROC, AUPRC, Brier, calibration intercept and slope with a within-cell bootstrap and a subgroup floor of 20 (`scripts/aim1b_evaluate_gold.py:5-7`, `:22`); none of these is in the plan, and `plan:65`'s floor is written for TEST.

### 4.3 List (ii) — pre-specified in the plan for Aim 1b, not reported in the skeleton

| # | Pre-specified item | Plan line | State in the skeleton | Where it is reported, if anywhere |
| --- | --- | --- | --- | --- |
| 1 | Hierarchical Bayesian fusion: AUROC, AUPRC, Brier, log loss, calibration intercept and slope, all admissions | `plan:176` | absent ("hierarch" occurs 0 times in the skeleton; also 0 times in `tripod`; no description in `methods`) | `docs/aim1b_hier_fusion.md:36-39` |
| 2 | The same measures for code-negative admissions only | `plan:176` | absent | rendered page gives code-negative AUROC only (`docs/aim1b_hier_fusion.md:36-39`); the other code-negative measures are in `docs/run_2026-11-27/results/hier_fusion.json:333-363` |
| 3 | Hierarchical minus stacked, paired subject-cluster bootstrap | `plan:177` | absent | `docs/aim1b_hier_fusion.md:41` |
| 4 | Per stratum: calibration in the large | `plan:178` | absent | `docs/aim1b_hier_fusion.md:43-56` |
| 5 | Sensitivity S23 (FS-A input) | `plan:49`, `:180` | absent | `docs/aim1b_hier_fusion_S23.md:34-39` and following |
| 6 | Amendment (j): metrics on code-negative TEST admissions | `plan:86` | absent from Table 6e (`:500-511`) | `docs/aim1b_llm_label.md:18-27` |
| 7 | Amendment (j): paired difference for AUPRC, with interval | `plan:86` | Table 6e gives the AUROC difference with interval and the two AUPRC levels without a difference (`:504-511`) | `docs/aim1b_llm_label.md:9-16` |
| 8 | H-calibration, "in development": slope and intercept under weighting on DEV | `plan:17` | DEV out-of-fold calibration is not tabulated (`:223`); the hypothesis row uses the TEST intercepts (`:374`, matching `structured.md:67`, `:70`, `:73`) | DEV values at `structured.md:38-58` |
| 9 | H-calibration, calibration by subgroup "particularly where laboratory availability differs" | `plan:17` | Table 4b-v has no laboratory-availability stratum (`:277-279`) | not among the subgroup variables of the structured arm (`structured.py:151`); the hierarchical fusion has a stratum flag for AST, ALT and platelets measured (`plan:154`; `docs/aim1b_hier_fusion.md:43-56`) |
| 10 | H1b-iii comparison with "the better base learner" | `plan:15` | point estimates for both base learners (`:316-320`); paired differences are against the primary structured arm only (`:325-335`; `fusion_lock.py:70`) | — |
| 11 | Per-stratum calibration for arms other than the structured arm (H1c; H-calibration) | `plan:17`, `:21` | stated as pending: "`[PENDING — the notes and fusion arms have no per-stratum metrics]`" (`:165`, `:378`) | — |
| 12 | Three variants "reported side by side" (amendment b) for the code-negative tables and the FS-AVAIL operating points | `plan:56` | U only at `:191`, `:231-237`; FS-AVAIL rows absent at `:255-260` (see §2.2) | `structured.md:92-112`, `:118-126`; `notes.md:45-53` |
| 13 | Gold-standard items (H1b-ii, H-silver-vs-gold) and amendment (p) classification measures | `plan:13`, `:19`, `:137` | pending by design (`:358-360`, `:372`, `:377`, `:522-524`) | — |

### 4.4 Code and documents: one disagreement on the subgroup variables

`skeleton:279` — "Computed per race, insurance, language, sex and age-band stratum for all nine CatBoost rows"; `methods:299` — "computed for race, insurance, language, sex and age band under all nine CatBoost model rows"; `tripod:84` — "414 stratum rows across race, insurance, language, sex and age band under nine CatBoost models". The code loops over four variables — `for var in ["race", "insurance", "gender", "age_band"]:` (`structured.py:151`) — and `structured.md` has no `language=` row; its subgroup rows are race, insurance, gender and age band, which is where the 414 comes from.

One further fact about amendment (j): it names the "embedding-head S (logistic regression)" as the arm to re-score (`plan:84`; `skeleton:510`); the head kept by the selection rule is LightGBM (`notes.md:151`).

---

## Open items surfaced by this audit

Each line: item · where · what it affects. No resolution is suggested.

1. The results skeleton never names the Charlson variant · `skeleton:195-197` (0 occurrences in the file) · what a reader of Table 4b can tell about FS-A and FS-B.
2. The Charlson variant is not named on the augmented-model, fusion, hierarchical-fusion or locked-prediction pages, or in amendment (q) · `notes.md:161-174`; `docs/aim1b_fusion.md`; `docs/aim1b_hier_fusion.md`; `docs/aim1b_hier_fusion_S23.md`; `docs/aim1b_locked_predictions.md`; `plan:148-183` · traceability of the leak exclusion for every model built on FS-A or FS-B.
3. "Label axis" is used for the code axis · `features.py:88`; `fc.json:101`; `structured.md:20`; `methods:186` against `plan:58`; `docs/charlson_validation.md:7`; `structured.py:30` · how the leakage path reads in the methods.
4. The liver-inclusive index by cell is shown without a pointer to the leak finding · `docs/predefinition_descriptives.md:550-557` · reading of the −0.356 SMD on that page.
5. `n_diagnoses` counts every diagnosis row, phenotype codes included, and is a feature · `scripts/masld_config.py:61`, `:68`; `fc.json:85`; `structured.md:13` ("anything derived from them") · FS-A and FS-AVAIL models and everything built on `cat|FS-A|unweighted` (S14, S23).
6. Embedding heads have no weighted or prior-corrected variant · `embed_arm.py:64-67`; `plan:56` ("Phases 7–9") · scope of amendment (b) for Phase 8.2.
7. XGBoost and LightGBM were not fitted on FS-AVAIL while three documents say every learner and feature set · `structured.py:115`; `methods:194`; `tripod:54`, `:82` · description of the grid (21 rows fitted).
8. Skeleton tables that carry the unweighted variant only, or omit rows · `skeleton:191`, `:231-237` (code-negative), `:255-260` (FS-AVAIL operating points absent) · the "reported side by side" statement (`plan:56`; `methods:194`).
9. Methods-draft TF-IDF table is unweighted only; W and C for text variants U and M are not in the draft · `methods:223-229` · same statement.
10. The TF-IDF imbalance variant entering fusion Layer 0 is fixed in code, not chosen by the stated rule, and no document describes that · `fusion_lock.py:40`, `:46`; `notes.md:37-39`; `methods:252-253`; `skeleton:310` · description of Layer-0 selection for the stacked and hierarchical fusions.
11. The mid-run selection-metric disclosure exists only in the embedding-arm paragraph · present at `methods:242`; absent at `methods:196-198`, `:252-253`, `:293`; `structured.md:26`; `skeleton:225`, `:283`, `:294`, `:310`; `tripod:55-56`; the plan · where a reader of the tuning or fusion paragraphs learns when the metric was fixed.
12. "Pre-stated rule" and "specified before the arm was run" have no dated document behind them other than a script commit · `skeleton:294`; `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md:169`; `methods:242`; commit `db5a460`; no run file among the tracked files of `docs/run_2026-09-19/` · the timing claim for the selection rule.
13. Other in-run selection rules are not in the plan and not covered by the `methods:242` sentence · `fusion_lock.py:35-38` (calibration rule for the structured Layer-0 variant); `structured.py:128-134` (maximum-F1 threshold); `structured.py:50`, `:54` (early stopping on log loss) · completeness of the disclosure of what was fixed during the run.
14. Metrics reported for the main arms without a plan entry · AUPRC, Brier, paired differences, code-negative subset, maximum-F1 operating points, calibration-flag thresholds, top-25 SHAP share (`skeleton` lines in §4.2) · how Table 4 is labelled with respect to pre-specification.
15. Amendment (q) results are absent from the results skeleton, the methods draft and the TRIPOD checklist · `plan:148-183`; `docs/aim1b_hier_fusion.md`; `docs/aim1b_hier_fusion_S23.md`; `README.md:69`, `:74`, `:193` · reporting of a pre-specified analysis.
16. Amendment (q)'s code-negative measures other than AUROC are in the JSON only · `plan:176`; `docs/aim1b_hier_fusion.md:36-39`; `docs/run_2026-11-27/results/hier_fusion.json:333-363` · completeness of the rendered page against the amendment.
17. Amendment (j) is partly reported in the skeleton and not described in the methods draft · `skeleton:500-511`; `plan:86`; `docs/aim1b_llm_label.md:9-27`; `methods` §14 (`:345` onward has no mention of the label re-scoring) · Table 6e.
18. Amendment (j) re-scores the logistic-regression embedding head; the kept head is LightGBM · `plan:84`; `skeleton:510`; `notes.md:151` · which embedding row Table 6e represents.
19. "Language" is listed as a subgroup variable in three documents and is not in the code or the rendered tables · `skeleton:279`; `methods:299`; `tripod:84` against `structured.py:151` and `structured.md:141-553` · description of Table 4b-v.
20. Calibration by laboratory-availability subgroup, named in H-calibration, is not reported for the main arms · `plan:17`; `skeleton:277-279`; `structured.py:151` · the H-calibration row of Table 4g (`skeleton:376`).
21. H-calibration says "in development"; the skeleton's hypothesis row uses TEST intercepts · `plan:17`; `skeleton:374`; DEV values at `structured.md:38-58` · the H-calibration rows of Table 4g.
22. H1b-iii names "the better base learner"; paired differences exist against the structured arm only · `plan:15`; `skeleton:325-335`, `:373`; `fusion_lock.py:70` · the H1b-iii row of Table 4g.
23. Gold-stage metrics and the subgroup floor of 20 are defined in the harness, not in the plan · `scripts/aim1b_evaluate_gold.py:5-7`, `:22`; `plan:65`; `skeleton:358-360` · Table 4f when it is filled.
24. Amendment (r) is an unsigned draft · `docs/run_2026-11-29/AMENDMENT_r_DRAFT.md` · it names measures (AUROC, AUPRC, Brier, log loss, calibration, F1 at a DEV threshold) that are not part of the plan until it is signed and committed.

## Not verified, and why

- **Contents of the feature table, the Charlson parquet, the prediction files and the model files.** They are under `data/` and `models/`, which this audit did not open. Section 1 rests on the scripts, the tracked aggregate JSONs and the tests, not on the stored columns.
- **That the scripts as committed are the scripts as run.** No script was run. The git history shows `features.py` unchanged since `db5a460` and the modelling scripts changed afterwards only by the lock guard and the smoke-test handling (`fcd572b`, `c4ac1ff`); it cannot show what was executed.
- **`masld_spark/` and `conf/`.** Outside the directories this audit was allowed to read; whether the PySpark pipeline builds any Charlson variable was not checked. No file under `scripts/` whose name begins with `spark_` mentions Charlson.
- **The source of "pre-stated rule".** The run file of run_2026-09-19 is not among the tracked files, so the wording could be checked only against the script commit time.
- **Numbers.** Values quoted in the documents were compared with each other and, in a few places, with the aggregate JSONs; no metric was recomputed.
