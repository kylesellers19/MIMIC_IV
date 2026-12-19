# Option B — git history only — manuscript edits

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

## 1. Option B — git history only

| file | line | exact old text (on that line) | exact new text |
| --- | --: | --- | --- |
| `docs/manuscript_methods_draft.md` | 339 | Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. Reviewers can verify that history only by inspecting the repository. | Its timing claims rest on the repository's public git history. GitHub's own record begins on 22 September 2026: the rule freeze, the pre-specification and the September results reached it in one push, as did amendments (h)–(j) with the results of 27 October and amendment (q) with its results, so for those the order rests on commit dates. Amendments (k)–(o) and (p) reached GitHub before the analyses they govern, and both prediction locks were on GitHub before any chart was adjudicated. |
| `README.md` | 26 | The study is not registered. | The study is not registered; its timing claims rest on the public git history, and the methods (item 15) say which orderings GitHub's own record can show. |

Lines that stay as they are under this option: methods `:5` sentences 1–2, `:273`, `:365`; reference standard `:94`, `:126`, `:128`; checklist `:65` (apart from 0a).
