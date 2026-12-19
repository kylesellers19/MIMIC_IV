# Phase 6 — `docs/tripod_ai_checklist.md` reconciled against the analysis plan as it now stands

Written 2026-12-18. Read-only audit: the checklist itself was not edited, nothing was run, and no file other than this one was created or changed.
This file reports facts with file:line references. It makes no recommendation and proposes no wording.

## Scope and conventions

- **Plan as it now stands:** `docs/analysis_plan_prespecified.md` (PLAN) §1–§8, amendments (a)–(q), registry S1–S23.
- **Draft amendment (r)** (`docs/run_2026-11-29/AMENDMENT_r_DRAFT.md`, R-DRAFT) is treated separately in Table 2. It is untracked and headed "Draft, not committed" (R-DRAFT:3). PLAN and `README.md` contain no mention of (r), S24 or S25. The draft records decision 1 as taken on 2026-12-02 (R-DRAFT:3, 109); decisions 2–5 are open (R-DRAFT:113–127). No transformer has been fine-tuned (R-DRAFT:9).
- **Short names:** METH = `docs/manuscript_methods_draft.md`; RES = `docs/manuscript_results_skeleton.md`; HIER = `docs/aim1b_hier_fusion.md`; PROT = `docs/llm_review_protocol.md`; DEC = `docs/run_2026-11-10/DECISIONS_FOR_KYLE.md`; LOG11 = `docs/run_2026-11-11/RUN_LOG.md`; BLK = `docs/run_2026-11-10/BLOCKERS.md`.
- **Tags in Table 1.** **C** = a statement in the row is contradicted by the plan or repository. **I** = the row's statements still hold, but the row omits something now in the plan or repository that falls under the row's own topic. **X** = internal inconsistency inside the checklist.
- **Rows.** The checklist has 51 item rows: 43 TRIPOD+AI rows (lines 17–94) and 8 TRIPOD-LLM rows (lines 106–113). Ten statements outside the tables were also checked (lines 3, 5, 7, 9, 102, 121–125).
- Amendment (p) is logged in `docs/run_2026-11-10/RUN_LOG.md:160`, not in LOG11, which covers only the small-count suppression.

## Last edit of the checklist

| Commit | Date | What it touched |
| --- | --- | --- |
| `05ee628` | 2026-11-10 | Added lines 98–118 only (the TRIPOD-LLM block; 21 insertions). No TRIPOD+AI row changed. |
| `a9e26da` | 2026-09-19 | Last change to lines 7, 18, 51, 55, 56, 81, 82, 84, 92, 123. |
| `877ead3` | 2026-09-19 | Every other line of the TRIPOD+AI rows and the summary (by `git blame`). |

Everything in the TRIPOD+AI rows therefore dates from 2026-09-19. The whole file predates amendment (p) (2026-11-11), the small-count suppression (2026-11-11), the PySpark pipeline (2026-11-26/27) and amendment (q) (2026-11-27). The TRIPOD+AI rows also predate amendments (h)–(o).

## Table 1. Stale items

| Line | Item | Tag | Stale phrase (checklist status in brackets) | What is true now | Cause |
| --: | --- | --- | --- | --- | --- |
| 18 | A-1 | I | [pending] "The model comparison is now complete (results Tables 4b–4e) and can be summarized." | A hierarchical Bayesian fusion was added and run on DEV/TEST (PLAN:148–183; HIER:34–41; README:69, 74). RES has no table for it: RES contains no occurrence of "hierarch" and was last committed 2026-11-11 (`a865907`). The language-model arm and the exploratory analyses are in RES Tables 6 and 7 (RES:456, 528), outside 4b–4e. | (q); (h)–(o) |
| 25 | I-2 | I | [satisfied] "seven hypotheses … committed at `e2a4e1e…` before any model was trained" | Still true of PLAN §1 (PLAN:7–21). PLAN now also holds §5–§8, analyses "not in the 7 September plan" (PLAN:69, 94). Amendment (h) was written after some results had been seen (PLAN:69, 75). For (q), "No hypothesis is recorded" (PLAN:146). Registry rows S15–S23 exist (PLAN:41–49). | (h)–(q) |
| 33 | M-3 | C | [satisfied] "Admission grain throughout" | Amendment (m), S20, is at subject grain (PLAN:115). The language-model arm's unit is a sentence with its context, each distinct unit asked once (METH:353), and README reports patient-level figures for it (README:102–103). Same row, "all bootstrapping are at subject level": (k) and (m) use Wilson intervals (PLAN:102, 118). | (h), (k), (m) |
| 35 | M-5 | I | [satisfied (described), partial (handled)] "Missingness is *modelled as a feature*, not imputed" | Availability is now also used to define strata: three availability flags give eight strata with their own fusion weights (PLAN:151–156; HIER:7). Amendment (l) reports FIB-4 computability by cell and states that it differs by cell (PLAN:108, 112; README:128). | (q), (l) |
| 42 | M-7 | C | [partial] "Two computable outcomes are fully defined" | A third computable definition exists: the language-model phenotype, a "second computable note phenotype" (PLAN:41, 71–73; README:59), evaluated as a classifier only (PLAN:136). Reference standard: still Draft 1 with D1–D8 (`docs/adjudication_criteria.md:116–127`, last commit 2026-08-19). Also open and not in the row: N-06, which blocks the criteria (DEC:16, 252); P6-01 to P6-06 (DEC:240–245); an untracked proposed revision of the criteria (README:321; DEC:199). | (h), (p); run of 10 November |
| 43 | M-8 | I | [satisfied by design, pending execution] "reviewers see no ICD codes, no rule output, no trigger highlighting, no cell membership" | Reviewers also never see language-model answers or any ordering based on them (PROT:142; METH:371). N-10 was resolved on 2026-11-11: the reviewer page no longer states the study question (DEC:215; README:320). | (h); N-10 |
| 45 | M-10 | I | [satisfied] "The leakage audit records every exclusion with its reason" | The list covers the structured arm. For the hierarchical fusion, code status, race, insurance, language, sex and age are "never inputs" (PLAN:157). The sentence extractor does not import the frozen rule's lexicon (METH:349). | (q), (h) |
| 53 | M-13 | C | [satisfied] "TEST is touched once per model." | For the language-model phenotype the prompt was revised twice on information that included TEST; "TEST is therefore not independent of prompt development" (PLAN:76; METH:360). S17 re-scored the locked TEST predictions against a second label (PLAN:84–88). Under (q) the stacked fusion was refit on the same DEV rows and scored on TEST again as the comparator (PLAN:175; HIER:39). Checklist line 110 itself cites "both disclosures about TEST". | (h), (j), (q) |
| 55 | M-15 | I | [satisfied] "so no arm was chosen by hand (results Table 4c)" | The row lists the gradient-boosted, embedding and TF-IDF procedures only. (q) adds a model with stated priors, a sampler written for the study, 4 chains of 1,000 draws, seed 20261127, and a four-attempt convergence policy fixed in advance (PLAN:158–173); the third attempt was the first to meet the criteria (HIER:11–17). METH also now states that the selection metric was fixed during the 19 September run and is not in the 7 September plan (METH:242, sentence added 2026-11-10). | (q); run of 10 November |
| 56 | M-16 | I | [satisfied] "Layer 1 = logistic regression on the two out-of-fold logits fitted on subsample DEV only" | That stacked fusion remains "the version of record" (README:68). A second combination now exists beside it: the hierarchical Bayesian fusion, partially pooled across eight availability strata (PLAN:148–158; README:69, 193), with FS-A sensitivity S23 (PLAN:49, 180; `docs/aim1b_hier_fusion_S23.md`). | (q) |
| 57 | M-17 | C | [partial] "AUROC, AUPRC, Brier score, calibration intercept and slope are computed for every arm and variant." | For the language-model arm no admission-level probability is defined; AUROC, AUPRC and calibration are not reported, and sensitivity, specificity and predictive values with the sampling weights are (PLAN:136–138; METH:363). (q) adds log loss and calibration in the large per stratum (PLAN:176, 178; HIER:36, 43). | (p), (q) |
| 58 | M-18 | I | [satisfied] "Subject-cluster bootstrap, 500 replicates, for model metrics and for equity strata" | Other interval types are now in use: Wilson bounds for (k), (m) and the quantization check (PLAN:102, 118; PROT:101); posterior 95% intervals with R-hat, effective-sample-size and divergence criteria for (q) (PLAN:167; HIER:13–19). "No p-values anywhere": none was found in the newer documents searched. | (k), (m), (q) |
| 59 | M-19 | I | [satisfied] "H1c in the pre-specification commit; implemented in `docs/aim1c_level1.md`" | Level 1 was also repeated with the language-model phenotype under (i), S16 (PLAN:42, 77–83; `docs/aim1c_llm_level1.md`; README:88). The equity variables are never inputs to the hierarchical fusion (PLAN:157). Since 2026-11-11 the level-1 documents show a second cell and dependent shares as *withheld* (LOG11:13–15; `docs/aim1c_level1.md:7`). | (i), (q); suppression of 11 November |
| 65 | O-1 | C | [partial] "Three tracked files still carry that wording (`docs/reference_standard.md` lines 31, 94 and 126) and need correcting" | Corrected on 2026-11-10 in commit `3aec3fb` (`docs/reference_standard.md:128`; DEC:248, "Partly closed"). Still true: no registry entry (README:26; PLAN:5). Not in the row: amendments (h)–(q) were committed after `e2a4e1e` (PLAN:69, 94, 134, 146); the repository is public (README:304; DEC:168); the registration question is open as D-04 updated by N-07 (DEC:17, 247); the two rule tags existed only on this machine as of 2026-11-10 (DEC:169). | D-05 option 1 (10 November); public repository |
| 68 | O-4 | C | [partial] "A data inventory of every credentialed and derived artefact on the analysis machine exists" | The inventory was last committed on 2026-11-11 (`4e4add2`). Its addendum covers the 10 November run (`docs/admin/data_inventory.md:311–327`). It has no entry for the PySpark output under `data/spark/` or for `runs/` (README:201), and its only language-model entry is the carry-over check (`docs/admin/data_inventory.md:320`). Still true: no IRB or ethics determination was found in README or `docs/`. Not in the row: language-model inference is local only (PROT:37, 155; METH:351). | PySpark pipeline; language-model arm |
| 69 | O-5 | I | [satisfied (as a statement to write)] "none left the analysis machine" | The repository is public (README:304). Finding F-01: the public base holds lines that the push gate's note-text rule flags, 148 lines across 28 files; they were not read and the question is open as N-09 (BLK:23; DEC:19, 200). DEC:200 also records that no real identifier was found in any tracked file. Exact counts from 1 to 10 were published in August–September documents; they are now suppressed, and the earlier versions remain in git history on GitHub (LOG11:3, 21–22). Derivatives the row does not list: the locked language-model answers (`docs/llm_gold_lock.md`) and the PySpark tables (README:201–204). | Public repository; exposure audit; suppression of 11 November |
| 70 | O-6 | C | [partial] "the choice and the release timing are open decision D-03" | The repository is already public and has no license file; D-03 is still open (DEC:246; README:304). No `LICENSE` file exists at the repository root. `run_pipeline.sh` was last committed on 2026-10-23 (`fcd572b`), before pipeline stages 15–17 of README:191–193 (its content was not read). Not in the row: a second pipeline and environment, `masld_spark/`, `Makefile`, `conf/spark_*.yaml`, `requirements-spark.txt` (README:197–217). | Public repository; stages 15–17; PySpark pipeline |
| 71 | O-7 | C | [satisfied] "61 automated tests, plus an eight-check final audit" | 72 tests at the end of the September run (`docs/run_2026-09-19/FINAL_REPORT.md:24`); 112 passed at the end of the 10 November run (`docs/run_2026-11-10/FINAL_REPORT.md:127`); added since: `tests/test_public_small_counts.py`, `tests/test_hier_bayes.py`, `tests/test_hier_fusion_script.py`, `tests/spark/`. Seeds missing from the row's list: 20261027 (PROT:146), 20261110 (PLAN:100), 20261127 (PLAN:166). Environments missing from the row: the pinned model digest and Ollama version (METH:351); `.venv-spark` with Python 3.12, PySpark 4.1.4 and JDK 21 (README:208). The frozen-hash comparison was repeated in the 10 November run (`docs/run_2026-11-10/FINAL_REPORT.md:125`). | Later runs; (k), (q); PySpark pipeline |
| 80 | R-3 | I | [satisfied] "`aim1c_level1.json` (cell counts printed before every rate)" | Since 2026-11-11 the tracked file shows counts from 1 to 10 as <11 with a second cell withheld; the raw results are in a git-ignored folder (LOG11:6, 13–17). Counts for later analyses are in files the row does not name (RES:460; HIER:21–30, 47–56; `docs/preliminary_2026-11-10.md`). | Suppression of 11 November; later analyses |
| 81 | R-4 | I | [partial] "Fusion Layer-1 coefficients are published in full" | Also published and not in the row: the hierarchical fusion's posterior weights by stratum with its population mean and spread (HIER:19–32); the language-model arm's prompts, model, quantization and digest (PROT:35, 52–60; METH:351). | (q), (h) |
| 82 | R-5 | I | [satisfied at the silver-label stage; pending at the gold stage] "`[PENDING ADJUDICATION]`: every gold-standard performance estimate (Table 4f)" | The hierarchical fusion has TEST results (HIER:34–41) and "GOLD_HOLDOUT is not scored under this amendment" (PLAN:183; README:74), so it has no pending gold-stage estimate. The language-model arm has dev/test results in RES Table 6 (RES:456); its gold-stage evaluation is RES Table 6g (RES:522), limited to classification measures (PLAN:136–138). S17 results exist (`docs/aim1b_llm_label.md`; RES:500). None is in the row's "available now" list. | (q), (p), (h), (j) |
| 83 | R-6 | I | [satisfied] "Every notes-arm table carries the header" | True of `docs/aim1b_notes.md` (lines 3, 13, 149, 163). Later result documents carry differently worded flags that the row does not name: HIER:5 and `docs/aim1b_hier_fusion_S23.md:5`; `docs/llm_review_preliminary.md:3`; `docs/preliminary_2026-11-10.md:3`; README:97. | (q), (h), (k)–(o) |
| 84 | R-7 | I | [satisfied at the computable stage; pending at levels 2 and 3] "33 race levels, 26 language levels, insurance, sex, age band; cell counts first" | The display changed on 2026-11-11: counts from 1 to 10 read <11, and complementary cells and dependent shares are withheld (`docs/aim1c_level1.md:7`; LOG11:13–15). Level 1 also exists with the language-model phenotype (`docs/aim1c_llm_level1.md`; README:88). "The notes, notes-augmented and fusion arms were not stratified": the hierarchical fusion reports calibration in the large by availability stratum (HIER:43–56); no fusion metric by race, insurance, language, sex or age was found. | Suppression of 11 November; (i), (q) |
| 92 | D-2 | I | [satisfied (drafted)] "`docs/manuscript_methods_draft.md` §13, **fifteen** items" | §13 still has fifteen items (METH:323–339). Limitations stated elsewhere since then: TEST is not independent of prompt development for the language-model arm (METH:360; PLAN:76); its admission rule was signed off by a non-clinician and clinician review is outstanding (METH:363; PROT:108); possible pretraining contamination is "Listed as a limitation" (PROT:154); the stated limitations of (l), (m) and (n) (PLAN:112, 120, 125). | (h), (k)–(o) |
| 108 | TRIPOD-LLM 6d, 6e | I | [satisfied] "Raw against parsed output, thresholds (6d, 6e) \| Protocol §3 and §5" | Amendment (p) was committed on 2026-11-11, one day after this row was written: no admission-level probability is defined, and the two candidate scores are "options not taken" (PLAN:136–142; METH:363). PROT itself does not mention amendment (p). | (p) |

### Table 1, continued: statements outside the item tables, and internal consistency

| Line | Where | Tag | Phrase | What is true now | Cause |
| --: | --- | --- | --- | --- | --- |
| 5 | Preamble | X | "**no item numbers are asserted here**" | Lines 106–113 give TRIPOD-LLM item numbers, and line 112 gives "TRIPOD+AI 14, 23a". Line 102 marks them as unchecked against the published checklist. | Block added 2026-11-10 |
| 7 | Preamble | X | "now, in every remaining case, the chart adjudication or an administrative fact the repository does not hold" | Line 109 is pending on "two credentialed annotators and an adjudicator" for sentence annotation, which is neither. Line 17 is pending on a title. | Block added 2026-11-10 |
| 9 | Preamble | X | "silver-label model development diagnostics (partly available)" | Line 7 says "All Aim 1b model jobs have since completed". README:73 says development is complete against keyword labels. | Present since 2026-09-19 (`a9e26da` changed line 7, not line 9) |
| 85 | R-8 (row is current) | X | "all computed" | The kappa estimators are implemented (`scripts/aim1a_estimator.py:203, 324–345`). Every kappa value is `[PENDING ADJUDICATION]` (RES:432–435). | Wording present since 2026-09-19 |
| 121 | Summary 1 | I | "Clinician sign-off on the adjudication criteria (D1–D8). Blocks the entire reference standard" | DEC:252 names three blockers of the start of adjudication: D-01, N-06 and the clinician sign-off. P6-01 to P6-06 are also open (DEC:240–245). | Run of 10 November |
| 123 | Summary 3 | I | "What remains open from the modelling side is narrower and is a reporting obligation rather than a blocker" | Open modelling decisions: D-02, D-06, D-07 (DEC:239, 249, 250). Amendment (q) added and ran a further model (PLAN:148). Sentence-level annotation of the language-model arm has not started (METH:371). | Run of 10 November; (q) |

Status words checked against the four fixed facts:
- **Nothing has been adjudicated.** Every row that depends on adjudication reads pending or partial. The only wording at odds with it is "all computed" on line 85, above.
- **GOLD_HOLDOUT is locked and not scored against any reference.** No row says otherwise. Line 82 implies a pending gold-stage estimate for every arm; the hierarchical fusion has none (Table 1, line 82).
- **No registration exists.** Lines 25, 65 and 124 agree with this.
- **The repository is public.** No row says so. Lines 65, 69 and 70 are written as if it were not (Table 1).

Rows found current (26): T-1 (17), I-1 (24), M-1 (31), M-2 (32), M-4 (34), M-6 (36), M-9 (44), M-11 (51), M-12 (52), M-14 (54), O-2 (66), O-3 (67), O-8 (72), R-1 (78), R-2 (79), R-8 (85), D-1 (91), D-3 (93), D-4 (94), and the TRIPOD-LLM rows on lines 106, 107, 109, 110, 111, 112, 113. Statements outside the tables found current: lines 3, 102, 122, 124, 125.

Checks behind four of those:
- M-4 (34), "`docs/note_coverage.md` itself has not been edited": its last commit is `52ea038`, 2026-08-17.
- O-2, O-3, O-8 (66, 67, 72): a search of README and `docs/**/*.md` for funding, conflicts of interest, IRB or ethics determination, and patient and public involvement found nothing outside the checklist.
- R-2 (79): no characteristics table by DEV / TEST / GOLD_HOLDOUT was found; RES Table 1b (RES:38–46) gives partition counts only.
- Line 111, "no compute record for the GOLD_HOLDOUT run": RES Table 6a still reads "not recorded" for that run (RES:468).

## Table 2. Conditionally stale if draft amendment (r) is adopted

None of this applies today. Each entry says what the draft, as written, would add or contradict. Entries that depend on an open decision say which.

| Line | Item | Checklist phrase | What draft (r) would add or contradict |
| --: | --- | --- | --- |
| 7 | Preamble | "All Aim 1b model jobs have since completed" | S24, and S25 under decision 2, would be registered as "not run when this row was committed" (R-DRAFT:102–103). |
| 18 | A-1 | "The model comparison is now complete" | A fine-tuned notes arm and both fusions refit with it (R-DRAFT:15, 89–92). |
| 25 | I-2 | "seven hypotheses" | Decision 4 is open: no hypothesis is recorded, and one would have to be written before the run (R-DRAFT:121). |
| 33 | M-3 | "Admission grain throughout" | The training unit is the note (R-DRAFT:45). Evaluation is at note, admission and patient level (R-DRAFT:79). |
| 44 | M-9 | "`feature_classification.json`; methods §10.3" | A new predictor: full-note variant-S text from the PySpark chunk table, where the TF-IDF arm read a capped admission document (R-DRAFT:31–34). The encoder was further pretrained on MIMIC-III notes (R-DRAFT:23). |
| 45 | M-10 | "The leakage audit records every exclusion" | Variant M is not used because its mask token leaks the label (R-DRAFT:32). The training label is the rule's per-note flag (R-DRAFT:40). Variant S "removes the lexicon but not its company" (R-DRAFT:94). |
| 51 | M-11 | "sized by a **compute budget**" | The arm is limited to the notes subsample; training on all of DEV is excluded on compute time (R-DRAFT:36–38). Training caps a note at 16 pieces (R-DRAFT:49). |
| 52 | M-12 | "20% TEST / 80% DEV (five folds)" | `splits_v1` is unchanged (R-DRAFT:52). A validation set of 10% of subjects is added inside the training folds, a seed of its own (R-DRAFT:54). |
| 53 | M-13 | "TEST is touched once per model." | TEST once for the new arm, after sign-off (R-DRAFT:81). Both fusions are refit and scored on TEST again, and TF-IDF is refit on full-note text and scored on TEST (R-DRAFT:86, 90–92). GOLD_HOLDOUT is not scored (R-DRAFT:95). |
| 54 | M-14 | "Three variants reported side by side for every learner and feature set" | Unweighted loss only, as drafted; decision 3 is open (R-DRAFT:65, 117–120). |
| 55 | M-15 | "so no arm was chosen by hand" | Fixed settings and no hyperparameter search (R-DRAFT:29, 61–64). The pooling rule is chosen on fold 0 (R-DRAFT:46, 59). An early-stopping rule is added (R-DRAFT:55–58). The fusions take the fine-tuned logit "in place of" TF-IDF by specification, not by the DEV selection rule (R-DRAFT:90). |
| 56 | M-16 | "Layer 1 = logistic regression on the two out-of-fold logits" | Both fusions refit with the fine-tuned arm (R-DRAFT:89–93). TEST predictions are the mean of five fold models' logits (R-DRAFT:60). |
| 57 | M-17 | "no decision threshold is proposed" | F1 at the DEV maximum-F1 threshold, applied unchanged to TEST, and counts above that threshold (R-DRAFT:82, 88). Log loss is added (R-DRAFT:78). |
| 59 | M-19 | "H1c in the pre-specification commit" | Counts above the threshold by age, sex, race and ethnicity, and insurance, with "<11" and complementary suppression (R-DRAFT:88). |
| 69 | O-5 | "none left the analysis machine" | As drafted, weights are never uploaded (R-DRAFT:76). Option (ii) of open decision 2 is a run on a cloud GPU (R-DRAFT:115). S25's base weights would be downloaded (R-DRAFT:28). |
| 71 | O-7 | "All seeds fixed and recorded" | A seed of its own (R-DRAFT:54, 64). Full precision on Apple MPS, hardware recorded with every run (R-DRAFT:66–67). Run logs in untracked `runs/<name>/` (R-DRAFT:70). |
| 81 | R-4 | "cannot be released" | Fine-tuned weights are a further credentialed derivative, never uploaded (R-DRAFT:76). Base models are pinned by revision (R-DRAFT:21, 25). |
| 82 | R-5 | "pending at the gold stage" | DEV out-of-fold and TEST results for the arm and the refit fusions (R-DRAFT:77–92). No gold-stage estimate: GOLD_HOLDOUT is not scored (R-DRAFT:95). |
| 83 | R-6 | "Every notes-arm table carries the header" | Results are described as development diagnostics, not accuracy estimates (R-DRAFT:94). |
| 84 | R-7 | "The notes, notes-augmented and fusion arms were not stratified" | Stratum counts only (R-DRAFT:88). No performance metric by stratum is specified. |
| 92 | D-2 | "the transformer arm under-performing a bag-of-words baseline and never being fine-tuned" | Would stop being true once S24 is run (R-DRAFT:15, 20–22). The "chunked BERT" item depends on open decision 2, Clinical-Longformer (R-DRAFT:24–28, 113–116). METH:335 carries the same text. |
| 123 | Summary 3 | "~~The model jobs that were still running when this file was written.~~ **Resolved.**" | New model jobs would exist. D-02, D-06 and D-07 "stay open" (R-DRAFT:96). |

Rows in Table 2 that are current today: M-9, M-11, M-12, M-14. The other sixteen item rows are already in Table 1.

The TRIPOD-LLM block (lines 100–113) is headed for "the language-model arm", the sentence-review model. Draft (r) would add transformer arms with their own pinned revisions and compute estimates (R-DRAFT:21, 25, 129–136). The block has no row for them. Whether its items apply to a fine-tuned encoder was not assessed.

## Table 3. In the plan or repository, absent from the checklist

"Absent" means a search of the checklist for the term found nothing.

| What | Where it is | Checklist |
| --- | --- | --- |
| Amendment (q): hierarchical Bayesian fusion, as a model | PLAN:144–183; HIER; README:69, 74, 193; `scripts/hier_bayes.py`, `scripts/run1127_hier_fusion.py` | No occurrence of "hierarch", "Bayes" or "amendment (q)" |
| Registry row S23 (FS-A sensitivity of the hierarchical fusion) | PLAN:49, 180; `docs/aim1b_hier_fusion_S23.md` | No occurrence of "S23" |
| The eight availability strata and the three flags that define them | PLAN:151–156; HIER:21–30 | Absent |
| Sampler, its validation tests, and the convergence policy (R-hat, effective sample size, divergences, four attempts) | PLAN:159–173; `tests/test_hier_bayes.py`; HIER:11–17 | Absent |
| "GOLD_HOLDOUT is not scored under this amendment" | PLAN:183; README:74 | Absent |
| Amendment (p): the language-model arm is a classifier only | PLAN:132–142; METH:363; README:121; `scripts/run1111_amendment_p.py` | Absent; the TRIPOD-LLM block predates it by one day |
| Amendments (h)–(j) and registry rows S15–S17 by letter or ID; S17 label dependence | PLAN:41–43, 67–88; `docs/aim1b_llm_label.md`; README:111; RES:500 | The block describes the arm but cites no amendment or registry ID; S17 is absent |
| Amendments (l)–(o), S19–S22: fibrosis index by cell, later outcomes, coding by period, imaging funnel | PLAN:45–48, 106–130; `docs/preliminary_2026-11-10.md`; RES:528; README:126–131 | Absent. (k), S18, appears only as a methods subsection name on line 107 |
| Lock of the language-model answers and the tag `llm-gold-lock-v1` | `docs/llm_gold_lock.md`; METH:365; README:121, 319 | Absent; line 123 cites only `docs/aim1b_locked_predictions.md` |
| Public small-count rule of 2026-11-11 (counts 1–10 as <11, complementary cells and shares withheld) | LOG11:3–18; `scripts/public_counts.py`; `tests/test_public_small_counts.py`; METH:317; README:300 | Absent; lines 59 and 84 mention the cell floor of 11 only |
| The repository is public; the push gate and gated push | README:304–310; `scripts/run1110_push_gate.py`, `scripts/run1110_gated_push.sh`; `tests/test_run1110_push_gate.py` | Absent |
| Incident I-01, held-back files B-01, finding F-01 | BLK:5, 14, 23; DEC:19, 193–200 | Absent |
| PySpark rebuild of the data preparation (`masld_spark`): checksummed ingest, cohort, splits, notes, gates, parity; local mode on MIMIC; cluster path on invented data only; Databricks never run | README:197–296; `docs/spark_cluster.md:5–8`; `tests/spark/`; `requirements-spark.txt` | No occurrence of "Spark" |
| Open decisions N-02 to N-09, including N-04 (which note axis the Aim 1a headline uses) and N-06 (chart criteria against the locked prompt) | DEC:12–19 | No occurrence of any "N-" decision |
| Open decisions D-02, D-06, D-07 and P6-01 to P6-06 | DEC:239–245, 249–250 | Only D-01 and D-03 are named (lines 70, 122, 124) |
| Study-team timed pilot packets (not adjudication) | `docs/run_2026-11-10/RUN_LOG.md:76`; `docs/admin/data_inventory.md:317` | Absent |
| Reviewer one-pager and study one-pager | README:320; DEC:215 | Absent |
| Proposed revision of the adjudication criteria (untracked) | README:321; DEC:199 | Absent |
| Draft amendment (r) and its feasibility pilot of 2026-11-28/29 | R-DRAFT:3–9, 129–136 | Absent (see Table 2) |
| README sections "Purpose", "What kind of study this is", "Gaps this research fills" | README:9–45 | Not cited by I-1 (line 24) |
| A working paper outside the repository that describes the fusion as hierarchical Bayesian | PLAN:149 | Absent |

## Table 4. Citations in the checklist that no longer resolve

Every file path cited in the checklist exists (51 distinct backticked paths, each tested for existence; six are bare file names, listed below). Every cited section and table heading was found. The cited commit `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b` resolves to a commit. The exceptions and qualifications are below.

| Line | Citation | What was found |
| --: | --- | --- |
| 65 | "`docs/reference_standard.md` lines 31, 94 and 126" as carrying "pre-registered" | No longer resolves. Line 31 is now the heading "## 2. Adjudication criteria, frozen in the repository before review"; lines 94 and 126 now end "No registry is claimed."; the correction note is at line 128. |
| 71 | "61 automated tests" | The number no longer matches (72 and 112 in the two final reports; more added since). The current count was not measured, because the test suite was not run. |
| 65, 70 | "logged in `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md`"; "open decision D-03" | Both resolve (D-03 at `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md:96`). Their current status is restated in a later file: DEC:246 (D-03) and DEC:248 (D-05). |
| 80 | "`aim1c_level1.json`" | Resolves at `docs/run_2026-09-19/results/aim1c_level1.json`. Its content changed on 2026-11-11 (`3234290`): small counts suppressed. |
| 34, 78, 80 | "`cohort_flow.json`", "`phase2_splits.json`", "`integrity_gate.json`" | Cited without a directory. All three exist under `docs/run_2026-09-19/results/`. |
| 34, 79 | "`note_coverage.md`", "`table2.md`" | Cited without a directory. They exist as `docs/note_coverage.md` and `docs/tables/table2.md`. |
| 70 | "`run_pipeline.sh`" | Exists. Last commit 2026-10-23; content not read. |
| 109 | "Annotation guide" | No path given. `docs/adjudication/llm_sentence_annotation_guide.md` exists. |
| 106, 111 | "run manifest" | Not checkable: run manifests are under `data/`, which this audit did not open (PROT:36). |

Sections and tables confirmed: METH §1, §2, §3, §10.3, §10.4, §13 and the §14 paragraphs named on lines 106–113 (METH:9, 19, 42, 178, 192, 323, 349–369); `docs/reference_standard.md` "Study context" (:3); `docs/aim1a_loose_ends.md` §4.5 and §4.6 (:35, :54); `docs/adjudication_criteria.md` §1 (:12); `docs/aim1a_crosstab.md` Step 2 (:31); PROT §3, §5, §6, §8 (:33, :105, :121, :158); PLAN §1 (:7); RES Tables 1, 4b, 4b-v, 4c, 4c-i, 4d, 4d-i, 4e, 4f, 6a; reference entry R13 (`docs/references/verified_references.md:159`).

## Count summary

| | Checklist rows or statements |
| --- | --: |
| Item rows checked | 51 |
| Current | 26 |
| — of which conditionally stale under draft (r) | 4 |
| Stale | 25 |
| — with a contradicted statement (C) | 8 |
| — incomplete (I) | 17 |
| — of which also affected by draft (r) | 16 |
| Item rows in Table 2 (conditional under draft (r)) | 20 |
| Statements outside the tables checked | 10 |
| — current | 5 |
| — incomplete (lines 121, 123) | 2 |
| — internally inconsistent (lines 5, 7, 9) | 3 |
| Things in the plan or repository with no mention (Table 3) | 21 |
| Citations that no longer resolve (Table 4) | 2 |

## What could not be checked, and why

- **Files outside `docs/`, `scripts/`, `tests/` and `README.md`** were not read: `run_pipeline.sh`, `requirements*.txt`, `sql/`, `Makefile`, `conf/`, `masld_spark/`. For these only existence and last-commit date are reported.
- **Anything under `data/`, `models/`, `logs/`, `runs/`** was not opened or listed. Statements about the PySpark output, the raw results folder and run manifests rest on README, LOG11 and PROT.
- **The test suite was not run**, so the current number of tests is not known.
- **The remote was not contacted.** That the repository is public, and which tags are on the remote, are taken from README:304 and DEC:168–169 as of 2026-11-10/11.
- **Results JSON files were not opened.** Numbers come from the rendered Markdown documents.
- **`docs/adjudication/criteria_revision_proposal.md`** (untracked, held back by the push gate) was not read; only its existence is reported.
- **`docs/run_2026-11-27/`** holds no run log, only `AMENDMENT_q_DRAFT.md` and `results/`. The draft was not compared line by line with PLAN §8.
- **The published TRIPOD+AI and TRIPOD-LLM item texts** were not consulted. The checklist states that its own row labels are not the published numbering (line 5), and this audit did not map rows to published items.
- **The date of decision 1 of draft (r)** (2026-12-02) is recorded only inside the untracked draft.
