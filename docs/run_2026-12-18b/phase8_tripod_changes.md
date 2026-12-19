# Phase 8.1 — rows changed in `docs/tripod_ai_checklist.md`

2026-12-18 (run_2026-12-18b). Working-tree edit only; nothing staged or committed.

**Scope.** The 25 stale item rows listed in `docs/run_2026-12-18/phase6_tripod_reconciliation.md` Table 1 (8 tagged C, 17 tagged I) were each checked against the source cited there before the row was changed. One further row, M-14 (line 54), was changed under Phase 8.3 (audit items 6 and 7; see `phase8_triage.md`). No row was added or removed, so every line number below is the same before and after. The table format, labels and order are unchanged. The statements outside the tables (lines 5, 7, 9, 85, 121, 123) were not changed. The four rows that phase 6 found current but conditional on draft amendment (r) (M-9, M-11, M-12, M-14) were not changed for (r).

**Plan in force.** `docs/analysis_plan_prespecified.md` (PLAN), amendments (a)–(q). Draft amendment (r) (`docs/run_2026-11-29/AMENDMENT_r_DRAFT.md`, R-DRAFT) is unsigned (R-DRAFT:3) and is cited only as conditional, always with "decisions 2–5 open". Draft amendments (s) and (t) are not in force; (t) is named once (line 57).

**Short names.** METH = `docs/manuscript_methods_draft.md`; RES = `docs/manuscript_results_skeleton.md`; HIER = `docs/aim1b_hier_fusion.md`; HIER23 = `docs/aim1b_hier_fusion_S23.md`; PROT = `docs/llm_review_protocol.md`; DEC = `docs/run_2026-11-10/DECISIONS_FOR_KYLE.md`; LOG11 = `docs/run_2026-11-11/RUN_LOG.md`; BLK = `docs/run_2026-11-10/BLOCKERS.md`; P4 = `docs/run_2026-12-18/phase4_aim1b_prespec_audit.md`; P6 = the phase 6 reconciliation.

**Verification of the phase 6 findings.** All 25 were confirmed against their sources. One correction to P6's own wording: P6 cites PROT:142 and PROT:154–155 without section numbers; they are in PROT §6 and §7 (`docs/llm_review_protocol.md:121`, `:152`), and the rows cite those sections.

---

## Rows changed

### Line 18 — A-1 (I)
- **Old (part):** "The model comparison is now complete (results Tables 4b–4e) and can be summarized."
- **New (part):** "The model comparison of the 19 September run is complete (results Tables 4b–4e) and can be summarized. A hierarchical Bayesian fusion was added later by amendment (q) and run on DEV/TEST (HIER, HIER23); the results skeleton has no table for it. The language-model arm and the exploratory analyses of 10 November are in results Tables 6 and 7. Further arms would exist only if draft amendment (r) is signed (decisions 2–5 open)." Last sentence of the row unchanged.
- **Evidence:** PLAN:144–183; HIER:34–41; HIER23:32–39; README:69, :74; RES has no "hierarch" (`grep -c hierarch` = 0 before this run's Phase 8.3 pointer at RES:310); RES:456 (Table 6), RES:528 (Table 7); R-DRAFT:3, :89–92, :113–127.

### Line 25 — I-2 (I)
- **Old (part):** "… committed at `e2a4e1e…` before any model was trained. **Not a public registration**; see the Open-science section."
- **New (added):** "The plan now also holds amendments (h)–(q) (§5–§8, dated 2026-10-27 to 2026-11-27) for analyses not in the 7 September plan, with registry rows S15–S23; each states what had already been seen, amendment (h) was written after some dev/test results had been seen, and amendment (q) records no hypothesis. Draft amendment (r) is unsigned and records no hypothesis (its decision 4 is open). **Not a public registration** (D-04, updated by N-07)."
- **Evidence:** PLAN:41–49, :67–69, :75, :94, :132–134, :144–146; R-DRAFT:3, :121; DEC:17, :247.

### Line 33 — M-3 (C)
- **Old (part):** "Admission grain throughout; … all splitting and all bootstrapping are at subject level (`docs/aim1b_splits.md`, `docs/aim1c_level1.md`)."
- **New (part):** "Admission grain for the primary analyses; … Amendment (m), S20, is at subject grain (PLAN §6). The language-model arm asks each distinct sentence unit once (methods §14), and the README reports patient-level figures for it. All splitting is at subject level; model-metric and stratum bootstraps are subject-cluster bootstraps; the Aim 1a estimator's bootstrap resamples within sampling cells (methods §12); amendments (k) and (m) use Wilson intervals instead of a bootstrap."
- **Evidence:** PLAN:115 (subject grain), :102 and :118 (Wilson); METH:353 (each distinct unit asked once); README:102–103 (patients); METH:315 (bootstrap types, including the within-cell bootstrap).

### Line 35 — M-5 (I)
- **New (added before "Missing:"):** "Availability also defines strata: the hierarchical Bayesian fusion of amendment (q) gives each of eight strata, formed from three availability flags (discharge summary linked; liver imaged in the stay or the 365 days before; AST, ALT and platelets all measured), its own partially pooled weights (HIER). Amendment (l) reports FIB-4 computability by cell, which differs by cell (`docs/preliminary_2026-11-10.md`)."
- **Evidence:** PLAN:151–156; HIER:7, :21–30; PLAN:108, :112; README:128.

### Line 42 — M-7 (C)
- **Old (part):** "Two computable outcomes are fully defined (the ICD code set in `sql/masld_coded.sql`; the note rule in `docs/note_phenotype_spec.md` v1.1.0)."
- **New (part):** "Three computable outcomes are defined: the ICD code set in `sql/masld_coded.sql` (whether ICD-9 571.9 stays in the primary set is open decision D-01); the note rule …; and the language-model phenotype, a second computable note phenotype (amendment (h), S15; PROT), evaluated against chart review as a classifier only (amendment (p)). … Also open: N-06 (chart criteria independent of the locked language-model prompt or aligned to it), P6-01 to P6-06, and an untracked proposed revision of the criteria (DEC)." The D1–D8 sentence is unchanged.
- **Evidence:** PLAN:41, :71–73, :136; README:59; DEC:238 (D-01 open), :16 (N-06), :240–245 (P6-01 to P6-06), :199; README:321; `docs/adjudication_criteria.md` Draft 1 (P6 Table 1, line 42).

### Line 43 — M-8 (I)
- **New (added):** "Reviewers also never see language-model answers or any ordering based on them (PROT §6; methods §14). The reviewer one-pager no longer states the study question (N-10, resolved 2026-11-11)."
- **Evidence:** PROT:142 (in §6, PROT:121); METH:371; DEC:215; README:320.

### Line 45 — M-10 (I)
- **New (added):** "These exclusions cover the structured arm. For the hierarchical fusion of amendment (q), code status, race, insurance, language, sex and age are never inputs. The language-model sentence extractor does not import the frozen rule's lexicon (methods §14)."
- **Evidence:** PLAN:157; METH:349.

### Line 53 — M-13 (C)
- **Old status:** "**satisfied**". **New status:** "**satisfied for GOLD_HOLDOUT; partial for TEST**" (status vocabulary of checklist line 7: "partial" — some of it exists and what is missing is named).
- **Old (part):** "TEST is touched once per model."
- **New (part):** "…; GOLD_HOLDOUT has not been scored against any reference. Each model of the 19 September run was scored on TEST once. Later uses of TEST: the language-model prompt was revised twice on information that included TEST, so TEST is not independent of prompt development for that arm (amendment (h); methods §14); amendment (j), S17, re-scored the locked TEST predictions against a second label; amendment (q) refit the stacked fusion on the same DEV rows and scored it on TEST again as the comparator (HIER). Draft amendment (r) would score TEST again for both refit fusions (decisions 2–5 open)."
- **Evidence:** PLAN:57 (c), :76, :84–88, :175, :183; METH:166, :196, :360; HIER:34–41; R-DRAFT:81, :86, :90–92. GOLD_HOLDOUT not scored: P6 "four fixed facts"; PLAN:183; R-DRAFT:95.

### Line 55 — M-15 (I)
- **New (added at end):** "The selection metric, DEV out-of-fold AUPRC, was fixed during the 19 September run and is not in the 7 September plan (methods §10.5, sentence added 2026-11-10). Amendment (q) adds a model with stated priors, a Hamiltonian Monte Carlo sampler written for the study (`scripts/hier_bayes.py`, validated in `tests/test_hier_bayes.py`), 4 chains of 1,000 draws, seed 20261127, and a four-attempt convergence policy fixed in the amendment; the third attempt was the first to meet every criterion for the primary fit (HIER) and the first attempt for S23 (HIER23)."
- **Evidence:** METH:242; PLAN:158–173; HIER:11–17; HIER23:11–15.

### Line 56 — M-16 (I)
- **New (added at end):** "The notes Layer-0 input is the unweighted TF-IDF variant, set in the script (`scripts/run0919_fusion_lock.py:40`); the DEV out-of-fold AUPRC rule compares it with the embedding head only. The stacked fusion remains the version of record. A second combination exists beside it: the hierarchical Bayesian fusion of amendment (q), on the same two Layer-0 inputs, partially pooled across eight availability strata, with FS-A sensitivity S23 (HIER, HIER23); it is a TEST-only development diagnostic and GOLD_HOLDOUT is not scored under it. Draft amendment (r) would refit both fusions with a fine-tuned notes arm (decisions 2–5 open)."
- **Evidence:** `scripts/run0919_fusion_lock.py:40`, `:46`; P4 §2.3 and open item 10; README:68–69; PLAN:148–150, :180, :183; R-DRAFT:89–92.

### Line 57 — M-17 (C)
- **Old (part):** "AUROC, AUPRC, Brier score, calibration intercept and slope are computed for every arm and variant."
- **New (part):** "… computed for every model arm and variant of the 19 September run. For the language-model arm no admission-level probability is defined: AUROC, AUPRC and calibration are not reported, and against chart review it is reported with sensitivity, specificity and predictive values with the sampling weights (amendment (p)). Amendment (q) adds log loss, and calibration in the large per stratum. The plan has no metric list for the main Aim 1b arms; one is in draft amendment (t), not in force. Draft amendment (r) would add log loss and F1 at a DEV maximum-F1 threshold (decisions 2–5 open)." The decision-curve sentence is unchanged.
- **Evidence:** PLAN:136–138; METH:363; PLAN:176, :178; HIER:36, :43; P4 §4 ("the plan as it now stands has no metric list for the main Aim 1b arms"); R-DRAFT:78, :82.

### Line 58 — M-18 (I)
- **New (added before "No p-values"):** "Wilson bounds for amendments (k) and (m) and for the quantization check; posterior 95% intervals, with R-hat, effective-sample-size and divergence criteria, for amendment (q)."
- **Evidence:** PLAN:102, :118; PROT:101; PLAN:167; HIER:13–19.

### Line 59 — M-19 (I)
- **New (added):** "Level 1 was repeated with the language-model phenotype under amendment (i), S16 (`docs/aim1c_llm_level1.md`). The equity variables are never inputs to the hierarchical fusion (amendment (q)). Since 2026-11-11, counts from 1 to 10 read <11, and a second cell and dependent shares are withheld where a total would reveal them (`docs/aim1c_level1.md`). Draft amendment (r) would add counts above a threshold by stratum (decisions 2–5 open)."
- **Evidence:** PLAN:42, :77–83; README:88; PLAN:157; LOG11:13–15; `docs/aim1c_level1.md:7`; R-DRAFT:88.

### Line 65 — O-1 (C)
- **Old (part):** "…the hypotheses, sensitivity registry and amendments committed at `e2a4e1e…` … Three tracked files still carry that wording (`docs/reference_standard.md` lines 31, 94 and 126) and need correcting; logged in `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md`. The alternative — creating a registration now — would be a post-hoc registration of already-computed computable-stage results and must be described as such."
- **New (part):** "…amendments (a)–(g) committed at `e2a4e1e…` … Amendments (h)–(q) were committed later, from 2026-10-27 to 2026-11-27, each stating what had already been seen. The repository is public. Of the tags, only `llm-gold-lock-v1` is on the remote; the two rule tags exist only on the analysis machine. … The three lines of `docs/reference_standard.md` that carried that wording (31, 94 and 126) were corrected on 2026-11-10 in commit `3aec3fb` (D-05, option 1); D-05 is partly closed, because a sentence in an older draft outside the repository is untouched. Open: registration (D-04, updated by N-07), and whether the two rule tags are pushed or the "git-tagged" sentences are narrowed. Creating a registration now would post-date the computable-stage results, the dev/test language-model results and the exploratory analyses of 10 November, and must be described as such." The "no registry entry" and "must not use the word" sentences are unchanged.
- **Evidence:** `git show e2a4e1e:docs/analysis_plan_prespecified.md` (§3 holds amendments (a)–(g); §5–§8 absent); PLAN:67, :90, :132, :144; README:304; `docs/run_2026-12-18/FINAL_REPORT.md:30` and DEC:169 (one tag on the remote, the rule tags local; the remote was not contacted by this run, `git tag` lists all three locally); `git show --stat 3aec3fb` (2026-11-10, changes `docs/reference_standard.md`); DEC:248; DEC:17, :247; DEC:179 (draft text "post-dates the computable-stage results, the dev/test language-model results and the exploratory analyses of 10 November 2026"). Decision IDs from `docs/run_2026-12-18/FINAL_REPORT.md:53–57` (rows 4, 5, 8).

### Line 68 — O-4 (C)
- **Old (part):** "A data inventory of every credentialed and derived artefact on the analysis machine exists (`docs/admin/data_inventory.md`)."
- **New (part):** "A data inventory of credentialed and derived artefacts exists (`docs/admin/data_inventory.md`, last updated for the run of 10 November); it has no entry for the PySpark output under `data/spark/` or for `runs/`. Language-model inference is local only (PROT §3, §7)."
- **Evidence:** `git log -1 -- docs/admin/data_inventory.md` = `4e4add2` 2026-11-11; `docs/admin/data_inventory.md:311–327` (last addendum, run of 10 November); `grep -c spark docs/admin/data_inventory.md` = 0; README:201; PROT:37, :155; METH:351.

### Line 69 — O-5 (I)
- **New (added):** "Derivatives this statement does not list: the locked language-model answers (`docs/llm_gold_lock.md`) and the PySpark tables under `data/spark/`. The repository is public. Exact counts from 1 to 10 were published in August–September documents; they are now suppressed, and the earlier versions remain in git history on GitHub (LOG11). Lines in already-public documents that the push gate's note-text rule flags (148 lines across 28 files; not read) are open as N-09 (finding F-01, BLK); no real identifier was found in any tracked file. Draft amendment (r) names a cloud GPU as option (ii) of its decision 2 (decisions 2–5 open)."
- **Evidence:** `docs/llm_gold_lock.md` (exists); README:201–204, :304; LOG11:3, :21–22; DEC:19, :200; BLK:23; R-DRAFT:115.

### Line 70 — O-6 (C)
- **Old (part):** "(`run_pipeline.sh`, `README.md`) … the choice and the release timing are open decision D-03"
- **New (part):** "(`run_pipeline.sh`, last committed 2026-10-23, before pipeline stages 15–17 of `README.md`) … A second implementation of the data preparation has its own environment: `masld_spark/`, `Makefile`, `conf/spark_*.yaml`, `requirements-spark.txt` (README "PySpark pipeline"). The repository is already public. **No license file exists**; the license choice is open decision D-03, …"
- **Evidence:** `git log -1 -- run_pipeline.sh` = `fcd572b` 2026-10-23; README:191–193 (stages 15–17), :197–217; `ls` (the four paths exist; no `LICENSE` or `LICENSE.md` at the root); DEC:246; README:304.

### Line 71 — O-7 (C)
- **Old (part):** "…20260925 precision simulation). Environment pinned from `pip freeze`. Frozen-artefact SHA hashes recorded at the start and end of the run and compared. 61 automated tests, plus an eight-check final audit (…)."
- **New (part):** seeds 20261027 (quantization-check sample), 20261110 (carry-over sample), 20261127 (hierarchical fusion) added; "the language-model arm records the model digest and Ollama version (methods §14); the PySpark pipeline uses `.venv-spark` with Python 3.12, PySpark 4.1.4 and JDK 21"; hash comparison "again in the run of 10 November"; "Automated tests: 72 at the end of the September run and 112 passing at the end of the run of 10 November; added since: `tests/test_public_small_counts.py`, `tests/test_hier_bayes.py`, `tests/test_hier_fusion_script.py`, `tests/spark/`. The current count was not measured for this update."; "Draft amendment (r) would add a seed of its own, recorded at `R-DRAFT:54` (decisions 2–5 open)."
- **Evidence:** PROT:146; PLAN:100, :166; METH:351; README:208; `docs/run_2026-11-10/FINAL_REPORT.md:125`, `:127`; `docs/run_2026-09-19/FINAL_REPORT.md:24`; `ls tests/` (the four paths exist); R-DRAFT:54. The test suite was not run (rule: no repository scripts).

### Line 80 — R-3 (I)
- **New (added):** "since 2026-11-11 counts from 1 to 10 read <11, with a second cell withheld where a total would reveal one, and the raw results are in a git-ignored folder. Counts for later analyses are in results Table 6, HIER and HIER23 (admissions and positives by stratum), and `docs/preliminary_2026-11-10.md`."
- **Evidence:** LOG11:6, :13–17; RES:456–468; HIER:21–30, :47–56; HIER23:19–28, :45–54.

### Line 81 — R-4 (I)
- **New (added):** "Also published: the hierarchical fusion's posterior weights by stratum, with the population mean and the spread across strata (HIER, HIER23); the language-model arm's prompts, model, quantization and digest (PROT §3–§4; methods §14). Draft amendment (r) would add fine-tuned weights, a further credentialed derivative (decisions 2–5 open)."
- **Evidence:** HIER:19–32; HIER23:17–30; PROT:35, :52–60 (§3 at :33, §4 at :50); METH:351; R-DRAFT:76.

### Line 82 — R-5 (I)
- **Old (part):** "the **structured arm** (three learners × three feature sets × three imbalance variants, …" and "`[PENDING ADJUDICATION]`: every gold-standard performance estimate (Table 4f)."
- **New (part):** "the **structured arm** (CatBoost on three feature sets and XGBoost and LightGBM on FS-A and FS-B, each with three imbalance variants — 21 rows; …"; added: the hierarchical fusion and S23, TEST only, with paired differences against the refit stacked fusion, and no pending gold-stage estimate because GOLD_HOLDOUT is not scored under (q); the language-model arm's dev/test results (Table 6) and its gold-stage Table 6g limited to classification measures (amendment (p)); the amendment (j) re-scoring (Table 6e); "Draft amendment (r) would add DEV and TEST results for a fine-tuned arm and the refit fusions, with no gold-stage estimate (decisions 2–5 open)"; last sentence now "every other gold-standard performance estimate (Table 4f)".
- **Evidence:** `scripts/run0919_aim1b_structured.py:115`; RES:354 ("as fitted (21)"); P4 open item 7; HIER:34–41; HIER23:32–39; PLAN:183; RES:456, :500, :522; PLAN:136–138; `docs/aim1b_llm_label.md`; R-DRAFT:77–95.

### Line 83 — R-6 (I)
- **New (added):** "Later result documents carry differently worded flags: "Development diagnostic. Silver label — known error; not adjudicated truth" (HIER, HIER23); "PRELIMINARY and exploratory" (`docs/llm_review_preliminary.md`, `docs/preliminary_2026-11-10.md`); "Computable stage only — not yet validated by chart review" (README, preliminary results)."
- **Evidence:** HIER:5; HIER23:5; `docs/llm_review_preliminary.md:3`; `docs/preliminary_2026-11-10.md:3`; README:97.

### Line 84 — R-7 (I)
- **Old (part):** "414 stratum rows across race, insurance, language, sex and age band under nine CatBoost models" and "The notes, notes-augmented and fusion arms were not stratified".
- **New (part):** suppression rule added after "cell counts first"; "Level 1 also exists with the language-model phenotype (`docs/aim1c_llm_level1.md`)"; "414 stratum rows across race, insurance, sex and age band (no language stratum; `scripts/run0919_aim1b_structured.py:151`)"; "The hierarchical fusion reports calibration in the large by availability stratum (HIER); no fusion metric by race, insurance, language, sex or age exists. The notes, notes-augmented and fusion arms were not stratified by equity variable".
- **Evidence:** `docs/aim1c_level1.md:7`; LOG11:13–15; README:88; `scripts/run0919_aim1b_structured.py:151` (`for var in ["race", "insurance", "gender", "age_band"]`); P4 §4.4 and open item 19; HIER:43–56.

### Line 92 — D-2 (I)
- **New (added):** "Limitations stated elsewhere since then and not among the fifteen: TEST is not independent of prompt development for the language-model arm (methods §14; amendment (h)); that arm's admission rule was signed off by a non-clinician and clinician review is outstanding (methods §14; PROT §5); possible pretraining contamination (PROT §7); the stated limitations of amendments (l), (m) and (n). What may be claimed from the transformer item is open decision D-06; the item would change if draft amendment (r) is signed and S24 is run (decisions 2–5 open)."
- **Evidence:** METH:323–339 (fifteen items, unchanged); METH:360; PLAN:76; METH:363; PROT:108 (§5 at :105); PROT:154 (§7 at :152); PLAN:112, :120, :125; DEC:249 (D-06); R-DRAFT:15, :20–28, :113–127; METH:335.

### Line 108 — TRIPOD-LLM 6d, 6e (I)
- **Old ("Where" cell):** "Protocol §3 and §5; the stored reply, strict flag, stop reason and probabilities"
- **New ("Where" cell):** "… probabilities. Amendment (p) (PLAN §7, 2026-11-11): no admission-level probability is defined, and the two candidate scores are options not taken; the protocol does not mention amendment (p)". Status unchanged ("satisfied").
- **Evidence:** PLAN:132–142; METH:363; `grep -c "(p)" docs/llm_review_protocol.md` returns 0 (P6 Table 1, line 108). Note: this row sits inside the block that `scripts/run1110_manuscript_llm.py` writes between the `run_2026-11-10 language-model arm` markers; a rerun of that script would overwrite this edit.

### Line 54 — M-14 (changed under Phase 8.3, audit items 6 and 7)
- **Old (part):** "Three variants reported side by side for every learner and feature set — unweighted, weighted, and weighted with an analytic prior correction …"
- **New (part):** "Three variants — unweighted, weighted, and weighted with an analytic prior correction (a −log(w) logit shift) — reported side by side for every structured learner and feature set fitted (CatBoost on FS-A, FS-B and FS-AVAIL; XGBoost and LightGBM on FS-A and FS-B; `scripts/run0919_aim1b_structured.py:115`), for the three TF-IDF text variants and for the notes-augmented model, … The two embedding heads were fitted unweighted only (`scripts/run0919_notes_embed_arm.py:64-67`)."
- **Evidence:** `scripts/run0919_aim1b_structured.py:115`; `scripts/run0919_notes_tfidf.py:44-65` (P4 §2.1); `scripts/run0919_notes_embed_arm.py:64-67`, `:101-112`; P4 open items 6 and 7.

---

## Rows depending on open decisions, as now written

| Line | Row | Decision named in the row |
| --: | --- | --- |
| 18 | A-1 | amendment (r) decisions 2–5 |
| 25 | I-2 | D-04 / N-07; amendment (r) decision 4 |
| 42 | M-7 | D-01; N-06; P6-01 to P6-06; D1–D8 (clinician) |
| 53 | M-13 | amendment (r) decisions 2–5 |
| 56 | M-16 | amendment (r) decisions 2–5 |
| 57 | M-17 | draft amendment (t); amendment (r) decisions 2–5 |
| 59 | M-19 | amendment (r) decisions 2–5 |
| 65 | O-1 | D-04 / N-07; D-05 (partly closed); push of the rule tags or narrowing of the "git-tagged" sentences |
| 69 | O-5 | N-09; amendment (r) decision 2 |
| 70 | O-6 | D-03 |
| 71 | O-7 | amendment (r) decisions 2–5 |
| 81 | R-4 | amendment (r) decisions 2–5 |
| 82 | R-5 | amendment (r) decisions 2–5 |
| 92 | D-2 | D-06; amendment (r) decisions 2–5 |

Not named in any row: draft amendment (s) (`n_diagnoses`), because the checklist row that would carry it (M-9, line 44) was found current by P6 and was not changed; N-08 (no stale row concerns reviewer terms).

## Not changed, and why

- Lines 5, 7, 9, 85, 121, 123 (statements outside the item tables; P6 tags X or I): outside the 25 stale item rows.
- Rows M-9, M-11, M-12 (Table 2 of P6, conditional on (r)): current today; changing them for an unsigned draft would describe something not in force.
- Line 85 ("all computed", R-8): P6 Table 1 continued tags it X, not as a stale item row.

## Numbers introduced into the checklist, and their sources

`scripts/run0919_verify_doc_numbers.py` checks numbers in this file against results files; it was not run (rule: no repository scripts). Every number added: 20261027 (PROT:146), 20261110 (PLAN:100), 20261127 (PLAN:166), the draft's own seed (R-DRAFT:54), 72 (`docs/run_2026-09-19/FINAL_REPORT.md:24`), 112 (`docs/run_2026-11-10/FINAL_REPORT.md:127`), 148 and 28 (DEC:200), 3.12 / 4.1.4 / 21 (README:208), 2026-10-23 (`git log -1 -- run_pipeline.sh`), 21 rows (RES:354), 1,000 draws and 4 chains (PLAN:166), 365 days (PLAN:153), eight strata (PLAN:151). No count of patients, admissions, notes or charts from 1 to 10 was added.
