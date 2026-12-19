#!/usr/bin/env python3
"""run_2026-12-18b Phase 9 — run scripts/verify_citations.py on registry entries R24-R27 only, with every output
redirected into this run's folder (and raw API responses to an untracked folder under data/processed/), so no tracked file is written.
The acceptance rules are the verifier's own, unchanged. Only citation strings leave the machine."""
import sys, tempfile
from pathlib import Path
import yaml
sys.path.insert(0, "scripts")
import verify_citations as V

RUN = V.ROOT / "docs/run_2026-12-18b"
reg = yaml.safe_load(V.REG.read_text())
keep = [e for e in reg["entries"] if e["id"].startswith(("R24_", "R25_", "R26_", "R27_"))]
assert len(keep) == 4, [e["id"] for e in keep]
tmp = Path(tempfile.mkdtemp()) / "registry_r24_r27.yaml"
tmp.write_text(yaml.safe_dump({"entries": keep}, allow_unicode=True, sort_keys=False))
V.REG = tmp
V.OUT_VERIFIED = RUN / "results/phase9_verified_r24_r27.md"
V.OUT_UNRESOLVED = RUN / "results/phase9_unresolved_r24_r27.md"
V.OUT_JSON = RUN / "results/phase9_citations_r24_r27.json"
V.RAW_DIR = V.ROOT / "data/processed/run_2026-12-18b_scratch/citations"   # untracked; must sit under the repo root
V.main()
