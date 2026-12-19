#!/usr/bin/env python3
"""run_2026-12-18c Phase 4.2 — which registry entries change status under the strict rule, and where the manuscript
drafts cite an entry that is no longer verified. Reads the verifier's outputs and the drafts; edits nothing.

Before: docs/run_2026-11-10/results/citations.json (the last full verifier run, R01–R23) and, for R24–R27,
docs/run_2026-12-18b/results/phase9_citations_r24_r27.json. After: docs/run_2026-12-18c/results/citations/citations.json.
A draft line is listed when it contains one of the entry's search terms (surname, or the name the drafts use for a
tool or guideline). The term is reported with the line so a person can judge whether the line is a citation.
"""
import json, re
from pathlib import Path
import yaml

OLD = json.load(open("docs/run_2026-11-10/results/citations.json"))
OLD_B = json.load(open("docs/run_2026-12-18b/results/phase9_citations_r24_r27.json"))
NEW = json.load(open("docs/run_2026-12-18c/results/citations/citations.json"))
REG = yaml.safe_load(open("docs/references/registry.yaml"))["entries"]
DRAFTS = ["docs/manuscript_methods_draft.md", "docs/manuscript_results_skeleton.md",
          "docs/run_2026-12-18b/methods_p_q_DRAFT.md", "docs/run_2026-12-18b/aim1a_results_draft.md"]
TERMS = {"R06": [r"\bQuan\b"], "R07": [r"Charlson \(1987\)", r"Charlson et al", r"Charlson weights"],
         "R09": [r"Bio_ClinicalBERT", r"\bAlsentzer\b"], "R10": [r"Longformer", r"\bLi et al"],
         "R11": [r"\bJohnson\b"], "R12": [r"\bJohnson\b"], "R13": [r"TRIPOD\+AI", r"\bCollins\b"],
         "R14": [r"TRIPOD-LLM", r"\bGallifant\b"], "R15": [r"MI-CLAIM-GEN", r"\bMiao\b"], "R08": [r"\bVACS\b"],
         "R16": [r"PhysioNet\b.*(guidance|large language)"], "R22": [r"\bSclar\b"], "R23": [r"\bEgami\b"],
         "R28": [r"\bChung\b"]}


def status(i):
    if i in NEW["verified_ids"]:
        return "verified"
    return "unresolved" if i in NEW["unresolved_ids"] else "absent"


def old_status(i):
    if i in OLD["verified_ids"]:
        return "verified (" + OLD["verified_ids"][i]["confirmed_by"] + ")"
    if i in OLD["unresolved_ids"]:
        return "unresolved"
    if i in OLD_B.get("verified_ids", {}):
        return "verified in run (b) Phase 9 (" + OLD_B["verified_ids"][i]["confirmed_by"] + "); registry status unverified"
    if i in OLD_B.get("unresolved_ids", []):
        return "unresolved in run (b) Phase 9"
    return "not in registry"


rows, cites = [], []
for e in REG:
    i, short = e["id"], e["id"].split("_")[0]
    o, n = old_status(i), status(i)
    why = "; ".join(a.split(" rejected — ")[-1] for a in NEW.get("strict_rejections", {}).get(i, [])) or "—"
    changed = o.split(" ")[0] != n
    rows.append({"id": i, "before": o, "after": n, "changed": changed, "strict_rule_reason": why})
    if n != "verified":
        terms = TERMS.get(short) or ([rf"\b{re.escape(e['first_author'])}\b"] if e.get("first_author") else [])
        for d in DRAFTS:
            for ln, line in enumerate(Path(d).read_text().split("\n"), 1):
                hit = next((t for t in terms if re.search(t, line)), None)
                if hit:
                    cites.append({"id": i, "file": d, "line": ln, "term": hit.replace("\\b", "")})
out = {"status": rows, "draft_lines": cites,
       "changed": [r["id"] for r in rows if r["changed"]], "verified_after": [r["id"] for r in rows if r["after"] == "verified"]}
Path("docs/run_2026-12-18c/results/phase4_citation_status.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(out["changed"]), "status changes;", len(cites), "draft lines cite an entry that is not verified")
for c in cites:
    print(f"  {c['id'][:4]} {c['file']}:{c['line']}  [{c['term']}]")
