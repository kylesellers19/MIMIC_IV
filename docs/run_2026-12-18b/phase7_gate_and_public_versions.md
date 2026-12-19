# Phase 7.3–7.4: the push gate's new check, the dry run, and the already-public versions (run_2026-12-18b)

Phase 7.1–7.2 (the sweep and the corrected copies) is in `phase7_suppression_sweep.md` and `suppression_corrected/MANIFEST.md`. In short: 28 tracked files, all already public, contain counts below 11 that can be recovered by arithmetic (42 report rows). A corrected copy of each is in `suppression_corrected/`, and a re-sweep of the copies recovers no small cell. Three copies were built from HEAD, so they do not carry this run's working-tree edits: the methods draft, the results skeleton and `predefinition_descriptives.md`.

## 1. Check (h) added to the push gate

`scripts/run1110_push_gate.py` (working tree; 143 lines inserted, 1 changed). The docstring's line for (g) changed its final full stop to a semicolon, and no other existing line changed. Like (e), the new check reports findings on added lines only. Its findings are file:line and kind; it never prints a value.

| part | pattern | what is flagged |
| --- | --- | --- |
| h1 | F-02 | a percentage whose denominator is printed beside it (the row's single count column ≥ 11 in a markdown table; a sibling `n`/`denominator`/`charts`/… key in JSON), where the implied count or its complement is 1–10. Skipped: headers containing "of" (a share of another population), and columns whose percentages add to about 100 (shares of the table total) |
| h2 | F-01 | two count columns, or two rows, labelled as a pair (keep/drop, current/revised, before/after, with/without, original/corrected, …) whose values are each ≥ 11 but differ by 1–10 |
| h3 | | one `<11` cell in a row with a printed total column and every other cell printed; or one `<11` cell in a column with a "Total" row and every other cell printed |

**Tests.** `tests/test_run1110_push_gate_recovery.py` (new) has 10 tests on synthetic tables: each part fails where it should and passes where it should, only added lines count, and the check is wired into `run_gate`. Together with the existing `tests/test_run1110_push_gate.py`, 28 passed. The existing test file is unchanged.

**What (h) does not do.**
- It works within one table or JSON object. Recoveries across files are out of its reach: the sweep's largest group, the level-1 strata fixed by Table 1 together with the cross-tab, is of that kind.
- It does not invert intervals or standardized differences.

The sweep script `docs/run_2026-12-18b/scripts/phase7_suppression_sweep.py` covers more patterns, but it reads the whole `docs/` tree and is not part of the gate.

## 2. The whole gate, dry, against every new and changed file of both runs

**How it was run.**
- **Index.** A copy of `.git/index` was made in the scratchpad and set as `GIT_INDEX_FILE`. Every untracked file of `docs/run_2026-12-18/` and `docs/run_2026-12-18b/` was added to the copy, together with `docs/sensitivity_5719_v2.md`, the two new test files, the two new scripts and every modified tracked file: 89 files in all. `run_gate` was then called on that copy.
- **The real index** was hashed before and after, and is unchanged.
- **Script and result:** `scripts/phase7_dry_gate.py` and `results/phase7_dry_gate.json`. The result lists file:line and kind only.
- **One change from the gate as written.** Check (g) hashed only the frozen group (11 artifacts). The locked group was not hashed, because it is the GOLD_HOLDOUT labels, answers and predictions, and this run reads no GOLD_HOLDOUT file. Check (d) read the dev/test sentence corpora in memory, as the gate always does, and printed nothing.

**First run: fail.** There were findings in c, d, e and h. Those in this run's own files were then reworded (below), and the gate was run again.

**Second run: fail overall.** Every remaining finding is in yesterday's files, or is one of two kinds of false positive in today's.

| check | result | findings |
| --- | --- | --- |
| a forbidden paths | pass | 0 |
| b tabular or binary | pass | 0 |
| c identifiers | **fail** | 2, both in `docs/run_2026-12-18/phase6_tripod_reconciliation.md` (lines 93, 101): the draft-(r) seed (recorded at `R-DRAFT:54`), which is not yet in any tracked file and so is not recognised as a seed |
| d note text | **fail** | 41, all in yesterday's files (below) |
| e small counts | **fail** | 19 (below) |
| f config append-only | pass | 0 |
| g frozen hashes | pass (frozen group only) | 0 |
| h recoverable small counts | pass | 0 (after the h1 refinement; see "Changes" below) |

**Per file: everything not listed passes.**

| file | run | finding | nature |
| --- | --- | --- | --- |
| `docs/run_2026-12-18/phase6_tripod_reconciliation.md` | yesterday | c ×2; e ×7 (a `count` column of checklist rows) | the seed above; counts of checklist rows, not people |
| `docs/run_2026-12-18/aim1a_results_draft.md` and `scripts/phase5_render.py` | yesterday | d1 ×12 each | `___` blanks in the ⟦ADJ⟧ sentence templates match the de-identification mark pattern |
| `docs/run_2026-12-18/phase7_reviewer_machinery.md` | yesterday | d1 ×16 | the same mark pattern (blank fields in a form template) |
| `docs/run_2026-12-18/phase6_references_literature_scope.md` | yesterday | d3 ×1 (line 82) | a 30-character run of ordinary English in a sentence summarising a cited paper's limitation also occurs in a dev/test sentence |
| `docs/run_2026-12-18b/results/phase7_sweep_findings.json`, `…_after_correction.json` | today | e ×6, ×4 | counts of flagged values per sweep pattern, under keys containing "count" or "n". They are not counts of people |
| `docs/run_2026-12-18b/suppression_corrected/docs/predefinition_descriptives.md` | today | e ×2 (lines 543–544) | the `admissions` column holds the category "1" or "2" admissions per subject, beside subject counts of 93,852 and 29,525. The same lines are in the public original |

Yesterday's files were not edited. The prompt asks for a report on them, and changing them would alter that run's record. The gate's rule is that "a flagged line is reworded, not excused". So whoever pushes these files would first need to reword those lines, or push the (r) draft with them so that its seed becomes known (decision `suppression_cleanup` / `rule_tag_push` in `DECISIONS.yaml`).

**Changes made because of the first run, in this run's files only:**
- `docs/tripod_ai_checklist.md` line 71 and `phase8_tripod_changes.md` (2 places): the literal draft seed became a pointer to `R-DRAFT:54`. A seed absent from every tracked file cannot be told apart from an identifier.
- `scripts/phase2_render.py`: the triple-underscore placeholder became `[…]`. `aim1a_results_draft.md` was re-rendered.
- `scripts/phase7_make_corrected.py`: eight `# ====…` banner comments were shortened to `# ------------`. Runs of 30 or more `=` match separators in notes.
- **The gate's h1, refined.** In the first run h1 flagged a "% of imaged" column, whose denominator is another population. h1 now skips headers containing "of" and columns that sum to about 100. A test was added for this.

## 3. The already-public versions: options (no recommendation)

**What is public.**
- All 28 files, with the content the sweep describes, are on `origin/run/2026-09-19`. Most have been there since 2026-09-22.
- The public branch carries their full history, so the values stay retrievable at the commits that introduced them. That holds even if the current files were corrected.
- **GitHub's own figures, read today:**
  - 0 forks, 0 stars, 0 watchers;
  - the traffic API reports 27 clones by 10 unique cloners in its current 14-day window;
  - it reports 0 page views in that window.

  GitHub does not say who cloned. Clones made before the window are not counted.

**What the data use agreement says.**
- The PhysioNet Credentialed Health Data Use Agreement, version 1.5.0, is the one shown for MIMIC-IV v3.1 at `https://physionet.org/content/mimiciv/view-dua/3.1/`, read on 2026-12-18.
- **It sets no cell-size rule.** The `<11` floor is the study's own rule (plan `:65`, `CELL_FLOOR = 11`).
- The terms that bear on this question:
  - **term 2:** the signer takes "all reasonable and prudent care" to avoid disclosing the identity of any individual or institution in any publication or other communication;
  - **term 1:** no attempt to identify anyone;
  - **term 5:** information in the restricted data that might permit identification is to be reported to PhysioNet (PHI-report@physionet.org), with its location;
  - **term 9:** results disseminated openly are accompanied by the code that produced them.
- Whether a count of 1–10 that can be recovered from aggregate tables is a disclosure under term 2, and whether term 5 applies (it speaks of information *within the restricted data*, not of published aggregates), is not settled by the text. That is Kyle's judgement, or a question for PhysioNet. This memo does not interpret it. `docs/spark_cluster.md:14` takes the same stance: the agreement's terms are the authority.

**Options.** They are not exclusive, and the order means nothing.

| key | option | what it does | what it does not do | consequences to weigh |
| --- | --- | --- | --- | --- |
| P-1 | Leave the public files as they are; record the finding | nothing changes on GitHub | removes nothing | the finding stays documented here and in yesterday's BLOCKERS (F-01, F-02) |
| P-2 | Replace the 28 files with the corrected copies in a new commit, pushed through the gate | current files stop showing recoverable values | the old values stay in public history at their original commits | three copies were built from HEAD; this run's working-tree edits to those files would need merging first. The pages written by scripts would revert to the old values if those scripts were rerun without the same suppression |
| P-3 | Rewrite the public history to remove the values (e.g. `git filter-repo`), then force-push | removes the values from the branch's history | does not reach existing clones (27 in the current window), and GitHub may keep cached views of old commits until support purges them | **every commit hash changes.** The audit trail (`audit_trail_record.md`) rests on GitHub's record of which commits were pushed when. That record names the hashes that would no longer exist, so the remote-verifiable evidence for "committed before" would be lost or would need re-documenting. The 27 Nov local rewrite would be joined by a public one |
| P-4 | Make the repository private, temporarily or for good | stops new public access | does not reach existing clones | the README and the registration options (Phase 6) both describe a public repository as the record |
| P-5 | Ask PhysioNet how they view recoverable small aggregates, whether or not term 5 applies | gets the data provider's view | changes nothing by itself | a message on Kyle's behalf, to be sent by Kyle |
| P-6 | Correct only the future: adopt check (h) and the sweep as gate steps before any further push | stops new instances | leaves the 28 files as P-1 does | needs `DECISIONS.yaml: suppression_cleanup` |

Nothing was pushed, deleted, made private or sent.
