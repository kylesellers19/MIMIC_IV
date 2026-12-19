"""run_2026-12-18b Phase 7.3 — tests for push-gate check (h): counts below 11 recoverable by arithmetic.
Synthetic tables only; no study data."""
import json
import os
import sys

sys.path.insert(0, os.getcwd())
from scripts import run1110_push_gate as G


def kinds(bad):
    return sorted(b["kind"] for b in bad)


def md(*rows):
    return "\n".join(rows)


def test_h1_percentage_over_a_small_known_denominator_fails():
    t = md("| cell | n | discharge summary % |", "| --- | --: | --: |",
           "| A | 80 | 92.5% |",     # 74 of 80: complement 6 -> fails
           "| B | 150 | 50.0% |",    # 75 of 150 -> passes
           "| C | 70 | 10.0% |")     # 7 of 70 -> fails
    bad = G.check_recovery("docs/t.md", t, {3, 4, 5})
    assert [(b["line"], b["kind"]) for b in bad] == [(3, "h1_percentage_implies_small_count"), (5, "h1_percentage_implies_small_count")]


def test_h1_only_added_lines_count_and_ordinary_shares_of_large_n_pass():
    t = md("| cell | n | share |", "| --- | --: | --: |", "| A | 80 | 92.5% |", "| B | 22,799 | 0.03% |", "| C | 22,799 | 45.0% |")
    # row 3 (6 of 80 by complement) is not an added line, so it is not reported
    assert [b["line"] for b in G.check_recovery("docs/t.md", t, {4, 5})] == [4]   # 0.03% of 22,799 is 7
    assert G.check_recovery("docs/t.md", t, {5}) == []
    assert G.check_recovery("docs/t.md", t, set()) == []


def test_h1_json_percentage_with_sibling_denominator():
    obj = {"by_cell": {"A": {"n": 80, "has_dc_pct": 92.5, "has_rad_pct": 50.0}, "B": {"n": 150, "has_dc_pct": 60.0}}}
    text = json.dumps(obj, indent=1)
    added = set(range(1, len(text.splitlines()) + 1))
    bad = G.check_recovery("docs/r.json", text, added)
    assert [b["key"] for b in bad] == ["has_dc_pct"] and bad[0]["kind"] == "h1_percentage_implies_small_count"
    assert G.check_recovery("docs/r.json", text, set()) == []


def test_h2_paired_columns_differing_by_one_to_ten_fail():
    t = md("| cell | n current | n revised |", "| --- | --: | --: |", "| A | 80 | 74 |", "| B | 150 | 150 |", "| C | 70 | 95 |")
    bad = G.check_recovery("docs/t.md", t, {3, 4, 5})
    assert [(b["line"], b["kind"]) for b in bad] == [(3, "h2_paired_counts_differ_by_1_to_10")]


def test_h2_paired_rows_keep_and_drop_fail_when_difference_is_small():
    t = md("| | code+/note+ | code−/note+ | code+/note− |", "| --- | --: | --: | --: |",
           "| Primary, keep | 5,027 | 22,799 | 713 |", "| Primary, drop | 5,015 | 22,811 | 685 |",
           "| Variant, keep | 3,739 | 19,248 | 335 |", "| Variant, drop | 3,735 | 19,252 | 330 |")
    bad = G.check_recovery("docs/t.md", t, {3, 4, 5, 6})
    assert {(b["line"], b["column"]) for b in bad} == {(6, "code+/note+"), (6, "code−/note+"), (6, "code+/note−")}


def test_h3_suppressed_cell_with_row_total_fails_with_two_suppressed_passes():
    t = md("| stratum | A n | B n | C n | total n |", "| --- | --: | --: | --: | --: |",
           "| x | 40 | <11 | 30 | 75 |", "| y | <11 | <11 | 30 | 45 |")
    bad = G.check_recovery("docs/t.md", t, {3, 4})
    assert [(b["line"], b["kind"]) for b in bad] == [(3, "h3_suppressed_cell_follows_from_row_total")]


def test_h3_suppressed_cell_with_column_total_fails():
    t = md("| group | admissions |", "| --- | --: |", "| a | 120 |", "| b | <11 |", "| c | 300 |", "| Total | 425 |")
    bad = G.check_recovery("docs/t.md", t, {3, 4, 5, 6})
    assert [(b["line"], b["kind"]) for b in bad] == [(4, "h3_suppressed_cell_follows_from_column_total")]
    t2 = md("| group | admissions |", "| --- | --: |", "| a | 120 |", "| b | <11 |", "| c | <11 |", "| Total | 425 |")
    assert G.check_recovery("docs/t.md", t2, {3, 4, 5, 6}) == []


def test_h_ignores_non_count_columns_and_unpaired_headers():
    t = md("| model | auroc keep | auroc drop | rank |", "| --- | --: | --: | --: |", "| a | 0.857 | 0.851 | 3 |")
    assert G.check_recovery("docs/t.md", t, {3}) == []
    t = md("| cell | n | m |", "| --- | --: | --: |", "| A | 80 | 74 |")
    assert G.check_recovery("docs/t.md", t, {3}) == []


def test_h_is_wired_into_run_gate_results():
    src = open("scripts/run1110_push_gate.py").read()
    assert 'res["checks"]["h_recoverable_small_counts"]' in src and "check_recovery(p, text_of(p)" in src


def test_h1_skips_shares_of_the_table_total_and_shares_of_another_population():
    t = md("| cell | n | % of all |", "| --- | --: | --: |", "| A | 3,739 | 2.70% |", "| B | 335 | 0.24% |", "| C | 134,529 | 97.06% |")
    assert G.check_recovery("docs/t.md", t, {3, 4, 5}) == []
    t = md("| cell | n | share |", "| --- | --: | --: |", "| A | 3,739 | 2.70% |", "| B | 335 | 0.24% |", "| C | 134,529 | 97.06% |")
    assert G.check_recovery("docs/t.md", t, {3, 4, 5}) == []      # column adds to 100
