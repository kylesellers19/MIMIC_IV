#!/usr/bin/env python3
"""run_2026-12-18b Phase 6 — write the three registration packets.

For each option it writes REGISTRATION.md, ATTACHMENTS.md, MANUSCRIPT_EDITS.md and edits.json (machine-readable,
used by scripts/apply_decisions.py). Every edit replaces text within one line. Before writing, each edit is
checked: its old text occurs exactly once on its line and once in its file, and applying all of an option's
edits to an in-memory copy keeps every file's line count. Nothing in the repository is edited by this script.
"""
import hashlib, json, os

OUT = "docs/run_2026-12-18b/registration_packets"
M, R, RD, CK = "docs/manuscript_methods_draft.md", "docs/reference_standard.md", "README.md", "docs/tripod_ai_checklist.md"
EXPECT = {M: "e1fcc43c14670516c2365cf28939c5f4a464afba6d024b13040055301d99fb46",
          R: "28ce290835ffac73ee46dc805b9456564f26f9698a206141e111ded3f2656941",
          RD: "80f5b49bbd17640e661904c307d71a7e5646b10a846a2a02f07443e6fd735c27",
          CK: "e32d7d852062ba55da8d075adc603f8af193d2ba84c2621886857d817a1ee0ec"}
REG = "[REGISTRY]"; ID = "[IDENTIFIER]"; DATE = "[DATE]"

# ------------------------------------------------------------------ edits shared by all options (section 0)
TAGS_NOT_PUSHED = [  # apply only if decision rule_tag_push = do_not_push
    (M, 5, "frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`)",
     "frozen in commits `b8855f0` and `97954e0` (tagged `note-phenotype-v1.0.0` and `note-phenotype-v1.1.0` on the analysis machine only; the tags are not in the public repository)"),
    (M, 79, "Both versions are git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`).",
     "Both versions are committed (`b8855f0`, `97954e0`) and tagged on the analysis machine only (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`); the tags are not in the public repository."),
    (M, 81, "were frozen and tagged **before** the cross-tabulation",
     "were frozen and committed **before** the cross-tabulation"),
    (CK, 65, "the note rule frozen and git-tagged (`note-phenotype-v1.0.0`, `note-phenotype-v1.1.0`) before",
     "the note rule frozen in commits `b8855f0` and `97954e0` (tagged on the analysis machine only) before"),
]
SAME_PUSH = [  # true under every option; what GitHub's record shows about order
    (M, 5, "field `phase1_commit`).",
     "field `phase1_commit`). That commit reached the public repository on 2026-09-22 in the same push as the September results, so this order rests on the commit dates, not on GitHub's record."),
    (M, 176, "commit `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b`): GOLD_HOLDOUT",
     "commit `e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b`, published together with the first model results on 2026-09-22): GOLD_HOLDOUT"),
]

REWRITE_SENTENCE = ("[Disclosure of the 27 November rewrite — keep, shorten or delete under decision `registration`:] "
                    "On 27 November 2026, before three commits were first published, the local history was rewritten; "
                    "no file under `docs/` and no line of the analysis plan changed, the differences being comment lines "
                    "in six code files and one invented test string, and the original commits were never published.")
CAN_CANNOT = ("Commit dates are recorded by the author's machine. GitHub's record begins on 22 September 2026, when the "
              "repository was created and its branch first pushed. Everything committed before then — the rule freeze, "
              "the cross-tabulation, the pre-specification and the September results — reached GitHub in that first push, "
              "so their order rests on commit dates alone. The same holds for amendments (h)–(j) and the results of 27 October "
              "(pushed together on 27 October 2026) and for amendment (q) and its results (pushed together on 27 November 2026). "
              "Amendments (k)–(o) reached GitHub 12 minutes before the analyses they govern (11 November 2026, 03:20 and 03:32 UTC), "
              "and amendment (p) reached it alone, the same morning. The first lock has been on GitHub since 22 September 2026 and "
              "the second since 28 October 2026 (00:22 UTC), both before any chart was adjudicated. GitHub records no force push. "
              "The rule tags `note-phenotype-v1.0.0` and `v1.1.0` [are not / were pushed on (date) and are] on GitHub.")

OPT = {}
# ------------------------------------------------------------------ Option A
OPT["A_register_now"] = {
    "title": "Option A — register now",
    "registration": [
        f"**Registration.** The analysis plan of this study (`docs/analysis_plan_prespecified.md`, SHA-256 `8b7e84cf69074916bbed79c0013315d892cdbe011995851f6e16c618a9cfdf76`, amendments (a)–(q), repository `https://github.com/kylesellers19/MIMIC_IV`, branch `run/2026-09-19`, head `b12c57d34c50bf5dd4f0bdcf723f2672711371c8`), the frozen note rule (commits `b8855f0f8c7c0280bc34de6b728767d78b855a2f`, `97954e02a3bbc5023b7c4e57e931c9ad9415b0c1`; `scripts/note_phenotype.py` SHA-256 `9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282`; specification `4954823ae0a692a8b6c09a44663905daaac049fe386de42919f3be13a0367016`), the coded definition (`sql/masld_coded.sql`, `26f0ca07b3b82d16d2ecda2e977f6beb5a5375c6350528426da8f9e562f2455e`), the 400-chart sample (SHA-256 `a23d903c0a5533318cbabbf66d410f44c410a75be001d69e9d20b16cf85151da`, seed 20260818, commit `eee89eaa64f6f932a69cd3182d04ce5767f47f8c`), the partitions (`3802d725ca5b48566c862b45b0fcf6c8fad631fea178945075e82aa58e74b6e9`), and the hashes of both GOLD_HOLDOUT prediction locks — the model predictions (SHA-256 `0b3d9a4d256568534772adef66435986b3fda96238cf146b9593f721601e7aca`; record `b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357`, commit `92eaa88`) and the language-model answers (tag `llm-gold-lock-v1`, commit `41b155f5b58a00367dfa0f71585ab3f563a2b2dc`; hashes `00e7454053184c8805bc298fca3dbf655d6ef5edbdaeed3a58c1186464cc72a1`, `4e224981bcdaae046104bf741b331bb1cd1072260e93d2bb3dbbc24e9cd21e2d`, `53b068fc359d1030b0c534faa221c7eb646e4594c42316d3889b2358f8f74cce`, `834b5df6e288787bd317a47f367902ab7a4c6c27d98b557e99ab3451b749211c`) — were registered at {REG}, {ID}, on {DATE}.",
        "**What the registration post-dates.** It was made after the following had been computed and published in the repository: the code × note cross-tabulation and the sample draw (August 2026, first public 22 September 2026); all computable-stage model, text and fusion results on the development and test partitions and the Aim 1c level-1 audit (19 September 2026); the language-model arm's development and test results (27 October 2026); the carry-over check and the exploratory analyses of 10–11 November 2026; the hierarchical Bayesian fusion (27 November 2026); a transformer fine-tuning pilot (29 November 2026, not published); and the ICD-9 571.9 sensitivity analyses (September and 18 December 2026). It is therefore not a pre-registration of any of these. " + CAN_CANNOT,
        "**What the registration precedes.** No chart had been adjudicated on " + DATE + ". The registration precedes the sign-off of the adjudication criteria, the reviewer training round, all chart review, every comparison of either lock with chart review, and the Aim 1a weighted estimates.",
        "**Open at registration** (state on 2026-12-18; update any that is settled before filing). The primary code set is undecided between the pre-specified four codes and the same set without ICD-9 571.9 (D-01); both versions of every affected computable-stage number are reported. The adjudication criteria are Draft 1 (`docs/adjudication_criteria.md`, SHA-256 `f9f56e0724b32ff26edf5506f80f76ed30ade1d2b5a9e0fdfc8ac6d3261af02b`), with eight design questions open and no clinician sign-off. Amendment (r) (a fine-tuned transformer arm) is a draft; amendments (s) (a phenotype-code-free diagnosis count) and (t) (the Aim 1b metric list) are drafts.",
        REWRITE_SENTENCE,
    ],
    "attach": [
        ("`docs/analysis_plan_prespecified.md` at `b12c57d`", "8b7e84cf69074916bbed79c0013315d892cdbe011995851f6e16c618a9cfdf76", "the plan as registered"),
        ("`docs/note_phenotype_spec.md`", "4954823ae0a692a8b6c09a44663905daaac049fe386de42919f3be13a0367016", "the rule specification"),
        ("`scripts/note_phenotype.py`", "9bc69d128fb2b89024a4733ad08db0e3db7d10216d7090ab931fa7e002956282", "the rule implementation"),
        ("`sql/masld_coded.sql`", "26f0ca07b3b82d16d2ecda2e977f6beb5a5375c6350528426da8f9e562f2455e", "the coded definition"),
        ("`docs/run_2026-09-19/results/locked_predictions.json`", "b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357", "first lock record (hashes only)"),
        ("`docs/aim1b_locked_predictions.md`", "518ada23edea3089fb5835b842ce05cdc6167ed233ce93cf2b390653a3418c6c", "first lock, rendered"),
        ("`docs/llm_gold_lock.md`", "17ea17a295ecda2834f988fb7e0f289065a95f35ee6a8c4ffc06cbd555b99269", "second lock record"),
        ("`docs/run_2026-10-27/results/llm_gold_lock.json`", "5cbfcb52e701e5e8f8225a8d6183c1ba8d2db8b1f83e57db003afa6bacff0c09", "second lock record, machine-readable"),
        ("`docs/run_2026-12-18b/audit_trail_record.md`", "(hash at the commit that adds it)", "push ordering and the rewrite, if disclosed; it must be committed first"),
    ],
    "edits": [
        (M, 5, "This study is **not registered with any public registry**.",
         f"The analysis plan (amendments (a)–(q)), the frozen note rule, the chart-review sample and the hashes of both GOLD_HOLDOUT prediction locks were **registered at {REG} ({ID}) on {DATE}**, after the computable-stage results had been computed and published (item 15)."),
        (M, 5, "The word \"pre-registered\" is not used anywhere in this draft and should not be introduced.",
         f"The word \"pre-registered\" is not used for anything computed before {DATE} and should not be introduced for it."),
        (M, 273, "cannot be, and cannot be suspected of being, retrofitted.",
         f"cannot be, and cannot be suspected of being, retrofitted. The prediction file's hash was also registered at {REG} ({ID}) on {DATE}."),
        (M, 339, "**This study is not registered with any public registry.** Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. Reviewers can verify that history only by inspecting the repository.",
         f"**This study was registered at {REG} ({ID}) on {DATE}, after its computable-stage results.** The registration covers the analysis plan with amendments (a)–(q), the frozen note rule, the chart-review sample and the hashes of both GOLD_HOLDOUT prediction locks, and precedes all chart review. It is not a pre-registration of anything computed before that date. For earlier work the timing claims rest on the public git history, with the limits stated in the registration: the pre-specification, amendments (h)–(j) and amendment (q) each reached GitHub in the same push as results, so their order rests on commit dates."),
        (M, 365, "The lock commit carries the tag `llm-gold-lock-v1`.",
         f"The lock commit carries the tag `llm-gold-lock-v1`; its four hashes were registered at {REG} ({ID}) on {DATE}."),
        (R, 94, "No registry is claimed.",
         f"The criteria are not part of the registration of {DATE} ({REG}, {ID}), which covers the analysis plan, the sample and the two prediction locks."),
        (R, 126, "No registry is claimed.",
         f"The registration of {DATE} ({REG}, {ID}) does not cover the criteria."),
        (R, 128, "identifiable by commit.*",
         f"identifiable by commit. Updated {DATE}: a registration now exists ({REG}, {ID}); it covers the analysis plan, the sample and the two prediction locks, not the criteria.*"),
        (RD, 26, "The study is not registered.",
         f"The plan, the note rule, the sample and both prediction locks were registered on {DATE} ({REG}, {ID}), after the computable-stage results; the registration says so."),
        (CK, 65, "**There is no registry entry.**",
         f"**Registered at {REG} ({ID}) on {DATE}, after the computable-stage results; the registration covers the plan, the rule, the sample and both lock hashes.**"),
    ],
}
# ------------------------------------------------------------------ Option B
OPT["B_git_history_only"] = {
    "title": "Option B — git history only",
    "registration": [
        "**Registration.** This study is not registered. Its timing claims rest on the public git history of `https://github.com/kylesellers19/MIMIC_IV` (branch `run/2026-09-19`, head `b12c57d34c50bf5dd4f0bdcf723f2672711371c8`): the rule freeze (commits `b8855f0f8c7c0280bc34de6b728767d78b855a2f`, `97954e02a3bbc5023b7c4e57e931c9ad9415b0c1`; tags `note-phenotype-v1.0.0`, `note-phenotype-v1.1.0` [on the analysis machine only / pushed on (date)]), the pre-specification commit (`e2a4e1e5b2bade9f7f8cb07a7d546a23e57b1b9b`), the amendment commits (`6338243172923a9e313438f3cd7bf239e9952156`, `2b32fdee1ef57c8240fc2c6a88b22dbb6af59a48`, `646a02777cc441aa739691cf89b394acb0fed91f`, `b21098bd7e69abfdeb9193a092d5de9145c0ebb4`), the first lock (`92eaa88`; prediction file SHA-256 `0b3d9a4d256568534772adef66435986b3fda96238cf146b9593f721601e7aca`) and the second lock (tag `llm-gold-lock-v1`, commit `41b155f5b58a00367dfa0f71585ab3f563a2b2dc`).",
        "**What this history can and cannot show.** " + CAN_CANNOT,
        REWRITE_SENTENCE,
    ],
    "attach": [
        ("nothing is filed", "—", "the repository is the record; `docs/run_2026-12-18b/audit_trail_record.md` would need committing if the manuscript cites it"),
    ],
    "edits": [
        (M, 339, "Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. Reviewers can verify that history only by inspecting the repository.",
         "Its timing claims rest on the repository's public git history. GitHub's own record begins on 22 September 2026: the rule freeze, the pre-specification and the September results reached it in one push, as did amendments (h)–(j) with the results of 27 October and amendment (q) with its results, so for those the order rests on commit dates. Amendments (k)–(o) and (p) reached GitHub before the analyses they govern, and both prediction locks were on GitHub before any chart was adjudicated."),
        (RD, 26, "The study is not registered.",
         "The study is not registered; its timing claims rest on the public git history, and the methods (item 15) say which orderings GitHub's own record can show."),
    ],
}
# ------------------------------------------------------------------ Option C
OPT["C_register_unrun_part"] = {
    "title": "Option C — register the unrun part",
    "registration": [
        f"**Registration.** The parts of this study not yet run on {DATE} were registered at {REG}, {ID}, on that date: the adjudication criteria (version [n — Draft 1 today; needs sign-off before filing], SHA-256 [hash at sign-off; `f9f56e0724b32ff26edf5506f80f76ed30ade1d2b5a9e0fdfc8ac6d3261af02b` for Draft 1]), the reviewer procedure (`docs/adjudication/reviewer_brief.md`, SHA-256 `64e0e0d52b32019874a7320967cc445e8d5b7cbe3fad4c2f2cd01690a9bea964` today), the Aim 1a estimator (`scripts/aim1a_estimator.py`, SHA-256 `34cdd0c681ed968da18d062f58a5967df3c3c1450f9cd6d9e88400f3b7003f5b` at `b12c57d`; `744f12ba8c93703c436c8c3524d2a3ac610396e37d618e5995ac6db6fd2b208d` in the working tree of 2026-12-18 with the domain path, uncommitted — the registered hash is that of the committed version at filing) with its primary code set [the D-01 choice; open today], the 400-chart sample (`a23d903c0a5533318cbabbf66d410f44c410a75be001d69e9d20b16cf85151da`), and the comparison of both prediction locks with chart review — the model predictions (SHA-256 `0b3d9a4d256568534772adef66435986b3fda96238cf146b9593f721601e7aca`) and the language-model answers (tag `llm-gold-lock-v1`, commit `41b155f5b58a00367dfa0f71585ab3f563a2b2dc`; hashes `00e7454053184c8805bc298fca3dbf655d6ef5edbdaeed3a58c1186464cc72a1`, `4e224981bcdaae046104bf741b331bb1cd1072260e93d2bb3dbbc24e9cd21e2d`, `53b068fc359d1030b0c534faa221c7eb646e4594c42316d3889b2358f8f74cce`, `834b5df6e288787bd317a47f367902ab7a4c6c27d98b557e99ab3451b749211c`). No chart had been adjudicated on that date.",
        "**What the registration does not cover.** Everything computed before " + DATE + " precedes registration: the note rule and its revision, the cross-tabulation and the sample draw, all computable-stage results, the language-model arm's development and test results, the exploratory analyses of 10–11 November 2026, the hierarchical Bayesian fusion, the transformer pilot and the 571.9 sensitivity analyses. For those, the timing claims rest on the git history. " + CAN_CANNOT,
        "**Cannot be filed as written on 2026-12-18.** It needs the criteria in a signed-off version (D1–D8 and the sign-off) and a primary code set (D-01). Those two fields are the only ones above whose value does not exist yet, apart from registry, identifier and date.",
        REWRITE_SENTENCE,
    ],
    "attach": [
        ("`docs/adjudication_criteria.md` (signed-off version)", "hash at sign-off (Draft 1: `f9f56e07…1af02b`)", "the registered criteria"),
        ("`docs/reference_standard.md`", "28ce290835ffac73ee46dc805b9456564f26f9698a206141e111ded3f2656941 (today)", "the reference-standard design"),
        ("`docs/adjudication/reviewer_brief.md`", "64e0e0d52b32019874a7320967cc445e8d5b7cbe3fad4c2f2cd01690a9bea964 (today)", "reviewer procedure"),
        ("`scripts/aim1a_estimator.py` (committed version at filing)", "34cdd0c6…3f5b at `b12c57d`; 744f12ba…208d in today's working tree", "the estimator, with the domain path if committed"),
        ("`docs/run_2026-09-19/results/locked_predictions.json`", "b6e27a4b1cc41462c299f37d2c428196127fd9930ae3897be0c4c603bdbb8357", "first lock record"),
        ("`docs/llm_gold_lock.md`", "17ea17a295ecda2834f988fb7e0f289065a95f35ee6a8c4ffc06cbd555b99269", "second lock record"),
        ("`docs/run_2026-10-27/results/llm_gold_lock.json`", "5cbfcb52e701e5e8f8225a8d6183c1ba8d2db8b1f83e57db003afa6bacff0c09", "second lock record, machine-readable"),
        ("`docs/run_2026-12-18b/audit_trail_record.md`", "(hash at the commit that adds it)", "for the unregistered part; must be committed first"),
    ],
    "edits": [
        (M, 5, "This study is **not registered with any public registry**.",
         f"The parts of this study not run before {DATE} — the adjudication criteria, the reviewer procedure, the Aim 1a estimator and the comparison of both GOLD_HOLDOUT locks with chart review — were **registered at {REG} ({ID}) on {DATE}**; everything earlier was not registered (item 15)."),
        (M, 5, "The word \"pre-registered\" is not used anywhere in this draft and should not be introduced.",
         "The word \"pre-registered\" may be used of the criteria, the estimator and the gold comparison only, and should not be introduced for anything else."),
        (M, 273, "cannot be, and cannot be suspected of being, retrofitted.",
         f"cannot be, and cannot be suspected of being, retrofitted. The prediction file's hash was also registered at {REG} ({ID}) on {DATE}, before any chart was adjudicated."),
        (M, 339, "**This study is not registered with any public registry.** Its timing claims rest on the repository's git history: frozen, tagged rules before the cross-tabulation was built, and a pre-specification commit before any model was trained. Reviewers can verify that history only by inspecting the repository.",
         f"**The unrun part of this study was registered at {REG} ({ID}) on {DATE}**: the adjudication criteria, the reviewer procedure, the Aim 1a estimator with its primary code set, and the comparison of both prediction locks with chart review. Everything computed earlier was not registered; for it the timing claims rest on the public git history, in which the pre-specification, amendments (h)–(j) and amendment (q) each reached GitHub in the same push as results, so their order rests on commit dates."),
        (M, 365, "The lock commit carries the tag `llm-gold-lock-v1`.",
         f"The lock commit carries the tag `llm-gold-lock-v1`; its four hashes were registered at {REG} ({ID}) on {DATE}."),
        (R, 94, "No registry is claimed.",
         f"The frozen criteria were registered at {REG} ({ID}) on {DATE}."),
        (R, 126, "No registry is claimed.",
         "Registration of the frozen criteria follows the freeze and precedes the first adjudication."),
        (R, 128, "identifiable by commit.*",
         f"identifiable by commit. Updated {DATE}: the criteria, the reviewer procedure, the estimator and the gold comparison were registered ({REG}, {ID}).*"),
        (RD, 26, "The study is not registered.",
         f"The unrun part (criteria, reviewer procedure, estimator, gold comparison) was registered on {DATE} ({REG}, {ID}); everything computed earlier rests on the public git history."),
        (CK, 65, "**There is no registry entry.**",
         f"**The unrun part was registered at {REG} ({ID}) on {DATE}; everything computed earlier was not.**"),
    ],
}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def check(edits):
    files = {}
    for f, ln, old, new in edits:
        if f not in files:
            assert sha(f) == EXPECT[f], f"{f} changed since the packets were drafted"
            files[f] = open(f).read().split("\n")
        line = files[f][ln - 1]
        assert line.count(old) == 1, (f, ln, old[:50], line.count(old))
        files[f][ln - 1] = line.replace(old, new)
    return files


def md_edits(edits):
    L = ["| file | line | exact old text (on that line) | exact new text |", "| --- | --: | --- | --- |"]
    esc = lambda s: s.replace("|", "\\|")
    for f, ln, old, new in edits:
        L.append(f"| `{f}` | {ln} | {esc(old)} | {esc(new)} |")
    return L


for key, o in OPT.items():
    allx = SAME_PUSH + o["edits"]
    check(allx)
    check(TAGS_NOT_PUSHED + allx)            # both sets together stay applicable
    d = f"{OUT}/{key}"
    os.makedirs(d, exist_ok=True)
    reg = [f"# {o['title']} — registration text", "",
           "Not submitted. Fields `[REGISTRY]`, `[IDENTIFIER]` and `[DATE]` exist only at filing; bracketed choices name the decision they wait on. Facts and hashes: `../README.md`.", ""]
    for p in o["registration"]:
        reg += [f"> {p}", ">"]
    reg = reg[:-1] + [""]
    open(f"{d}/REGISTRATION.md", "w").write("\n".join(reg))
    at = [f"# {o['title']} — files to attach", "", "Never attach a data file (sample, frame, splits, predictions, answers): they are credentialed derivatives under the PhysioNet agreement. Their hashes are in the registration text.", "",
          "| file | SHA-256 | why |", "| --- | --- | --- |"] + [f"| {a} | `{h}` | {w} |" if not h.startswith(("(", "—", "hash", "34cd")) else f"| {a} | {h} | {w} |" for a, h, w in o["attach"]] + [""]
    open(f"{d}/ATTACHMENTS.md", "w").write("\n".join(at))
    ed = [f"# {o['title']} — manuscript edits", "",
          "Each edit replaces the old text, which occurs once on that line, with the new text; no line is added or removed. "
          "The files' hashes at drafting are in `../README.md`; `scripts/phase6_packets.py` refuses to run if they have changed. Not applied.", "",
          "## 0. Shared by every option", "", "### 0a. Only if the rule tags are not pushed (decision `rule_tag_push`)", ""] + md_edits(TAGS_NOT_PUSHED) + \
         ["", "### 0b. True under every option (what GitHub's record shows)", ""] + md_edits(SAME_PUSH) + \
         ["", f"## 1. {o['title']}", ""] + md_edits(o["edits"]) + [""]
    if key == "B_git_history_only":
        ed += ["Lines that stay as they are under this option: methods `:5` sentences 1–2, `:273`, `:365`; reference standard `:94`, `:126`, `:128`; checklist `:65` (apart from 0a).", ""]
    open(f"{d}/MANUSCRIPT_EDITS.md", "w").write("\n".join(ed))
    json.dump({"option": key, "applies_to_sha256": EXPECT,
               "shared_if_tags_not_pushed": [dict(zip(("file", "line", "old", "new"), e)) for e in TAGS_NOT_PUSHED],
               "shared_always": [dict(zip(("file", "line", "old", "new"), e)) for e in SAME_PUSH],
               "option_edits": [dict(zip(("file", "line", "old", "new"), e)) for e in o["edits"]]},
              open(f"{d}/edits.json", "w"), indent=1, ensure_ascii=False)
    print(key, "edits", len(o["edits"]), "+ shared", len(SAME_PUSH), "+ tag-conditional", len(TAGS_NOT_PUSHED))
