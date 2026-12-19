#!/usr/bin/env python3
"""run_2026-12-18c — the full push gate (every check, (g) included with the lock records) over every new and
changed file of runs 2026-12-18, -18b and -18c, on a temporary copy of the git index. The real index is not
touched. Writes a per-file pass/fail table.

    scripts/run0919_env.sh docs/run_2026-12-18c/scripts/full_gate.py <scratch dir> <out json>

Files that belong to none of the three runs (docs/run_2026-11-29/, scripts/llm_timing_test.py,
docs/adjudication/criteria_revision_proposal.md) are left out on purpose.
"""
import json, os, shutil, subprocess, sys
from collections import defaultdict

S, OUT = sys.argv[1], sys.argv[2]
os.makedirs(S, exist_ok=True)
shutil.copy(".git/index", f"{S}/gate_index")
os.environ["GIT_INDEX_FILE"] = f"{S}/gate_index"
sys.path.insert(0, os.getcwd())
from scripts import run1110_push_gate as G

RUNS = ["docs/run_2026-12-18", "docs/run_2026-12-18b", "docs/run_2026-12-18c", "docs/sensitivity_5719_v2.md",
        "tests/test_aim1a_domain.py", "tests/test_run1110_push_gate_recovery.py", "tests/test_run1110_push_gate_c.py",
        "tests/test_report_scripts_fixes.py", "tests/test_verify_citations_c.py",
        "scripts/push_rule_tags.sh", "scripts/run1218_ndx_sensitivity.py", "scripts/apply_decisions.py"]
RUNS = [p for p in RUNS if os.path.exists(p)]
mod = [l[3:] for l in subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.splitlines()
       if l[:2].strip() == "M"]
extra = [p for p in sys.argv[3:]]
subprocess.run(["git", "add", "--", *RUNS, *mod, *extra], check=True)
res = G.run_gate(G.REMOTE)
staged = subprocess.run(["git", "diff", "--cached", "--name-only", G.REMOTE], capture_output=True, text=True).stdout.split()
per = defaultdict(list)
for k, c in res["checks"].items():
    for f in c["findings"]:
        per[f["file"].split("::")[-1]].append({"check": k, **{x: f[x] for x in ("line", "kind", "column", "key", "problem") if x in f}})
out = {"base": res["base"], "head": res["head"], "files": len(staged), "all_pass": res["all_pass"],
       "checks": {k: {"pass": c["pass"], "findings_total": len(c["findings"])} for k, c in res["checks"].items()},
       "lock_record_artifacts_checked": res["checks"]["g_frozen_hashes"].get("lock_record_artifacts_checked"),
       "per_file": {p: ("pass" if p not in per else per[p]) for p in staged},
       "flagged_outside_staged": {p: v for p, v in per.items() if p not in staged}}
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(json.dumps(out["checks"]), "files", len(staged), "ALL_PASS", res["all_pass"])
for p, v in per.items():
    print("  FLAG", p, [(x["check"], x.get("line")) for x in v][:8])
