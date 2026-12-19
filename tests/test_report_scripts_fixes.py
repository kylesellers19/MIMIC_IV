"""run_2026-12-18c Phase 3: the four report-writing scripts reproduce the pages as corrected on 2026-12-18.

Each script runs on a copy (its output goes to a temporary folder) and the result is compared with the tracked
page. Nothing tracked is written. Three scripts read tracked results JSON only; comorbid_cluster's full run reads
MIMIC and is skipped where the data are absent (its rendering is also tested on invented data).
"""
import json, os, shutil, subprocess, sys

import pandas as pd
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


@pytest.fixture(autouse=True)
def _cwd(monkeypatch):
    monkeypatch.chdir(ROOT)


def _read(p):
    with open(p) as fh:
        return fh.read()


# ------------------------------------------------------------------ run0919_aim1b_reports.py
def test_aim1b_reports_reproduce_corrected_pages(tmp_path):
    r = subprocess.run([sys.executable, "scripts/run0919_aim1b_reports.py", "all", "--out", str(tmp_path)],
                       capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stderr
    for page in ("aim1b_structured.md", "aim1b_notes.md", "aim1b_fusion.md"):
        assert _read(tmp_path / page) == _read(f"docs/{page}"), page


def test_aim1b_reports_default_still_targets_docs():
    from scripts import run0919_aim1b_reports as R
    assert R.OUT == "docs"


# ------------------------------------------------------------------ run1127_hier_fusion.py
@pytest.mark.parametrize("tag,page", [("", "docs/aim1b_hier_fusion.md"), ("_S23", "docs/aim1b_hier_fusion_S23.md")])
def test_hier_fusion_page_from_stored_results(tmp_path, tag, page):
    from scripts import run1127_hier_fusion as H
    rp = f"docs/run_2026-11-27/results/hier_fusion{tag}.json"
    out = tmp_path / f"h{tag}.md"
    H.write_doc(str(out), json.load(open(rp)), rp, tag)      # no refit, no rescoring: the page writer only
    assert _read(out) == _read(page)


# ------------------------------------------------------------------ comorbid_cluster.py
def test_comorbid_render_on_invented_frame():
    from scripts import comorbid_cluster as C
    f = pd.DataFrame({"subject_id": [1, 1, 2, 3, 3, 3], "code_positive": [1, 0, 0, 1, 1, 1],
                      "cell": ["code+/note+", "code-/note+", "code-/note+", "code+/note+", "code+/note-", "code-/note-"],
                      "charlson": [3, 2, 1, 4, 2, 0]})
    L, n_rz, cross, flip = C.render(f)
    assert C.CHARLSON_HEADING in L
    assert "full index, liver categories included" in C.CHARLSON_HEADING
    assert (n_rz, cross, flip) == (2, 1, 1)


def _have_mimic():
    from scripts.masld_config import DATA
    return os.path.exists(f"{DATA}/diagnoses_icd.csv.gz") and os.path.exists("data/processed/aim1a_frame.parquet")


@pytest.mark.skipif(not _have_mimic(), reason="MIMIC diagnoses or the frame are not on this machine")
def test_comorbid_full_run_matches_page(tmp_path):
    env = dict(os.environ, SCRATCH=str(tmp_path))
    r = subprocess.run([sys.executable, "scripts/comorbid_cluster.py"], capture_output=True, text=True, cwd=ROOT,
                       env=dict(env, PYTHONPATH=ROOT))
    assert r.returncode == 0, r.stderr
    frag = _read(tmp_path / "frag_step5.md").rstrip("\n").split("\n")
    page = _read("docs/predefinition_descriptives.md").split("\n")
    i = page.index(frag[0])
    assert page[i:i + len(frag)] == frag


# ------------------------------------------------------------------ run1110_manuscript_llm.py
def test_manuscript_llm_blocks_reproduce_corrected_pages(tmp_path, monkeypatch):
    from scripts import run1110_manuscript_llm as M
    pages = {"METHODS": "docs/manuscript_methods_draft.md", "RESULTS": "docs/manuscript_results_skeleton.md",
             "CHECK": "docs/tripod_ai_checklist.md"}
    for k, p in pages.items():
        dst = tmp_path / os.path.basename(p)
        shutil.copy(p, dst)
        monkeypatch.setattr(M, k, str(dst))
    monkeypatch.setattr(M, "CONSTANTS_OUT", str(tmp_path / "constants.json"))
    M.main()
    for p in pages.values():
        assert _read(tmp_path / os.path.basename(p)) == _read(p), p


def test_charlson_validation_can_still_extract_the_crosswalk():
    """scripts/run0919_charlson_validation.py execs the text between "CH = {" and "def rex(" of this script."""
    src = _read("scripts/comorbid_cluster.py")
    ns = {}
    exec(src[src.index("CH = {"):src.index("def rex(")], ns)
    assert len(ns["CH"]) == 17 and ns["CH"]["mild_liver"][0] == 1
