# Final report, run_2026-12-18c (follow-up to run_2026-12-18b)

This was an unattended run of Kyle's prompt "2026-12-18 (c)", nine phases.

**Commits.** **Ten local commits** were made on `spark-pipeline`: nine in Phase 8, and the tenth carries this report. Every one was made only after the push gate passed. **Nothing was pushed.** No tag was pushed, no history was rewritten, no commit was amended. `origin/run/2026-09-19` is still `b12c57d`.

**Decisions.** **No decision was applied.** Every `choice:` in `docs/run_2026-12-18b/DECISIONS.yaml` is empty, so `docs/analysis_plan_prespecified.md` is unchanged and no amendment was appended.

**Not opened or edited:**
- No GOLD_HOLDOUT file was opened except to compute its SHA-256.
- No model was fitted or scored.
- No MIMIC note text appears in any output.
- The frozen files (sample, frame, rule, `sql/`, splits, lock records) hash as at the start.

**Tests.** The full suite passes: **186 tests** (163 at the start, plus 23 new).

---

## 1. What each phase produced

Paths are under `docs/run_2026-12-18c/` unless they start with `scripts/`, `tests/` or `docs/references/`. Each phase has a `RUN_LOG.md` entry.

| phase | output | paths |
| --- | --- | --- |
| **1 · Preflight** | `HEAD`, tags, frozen hashes, working tree and the 163-test suite all matched the end of (b). All 36 choices were empty. | `RUN_LOG.md` |
| **2 · Gate passes** | (g) also checks the 24 locked artifacts against their lock records, by hash only; all match. (e) treats bin-label columns as categories (a rule, not a file exemption). 44 flagged lines in 5 files of run (a) were fixed at the cause, with old and new recorded; the flagged tokens are described, not reproduced. Full gate over 123 files of the three runs: **pass**. | `scripts/run1110_push_gate.py`; `tests/test_run1110_push_gate_c.py` (10); `phase2_gate.md`; `scripts/phase2_fix_flags.py`; `results/phase2_line_changes.json`; `scripts/full_gate.py`; `results/phase2_full_gate.json` |
| **3 · Report scripts** | All four scripts now write the corrected text, and each reproduces its page byte for byte. The real-data run of `comorbid_cluster.py` wrote aggregates to scratch only. | `scripts/run0919_aim1b_reports.py`; `scripts/run1127_hier_fusion.py`; `scripts/comorbid_cluster.py`; `scripts/run1110_manuscript_llm.py`; `tests/test_report_scripts_fixes.py` (8) |
| **4 · Citations** | Cause of the R27 false match found. Strict rule: first author, year, journal and title must agree. Whole registry: 4 of 28 verified, 20 status changes, 25 draft lines cite entries no longer verified. R24 and R27 DOIs resolve and agree on author and date, but stay candidates. Chung 2013 added as R28, unresolved. | `scripts/verify_citations.py`; `tests/test_verify_citations_c.py` (5); `docs/references/registry.yaml`; `phase4_citations.md`; `results/citations/`; `scripts/phase4_citation_status.py`; `results/phase4_citation_status.json` |
| **5 · Decisions** | None filled, none applied; all 36 listed as skipped. | `phase5_decisions_applied.md` |
| **6 · Quick sheet** | 34 numbered items covering the 36 open decisions, with the adjudication blockers first. Plain language and no recommendation, about two pages. | `DECISIONS_QUICK.md` |
| **7 · Regeneration** | Registration packets regenerated: identical, since their target files did not change. `apply_decisions.py` mappings re-validated on copies: 0 conflicts. No TRIPOD row changes, because no decision was applied. | `docs/run_2026-12-18b/registration_packets/` (unchanged) |
| **8 · Commits** | 9 gated commits, then the full range gated: **pass**. | section 2 |
| **9 · Report** | This report and `BLOCKERS.md`, committed after the gate passed on them. | `FINAL_REPORT.md`, `BLOCKERS.md` |

**Reading taken: the hierarchical-fusion pages.** Their clause "the script was not rerun" became "without refitting", so that it stays true once the script writes it. This is the only page text changed in Phase 3.

---

## 2. Commits

On `spark-pipeline`, oldest first. Each commit's files passed the gate (every check; (g) with the lock records), together with everything committed before it.

| commit | files | what it holds |
| --- | --: | --- |
| `4c5af80` | 2 | Aim 1a estimator: domain estimation with fixed design weights, and its 21 tests (run b, Phase 1) |
| `08ef65e` | 3 | Push gate: check (h); (g) against the lock records; bin labels in (e); 20 new tests |
| `5b9b176` | 3 | Citation verifier: strict rule and candidate DOIs; registry R24–R28; 5 tests |
| `08bc51d` | 9 | Documentation fixes: methods line 5 and 8 lines, 26 TRIPOD rows, triage fixes in the skeleton and the Aim 1b pages |
| `258c80c` | 5 | The four report-writing scripts produce the corrected pages; 8 tests |
| `706b17f` | 3 | Decision tooling, **not run**: `apply_decisions.py`, `push_rule_tags.sh`, `run1218_ndx_sensitivity.py` |
| `db55590` | 19 | `docs/run_2026-12-18/` and `docs/sensitivity_5719_v2.md` |
| `0044a0d` | 83 | `docs/run_2026-12-18b/` (including `DECISIONS.yaml`, all choices empty) |
| `5ff0a35` | 13 | `docs/run_2026-12-18c/` records through Phase 8 |
| *(last)* | 3 | this report, `BLOCKERS.md` and the final `RUN_LOG.md` entry; its hash is in `git log -1` |

**Full-range gate after Phase 8:** base `b12c57d` → head `5ff0a35`, 140 files, 9 commits checked one by one. **All 8 checks pass.** It was run again before the last commit.

---

## 3. Files left uncommitted, and why

| path | why |
| --- | --- |
| `docs/run_2026-12-18c/results/citations/unresolved.md` | It fails gate check d3: a publisher-returned candidate title overlaps an extractor sentence window (`BLOCKERS.md` B-01). Guardrail 5. |
| `docs/run_2026-11-29/` | Belongs to none of the three runs. It holds the draft of amendment (r), held back by Kyle's instruction of 2026-12-02. |
| `docs/adjudication/criteria_revision_proposal.md` | Belongs to none of the three runs; held back under N-09. |
| `scripts/llm_timing_test.py` | Belongs to none of the three runs. |

---

## 4. Decisions applied, and decisions still open

**Applied: none.** No choice was filled in `DECISIONS.yaml`.

**Therefore not done:**
- no amendment was appended;
- no `n_diagnoses` refit was run;
- the metric check was not redone against an amendment (t);
- D-01 was not applied;
- no S24 code was written, so there is no launch command or wall-clock figure to give;
- no registration was prepared for submission;
- the rule-tag push is not authorised.

**Still open: all 36.** The plain-language list is in `DECISIONS_QUICK.md`; the full entries are in `docs/run_2026-12-18b/DECISIONS.yaml`.

**Blocking adjudication (9):**
- N-08
- criteria sign-off (D1–D8, C2)
- N-06
- P6-06
- P6-04
- P6-02
- P6-05
- N-03
- registration

**The other 27:**
- D-01, D-02, D-03, D-04, D-05, D-06, D-07
- P6-01, P6-03
- N-02, N-04, N-05, N-07, N-09
- amendment (r) decisions 2–5; amendments (s) and (t)
- rule-tag push; v1.1.1 re-tag; disclosure of the rewrite; timing sentences
- suppression clean-up; references; committing this work

---

## 5. Is the branch ready to push?

**Gate.** It passes over the full range from the remote base `b12c57d` to `HEAD`. All checks pass, including (g) against the lock records.

**One step comes first.** `scripts/run1110_gated_push.sh` pushes the local branch `run/2026-09-19`, which is still at `b12c57d`. The commits are on `spark-pipeline`, which `run/2026-09-19` can be fast-forwarded to. Run from the repository root:

```bash
git checkout run/2026-09-19
```

```bash
git merge --ff-only spark-pipeline
```

```bash
zsh scripts/run1110_gated_push.sh
```

The script fetches, runs the gate itself, and pushes only if the gate exits 0. **Nothing was pushed by this run.**

**After a push:**
- regenerate the registration packets, which name the remote head (`BLOCKERS.md` F-04);
- `docs/references/verified_references.md` and `unresolved.md` still show the November rule (F-01).

---

## 6. The shortest list of things only Kyle can do, in order

The order follows what blocks what. It is not advice on any choice.

1. **Review the ten commits, then push** with the three commands in section 5, or leave them local.
2. **Write the reviewer offer (N-08).** Nothing involving a clinician can start before it.
3. **Engage a clinician for the criteria sign-off (D1–D8, C2, P6-04, P6-06).** Decide N-06 and P6-02 alongside.
4. **Decide P6-05 and N-03 before the first chart is reviewed.**
5. **Decide registration.** After any push, regenerate the packet first.
6. **Decide the rule-tag push.** If it goes ahead, `zsh scripts/push_rule_tags.sh`, then `--yes`.
7. **References:**
   - add titles and journals to the registry from the papers themselves;
   - confirm the R24 and R27 candidate DOIs;
   - decide whether the tracked reference files are regenerated under the strict rule.
8. **Fill in the remaining choices** in `docs/run_2026-12-18b/DECISIONS.yaml`. A later run applies them.
