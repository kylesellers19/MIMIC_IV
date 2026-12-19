# Option A — register now — manuscript edits

Each edit replaces the old text, which occurs once on that line, with the new text; no line is added or removed. The files' hashes at drafting are in `../README.md`; `scripts/phase6_packets.py` refuses to run if they have changed. Not applied.

## 0. Shared by every option

### 0a. Only if the rule tags are not pushed (decision `rule_tag_push`)

| file | line | exact old text (on that line) | exact new text |
| --- | --: | --- | --- |
| `docs/manuscript_methods_draft.md` | 5 | frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`) | frozen in commits `b8855f0` and `97954e0` (tagged `note-phenotype-v1.0.0` and `note-phenotype-v1.1.0` on the analysis machine only; the tags are not in the public repository) |
| `docs/manuscript_methods_draft.md` | 79 | Both versions are git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`). | Both versions are committed (`b8855f0`, `97954e0`) and tagged on the analysis machine only (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`); the tags are not in the public repository. |
| `docs/manuscript_methods_draft.md` | 81 | were frozen and tagged **before** the cross-tabulation | were frozen and committed **before** the cross-tabulation |
| `docs/tripod_ai_checklist.md` | 65 | the note rule frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`) before | the note rule frozen in commits `b8855f0` and `97954e0` (tagged on the analysis machine only) before |

### 0b. True under every option (what GitHub's record shows)

| file | line | exact old text (on that line) | exact new text |
| --- | --: | --- | --- |
| `docs/manuscript_methods_draft.md` | 5 | field `phase1_commit`). | field `phase1_commit`). That commit reached the public repository on 2026-09-22 in the same push as the September results, so this order rests on the commit dates, not on GitHub's record. |
| `docs/manuscript_methods_draft.md` | 176 | commit `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b`): GOLD_HOLDOUT | commit `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b`, published together with the first model results on 2026-09-22): GOLD_HOLDOUT |

## 1. Option A — register now

| file | line | exact old text (on that line) | exact new text |
| --- | --: | --- | --- |
| `docs/manuscript_methods_draft.md` | 5 | This study is **not registered with any public registry**. | The analysis plan (amendments (a)–(q)), the frozen note rule, the chart-review sample and the hashes of both GOLD_HOLDOUT prediction locks were **registered at [REGISTRY] ([IDENTIFIER]) on [DATE]**, after the computable-stage results had been computed and published (item 15). |
| `docs/manuscript_methods_draft.md` | 5 | The word "pre-registered" is not used anywhere in this draft and should not be introduced. | The word "pre-registered" is not used for anything computed before [DATE] and should not be introduced for it. |
| `docs/manuscript_methods_draft.md` | 273 | cannot be, and cannot be suspected of being, retrofitted. | cannot be, and cannot be suspected of being, retrofitted. The prediction file's hash was also registered at [REGISTRY] ([IDENTIFIER]) on [DATE]. |
| `docs/manuscript_methods_draft.md` | 339 | **This study is not registered with any public registry.** Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. Reviewers can verify that history only by inspecting the repository. | **This study was registered at [REGISTRY] ([IDENTIFIER]) on [DATE], after its computable-stage results.** The registration covers the analysis plan with amendments (a)–(q), the frozen note rule, the chart-review sample and the hashes of both GOLD_HOLDOUT prediction locks, and precedes all chart review. It is not a pre-registration of anything computed before that date. For earlier work the timing claims rest on the public git history, with the limits stated in the registration: the pre-specification, amendments (h)–(j) and amendment (q) each reached GitHub in the same push as results, so their order rests on commit dates. |
| `docs/manuscript_methods_draft.md` | 365 | The lock commit carries the tag `llm-gold-lock-v1`. | The lock commit carries the tag `llm-gold-lock-v1`; its four hashes were registered at [REGISTRY] ([IDENTIFIER]) on [DATE]. |
| `docs/reference_standard.md` | 94 | No registry is claimed. | The criteria are not part of the registration of [DATE] ([REGISTRY], [IDENTIFIER]), which covers the analysis plan, the sample and the two prediction locks. |
| `docs/reference_standard.md` | 126 | No registry is claimed. | The registration of [DATE] ([REGISTRY], [IDENTIFIER]) does not cover the criteria. |
| `docs/reference_standard.md` | 128 | identifiable by commit.* | identifiable by commit. Updated [DATE]: a registration now exists ([REGISTRY], [IDENTIFIER]); it covers the analysis plan, the sample and the two prediction locks, not the criteria.* |
| `README.md` | 26 | The study is not registered. | The plan, the note rule, the sample and both prediction locks were registered on [DATE] ([REGISTRY], [IDENTIFIER]), after the computable-stage results; the registration says so. |
| `docs/tripod_ai_checklist.md` | 65 | **There is no registry entry.** | **Registered at [REGISTRY] ([IDENTIFIER]) on [DATE], after the computable-stage results; the registration covers the plan, the rule, the sample and both lock hashes.** |
