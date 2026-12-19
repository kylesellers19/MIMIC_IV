# Phase 3.3: timing claims and what each rests on

Written 2026-12-18 by a read-only subagent of Claude Code. States facts; makes no recommendation and suggests no rewording.

## Source files as read

| File | SHA-256 (`shasum -a 256`) | Lines |
| --- | --- | --: |
| `docs/manuscript_methods_draft.md` | `538ef908e911c2237d655e6193a1ae3b26773a219394a7d76f1fb433198753db` | 381 |
| `docs/reference_standard.md` | `28ce290835ffac73ee46dc805b9456564f26f9698a206141e111ded3f2656941` | 128 |
| `README.md` | `80f5b49bbd17640e661904c307d71a7e5646b10a846a2a02f07443e6fd735c27` | 323 |

The methods draft differs from HEAD (b12c57d) at line 5 only: its last sentence was rewritten in the working tree today and is not committed. Line numbers below are those of the working tree. They match `docs/run_2026-12-18/phase2_candidate_lines.md` for both documents it covers; README.md was not covered there.

## Legend

- **remote-verifiable**: a reader of the public repository can check the order from what GitHub recorded: the earlier item reached the remote in an earlier push than the later item, or the later item has not happened and the earlier item is on the remote.
- **local-only**: the order rests on commit or tag dates written on this machine (both items in one push, or the evidence is a local-only tag).
- **none**: no commit, tag, file or record supports the claim, or the evidence contradicts it.

Conventions used to apply the classes:

- **Push times** are this machine's reflog of `origin/run/2026-09-19` (`git reflog show origin/run/2026-09-19 --date=iso-strict`), the "local push record". GitHub's own record was not consulted; no network command was run. First pushes were found with `git merge-base --is-ancestor` against each reflog entry.
- **Commit ancestry** fixes the order of commits within one push but not when they were made; per the brief, items that arrived in one push are local-only.
- **Before adjudication, chart review or gold evaluation**: nothing has been adjudicated, so the claim is remote-verifiable when the earlier item is on the remote.
- **Absent from a plan** (a disclosure): checked against the plan's content on the remote, which needs no date; none when the plan named (the "7 September plan", the "methods plan") is not in the repository.
- **"Exploratory"** labels: classed by where the label is first recorded in the plan, against the push that carried the analysis.
- **Registration denials and "never looked at"**: none, because no record can show an absence; each such row says whether anything contradicts it.
- **"git-tagged"**: `note-phenotype-v1.0.0` and `note-phenotype-v1.1.0` are on this machine only (their commits are on the remote); `llm-gold-lock-v1` is on the remote.
- **Dated statements**: remote-verifiable when the item is absent from earlier pushes and first arrives in a push on that date; local-only when only a commit date supports it.
- **Quotes** were cut from the working tree by a script (`|` written `\|`); each is under 40 words.
- "Plan `:N`" is line N of `docs/analysis_plan_prespecified.md`.

Pushes cited (local push record of `origin/run/2026-09-19`):

| Label | Time | What it first carried, among items cited here |
| --- | --- | --- |
| P1 | 2026-09-22T13:46:47-04:00 | everything to that date: rule freeze b8855f0 / 97954e0, 2×2 and sample eee89ea, plan e2a4e1e, first lock 92eaa88, all September results |
| P2 | 2026-10-27T13:13:20-04:00 | LLM protocol and prompts 2c60bb1, amendments (h)–(j) 6338243, first LLM results 5ead665 |
| P3 | 2026-10-27T20:22:09-04:00 | LLM lock script 27618b1, LLM lock 41b155f, sign-off 16033d9 |
| P4 | 2026-11-10T22:20:08-05:00 | wording correction 3aec3fb (alone) |
| P5 | 2026-11-10T22:20:48-05:00 | amendments (k)–(o) 2b32fde (alone) |
| P6 | 2026-11-10T22:32:44-05:00 | analyses (l)–(o) and carry-over sample 1e314d8 |
| P7 | 2026-11-10T22:42:09-05:00 | methods §14 and the line-242 note, 05ee628 |
| P8 | 2026-11-10T22:49:36-05:00 | reference check 113656d |
| P9 | 2026-11-11T00:03:06-05:00 | carry-over result a865907 |
| P10 | 2026-11-11T07:35:45-05:00 | amendment (p) 646a027 (alone) |
| P11 | 2026-11-27T09:04:46-05:00 | amendment (q) b21098b with its run ae99aa3 |

## Table 1. `docs/manuscript_methods_draft.md`

| Line | Claim, quoted exactly | Class | Evidence |
| --: | --- | --- | --- |
| 5 | This study is **not registered with any public registry**. | **none** | Negative; no record can show it. Not contradicted: no registration identifier in `docs/` or `README.md` (`docs/run_2026-12-18/phase2_inventory.md`). |
| 5 | (i) the note-phenotype rule and its specification were frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`) **before** the code × note cross-tabulation was built | **local-only** | b8855f0, 97954e0 (2026-08-17) and the 2×2 eee89ea (2026-08-18) all first pushed in P1; both rule tags local only. |
| 5 | (ii) the hypotheses, the sensitivity registry and the amendments were committed to the repository **before any model was trained and before any stratum-level rate was computed** | **local-only** | e2a4e1e (12:24:16) before 816215b (12:39:32) and c95028c (13:21:13) by local dates; all in P1. Rows S1–S6 were "done" at that commit (plan `:27-32`). |
| 5 | were corrected on 2026-11-10 | **remote-verifiable** | Old wording on the remote since P1 (041cb14, a71dbe0); 3aec3fb pushed alone in P4. This sentence itself is an uncommitted working-tree edit of today. |
| 36 | An earlier analysis (`docs/note_coverage.md`) described the note restriction as "temporal and hard-edged" | **local-only** | `docs/note_coverage.md` and `docs/analysis_population.md` both first appear in 52ea038 (2026-08-17); the order rests on `docs/analysis_population.md:23`; P1. |
| 40 | A pre-specified sensitivity population restricted to admissions with a linked discharge summary | **local-only** | Named at `docs/analysis_population.md:14` in 52ea038 (2026-08-17); its 2×2 first run in 816215b (2026-09-19); both in P1. |
| 56 | a pre-specified code set, fixed in `sql/masld_coded.sql` before any comparison was run and not expanded since | **local-only** | `sql/masld_coded.sql` has one commit, 52ea038 (2026-08-17); first comparison eee89ea (2026-08-18); both in P1. 52ea038 also tallies seed terms by code status (`docs/corpus_exploration.md:418-424`). |
| 67 | already-drawn charts would change cell | **local-only** | Sample drawn in eee89ea (2026-08-18); 571.9 analysis 816215b (2026-09-19); both in P1. |
| 71 | a frozen, versioned, computable rule (`docs/note_phenotype_spec.md`, VERSION 1.1.0, frozen 2026-08-17 | **local-only** | Commit date of 97954e0 (2026-08-17T22:01:16-04:00); tag `note-phenotype-v1.1.0` local only; first pushed in P1. |
| 79 | Both versions are git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`). | **local-only** | States no order. Tag objects 41ad829, 776c29f exist only on this machine; the commits they name are on the remote (P1). |
| 79 | **no adjudicated, gold-standard or reference-standard data was used at any point** | **remote-verifiable** | Revision 97954e0 and diagnostic 56dd613 on the remote since P1; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 81 | The specification and the implementation were frozen and tagged **before** the cross-tabulation was built | **local-only** | As line 5 (i): freeze and 2×2 in one push (P1); tags local only. |
| 81 | and before any chart adjudication | **remote-verifiable** | 97954e0 on the remote since P1; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 81 | One two-line post-tag change exists in `scripts/note_phenotype.py` | **local-only** | Change in eee89ea, a descendant of 97954e0, both in P1; the tag is local only (the diff can be checked on the remote against commit 97954e0). |
| 116 | Pre-specified secondary and sensitivity variants of the recovery share | **none** | Contradicted: the three shares are row S4, "done" when the row was committed (plan `:30`, e2a4e1e); first committed with their numbers in 4312935 (2026-08-19); no earlier text. |
| 126 | (where it is a pre-specified secondary population) | **local-only** | Amendment (e) / S13 in e2a4e1e (12:24:16) before structured results 877ead3 (13:51:41); both in P1. |
| 134 | Cell sizes and per-cell sampling fractions are stored at sampling time | **local-only** | N_pop, n_sample and weights at `docs/aim1a_crosstab.md:161-165` in the sampling commit eee89ea (2026-08-18); first pushed in P1. |
| 144 | A pre-adjudication simulation of the estimator | **remote-verifiable** | eeed2a9 (`docs/aim1a_precision_forecast.md`) on the remote since P1; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 152 | which was offered before packet contents were confirmed against the data | **local-only** | Estimate at `docs/adjudication_criteria.md:178` in a71dbe0 (2026-08-19); packet confirmation in `docs/adjudication/reviewer_brief.md`, eeed2a9 (2026-09-19); both in P1. |
| 162 | The size of the drop from silver-label to gold-standard performance is itself a pre-committed measure of silver-label error. | **remote-verifiable** | H-silver-vs-gold, plan `:19`, e2a4e1e, on the remote since P1; no gold-standard evaluation exists. |
| 176 | **The gold-holdout rule**, fixed before any model existed (amendment (c) | **local-only** | Amendment (c), plan `:57`, e2a4e1e (12:24:16) before c95028c (13:21:13); both in P1. |
| 188 | The FS-A versus FS-B contrast is itself a pre-committed result about the data (hypothesis H1b-i): the expectation recorded before fitting | **local-only** | H1b-i, plan `:11`, e2a4e1e, before 877ead3 by local dates; both in P1. |
| 190 | the recorded expectation that availability indicators and diagnosis count would *dominate* the attribution ranking is only partly borne out | **local-only** | As line 188. |
| 194 | This was an amendment dated before any model was trained (amendment (b)) | **local-only** | Amendment (b), plan `:56`, e2a4e1e, before c95028c by local dates; both in P1. |
| 196 | A secondary modelling population restricted to imaging-observed admissions was pre-specified (amendment (e)) | **local-only** | As line 126. |
| 203 | The pre-committed expectation of slope near 1 and intercept near 0 *under weighting alone* | **local-only** | H-calibration, plan `:17`, e2a4e1e, before 877ead3 by local dates; both in P1. |
| 242 | LightGBM was kept because it had the higher DEV out-of-fold AUPRC, which is the selection rule specified before the arm was run. | **local-only** | Rule in `scripts/run0919_notes_embed_arm.py` from db5a460 (13:00:51) before 92eaa88 (17:50:45); both in P1. |
| 242 | was fixed during the 19 September 2026 run and not in the 7 September plan | **local-only** | "During the run" rests on db5a460's commit date (P1). The 7 September plan is not in the repository. |
| 242 | it appears neither in the hypotheses recorded on 7 September nor in the pre-specification commit (`e2a4e1e`) | **remote-verifiable** | Content check: the plan at e2a4e1e, on the remote since P1, has no such rule; absence needs no date. |
| 242 | *(Sentence added 2026-11-10.)* | **remote-verifiable** | Absent from every push before P7; added in 05ee628 (2026-11-10T22:41:48-05:00), first pushed in P7. |
| 252 | with FS-A as a pre-specified sensitivity Layer-0 input | **local-only** | S14, plan `:40`, e2a4e1e, before fusion results 92eaa88 by local dates; both in P1. |
| 253 | with `cat\|FS-A\|unweighted` as the pre-specified sensitivity input | **local-only** | As line 252. |
| 273 | Every GOLD_HOLDOUT admission is scored by every arm and imbalance variant **before any chart is adjudicated** | **remote-verifiable** | Lock record 92eaa88 (`docs/run_2026-09-19/results/locked_predictions.json`) on the remote since P1; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 273 | This is the audit trail establishing that the predictions predate the reference standard | **remote-verifiable** | As the row above; the hashed files are untracked, their hashes on the remote since P1. |
| 273 | and written to `data/processed/gold_holdout_predictions_v1.parquet` at 2026-09-19T21:49:43Z | **local-only** | `written_utc` in `locked_predictions.json` is machine-written; the remote shows the hash only from P1. |
| 273 | **No adjudicated label existed when any of this was written** | **remote-verifiable** | As the first row for line 273. |
| 279 | The methods plan named Clinical-Longformer | **none** | The methods plan is not in the repository; the plan at e2a4e1e names no encoder (plan `:60`); D-02 restates the claim on 2026-09-19 (`docs/run_2026-09-19/DECISIONS_FOR_KYLE.md:17`). |
| 283 | **the frozen file was not modified** | **local-only** | `scripts/test_note_phenotype.py` has one commit, 97954e0 (2026-08-17); the wrapper is from 2026-09-19; both in P1; no later push touches the file. |
| 285 | The plan did not state how "availability under a window" should treat labs without an admission linkage | **remote-verifiable** | Content check: row S10 of the plan at e2a4e1e (plan `:36`), on the remote since P1, says nothing on this. |
| 287 | **Post-tag change to the frozen rule file.** `scripts/note_phenotype.py` differs from its v1.1.0 tag by two lines | **local-only** | As line 81 (post-tag change). |
| 287 | No tag was created or moved. | **local-only** | Rests on local tag objects (tagger dates 2026-08-17); neither rule tag is on the remote. |
| 309 | **Exploratory adjusted model.** | **local-only** | Label is the heading of amendment (g), plan `:61`, e2a4e1e; GEE results 816215b; both in P1. |
| 309 | Covariates were fixed **before fitting** in amendment (g) of the pre-specification commit | **local-only** | e2a4e1e (12:24:16) before 816215b (12:39:32); both in P1. |
| 339 | **This study is not registered with any public registry.** | **none** | As line 5, first row. |
| 339 | Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. | **local-only** | As line 5 (i) and (ii): one push (P1) and local-only tags. |
| 339 | Reviewers can verify that history only by inspecting the repository. | **local-only** | The history it names arrived in one push (P1); the two rule tags are not on the remote. |
| 345 | (exploratory; | **local-only** | "Exploratory throughout" (plan `:69`) is in 6338243, first pushed in P2 together with the first LLM results 5ead665. |
| 345 | added 2026-11-10) | **remote-verifiable** | Section absent from every push before P7; added in 05ee628, first pushed in P7. |
| 347 | This arm was not in the 7 September plan. | **none** | The 7 September plan is not in the repository. Consistent: the plan at e2a4e1e (P1) has no language-model arm, and plan `:69` (P2) says the same. |
| 360 | Second, the v4 rule was decided from count-level diagnostics over DEV and TEST sentences. | **local-only** | Rests on the repository's own statement (`docs/llm_review_protocol.md:64`; plan `:76`), first committed in 2c60bb1 / 6338243 and pushed in P2 with the results. |
| 360 | GOLD_HOLDOUT was never used for prompt development. | **none** | Negative; no record can show it. Consistent: the prompts' only commit, 2c60bb1 (`scripts/llm_sentence_review.py`), was pushed in P2, before the GOLD lock (P3). |
| 363 | The rule text was committed before the GOLD_HOLDOUT run started | **remote-verifiable** | 6338243 first pushed in P2 (13:13:20 EDT); the GOLD lock 41b155f first pushed in P3; run folder created 17:16:21Z, a local file-system time (`docs/run_2026-11-10/results/signoff_timeline.json`). |
| 363 | It was signed off on 2026-10-27 by the study lead | **remote-verifiable** | 16033d9 first pushed in P3, which bounds the date; same push as the lock, which it follows by local dates (23:47:54Z against 22:11:25Z); the sentence states no order against the lock. |
| 363 | amendment (p), fixed on 2026-11-11 before any adjudication result was seen | **remote-verifiable** | 646a027 pushed alone in P10; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). Written after the dev/test score distributions were seen (plan `:140`). |
| 365 | **Lock.** Before any chart review, v4 answered all 20,200 distinct units | **remote-verifiable** | 41b155f first pushed in P3; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 365 | The lock commit carries the tag `llm-gold-lock-v1`. | **remote-verifiable** | Tag on the remote (`docs/run_2026-12-18/phase2_registration.md` §2); tagger date 2026-11-10T22:17:35-05:00, 14 days after the commit, so the tag does not itself date the lock. |
| 365 | No answer distribution on GOLD_HOLDOUT has been looked at. | **none** | Negative; no record can show it (statements agree: `docs/llm_gold_lock.md:5`). |
| 373 | that note predates this check | **remote-verifiable** | The unverified-reference notes were in the draft as pushed in P1; the check and this sentence arrived in 113656d, first pushed in P8. |

**Totals:** 58 rows: remote-verifiable 18, local-only 33, none 7.

Lines with timing words that make no claim of order, not classed:

- 5 ("pre-registered" is not used in this draft): a statement about wording.
- 17, 31, 34, 48, 85, 91, 93, 101, 126, 330, 331: "locked analysis population" used as a name.
- 21 ("these supersede earlier statements"): names no earlier statement.
- 67 ("must be settled before adjudication begins"), 81 ("Any further change requires a new version string"), 144 (the rule-of-three reporting commitment), 146 (criteria "not frozen"; revised once at the training round; no chart before sign-off): prescriptive rules or present status.
- 81 and 287 ("byte-identical to the tag"), 309 ("labelled exploratory everywhere"): content claims with no order.
- 114, 162, 212, 349, 371 ("frozen rule"); 271 and 277 (headings); 319 (seeds fixed); 321 (frozen environment): status words with no order.
- 204 and 369 (cite amendments (e) and (k) without a timing word); 347 ("Amendments (h)–(k) ... govern it").
- 360, first disclosure (the v1-to-v2 pilot included TEST): a data-use disclosure, not an order.
- 132, 233, 292: operational order (seeded shuffle; gold shards encoded first).
- 371 ("scored against chart review only through the locked GOLD_HOLDOUT answers"): a design statement.

## Table 2. `docs/reference_standard.md`

| Line | Claim, quoted exactly | Class | Evidence |
| --: | --- | --- | --- |
| 31 | ## 2. Adjudication criteria, frozen in the repository before review | **none** | Contradicted: Draft 1, "NOT yet locked" (line 33); `docs/adjudication_criteria.md` has one commit, a71dbe0 (2026-08-19); no freeze commit or tag. |
| 58 | Two pre-specified stratification axes: | **local-only** | 041cb14 (2026-08-04) before the 2×2 eee89ea (2026-08-18); both in P1. |
| 61 | a simple, pre-specified rule flagging MASLD-relevant note content | **local-only** | Rule b8855f0 / 97954e0 (2026-08-17) before eee89ea; all in P1; v1.1.0 followed a code-status split of v1.0.0 positives (56dd613). |
| 94 | adjudication criteria (§2) are **finalized and frozen in this repository before review starts**, and the freeze is identifiable by its commit. | **none** | As line 31 if read as a statement of fact; read as a rule it describes nothing yet done. |
| 94 | No registry is claimed. | **none** | Negative; no record can show it. Not contradicted: no registration identifier in `docs/` or `README.md`. |
| 110 | The stratification note trigger is a **deliberately crude, transparent, pre-specified** rule. | **local-only** | As line 61. |
| 126 | No registry is claimed. | **none** | As line 94. |
| 128 | *Wording corrected 2026-11-10 | **remote-verifiable** | Old wording on the remote since P1 (041cb14, a71dbe0); 3aec3fb pushed alone in P4. |
| 128 | No registration exists. | **none** | As line 94. |
| 128 | They now say what is true: the criteria are frozen in the repository before review starts, identifiable by commit.* | **none** | Contradicted, as line 31. |

**Totals:** 10 rows: remote-verifiable 1, local-only 3, none 6.

Lines with timing words that make no claim of order, not classed:

- 33-34 ("NOT yet locked"; sign-off required before review) and 35-37 (revision only at the training set; frozen once formal review begins): present status and prescriptive rules.
- 86 ("Counts are adjustable"), 104 (sizes and fractions must be stored at sampling time), 118-120 (open researcher decisions): rules or open items.
- 126, first sentence (the remaining gate is finalization and freeze): present status.

## Table 3. `README.md`

| Line | Claim, quoted exactly | Class | Evidence |
| --: | --- | --- | --- |
| 26 | The note rule was frozen before codes were crossed with it. | **local-only** | As methods line 5 (i). |
| 26 | The hypotheses and each later analysis were committed before they were run, and where something had already been seen, the plan says what. | **local-only** | Hypotheses (P1), (h)–(j) (P2) and (q) (P11) reached the remote with their results; only (k)–(o) (P5) and (p) (P10) came first. Plan `:69` records results seen before (h). |
| 26 | The study is not registered. | **none** | As methods line 5, first row. |
| 42 | an analysis plan committed before any model was trained; | **local-only** | e2a4e1e before c95028c by local dates; both in P1. |
| 43 | a frozen, git-tagged note phenotype; | **local-only** | States no order; the rule tags are local only. |
| 57 | **Hypothesis** (recorded 7 September 2026): | **none** | No record dated 7 September; the text first appears in e2a4e1e (2026-09-19), whose plan `:5` states the chat date; P1. |
| 69 | It was added by amendment (q) on 27 November 2026, before it was fitted. | **local-only** | b21098b (08:13:36) and its run ae99aa3 (08:46:15) first pushed together in P11; both rewritten by filter-branch before that push, dates kept. |
| 91 | The hypotheses, sensitivity analyses and every later amendment are in [docs/analysis_plan_prespecified.md](docs/analysis_plan_prespecified.md), each committed before the analysis it governs. | **none** | Contradicted: rows S1–S6 were "done" when committed (plan `:27-32`); plan `:69` says some LLM results were computed before amendment (h). |
| 120 | **Every model's held-out predictions are hashed and locked** before any chart is reviewed | **remote-verifiable** | First lock 92eaa88 on the remote since P1; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 121 | Nothing about those answers has been looked at | **none** | As methods line 365, last row. |
| 121 | The rule turning sentence answers into admission labels was in the analysis plan before the run (amendment h). | **remote-verifiable** | As methods line 363, first row. |
| 121 | a choice fixed on 11 November 2026 before any chart was reviewed (amendment p). | **remote-verifiable** | As methods line 363, third row. |
| 126 | **Exploratory, added 10 November 2026.** | **remote-verifiable** | (k)–(o) are "exploratory" in rows S18–S22 of 2b32fde (P5, alone); analyses 1e314d8 in P6 (2026-11-10); the carry-over result a865907 arrived in P9, on 2026-11-11 local time. |
| 126 | Their definitions (amendments k–o) were committed before any of them was computed. | **remote-verifiable** | 2b32fde pushed alone in P5; 1e314d8 in P6; a865907 in P9; carry-over check started 03:21:56Z, after P5 (`docs/run_2026-11-10/STATE.json`). |
| 160 | It is **append-only** — new constants may be added, existing values never change. | **local-only** | `git log -p` shows no removed line in `scripts/masld_config.py` over its commits 52ea038, eee89ea, d760d98, all first pushed in P1; no later push touches it. |
| 162 | frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`) before the 2×2 was built | **local-only** | As methods line 5 (i). |
| 180 | Note phenotype (frozen, tagged) | **local-only** | States no order; the rule tags are local only. |
| 183 | Pre-specified plan (committed before modeling) | **local-only** | As line 42. |
| 191 | Local-LLM sentence review (exploratory, amendments h–j) | **local-only** | As methods line 345, first row (P2, with results). |
| 192 | Exploratory analyses, record corrections and the push gate (run of 10 November 2026; amendments k–p) | **remote-verifiable** | As line 126, first row. |
| 212 | the frozen `splits_v1` (never redrawn) | **local-only** | The split commit d760d98 is on the remote since P1; that the untracked file still matches its frozen SHA-256 is checked only on this machine (lines 212, 261). |
| 316 | are hashed and locked, so it can be shown that nothing was tuned against the review | **remote-verifiable** | Locks 92eaa88 (P1) and 41b155f (P3) on the remote; nothing adjudicated (blank forms only, dated 2026-09-19; `README.md:314`). |
| 319 | the commit that locked the language model's answers carries the annotated tag `llm-gold-lock-v1` | **remote-verifiable** | As methods line 365, second row. |

**Totals:** 23 rows: remote-verifiable 8, local-only 11, none 4.

Lines with timing words that make no claim of order, not classed:

- 35 ("Every prediction must be locked before the review starts"), 190 ("after adjudication"), 318 (571.9 cannot be dropped once review has started): prescriptive.
- 44 and 75 ("hashed and locked"), 53 and 101 ("frozen" rule), 97 ("Exploratory." on the results block), 314 (adjudication not performed): status with no order.
- 193 (cites amendment (q) without a timing word).
- 212 ("run before Step 3"), 251, 261, 263, 304: operational order of pipeline steps or the push gate.

## Totals by evidence class

| File | Rows | remote-verifiable | local-only | none |
| --- | --: | --: | --: | --: |
| `docs/manuscript_methods_draft.md` | 58 | 18 | 33 | 7 |
| `docs/reference_standard.md` | 10 | 1 | 3 | 6 |
| `README.md` | 23 | 8 | 11 | 4 |
| All three | 91 | 27 | 47 | 17 |
