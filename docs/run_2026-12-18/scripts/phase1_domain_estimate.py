#!/usr/bin/env python3
"""run_2026-12-18 Phase 1 — ICD-9 571.9 treated as a DOMAIN of the sample that was actually drawn.

Kept in the run folder, not under scripts/: this run writes documents only. Reads (never writes) the
population frame, the diagnosis table and the sample master key; no note text, no model output, no
sealed GOLD_HOLDOUT file. Writes one file of aggregates:
    docs/run_2026-12-18/results/phase1_domain_5719.json

What it computes
  1. Population (census) 2x2 and the recovery / corroboration shares, current code set and 571.9 removed,
     for the four definitional variants (a)-(d), with the subject-cluster bootstrap used elsewhere
     (scripts/run1110_common.Boot: 500 replicates, seed 20260919, 95% percentile), and the paired
     difference (removed minus current).
  2. The same shares estimated from the 400 sampled charts as Horvitz-Thompson domain estimates: each
     chart keeps the design weight of the stratum it was drawn from (N_h / n_h under definition (b),
     current code set); only the domain indicator changes. Stratified subject-cluster bootstrap.
  3. What the adjudicated estimator can and cannot move under the domain approach: bounds from public
     numbers only, over the 15 design scenarios of docs/aim1a_precision_forecast.md.

Disclosure rule (CELL_FLOOR 11). A count of 1-10 is never written. A removed-571.9 row whose difference
from the public current row is a count of 1-10 is withheld and replaced by the range that public numbers
alone imply. A sample-based estimate is written only if every design stratum that contributes a chart to
it splits across the four cells with no count of 1-10. Withheld values are not stored anywhere.

Run:  caffeinate -i scripts/run0919_env.sh docs/run_2026-12-18/scripts/phase1_domain_estimate.py
"""
import json
import os
import sys

import duckdb
import numpy as np

sys.path.insert(0, os.getcwd())
from scripts.masld_config import DATA
from scripts.run1110_common import REPS, SEED, Boot

FRAME = "data/processed/aim1a_frame.parquet"
SAMPLE = "data/processed/aim1a_sample.parquet"
OUT = "docs/run_2026-12-18/results/phase1_domain_5719.json"
FLOOR = 11
CELLS = ["A", "B", "C", "D"]
STRATUM = {"code+/note+": "A", "code-/note+": "B", "code+/note-": "C", "code-/note-": "D"}
DEFS = {"a": "(a) v1.1.0 inpatient", "b": "(b) PRIMARY -365/+30", "c": "(c) -90/+30", "d": "(d) v1.0.0 inpatient"}
WITHHELD = "withheld"


def small(n):
    return 0 < int(n) < FLOOR


def cells_of(cp, nt):
    return np.select([cp & nt, ~cp & nt, cp & ~nt], ["A", "B", "C"], default="D")


def pct(x, d=2):
    return round(float(x), d)


def ci(arr, d=2):
    lo, hi = np.nanpercentile(arr, [2.5, 97.5])
    return [pct(lo, d), pct(hi, d)]


def main():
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
    assert (cp == ((f.has_5719.to_numpy() == 1) | (f.has_other.to_numpy() == 1))).all()
    cp_drop = cp & ~solely
    S = int(solely.sum())
    assert not small(S)
    res = {"what": "ICD-9 571.9 as a domain of the drawn sample; aggregates only; counts 1-10 never written",
           "script": "docs/run_2026-12-18/scripts/phase1_domain_estimate.py",
           "bootstrap": {"kind": "subject-cluster", "replicates": REPS, "seed": SEED, "interval": "95% percentile"},
           "population_n": int(len(f)), "subjects_n": int(f.subject_id.nunique()),
           "solely_5719_admissions": S, "code_positive_current": int(cp.sum()), "code_positive_no5719": int(cp_drop.sum()),
           "population": {}, "sample": {}, "adjudicated_bounds": {}}

    # ---------------------------------------------------------------- 1. population, both ways
    boot = Boot(f.subject_id.to_numpy())

    def boot_ratio(num, den):
        n, d = boot.W @ boot._by_subject(num), boot.W @ boot._by_subject(den)
        return 100 * n / d

    pop_cells = {}
    for d in "abcd":
        nt = f[f"note_{d}"].to_numpy(bool)
        blk = {}
        arrs = {}
        for v, c in (("current", cp), ("no5719", cp_drop)):
            lab = cells_of(c, nt)
            n = {k: int((lab == k).sum()) for k in CELLS}
            arrs[v] = {"rec": boot_ratio(~c & nt, nt), "cor": boot_ratio(c & nt, c)}
            blk[v] = {**n, "recovery_share_pct": pct(100 * n["B"] / (n["A"] + n["B"])), "recovery_ci95": ci(arrs[v]["rec"]),
                      "corroboration_share_pct": pct(100 * n["A"] / (n["A"] + n["C"])), "corroboration_ci95": ci(arrs[v]["cor"])}
        pop_cells[d] = {v: {k: blk[v][k] for k in CELLS} for v in blk}
        x, y = int((solely & nt).sum()), int((solely & ~nt).sum())      # movers A->B and C->D
        blk["paired_difference_no5719_minus_current"] = {
            "recovery_pp": pct(blk["no5719"]["recovery_share_pct"] - blk["current"]["recovery_share_pct"]),
            "recovery_ci95": ci(arrs["no5719"]["rec"] - arrs["current"]["rec"]),
            "corroboration_pp": pct(blk["no5719"]["corroboration_share_pct"] - blk["current"]["corroboration_share_pct"]),
            "corroboration_ci95": ci(arrs["no5719"]["cor"] - arrs["current"]["cor"])}
        clears = not (small(x) or small(y))
        blk["clears_floor"] = clears
        if clears:
            blk["solely_5719_cells"] = {"A_to_B": x, "C_to_D": y}
        else:
            # every removed-571.9 cell differs from a public cell by a count of 1-10: withhold the row and
            # give the range implied by public numbers alone (the small mover count is 1..10; the two sum to S)
            cur = blk["current"]
            A, B, C, D = (cur[k] for k in CELLS)
            xs = range(1, FLOOR) if small(x) else [S - k for k in range(1, FLOOR)]
            rec = [100 * (B + k) / (A + B) for k in xs]
            cor = [100 * (A - k) / (A + C - S) for k in xs]
            blk["no5719"] = {k: WITHHELD for k in blk["no5719"]}
            blk["paired_difference_no5719_minus_current"] = WITHHELD
            blk["solely_5719_cells"] = {"A_to_B": "<11" if small(x) else WITHHELD, "C_to_D": "<11" if small(y) else WITHHELD}
            blk["no5719_range_from_public_numbers"] = {
                "A": [A - max(xs), A - min(xs)], "B": [B + min(xs), B + max(xs)],
                "C": [C - (S - min(xs)), C - (S - max(xs))], "D": [D + (S - max(xs)), D + (S - min(xs))],
                "recovery_share_pct": [pct(min(rec)), pct(max(rec))], "corroboration_share_pct": [pct(min(cor)), pct(max(cor))]}
        res["population"][d] = {"label": DEFS[d], **blk}

    # ---------------------------------------------------------------- 2. the 400 charts, design weights kept
    s = con.execute(f"SELECT hadm_id, subject_id, cell, weight FROM read_parquet('{SAMPLE}')").fetchdf()
    f["solely"], f["cp_drop"] = solely, cp_drop
    m = s.merge(f[["hadm_id", "subject_id", "code_positive", "cp_drop", "solely", "note_a", "note_b", "note_c", "note_d"]],
                on="hadm_id", how="left", validate="1:1", suffixes=("", "_f"))
    assert len(m) == 400 and m.code_positive.notna().all() and (m.subject_id == m.subject_id_f).all()
    h = m.cell.map(STRATUM).to_numpy()
    w = m.weight.to_numpy(float)
    scp, sdrop = m.code_positive.to_numpy(bool), m.cp_drop.to_numpy(bool)
    N_b = pop_cells["b"]["current"]
    n_h = {k: int((h == k).sum()) for k in CELLS}
    design_ok = bool((cells_of(scp, m.note_b.to_numpy(bool)) == h).all()) and all(
        np.allclose(w[h == k], N_b[k] / n_h[k]) for k in CELLS)
    assert design_ok, "stored stratum or weight does not match definition (b), current code set"
    mv = m.solely.to_numpy(bool)
    a_to_b, c_to_d = int((mv & (h == "A")).sum()), int((mv & (h == "C")).sum())
    assert int(mv.sum()) == a_to_b + c_to_d
    # subject clusters within design stratum
    clus = {k: np.unique(m.subject_id.to_numpy()[h == k], return_inverse=True) for k in CELLS}
    n_subj = int(m.subject_id.nunique())
    multi = 400 - n_subj
    rng = np.random.default_rng(SEED)
    mult = np.zeros((REPS, 400))
    for k in CELLS:
        ids, inv = clus[k]
        draws = rng.multinomial(len(ids), np.full(len(ids), 1.0 / len(ids)), size=REPS)
        mult[:, np.where(h == k)[0]] = draws[:, inv]
    res["sample"] = {
        "charts": 400, "design_strata_n": n_h, "design_weights": {k: round(N_b[k] / n_h[k], 4) for k in CELLS},
        "stored_stratum_and_weight_match_definition_b_current": design_ok,
        "weights_sum_to_population": pct(w.sum(), 1),
        "distinct_subjects": n_subj if not small(multi) else "400 minus a count below 11",
        "charts_beyond_one_per_subject": "<11" if small(multi) else multi,
        "sampled_charts_changing_cell_if_dropped": {"A_to_B": "<11" if small(a_to_b) else a_to_b,
                                                    "C_to_D": "<11" if small(c_to_d) else c_to_d},
        "weights_changed_by_reclassification": 0,
        "bootstrap": "stratified subject-cluster: subjects resampled within design stratum, design weights unchanged",
        "estimates": {}}
    n_pub = n_with = 0
    for d in "abcd":
        nt = m[f"note_{d}"].to_numpy(bool)
        blk = {}
        for v, c in (("current", scp), ("no5719", sdrop)):
            lab = cells_of(c, nt)
            split = {k: {c2: int(((h == k) & (lab == c2)).sum()) for c2 in CELLS} for k in CELLS}
            clean = {k: not any(small(v2) for v2 in split[k].values()) for k in CELLS}

            def est(num_cells, den_cells):
                used = [k for k in CELLS if any(split[k][c2] > 0 for c2 in den_cells)]
                num, den = np.isin(lab, num_cells), np.isin(lab, den_cells)
                if not all(clean[k] for k in used):
                    return {"estimate_pct": WITHHELD, "why": "a contributing design stratum splits with a count of 1-10"}
                point = pct(100 * (w * num).sum() / (w * den).sum())
                if small(multi):
                    # stratum totals are fixed by design, so the only bootstrap variation comes from the
                    # fewer than 11 charts that share a subject with another sampled chart: not written
                    return {"estimate_pct": point, "ci95": WITHHELD,
                            "why_ci": "interval would be driven only by a count of 1-10 (charts sharing a subject)"}
                with np.errstate(divide="ignore", invalid="ignore"):
                    b = 100 * (mult @ (w * num)) / (mult @ (w * den))
                return {"estimate_pct": point, "ci95": ci(b)}

            blk[v] = {"recovery_share": est(["B"], ["A", "B"]), "corroboration_share": est(["A"], ["A", "C"])}
            for q in blk[v].values():
                if q["estimate_pct"] == WITHHELD:
                    n_with += 1
                else:
                    n_pub += 1
        res["sample"]["estimates"][d] = {"label": DEFS[d], **blk}
    res["sample"]["estimates_written"], res["sample"]["estimates_withheld"] = n_pub, n_with
    # range for the one withheld (b) estimate, from public numbers only (C->D sample movers are 1..10, A->B is 0)
    if a_to_b == 0 and small(c_to_d):
        wC = N_b["C"] / n_h["C"]
        r = [100 * N_b["A"] / (N_b["A"] + N_b["C"] - k * wC) for k in range(1, FLOOR)]
        res["sample"]["corroboration_b_no5719_range_from_public_numbers"] = [pct(min(r)), pct(max(r))]

    # ---------------------------------------------------------------- 3. bounds for the adjudicated estimator
    # Design scenarios of docs/aim1a_precision_forecast.md: p_A 0.95, p_C 0.50, p_B in {.95,.85,.75}, D per 100 in {0,1,2,3,5}.
    wC, wA, wD = N_b["C"] / n_h["C"], N_b["A"] / n_h["A"], N_b["D"] / n_h["D"]
    Dp = pop_cells["b"]["no5719"]["D"] if isinstance(pop_cells["b"]["no5719"]["D"], int) else None
    T = [0.95 * N_b["A"] + pB * N_b["B"] + 0.50 * N_b["C"] + pD / 100 * N_b["D"] for pB in (0.95, 0.85, 0.75) for pD in (0, 1, 2, 3, 5)]
    lo_T, hi_T = min(T), max(T)
    bounds = {
        "scenarios": "15 design scenarios of docs/aim1a_precision_forecast.md",
        "adjudicated_positive_total_range": [int(round(lo_T)), int(round(hi_T))],
        "note_rule_ppv_and_sensitivity": "do not involve the code axis: identical under both code sets when design weights are kept",
        "under_capture_shift_is": "sum of design weights of sampled reclassified charts adjudicated positive, over the weighted positive total; never negative",
        "population_max_shift_pp": [pct(100 * S / hi_T, 3), pct(100 * S / lo_T, 3)],
        "sample_realised_max_shift_pp_if_all_reclassified_charts_positive": (
            [pct(100 * 10 * wC / hi_T, 3), pct(100 * 10 * wC / lo_T, 3)] if a_to_b == 0 and small(c_to_d) else WITHHELD),
        "per_reclassified_positive_chart_under_capture_shift_pp_design_weight": [pct(100 * wC / hi_T, 4), pct(100 * wC / lo_T, 4)],
        "design_weight_of_a_reclassified_C_chart": round(wC, 4), "design_weight_of_a_D_chart": round(wD, 4),
        "design_weight_of_an_A_chart": round(wA, 4)}
    if Dp is not None and small(c_to_d):
        rw = [Dp / (n_h["D"] + k) for k in range(1, FLOOR)]     # 'revised' pooled weight over the public range 1..10
        bounds["pooled_revised_weight_for_code_neg_note_neg_range"] = [round(min(rw), 1), round(max(rw), 1)]
        bounds["pooled_over_design_weight_factor_for_a_reclassified_chart"] = [round(min(rw) / wC), round(max(rw) / wC)]
        bounds["one_reclassified_chart_at_pooled_weight_as_pct_of_positive_total"] = [pct(100 * min(rw) / hi_T, 1), pct(100 * max(rw) / lo_T, 1)]
        bounds["one_reclassified_chart_at_design_weight_as_pct_of_positive_total"] = [pct(100 * wC / hi_T, 3), pct(100 * wC / lo_T, 3)]
        bounds["population_admissions_the_reclassified_charts_stand_for"] = pop_cells["b"]["no5719"]["D"] - N_b["D"]
    res["adjudicated_bounds"] = bounds

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
