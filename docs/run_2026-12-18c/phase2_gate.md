# Phase 2: making the push gate pass (run_2026-12-18c)

## 2.1 Check (g) covers the locked GOLD files against their lock records

**Before this change.** `scripts/run1110_push_gate.py` already hashed the 24 locked artifacts against the start record of 10 November. In run (b), only the dry-run wrapper switched that off.

**Added.** `lock_record_hashes()` and `check_lock_records()`. They compare each artifact with the hash written in its own lock record:
- `docs/run_2026-09-19/results/locked_predictions.json`: the prediction file, 16 model files and 3 prediction files;
- `docs/run_2026-10-27/results/llm_gold_lock.json`: 3 files and the manifest.

**How files are read.** Locked files are opened in binary only, to hash them. Nothing in them is parsed, and a test fails if a parquet reader is called.

**Result.** All 24 match their lock records. A further test confirms the two records name exactly the gate's locked group.

## 2.2 Category labels are not counts (check e)

**The flagged table.** In `predefinition_descriptives.md` (subjects by number of admissions contributed), the "admissions" column holds bins: 1, 2, 3-5, 6+. Check (e) read "1" and "2" as counts of 1–10.

**The rule now.** A markdown column is a category column when one of its cells is a range ("3-5", "3–5") or an open bin ("6+", "≥6"). Its integers are then labels.

**What still counts.** A suppressed cell (`<11`) never makes a column categorical. A small count in another column of the same table is still flagged.

**No file exemption was added.** Tests are in `tests/test_run1110_push_gate_c.py`: 10 tests in all, 6 for (e) and 4 for (g).

## 2.3 Fixes in the files of runs 2026-12-18 and -18b

44 lines in 5 files, made by `scripts/phase2_fix_flags.py`. The full record is `results/phase2_line_changes.json`.

**How old text is shown.** The old text is given with the flagged token *described*, not reproduced, because reproducing it would re-create the flag. Exact copies of the files as they were are kept outside the repository (session scratchpad).

**The causes, and the fixes:**
- **c, 2 lines.** An eight-digit draft seed that exists in no tracked file, so the gate cannot tell it from an identifier. It is now a pointer to `R-DRAFT:54`.
- **e, 7 rows.** A column of checklist-row tallies headed "Count". The header now names what is counted. The values are counts of checklist rows, not people.
- **d1, 40 lines.** Underscore blanks that read as de-identification marks. They are now `[…]` in the draft and its renderer, and `[to fill]` in the reviewer form. A re-render of yesterday's draft, to the scratchpad, is identical to the edited draft.
- **d3, 1 line.** Five words that match an extractor sentence. Reworded.

| file (`docs/run_2026-12-18/`) | line | flag | old (flagged token described) | new |
| --- | --: | --- | --- | --- |
| `phase6_tripod_reconciliation.md` | 93 | c_identifiers | \| 52 \| M-12 \| "20% TEST / 80% DEV (five folds)" \| `splits_v1` is unchanged (R-DRAFT:52). A validation set of 10% of subjects is added inside the training… | \| 52 \| M-12 \| "20% TEST / 80% DEV (five folds)" \| `splits_v1` is unchanged (R-DRAFT:52). A validation set of 10% of subjects is added inside the training… |
| `phase6_tripod_reconciliation.md` | 101 | c_identifiers | \| 71 \| O-7 \| "All seeds fixed and recorded" \| Seed ⟨eight-digit draft seed⟩ (R-DRAFT:54, 64). Full precision on Apple MPS, hardware recorded with every r… | \| 71 \| O-7 \| "All seeds fixed and recorded" \| A seed of its own (R-DRAFT:54, 64). Full precision on Apple MPS, hardware recorded with every run (R-DRAFT:… |
| `phase6_tripod_reconciliation.md` | 161 | e_small_counts (7 rows below this header) | \| \| Count \| | \| \| Checklist rows or statements \| |
| `aim1a_results_draft.md` | 90 | d1_deid_marks | \| 1 \| ⟦ADJ⟧ Of the 400 sampled charts, ⟨underscore blank⟩ were adjudicated; ⟨underscore blank⟩ were resolved after disagreement and ⟨underscore blank⟩ rema… | \| 1 \| ⟦ADJ⟧ Of the 400 sampled charts, […] were adjudicated; […] were resolved after disagreement and […] remained unresolved. \| No \| |
| `aim1a_results_draft.md` | 91 | d1_deid_marks | \| 2 \| ⟦ADJ⟧ Reviewers judged steatosis definite or probable in ⟨underscore blank⟩ of 80, ⟨underscore blank⟩ of 150, ⟨underscore blank⟩ of 70 and ⟨underscor… | \| 2 \| ⟦ADJ⟧ Reviewers judged steatosis definite or probable in […] of 80, […] of 150, […] of 70 and […] of 100 charts in the four cells. \| Yes, the cell a… |
| `aim1a_results_draft.md` | 92 | d1_deid_marks | \| 3 \| ⟦ADJ⟧ **Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was ⟨underscore… | \| 3 \| ⟦ADJ⟧ **Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was […]% (95% C… |
| `aim1a_results_draft.md` | 93 | d1_deid_marks | \| 4 \| ⟦ADJ⟧ The note rule's positive predictive value was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩). \| No. It does not involve the co… | \| 4 \| ⟦ADJ⟧ The note rule's positive predictive value was […]% ([…] to […]). \| No. It does not involve the code axis \| |
| `aim1a_results_draft.md` | 94 | d1_deid_marks | \| 5 \| ⟦ADJ⟧ The note rule's sensitivity was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩). \| No, for the same reason \| | \| 5 \| ⟦ADJ⟧ The note rule's sensitivity was […]% ([…] to […]). \| No, for the same reason \| |
| `aim1a_results_draft.md` | 95 | d1_deid_marks | \| 6 \| ⟦ADJ⟧ The diagnosis codes' positive predictive value was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩). \| Yes \| | \| 6 \| ⟦ADJ⟧ The diagnosis codes' positive predictive value was […]% ([…] to […]). \| Yes \| |
| `aim1a_results_draft.md` | 96 | d1_deid_marks | \| 7 \| ⟦ADJ⟧ ⟨underscore blank⟩ code−/note− charts were adjudicated positive; the cell's prevalence is at most ⟨underscore blank⟩% with 95% confidence. \| Y… | \| 7 \| ⟦ADJ⟧ […] code−/note− charts were adjudicated positive; the cell's prevalence is at most […]% with 95% confidence. \| Yes, slightly: with drop the re… |
| `aim1a_results_draft.md` | 97 | d1_deid_marks | \| 8 \| ⟦ADJ⟧ Results with "insufficient information" excluded and counted negative were ⟨underscore blank⟩% and ⟨underscore blank⟩%. \| Yes, as the headline \| | \| 8 \| ⟦ADJ⟧ Results with "insufficient information" excluded and counted negative were […]% and […]%. \| Yes, as the headline \| |
| `aim1a_results_draft.md` | 98 | d1_deid_marks | \| 9 \| ⟦ADJ⟧ Agreement between reviewers on the 100 double-reviewed charts: kappa ⟨underscore blank⟩ (binary), ⟨underscore blank⟩ (four levels, weighted). \… | \| 9 \| ⟦ADJ⟧ Agreement between reviewers on the 100 double-reviewed charts: kappa […] (binary), […] (four levels, weighted). \| No \| |
| `aim1a_results_draft.md` | 99 | d1_deid_marks | \| 10 \| ⟦ADJ⟧ Reviewers spent a median of ⟨underscore blank⟩ minutes per chart. \| No \| | \| 10 \| ⟦ADJ⟧ Reviewers spent a median of […] minutes per chart. \| No \| |
| `aim1a_results_draft.md` | 100 | d1_deid_marks | \| 11 \| ⟦ADJ⟧ By subgroup, the adjudicated share with no code was ⟨underscore blank⟩ (each stratum with at least 11 adjudicated charts). \| Yes, as the head… | \| 11 \| ⟦ADJ⟧ By subgroup, the adjudicated share with no code was […] (each stratum with at least 11 adjudicated charts). \| Yes, as the headline \| |
| `aim1a_results_draft.md` | 101 | d1_deid_marks | \| 12 \| ⟦ADJ⟧ Under the steatotic liver disease subclassification, ⟨underscore blank⟩ of adjudicated-positive charts met ⟨underscore blank⟩. \| No \| | \| 12 \| ⟦ADJ⟧ Under the steatotic liver disease subclassification, […] of adjudicated-positive charts met […]. \| No \| |
| `scripts/phase5_render.py` | 160 | d1_deid_marks |     ("Of the 400 sampled charts, ⟨underscore blank⟩ were adjudicated; ⟨underscore blank⟩ were resolved after disagreement and ⟨underscore blank⟩ remained unr… |     ("Of the 400 sampled charts, […] were adjudicated; […] were resolved after disagreement and […] remained unresolved.", "No"), |
| `scripts/phase5_render.py` | 161 | d1_deid_marks |     ("Reviewers judged steatosis definite or probable in ⟨underscore blank⟩ of 80, ⟨underscore blank⟩ of 150, ⟨underscore blank⟩ of 70 and ⟨underscore blank⟩… |     ("Reviewers judged steatosis definite or probable in […] of 80, […] of 150, […] of 70 and […] of 100 charts in the four cells.", "Yes, the cell a chart i… |
| `scripts/phase5_render.py` | 162 | d1_deid_marks |     ("**Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was ⟨underscore blank⟩%… |     ("**Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was […]% (95% CI […] to… |
| `scripts/phase5_render.py` | 164 | d1_deid_marks |     ("The note rule's positive predictive value was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩).", "No. It does not involve the code axis"), |     ("The note rule's positive predictive value was […]% ([…] to […]).", "No. It does not involve the code axis"), |
| `scripts/phase5_render.py` | 165 | d1_deid_marks |     ("The note rule's sensitivity was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩).", "No, for the same reason"), |     ("The note rule's sensitivity was […]% ([…] to […]).", "No, for the same reason"), |
| `scripts/phase5_render.py` | 166 | d1_deid_marks |     ("The diagnosis codes' positive predictive value was ⟨underscore blank⟩% (⟨underscore blank⟩ to ⟨underscore blank⟩).", "Yes"), |     ("The diagnosis codes' positive predictive value was […]% ([…] to […]).", "Yes"), |
| `scripts/phase5_render.py` | 167 | d1_deid_marks |     ("⟨underscore blank⟩ code−/note− charts were adjudicated positive; the cell's prevalence is at most ⟨underscore blank⟩% with 95% confidence.", "Yes, slig… |     ("[…] code−/note− charts were adjudicated positive; the cell's prevalence is at most […]% with 95% confidence.", "Yes, slightly: with drop the reporting … |
| `scripts/phase5_render.py` | 168 | d1_deid_marks |     ("Results with \"insufficient information\" excluded and counted negative were ⟨underscore blank⟩% and ⟨underscore blank⟩%.", "Yes, as the headline"), |     ("Results with \"insufficient information\" excluded and counted negative were […]% and […]%.", "Yes, as the headline"), |
| `scripts/phase5_render.py` | 169 | d1_deid_marks |     ("Agreement between reviewers on the 100 double-reviewed charts: kappa ⟨underscore blank⟩ (binary), ⟨underscore blank⟩ (four levels, weighted).", "No"), |     ("Agreement between reviewers on the 100 double-reviewed charts: kappa […] (binary), […] (four levels, weighted).", "No"), |
| `scripts/phase5_render.py` | 170 | d1_deid_marks |     ("Reviewers spent a median of ⟨underscore blank⟩ minutes per chart.", "No"), |     ("Reviewers spent a median of […] minutes per chart.", "No"), |
| `scripts/phase5_render.py` | 171 | d1_deid_marks |     ("By subgroup, the adjudicated share with no code was ⟨underscore blank⟩ (each stratum with at least 11 adjudicated charts).", "Yes, as the headline"), |     ("By subgroup, the adjudicated share with no code was […] (each stratum with at least 11 adjudicated charts).", "Yes, as the headline"), |
| `scripts/phase5_render.py` | 172 | d1_deid_marks |     ("Under the steatotic liver disease subclassification, ⟨underscore blank⟩ of adjudicated-positive charts met ⟨underscore blank⟩.", "No"), |     ("Under the steatotic liver disease subclassification, […] of adjudicated-positive charts met […].", "No"), |
| `phase7_reviewer_machinery.md` | 34 | d1_deid_marks | - Offered or not: ⟨underscore blank⟩ | - Offered or not: [to fill] |
| `phase7_reviewer_machinery.md` | 35 | d1_deid_marks | - On which paper or papers: ⟨underscore blank⟩ | - On which paper or papers: [to fill] |
| `phase7_reviewer_machinery.md` | 36 | d1_deid_marks | - Conditions (what a reviewer must do to qualify): ⟨underscore blank⟩ | - Conditions (what a reviewer must do to qualify): [to fill] |
| `phase7_reviewer_machinery.md` | 37 | d1_deid_marks | - Position or order, if stated in advance: ⟨underscore blank⟩ | - Position or order, if stated in advance: [to fill] |
| `phase7_reviewer_machinery.md` | 38 | d1_deid_marks | - What happens if a reviewer stops part-way: ⟨underscore blank⟩ | - What happens if a reviewer stops part-way: [to fill] |
| `phase7_reviewer_machinery.md` | 41 | d1_deid_marks | - Hours asked of each reviewer (the page currently estimates these; confirm or replace): ⟨underscore blank⟩ | - Hours asked of each reviewer (the page currently estimates these; confirm or replace): [to fill] |
| `phase7_reviewer_machinery.md` | 42 | d1_deid_marks | - Calendar window, start and end: ⟨underscore blank⟩ | - Calendar window, start and end: [to fill] |
| `phase7_reviewer_machinery.md` | 43 | d1_deid_marks | - Practice set and calibration meeting, when: ⟨underscore blank⟩ | - Practice set and calibration meeting, when: [to fill] |
| `phase7_reviewer_machinery.md` | 44 | d1_deid_marks | - Consensus or third-reader time for disagreements, if any: ⟨underscore blank⟩ | - Consensus or third-reader time for disagreements, if any: [to fill] |
| `phase7_reviewer_machinery.md` | 47 | d1_deid_marks | - Who arranges and pays for credentialing and training: ⟨underscore blank⟩ | - Who arranges and pays for credentialing and training: [to fill] |
| `phase7_reviewer_machinery.md` | 48 | d1_deid_marks | - How packets reach the reviewer and where they may be kept: ⟨underscore blank⟩ | - How packets reach the reviewer and where they may be kept: [to fill] |
| `phase7_reviewer_machinery.md` | 49 | d1_deid_marks | - What the reviewer must do with packets and forms afterwards: ⟨underscore blank⟩ | - What the reviewer must do with packets and forms afterwards: [to fill] |
| `phase7_reviewer_machinery.md` | 50 | d1_deid_marks | - Who the reviewer contacts about access problems: ⟨underscore blank⟩ | - Who the reviewer contacts about access problems: [to fill] |
| `phase7_reviewer_machinery.md` | 53 | d1_deid_marks | - How a reviewer who is not an author is acknowledged: ⟨underscore blank⟩ | - How a reviewer who is not an author is acknowledged: [to fill] |
| `phase7_reviewer_machinery.md` | 54 | d1_deid_marks | - Whether a reviewer may decline to be named: ⟨underscore blank⟩ | - Whether a reviewer may decline to be named: [to fill] |
| `phase7_reviewer_machinery.md` | 56 | d1_deid_marks | **Anything offered that is none of the four** (left for you to add or strike): ⟨underscore blank⟩ | **Anything offered that is none of the four** (left for you to add or strike): [to fill] |
| `phase6_references_literature_scope.md` | 82 | d3_sentence_windows | - What it leaves as a limitation: patients seen ⟨five words matching an extractor sentence⟩ are not represented, and admissions that arrived through it are p… | - What it leaves as a limitation: patients whom the emergency department sends home without admission are not represented, and admissions that arrived throug… |

## 2.4 Full gate over all three runs

`scripts/full_gate.py` runs the real gate on a temporary index: every check, with (g) including the lock records. **All 8 checks pass over 123 files** (`results/phase2_full_gate.json`, per file). The real index was unchanged.

**Left out, as belonging to none of the three runs:**
- `docs/run_2026-11-29/`
- `scripts/llm_timing_test.py`
- `docs/adjudication/criteria_revision_proposal.md`

**One fix of this run's own.** On its first pass, the gate flagged this run's own fix script, which carried the reworded words. That step now works by word position. It was verified to reproduce the applied line.
