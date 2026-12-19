# run_2026-12-18b Phase 11: the Phase 7 dry gate re-run with scripts/apply_decisions.py added. Uses a temporary GIT_INDEX_FILE copy; the real index is untouched.
import os, sys, json, subprocess
S = sys.argv[1]
os.environ["GIT_INDEX_FILE"] = f"{S}/gate_index"
sys.path.insert(0, os.getcwd())
from scripts import run1110_push_gate as G
paths = ["docs/run_2026-12-18", "docs/run_2026-12-18b", "docs/sensitivity_5719_v2.md", "tests/test_aim1a_domain.py",
         "tests/test_run1110_push_gate_recovery.py", "scripts/push_rule_tags.sh", "scripts/run1218_ndx_sensitivity.py", "scripts/apply_decisions.py"]
mod = [l[3:] for l in subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.splitlines() if l.startswith(" M")]
subprocess.run(["git", "add", "--", *paths, *mod], check=True)
orig = G.check_frozen
G.check_frozen = lambda start: orig({"frozen": start["frozen"], "locked": {}})   # locked GOLD artifacts not opened
res = G.run_gate(G.REMOTE)
staged = subprocess.run(["git", "diff", "--cached", "--name-only", "HEAD"], capture_output=True, text=True).stdout.split()
out = {"files_staged_in_temp_index": len(staged), "all_pass": res["all_pass"],
       "checks": {k: {"pass": c["pass"], "findings_total": len(c["findings"]),
                      "findings": [{x: f[x] for x in f if x in ("file", "line", "kind", "column", "key", "problem")} for f in c["findings"]]}
                  for k, c in res["checks"].items()},
       "note": "locked (GOLD_HOLDOUT) artifacts were not hashed: check (g) covered the frozen group only"}
json.dump({"staged": staged, **out}, open(f"{S}/dry_gate_result_phase11.json", "w"), indent=1)
print(json.dumps({k: (v["pass"], v["findings_total"]) for k, v in out["checks"].items()}), "files", len(staged), "ALL_PASS", res["all_pass"])
