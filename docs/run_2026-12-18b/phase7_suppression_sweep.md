# Phase 7.1: small-count sweep of the tracked docs (run_2026-12-18b)

**Scope.** Every file listed by `git ls-files docs/` (147 tracked markdown and JSON files), as committed at HEAD. The same commits are on the public branch: `origin/run/2026-09-19` is an ancestor of HEAD, and none of the files flagged here differs between the two. Three flagged files also have uncommitted edits by another phase of this run (`manuscript_methods_draft.md`, `manuscript_results_skeleton.md`, `predefinition_descriptives.md`). Those edits do not touch the flagged lines, and this sweep reads the committed text.

**Method.**
- **Mechanical pass.** `docs/run_2026-12-18b/scripts/phase7_suppression_sweep.py` reads tracked docs only and never prints or stores a value. Its findings (file, location and kind, with no values) are in `docs/run_2026-12-18b/results/phase7_sweep_findings.json`. It looks for:
  - **(a)** hidden or `<11` cells fixed by row/column totals, Table 1 block margins, before/after pairs, complements, nested rows, parts-sum, linked cross-tabs, and a cross-file linear system per stratum variable. That system uses the 2×2 cells (A–D), the stratum n, the Table 1 code-positive and code-negative columns, the recovery and corroboration shares, and the prose "Analysable" lists. A cell counts as fixed when its unit vector lies in the row space of the published equations; propagation and share-interval inversion are also applied.
  - **(b)** percentages over a published n where every count consistent with the printed rounding (or its complement) is 1–10. It also flags two shares over the same n whose difference fixes a moved count of 1–10.
  - **(c)** plain counts of 1–10 in count positions.
- **Reading pass.** Every review lead was judged by reading, and the prose was scanned for number pairs that differ by 1–10.
- **Labels.** "Recoverable" means the value is fixed exactly. "Narrowed" means every value consistent with the published numbers is 1–10. "Probable" means the value is fixed only if an assumption holds that the doc does not state; the assumption is named in the row.

**No recovered value appears in this file, in the findings JSON or in the corrected copies.** Rows describe the arithmetic in words only.

## Findings

Public column: the result of `git log origin/run/2026-09-19 -1 --format=%h -- <path>`. A hash means the file, with the content described, is already in public history.

| # | file | line or JSON key path | pattern | how the recovery works | public |
| --: | --- | --- | :-: | --- | --- |
| 1 | `docs/sensitivity_5719.md` (**F-01**) | lines 46–47 (allocation table, code+/note− and code−/note− rows) | a | Revised n minus current n is the number of sampled charts that would change cell, which the page itself gives only as a range of 1–10. The public cell total divided by the revised weight gives the revised n again. | 3234290 |
| 2 | `docs/run_2026-09-19/results/sens_5719.json` (**F-01**) | `sample/revised_allocation_if_dropped/{code+/note-, code-/note-}`, `sample/revised_weights_if_dropped/{code+/note-, code-/note-}` | a | Same as row 1, from the JSON fields. | 3234290 |
| 3 | `docs/sensitivity_5719.md` | line 12 | a | "Admissions carrying 571.9 at all" minus the "solely through 571.9" count on line 11 is the number of admissions carrying 571.9 together with another MASLD code. That number is 1–10 and is not written anywhere. | 3234290 |
| 4 | `docs/run_2026-09-19/results/sens_5719.json` | `any_5719_admissions` (against `solely_5719_admissions`) | a | Same as row 3. | 3234290 |
| 5 | `docs/tables/table1.md` | lines 37–40, 42–43, 58, 61–70, 73, 75–77, 104–105 | a | The code-positive cell is printed `<11*`, but both the Overall and code-negative columns are exact. Overall minus code-negative gives it back. The code-positive column also sums to the 5,740 block margin. | 52ea038 |
| 6 | `docs/tables/table1.md` | line 114 (ICD era "Both") | a | The `<11*` cell is the block margin (5,740 / 368,252 / 373,992) less the other published rows of that block. | 52ea038 |
| 7 | `docs/tables/clean/table1.md` | same lines as rows 5–6 | a | Same as rows 5–6. | 44325e5 |
| 8 | `docs/aim1c_level1.md` | lines 28–29, 45–51, 138–140, 196–212, 218 (race, insurance, language 2×2 rows) | a | Several published equations together fix the `<11` and `withheld` cells: A+C equals the Table 1 code-positive count, B+D equals the Table 1 code-negative count, A+B+C+D is the stratum n, and the results skeleton prints A and the two shares. `aim1a_crosstab.md` line 128 prints B. For exhaustive variables, the column totals (A 5,027, B 22,799, C 713, D 345,453) close the system. This gives 46 cells: race 6 small and 8 withheld, insurance 2 and 6, language 11 and 13. | 3234290 |
| 9 | `docs/run_2026-09-19/results/aim1c_level1.json` | `strata/{race,insurance,language}/<stratum>/{A,B,C,D}` | a | Same system as row 8, with the same 46 cells. | 3234290 |
| 10 | `docs/tables/aim1c_level1_race.md` | lines 20–21, 37–43 | a | Same system as row 8 (14 cells: 6 small, 8 withheld). | 3234290 |
| 11 | `docs/tables/aim1c_level1_insurance.md` | lines 14–16 | a | Same system as row 8 (8 cells: 2 small, 6 withheld). | 3234290 |
| 12 | `docs/tables/aim1c_level1_language.md` | lines 14–17, 20–27, 29–30, 36 | a | Same system as row 8 (24 cells: 11 small, 13 withheld). | 3234290 |
| 13 | `docs/aim1a_crosstab.md` | lines 95–119, 138–139 (race and insurance tables), line 128 (Analysable list) | a | The Analysable list gives the exact code−/note+ count for strata whose other cells are hidden. With the stratum n and the Table 1 columns, it fixes 16 cells (6 small, 10 withheld). | 3234290 |
| 14 | `docs/manuscript_results_skeleton.md` | lines 111–112, 125–126, 156–159 | a | Prints A and the corroboration share A÷(A+C) for strata whose C is `<11`. Inverting the share, or taking the Table 1 code-positive count minus A, gives C (7 cells). The level-1 files withhold these A values and shares; this file publishes them. | a865907 |
| 15 | `docs/run_2026-11-10/results/diag_unclear_audit.json` | `tables/gemma old prompt (rows) vs new prompt (columns)/*`, `tables/model-assigned topic x NEW-prompt answer/All/*` | a | The old-prompt answer totals published in the ten other tables fix this table's row totals. The new-prompt answer totals are shared with the NEW-topic table's All row. Subtracting through these linked margins fixes 11 cells (5 small, 6 withheld). | 1791757 |
| 16 | `docs/run_2026-11-10/results/diag_cap_sweep.json` | `rows/60` and `rows/62` `cap_80` (overall); `rows/68` and `rows/70` `cap_40` (cell B); `rows/76` and `rows/78` `cap_80` (cell D); and the % rows beside them | a | The row of admissions reaching the cap and the row of those exceeding it are both exact. Their difference is a count of 1–10. | 1791757 |
| 17 | `docs/run_2026-11-10/results/fib4_by_cell.json` | `analyses/sens2_last_result/{B,D}/computable/x` | a | The three parts listed under it sum to x. x less the two exact parts gives the part written `<11`. | 1e314d8 |
| 18 | `docs/run_2026-10-27/results/llm_review_preliminary.json` | `pilot_dev/rerun_identical` | a | The pilot n minus the identical-on-rerun count is a count of 1–10. | 5ead665 |
| 19 | `docs/run_2026-10-27/results/llm_review_preliminary.json` | `pilot_dev/v3_answers/UNCLEAR` | a (probable) | If YES, NO and UNCLEAR are the only answers, the pilot n less the two exact answers gives the `<11` one. The file does not say the three are exhaustive. | 5ead665 |
| 20 | `docs/llm_review_preliminary.md` | line 53 | a | The rerun identity is written as k/n. n minus k is a count of 1–10. | 5ead665 |
| 21 | `docs/adjudication/packet_specification.md` | line 84 (ICD-10-shaped hit total), lines 106–107 | a (probable) | The two token rows add up to the ICD-10-shaped total on line 84. The total less the exact B32 row gives the B22 row written `<11`. These are token hits in packets, not persons, but the page applies the rule to them. | eeed2a9 |
| 22 | `docs/run_2026-09-19/results/packet_dryrun.json` | `leak_checks/matched_tokens_structured_excl_values/icd10-shaped: B32 (section 5)` and `…B22…` | a (probable) | Same as row 21. | eeed2a9 |
| 23 | `docs/fatty_trigger_diagnostic.md` | line 369 (class a hits), line 373 (class a phrase list) | a (probable) | The class a total less the listed phrase counts gives the one phrase written `<11`, if the list is complete. The list's sum is consistent with that. The class c list does not add up to its total, so completeness is not certain. These are phrase hits, not persons, but the page applies the rule to them. | 3234290 |
| 24 | `docs/run_2026-09-19/results/cohort_flow.json` | `window_framing/anchor_year_groups/2020 - 2022` against `window_framing/removed_with_anchor_2020_2022` | a | Group size minus the number removed from that group is the number of anchor-2020–2022 admissions retained, a count of 1–10. `removed_with_anchor_before_2020` gives the removed figure back from the public note-restriction total. | 816215b |
| 25 | `docs/aim1a_loose_ends.md` | line 52 | a | Same as row 24, from the prose ("… in that group, of which … are removed"). | 816215b |
| 26 | `docs/manuscript_methods_draft.md` | line 36 | a | Same as row 24. The earlier-groups figure in the same sentence plus the public 171,505 gives the removed count. | 646a027 |
| 27 | `docs/run_2026-09-19/phase10_drafts_notes.md` | line 96 | a | Same as row 24. | a9e26da |
| 28 | `docs/run_2026-09-19/RUN_LOG.md` | lines 88, 185 | a (narrowed) | Gives the size of the `table0.md` subtotal discrepancy. With `table0.md`'s figure and the group size, the retained count narrows to two values, both 1–10. | a9e26da |
| 29 | `docs/run_2026-09-19/results/packet_feasibility.json` (**F-02**) | `sample_by_cell/{A,B,C,D}/{availability_pct, labs_present_pct_hadm_linked, labs_present_pct_in_admission}/*` (33 fields), `training_overall/…` practice-set fields (30 fields) | b | A percentage over a cell's n (80/150/70/100) or the 20-chart practice n. The charts with, or without, the item number 1–10. | eeed2a9 |
| 30 | `docs/run_2026-09-19/results/packet_feasibility.json` (**F-02**) | `sample_by_cell/A/reading_burden/discharge_notes_per_admission/{total, mean}`, `training_overall/reading_burden/discharge_notes_per_admission/{total, mean}` | b | A per-chart 0/1 measure, so the total is a count of charts. n minus the total is the number without a discharge summary, 1–10. | eeed2a9 |
| 31 | `docs/adjudication/packet_specification.md` (**F-02**) | lines 24–34, 40–49 (20 cells) | b | Same percentages as row 29, rendered over the column n. | eeed2a9 |
| 32 | `docs/aim1c_level1.md` | lines 122, 125, 162, 263–280 (31 cells) | b | Measurement-availability and "unascertainable on all" percentages over the stratum n printed beside them. The admissions with, or without, the measure number 1–10. | 3234290 |
| 33 | `docs/run_2026-09-19/results/aim1c_level1.json` | `strata/{insurance,language,race}/<i>/mech/*_pct` (31 fields) | b | Same as row 32. | 3234290 |
| 34 | `docs/tables/aim1c_level1_insurance.md` | line 38 (4 cells) | b | Same as row 32. | 3234290 |
| 35 | `docs/tables/aim1c_level1_language.md` | lines 81–98 (25 cells) | b | Same as row 32. | 3234290 |
| 36 | `docs/tables/aim1c_level1_race.md` | lines 114, 117 (2 cells) | b | Same as row 32. | 3234290 |
| 37 | `docs/run_2026-09-19/results/avail_windows.json` | `windows/{90/30,365/30}/by_{race,insurance}/<stratum>/<measure>/pct` | b | A percentage over the stratum n. 26 fields are recoverable and 2 narrowed. | 816215b |
| 38 | `docs/run_2026-09-19/results/avail_windows.json` | the same `pct` fields, paired across the two windows; `smd_vs_rest` beside them; `max_abs_smd_comparison/*` | b | Two shares over the same n whose difference fixes a moved count of 1–10: 47 pairs recoverable, 9 narrowed. A one-versus-rest SMD over a published n inverts to the share it was built from, and so does a maximum \|SMD\| that belongs to such a stratum (this last part was judged by reading). | 816215b |
| 39 | `docs/aim1a_loose_ends.md` | line 79 ("No charge" row); lines 62–68 (maximum \|SMD\| cells) | b | A percentage over the row n of 73, and five window-to-window shifts over that n. The maximum \|SMD\| cells repeat the `avail_windows.json` values of row 38. | 816215b |
| 40 | `docs/predefinition_descriptives.md` | lines 336, 369 (recoverable); line 335 (narrowed) | b | The "unascertainable on all" percentage over the row n is a count of 1–10. The row's "none" percentage then also fixes its complement. | 439801c |
| 41 | `docs/aim1a_crosstab.md` | line 144 | c | Count for "No charge" written as 1–10 in a count position. | 3234290 |
| 42 | `docs/sld_subclassification.md` | line 95 (Unclassifiable, code+/note+); line 93 (ALD) is its complement | c | Count of 1–10 written in a count cell. Once it is hidden, the row and column totals would give it back unless a second cell in each line is hidden. | 4312935 |

### Totals

| | rows | values flagged by the script (recoverable / narrowed) | values added by reading |
| --- | --: | --: | --- |
| pattern a | 28 (incl. F-01: 2 rows) | 253 / 0 | 12 (rows 3–4 and 19–28) |
| pattern b | 12 (incl. F-02: 3 rows) | 259 / 12 | maximum \|SMD\| fields (rows 38–39) |
| pattern c | 2 | — | 2 |
| **all** | **42** | **512 / 12** | |

- **Affected files:** 28. All 28 are on `origin/run/2026-09-19`, and the public versions equal HEAD for every one. **Rows already in public history: 42 of 42.**
- The script's counts overlap across files: the same stratum cell is counted in each file that prints it.

## Corrected copies

These are in `docs/run_2026-12-18b/suppression_corrected/<same path>`, one per affected file (28 copies, 512 values changed). `suppression_corrected/MANIFEST.md` lists each copy, its original, the SHA-256 of the committed text it was made from, and the count of values changed. The copies were made by `docs/run_2026-12-18b/scripts/phase7_make_corrected.py` from `git show HEAD:<path>`, and the originals were not edited.

**What the copies do:**
- **Markdown:** small cells read `<11`, complements read `withheld`, small-denominator percentages read `<11 charts`, `<11 adm.` or `all but <11`, and each changed table gets a one-line footnote.
- **JSON:** the structure is kept, and changed values read `"<11"` or `"suppressed"`.

**Check.** Re-running the sweep with the copies overlaid gives `docs/run_2026-12-18b/results/phase7_sweep_findings_after_correction.json`: no small cell is recoverable or narrowed in any file. Three leads remain, all in `diag_unclear_audit.json` (old×new table: the NO row total, its NO/NO cell and the YES row total). They are complementary cells, not small ones, and are derivable because the old-prompt totals appear in ten other tables of the same file. The small cells in that table stay underdetermined (two free unknowns).

## Not counted as counts (excluded, with reason)

- **Seeds, years, dates, line numbers, version and section numbers.** These are identifiers, not counts.
- **Model counts, replicate and bootstrap counts, shard counts, hyperparameters.** These describe the analysis, not people.
- **Design and scenario parameters:**
  - the sample allocation 80/150/70/100;
  - the reviewer split 48/96/40/66 and the double-review 100;
  - the 20-chart training set size;
  - `pilot_packets.json` `allocation_design/*`;
  - the simulation scenarios in `aim1a_precision_forecast`.
- **`aim1a_precision_forecast.json` `unit_test_targets/*`.** These are synthetic test inputs.
- **Percentages of non-person quantities.** These include coverage by year or shard, token shares, characters per chart and agreement statistics.
- **Medians, quantiles and maxima of per-chart distributions, and per-chart report or token counts.** These are not counts of charts.
- **Reference, registry and reviewer counts, `seq_num` bins and the zero cells of `fatty_trigger_diagnostic.md`.** Zero is not 1–10.
- **Admissions-versus-subjects differences.** Examples are 373,992 / 161,119, and the solely-571.9 admissions and subjects on `sensitivity_5719.md` line 11 / `RUN_LOG.md` line 84. These are different units, so they are not treated as a count; see "Not settled".
- **Not recoverable when checked:**
  - `context_agreement`, `carryover_check`, `later_outcomes`, `cleaning_spec`, `cleaning_execution`, `corpus_exploration`, `pilot_packets`, `note_coverage`, `analysis_population`;
  - `icd_era` (narrowed only, and the doc states the reason);
  - the other cells of `diag_cap_sweep`;
  - the hierarchical-fusion DEV/TEST positives (only the sum of the hidden cells is fixed, not each value);
  - the primary-definition 571.9 2×2 on `RUN_LOG.md` line 84 (every difference from the primary 2×2 is 11 or more).

## Not settled

- **`docs/aim1c_llm_level1.md`, coded-group LLM-by-rule 2×2.** The E1 and E2 shares narrow it to two candidate tables, but not to one. It is not listed as a finding and has no corrected copy.
- **Bootstrap confidence intervals and SMD-based coding rates were not inverted.** A percentile CI over a small cell could narrow it further.
- **Rows 19, 21–23 are "probable".** Each depends on an assumption the doc does not state:
  - row 19: the three answers are exhaustive;
  - row 23: the phrase list is complete;
  - rows 21–23: the counts are hit counts, not persons.
  Corrected copies were made for them anyway.
- **Rows 24–28.** The docs describe this as a discrepancy in a subtotal, and the anchor-group table of the results skeleton shows no note-positive admissions in that group. Whether the retained admissions are real or an artefact of the recount could not be settled from the tracked docs.
- **The 42,412 vs 42,414 subtotal difference** (`table0.md`, `analysis_population.md` vs `cohort_flow.json`). Both figures describe the same group, so the difference was judged a documentation discrepancy, not a count of people.
- **Solely-571.9 admissions vs subjects** (`sensitivity_5719.md` line 11; `RUN_LOG.md` line 84; `DECISIONS_FOR_KYLE.md` line 11). The difference counts extra admissions by repeat subjects. It was not counted as a disclosure.
