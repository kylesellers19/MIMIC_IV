# D-01 · Keep or drop ICD-9 571.9 — decision memo (run_2026-12-18, Phase 1)

Options only. No preferred answer. Numbers: `docs/sensitivity_5719_v2.md`, read from `docs/run_2026-12-18/results/phase1_domain_5719.json`. The decision is Kyle's and is not made here.

## What changed since September

- September's page (`docs/sensitivity_5719.md`) said the decision had to precede adjudication because dropping the code would change the sampling weights.
- That rested on a table that recomputed weights as new population ÷ new sample size, as if the 400 charts had been drawn under the 571.9-removed cells. They were not.
- Treated as a domain of the sample that was actually drawn, dropping the code changes no weight. Each chart keeps its design weight and is only counted in a different cell.
- So the weights no longer force the order of events. What is left of D-01 is a choice of label (which code set is primary) and when that choice is dated.

## The two options

| | Keep 571.9 | Drop 571.9 |
| --- | --- | --- |
| **Code-positive admissions** | 5,740 | 5,700 (40 admissions, 38 subjects, are positive solely through 571.9) |
| **2×2, definition (b)** | A 5,027 · B 22,799 · C 713 · D 345,453 | A 5,015 · B 22,811 · C 685 · D 345,481 |
| **Recovery share (b)** | 81.93% (81.22–82.66) | 81.98% (81.26–82.69); difference +0.05 points (0.02–0.07) |
| **Corroboration share (b)** | 87.58% (86.61–88.55) | 87.98% (87.06–88.94); difference +0.40 points (0.26–0.60) |
| **2×2, definitions (a), (c), (d)** | as published | cannot be published exactly (the count that moves out of cell A is below 11); recovery rises by at most 0.05 points and corroboration by 0.41 to 0.58 points in each |
| **Sampled charts that change cell** | none | A→B: 0. C→D: <11 |
| **Design weights** | unchanged | unchanged (domain approach) |
| **Reporting cells vs design strata** | the same thing | no longer the same: code−/note− holds 100 charts at weight 3,454.53 and fewer than 11 at weight 10.19 |
| **Charts redrawn, packets, reviewer assignment** | no change | no change |
| **Note-rule PPV and sensitivity (after adjudication)** | — | identical to Keep; neither involves the code axis |
| **Under-capture (after adjudication)** | — | higher than under Keep by at most 0.23 to 0.46 points with this sample; 0.02 to 0.05 points per reclassified chart adjudicated positive |
| **Estimator code** | `scripts/aim1a_estimator.py` computes the primary as written | needs chart-level weights and a domain indicator before it can compute the primary (`scripts/aim1a_estimator.py:365` takes one weight per cell) |
| **Analysis plan** | no amendment; removal stays sensitivity S7 | an amendment that makes the removal primary and the current set the sensitivity analysis; `sql/masld_coded.sql` holds the pre-specified set and is frozen |
| **Tables that use code status** | no change | recomputed or relabelled: the 2×2 in four variants, Aim 1c level 1 (its 571.9-removed column already exists, S12), the 10 November tables that carry an S7 column, the code-negative subset metrics of Aim 1b |
| **Locked files** | untouched | untouched: the sample, the splits, the locked predictions and the language-model lock do not depend on the code set |

## What the manuscript can claim under each

**Keep.**
- The code set is the one fixed in `sql/masld_coded.sql` before any result existed.
- It departs from the 2021 consensus table, which does not list 571.9. The methods have to state the departure and give a reason (`docs/manuscript_methods_draft.md:67` is the open paragraph).
- The removal is reported as a sensitivity analysis: population shares now, adjudicated estimates after review once the estimator can take a domain.

**Drop.**
- The code set matches the 2021 consensus table.
- The primary code set would not be the one fixed before results. Both versions of the computable-stage 2×2 have been known since 19 September, so the change is made with those numbers seen. The manuscript would say so.
- Whether the change also post-dates adjudicated results depends on when the amendment is committed. Before review starts: the adjudicated primary is still specified in advance. After: it is a post-hoc change of primary and reported as one.
- The 12 admissions that move from A to B in the population have no sampled chart. The methods would state that the sample was stratified on the earlier cells.

## What each option blocks

| | Keep | Drop |
| --- | --- | --- |
| Start of adjudication | not blocked by the weights | not blocked by the weights |
| Before the primary estimate can be computed | nothing | the estimator change, with tests |
| Before any registration text is final | the methods sentence justifying the inclusion | the plan amendment, and its date relative to review |
| Documents that say D-01 blocks adjudication | would need correcting under either option | would need correcting under either option |

Those documents are listed at the end of `docs/sensitivity_5719_v2.md`. None was edited by this run.

## A third state: decide later

Leaving D-01 open while adjudication proceeds is now possible on statistical grounds.

- What it changes: nothing in the sample, the packets or the weights.
- What it costs: the plan as it stands (current set primary, removal as S7) remains the record. A later switch to Drop as primary would be dated after review began and would be reported that way.
- What it blocks: nothing in adjudication. The `[PENDING researcher decision D-01]` placeholder in the methods stays.

## Not part of this decision

- Whether to correct the September page and the lines that repeat its reasoning. This run added v2 beside it and edited nothing else.
- A separate finding about what September's table discloses is in `docs/run_2026-12-18/BLOCKERS.md` (F-01).
