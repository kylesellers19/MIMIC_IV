# Final report — run_2026-12-18

Unattended run of Kyle's prompt of 2026-12-18. Eight phases, documents only. **Nothing is committed or pushed.** No protocol decision was made: D-01, registration and decisions 2–5 of amendment (r) are open, as they were. `docs/analysis_plan_prespecified.md`, the frozen rule, `sql/` and the lock records were not edited; the frozen files hash the same at the end as at the start (section 5).

---

## 1. What each phase produced

| Phase | Produced | Path |
| --- | --- | --- |
| 1 · D-01 (571.9) | The 571.9 estimate redone as a domain estimate (design weights kept, charts reclassified). Shares both ways for the four definitions with the subject-cluster bootstrap. | `docs/sensitivity_5719_v2.md` |
| | Decision memo: keep, drop, decide later; what each changes in the 2×2, the sample and the claims. No preferred answer. | `docs/run_2026-12-18/D-01_decision_memo.md` |
| | Computation, its results file, the renderer. | `docs/run_2026-12-18/scripts/phase1_domain_estimate.py`; `results/phase1_domain_5719.json`; `scripts/phase1_render.py` |
| 2 · Registration | Dated inventory of what has and has not been computed. | `docs/run_2026-12-18/phase2_inventory.md` |
| | Every timing sentence in the methods draft and the reference standard, quoted, with whether it is true today. | `docs/run_2026-12-18/phase2_candidate_lines.md` |
| | Tag comparison, three registration texts with hashes and tags, lines to change under each, what remains of D-05. | `docs/run_2026-12-18/phase2_registration.md` |
| 3 · Amendment (r) | One-page sheet for decisions 2–5, with the wall-clock refreshed. | `docs/run_2026-12-18/amendment_r_decision_sheet.md` |
| 4 · Aim 1b audit | Read-only audit of the four items, with file and line references. | `docs/run_2026-12-18/phase4_aim1b_prespec_audit.md` |
| 5 · Aim 1a results | Draft of the computable-stage results, every number traced, both values where D-01 applies, adjudication-dependent sentences flagged. | `docs/run_2026-12-18/aim1a_results_draft.md` (renderer: `scripts/phase5_render.py`) |
| 6 · References, literature, scope | Memo on R12, R16, R22; the four new papers; the MIMIC-IV-ED sentence in both forms. | `docs/run_2026-12-18/phase6_references_literature_scope.md` |
| | Four entries added as unverified (R24–R27). | `docs/references/registry.yaml` (the one tracked file changed) |
| | TRIPOD+AI checklist against the plan, stale rows by line. | `docs/run_2026-12-18/phase6_tripod_reconciliation.md` |
| 7 · Reviewer machinery | Dry-run counts, N-08 empty fields, credentialing requirements, the clinician / Kyle split of the criteria items. | `docs/run_2026-12-18/phase7_reviewer_machinery.md`; `results/packet_dryrun_2026-12-18.json` |
| 8 · This report | | `docs/run_2026-12-18/FINAL_REPORT.md`; `RUN_LOG.md`; `BLOCKERS.md` |

### The findings in brief

**Phase 1.** Forty admissions carry 571.9 as their only qualifying code; removing it takes code-positive admissions from 5,740 to 5,700. Under the primary definition the recovery share moves from 81.93% (81.22–82.66) to 81.98% (81.26–82.69) and the corroboration share from 87.58% (86.61–88.55) to 87.98% (87.06–88.94). For definitions (a), (c) and (d) none of the withheld rows clears the small-count rule; all three stay suppressed and the page gives the ranges that public numbers imply. In the sample, no weight changes under the domain treatment, and the weights still sum to 373,992. The number of sampled charts that change cell is <11. September's "revised weights" (new cell population ÷ new cell sample size) are not valid for a sample already drawn. The page's conclusion on item 3: the domain approach **removes** the need to settle D-01 for the weights and the sample, so D-01 no longer has to precede adjudication on statistical grounds; it **reduces** the need to one thing that still depends on the definition being fixed in advance — which code set the manuscript names as primary, and whether that is dated before review (plan `:33`, `:55`). The estimator as written takes one weight per cell (`scripts/aim1a_estimator.py:365`) and cannot yet compute a domain estimate.

**Phase 2.** One tag is on the remote (`llm-gold-lock-v1`); the two rule tags are local only, unchanged since 10 November. The pre-specification, amendments (h)–(j) and amendment (q) each reached the remote in the same push as the results they are described as preceding; (k)–(o) and (p) arrived first; both locks have been on the remote since September and October with nothing adjudicated. The three commits of 27 November were rewritten before their push with dates kept; the plan and results files are identical before and after. Methods `:5` still says the "pre-registered" wording is uncorrected; it was corrected on 10 November. Beyond the lines that depend on the registration choice, the companion file marks further timing sentences as not or only partly supported by the git history as it stands (for example methods `:116`, "pre-specified" variants whose plan row was committed with the results already done).

**Phase 3.** With validation and prediction passes counted, the Longformer design comes to about 14 days at two epochs and 28 at four; the reduced option to about 10.5 days against the draft's 9. Decision 4 has no hypothesis recorded.

**Phase 4.** Charlson: the liver-free index is what the code uses in every structured model of record; the leakage path is documented in four places and absent from the results skeleton and the fusion pages. Imbalance variants: tabulated for the fitted models, with exceptions (embedding heads have no weighted variant; two learners were not fitted on FS-AVAIL although three documents say every learner and feature set). Average precision: the mid-run disclosure exists in one sentence, methods `:242`. Metrics: the plan has no metric list for the main Aim 1b arms, so the comparison could not be verified in the sense asked; both lists are given. Twenty-four open items.

**Phase 5.** The draft is written from tracked results files and Phase 1's table. Twelve sentences cannot be written until adjudication exists. Six groups of D-01-dependent numbers exist under the current code set only (draft, section 9).

**Phase 6.** R22 supports no sentence; it is in a reference list only. The verifier checks PubMed and Crossref, so it cannot confirm a preprint, a data-provider page or a conference paper by its existing rule. Of 51 checklist rows, 25 are stale (8 contradicted, 17 incomplete). No code reads an ED table.

**Phase 7.** 420 of 420 packets, no exceptions, every count identical to September. The public PhysioNet pages state what a reviewer must hold and no processing time.

---

## 2. Every open decision, in one table

All are Kyle's unless the last column says otherwise. No row has a preferred answer.

| # | Item | What it blocks | Memo written by |
| --: | --- | --- | --- |
| 1 | **D-01** — keep or drop ICD-9 571.9 in the primary code set (or leave open during review) | Which estimate the manuscript names primary; methods `:56` and the `[PENDING … D-01]` placeholder; under "drop", a plan amendment and the estimator change. No longer blocks the weights, the sample or the start of adjudication. | Phase 1 — `D-01_decision_memo.md` |
| 2 | Whether the estimator is changed to compute a domain estimate | Reporting the 571.9-removed adjudicated estimate at all, under either answer to D-01. A change to `scripts/`, outside this run. | Phase 1 — `sensitivity_5719_v2.md` §6 |
| 3 | Whether the documents that still say D-01 must precede adjudication are corrected | Consistency of the record; listed at the end of the v2 page. | Phase 1 |
| 4 | **Registration** (D-04 / N-07) — register now, git history only, or register the unrun part | The manuscript's timing paragraphs (methods `:5`, `:339`; reference standard `:94`, `:126`, `:128`). Under "register the unrun part", the start of adjudication waits on the registration, which waits on the criteria and D-01. | Phase 2 — `phase2_registration.md` §3–4 |
| 5 | Push the two rule tags, or narrow the "git-tagged" sentences | Methods `:5`, `:79`, `:81`, `:339`; checklist `:65`. | Phase 2 — §2 |
| 6 | Re-tag the rule file as v1.1.1 or not (pending since September, methods `:81`) | Which rule identifier a registration cites. | Phase 2 — §2 |
| 7 | Whether and where the 27 November history rewrite is disclosed | The "git history only" text. | Phase 2 — §2a |
| 8 | **D-05**, what remains — the external draft and any reuse of its sentence; the stale sentence at methods `:5`; checklist `:65` | Closing D-05. It cannot fully close before item 4. | Phase 2 — §4.3 |
| 8a | Timing sentences that are not or only partly supported whichever registration option is taken (methods `:116`, `:144`, `:242`, `:277`, `:279`, `:285`, `:347`; reference standard `:61`, `:86`, `:108`, `:110`, `:118–120`, `:128`) — reword, support, or leave | The manuscript's pre-specification claims outside the registration paragraph. | Phase 2 — §4.2a; `phase2_candidate_lines.md` |
| 9 | **Amendment (r), decision 2** — Clinical-Longformer (S25): full, reduced, or not run | Committing the amendment; 10 to 28 days of GPU time. | Phase 3 — `amendment_r_decision_sheet.md` |
| 10 | **Amendment (r), decision 3** — class imbalance handling | Committing the amendment; which variants enter fusion. | Phase 3 |
| 11 | **Amendment (r), decision 4** — the hypothesis (none recorded) | Committing the amendment. | Phase 3 |
| 12 | **Amendment (r), decision 5** — the listed departures from Prompt 2, accept or change each | Committing the amendment; nothing under S24 runs until it is committed. | Phase 3 |
| 13 | **N-08** — what reviewers are offered (authorship, time, data access, acknowledgement) | Sending the one-pager; therefore engaging any clinician; therefore D1–D8 and the sign-off. | Phase 7 — `phase7_reviewer_machinery.md` §2 |
| 14 | N-06 — chart criteria independent of the language-model prompt, or aligned to it | The criteria text put to the clinician. | Phase 7 — §4 |
| 15 | Whether the untracked criteria revision proposal is taken up; its measurement items; P6-01, P6-02, P6-03, P6-05 | The form and the estimator's label rules. | Phase 7 — §4 |
| 16 | D1–D8, C2 and the sign-off of the criteria | The freeze of the criteria and all chart review. | Phase 7 — §4 · **waits on a clinician, not on Kyle** |
| 17 | *Phase 4:* `n_diagnoses` counts every diagnosis row, phenotype codes included, and is a model feature (audit item 5) | How FS-A and FS-AVAIL and everything built on them (S14, S23) are described. | Phase 4 — audit, open items |
| 18 | *Phase 4:* the average-precision disclosure sits in one paragraph; "pre-stated rule" has only a script commit behind it; other in-run selection rules are not in the plan (items 11–13) | The selection-metric and timing claims in methods and results. | Phase 4 |
| 19 | *Phase 4:* metrics reported for the main arms without a plan entry; gold-stage metrics and the subgroup floor defined in the harness, not the plan (items 14, 23, 24) | How Table 4 is labelled with respect to pre-specification; Table 4f when filled. | Phase 4 |
| 20 | *Phase 4:* "every learner and feature set" against the grid actually fitted; tables carrying one variant; the fixed TF-IDF variant in fusion Layer 0 (items 6–10) | The "reported side by side" statement. | Phase 4 |
| 21 | *Phase 4:* Charlson variant not named in the skeleton or the fusion pages; "label axis" wording (items 1–4) | Traceability of the leak exclusion for a reader. | Phase 4 |
| 22 | *Phase 4:* amendment (q) results absent from skeleton, methods and checklist; amendment (j) partly reported; hypothesis rows that do not match the plan's wording (items 15–22) | Reporting of pre-specified analyses; rows of Table 4g. | Phase 4 |
| 23 | *Phase 6:* R12, R16, R22 — cite as-is with a stated route, verify by another route, or remove | The reference list; R12 and R16 each support sentences, R22 supports none. | Phase 6 — memo §1 |
| 24 | *Phase 6:* R24–R27 — confirm each by its route before any is cited; how the manuscript positions itself against Chen (R24, flagged closest comparator) | The discussion and the novelty claim. The papers were not read by this run. | Phase 6 — memo §2 |
| 25 | *Phase 6:* MIMIC-IV-ED — the sentence that includes it or the one that scopes it out | Methods data-source paragraph; `docs/reference_standard.md:5` is the only place the module is named. | Phase 6 — memo §3 |
| 26 | *Phase 6:* the 25 stale checklist rows, and the 20 that depend on amendment (r) | `docs/tripod_ai_checklist.md`, last changed 10 November. | Phase 6 — reconciliation |
| 27 | *Phase 5:* whether the six groups of D-01-dependent numbers are computed under the removed code set | The "both values" rule for those numbers in the Aim 1a results. | Phase 5 — draft §9 |
| 28 | F-01 and F-02 — whether two September files are corrected, and whether a percentage over a small public denominator falls under the small-count rule | Nothing computational. Both files are already public. | `BLOCKERS.md` |

---

## 3. Blockers, one line each

- **F-01 (finding).** September's 571.9 page and its results file let the suppressed sample count be recovered by subtraction from the revised allocation and weights; nothing was changed.
- **B-01.** The PhysioNet credentialing lead time could not be given in days: the public pages state requirements and no processing time, and the application page is behind a sign-in.
- **F-02 (finding).** Per-cell and practice-set percentages in the packet feasibility file and the packet specification correspond to counts of 1–10 over public denominators (33 of 128 and 30 of 32 fields); nothing was changed.

No phase failed to complete.

---

## 4. What the next prompt should do first

This is an order of work, not an answer to any decision.

1. **Record Kyle's answers to the table in section 2.** Nothing below changes a tracked document without them.
2. **Work that needs no decision and no clinician,** once Kyle authorises edits: correct the stale sentence at methods `:5`; run the reference verifier's routes for R24–R27; bring the checklist rows that are stale for reasons other than amendment (r) up to date.
3. **Dependencies between the decisions,** so they can be taken in an order that does not stall:
   - N-08 stands between everything Kyle can settle alone and everything that needs a clinician (rows 13 → 16).
   - D-01 no longer has to precede adjudication. It still has to be dated before review if the manuscript is to call the chosen set primary in advance (row 1), and it has to be settled before the third registration option can be filed (row 4).
   - The estimator change (row 2) is needed for a 571.9-removed adjudicated estimate under either answer to D-01, and is a `scripts/` change with tests.
   - Amendment (r) cannot be committed until rows 9–12 are all answered; S24 is a separate prompt after that.
   - The rule-tag choice (row 5) and the re-tag choice (row 6) come before any registration text is final, whichever option is taken.
4. **If a commit is authorised:** everything in section 5 is uncommitted, and the repository is public. Two of this run's files should be looked at before they go through the push gate: `docs/sensitivity_5719_v2.md` and `results/phase1_domain_5719.json` (suppression was applied by the script and checked, but the gate has not been run on them: it inspects staged and committed content, and this run staged nothing).

---

## 5. Everything written or changed by this run

**New, untracked — `docs/run_2026-12-18/`:**

- `RUN_LOG.md`, `BLOCKERS.md`, `FINAL_REPORT.md`
- `D-01_decision_memo.md`
- `phase2_inventory.md`, `phase2_candidate_lines.md`, `phase2_registration.md`
- `amendment_r_decision_sheet.md`
- `phase4_aim1b_prespec_audit.md`
- `aim1a_results_draft.md`
- `phase6_references_literature_scope.md`, `phase6_tripod_reconciliation.md`
- `phase7_reviewer_machinery.md`
- `results/phase1_domain_5719.json`, `results/packet_dryrun_2026-12-18.json`
- `scripts/phase1_domain_estimate.py`, `scripts/phase1_render.py`, `scripts/phase5_render.py`

**New, untracked — elsewhere:**

- `docs/sensitivity_5719_v2.md` (the September page, `docs/sensitivity_5719.md`, is untouched)

**Tracked file changed (one):**

- `docs/references/registry.yaml` — 76 lines appended: a comment block and entries R24–R27, each `status: unverified` with a verification route. No existing line was altered. The file parses, 27 entries.

**Changed and put back:**

- `docs/run_2026-09-19/results/packet_dryrun.json` — the dry-run script overwrites it; it was copied aside first and restored. `git status` shows it unchanged.
- `data/processed/_packet_dryrun/` — the temporary folder the dry run creates and deletes; absent afterwards. Nothing else under `data/` was written.

**Read from `data/` (Phase 1 only):** `data/processed/aim1a_frame.parquet`, `data/processed/aim1a_sample.parquet` and the diagnosis-code table. No note text, no model output, no file under `data/processed/llm_review/gold_v4/`, no locked prediction file. `data/processed/adjudication/` was listed by file name and date, not opened.

**Network (read-only):** `git ls-remote --tags origin` and `git ls-remote --heads origin`; four public PhysioNet pages for Phase 7 (a fifth address returned "not found"). Nothing was sent. The reference verifier was not run.

**Not done, by instruction:** no commit, no push, no tag created or moved, no branch switched; no edit to the plan, the frozen rule, `sql/`, `scripts/`, the lock records, the methods draft, the reference standard, the checklist, the one-pager, the criteria or the amendment (r) draft.

**Frozen files, start against end of run (SHA-256, identical):**

| File | SHA-256 |
| --- | --- |
| `data/processed/aim1a_sample.parquet` | `a23d903c0a5533318cbabbf66d410f44c410a75be001d69e9d20b16cf85151da` |
| `data/processed/aim1a_frame.parquet` | `8a93427ad6464e3d71758db7d6fa841b5645fc322f0d1f724479a13a333f2c33` |
| `scripts/note_phenotype.py` | `9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282` |
| `sql/masld_coded.sql` | `26f0ca07b3b82d16d2ecda2e977f6beb5a5375c6350528426da8f9e562f2455e` |
| `docs/analysis_plan_prespecified.md` | `8b7e84cf69074916bbed79c0013315d892cdbe011995851f6e16c618a9cfdf76` |

The first, third and fourth also equal the values recorded at the end of the November run (`docs/run_2026-11-10/results/frozen_hashes_end.json`). Repository head is `b12c57d`, as at the start.
