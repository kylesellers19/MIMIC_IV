# Run log, 2026-12-18 (c): follow-up to run_2026-12-18b

Unattended. Read first: `docs/run_2026-12-18b/FINAL_REPORT.md` and `BLOCKERS.md`.

## Phase 1: preflight

- **Matches the (b) end state.**
  - `HEAD` is `b12c57d`, equal to `origin/run/2026-09-19`.
  - The tags are `llm-gold-lock-v1`, `note-phenotype-v1.0.0` and `note-phenotype-v1.1.0`.
  - Every frozen file hashes as at the start of (b), and the four named files hash as at the end of (b):
    - methods `e1fcc43c…`
    - checklist `e32d7d85…`
    - estimator `744f12ba…`
  - The working tree is the same 12 modified tracked files and the same untracked set.
  - Full suite: **163 passed** (207 s, under `caffeinate -i`), as at the end of (b).
- **Nothing differs.** All phases go ahead.
- **`DECISIONS.yaml`.** All 36 `choice:` fields are empty (SHA-256 `a9a1510b…`). So **Phase 5 applies nothing**: every decision is skipped and listed. Phase 6 covers all of them.
- **Reading taken: "the work of all three runs" in Phase 8.** These are left out, because they belong to none of the three runs (run (b) did not create them either):
  - `docs/run_2026-11-29/` (the untracked draft of amendment (r), held back by Kyle's instruction of 2026-12-02);
  - `scripts/llm_timing_test.py`;
  - `docs/adjudication/criteria_revision_proposal.md` (held back under N-09).
- **Reading taken: GOLD files and hashing.** Guardrail 3 allows computing a SHA-256 of a GOLD file. The gate's (g) now does that; nothing else opens those files.

## Phase 2: making the gate pass

- **2.1** Check (g) now also compares each of the 24 locked artifacts with its own lock record, by hash only. All 24 match. The gate was copied aside first.
- **2.2** Check (e) treats a column of bin labels as categories. This is a rule, not a file exemption, and it has tests.
- **2.3** 44 lines in 5 files of run 2026-12-18 were fixed at the cause (seed pointer, header naming what is counted, blanks, one rewording).
  - Old and new text are in `results/phase2_line_changes.json`, with the flagged tokens described rather than reproduced. Exact old copies are in the scratchpad.
  - A re-render of the edited draft was identical.
- **2.4** Full gate over 123 files of the three runs: **all checks pass**.
  - The first run flagged this run's own fix script; that was fixed by working by word position.
  - Real index unchanged.
- **Tests:** 38 gate tests pass (28 existing and 10 new).
- **Note:** `phase2_gate.md`.

## Phase 3: the report-writing scripts now produce the corrected text

All four scripts were copied aside first. Each now writes the sentences added by hand in (b) Phase 8, and each was run on a copy and compared with the tracked page.

| script | pages | change | check |
| --- | --- | --- | --- |
| `scripts/run0919_aim1b_reports.py` | `aim1b_structured.md`, `aim1b_notes.md`, `aim1b_fusion.md` | the four corrected sentences as constants; `--out DIR` (default `docs`) | `all --out <tmp>`: all three pages identical |
| `scripts/run1127_hier_fusion.py` | `aim1b_hier_fusion.md`, `_S23.md` | the Charlson sentence and the code-negative paragraph, generated in `write_doc` from the stored JSON (counts through `public_counts`) | `write_doc` from the stored results (no refit): both identical |
| `scripts/comorbid_cluster.py` | `predefinition_descriptives.md` Step 5 | the corrected Charlson heading as `CHARLSON_HEADING`; the code split into `compute()` / `render()` / `main()` (it used to run on import) | real-data run to a scratch fragment (6 s, aggregates only): the 25-line section is identical |
| `scripts/run1110_manuscript_llm.py` | blocks in the methods draft, results skeleton and checklist | the three sentences in its blocks; `CONSTANTS_OUT` redirectable, so a test never writes the tracked results folder | `main()` on copies: all three files identical |

- **Reading taken: the hierarchical-fusion pages.** They said "added 2026-12-18 from the JSON, the script was not rerun". Once the script writes that sentence, the clause would be false. It now reads "added 2026-12-18 from the stored JSON, without refitting", on both pages and in the script. This is the only change to a page in this phase.
- **Dependent script.** `scripts/run0919_charlson_validation.py` execs the crosswalk text out of `comorbid_cluster.py`. The extraction is unchanged, verified against the copy set aside, and a test guards it.
- **Tests:** `tests/test_report_scripts_fixes.py`, 8 tests, all passing (6 s). The real-data test is skipped on a machine without MIMIC. `git status` was unchanged by running them.

## Phase 4: citation verifier

- **4.1 Cause.** The Crossref author route took "one of the top 5 relevance-ranked rows matches surname, year and journal" for uniqueness. R27 had no title or keywords, so nothing else was checked.
  - **Rule now:** first author, year, journal and title must all agree with the registry, for every route, and a field the registry does not state counts as a failure. This is a new function `strict_failures` in `scripts/verify_citations.py`, which was copied aside first.
  - **Tests:** `tests/test_verify_citations_c.py`, 5 passing.
  - **Reading taken.** "A match needs first author, year, journal and title to agree" was applied literally. An entry whose registry text has no title or no journal can no longer be verified. Most entries were registered from short citations, so most become unresolved. The fix is to add titles from the papers themselves; that is listed for Kyle.
- **4.2 Whole registry** (28 entries, 38 s), with outputs redirected to `results/citations/`:
  - 4 verified; 20 status changes;
  - 25 draft lines cite entries that are no longer verified;
  - no citation edited;
  - tracked reference outputs unchanged (`git status`).
- **4.3 Candidate DOIs.** R24 and R27 are added to the registry as `candidate_doi`, not `doi`.
  - Both resolve in PubMed and Crossref, so the medRxiv prefix is no problem.
  - The publisher records agree with the briefs on author and date. With no claimed title to compare, both stay candidates.
- **4.4 Chung 2013.** Added as R28 from the plan's citation (surname and year). Unresolved; its candidates are listed.
- **Tracked edit:** `docs/references/registry.yaml` (two candidate fields and one entry). Network: only citation strings went to NCBI and Crossref.
- **Note:** `phase4_citations.md`.

## Phase 5: apply the decisions Kyle filled in

- **`DECISIONS.yaml` re-read:** unchanged, with all 36 choices empty. Nothing was applied, staged or started:
  - no amendment;
  - no refit;
  - no S24 code;
  - no registration preparation;
  - no tag authorisation.
- All 36 are listed as skipped in `phase5_decisions_applied.md`. No choice was filled in or inferred.

## Phase 6: plain-language sheet

- **`DECISIONS_QUICK.md`:** all 36 open decisions in 34 numbered items (D-04 and N-07 are folded into Registration, as in the YAML), the nine adjudication blockers first.
  - Each item has one question sentence, one line per option, and what it costs or blocks.
  - Five terms are defined at the top. No recommendation is made, and option order carries no meaning.
- **Reading taken: "at most two pages".** About 1,300 words in short lines, about two printed pages. The registration options use the wording of the (b) packets.

## Phase 7: regenerate what went stale

- **Registration packets.** Regenerated with `docs/run_2026-12-18b/scripts/phase6_packets.py` against the final text. None of their four target files changed in this run:
  - methods `e1fcc43c…`
  - reference standard `28ce2908…`
  - README `80f5b49b…`
  - checklist `e32d7d85…`

  The output is byte-identical to (b)'s (`diff -r` against a copy). The packets name the remote head `b12c57d`. That stays true while nothing is pushed; after Kyle pushes, they need regenerating.
- **`apply_decisions.py` mappings.** These are the packets' `edits.json` files, so they too are unchanged. Re-validated on copies with invented choices (A/B/C): 0 conflicts. `git status` unchanged.
- **TRIPOD rows.** No decision was applied, so no row changes.
- **Known limit, carried from (b).** The suppression-corrected copies of the methods draft, results skeleton and `predefinition_descriptives.md` were made from the committed text, so they lack (b)'s documentation edits. This run did not change those three files.

## Phase 8: commits

- **Full suite before committing:** 186 passed (163 plus 23 new).
- **Procedure.** Each group was staged in the real index and the real gate (`scripts/run1110_push_gate.py`, every check, (g) with the lock records) was run on the unpushed range plus what was staged. Each commit was made only after `GATE PASSED`. Nothing was pushed, no tag was pushed, no commit was amended.
- **Not committed:** files that belong to none of the three runs (Phase 1 reading):
  - `docs/run_2026-11-29/`
  - `scripts/llm_timing_test.py`
  - `docs/adjudication/criteria_revision_proposal.md`
- **Reading taken: committing this run's own records.** This run's folder is committed after this entry. `FINAL_REPORT.md`, `BLOCKERS.md` and the last log entry are written after the range gate and committed last, after the gate passes on them again.

## Phase 9: final report

- **Nine commits** on `spark-pipeline` (`4c5af80` … `5ff0a35`). The full-range gate (`b12c57d` → `5ff0a35`, 140 files, 9 commits one by one) passes. Nothing was pushed.
- **Protected files re-hashed against the start of (c):** all match except `scripts/run1110_push_gate.py`, which was changed on purpose in Phase 2 and committed in `08ef65e`. Frozen files and lock records are unchanged, and the plan is unchanged.
- **Push readiness:** `scripts/run1110_gated_push.sh` pushes the local `run/2026-09-19` (still `b12c57d`). A fast-forward to `spark-pipeline` comes first; the commands are in `FINAL_REPORT.md` §5. Not done.
- **`FINAL_REPORT.md` and `BLOCKERS.md` written.** They are committed with this entry after the gate passes on them.
