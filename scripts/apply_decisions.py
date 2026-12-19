#!/usr/bin/env python3
"""run_2026-12-18b Phase 10 — stage the pre-drafted text for every filled choice in a DECISIONS.yaml.

"Stage" means: write into a staging folder for Kyle to review. This script edits no file in the repository, runs
no git command that changes anything, pushes nothing and runs no analysis. Every path it writes is checked to lie
inside --staging.

What it stages, per decision (anything else gets a dated entry in DECISION_RECORD.md):
  registration         the chosen packet's edits (docs/run_2026-12-18b/registration_packets/<option>/edits.json)
                       applied to COPIES of the methods draft, reference standard, README and checklist under
                       <staging>/manuscript/, plus the packet's REGISTRATION.md and ATTACHMENTS.md
  rule_tag_push        do_not_push: the four one-line 'not git-tagged' edits on the same copies;
                       push: <staging>/commands/push_rule_tags.txt naming scripts/push_rule_tags.sh (not run)
  D-01                 keep / drop: the Aim 1a draft with every "⟦D-01 · keep X · drop Y⟧" replaced by X or Y
  amendment_s / _t     sign_as_drafted / sign_with_changes: the draft's proposed text, to append to the plan
  amendment_r_2.._5    once all four are filled: the (r) draft's proposed text with the choices listed on top
  suppression_cleanup  P-2_replace_files: the corrected copies under <staging>/suppression/<target path>
Each edit is checked against the SHA-256 its packet records; a file that has changed since is reported as a
conflict in SUMMARY.json and left unstaged.

Usage:
  scripts/run0919_env.sh scripts/apply_decisions.py --decisions <copy of DECISIONS.yaml> --staging <folder>
The canonical docs/run_2026-12-18b/DECISIONS.yaml is refused unless --allow-real is given.
"""
import argparse, datetime, hashlib, json, os, re, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "docs/run_2026-12-18b"
CANONICAL = RUN / "DECISIONS.yaml"
PACKETS = RUN / "registration_packets"
DRAFT_A1A = RUN / "aim1a_results_draft.md"
DRAFTS = {"amendment_s": RUN / "amendment_s_DRAFT.md", "amendment_t": RUN / "amendment_t_DRAFT.md",
          "amendment_r": ROOT / "docs/run_2026-11-29/AMENDMENT_r_DRAFT.md"}
CORRECTED = RUN / "suppression_corrected"
D01 = re.compile(r"⟦D-01 · keep (.*?) · drop (.*?)⟧")


class Stager:
    def __init__(self, staging):
        self.root = Path(staging).resolve()
        if self.root == ROOT or ROOT in self.root.parents and not str(self.root).startswith(str(RUN)):
            sys.exit("refusing: --staging must be outside the repository or inside docs/run_2026-12-18b/")
        self.root.mkdir(parents=True, exist_ok=True)
        self.copies, self.summary, self.record = {}, {"staged": [], "conflicts": [], "errors": [], "recorded_only": []}, []

    def path(self, rel):
        p = (self.root / rel).resolve()
        assert self.root in p.parents or p == self.root, f"refusing to write outside staging: {p}"
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def write(self, rel, text):
        self.path(rel).write_text(text)
        self.summary["staged"].append(str(rel))

    # ---- manuscript copies -------------------------------------------------------------------------------
    def copy_of(self, rel, expect_sha):
        if rel not in self.copies:
            src = ROOT / rel
            sha = hashlib.sha256(src.read_bytes()).hexdigest()
            if sha != expect_sha:
                self.summary["conflicts"].append({"file": rel, "expected_sha256": expect_sha, "found": sha})
                self.copies[rel] = None
            else:
                self.copies[rel] = src.read_text().split("\n")
        return self.copies[rel]

    def edit(self, e, expect):
        lines = self.copy_of(e["file"], expect[e["file"]])
        if lines is None:
            return False
        line = lines[e["line"] - 1]
        if line.count(e["old"]) != 1:
            self.summary["conflicts"].append({"file": e["file"], "line": e["line"], "problem": "old text not found once on its line"})
            return False
        lines[e["line"] - 1] = line.replace(e["old"], e["new"])
        return True

    def flush_copies(self):
        for rel, lines in self.copies.items():
            if lines is not None:
                self.write(Path("manuscript") / rel, "\n".join(lines))


def proposed_text(draft):
    """The text between the first '---' after 'Proposed text' and the next '---'."""
    t = draft.read_text().split("\n")
    i = next(k for k, l in enumerate(t) if l.startswith("Proposed text"))
    a = next(k for k in range(i, len(t)) if t[k].strip() == "---")
    b = next(k for k in range(a + 1, len(t)) if t[k].strip() == "---")
    return "\n".join(t[a + 1:b]).strip() + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--decisions", required=True)
    ap.add_argument("--staging", required=True)
    ap.add_argument("--allow-real", action="store_true")
    a = ap.parse_args()
    dec_path = Path(a.decisions).resolve()
    if dec_path == CANONICAL.resolve() and not a.allow_real:
        sys.exit("refusing: this is the canonical DECISIONS.yaml; validate on a copy, or pass --allow-real")
    doc = yaml.safe_load(dec_path.read_text())
    S = Stager(a.staging)
    today = datetime.date.today().isoformat()
    by_id = {d["id"]: d for d in doc["decisions"]}
    chosen = {}
    for d in doc["decisions"]:
        c = str(d.get("choice") or "").strip()
        if not c:
            continue
        keys = [k.strip() for k in c.split(",")]
        bad = [k for k in keys if k not in d["options"]]
        if bad:
            S.summary["errors"].append({"id": d["id"], "unknown_option": bad, "valid": list(d["options"])})
            continue
        chosen[d["id"]] = keys
        S.record.append(f"- **{d['id']}** — {d['title']}: chose `{c}` ({'; '.join(d['options'][k]['means'] for k in keys)}). Memo: {d['memo']}.")

    tags = chosen.get("rule_tag_push", [])
    # ---- registration (+ the shared edits) ----------------------------------------------------------------
    if "registration" in chosen:
        opt = chosen["registration"][0]
        pk = json.loads((PACKETS / opt / "edits.json").read_text())
        exp = pk["applies_to_sha256"]
        group = pk["shared_always"] + pk["option_edits"] + (pk["shared_if_tags_not_pushed"] if "do_not_push" in tags else [])
        n = sum(S.edit(e, exp) for e in group)
        for f in ("REGISTRATION.md", "ATTACHMENTS.md", "MANUSCRIPT_EDITS.md"):
            S.write(Path("registration") / f, (PACKETS / opt / f).read_text())
        S.summary["registration_edits_applied"] = f"{n} of {len(group)}"
    elif "do_not_push" in tags:
        pk = json.loads((PACKETS / "B_git_history_only" / "edits.json").read_text())
        n = sum(S.edit(e, pk["applies_to_sha256"]) for e in pk["shared_if_tags_not_pushed"])
        S.summary["tag_edits_applied"] = f"{n} of {len(pk['shared_if_tags_not_pushed'])}"
    if "push" in tags:
        S.write("commands/push_rule_tags.txt",
                "# Not run by apply_decisions.py. Kyle runs, from the repository root:\n"
                "zsh scripts/push_rule_tags.sh          # dry run first\n"
                "zsh scripts/push_rule_tags.sh --yes    # pushes the two rule tags only if every check and the gate pass\n")
    S.flush_copies()
    # ---- D-01 -------------------------------------------------------------------------------------------------
    if chosen.get("D-01", [None])[0] in ("keep", "drop"):
        k = chosen["D-01"][0]
        txt = D01.sub(lambda m: m.group(1) if k == "keep" else m.group(2), DRAFT_A1A.read_text())
        txt = f"<!-- staged by apply_decisions.py on {today}: D-01 = {k}; every both-ways number replaced by its {k} value -->\n" + txt
        S.write(f"aim1a/aim1a_results_draft_{k}.md", txt)
    # ---- amendments (s), (t) ------------------------------------------------------------------------------------
    for am in ("amendment_s", "amendment_t"):
        c = chosen.get(am, [None])[0]
        if c in ("sign_as_drafted", "sign_with_changes"):
            head = f"## <n>. Amendment dated <date committed>\n\n" + (
                "> EDIT BEFORE APPENDING: Kyle chose to sign with changes.\n\n" if c == "sign_with_changes" else "")
            S.write(f"amendments/{am}_to_append.md", head + proposed_text(DRAFTS[am]))
    # ---- amendment (r) ---------------------------------------------------------------------------------------
    rk = [f"amendment_r_{i}" for i in (2, 3, 4, 5)]
    if all(k in chosen for k in rk):
        top = "\n".join(f"- decision {k[-1]}: `{','.join(chosen[k])}` — {by_id[k]['options'][chosen[k][0]]['means']}" for k in rk)
        S.write("amendments/amendment_r_to_append.md",
                "## <n>. Amendment dated <date committed>\n\n> Decisions 2–5 as recorded in DECISIONS.yaml; the bracketed choices in the text below are to be rewritten to match before appending:\n"
                + top + "\n\n" + proposed_text(DRAFTS["amendment_r"]))
    elif any(k in chosen for k in rk):
        S.summary["recorded_only"].append("amendment (r): not staged until decisions 2–5 are all filled")
    # ---- suppression -----------------------------------------------------------------------------------------
    if "P-2_replace_files" in chosen.get("suppression_cleanup", []):
        man = []
        for src in sorted(CORRECTED.rglob("*")):
            if src.is_file() and src.name != "MANIFEST.md":
                rel = src.relative_to(CORRECTED)
                S.write(Path("suppression") / rel, src.read_text())
                man.append(f"- `{rel}` ← `docs/run_2026-12-18b/suppression_corrected/{rel}`")
        S.write("suppression/STAGED_MANIFEST.md", "# Corrected copies staged for replacement (not applied)\n\n" + "\n".join(man) + "\n")
    # ---- record --------------------------------------------------------------------------------------------
    handled = {"registration", "rule_tag_push", "D-01", "amendment_s", "amendment_t", "suppression_cleanup", *rk}
    S.summary["recorded_only"] += [k for k in chosen if k not in handled]
    S.write("DECISION_RECORD.md", f"# Decisions recorded {today} (from `{dec_path.name}`)\n\n" + "\n".join(S.record) + "\n")
    S.write("SUMMARY.json", json.dumps({**S.summary, "decisions_file": str(dec_path), "filled": len(chosen)}, indent=1, ensure_ascii=False))
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in S.summary.items()}, ensure_ascii=False))
    sys.exit(1 if S.summary["errors"] or S.summary["conflicts"] else 0)


if __name__ == "__main__":
    main()
