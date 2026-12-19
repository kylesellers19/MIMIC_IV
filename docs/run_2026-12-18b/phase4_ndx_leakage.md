# Phase 4.1–4.2: `n_diagnoses` and the phenotype codes (run_2026-12-18b)

Descriptive only. Nothing was fitted or scored. Source for every number in §1: `docs/run_2026-12-18b/results/phase4_ndx_leakage.json`, written by `docs/run_2026-12-18b/scripts/phase4_ndx_leakage.py` from `diagnoses_icd`, the frame, the feature file and the splits.

Label statistics (§1.3) use DEV and TEST only. No GOLD_HOLDOUT label was read; only partition membership was. Counts 1–10 would be written `<11`; none occurs.

**The issue.** `n_diagnoses` is `count(DISTINCT (seq_num, icd_version))` per admission (`scripts/masld_config.py:61`). That count includes the rows carrying K76.0, K75.81, 571.8 or 571.9. The feature therefore contains the code axis, which the feature audit says must never be a feature (`scripts/run0919_features.py:88`, `excluded["code_positive"]`; `scripts/run0919_aim1b_reports.py:18`). The full Charlson index was excluded for this same reason (`run0919_features.py:91`). `n_diagnoses` was not.

## 1. How often and by how much

### 1.1 By code status (all 373,992 admissions)

| | admissions | value changes | change: 1 | change: 2 | change: ≥3 | mean change | median (IQR) with codes | median (IQR) without | median relative reduction |
| --- | --: | --: | --: | --: | --: | --: | --- | --- | --: |
| code-positive | 5,740 | 100% | 5,729 | 11 | 0 | 1.002 | 15 (10–20) | 14 (9–19) | 6.7% |
| code-negative | 368,252 | 0% | — | — | — | 0 | 11 (6–16) | 11 (6–16) | 0% |

The change is exactly the number of phenotype-code rows. It is 1 for all but 11 code-positive admissions and 0 for every code-negative admission.

Checks, all passed:
- the frame's `n_diagnoses` equals the recomputed count;
- the feature file's `n_diagnoses` equals it for all 373,992 rows;
- no code-negative admission has a phenotype row;
- every code-positive admission has at least one.

### 1.2 Against the code axis

| | with phenotype codes | without | 
| --- | --: | --: |
| SMD, code-positive vs code-negative | 0.545 | 0.411 |
| AUROC of the raw count for code-positive | 0.661 | 0.622 |

### 1.3 Against the silver label (definition b), DEV and TEST

| | DEV with | DEV without | TEST with | TEST without |
| --- | --: | --: | --: | --: |
| AUROC of the raw count, all admissions | 0.584 | 0.577 | 0.576 | 0.570 |
| within code-positive admissions | 0.504 | 0.505 | 0.508 | 0.508 |
| within code-negative admissions (unchanged by construction) | 0.566 | — | 0.563 | — |
| admissions whose value changes | 1.43% | | 1.35% | |

**What these do and do not show.**
- Removing the phenotype rows lowers the single-feature AUROC for the label by about 0.007 in both partitions. Within either code stratum it changes nothing, because the count shifts by a near-constant 1 there.
- So the leak works only by telling code-positive admissions apart from the rest, and only through 1.4% of rows.
- Already published: FS-A's AUROC on code-negative TEST admissions is 0.857, against 0.857 overall (`aim1b_structured.json`, `test_code_negative_only` and `test`, `cat|FS-A|unweighted`). For those admissions the feature is unchanged.
- How much a tree model's prediction depends on the extra 1 cannot be read from a single-feature statistic. That needs the refit drafted as amendment (s).

## 2. Its rank in existing importance tables

The only importance tables of record are CatBoost mean absolute SHAP values on a 20,000-admission TEST subsample, top 25 per feature set (`docs/run_2026-09-19/results/aim1b_structured.json`, field `shap`; rendered in `docs/aim1b_structured.md`):

| feature set | rank of `n_diagnoses` | mean \|SHAP\| | where shown |
| --- | --: | --: | --- |
| FS-A (clinical + availability) | 15 of 25 | 0.0617 | `docs/aim1b_structured.md:624`; results skeleton `:249` |
| FS-AVAIL (availability only) | 5 of 25 | 0.1285 | `docs/aim1b_structured.md:674` |
| FS-B (clinical only) | not a feature | — | — |

No importance was computed for XGBoost, LightGBM, the notes-augmented model, either fusion or the LLM-label arms.

## 3. Which models of record use it

`n_diagnoses` is in the "availability" class (`scripts/run0919_features.py:85`). So it is in FS-A and FS-AVAIL (`scripts/run0919_aim1b_structured.py:24`), not in FS-B.

| model | uses `n_diagnoses`? | role in the study | where |
| --- | --- | --- | --- |
| CatBoost FS-A (unweighted, weighted, weighted+corrected) | yes | secondary structured arm; locked GOLD predictions exist | `run0919_aim1b_structured.py:115`; `docs/aim1b_locked_predictions.md:9`, `:17–18` |
| XGBoost FS-A, LightGBM FS-A | yes | learner comparison; locked GOLD predictions exist | same; `aim1b_locked_predictions.md:21–26` |
| CatBoost FS-AVAIL | yes | the "documentation alone" arm behind H1b-i; locked GOLD predictions exist | same; `aim1b_locked_predictions.md:15–16` |
| CatBoost FS-B (structured arm of record) | no | primary structured arm | — |
| Notes-augmented model | no (FS-B plus notes) | | `scripts/run0919_notes_embed_arm.py:78` |
| Stacked fusion, primary | no (FS-B layer 0) | fusion of record | `scripts/run0919_fusion_lock.py:38`, `:56` |
| Stacked fusion, FS-A sensitivity | yes, through its FS-A layer-0 input | sensitivity | `run0919_fusion_lock.py:56` |
| Hierarchical fusion (q), primary | no | development diagnostic | `scripts/run1127_hier_fusion.py:83` |
| Hierarchical fusion S23 | yes, through FS-A | registry row S23 | `run1127_hier_fusion.py:310` |
| LLM-label scoring of the structured arms (amendment j) | yes for FS-A and FS-AVAIL | Aim 1b label-dependence analysis | `scripts/aim1b_llm_label.py:7`, `:28` |

Results that cite these models and could move under a refit:
- H1b-i's availability reading: FS-AVAIL 0.812, and the FS-A versus FS-B gap of 0.857 against 0.787 TEST AUROC.
- The S23 rows.
- The FS-A sensitivity of the stacked fusion.
- The amendment (j) rows for FS-A and FS-AVAIL.

The arms of record for the primary comparisons (FS-B, notes, the primary fusions) do not contain the feature.

## 4. The feature family: everything derived from diagnosis codes

| feature / column | what it counts | contains a phenotype code? | used as a model feature? | file:line |
| --- | --- | --- | --- | --- |
| `n_diagnoses` | distinct (seq_num, icd_version) per admission | **yes**, all four | yes: FS-A, FS-AVAIL | `scripts/masld_config.py:61`, `:68`; `sql/analysis_population.sql:14`, `:24`; `scripts/run0919_features.py:85` |
| `n_diagnoses` (Spark port) | the same | **yes** | not used by a model | `masld_spark/cohort.py:84` |
| `n_diagnoses` (Table 1) | `count(*)` of diagnosis rows (a different definition) | **yes** | no; descriptive | `scripts/table1.py:42–45` |
| `n_diagnoses` (make_tables) | as masld_config | **yes** | no; descriptive | `scripts/make_tables.py:60`, `:68` |
| `charlson_project` (full Charlson) | weighted comorbidity sum; mild liver includes K76.0 and every 571.x | **yes** | no: excluded | `scripts/comorbid_cluster.py:43–45`; excluded at `run0919_features.py:91` |
| `charlson_noliver` | Charlson without both liver categories | no | yes: FS-A rank 20, FS-B rank 22 | `scripts/run0919_charlson_validation.py:23` |
| `etio_alcohol` | K70*, F10*, 303*, 3050*, 571.0–571.3 | no (alcohol-related liver codes) | yes: FS-A rank 8, FS-B rank 8 | `scripts/cmrf.py:108–109`; `run0919_features.py:48`, `:83` |
| `etio_viral` | B18*, B19*, 070* | no | yes | `scripts/cmrf.py:110` |
| `etio_other` | K75.4, K74.3, K83.0, …; 571.42, 571.6, … | no | yes | `scripts/cmrf.py:111–112` |
| `etio_cirrhosis` | K74*, K76.6, K72*; 571.5, 572* | no | yes: FS-A rank 16, FS-B rank 11 | `scripts/cmrf.py:113–114` |
| `etio_hcc` | C22.0, 155.0 | no | yes | `scripts/cmrf.py:115` |
| `cmrf_*` code components (`ow_code`, `dg_code`, `htn_code`, `tg_code`, `hdl_code`) | metabolic diagnosis codes, combined with labs and vitals | no | yes, inside the `cmrf_*` flags (FS-A ranks 5, 24, 25) | `scripts/cmrf.py:100–107`; `run0919_features.py:38–44` |
| `icd_era` | ICD-9, ICD-10 or both on the admission | no (code version, not code) | yes: FS-A rank 6, FS-B rank 4 | `scripts/make_tables.py:76`; `run0919_features.py:78` |
| `masld_min_seq`, `masld_principal` | position of the first phenotype code | **yes** (defined from them) | no; Aim 1a descriptive only | `scripts/build_2x2.py:170–175`, `:180` |
| `code_positive` | the code axis | **yes** | no: excluded | `run0919_features.py:88` |
| cohort materialization (older script) | cohort code list including 571.5 | includes 571.5, which is not in the code set | no | `scripts/materialize_cohort.py:41–42` |

Only `n_diagnoses` both contains a phenotype code and is a model feature.

The etiology and cirrhosis flags are liver diagnosis codes outside the code set. They are correlated with liver coding, and one (`etio_cirrhosis`) ranks 11th in FS-B. They are not leakage of the code axis in the sense the feature audit uses, and amendment (s) does not touch them. Whether they should be is listed as a decision in the draft.
