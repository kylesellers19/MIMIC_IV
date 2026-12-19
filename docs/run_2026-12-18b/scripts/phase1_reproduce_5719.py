#!/usr/bin/env python3
"""run_2026-12-18b Phase 1.3 — reproduce docs/run_2026-12-18/results/phase1_domain_5719.json through the
domain path added to scripts/aim1a_estimator.py.

What goes through the estimator. The two sample-based shares are estimator quantities with a pseudo-outcome:
  recovery share      = under-capture  with y = note-positive (definition d), domain cell = (code, note_d) cell
  corroboration share = sensitivity    with y = code-positive (code set v),   domain cell = (code, note_d) cell
Each of the 400 charts keeps the stored stratum and design weight of the master key; only the domain cell
changes between code sets. Design weights, their sum, and the per-chart bound of section 3 of the JSON are
also recomputed through the estimator's functions. The census section (population 2x2 and its
subject-cluster bootstrap) is not an estimator quantity; its cell counts are recounted here and compared.

Disclosure. Reads the frame, the master key and the diagnosis table (no note text, no model output, no sealed
file). Writes one aggregates file. A value withheld in the original is compared in memory and reported only
as agree / disagree with the absolute difference; the value itself is never written.

Run:  caffeinate -i scripts/run0919_env.sh docs/run_2026-12-18b/scripts/phase1_reproduce_5719.py
"""
import json
import os
import sys

import duckdb
import numpy as np

sys.path.insert(0, os.getcwd())
from scripts import aim1a_estimator as E
from scripts.masld_config import DATA

FRAME = "data/processed/aim1a_frame.parquet"
SAMPLE = "data/processed/aim1a_sample.parquet"
ORIG = "docs/run_2026-12-18/results/phase1_domain_5719.json"
OUT = "docs/run_2026-12-18b/results/phase1_reproduce_5719.json"
TOL = 1e-9
LET = {"A": E.CELLS[0], "B": E.CELLS[1], "C": E.CELLS[2], "D": E.CELLS[3]}


def cells_of(cp, nt):
    return np.select([cp & nt, ~cp & nt, cp & ~nt], [E.CELLS[0], E.CELLS[1], E.CELLS[2]], default=E.CELLS[3])


def main():
    orig = json.load(open(ORIG))
    con = duckdb.connect()
    dx = con.execute(f"""
      SELECT hadm_id,
             max(CASE WHEN icd_version=9 AND trim(icd_code)='5719' THEN 1 ELSE 0 END) AS has_5719,
             max(CASE WHEN (icd_version=10 AND trim(icd_code) IN ('K760','K7581'))
                        OR (icd_version=9 AND trim(icd_code)='5718') THEN 1 ELSE 0 END) AS has_other
      FROM read_csv('{DATA}/diagnoses_icd.csv.gz', types={{'icd_code':'VARCHAR'}}) GROUP BY hadm_id""").fetchdf()
    f = con.execute(f"SELECT hadm_id, subject_id, code_positive, note_a, note_b, note_c, note_d FROM read_parquet('{FRAME}')").fetchdf()
    f = f.merge(dx, on="hadm_id", how="left").fillna({"has_5719": 0, "has_other": 0})
    cp = f.code_positive.to_numpy(bool)
    solely = cp & (f.has_5719.to_numpy() == 1) & (f.has_other.to_numpy() == 0)
    cp_drop = cp & ~solely
    rep = {"what": "phase1_domain_5719.json reproduced through scripts/aim1a_estimator.py (domain path); aggregates only",
           "original": ORIG, "tolerance_abs_pct_points": TOL, "census": {}, "sample": {}, "bounds": {}, "differences": []}

    def check(where, got, want):
        """Compare one value. `want` may be a public number or a value recomputed in memory (withheld)."""
        ok = abs(float(got) - float(want)) <= TOL
        if not ok:
            rep["differences"].append(where)
        return ok

    # ------------------------------------------------ census cell counts (not an estimator quantity)
    n_ok = n_cmp = 0
    for d in "abcd":
        nt = f[f"note_{d}"].to_numpy(bool)
        for v, c in (("current", cp), ("no5719", cp_drop)):
            lab = cells_of(c, nt)
            for k, cell in LET.items():
                want = orig["population"][d][v][k]
                if want == "withheld":
                    continue
                n_cmp += 1
                n_ok += int(check(f"population.{d}.{v}.{k}", int((lab == cell).sum()), want))
    rep["census"] = {"published_cell_counts_compared": n_cmp, "agree": n_ok,
                     "solely_5719_admissions_agree": int(solely.sum()) == orig["solely_5719_admissions"],
                     "code_positive_no5719_agree": int(cp_drop.sum()) == orig["code_positive_no5719"]}

    # ------------------------------------------------ the 400 charts through the estimator
    s = con.execute(f"SELECT hadm_id, cell, weight FROM read_parquet('{SAMPLE}')").fetchdf()
    f["cp_drop"] = cp_drop
    m = s.merge(f[["hadm_id", "code_positive", "cp_drop", "note_a", "note_b", "note_c", "note_d"]], on="hadm_id",
                how="left", validate="1:1")
    assert len(m) == 400 and m.code_positive.notna().all()
    h = m.cell.tolist()
    w = m.weight.astype(float).tolist()
    sizes = E.domain_population_sizes(h, h, w)
    rep["sample"]["weights_sum_through_estimator"] = round(sum(sizes.values()), 1)
    rep["sample"]["weights_sum_agree"] = round(sum(sizes.values()), 1) == orig["sample"]["weights_sum_to_population"]
    rep["sample"]["design_weights_agree"] = all(
        abs(float(np.asarray(w)[np.asarray(h) == LET[k]][0]) - orig["sample"]["design_weights"][k]) < 1e-4 for k in LET)
    est_rows, n_ok, n_cmp, n_withheld = {}, 0, 0, 0
    for d in "abcd":
        nt = m[f"note_{d}"].to_numpy(bool)
        est_rows[d] = {}
        for v, c in (("current", m.code_positive.to_numpy(bool)), ("no5719", m.cp_drop.to_numpy(bool))):
            dom = cells_of(c, nt).tolist()
            y_note = ["pos" if t else "neg" for t in nt]
            y_code = ["pos" if t else "neg" for t in c]
            rec = 100 * E.domain_point_estimates(h, dom, y_note, w, "negative")["under_capture"]
            cor = 100 * E.domain_point_estimates(h, dom, y_code, w, "negative")["sensitivity"]
            # the original's own formula, recomputed in memory, for the values it withheld
            wa = np.asarray(w)
            lab = np.asarray(dom)
            rec_o = 100 * (wa * (lab == LET["B"])).sum() / (wa * np.isin(lab, [LET["A"], LET["B"]])).sum()
            cor_o = 100 * (wa * (lab == LET["A"])).sum() / (wa * np.isin(lab, [LET["A"], LET["C"]])).sum()
            # The number of charts whose domain differs from its stratum is not written: under (a), (c) and (d)
            # the current and removed counts can each clear 11 while their difference is the count of sampled
            # charts that change cell, which is below 11 (complementary suppression).
            row = {}
            for q, got, mem in (("recovery_share", rec, rec_o), ("corroboration_share", cor, cor_o)):
                pub = orig["sample"]["estimates"][d][v][q]["estimate_pct"]
                if pub == "withheld":
                    n_withheld += 1
                    ok = check(f"sample.{d}.{v}.{q}", got, mem)
                    row[q] = {"estimate_pct": "withheld (as in the original)", "agrees_with_original_formula": ok,
                              "abs_difference": float(abs(got - mem))}
                else:
                    n_cmp += 1
                    ok = check(f"sample.{d}.{v}.{q}", round(got, 2), pub)
                    row[q] = {"estimate_pct": round(got, 2), "original": pub, "agrees": ok,
                              "abs_difference_unrounded_vs_original_formula": float(abs(got - mem))}
                n_ok += int(ok)
            est_rows[d][v] = row
    rep["sample"]["estimates"] = est_rows
    rep["sample"]["written_compared"] = n_cmp
    rep["sample"]["withheld_compared_in_memory"] = n_withheld
    rep["sample"]["agree"] = n_ok
    rep["sample"]["bootstrap_note"] = (
        "Intervals are not compared. The original used a subject-cluster bootstrap and withheld every sample "
        "interval; the estimator's bootstrap resamples charts within design strata. With these pseudo-outcomes "
        "the outcome is constant within each stratum under definition (b) with the current code set, so the "
        "estimator's interval there is a single point; elsewhere its spread comes from the charts that change "
        "cell, a count below 11. Not written, for the same reason as the original.")

    # ------------------------------------------------ section 3: one reclassified positive chart moves the
    # under-capture estimate by its design weight over the weighted positive total (estimator, synthetic outcomes)
    b = orig["adjudicated_bounds"]
    wC = float(np.asarray(w)[np.asarray(h) == LET["C"]][0])
    lo_T, hi_T = b["adjudicated_positive_total_range"]
    shifts = []
    for pB in (0.95, 0.85, 0.75):
        for pD in (0, 1, 2, 3, 5):
            x = {LET["A"]: 76, LET["B"]: int(round(pB * 150)), LET["C"]: 35, LET["D"]: pD}
            hh, yy, ww = [], [], []
            for c in E.CELLS:
                n = {LET["A"]: 80, LET["B"]: 150, LET["C"]: 70, LET["D"]: 100}[c]
                hh += [c] * n
                yy += ["pos"] * x[c] + ["neg"] * (n - x[c])
                ww += [float(np.asarray(w)[np.asarray(h) == c][0])] * n
            dd = list(hh)
            dd[hh.index(LET["C"])] = LET["D"]          # first C chart (positive) reclassified to D
            u0 = E.domain_point_estimates(hh, hh, yy, ww, "negative")["under_capture"]
            u1 = E.domain_point_estimates(hh, dd, yy, ww, "negative")["under_capture"]
            T = sum(ww[i] for i in range(len(yy)) if yy[i] == "pos")
            shifts.append(abs((u1 - u0) - wC / T) < 1e-12)
    rep["bounds"] = {
        "one_reclassified_positive_chart_shifts_under_capture_by_wC_over_T": all(shifts),
        "scenarios_checked": len(shifts),
        "per_chart_shift_pp_range_from_original_totals": [round(100 * wC / hi_T, 4), round(100 * wC / lo_T, 4)],
        "original_per_chart_shift_pp_range": b["per_reclassified_positive_chart_under_capture_shift_pp_design_weight"],
        "agree": [round(100 * wC / hi_T, 4), round(100 * wC / lo_T, 4)]
                 == b["per_reclassified_positive_chart_under_capture_shift_pp_design_weight"]}
    if not rep["bounds"]["agree"]:
        rep["differences"].append("bounds.per_chart_shift")
    rep["all_agree"] = not rep["differences"]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(rep, fh, indent=1)
    print(json.dumps({k: rep[k] for k in ("census", "all_agree", "differences")}, indent=1))
    print("sample:", {k: rep["sample"][k] for k in ("written_compared", "withheld_compared_in_memory", "agree",
                                                  "weights_sum_agree", "design_weights_agree")})
    print("bounds:", rep["bounds"]["agree"], rep["bounds"]["one_reclassified_positive_chart_shifts_under_capture_by_wC_over_T"])


if __name__ == "__main__":
    main()
