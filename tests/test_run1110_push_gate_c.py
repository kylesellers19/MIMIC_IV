"""run_2026-12-18c Phase 2: push-gate check (e) category columns, and check (g) against the lock records.
Invented data only. No MIMIC file and no locked file is opened."""
import hashlib, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scripts import run1110_push_gate as G


def _all(text):
    return set(range(1, len(text.splitlines()) + 1))


# ------------------------------------------------------------------------------------------- (e)
BINNED = """| admissions | subjects | % |
| --- | --: | --: |
| 1 | 93,852 | 58.3% |
| 2 | 29,525 | 18.3% |
| 3-5 | 25,485 | 15.8% |
| 6+ | 12,257 | 7.6% |
"""


def test_bin_labels_are_not_counts():
    assert G.check_small_counts("x.md", BINNED, _all(BINNED)) == []


def test_small_count_in_a_plain_count_column_still_flagged():
    t = "| cell | admissions |\n| --- | --: |\n| A | 7 |\n| B | 1,204 |\n"
    assert [f["line"] for f in G.check_small_counts("x.md", t, _all(t))] == [3]


def test_small_count_beside_a_bin_column_still_flagged():
    t = "| admissions | subjects |\n| --- | --: |\n| 1 | 4 |\n| 2-3 | 1,500 |\n| 4+ | 900 |\n"
    f = G.check_small_counts("x.md", t, _all(t))
    assert [(x["line"], x["column"]) for x in f] == [(3, "subjects")]


def test_suppressed_cell_does_not_make_a_column_categorical():
    t = "| cell | charts |\n| --- | --: |\n| A | <11 |\n| B | 3 |\n| C | 120 |\n"
    assert [f["line"] for f in G.check_small_counts("x.md", t, _all(t))] == [4]


def test_open_bin_forms():
    for lab in ("6+", "≥6", ">=6", "3–5", "**10+**"):
        assert G.BIN_LABEL.match(lab), lab
    for lab in ("<11", "7", "1,204", "A"):
        assert not G.BIN_LABEL.match(lab), lab


def test_only_added_lines_are_checked():
    t = "| cell | admissions |\n| --- | --: |\n| A | 7 |\n"
    assert G.check_small_counts("x.md", t, set()) == []


# ------------------------------------------------------------------------------------------- (g)
def _records(tmp_path, content=b"locked-bytes"):
    d = tmp_path
    (d / "models").mkdir()
    (d / "preds").mkdir()
    files = {"pred.parquet": content, "models/m1.cbm": b"m1", "preds/p1.parquet": b"p1",
             "gold/labels.parquet": b"lab", "gold/manifest.json": b"{}"}
    (d / "gold").mkdir()
    for k, v in files.items():
        (d / k).write_bytes(v)
    h = {k: hashlib.sha256(v).hexdigest() for k, v in files.items()}
    a = {"file": str(d / "pred.parquet"), "sha256": h["pred.parquet"],
         "models": {"m1.cbm": {"sha256": h["models/m1.cbm"]}}, "prediction_files": {"p1.parquet": h["preds/p1.parquet"]}}
    b = {"files": {str(d / "gold/labels.parquet"): {"sha256": h["gold/labels.parquet"]}},
         "manifest": {"path": str(d / "gold/manifest.json"), "sha256": h["gold/manifest.json"]}}
    (d / "a.json").write_text(json.dumps(a))
    (d / "b.json").write_text(json.dumps(b))
    return {"predictions": str(d / "a.json"), "llm": str(d / "b.json")}


def test_lock_records_match(tmp_path, monkeypatch):
    rec = _records(tmp_path)
    monkeypatch.setattr(G, "LOCK_MODEL_DIR", str(tmp_path / "models"))
    monkeypatch.setattr(G, "LOCK_PRED_DIR", str(tmp_path / "preds"))
    assert len(G.lock_record_hashes(rec)) == 5
    assert G.check_lock_records(rec) == []


def test_lock_record_drift_and_missing(tmp_path, monkeypatch):
    rec = _records(tmp_path)
    monkeypatch.setattr(G, "LOCK_MODEL_DIR", str(tmp_path / "models"))
    monkeypatch.setattr(G, "LOCK_PRED_DIR", str(tmp_path / "preds"))
    (tmp_path / "pred.parquet").write_bytes(b"changed")
    (tmp_path / "gold/manifest.json").unlink()
    probs = sorted(f["problem"] for f in G.check_lock_records(rec))
    assert probs == ["hash differs from lock record", "missing"]


def test_locked_files_are_hashed_not_parsed(tmp_path, monkeypatch):
    rec = _records(tmp_path)
    monkeypatch.setattr(G, "LOCK_MODEL_DIR", str(tmp_path / "models"))
    monkeypatch.setattr(G, "LOCK_PRED_DIR", str(tmp_path / "preds"))
    import pandas as pd

    def boom(*a, **k):
        raise AssertionError("a locked file was parsed")
    monkeypatch.setattr(pd, "read_parquet", boom)
    assert G.check_lock_records(rec) == []


def test_real_lock_records_name_the_gate_locked_group():
    """The two tracked lock records name exactly the files in the gate's locked group (paths only)."""
    start = json.load(open(f"{G.RES}/frozen_hashes_start.json"))
    assert set(G.lock_record_hashes()) == set(start["locked"])
