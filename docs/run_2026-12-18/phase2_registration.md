# Phase 2 — Registration (N-07, D-04, D-05)

Written 2026-12-18 by the unattended run. Documents only: no tag was pushed, no file outside `docs/run_2026-12-18/` was edited for this phase, and no registration was made. The choice between the three options is Kyle's; this file gives no preferred answer.

Companion files, both written by a read-only subagent that did not contact the remote (the remote comparison is section 2 of this file): `phase2_inventory.md`, the dated inventory of what has and has not been computed (item 1), with a source for every row; and `phase2_candidate_lines.md`, every sentence in the two documents that makes a claim about registration or about when something was specified, quoted exactly, with whether it is true today (77 rows on 44 lines of the methods draft; 13 rows on 9 lines of the reference standard).

---

## 1. What has been computed and what has not (short form)

The long form, with a source for every row, is `phase2_inventory.md`. Dates are local commit dates unless marked.

| Stage | Computed? | Date | Where recorded |
| --- | --- | --- | --- |
| Note rule v1.0.0 and v1.1.0 run on the corpus | yes | 2026-08-17 | commits `b8855f0`, `97954e0` |
| Code × note 2×2, four definitions; 400-chart sample drawn | yes | 2026-08-18 | commit `eee89ea`; `docs/aim1a_crosstab.md` |
| Computable-stage Aim 1b (structured, text, embedding, notes-augmented, fusion on DEV/TEST), Aim 1c level 1, exploratory GEE | yes | 2026-09-19 | `docs/run_2026-09-19/results/` |
| GOLD_HOLDOUT scored by 37 arm/variant columns and hashed (no outcome known) | yes | 2026-09-19 | commit `92eaa88`; `docs/aim1b_locked_predictions.md` |
| 571.9 sensitivity, September version | yes | 2026-09-19 run | `docs/sensitivity_5719.md` |
| Language-model arm, dev/test results; Aim 1c level 1 and label dependence with that phenotype | yes | 2026-10-27 | commit `5ead665`; `docs/llm_review_preliminary.md` |
| Language-model arm, GOLD_HOLDOUT answers written and hashed (no distribution looked at) | yes | 2026-10-27 | commit `41b155f`; `docs/llm_gold_lock.md` |
| Carry-over check and the exploratory analyses of 10 November (amendments (k)–(o), rows S18–S22) | yes | 2026-11-10 | `docs/run_2026-11-10/results/` |
| Hierarchical Bayesian fusion on DEV/TEST (amendment (q), row S23) | yes | 2026-11-27 | commit `ae99aa3` |
| PySpark re-implementation, parity with the DuckDB pipeline (no new estimate) | yes | 2026-11-27 | commits `6970db3`, `62aaba5` |
| Transformer fine-tune pilot on DEV/TEST (amendment (r) is a draft, untracked) | yes | 2026-11-29 | `docs/run_2026-11-29/` (untracked) |
| 571.9 as a domain estimate: population 2×2 with the code removed, four definitions | yes | 2026-12-18 | `docs/sensitivity_5719_v2.md` (untracked, this run) |
| Any chart adjudicated | **no** | — | `data/processed/adjudication/` holds the two blank forms and the assignment file, all dated 2026-09-19 (file names and dates only; not opened) |
| Any model or rule scored against a reference standard | **no** | — | no reference standard exists |
| GOLD_HOLDOUT answer distribution of either lock looked at | **no** | — | `docs/llm_gold_lock.md`; methods `:365` |
| Reviewer training round (20 charts), criteria sign-off | **no** | — | criteria are Draft 1 (`docs/adjudication_criteria.md:3`) |
| Sentence-level validation by two annotators | **no** | — | methods `:371` |
| Amendment (r) analyses S24, S25 | **no** | — | decisions 2–5 open |

So a registration made today can precede: the criteria sign-off, the training round, the adjudication, every gold-standard comparison of both locks, the Aim 1a weighted estimates, Aim 1c levels 2 and 3 against chart review, and S24/S25. It cannot precede anything in the "yes" rows.

---

## 2. Tags: remote against local

Command run 2026-12-18: `git ls-remote --tags origin` (read-only). Nothing was pushed.

| Tag | Local | On the remote | Tag object | Commit it points to | Tagger date |
| --- | --- | --- | --- | --- | --- |
| `note-phenotype-v1.0.0` | yes | **no** | `41ad829fa532269f4c5471cfc16d1baa0ddad3e6` | `b8855f0f8c7c0280bc34de6b728767d78b855a2f` | 2026-08-17T21:34:51-04:00 |
| `note-phenotype-v1.1.0` | yes | **no** | `776c29f9ba2f8941b2b53d84e924fbe368513a7d` | `97954e02a3bbc5023b7c4e57e931c9ad9415b0c1` | 2026-08-17T22:01:16-04:00 |
| `llm-gold-lock-v1` | yes | yes | `a9823718e22c1aaeca6e4ebef38cf1c6ffa1a643` | `41b155f5b58a00367dfa0f71585ab3f563a2b2dc` | 2026-11-10T22:17:35-05:00 |

**The gap.** Two of three tags are on this machine only. This is the same gap N-07 reported on 10 November; nothing has changed.

What the gap does and does not affect:

- The two **commits** the rule tags point to are on the remote: both are ancestors of `origin/run/2026-09-19` (head `b12c57d34c50bf5dd4f0bdcf723f2672711371c8`). A reader of the public repository can reach the frozen rule by commit hash. What the reader cannot do is find it by tag name.
- The documents say "git-tagged" without qualification at methods `:5`, `:79`, `:81`, `:339`, and `docs/tripod_ai_checklist.md:65`. Those sentences are true of this machine and not checkable on the remote.
- The remote has one branch, `run/2026-09-19`. The local branches `main` and `freeze/note-phenotype-v1.0.0` are not on the remote; both are ancestors of the remote branch, so no commit is missing.
- `scripts/note_phenotype.py` at the current head differs from the `note-phenotype-v1.1.0` tag by two lines (the population-path import; methods `:81`, `:287`). Whether to re-tag as v1.1.1 is still marked pending at methods `:81`. A registration that cites the tag cites the pre-change file; one that cites the file hash `9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282` cites the current file.

### 2a. What the remote can show about order

A local commit date is written by the machine that makes the commit. The independent record is when the remote received a commit. The table below is from this machine's own record of its pushes (`git reflog show origin/run/2026-09-19`); GitHub's record of the same pushes was not consulted and would be the one to cite.

| Item | Local commit date | First push that carried it | Arrived with |
| --- | --- | --- | --- |
| Rule freeze v1.0.0 / v1.1.0 (`b8855f0`, `97954e0`) | 2026-08-17 | 2026-09-22T13:46:47-04:00 | the 2×2, the sample, all September results |
| Pre-specification (`e2a4e1e`) | 2026-09-19T12:24:16-04:00 | 2026-09-22T13:46:47-04:00 | the September model results it is said to precede |
| First lock, gold predictions (`92eaa88`) | 2026-09-19T17:50:45-04:00 | 2026-09-22T13:46:47-04:00 | — (nothing adjudicated then or since) |
| Amendments (h)–(j) (`6338243`) | 2026-10-27T13:03:31-04:00 | 2026-10-27T13:13:20-04:00 | the preliminary language-model results (`5ead665`) |
| Second lock, language-model answers (`41b155f`) | 2026-10-27T18:11:25-04:00 | 2026-10-27T20:22:09-04:00 | — (nothing adjudicated then or since) |
| Amendments (k)–(o) (`2b32fde`) | 2026-11-10T22:20:40-05:00 | 2026-11-10T22:20:48-05:00 | pushed alone; the first analysis commit followed at 22:32:44 |
| Amendment (p) (`646a027`) | 2026-11-11T07:35:31-05:00 | 2026-11-11T07:35:45-05:00 | pushed alone |
| Amendment (q) (`b21098b`) | 2026-11-27T08:13:36-05:00 | 2026-11-27T09:04:46-05:00 | its own run (`ae99aa3`) |

Read plainly: for the rule freeze, the pre-specification, amendments (h)–(j) and amendment (q), the "committed before it was run" order rests on local commit dates; the plan and its results reached the remote in the same push. For amendments (k)–(o) and (p) the remote received the plan first. For both locks the order that matters is lock before adjudication, and the remote has held both locks since 22 September and 27 October, with no adjudication yet.

One further fact, recorded nowhere in the repository's documents: the three commits pushed on 27 November were rewritten once before the push. The earlier versions (`15b7445`, `24977a8`, `149f856`) are on this machine, on no branch, with the same dates and messages as `6970db3`, `b21098b`, `ae99aa3`. The dates were kept by the rewrite, so it does not show in `git log`. What it changed, checked by comparing the trees: files under `masld_spark/`, one invented test fixture, and (in the middle commit only) comment lines in two fusion scripts. The plan file is the same blob before and after (`12a5df8`), and no file under `docs/` differs between `149f856` and `ae99aa3`, so amendment (q)'s text and its results were not altered. Details are in `phase2_inventory.md`, "History rewrite of 2026-11-27". It bears on the "git history only" option because that option rests on commit dates, and a rewrite that keeps dates is the thing a reader of commit dates cannot see.

---

## 3. Three registration texts

Bracketed fields are for Kyle to fill. No registry is named, because choosing one is part of the decision. All three texts cite the same identifiers where they cite any; they are listed once in 3.0.

### 3.0 Identifiers a registration can cite

**Repository.** `https://github.com/kylesellers19/MIMIC_IV`, branch `run/2026-09-19`, head `b12c57d34c50bf5dd4f0bdcf723f2672711371c8` (2026-11-27).

**Analysis plan.** `docs/analysis_plan_prespecified.md`, SHA-256 `8b7e84cf69074916bbed79c0013315d892cdbe011995851f6e16c618a9cfdf76` at that head, containing amendments (a)–(q).

| Part of the plan | Commit | Local date |
| --- | --- | --- |
| Hypotheses, sensitivity registry, amendments (a)–(g) | `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b` | 2026-09-19 |
| Amendments (h)–(j) | `6338243172923a9e313438f3cd7bf239e9952156` | 2026-10-27 |
| Amendments (k)–(o), rows S18–S22 | `2b32fdee1ef57c8240fc2c6a88b22dbb6af59a48` | 2026-11-10 |
| Amendment (p) | `646a02777cc441aa739691cf89b394acb0fed91f` | 2026-11-11 |
| Amendment (q), row S23 | `b21098bd7e69abfdeb9193a092d5de9145c0ebb4` | 2026-11-27 |
| Amendment (r) | not committed; draft at `docs/run_2026-11-29/AMENDMENT_r_DRAFT.md` | — |

**Rule.** Tags `note-phenotype-v1.0.0` → `b8855f0f8c7c0280bc34de6b728767d78b855a2f` and `note-phenotype-v1.1.0` → `97954e02a3bbc5023b7c4e57e931c9ad9415b0c1` (**local only**; the commits are on the remote). Current files: `scripts/note_phenotype.py` SHA-256 `9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282`; `docs/note_phenotype_spec.md` `4954823ae0a692a8b6c09a44663905daaac049fe386de42919f3be13a0367016`; `sql/masld_coded.sql` `26f0ca07b3b82d16d2ecda2e977f6beb5a5375c6350528426da8f9e562f2455e`.

**Sample and partitions.** `data/processed/aim1a_sample.parquet` SHA-256 `a23d903c0a5533318cbabbf66d410f44c410a75be001d69e9d20b16cf85151da` (400 charts, seed 20260818; commit `eee89eaa64f6f932a69cd3182d04ce5767f47f8c`); `data/processed/splits_v1.parquet` `3802d725ca5b48566c862b45b0fcf6c8fad631fea178945075e82aa58e74b6e9`.

**First lock (model predictions on GOLD_HOLDOUT, 2,865 admissions, 37 columns).** Prediction file SHA-256 `0b3d9a4d256568534772adef66435986b3fda96238cf146b9593f721601e7aca`; the record that lists it and the 16 model-file hashes is `docs/run_2026-09-19/results/locked_predictions.json`, SHA-256 `b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357`, first committed in `92eaa88`. This lock has no tag.

**Second lock (language-model answers on GOLD_HOLDOUT, 2,865 admissions, 20,200 units).** Tag `llm-gold-lock-v1` (tag object `a9823718e22c1aaeca6e4ebef38cf1c6ffa1a643`, commit `41b155f5b58a00367dfa0f71585ab3f563a2b2dc`; on the remote). Four hashes from `docs/llm_gold_lock.md`:

- admission labels `00e7454053184c8805bc298fca3dbf655d6ef5edbdaeed3a58c1186464cc72a1`
- sentence answers `4e224981bcdaae046104bf741b331bb1cd1072260e93d2bb3dbbc24e9cd21e2d`
- extractor output `53b068fc359d1030b0c534faa221c7eb646e4594c42316d3889b2358f8f74cce`
- run manifest `834b5df6e288787bd317a47f367902ab7a4c6c27d98b557e99ab3451b749211c`

Record file `docs/run_2026-10-27/results/llm_gold_lock.json`, SHA-256 `5cbfcb52e701e5e8f8225a8d6183c1ba8d2db8b1f83e57db003afa6bacff0c09`. (These hashes were copied from the tracked record documents. No locked file was read or hashed by this run.)

**Not yet citable.** The adjudication criteria are Draft 1 with D1–D8 open (`docs/adjudication_criteria.md`, current SHA-256 `f9f56e0724b32ff26edf5506f80f76ed30ade1d2b5a9e0fdfc8ac6d3261af02b`); a hash of the signed-off version does not exist. The primary code set is open (D-01). Amendment (r) is a draft.

### 3.1 Option A — register now

> **Registration.** The analysis plan of this study (`docs/analysis_plan_prespecified.md`, SHA-256 `8b7e84cf…cdf76`, amendments (a)–(q), repository head `b12c57d`), the frozen note rule (commits `b8855f0`, `97954e0`), the 400-chart sample (SHA-256 `a23d903c…51da`), and the hashes of both prediction locks — the model predictions (SHA-256 `0b3d9a4d…7aca`) and the language-model answers (tag `llm-gold-lock-v1`, commit `41b155f`; hashes `00e74540…72a1`, `4e224981…1e2d`, `53b068fc…4cce`, `834b5df6…211c`) — were registered at [registry, identifier] on [date].
>
> **What the registration post-dates.** The registration was made after the following had been computed and, in the repository, published: the code × note cross-tabulation and the sample draw (August 2026); all computable-stage model, text and fusion results on the development and test partitions and the Aim 1c level-1 audit (19 September 2026); the language-model arm's development and test results (27 October 2026); the carry-over check and the exploratory analyses of 10 November 2026; the hierarchical Bayesian fusion of 27 November 2026; a transformer fine-tuning pilot of 29 November 2026; and two sensitivity analyses of ICD-9 571.9 (September and 18 December 2026). It is therefore not a pre-registration of any of these.
>
> **What the registration precedes.** No chart had been adjudicated on [date]. The registration precedes the sign-off of the adjudication criteria, the reviewer training round, all chart review, every comparison of either lock with chart review, and the Aim 1a weighted estimates.
>
> **Open at registration.** [State of D-01: the primary code set.] [State of the adjudication criteria: Draft 1 / signed off on (date), SHA-256 (hash).] [State of amendment (r).]

The third paragraph is true only if the registration is made before the first chart is adjudicated. The fourth is needed because a registration made today would register a plan in which the primary code set and the criteria are not settled; if either is settled first, the paragraph shrinks.

### 3.2 Option B — git history only

> **Registration.** This study is not registered. Its timing claims rest on the public git history of `https://github.com/kylesellers19/MIMIC_IV`: the rule freeze (commits `b8855f0`, `97954e0`; [tags `note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`, if pushed]), the pre-specification commit (`e2a4e1e`), the amendment commits (`6338243`, `2b32fde`, `646a027`, `b21098b`), the first lock (`92eaa88`; SHA-256 `0b3d9a4d…7aca`) and the second lock (tag `llm-gold-lock-v1`, commit `41b155f`).
>
> **What this history can and cannot show.** Commit dates are recorded by the author's machine. The repository has been on GitHub since 22 September 2026, and the dates of everything committed before then — the rule freeze, the cross-tabulation, the pre-specification and the September results — cannot be checked against an independent record. The pre-specification and the September results it is described as preceding reached GitHub together; so did amendments (h)–(j) and the results of 27 October, and amendment (q) and its results of 27 November. For those, the order rests on commit dates alone. Amendments (k)–(o) and (p) reached GitHub before the analyses they govern. The first lock has been on GitHub since 22 September 2026 and the second since 27 October 2026, both before any chart was adjudicated. [The date the repository became public, if later than 22 September 2026; no file in the repository records it.] [One sentence on the 27 November rewrite, if Kyle judges it belongs here.]

The first paragraph is close to methods `:339` as it stands. The second is new: no current document says which orderings the remote can show and which it cannot. Under this option the registration question closes without any outside identifier, and the manuscript's strongest independently checkable claim is the one about the locks.

### 3.3 Option C — register the unrun part

> **Registration.** The parts of this study that had not been run on [date] were registered at [registry, identifier] on that date: the adjudication criteria (version [n], SHA-256 [hash]), the reviewer procedure, the Aim 1a estimator (`scripts/aim1a_estimator.py`, SHA-256 [hash at registration; `34cdd0c6…3f5b` on 2026-12-18]) with its primary code set [as decided under D-01], and the comparison of both prediction locks with chart review — the model predictions (SHA-256 `0b3d9a4d…7aca`) and the language-model answers (tag `llm-gold-lock-v1`, commit `41b155f`; hashes `00e74540…72a1`, `4e224981…1e2d`, `53b068fc…4cce`, `834b5df6…211c`). No chart had been adjudicated on that date.
>
> **What the registration does not cover.** Everything computed before [date] is described in this paper as preceding registration: the note rule and its revision, the cross-tabulation and the sample draw, all computable-stage results, the language-model arm's development and test results, the exploratory analyses of 10 November 2026, the hierarchical Bayesian fusion, the transformer pilot and the 571.9 sensitivity analyses. For those, the timing claims rest on the git history, with the limits stated in [the paragraph of Option B].

This option cannot be filed today as written: it needs the criteria in a registrable version (D1–D8 and the sign-off), and it names a primary code set (D-01). It also takes Option B's second paragraph with it, because the unregistered part still rests on the git history.

### 3.4 What each option changes and what each blocks

| | A — register now | B — git history only | C — register the unrun part |
| --- | --- | --- | --- |
| Outside identifier | yes, for the plan and both locks | none | yes, for criteria, estimator and gold comparison |
| What gains an independent timestamp | plan as of today; both lock hashes; the fact that nothing was adjudicated by that date | nothing new | criteria; estimator; both lock hashes; the fact that nothing was adjudicated by that date |
| Disclosure the manuscript must carry | the post-dating paragraph (3.1) | the can-and-cannot paragraph (3.2) | both |
| Can be done today | yes, with D-01, the criteria and (r) declared open | yes | no — waits on criteria sign-off and D-01 |
| What it holds up | nothing; adjudication can start once the criteria are signed off | nothing | adjudication waits for the registration, which waits for the criteria and D-01 |
| Decisions it forces first | none, but each open item is registered as open | whether to push the two rule tags or narrow the tag sentences | D-01; D1–D8; whether (r) is in or out |
| Later amendments | each is a dated update to the registration | each is a commit, as now | each is a dated update, for the registered part |

Common to all three: the two rule tags are either pushed or the "git-tagged" sentences are narrowed to what the remote shows (section 2). That is a separate choice and is Kyle's.

---

## 4. Sentences that would have to change, by line

Line numbers are those of the working tree on 2026-12-18 (`docs/manuscript_methods_draft.md`, 381 lines; `docs/reference_standard.md`, 128 lines). "Change" means the sentence would be false or incomplete under that option. "—" means it stays true. Neither file was edited.

### 4.1 `docs/manuscript_methods_draft.md`

| Line | What it says now | A — register now | B — git history only | C — register the unrun part |
| --: | --- | --- | --- | --- |
| 5 (sentence 1) | "This study is **not registered with any public registry**." | change: registered, with identifier and date | — | change: registered in part |
| 5 (sentence 2) | "The word 'pre-registered' … should not be introduced." | — for everything already run; the sentence needs to say so | — | change: the word becomes true of the criteria, estimator and gold comparison only |
| 5 (sentence 3, i) | rule "frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`)" | change unless the tags are pushed | change unless the tags are pushed | change unless the tags are pushed |
| 5 (sentence 3, ii) | plan "committed … **before any model was trained and before any stratum-level rate was computed**, at commit `e2a4e1e…`" | incomplete: rests on a local commit date; plan and results were first pushed together on 22 September | incomplete: same, and under this option it is the claim the paragraph rests on | incomplete: same |
| 5 (last sentence) | "Three tracked files in this repository still use 'pre-registered' … they were not edited here" | **stale under every option**: the wording was three lines of one file, corrected on 2026-11-10 (commit `3aec3fb`) | same | same |
| 79 | "Both versions are git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`)." | change unless the tags are pushed | same | same |
| 81 | "frozen and tagged **before** the cross-tabulation was built"; re-tag as v1.1.1 "[PENDING researcher decision]" | change unless the tags are pushed; the pending marker has to be resolved if the registration cites the tag | change unless the tags are pushed | as A |
| 176 | gold-holdout rule "fixed before any model existed (… commit `e2a4e1e…`)" | incomplete in the same way as line 5 (ii) | incomplete, same | incomplete, same |
| 273 | "This is the audit trail establishing that the predictions predate the reference standard" | add the registration identifier and date; the sentence stays true | — | add the registration identifier and date; the sentence stays true |
| 287 | "No tag was created or moved." | — (true); read with line 81 | — | — |
| 339 | "**This study is not registered with any public registry.** Its timing claims rest on the repository's git history: frozen, tagged rules … Reviewers can verify that history only by inspecting the repository." | change: replace with the post-dating paragraph | incomplete: "tagged" (unless pushed); and it does not say which orderings the remote can show | change: replace with the two paragraphs of 3.3 |
| 365 | "The lock commit carries the tag `llm-gold-lock-v1`." | add the registration identifier | — | add the registration identifier |
| 371 | "scored against chart review only through the locked GOLD_HOLDOUT answers" | — | — | — |

Not timing claims about registration, listed so they are not missed in the same pass: line 56 ("a pre-specified code set, fixed … before any comparison was run and not expanded since") depends on D-01, not on registration; line 309 ("fixed **before fitting** in amendment (g)") is of the same kind as line 176.

### 4.2 `docs/reference_standard.md`

| Line | What it says now | A — register now | B — git history only | C — register the unrun part |
| --: | --- | --- | --- | --- |
| 31 | heading "Adjudication criteria, frozen in the repository before review" | — as a statement of the design, unless the criteria are included in the registration. Under every option it describes a freeze that has not happened yet (line 33 says Draft 1) | same | change: the criteria are registered |
| 33–37 | "DRAFT 1 — drafted, NOT yet locked. Requires clinician sign-off …" | — today; changes when the criteria are signed off, whichever option | same | must change before the registration can be filed |
| 94 | "adjudication criteria (§2) are **finalized and frozen in this repository before review starts** … No registry is claimed." | "No registry is claimed" changes if the registration includes the criteria; otherwise it needs to say the registration covers the plan and locks, not the criteria | — as a statement of the design; like line 31 it describes a freeze that has not happened yet | change: a registry is claimed for the criteria |
| 126 | "finalization of the adjudication criteria (§2) and their freeze in this repository, identifiable by commit. No registry is claimed." | as line 94 | — | change, as line 94; the remaining gate becomes sign-off, freeze and registration |
| 128 | "*Wording corrected 2026-11-10 (decision D-05, option 1) … No registration exists.*" | change: true on 2026-11-10, false after; needs a dated addition | — | change, same |

### 4.2a Further lines, from the companion file

Sections 4.1 and 4.2 list the sentences whose truth depends on which registration option is taken. `phase2_candidate_lines.md` casts wider: it tests every timing sentence against the git history as it stands. The lines below are ones it marks "no" or "partly" that are not in the tables above, because they are affected the same way under all three options. They are listed here so that one editing pass can cover them; the evidence for each is in that file. Two were re-checked here (methods `:116` against plan `:30` and the first commit of `docs/sld_subclassification.md`; reference standard `:128` against `:33`).

- **Methods draft.** `:116` — "Pre-specified secondary and sensitivity variants": the plan row for these (S4) was committed on 2026-09-19 with status "done", and the page that calls them pre-specified was first committed with the numbers (marked "no"). `:56` (code set "not expanded since" — holds; depends on D-01). `:144`, `:242`, `:277`, `:279`, `:285` — each refers to a commitment or a plan that is in a script or in a document not in the repository (the 7 September plan, the 19 September run file), not in the committed plan. `:347` — amendment (h) was written after dev/test results had been seen, as the plan itself says. `:360`, `:365` — statements that something was not looked at, which a git history cannot show.
- **Reference standard.** `:128` — the correction note says the three lines "now say what is true: the criteria are frozen", in the present tense; they are not frozen today. `:61`, `:110` — the note trigger called "pre-specified": the axis was named on 2026-08-04, the rule written and revised on 2026-08-17. `:86`, `:108`, `:118–120` — "adjustable" counts and "still open" design decisions that were settled when the rule was frozen and the sample drawn in August.

### 4.3 What remains of D-05

D-05 was partly closed on 2026-11-10: the three lines of `docs/reference_standard.md` (31, 94, 126) now follow its option 1 (`docs/run_2026-11-10/DECISIONS_FOR_KYLE.md:248`). What is left:

1. **The older methods draft outside this repository** (in Kyle's claude.ai project), which carries the sentence that the lexicon and criteria "are pre-registered". This run cannot see it. Untouched.
2. **Any slide, abstract or other document that reused that sentence.** Not in the repository. Untouched.
3. **Two stale statements inside the repository that still describe the wording as uncorrected:** methods `:5`, last sentence ("Three tracked files … still use … they were not edited here"), and `docs/tripod_ai_checklist.md:65` ("Three tracked files still carry that wording … and need correcting"). Both were true in September and are not true now. Both also say "three tracked files" where D-05 found three lines of one file.
4. **The word "finalized".** D-05 noted a second inaccuracy in the original sentence: the criteria are not finalized. `docs/reference_standard.md:94` and `:126` now state finalization as a condition to be met before review, which is accurate as a plan; `:33` and `docs/adjudication_criteria.md:3` say Draft 1. These stay consistent only as long as no document says the criteria *are* final before D1–D8 and the sign-off are done.
5. **The correction's own direction.** D-05 option 1 (describe the git trail) was applied. If Option A or C above is chosen, lines 94, 126 and 128 change again, in the other direction (section 4.2). D-05 therefore cannot be fully closed before D-04/N-07 is decided.
6. Remaining occurrences of the word in tracked files are not claims: methods `:5` (says the word is not used), `docs/reference_standard.md:128` (the correction note), `docs/tripod_ai_checklist.md:65`, and `scripts/run1110_phase2_docs.py:9, 143–155` (the strings the correction script replaced).

### 4.4 Sentences outside the two named files that carry the same claims

Not asked for, listed because the same decision touches them: `README.md:26` ("The study is not registered."); `docs/tripod_ai_checklist.md:65` (row O-1, "There is no registry entry"; also names the two rule tags); `docs/analysis_plan_prespecified.md:5` ("This is not a public registration") — a statement about the September commit, in a file this run may not edit and which changes only by amendment.

---

## 5. What is open after this phase

| Item | Whose | Blocks |
| --- | --- | --- |
| Which of A, B, C (D-04 / N-07) | Kyle | the manuscript's timing paragraphs; under C, the start of adjudication |
| Push the two rule tags, or narrow the "git-tagged" sentences | Kyle | methods `:5`, `:79`, `:81`, `:339`; checklist `:65` |
| Re-tag the rule file as v1.1.1 or leave it (methods `:81`) | Kyle | which rule identifier a registration cites |
| Whether the 27 November rewrite is disclosed, and where | Kyle | Option B's second paragraph |
| The external draft and any reuse of its sentence (D-05 items 1–2) | Kyle | closing D-05 |
| Whether the first lock gets a tag, as the second has | Kyle | nothing; a registration can cite its hash without one |
