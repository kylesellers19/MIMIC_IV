# Final report, run_2026-12-18b (follow-up to run_2026-12-18)

This was an unattended run of Kyle's prompt "2026-12-18 (b)", eleven phases. **Nothing was committed, pushed, tagged or submitted, and no history was rewritten.**

**No protocol decision was made.** These stay open, with every other item in `DECISIONS.yaml`:
- D-01
- registration
- amendment (r) decisions 2–5
- amendments (s) and (t)

**Not edited:** `docs/analysis_plan_prespecified.md`, the frozen rule and specification, `sql/`, the sample, the frame, the splits, the lock records. All hash the same at the end as at the start (section 2).

**Not read or fitted:**
- No GOLD_HOLDOUT file was read; the push gate's check (g) was run without the locked artifacts.
- No model was fitted or scored on MIMIC data. Phase 4's refit script was run on simulated data only.
- No MIMIC note text appears in any output.

**Checking.** Every table written was checked for recovery by subtraction before it was saved.

**State at the end:**
- `HEAD` is `b12c57d`, the same as the remote.
- The tags are unchanged: `llm-gold-lock-v1` on the remote; the two rule tags local.
- The full test suite passes: **163 passed** (153 before the run, plus 10 new gate tests).

---

## 1. What each phase produced

All paths are under `docs/run_2026-12-18b/` unless they start with `scripts/` or `tests/`. Each phase has an entry in `RUN_LOG.md`.

| phase | output | paths |
| --- | --- | --- |
| **1 · Domain estimation** | A domain path in the estimator of record. Design weights are fixed and domain membership is supplied separately: Horvitz–Thompson point estimates, a linearized SE and the multinomial bootstrap, behind `--domain`; without it the output is unchanged. 21 synthetic tests. Yesterday's `phase1_domain_5719.json` was reproduced exactly (3/3 published and 13/13 withheld estimates; 20 census cells; weights). | `scripts/aim1a_estimator.py` (insertions only); `tests/test_aim1a_domain.py`; `phase1_domain_estimator.md`; `scripts/phase1_reproduce_5719.py`; `results/phase1_reproduce_5719.json` |
| **2 · D-01 both ways** | The six D-01-dependent groups computed under keep and drop. Every keep value was re-derived and matches its published value (25/25). Joint and cross-table suppression: a drop value is withheld, with a range from public numbers, where its movers are 1–10 or differ from the published 12/28 by 1–10. The Aim 1a draft was re-rendered with every D-01 number in the form `⟦D-01 · keep … · drop …⟧`. | `scripts/phase2_d01_both_ways.py`; `results/phase2_d01_both_ways.json`; `scripts/phase2_render.py`; `aim1a_results_draft.md` |
| **3 · Audit trail** | GitHub's activity record (read-only `gh api`) gives 23 branch moves, each within 0–1 s of the local reflog, and no force push. Push ordering: the pre-specification, (h)–(j) and (q) were each published in the same push as results; (k)–(o) and (p) alone. A 23 Oct push was missing from yesterday's record. The 27 Nov rewrite changed only comments and an invented fixture string; no `docs/` file differs. Also: a timing-claims table (91 rows); methods `:5` corrected; a tag-push script, **written and not run**. | `audit_trail_record.md`; `phase3_timing_claims.md`; `scripts/push_rule_tags.sh` |
| **4 · `n_diagnoses` leakage** | The count includes the phenotype codes: code-positive admissions are higher by 1 (by 2 for 11 of them); code-negative admissions are unchanged. Without the phenotype rows, the SMD against the code axis goes from 0.545 to 0.411, and the silver-label AUROC falls by about 0.007 on DEV and on TEST. The models that use the count are listed, with a 16-row feature-family table. Draft amendment (s) has 8 decisions. The refit script was validated on simulated data only; its guard refuses real data without a signed (s) commit. | `scripts/phase4_ndx_leakage.py`; `results/phase4_ndx_leakage.json`; `phase4_ndx_leakage.md`; `amendment_s_DRAFT.md`; `scripts/run1218_ndx_sensitivity.py`; `results/run1218_ndx_sensitivity_SIMULATED.json` |
| **5 · Metric list** | Draft amendment (t): 308 rows, of which 188 are already computed and 120 are not; 18 decisions. Its header states that it is a listing made after 188 of its results. Skeleton check in both directions: 8 items only in the skeleton, 178 only in the draft, 20 disagreements. | `amendment_t_DRAFT.md`; `phase5_metric_check.md` |
| **6 · Registration packets** | Three packets: A register now, B git history only, C register the unrun part. Every field is filled except `[REGISTRY]`, `[IDENTIFIER]` and `[DATE]`. Each carries its attachments list and its manuscript edits, as single-line replacements checked against the target files' hashes. **Nothing submitted.** | `registration_packets/` (README and A/B/C × 4 files); `scripts/phase6_packets.py` |
| **7 · Suppression** | 147 tracked docs swept: 28 files hold recoverable small counts (42 rows, all already public). Corrected copies were made; re-swept, none is recoverable. The push gate gains check (h): recovery by subtraction from printed denominators, paired columns, or totals. 10 new tests. Dry gate run (section 4). Memo on the public versions: the DUA terms (no cell-size rule), GitHub figures (0 forks; 27 clones, 10 unique, in 14 days) and options P-1 to P-6, with no recommendation. | `phase7_suppression_sweep.md`; `scripts/phase7_suppression_sweep.py`; `scripts/phase7_make_corrected.py`; `results/phase7_sweep_findings*.json`; `suppression_corrected/` (28 copies and `MANIFEST.md`); `scripts/run1110_push_gate.py`; `tests/test_run1110_push_gate_recovery.py`; `scripts/phase7_dry_gate.py`; `results/phase7_dry_gate.json`; `phase7_gate_and_public_versions.md` |
| **8 · TRIPOD, methods, triage** | 26 checklist rows updated (the 25 stale ones plus M-14); rows that wait on an open decision name it. Methods text drafted for (p) and (q). Yesterday's 24 items triaged: 3 drafted for signature, 15 documentation-only fixes made, 6 need Kyle (items 12, 13, 20, 21, 22, 24). | `docs/tripod_ai_checklist.md`; `phase8_tripod_changes.md`; `methods_p_q_DRAFT.md`; `phase8_triage.md`; documentation edits (section 2) |
| **9 · R24–R27** | Through `scripts/verify_citations.py`. R25 and R26 were verified at lower confidence and match the brief, with one line each on what they would be cited for and where. R27 was "verified" by the script against a wrong paper, so it is **not confirmed**. R24 is unresolved. No tracked reference file was written. | `phase9_citations_r24_r27.md`; `scripts/phase9_verify_r24_r27.py`; `results/phase9_*` |
| **10 · Decisions** | `DECISIONS.yaml`: 36 decisions, with the 9 adjudication blockers first. Each has the question, option keys, what it blocks, the memo, who decides, and an empty `choice:`. `scripts/apply_decisions.py` stages pre-drafted text into a folder and edits no repository file. It was validated on copies with invented choices (7 cases, plus a hash conflict and two refusal guards) and **not run on the real file**. | `DECISIONS.yaml`; `phase10_decisions.md`; `scripts/phase10_decisions.py`; `scripts/apply_decisions.py` |
| **11 · Close** | Protected files re-hashed. Full suite run. Dry gate re-run over 116 files. This report and the blockers file. | `BLOCKERS.md`; `FINAL_REPORT.md`; `scripts/phase11_dry_gate.py`; `results/phase11_dry_gate.json` |

**Formats changed in Phase 11.** These are format-only changes to this run's own untracked outputs, so that the gate does not read finding tallies as patient counts:
- The sweep JSONs now store their tally as `[kind, count]` pairs; the values are unchanged and were asserted equal.
- `phase7_dry_gate.json` names its finding totals `findings_total`.
- The scripts that write them were changed to match.

---

## 2. Every working-tree change to a tracked file

**Tracked files changed: 12.** One of them was changed yesterday and carried in. The list matches `git diff --stat`.

| file | change | phase |
| --- | --- | --- |
| `scripts/aim1a_estimator.py` | +254 lines, insertions only: the domain-estimation functions and `--domain` | 1 |
| `docs/manuscript_methods_draft.md` | 9 lines; old and new text below. SHA-256 now `e1fcc43c…fb46` | 3.4, 8 |
| `scripts/run1110_push_gate.py` | +143 lines for check (h), wired into `run_gate`; one docstring line changed | 7.3 |
| `docs/tripod_ai_checklist.md` | 26 rows rewritten, none added or removed; row 71's draft seed is now a pointer to `R-DRAFT:54` | 8.1 |
| `docs/manuscript_results_skeleton.md` | lines 191, 197, 225, 227, 251, 279, 310, 502 | 8.3 |
| `docs/aim1b_notes.md` | lines 151, 165 | 8.3 |
| `docs/aim1b_hier_fusion.md` | 1 line changed, 2 added | 8.3 |
| `docs/aim1b_hier_fusion_S23.md` | 1 line changed, 2 added | 8.3 |
| `docs/aim1b_fusion.md` | line 7 | 8.3 |
| `docs/aim1b_structured.md` | line 20 | 8.3 |
| `docs/predefinition_descriptives.md` | line 550 | 8.3 |
| `docs/references/registry.yaml` | R24–R27 appended **yesterday**; not changed today | (run_2026-12-18) |

**Reading taken (logged in Phase 0).** Phase 8's triage names the documentation files its fixes touch, so they count as "named by a phase". Four of those pages are written by scripts; re-running the scripts would undo the fixes (`BLOCKERS.md` F-03).

**Methods draft, line by line:**

| line | phase | old | new |
| --- | --- | --- | --- |
| `:5` (last sentence) | 3.4 | "Three tracked files in this repository still use "pre-registered"/"pre-registration" language; they were not edited here and the correction is logged in `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md`." | "The three lines of `docs/reference_standard.md` that used "pre-registered"/"pre-registration" language (31, 94 and 126) were corrected on 2026-11-10 (decision D-05, option 1; commit `3aec3fb`); the decision is logged in `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md` (D-05) and its status in `docs/run_2026-11-10/DECISIONS_FOR_KYLE.md`." |
| `:186` | 8 | "(it is the label axis of the comparison)" | "(it defines the code axis of the comparison; the model label is the note axis)" |
| `:194` | 8 | — | states which learners, feature sets and TF-IDF variants have imbalance variants, and that embedding heads are unweighted only |
| `:198` | 8 | — | adds "; when this metric was fixed is stated in §10.5)" |
| `:221` | 8 | — | adds a pointer to `aim1b_notes.md` §8.1 / Table 4a |
| `:252` | 8 | — | adds ", a metric fixed during the 19 September run, §10.5)" |
| `:253` | 8 | — | says the unweighted TF-IDF variant is set in `scripts/run0919_fusion_lock.py`, and that the rule compares it with the embedding head only |
| `:299` | 8 | — | "language" removed from the subgroup list; the code computes race, insurance, gender and age band (`scripts/run0919_aim1b_structured.py:151`) |
| `:371` | 8 | — | a sentence added on amendment (j)'s re-scoring of six arms |

**Copied aside, run, and restored.**
- `docs/run_2026-09-19/results/aim1a_precision_forecast.{json,md}`: re-run in Phase 1 and restored. `git status` is clean.
- `docs/references/verified_references.md`, `unresolved.md` and `citations.json` were copied aside before Phase 9. The verifier was redirected, and the three files are unchanged.

**Protected files, re-hashed at the end.**
- Unchanged: sample, frame, `scripts/note_phenotype.py`, `sql/masld_coded.sql`, the plan, the rule specification, the splits, `docs/llm_gold_lock.md`, `locked_predictions.json`, `llm_gold_lock.json`, `scripts/masld_config.py`, `registry.yaml` (as carried in).
- Differ by design: the four files the phases named (estimator, push gate, checklist, methods draft).
- The git index was never changed: every gate run used a temporary `GIT_INDEX_FILE`.

---

## 3. Blockers, one line each

Details are in `BLOCKERS.md`. Every phase completed.

- **B-01.** R24 (Chen, medRxiv) is unresolved by the verifier; the medRxiv DOI is needed.
- **F-01.** The verifier matched R27 to an unrelated physics paper; R27 is recorded as not confirmed.
- **B-02.** The dry gate's check (g) ran without the locked GOLD artifacts (guardrail 3), so it is not a full gate run.
- **F-02.** The dry gate fails, on yesterday's untracked files (c ×2, d ×41, e ×7) and on 2 category labels in one corrected copy.
- **F-03.** Phase 8's documentation fixes sit in pages that scripts write; re-running those scripts would undo them.
- **F-04.** The (q) methods draft cites Chung et al. 2013, which is not in the reference registry.
- **F-05.** The registration packets and `apply_decisions.py` are hash-locked to today's text of four files; any later edit means regenerating them.

---

## 4. Gate status of every new file

**How it was run.** `scripts/run1110_push_gate.py` with the new check (h), on a temporary index holding every new and changed file of both runs (116 files), with check (g) on the frozen group only (B-02). `results/phase11_dry_gate.json` holds the run made just before this report was written. The real index was unchanged.

**Overall: `all_pass: False`.**
- **Pass:** a, b, f, g (frozen group only), h.
- **Fail:** c, d, e, all on yesterday's files except two lines in one corrected copy.

**Tracked, modified (12): all pass.**
- `docs/aim1b_fusion.md`
- `docs/aim1b_hier_fusion.md`
- `docs/aim1b_hier_fusion_S23.md`
- `docs/aim1b_notes.md`
- `docs/aim1b_structured.md`
- `docs/manuscript_methods_draft.md`
- `docs/manuscript_results_skeleton.md`
- `docs/predefinition_descriptives.md`
- `docs/references/registry.yaml`
- `docs/tripod_ai_checklist.md`
- `scripts/aim1a_estimator.py`
- `scripts/run1110_push_gate.py`

**New files of this run:**

| file | gate |
| --- | --- |
| every top-level page: `DECISIONS.yaml`, `RUN_LOG.md`, `aim1a_results_draft.md`, `amendment_s_DRAFT.md`, `amendment_t_DRAFT.md`, `audit_trail_record.md`, `methods_p_q_DRAFT.md`, `phase1_domain_estimator.md`, `phase3_timing_claims.md`, `phase4_ndx_leakage.md`, `phase5_metric_check.md`, `phase7_gate_and_public_versions.md`, `phase7_suppression_sweep.md`, `phase8_triage.md`, `phase8_tripod_changes.md`, `phase9_citations_r24_r27.md`, `phase10_decisions.md` | pass |
| `results/`: `phase1_reproduce_5719.json`, `phase2_d01_both_ways.json`, `phase4_ndx_leakage.json`, `phase7_dry_gate.json`, `phase7_sweep_findings.json`, `phase7_sweep_findings_after_correction.json`, `phase9_citations_r24_r27.json`, `phase9_unresolved_r24_r27.md`, `phase9_verified_r24_r27.md`, `run1218_ndx_sensitivity_SIMULATED.json` | pass |
| `scripts/` (this run's 11): `phase1_reproduce_5719.py`, `phase2_d01_both_ways.py`, `phase2_render.py`, `phase4_ndx_leakage.py`, `phase6_packets.py`, `phase7_dry_gate.py`, `phase7_make_corrected.py`, `phase7_suppression_sweep.py`, `phase9_verify_r24_r27.py`, `phase10_decisions.py`, `phase11_dry_gate.py` | pass |
| `registration_packets/` (README and 12 packet files) | pass |
| `suppression_corrected/` (27 of the 28 copies, plus `MANIFEST.md`) | pass |
| `suppression_corrected/docs/predefinition_descriptives.md` | **e ×2** (lines 543–544: "1"/"2" are category labels for admissions per subject, carried from the committed text) |
| `scripts/apply_decisions.py`, `scripts/push_rule_tags.sh`, `scripts/run1218_ndx_sensitivity.py` | pass |
| `tests/test_aim1a_domain.py`, `tests/test_run1110_push_gate_recovery.py` | pass |
| `BLOCKERS.md`, `FINAL_REPORT.md`, `results/phase11_dry_gate.json` | written after that run; checked in a last run, recorded at the end of `RUN_LOG.md` |

**Yesterday's untracked files (19), not edited by this run.** 14 pass. These are flagged:

| file | check | findings | lines |
| --- | --- | --- | --- |
| `docs/run_2026-12-18/aim1a_results_draft.md` | d | 12 | 90–101 |
| `docs/run_2026-12-18/phase7_reviewer_machinery.md` | d | 16 | — |
| `docs/run_2026-12-18/scripts/phase5_render.py` | d | 12 | — |
| `docs/run_2026-12-18/phase6_references_literature_scope.md` | d | 1 | 82 |
| `docs/run_2026-12-18/phase6_tripod_reconciliation.md` | c | 2 | — |
| `docs/run_2026-12-18/phase6_tripod_reconciliation.md` | e | 7 | — |

---

## 5. The shortest ordered list of things only Kyle can do

The order follows what blocks what. It is not an answer to any decision; the options for each are in `DECISIONS.yaml` and its memos.

1. **Write the reviewer offer (N-08).** It is the only adjudication blocker that is Kyle's alone and waits on nothing. Until it exists, no clinician can be engaged.
2. **Engage a clinician and put the criteria to them.**
   - The clinician settles D1–D8, C2, P6-04 and P6-06, and signs off the criteria.
   - Kyle decides N-06 and P6-02 alongside, because they shape what the clinician is shown.
3. **Decide P6-05 and N-03 before the first chart is adjudicated.** P6-05's design options change the weights; N-03 must be fixed before results are seen.
4. **Decide registration (A / B / C), with D-01 if C is chosen, before adjudication starts.** Under A, its "precedes" paragraph holds only if filed before the first adjudication; under C, adjudication waits for the filing.
5. **Decide the rule-tag push.** Either run `scripts/push_rule_tags.sh --yes` after its dry run, or narrow the four lines. The registration text depends on it.
6. **Before any push of this work:**
   - reword or leave out yesterday's gate-flagged lines (F-02);
   - decide which of this run's files to commit (`commit_this_run`);
   - push only through `scripts/run1110_gated_push.sh`.
7. **Fill `DECISIONS.yaml` and stage the drafted text.** Run `scripts/apply_decisions.py --decisions docs/run_2026-12-18b/DECISIONS.yaml --staging <folder> --allow-real` to stage the drafted text, then review and apply it by hand.
8. **Sign, change or decline the amendments, each before its analysis runs:**
   - (s);
   - (t);
   - (r), decisions 2–5.
9. **Supply the R24 and R27 identifiers** (DOI or PMID), so that the verifier can confirm them.
