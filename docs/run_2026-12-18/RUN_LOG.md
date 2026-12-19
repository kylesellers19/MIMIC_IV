# Run log — run_2026-12-18 (unattended run)

What was done and why, one phase at a time. The instructions are Kyle's prompt of 2026-12-18 (eight phases, documents only). Nothing was committed or pushed. Where an instruction could be read two ways, the reading taken is stated under "Readings".

## 2026-12-18 · Phase 0 — position and readings

- **Position.** Branch `spark-pipeline` at `b12c57d`, the same commit as `run/2026-09-19` and as the remote branch. No branch was switched. Untracked before this run: `docs/adjudication/criteria_revision_proposal.md`, `docs/run_2026-11-29/`, `scripts/llm_timing_test.py`.
- **Frozen files.** `data/processed/aim1a_sample.parquet`, `scripts/note_phenotype.py` and `sql/masld_coded.sql` were hashed before any work. Each equals the hash recorded in `docs/run_2026-11-10/results/frozen_hashes_end.json`. They are hashed again in Phase 8.
- **Readings.**
  1. *"Do not read any GOLD_HOLDOUT file."* Taken to mean the sealed files the two lock records name: everything under `data/processed/llm_review/gold_v4/` and the locked prediction files. None was opened or hashed. The sample master key and the population frame are design files that hold stratum, weight and rule flags. Phase 1 cannot be computed without them, and September's script read the same two files. They were read; no note text and no model output was.
  2. *Commands on real data.* The standing arrangement is that Kyle runs them. This prompt names two computations (the Phase 1 recomputation and the Phase 7 dry run). The prompt was taken as the instruction to run those two and no other.
  3. *"Write documents only."* The Phase 1 computation needs a script. It is kept in `docs/run_2026-12-18/scripts/`, with its results file in `docs/run_2026-12-18/results/`. Nothing was added to or changed in `scripts/`, `sql/` or `data/`.
  4. *Withheld values.* Earlier runs put exact small counts in an untracked folder under `data/`. This run may not write there, so withheld values were computed in memory and stored nowhere. They can be reproduced by rerunning the script.
- **Subagents.** Three read-only audits ran in the background (Phase 2 inventory, Phase 4 audit, Phase 6 checklist reconciliation). Each was told to read only `docs/`, `scripts/`, `tests/` and `README.md`, to write one or two named files in this folder, and to make no recommendation. Their findings were spot-checked against the files before use; the checks are noted under each phase.

## 2026-12-18 · Phase 1 — D-01 (ICD-9 571.9)

- **Reading taken for item 1.** The recovery and corroboration shares are census quantities of the code × note cross-tabulation. They are reported both ways for the four definitional variants over the whole population, with the subject-cluster bootstrap of `scripts/run1110_common.py` (500 replicates, seed 20260919). The domain treatment applies to the 400 charts: design weights kept, cells reclassified. Sample-based estimates of the same shares are given where the small-count rule allows, and the effect on the adjudicated estimates is bounded from public numbers.
- **Computed.** `docs/run_2026-12-18/scripts/phase1_domain_estimate.py` → `results/phase1_domain_5719.json`. Run twice more after two reporting fixes (an interval that depended on a count below 11 was withheld; two result keys were renamed). No estimate changed between runs.
- **Checks inside the script.** The stored stratum and weight of all 400 charts equal definition (b) with the current code set. The weights sum to 373,992. The population interval for the recovery share under (b) matches the one already published in `docs/manuscript_results_skeleton.md:646`.
- **Item 2.** None of the rows withheld for definitions (a), (c) and (d) clears the rule. All three stay suppressed. The document gives the range that public numbers imply instead.
- **Item 3.** Stated in section 6 of the v2 page: the domain approach removes the need for the weights and the sample, and reduces it to one item for the manuscript (which code set is named primary, and when that is dated). The estimator code is named as the part that cannot yet compute a domain estimate.
- **Written.** `docs/sensitivity_5719_v2.md` (by `scripts/phase1_render.py` in this folder; the September page is untouched) and `docs/run_2026-12-18/D-01_decision_memo.md` (keep, drop, and decide-later, with no preferred answer).
- **Finding.** September's page lets its own suppressed count be recovered by subtraction. Logged as F-01 in `BLOCKERS.md`. The page was not edited.

## 2026-12-18 · Phase 3 — amendment (r) decision sheet

- **Written.** `docs/run_2026-12-18/amendment_r_decision_sheet.md`: decisions 2–5 of the draft, one table each, no preferred answer. No computation, no implementation of S24, no fine-tuning. The draft itself was not edited.
- **Wall-clock refresh.** The pilot left no file in the repository. The sheet uses the figures in the draft's compute section and in the session note of 2026-11-29, and says so. The draft's Longformer figures counted training only; with validation, out-of-fold and TEST prediction added, option (iii) comes to about 10.5 days against the draft's 9, and the full design to about 14 and 28 days.
- **Reading taken.** "Refresh from the pilot numbers actually recorded" was taken as arithmetic on the recorded throughput. No timing was rerun, because that would need the GPU and the models.
- **Noted.** Prompt 2 is not a repository file, so the list of departures (decision 5) is the draft's own and could not be checked against Prompt 2's wording. Free disk is now 101 GB against the draft's "under 40 GB".

## 2026-12-18 · Phase 4 — Aim 1b pre-specification audit (read-only)

- **Written.** `docs/run_2026-12-18/phase4_aim1b_prespec_audit.md`, by a read-only subagent. No refit, no script run, no file under `data/` or `models/` opened.
- **Findings in one line each.**
  1. Charlson: verified in the code for every structured model of record (`charlson_noliver`, or no Charlson variable in FS-AVAIL). The leakage path is documented in the plan, the validation page, the structured-arm page and the methods. It is absent from the results skeleton and from the fusion pages.
  2. Imbalance variants: all three are tabulated for the fitted structured, TF-IDF and augmented models. Exceptions are listed, including embedding heads with no weighted variant and two learners not fitted on FS-AVAIL while two documents say every learner and feature set.
  3. Average precision: the mid-run disclosure exists in one place, `docs/manuscript_methods_draft.md:242`, and is quoted in the audit. It is absent from the other places a reader would look.
  4. Metrics: not verified. The plan has no metric list for the main Aim 1b arms, so most reported metrics are not pre-specified there. Both lists are in the audit.
- **Spot-checks made before use.** The disclosure sentence at methods `:242`; plan `:58`; the fit grid at `scripts/run0919_aim1b_structured.py:115`; `charlson_noliver` and `n_diagnoses` in `scripts/run0919_features.py:83-85`; the fixed TF-IDF Layer-0 column at `scripts/run0919_fusion_lock.py:40`; the three plan lines that mention AUPRC. All agree with the audit.
- **Not checkable.** The stored feature and prediction files were off limits, so the audit rests on scripts, aggregate results files and tests.
- **Open items.** Twenty-four, listed at the end of the audit with no suggested resolution. They are carried into the final report's table.

## 2026-12-18 · Phase 6 — references, literature and scope

- **Item 1.** `docs/run_2026-12-18/phase6_references_literature_scope.md` §1: for R12, R16 and R22, the claim each supports and the three options. R22 supports no sentence; it is in a reference list only.
- **Item 2.** Four entries, R24–R27, appended to `docs/references/registry.yaml` with `status: unverified` and a verification route each. Every value is copied from the prompt. No title, DOI or PMID is recorded. The verifier was not run. The file still parses (27 entries). R24 is flagged as the closest comparator.
- **Item 3.** Both forms of the MIMIC-IV-ED sentence are in §3 of the same page, with what each requires. No code reads an ED table; the module is named once, at `docs/reference_standard.md:5`.
- **Item 4.** `docs/run_2026-12-18/phase6_tripod_reconciliation.md`, by a read-only subagent: 51 item rows checked, 26 current, 25 stale (8 contradicted, 17 incomplete), 20 conditional on the draft amendment (r), with line numbers. The checklist was not edited.
- **Spot-checks made before use.** Checklist lines 33, 53, 65 and 71 were read against the audit and say what it reports.
- **Network.** None for items 1–3. The page for MIMIC-IV-Note was opened later for Phase 7 and showed the provider's own citation and DOI for R12; that is noted in the memo and nothing was written into the registry from it.

## 2026-12-18 · Phase 7 — reviewer machinery

- **Dry run.** `scripts/make_reviewer_packets.py --dryrun`: 420 of 420 packets, no exceptions, every count identical to September's. Result kept as `results/packet_dryrun_2026-12-18.json`.
- **Reading taken.** The dry run by design writes packets to a temporary folder under `data/` and deletes it. The instruction to re-run it was taken to cover that; the folder is gone and nothing else under `data/` changed. The script also overwrites September's tracked results file. That file was copied aside and put back, and `git status` shows it unchanged.
- **Versions.** Criteria are still Draft 1, unsigned. The generator does not use the sentence extractor and carries no version stamp.
- **N-08.** Empty fields under the four headings named in the prompt, with no content. The one-pager itself was not edited.
- **Credentialing.** Three public PhysioNet pages were opened read-only and are the source (the two project pages and the training-course instructions); a fourth, the general "about" page, says nothing on the question, and a fifth address returned "not found". The three state what a reviewer must hold. They state no processing time, and the application page is behind a sign-in, so no lead time in days could be given. Logged as B-01 in `BLOCKERS.md`.
- **Criteria split.** `docs/run_2026-12-18/phase7_reviewer_machinery.md` §4 separates what waits on a clinician from what waits on Kyle. The split of the revision proposal's items repeats that document's own labels.

## 2026-12-18 · Phase 5 — Aim 1a results draft

- **Written.** `docs/run_2026-12-18/aim1a_results_draft.md`, by `scripts/phase5_render.py` in this folder, from tracked results files and Phase 1's results file. No data file was opened.
- **D-01.** Every number that depends on it and exists both ways is written with both values. Six groups of numbers exist under the current code set only; they are listed in section 9 of the draft and not computed here, because this run computed only what Phase 1 names.
- **Adjudication.** Twelve sentence shells are flagged as not writable until adjudication exists, each with whether it will also need both D-01 values.
- **Reading taken.** "The estimator output": the estimator has never run on real adjudication, so the only estimator-related output is the design-stage forecast. The draft uses that and says it is simulated.
- **Phase 1 dependence.** Phase 1 completed, so the draft uses its tables. The fallback to current-definition numbers was not needed.

## 2026-12-18 · Phase 2 — registration (N-07, D-04, D-05)

- **Written.** `docs/run_2026-12-18/phase2_inventory.md` (item 1, by a read-only subagent: every computed block with its date, its first commit, the plan text that specified it and the order of the two; what has not been computed; the lock records) and `docs/run_2026-12-18/phase2_registration.md` (items 2–4, with a short form of the inventory). Nothing was pushed, no tag was created or moved, and neither the methods draft nor the reference standard was edited.
- **Item 2.** `git ls-remote --tags origin` shows one tag, `llm-gold-lock-v1`. The two rule tags, `note-phenotype-v1.0.0` and `note-phenotype-v1.1.0`, are on this machine only, as on 10 November. Their commits are on the remote branch. Five places say "git-tagged" without that qualification; they are listed.
- **Added beyond the four items, because the options depend on it.** A table of when each plan commit and each lock first reached the remote, from this machine's record of its own pushes. The pre-specification, amendments (h)–(j) and amendment (q) each arrived in the same push as the results they are described as preceding; amendments (k)–(o) and (p) arrived first; both locks have been on the remote since September and October with nothing adjudicated. GitHub's own record was not consulted.
- **History rewrite of 27 November.** The three commits of that morning were rewritten before the push, with dates kept. The inventory found it in the reflog; the trees were compared here. The plan file and every file under `docs/` are identical before and after; the differences are in `masld_spark/`, one invented fixture and comment lines in two scripts. No repository document mentions the rewrite.
- **Item 3.** Three texts (register now; git history only; register the unrun part), each with the hashes and tag names it would cite, written out in full once, and each with its disclosure paragraph. No registry is named. The third cannot be filed as written until the criteria are signed off and D-01 is settled; the file says so.
- **Item 4.** Line-by-line tables for both documents under each option, and what remains of D-05 (six items). One line is stale under every option: methods `:5`, last sentence, still says the "pre-registered" wording is uncorrected.
- **Reading taken.** "Exact lock hashes" were copied from the tracked lock records (`docs/llm_gold_lock.md`, `docs/aim1b_locked_predictions.md`, the two results JSONs). No locked file was read or hashed.
- **Spot-checks made before use.** The inventory's tag table, its account of the rewrite (blob of the plan at `24977a8` and `b21098b`; `git diff --stat` between the first and present commits), and its "nothing adjudicated" evidence were checked against git and the files and agree. `data/processed/adjudication/` was listed by name and date only: two forms and the assignment file, all dated 2026-09-19.
- **Second subagent file.** `docs/run_2026-12-18/phase2_candidate_lines.md` (every timing sentence in the two documents, quoted, with whether it is true today) arrived after section 4 had been built from a direct search of the two documents. The two were compared. Every line in section 4 is in the file. The file marks further lines as not or partly true that do not depend on the registration choice; they were added as section 4.2a, and two of them (methods `:116`, reference standard `:128`) were re-checked against the files.

## 2026-12-18 · Phase 8 — final report

- **Written.** `docs/run_2026-12-18/FINAL_REPORT.md`: what each phase produced, one table of 29 open decisions with what each blocks and where its memo is, the three `BLOCKERS.md` entries in a line each, an order of work for the next prompt, and the list of everything written or changed.
- **Frozen files re-hashed.** `data/processed/aim1a_sample.parquet`, `data/processed/aim1a_frame.parquet`, `scripts/note_phenotype.py`, `sql/masld_coded.sql` and `docs/analysis_plan_prespecified.md` have the same SHA-256 as at the start of the run. `docs/note_phenotype_spec.md` and `data/processed/splits_v1.parquet` equal the values recorded at the end of the November run.
- **Working tree at the end.** Head `b12c57d`, branch `spark-pipeline`, nothing staged. `git status` shows one modified tracked file (`docs/references/registry.yaml`, 76 lines added) and, new from this run, `docs/run_2026-12-18/` and `docs/sensitivity_5719_v2.md`. The three paths that were untracked before the run are as they were.
- **Reading taken for "what the next prompt should do first".** Written as an order of work and the dependencies between the open decisions. It names no answer to any of them.
- **Push gate.** Not run. It inspects staged and committed content and reads note-derived text in memory; this run staged nothing and ran only the two computations the prompt names.
- **Nothing was committed or pushed.**
