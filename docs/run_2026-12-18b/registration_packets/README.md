# Registration packets (run_2026-12-18b, Phase 6)

There are three packets, one for each option in `docs/run_2026-12-18/phase2_registration.md` §3:

- `A_register_now/`
- `B_git_history_only/`
- `C_register_unrun_part/`

**Nothing has been submitted.** No registry was contacted and no account was made. Which option, if any, is decision `registration` (D-04 / N-07) in `DECISIONS.yaml`. No option is preferred here.

Each packet holds three files:
- `REGISTRATION.md`: the text, with every field filled;
- `ATTACHMENTS.md`: what to attach and its hashes;
- `MANUSCRIPT_EDITS.md`: exact edits, by line.

## The only blanks, and why

Three tokens appear wherever their value cannot exist until a registration is filed:

| token | what it is |
| --- | --- |
| `[REGISTRY]` | the registry's name, which is part of Kyle's choice |
| `[IDENTIFIER]` | the identifier it assigns |
| `[DATE]` | the filing date |

`B_git_history_only` has none of them. Every other field (hashes, tags, commits, dates, the state of open decisions) is filled with its value as of 2026-12-18. Where a value will be different if a decision is taken first, the packet says which field and which decision.

## Facts common to all three packets

**Repository.** `https://github.com/kylesellers19/MIMIC_IV`, public. The default and only branch is `run/2026-09-19`, at head `b12c57d34c50bf5dd4f0bdcf723f2672711371c8`. GitHub records its last push as 2026-11-27T14:23:38Z. The repository record was created at 2026-09-22T17:44:35Z and the branch at 17:46:46Z.

**Plan.** `docs/analysis_plan_prespecified.md`, SHA-256 `8b7e84cf69074916bbed79c0013315d892cdbe011995851f6e16c618a9cfdf76`, the same at HEAD and in the working tree. It contains amendments (a)–(q).

**Plan commits, and when GitHub first had each.** From GitHub's activity record, which matches this clone's push record to the second (`docs/run_2026-12-18b/audit_trail_record.md` §2):

| part | commit | commit date (local) | first on GitHub (UTC) | published with results? |
| --- | --- | --- | --- | --- |
| rule v1.0.0 | `b8855f0f8c7c0280bc34de6b728767d78b855a2f` | 2026-08-17 | 2026-09-22 17:46:46Z | yes, with all September results |
| rule v1.1.0 | `97954e02a3bbc5023b7c4e57e931c9ad9415b0c1` | 2026-08-17 | 2026-09-22 17:46:46Z | yes |
| pre-specification, amendments (a)–(g) | `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b` | 2026-09-19 12:24 −04:00 | 2026-09-22 17:46:46Z | yes |
| first lock (model GOLD predictions) | `92eaa88` | 2026-09-19 17:50 −04:00 | 2026-09-22 17:46:46Z | (is a results commit) |
| (h)–(j) | `6338243172923a9e313438f3cd7bf239e9952156` | 2026-10-27 13:03 −04:00 | 2026-10-27 17:13:20Z | yes, with the preliminary LLM results |
| second lock (LLM GOLD answers) | `41b155f5b58a00367dfa0f71585ab3f563a2b2dc` | 2026-10-27 18:11 −04:00 | 2026-10-28 00:22:08Z | no |
| (k)–(o), rows S18–S22 | `2b32fdee1ef57c8240fc2c6a88b22dbb6af59a48` | 2026-11-10 22:20 −05:00 | 2026-11-11 03:20:48Z | no; analyses pushed 03:32:43Z |
| (p) | `646a02777cc441aa739691cf89b394acb0fed91f` | 2026-11-11 07:35 −05:00 | 2026-11-11 12:35:45Z | no |
| (q), row S23 | `b21098bd7e69abfdeb9193a092d5de9145c0ebb4` | 2026-11-27 08:13 −05:00 | 2026-11-27 14:04:45Z | yes, with the (q) run |

**Tags.**
- `llm-gold-lock-v1`: tag object `a9823718e22c1aaeca6e4ebef38cf1c6ffa1a643` → `41b155f`. It is on GitHub, and GitHub records no time for the tag push.
- `note-phenotype-v1.0.0`: `41ad829` → `b8855f0`. Local only.
- `note-phenotype-v1.1.0`: `776c29f` → `97954e0`. Local only.

Whether the two rule tags are pushed is decision `rule_tag_push`. The script `scripts/push_rule_tags.sh` is written and has not been run.

**The 27 November rewrite.** Before the first publication of three commits, the local branch was rewritten twice with `git filter-branch`. The originals `15b7445`, `24977a8` and `149f856` became `6970db3`, `b21098b` and `ae99aa3`.
- No file under `docs/` differs, and the plan blob is identical.
- The differences are comment lines in four Spark modules and in the two fusion scripts, and one invented test-fixture string.
- None of the original commits exists on GitHub, and GitHub records no force push. Details: `audit_trail_record.md` §1.

Whether and where this is disclosed is part of the `registration` decision. Each packet's text has a sentence for it, marked as such.

**Rule, code set, sample, partitions.**
- `scripts/note_phenotype.py`: `9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282`
- `docs/note_phenotype_spec.md`: `4954823ae0a692a8b6c09a44663905daaac049fe386de42919f3be13a0367016`
- `sql/masld_coded.sql`: `26f0ca07b3b82d16d2ecda2e977f6beb5a5375c6350528426da8f9e562f2455e`
- sample `data/processed/aim1a_sample.parquet`: `a23d903c0a5533318cbabbf66d410f44c410a75be001d69e9d20b16cf85151da`. 400 charts, seed 20260818, drawn in commit `eee89eaa64f6f932a69cd3182d04ce5767f47f8c`.
- `data/processed/splits_v1.parquet`: `3802d725ca5b48566c862b45b0fcf6c8fad631fea178945075e82aa58e74b6e9`

These are the hashes taken at the start of this run. Phase 11 re-hashes them.

**Locks.** The hashes below are copied from the tracked records; no locked file was opened.
- **First lock.** Prediction file `0b3d9a4d256568534772adef66435986b3fda96238cf146b9593f721601e7aca`. Record `docs/run_2026-09-19/results/locked_predictions.json`, `b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357`.
- **Second lock.** Admission labels `00e7454053184c8805bc298fca3dbf655d6ef5edbdaeed3a58c1186464cc72a1`, sentence answers `4e224981bcdaae046104bf741b331bb1cd1072260e93d2bb3dbbc24e9cd21e2d`, extractor output `53b068fc359d1030b0c534faa221c7eb646e4594c42316d3889b2358f8f74cce`, run manifest `834b5df6e288787bd317a47f367902ab7a4c6c27d98b557e99ab3451b749211c`. Record `docs/run_2026-10-27/results/llm_gold_lock.json`, `5cbfcb52e701e5e8f8225a8d6183c1ba8d2db8b1f83e57db003afa6bacff0c09`. Document `docs/llm_gold_lock.md`, `17ea17a295ecda2834f988fb7e0f289065a95f35ee6a8c4ffc06cbd555b99269`.

**State of open items on 2026-12-18.**
- **D-01 (the primary code set):** open. Both versions of every D-01 number are in `docs/run_2026-12-18b/aim1a_results_draft.md`.
- **Adjudication criteria:** Draft 1, with D1–D8 open. `docs/adjudication_criteria.md` SHA-256 is `f9f56e0724b32ff26edf5506f80f76ed30ade1d2b5a9e0fdfc8ac6d3261af02b`.
- **Amendment (r):** a draft. Decision 1 was taken on 2026-12-02; decisions 2–5 are open.
- **Amendments (s) and (t):** drafts written on 2026-12-18.
- **Charts adjudicated:** none.

**What the manuscript edits apply to.** Line numbers are those of these files:

| file | SHA-256 | lines |
| --- | --- | --- |
| `docs/manuscript_methods_draft.md` (working tree, with this run's edits at lines 5, 186, 194, 198, 221, 252, 253, 299, 371) | `e1fcc43c14670516c2365cf28939c5f4a464afba6d024b13040055301d99fb46` | 381 |
| `docs/reference_standard.md` | `28ce290835ffac73ee46dc805b9456564f26f9698a206141e111ded3f2656941` | 128 |
| `README.md` | `80f5b49bbd17640e661904c307d71a7e5646b10a846a2a02f07443e6fd735c27` | 323 |
| `docs/tripod_ai_checklist.md` (working tree, after Phase 8) | `e32d7d852062ba55da8d075adc603f8af193d2ba84c2621886857d817a1ee0ec` | 125 |

Every edit replaces text within one line, so the numbers stay valid while the edits are applied in any order. Each "old" text was checked to occur exactly once on its line.

**Edits shared by all three options.** These depend on `rule_tag_push`, not on the registration option. They are in each packet's §0 so that each packet stands alone:
- the "git-tagged" sentences at methods `:5`, `:79`, `:81` and checklist `:65`, if the tags are not pushed;
- the "same push" clarifications at methods `:5` (ii) and `:176`.
