# Draft amendment (s): a phenotype-code-free `n_diagnoses`, with a sensitivity refit

> **Draft, not committed, not signed. Nothing here is in force.** Written by Claude Code on 2026-12-18 (run_2026-12-18b, Phase 4.3) for Kyle to review. It governs nothing until Kyle approves it and it is appended to `docs/analysis_plan_prespecified.md`. Choices in square brackets are the decisions listed at the end; no option is preferred. The letter (s) follows (r), which is itself still a draft. If (r) is not signed, the letters and registry rows of this draft need renumbering (decision 6).
>
> **What had been seen when this was written:**
> - Every published DEV and TEST result of the structured arms (`docs/aim1b_structured.md`, `aim1b_structured.json`), including FS-A, FS-B and FS-AVAIL, and their SHAP tables, where `n_diagnoses` ranks 15th (FS-A) and 5th (FS-AVAIL).
> - The published stacked and hierarchical fusion results, including the FS-A sensitivity and S23.
> - The amendment (j) LLM-label scoring of FS-A and FS-AVAIL.
> - The descriptive measurement of run_2026-12-18b, Phase 4.1 (`docs/run_2026-12-18b/phase4_ndx_leakage.md`):
>   - every one of the 5,740 code-positive admissions has a count higher by 1, except 11 by 2, and no code-negative admission changes;
>   - the single-feature AUROC for the silver label falls by about 0.007 on DEV and TEST when the phenotype rows are removed.
> - `scripts/run1218_ndx_sensitivity.py` run on **simulated** data only.
>
> No model had been refit with the code-free count, no metric had been computed for one on MIMIC, and no GOLD_HOLDOUT file had been read. Because the arm results, and the size of the leak in its single-feature form, were seen before this text was written, the refit is a sensitivity analysis of results already known. It is not a test of a hypothesis stated in advance.

Proposed text, to append to the plan as "## <n>. Amendment dated <date committed>":

---

- **(s) Phenotype-code-free `n_diagnoses` (registry row [S26]).**
  - **Why.**
    - The feature audit excludes the code axis and anything derived from it (`scripts/run0919_features.py:88`). For that reason it already excluded the full Charlson index (`:91`).
    - `n_diagnoses` counts every diagnosis row, the phenotype codes included (`scripts/masld_config.py:61`). It is higher by one for every code-positive admission. It is a feature of FS-A and FS-AVAIL, though not of FS-B, the notes arms or the primary fusions.
    - This amendment defines a count without those rows and refits the affected arms with it, so that the size of the effect is known.
    - No existing result, model, prediction or lock changes.
  - **Feature.**
    - `n_diagnoses_codefree` = `n_diagnoses` minus the number of distinct (`seq_num`, `icd_version`) pairs on the admission whose code satisfies `MASLD_PREDICATE` (`scripts/masld_config.py:29–31`): K76.0, K75.81, 571.8, 571.9, as pre-specified.
    - Under the D-01 option that removes 571.9, the subtracted set is [decision 1].
    - No other feature changes (decision 5 concerns the etiology flags).
  - **Arms refit.**
    - [Decision 2] Either CatBoost FS-A and FS-AVAIL, unweighted only, or every arm that contains the feature (CatBoost FS-A and FS-AVAIL in all three imbalance variants; XGBoost and LightGBM FS-A).
    - Each arm uses its configuration of record (CatBoost `lr 0.05, depth 8, l2 10`), seed 20260919, `splits_v1` folds and the same inner early-stopping split.
    - The arm is fitted twice, with `n_diagnoses` and with `n_diagnoses_codefree`, so that the comparison is refit against refit.
  - **Downstream** [decision 3]. Either no downstream model is refit, or the stacked fusion's FS-A sensitivity and S23 are refit from the code-free FS-A predictions.
  - **Partitions.**
    - DEV five-fold out-of-fold, and TEST from one fit on all of DEV.
    - GOLD_HOLDOUT is not fitted, predicted or scored. The locked GOLD predictions of the FS-A and FS-AVAIL arms are unchanged and remain the predictions of record [decision 4].
  - **Measures.** For both fits:
    - AUROC, AUPRC, Brier score, calibration intercept and slope, on TEST and on code-negative TEST admissions;
    - the paired TEST difference (code-free minus with codes), with a subject-cluster bootstrap interval of 500 replicates;
    - the count's rank among CatBoost importances.

    No threshold is set in advance for calling a difference material.
  - **Status of results.**
    - The refit is a sensitivity analysis, reported beside the arm of record.
    - It does not replace FS-A or FS-AVAIL as reported. It does not change H1b-i's verdict except through the text that reports it [decision 7].
  - **Code.** `scripts/run1218_ndx_sensitivity.py` as validated on simulated data on 2026-12-18. It refuses real data unless given the commit that adds this amendment to the plan.

---

## Registry row (proposed)

| row | analysis | status at signing |
| --- | --- | --- |
| [S26] | FS-A and FS-AVAIL refit with `n_diagnoses_codefree` (amendment s) | not run |

## Decisions this draft leaves to Kyle

1. **The subtracted code set under D-01.** D-01 itself stays open. The options:
   - (i) always the pre-specified four codes;
   - (ii) whichever code set D-01 selects;
   - (iii) both, reported side by side.

   Under the keep set every code-positive admission changes. Under the drop set the 40 solely-571.9 admissions would keep their extra row if 571.9 were not subtracted.
2. **Which arms.** Either the two unweighted CatBoost arms (about 2 × 2 fits × 6 = 24 CatBoost fits), or every arm containing the feature (about 3.5 times as many).
3. **Downstream refits.** Either none, or the stacked fusion's FS-A sensitivity and S23 as well. The hierarchical fusion is a development diagnostic under (q). A refit of S23 would be a new fit under (q)'s rules.
4. **GOLD_HOLDOUT.** The options:
   - (i) not scored; the locked FS-A and FS-AVAIL predictions stay the GOLD predictions of record;
   - (ii) code-free GOLD predictions are made and locked before chart review, under their own lock record.

   Option (ii) would need its own lock step and a statement that the review had not started.
5. **The etiology and cirrhosis flags.** These are liver diagnosis codes outside the code set (`scripts/cmrf.py:108–115`). They do not contain a phenotype code. `etio_cirrhosis` ranks 11th in FS-B and 16th in FS-A, and `etio_alcohol` ranks 8th in both. The options:
   - (i) out of scope;
   - (ii) a second refit without them, as a further row;
   - (iii) a separate amendment.
6. **Lettering and registry number.** The options:
   - (i) (s) and S26 if (r) is signed first;
   - (ii) (r) and S24 if (r) is withdrawn;
   - (iii) keep (s) whatever happens to (r).
7. **Wording in the results.**
   - Whether the skeleton's H1b-i paragraph and the FS-AVAIL sentence (results skeleton `:249`, `:371`) cite the refit, and where.
   - Whether the methods draft's feature-audit sentence (methods `:186`) names the exception.
8. **Timing disclosure.** The draft's "what had been seen" header states that the arm results and the single-feature size of the leak were known. Whether that header is kept verbatim in the plan, shortened, or moved to the methods is Kyle's.

## Compute (approximate, not measured on MIMIC)

The structured arm of record (3 learners, 8 learner × feature-set combinations, tuning included) ran in 3,953 s (`aim1b_structured.json`, `runtime_s`). The arms refit here are a subset of those fits, done twice and without tuning. On the simulated data (about 4,700 rows, 200 iterations) the whole validation, guards included, took 10.9 s. MIMIC's 371,127 DEV and TEST rows were not timed.
