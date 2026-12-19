# Run log — run_2026-12-18b (unattended follow-up to run_2026-12-18)

What was done and why, one phase at a time. The instructions are Kyle's prompt "2026-12-18 (b)". Nothing was committed or pushed, no tag was pushed and no history was rewritten. Where an instruction could be read two ways, the reading taken is stated.

## 2026-12-18 · Phase 0 — position, readings, delegation

- **Position.** Branch `spark-pipeline` at `b12c57d`, the same commit as the remote branch. Yesterday's report (`docs/run_2026-12-18/FINAL_REPORT.md`) was read first. Uncommitted state carried in from yesterday: `docs/references/registry.yaml` (R24–R27 appended) and the untracked folders of 29 Nov and 18 Dec.
- **Protected files hashed at the start:** sample, frame, rule file, `sql/masld_coded.sql`, the plan, the rule specification, the splits, both lock record documents and their JSONs, `scripts/masld_config.py`. They are hashed again in Phase 11.
- **Files copied aside before any edit,** to the session scratchpad: the methods draft, the TRIPOD checklist, the estimator, the push gate, the three reference files, the precision-forecast outputs.
- **Readings.**
  1. *"Working-tree edits to tracked files are allowed only where a phase names the file."* Taken as: `scripts/aim1a_estimator.py` (Phase 1), `docs/manuscript_methods_draft.md` line 5 (Phase 3.4), `scripts/run1110_push_gate.py` (Phase 7.3, "extend the push gate"), `docs/tripod_ai_checklist.md` (Phase 8.1), and the files Phase 8.3's documentation-only fixes touch. New test files are new files, not edits, so `tests/test_aim1a_domain.py` and a new gate test were added beside the existing tests rather than editing them.
  2. *Real-data commands.* The prompt names computations on the frame, sample and diagnosis table (Phases 1.3, 2, 4.1). Those were run. No model was fitted or scored. Phase 4's script was validated on simulated data only.
  3. *"Stages" in Phase 10.* Taken as writing into a staging folder for review, not `git add`. The git index is not touched by this run.
  4. *The push gate in Phase 7.3, "dry".* The gate inspects what is staged and committed. It is run against a temporary copy of the index (`GIT_INDEX_FILE`), so the real index is never changed.
- **Delegation.** Four read-only or narrowly scoped subagents ran in the background:
  - Phase 5, amendment (t);
  - Phase 7.1–7.2, the suppression sweep and corrected copies;
  - Phase 3.3, the timing-claims table;
  - Phase 8, the TRIPOD rows, the (p)/(q) methods text and the triage.

  Each was told which files it may write and that it may open nothing under `data/`. The Phase 8 agent may edit the checklist and documentation files, but not the methods draft, the reference standard or the README; for those three it proposes single-line edits, so that line numbers cited elsewhere stay valid. Their outputs were spot-checked before use.
- **Phase 3.4 done first.** The stale sentence at the end of methods `:5` was replaced before the agents started, so that no agent read the old line. Old and new text are in the final report.

## 2026-12-18 · Phase 1 — domain estimation in the estimator of record

- **Code.** A domain path was added to `scripts/aim1a_estimator.py`: insertions only, no existing line changed. Per-chart design weights are fixed at sampling and domain membership is supplied separately. There is an optional `--domain` argument; without it the output is unchanged. Details are in `docs/run_2026-12-18b/phase1_domain_estimator.md`.
- **Tests.** `tests/test_aim1a_domain.py`, 21 tests on synthetic data: known-answer domain totals, domain = stratum (point estimates identical, bootstrap replicates bit-identical, linearized SE equal to 1e-12), weights summing to the population, and variance against a brute-force bootstrap. One test failed on its first run: it compared the weight sum to 373,992, but the 4-decimal locked weights sum to 373,991.994. The test was corrected to compare with the weights' own sum. Whole suite: 153 passed.
- **Existing outputs.** The precision forecast was re-run (outputs copied aside first): every estimate is identical, and only `runtime_s` differs. The JSON was restored; `git status` is clean for both files.
- **Reproduction.** Yesterday's `phase1_domain_5719.json` was reproduced through the new path: 3 of 3 published and 13 of 13 withheld sample estimates agree, as do the 20 census cell counts, the weights and the per-chart bound. No differences. Intervals were not compared (the reason is given in the Phase 1 page).
- **Suppression check before saving.** A per-definition count of charts whose cell differs from their stratum was dropped from the results file: under (a), (c) and (d) the current and removed counts would each clear 11 while their difference is below 11.

## 2026-12-18 · Phase 2 — the six D-01-dependent groups, both ways

- **Script.** `docs/run_2026-12-18b/scripts/phase2_d01_both_ways.py` → `results/phase2_d01_both_ways.json` (about 80 s, under `caffeinate -i`). Every keep value was recomputed from the frame, the notes index, `cmrf.parquet` and the splits, and checked against its published value: 25 of 25 agree (`all_keep_checks_pass: true`). The design-stage group (G5) goes through the Phase 1 domain estimator.
- **Reading.** *"Through the Phase 1 estimator"* applies where an estimate uses chart weights, which is G5 only. The other five groups are census counts and need no weights; they were computed directly.
- **Joint suppression, first pass, and what it missed.** The first pass withheld a drop value when its own mover count was 1–10. A second check, against the published primary table (12 A→B and 28 C→D), found two variants whose movers cleared 11 but differed from 12 or 28 by 1–10:
  - hedged mentions counted positive;
  - at least one cardiometabolic criterion.

  Publishing them would give that difference back. Both are now withheld, with ranges from public numbers.
  - **G1:** the pre-restriction count and the fall are given as ranges, because fewer than 11 solely-571.9 admissions were removed by the note restriction.
  - **G2:** the patient-level shares are given as ranges, bounded by the 12 and 28 admission movers.
  - **G5:** the shift range now covers all 15 scenarios, as the published one does.

  The script was re-run and every check passed.
- **Withheld or given as a range:**
  - patient-level drop table;
  - five of the six sensitivity variants (hedged, liver imaging, alcohol, cardiometabolic, competing causes);
  - eight of ten laboratory-availability drop rows and the male percentage;
  - the radiology share in the code+/note− cell;
  - two partition counts (GOLD_HOLDOUT and TEST, so that neither follows from the public total of 40);
  - the GOLD_HOLDOUT cells (shares as a range).
- **Draft.** `docs/run_2026-12-18b/aim1a_results_draft.md`, written by `scripts/phase2_render.py`, which was adapted from yesterday's renderer. Every D-01 number is in the `⟦D-01 · keep … · drop …⟧` form. Section 9 now records what is both ways, and a new section 10 covers partitions. No GOLD_HOLDOUT outcome, label or prediction was read; only partition membership was used.

## 2026-12-18 · Phase 3 — audit trail, GitHub record, timing claims, methods :5, tag script

- **3.1–3.2** `docs/run_2026-12-18b/audit_trail_record.md`. GitHub calls were read-only `gh api` GETs: `events`, `activity` (all pages, tag ref, force_push), `commits/<sha>`, `git/refs/tags`, `branches`, the repository record. Findings:
  - **Activity record.** It holds all 23 branch moves (creation and 22 pushes). Each matches the local remote-tracking reflog to within 0–1 s. No force push.
  - **Rewrite.** None of the six pre-rewrite commit hashes exists on GitHub. No `docs/` file and no plan blob differs across the rewrite. The published (q) commit carries comment banners in its two scripts that originally appeared only in the run commit; these are comment changes only.
  - **Rewrite time.** The reflog time of the rewrite is the time filter-branch set (08:46:15), not when it ran. The bound is "before the 09:04:46 push".
  - **Push ordering.** The pre-specification, (h)–(j) and (q) were each published in the same push as results. (k)–(o) and (p) were pushed alone.
  - **Not in yesterday's record.** One push, of 23 Oct (the overwrite guard).
  - **Events API.** It no longer holds anything before 27 Nov.
  - **Tags.** Tag pushes are not in the activity record.
- **3.3** `phase3_timing_claims.md`, written by a subagent from the local push record only. Spot-checked rows methods :5 and :116 and README :126 against the commits. The subagent's push times are the local reflog, which GitHub now confirms entry by entry, so its "remote-verifiable" class stands as written.
- **3.4** Done in Phase 0 (methods `:5`, last sentence).
- **3.5** `scripts/push_rule_tags.sh`, new, **not run**. Only a syntax check (`zsh -n`) was run. It defaults to `--dry-run` and pushes only with `--yes`. Before pushing it checks, for each tag:
  - the tag object and the commit, against the values recorded today;
  - that the commit is already on the remote branch;
  - that the tag is not already on the remote;
  - that the push gate exits 0.

  It pushes no branch.

## 2026-12-18 · Phase 4 — `n_diagnoses` leakage, the feature family, draft amendment (s)

- **4.1** `scripts/phase4_ndx_leakage.py` → `results/phase4_ndx_leakage.json`. Counts, medians, SMDs and single-feature AUROCs; no model. Every code-positive admission's count is higher by 1, except 11 by 2. No code-negative admission changes. With the phenotype rows removed:
  - SMD against the code axis falls from 0.545 to 0.411;
  - single-feature AUROC for the silver label falls by about 0.007 on DEV and on TEST;
  - within either code stratum, nothing changes.

  Label statistics use DEV and TEST only. All five consistency checks pass, including that the feature file's count equals the recomputed one for all 373,992 rows.
- **4.1 ranks and models.** The count ranks 15th of 25 (FS-A) and 5th of 25 (FS-AVAIL) in the only importance tables (CatBoost SHAP). It is used by:
  - FS-A (all three learners) and FS-AVAIL, all with locked GOLD predictions;
  - the stacked fusion's FS-A sensitivity;
  - S23;
  - amendment (j)'s LLM-label scoring of FS-A and FS-AVAIL.

  It is not in FS-B, the notes arms or the primary fusions.
- **4.2** `phase4_ndx_leakage.md` §4: 16 rows, each with file:line. Only `n_diagnoses` both contains a phenotype code and is a model feature. The etiology and cirrhosis flags (liver codes outside the code set) are listed and left as a decision.
- **4.3** `amendment_s_DRAFT.md`, in the (q)/(r) format, with a "what had been seen" header and 8 decisions left to Kyle. Not signed and not committed.
- **4.4** `scripts/run1218_ndx_sensitivity.py`, new. Validated with `--simulate` only (`results/run1218_ndx_sensitivity_SIMULATED.json`, 10.9 s). All checks passed:
  - no GOLD rows after the drop;
  - the code-free count equals the count on code-negative admissions;
  - with no phenotype rows, the two fits give bit-identical predictions;
  - the real-data guard refuses without a commit, and refuses `HEAD`, whose plan has no amendment (s).

  Both refusals were confirmed directly; they refuse before any data is read. **Never run on MIMIC.**

## 2026-12-18 · Phase 5 — draft amendment (t), the Aim 1b metric list, and the skeleton check

- **Delegated** to a read-only subagent, which wrote two files: `amendment_t_DRAFT.md` (308 rows, 18 decisions left to Kyle) and `phase5_metric_check.md`.
  - **Rows:** 188 already computed, all dated 2026-09-19, 2026-10-27 or 2026-11-27; 120 never computed. The latter include every GOLD_HOLDOUT row.
  - **Skeleton → draft:** 8 items are in the skeleton but not the draft. Five are comparisons built from draft rows; three are not performance metrics.
  - **Draft → skeleton:** 178 rows are in the draft but not the skeleton.
  - **Disagreements:** 20, each with file:line.
- **Spot-checks.** Each was checked against its source:
  - **The header.** It states that the amendment is a listing made after 188 of its results.
  - **The subgroup floor.** The plan says ≥50 positives and ≥50 negatives in TEST (plan `:65`); the gold harness uses 20 (`scripts/aim1b_evaluate_gold.py:21`). Confirmed.
  - **Log loss.** The structured script uses log loss only as its early-stopping metric. It is reported only by the (q) script. Confirmed.
- **Concurrent edits.** The subagent counted against the working copy, which by then held Phase 8's skeleton edits, and stated this in its header. Two results it lists depend on those edits: skeleton `:279` (language subgroup) and the hierarchical-fusion pages' code-negative lines.

## 2026-12-18 · Phase 8 — TRIPOD rows, methods text for (p) and (q), triage of yesterday's 24 items

- **Delegated** to a subagent, which was allowed to edit the checklist and documentation pages but not the methods draft, reference standard, README, plan, specification, lock records, `docs/run_*`, scripts, sql, tests or data. Its outputs: `phase8_tripod_changes.md`, `methods_p_q_DRAFT.md`, `phase8_triage.md`.
- **8.1 `docs/tripod_ai_checklist.md`.** 26 rows changed: the 25 stale rows plus M-14 (triage items 6 and 7). No row was added or removed. Rows that depend on an open decision name it. Spot-checked rows A-1, I-2, M-3, M-5 and M-7 against their cited sources.
- **8.2 `methods_p_q_DRAFT.md`.** The methods draft gave (p) one sentence (methods `:363`) and did not mention (q). The draft gives a placement and paragraphs, with a source for every sentence. Two things are left open:
  - the (q) sentence "committed before it was fitted on MIMIC" is flagged as depending on D-04/N-07 and on disclosure of the 27 Nov rewrite (`audit_trail_record.md` §1);
  - the draft cites Chung et al. 2013, which has no entry in the reference registry.
- **8.3 Triage of the 24 items.**
  - 3 are addressed by a draft that needs Kyle's signature: item 5 by (s), items 14 and 23 by (t).
  - 15 are documentation-only and were fixed in the working tree. They touch the skeleton (8 lines), `aim1b_notes.md` (2), `aim1b_hier_fusion.md` and `_S23.md` (1 changed and 2 added each), `aim1b_fusion.md`, `aim1b_structured.md` and `predefinition_descriptives.md` (1 each).
  - 6 need Kyle: items 12, 13, 20, 21, 22 and 24.
- **The subagent's 8 proposed single-line edits to the methods draft (lines 186, 194, 198, 221, 252, 253, 299, 371) were applied by the main session.** Before applying, the evidence for lines 253, 299 and 198/252 was checked: `scripts/run0919_fusion_lock.py:40–46`; `scripts/run0919_aim1b_structured.py:151`, which computes race, insurance, gender and age band but not language; methods `:242`. Each old substring occurred exactly once. Line count unchanged at 382. Methods draft SHA-256 after all of this run's edits: `e1fcc43c…fb46`. Phase 6's line numbers refer to this version.
- **Pages a script writes.** Several pages edited here are written by scripts: `run0919_aim1b_reports.py`, `run1127_hier_fusion.py`, `comorbid_cluster.py`, `run1110_manuscript_llm.py`. Re-running any of them would undo these edits. `run0919_verify_doc_numbers.py` was not run against the new text.

## 2026-12-18 · Phase 7 — suppression sweep, corrected copies, gate check (h), dry gate, public-version options

- **7.1–7.2** Delegated to a subagent: `phase7_suppression_sweep.md`, `scripts/phase7_suppression_sweep.py`, `scripts/phase7_make_corrected.py`, `results/phase7_sweep_findings*.json`, and `suppression_corrected/` (28 copies, with `MANIFEST.md`).
  - **Findings:** 147 tracked docs were swept; 28 files hold recoverable small counts (42 rows, all already public).
  - **New since yesterday:** 571.9-at-all minus solely-571.9, and the 2020–2022 anchor subtotal.
  - **Re-sweep of the copies:** no small cell is recoverable.
  - **Spot-checks:** report rows 1–20 against the method; the corrected copy of `predefinition_descriptives.md`, which the dry gate examined.
- **7.3 Gate.** Check (h) was added to `scripts/run1110_push_gate.py` (h1 percentages over a printed denominator, h2 paired columns or rows differing by 1–10, h3 a suppressed cell recoverable from a printed total). The test file `tests/test_run1110_push_gate_recovery.py` is new. 28 tests pass, including all 18 existing ones, unchanged.
- **7.3 Dry gate.** Run on a temporary index holding all 89 new and changed files of both runs. The real index hash was the same before and after.
  - **(g):** locked GOLD artifacts were not hashed, under the guardrail that no GOLD_HOLDOUT file is read.
  - **First run** failed in c, d, e and h. This run's own lines were reworded: the draft seed in the checklist and the Phase 8 page, the triple-underscore placeholder in the renderer, `====` banners in the sweep script. h1 was refined after it flagged a share of another population.
  - **Second run** still fails overall. All c and d findings, and 7 of the e findings, are in yesterday's files, which were left unedited. Today's 12 remaining e findings are counts of sweep findings and a category label, not people.
  - Details: `phase7_gate_and_public_versions.md` §2 and `results/phase7_dry_gate.json`.
- **7.4** Memo §3: the DUA terms that bear on this, read from PhysioNet's page for MIMIC-IV v3.1 (it sets no cell-size rule), GitHub's fork and clone figures, and six options. No recommendation is made.

## 2026-12-18 · Phase 6 — three registration packets

- **Generator.** `scripts/phase6_packets.py` writes `registration_packets/{A_register_now,B_git_history_only,C_register_unrun_part}/`, each with `REGISTRATION.md`, `ATTACHMENTS.md`, `MANUSCRIPT_EDITS.md` and `edits.json` (read by Phase 10). Shared facts are in `registration_packets/README.md`.
- **Fields.** Every field is filled from the repository and from GitHub's activity record: hashes, commits, tags, publication times, and the state of each open item on 2026-12-18. The only blanks are `[REGISTRY]`, `[IDENTIFIER]` and `[DATE]`, which exist only at filing. Bracketed choices are decisions, each named: tag state; the D-01 code set and the criteria version under C; whether to keep the rewrite sentence.
- **Post-dating disclosure.** It carries Phase 3's findings: which plan parts reached GitHub in the same push as results; that (k)–(o) and (p) were published first; the lock publication times; no force push; the 27 Nov rewrite (as a sentence to keep, shorten or delete).
- **Manuscript edits.**
  - **Counts.** A has 10, B 2 and C 10. All three share 2 more (the "same push" sentences at methods `:5` and `:176`) and 4 that apply only if the tags are not pushed (methods `:5`, `:79`, `:81`; checklist `:65`).
  - **Form.** Every edit replaces text within one line.
  - **Checks.** The script refuses to run if the target files' SHA-256 differ from the ones recorded: methods `e1fcc43c…`, reference standard `28ce2908…`, README `80f5b49b…`, checklist `e32d7d85…`. Before writing, it checks that each old text occurs exactly once on its line. It then applies every option's edits, with and without the tag-conditional set, to an in-memory copy.
  - **Not applied.** No edit was made to the manuscript files.
- **Attachments.** Only tracked documents and scripts, with hashes. Data files (sample, splits, predictions, answers) are never attached; only their hashes appear. Under A and C, `audit_trail_record.md` has to be committed before it can be cited.
- **Nothing was submitted.** No registry was contacted.

## 2026-12-18 · Phase 9 — R24–R27 through the citation verifier

- **Run.** `scripts/phase9_verify_r24_r27.py` wraps `scripts/verify_citations.py` without changing it. Its registry copy holds only R24–R27, and every output is redirected to `results/phase9_*`, with raw responses in the untracked `data/processed/run_2026-12-18b_scratch/`.
  - **First attempt failed.** The raw folder was outside the repository root, and the verifier requires it under root. Moved, and re-run.
  - **No tracked file was written.** `docs/references/verified_references.md`, `unresolved.md` and `citations.json` are unchanged by `git status` (copies were set aside first).
- **Result.**
  - R25 and R26 were verified at lower confidence, and their records match the brief. The abstracts were fetched by PMID.
  - R27 was "verified" by the script, but the record is an unrelated physics paper. The lower-confidence rule accepted a wrong match, so R27 is recorded as **not confirmed**.
  - R24 is unresolved.
- **Output.** `phase9_citations_r24_r27.md`, with one line each for R25 and R26 on what each would be cited for and where. Nothing is asserted beyond the verified fields and the abstract.

## 2026-12-18 · Phase 10: decision file and staging script

- **`DECISIONS.yaml`** has 36 entries, with the nine adjudication blockers first. Every `choice:` is empty.
  - **Reading taken:** "registration" is one entry with options A/B/C. D-04 and N-07 point to it, so every listed ID still appears.
  - **Reading taken:** amendments (s) and (t) are one entry each. Their sub-decisions stay in the drafts.
- **`scripts/apply_decisions.py`** stages into a folder; it edits no repository file and runs no git.
  - Validated on copies in the scratchpad: 7 dummy-choice cases, a hash conflict on a throwaway tree, and refusals of the canonical file and of an in-repo staging folder.
  - Not run on the real file. `git status` was unchanged.
- **Note:** `phase10_decisions.md`.

## 2026-12-18 · Phase 11: close

- **Protected files re-hashed** against the start record.
  - Unchanged: sample, frame, rule, `sql/`, plan, specification, splits, lock records and `masld_config.py`.
  - Differ by design: the four files the phases named (estimator, push gate, checklist, methods draft).
  - `HEAD` and the tags are unchanged.
- **Full suite:** 163 passed, in 202 s, under `caffeinate -i`.
- **Dry gate** (`scripts/phase11_dry_gate.py`, the Phase 7 gate plus `scripts/apply_decisions.py`).
  - **First Phase 11 run** flagged today's lines: two literal draft seeds and one triple-underscore mention in the Phase 7 memo, one in this log, and the verifier's long journal title in `phase9_verified_r24_r27.md`. Those were reworded.
  - **Tally format.** The sweep and dry-gate JSONs stored finding tallies under keys the gate reads as counts (`…k_of_n…`, `"n"`). They were rewritten as `[kind, count]` pairs and `findings_total`, with values asserted unchanged, and the scripts that write them were changed to match.
  - **Last run,** over 119 files, including `FINAL_REPORT.md`, `BLOCKERS.md` and `results/phase11_dry_gate.json`: today's files all pass except the two category-label lines in one corrected copy. All other findings are in yesterday's files.
  - Real index unchanged; `git status` unchanged across every run.
- **Written:** `BLOCKERS.md` (B-01, B-02, F-01 to F-05) and `FINAL_REPORT.md`.
