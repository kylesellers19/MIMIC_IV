# Blockers and findings (run_2026-12-18b)

Every phase completed; none stopped on a blocker. The items below are things a phase could not do in full, or findings left for Kyle. Each lists what was tried and what was skipped.

## B-01 · R24 (Chen et al., medRxiv) unresolved

**What failed.** `scripts/verify_citations.py` found no record.

**Tried** (one run, about 1 minute):
- PubMed by author and year: 26,025 results, too many for the verifier's single-candidate rule.
- Crossref with keywords: 4 candidates, none on the topic.

**Skipped.** Nothing further was tried, because only the verifier's routes were allowed and nothing was filled in from memory. The medRxiv DOI would turn this into a direct lookup.

## F-01 · R27 (Priya et al.) "verified" by the script against the wrong paper

**What failed.** The lower-confidence rule accepted the only Crossref candidate. That candidate is a physics paper on amorphous solids, not Mayo Clinic subtypes.

**Done.** `phase9_citations_r24_r27.md` records R27 as **not confirmed**.

**Not done.**
- The registry still says `status: unverified`, which is correct.
- The verifier was not changed.
- A DOI or PMID is needed.

## B-02 · The dry gate is not a full gate run

**What could not be done.** Check (g) normally hashes the locked GOLD_HOLDOUT artifacts. Guardrail 3 forbids opening any GOLD_HOLDOUT file, so (g) was run on the frozen group only.

**Tried.**
- The gate's own `check_frozen` was given an empty `locked` group (`scripts/phase11_dry_gate.py`).
- The lock *record* hashes (`llm_gold_lock.md`, `llm_gold_lock.json`, `locked_predictions.json`) were compared in Phase 11 and match.

**Skipped.** Hashing the locked prediction files themselves. A real push runs the full gate.

## F-02 · The dry gate fails, on yesterday's untracked files

**What failed.** Over 116 files, checks c, d and e fail.

**Where:**
- c ×2: the draft seed in `docs/run_2026-12-18/phase6_tripod_reconciliation.md`.
- d ×41: the triple-underscore placeholder in yesterday's `aim1a_results_draft.md`, `phase5_render.py` and `phase7_reviewer_machinery.md`, plus one d3 window in `phase6_references_literature_scope.md:82`.
- e ×9:
  - 7 in yesterday's reconciliation, a count column of checklist rows;
  - 2 in today's corrected copy of `predefinition_descriptives.md`, lines 543–544. These are category labels ("1", "2" admissions per subject) carried over from the committed text, which is already public.

**Tried.** This run reworded its own flagged lines, in two rounds (Phase 7 and Phase 11). Today's files now pass, apart from the corrected copy.

**Skipped.**
- Yesterday's files were not edited, because no phase names them.
- The corrected copy was not changed, because it must equal the committed text apart from the suppression.

**Consequence.** Nothing from either run can be pushed until those lines are reworded or the files are left out.

## F-03 · Pages written by scripts carry hand edits

The Phase 8 documentation fixes changed pages that scripts write:
- `run0919_aim1b_reports.py`
- `run1127_hier_fusion.py`
- `comorbid_cluster.py`
- `run1110_manuscript_llm.py`

Re-running any of these scripts would undo the fixes. The scripts were not changed, because no phase names them. `run0919_verify_doc_numbers.py` was not run against the new text.

## F-04 · A reference cited by the (q) methods draft is not in the registry

**What is missing.** `methods_p_q_DRAFT.md` cites Chung et al. 2013. The reference registry has no entry for it.

**Not done.** It was not added and not verified, because no phase asks for it.

## F-05 · The packets' file hashes fix today's text

**What happens.** `registration_packets/*/edits.json` and `scripts/apply_decisions.py` check four files against today's SHA-256:
- the methods draft
- the reference standard
- the README
- the checklist

Any later edit to one of those files makes the packets report conflicts, and nothing in them is applied.

**To fix.** Regenerate the packets with `docs/run_2026-12-18b/scripts/phase6_packets.py`.
