#!/usr/bin/env python3
"""run_2026-12-18b Phase 2 — the six groups of D-01-dependent numbers, under both code sets.

"keep" = the pre-specified code set (ICD-10 K76.0, K75.81; ICD-9 571.8, 571.9).
"drop" = 571.9 removed. An admission is code-positive under "drop" if it carries any of the other three.

Groups (from section 9 of docs/run_2026-12-18/aim1a_results_draft.md):
  G1  code-positive admissions before the note restriction, and the differential fall
  G2  the patient-level cross-tabulation (definition b)
  G3  sensitivity variants of the recovery share other than 571.9 (Tier C, discharge only, liver imaging,
      three etiology variants)
  G4  the descriptive comparison of cells (code-/note+ vs code+/note+; the code+/note- cell)
  G5  the design-stage precision figures — through the domain path of scripts/aim1a_estimator.py logic,
      vectorized: the sample is the one drawn, design weights are kept, reclassified charts change cell
  G6  code-positive counts by modelling partition, and GOLD_HOLDOUT by sampling cell (counts of the
      partition assignment file and the frame only; no GOLD_HOLDOUT outcome, label or prediction is read)

Every "keep" value is recomputed and checked against the value already published before the "drop" value is
trusted. Joint suppression: a drop value is withheld when it differs from its keep value by a count of 1-10
in any subgroup it is built from (or when such a count follows by subtraction from other published numbers),
and the range implied by public numbers is given instead. Withheld values are not stored anywhere.

Reads: the frame, the population files, the diagnosis table, the per-note flag index (flags only, no text),
cmrf.parquet, splits_v1.parquet, the sample master key. Writes one aggregates file.
Run:  caffeinate -i scripts/run0919_env.sh docs/run_2026-12-18b/scripts/phase2_d01_both_ways.py
"""
import json
import os
import sys

import duckdb
import numpy as np
import pandas as pd

sys.path.insert(0, os.getcwd())
from scripts.masld_config import DATA, LOCKED_POP, analysis_admissions_sql

OUT = "docs/run_2026-12-18b/results/phase2_d01_both_ways.json"
IDX = "data/processed/run_2026-09-19_notes_index"
FLOOR = 11
W = "withheld"


def small(n):
    return 0 < int(n) < FLOOR


def safe(*counts):
    """True when no count in `counts` (subgroup differences between keep and drop) is 1-10."""
    return not any(small(c) for c in counts)


def pct(x, d=2):
    return round(float(x), d)


def smd_cont(a, b):
    a, b = a.dropna(), b.dropna()
    d = np.sqrt((a.std(ddof=1) ** 2 + b.std(ddof=1) ** 2) / 2)
    return np.nan if d == 0 else (a.mean() - b.mean()) / d


def smd_bin(p1, p0):
    d = np.sqrt((p1 * (1 - p1) + p0 * (1 - p0)) / 2)
    return np.nan if d == 0 else (p1 - p0) / d


def smd_multi(s1, s0):
    s1, s0 = s1.fillna("Missing"), s0.fillna("Missing")
    cats = sorted(set(s1) | set(s0))
    if len(cats) < 2:
        return np.nan
    p1 = np.array([(s1 == c).mean() for c in cats])[:-1]
    p2 = np.array([(s0 == c).mean() for c in cats])[:-1]

    def cov(P):
        S = -np.outer(P, P)
        S[np.diag_indices(len(P))] = P * (1 - P)
        return S
    S = (cov(p1) + cov(p2)) / 2
    return float(np.sqrt(max((p1 - p2) @ np.linalg.pinv(S) @ (p1 - p2), 0)))


def med_iqr(s):
    s = s.dropna()
    return [round(float(s.median()), 1), round(float(s.quantile(.25)), 1), round(float(s.quantile(.75)), 1)]


def cells(cp, nt):
    cp, nt = np.asarray(cp, bool), np.asarray(nt, bool)
    return {"A": int((cp & nt).sum()), "B": int((~cp & nt).sum()), "C": int((cp & ~nt).sum()), "D": int((~cp & ~nt).sum())}


def shares(c):
    return {"recovery_share_pct": pct(100 * c["B"] / (c["A"] + c["B"])),
            "corroboration_share_pct": pct(100 * c["A"] / (c["A"] + c["C"]))}


def two_way(cp, cpd, nt, label, bounds=None, force_withhold=False):
    """Keep and drop 2x2 with shares. The drop table is withheld when either mover count is 1-10, or when the
    caller forces it (cross-table suppression). `bounds` = (A->B values, C->D values, joint constraint or None)
    that public numbers alone allow; the range of the drop shares over them is given instead."""
    k, d = cells(cp, nt), cells(cpd, nt)
    a2b, c2d = k["A"] - d["A"], k["C"] - d["C"]
    out = {"label": label, "keep": {**k, **shares(k)}}
    out["_movers_private"] = (a2b, c2d)      # removed before writing
    if safe(a2b, c2d) and not force_withhold:
        out["drop"] = {**d, **shares(d)}
        out["movers"] = {"A_to_B": a2b, "C_to_D": c2d}
    else:
        A, B, C = k["A"], k["B"], k["C"]
        ra = [0] if a2b == 0 else (list(range(1, FLOOR)) if small(a2b) else None)
        rc = [0] if c2d == 0 else (list(range(1, FLOOR)) if small(c2d) else None)
        out["drop"] = {kk: W for kk in ("A", "B", "C", "D", "recovery_share_pct", "corroboration_share_pct")}
        out["movers"] = {"A_to_B": "<11" if small(a2b) else (a2b if ra == [0] else W),
                         "C_to_D": "<11" if small(c2d) else (c2d if rc == [0] else W)}
        if force_withhold and not (small(a2b) or small(c2d)):
            out["movers"] = {"A_to_B": W, "C_to_D": W}
        if bounds is not None:
            ra, rc, joint = bounds
            combos = [(x, y) for x in ra for y in rc if joint is None or joint(x, y)]
        elif ra is not None and rc is not None:
            combos = [(x, y) for x in ra for y in rc]
        else:
            combos = None
        if combos:
            rec = [100 * (B + x) / (A + B) for x, _ in combos]
            cor = [100 * (A - x) / (A - x + C - y) for x, y in combos]
            out["drop_range_from_public_numbers"] = {"recovery_share_pct": [pct(min(rec)), pct(max(rec))],
                                                    "corroboration_share_pct": [pct(min(cor)), pct(max(cor))]}
        else:
            out["drop_range_from_public_numbers"] = "one mover count is 1-10 and the other is not public; no range given"
    return out


def check(res, where, got, want):
    ok = (got == want) if not isinstance(want, float) else abs(got - want) < 0.051
    res["checks"].append({"where": where, "keep_matches_published": bool(ok)})
    return ok


def main():
    con = duckdb.connect()
    con.execute("SET memory_limit='16GB'")
    res = {"what": "D-01-dependent numbers, keep and drop; aggregates only; counts 1-10 never written",
           "script": "docs/run_2026-12-18b/scripts/phase2_d01_both_ways.py", "checks": []}
    dx = con.execute(f"""
      SELECT hadm_id,
        max(CASE WHEN icd_version=9 AND trim(icd_code)='5719' THEN 1 ELSE 0 END) AS has_5719,
        max(CASE WHEN (icd_version=10 AND trim(icd_code) IN ('K760','K7581')) OR (icd_version=9 AND trim(icd_code)='5718')
                 THEN 1 ELSE 0 END) AS has_other,
        min(CASE WHEN (icd_version=10 AND trim(icd_code) IN ('K760','K7581')) OR (icd_version=9 AND trim(icd_code)='5718')
                 THEN seq_num END) AS min_seq_other
      FROM read_csv('{DATA}/diagnoses_icd.csv.gz', types={{'icd_code':'VARCHAR'}}) GROUP BY hadm_id""").fetchdf()

    # ---------------------------------------------------------------- G1 cohort
    con.execute(f"CREATE TEMP VIEW ap AS {analysis_admissions_sql()}")
    ap = con.execute("SELECT hadm_id, code_positive FROM ap").fetchdf().merge(dx, on="hadm_id", how="left")
    ap_solely = ap.code_positive & (ap.has_5719 == 1) & (ap.has_other == 0)
    pre_keep, pre_drop = int(ap.code_positive.sum()), int((ap.code_positive & ~ap_solely).sum())
    check(res, "G1 code_positive_pre_note_restriction", pre_keep, 9143)

    f = con.execute("SELECT * FROM read_parquet('data/processed/aim1a_frame.parquet')").fetchdf()
    f = f.merge(dx, on="hadm_id", how="left")
    cp = f.code_positive.to_numpy(bool)
    solely = cp & (f.has_5719.to_numpy() == 1) & (f.has_other.to_numpy() == 0)
    cpd = cp & ~solely
    f["cpd"] = cpd
    S = int(solely.sum())
    locked_keep, locked_drop = int(cp.sum()), int(cpd.sum())
    check(res, "G1 locked_code_positive", locked_keep, 5740)
    dc = f.has_dc.to_numpy(bool)
    dc_keep, dc_drop = int((cp & dc).sum()), int((cpd & dc).sum())
    check(res, "G1 discharge_only code_positive", dc_keep, 5552)
    s_pre, s_dc = pre_keep - pre_drop, dc_keep - dc_drop
    # derived differences a reader could form: solely-571.9 admissions removed by the note restriction,
    # and solely-571.9 locked admissions without a discharge summary
    g1_ok = safe(s_pre, s_dc, s_pre - S, S - s_dc)
    locked_ok = safe(S - s_dc, s_dc)          # the locked and discharge-only drop counts
    pre_ok = safe(s_pre, s_pre - S)            # the pre-restriction drop count
    fall = lambda pre, post: pct(100 * (1 - post / pre), 1)
    res["G1"] = {
        "keep": {"code_positive_pre_note_restriction": pre_keep, "locked_code_positive": locked_keep,
                 "fall_code_positive_pct": fall(pre_keep, locked_keep), "fall_overall_pct": fall(545497, 373992),
                 "discharge_only_code_positive": dc_keep},
        "drop": {"code_positive_pre_note_restriction": pre_drop if pre_ok else W,
                 "code_positive_pre_note_restriction_range_from_public_numbers":
                     None if pre_ok else [pre_keep - S - (FLOOR - 1), pre_keep - S - 1],
                 "locked_code_positive": locked_drop,
                 "fall_code_positive_pct": fall(pre_drop, locked_drop) if pre_ok else W,
                 "fall_code_positive_pct_range_from_public_numbers":
                     None if pre_ok else [fall(pre_keep - S - (FLOOR - 1), locked_drop), fall(pre_keep - S - 1, locked_drop)],
                 "fall_overall_pct": fall(545497, 373992),
                 "discharge_only_code_positive": dc_drop if locked_ok else W},
        "solely_5719": {"pre_note_restriction": s_pre if pre_ok else W,
                        "removed_by_note_restriction": (s_pre - S) if pre_ok else "<11",
                        "locked": S, "locked_with_discharge_summary": s_dc if locked_ok else W},
        "suppression_checked": ["solely-571.9 before restriction", "solely-571.9 in discharge-only population",
                                "their differences from the public 40"]}

    # ---------------------------------------------------------------- G2 patient level (definition b)
    subj = f.groupby("subject_id").agg(cp=("code_positive", "max"), cpd=("cpd", "max"), nb=("note_b", "max"))
    k2, d2 = cells(subj.cp, subj.nb), cells(subj.cpd, subj.nb)
    check(res, "G2 patient cells keep", [k2[x] for x in "ABCD"], [3292, 11709, 383, 145735])
    res["G2"] = two_way(subj.cp, subj.cpd, subj.nb, "subjects, definition (b): any admission code+/note+",
                        bounds=(range(0, 13), range(0, 29), None))
    res["G2"]["drop_range_basis"] = "a subject moves only if every code-positive admission of theirs is solely-571.9: at most 12 and 28"
    res["G2"].pop("_movers_private")
    res["G2"]["subjects"] = int(len(subj))

    # ---------------------------------------------------------------- G3 sensitivity variants of the share
    nb = f.note_b.to_numpy(bool)
    g3 = {}
    # discharge-summary-only population
    g3["discharge_only_b"] = two_way(cp[dc], cpd[dc], nb[dc], "discharge-summary-only population, definition (b)")
    check(res, "G3 discharge_only B", g3["discharge_only_b"]["keep"]["B"], 21134)
    # Tier C hedged counted positive (rebuilt from the per-note flag index exactly as loose_ends_43_44.py)
    lp = con.execute(f"SELECT hadm_id, admittime FROM read_parquet('{LOCKED_POP}')").fetchdf()
    f = f.merge(lp, on="hadm_id", how="left")
    inp = con.execute(f"""SELECT hadm_id, max(c_hedged::INT) AS c FROM (
        SELECT hadm_id, c_hedged FROM read_parquet('{IDX}/discharge.parquet') WHERE hadm_id IS NOT NULL
        UNION ALL SELECT hadm_id, c_hedged FROM read_parquet('{IDX}/radiology.parquet') WHERE hadm_id IS NOT NULL)
        GROUP BY hadm_id""").fetchdf()
    f = f.merge(inp, on="hadm_id", how="left").fillna({"c": 0})
    op = con.execute(f"""SELECT subject_id, charttime, c_hedged, liver_incl FROM read_parquet('{IDX}/radiology.parquet')
                         WHERE hadm_id IS NULL""").fetchdf()
    op = op[op.subject_id.isin(set(f.subject_id))]
    m = f[["hadm_id", "subject_id", "admittime"]].merge(op, on="subject_id", how="inner")
    dt = (pd.to_datetime(m.charttime) - pd.to_datetime(m.admittime)).dt.total_seconds() / 86400.0
    win = (dt >= -365) & (dt <= 30)
    out_c = set(m[win & m.c_hedged].hadm_id)
    nbc = nb | f.c.to_numpy(bool) | f.hadm_id.isin(out_c).to_numpy()
    g3["tierC_counted_positive_b"] = two_way(cp, cpd, nbc, "hedged (Tier C) mentions counted positive, definition (b)")
    check(res, "G3 tierC B", g3["tierC_counted_positive_b"]["keep"]["B"], 23353)
    # liver-inclusive imaging within the primary window (rebuilt from the flag index's liver_incl)
    rad_inp = con.execute(f"SELECT DISTINCT hadm_id FROM read_parquet('{IDX}/radiology.parquet') WHERE hadm_id IS NOT NULL AND liver_incl").fetchdf()
    liv = f.hadm_id.isin(set(rad_inp.hadm_id)).to_numpy() | f.hadm_id.isin(set(m[win & m.liver_incl.astype(bool)].hadm_id)).to_numpy()
    g3["liver_imaging_b"] = two_way(cp[liv], cpd[liv], nb[liv], "admissions with liver-inclusive imaging (-365/+30), definition (b)")
    g3["liver_imaging_b"]["admissions"] = int(liv.sum())
    check(res, "G3 liver imaging admissions", int(liv.sum()), 138603)
    check(res, "G3 liver imaging B", g3["liver_imaging_b"]["keep"]["B"], 19248)
    # etiology variants (cmrf.parquet flags; recovery share among note-positive admissions in the subset)
    cm = con.execute("SELECT * FROM read_parquet('data/processed/cmrf.parquet')").fetchdf()
    f = f.merge(cm, on="hadm_id", how="left")
    for c in ["cmrf_ge1", "alcohol", "viral", "other_etio", "cirrhosis", "hcc"]:
        f[c] = f[c].fillna(False).astype(bool)
    masks = {"excluding_alcohol_codes": ~f.alcohol.to_numpy(),
             "at_least_one_cardiometabolic_criterion": f.cmrf_ge1.to_numpy(),
             "excluding_all_competing_causes": ~(f.alcohol | f.viral | f.other_etio | f.cirrhosis | f.hcc).to_numpy()}
    pub = {"excluding_alcohol_codes": 18673, "at_least_one_cardiometabolic_criterion": 21593, "excluding_all_competing_causes": 15646}
    for k, mk in masks.items():
        g3[k] = two_way(cp[mk], cpd[mk], nb[mk], f"recovery share, note-positive admissions {k.replace('_', ' ')}")
        check(res, f"G3 {k} B", g3[k]["keep"]["B"], pub[k])
    # Cross-table check. The primary table publishes 12 A->B and 28 C->D movers. A variant whose published
    # movers differ from those by 1-10 gives that difference back (for example, solely-571.9 admissions that are
    # note-positive only through a hedged mention). Such variants are withheld, with ranges from public numbers.
    P_AB, P_CD = 12, 28
    full_pop = {"discharge_only_b": False, "tierC_counted_positive_b": True}
    for k in list(g3):
        a2b, c2d = g3[k].pop("_movers_private")
        if isinstance(g3[k]["drop"], dict) and g3[k]["drop"]["A"] != W:
            if any(small(abs(x - y)) for x, y in ((a2b, P_AB), (c2d, P_CD), (a2b + c2d, P_AB + P_CD))):
                if k == "tierC_counted_positive_b":       # same population, more note-positives
                    b = (range(P_AB, P_AB + P_CD + 1), range(0, P_CD + 1), lambda x, y: x + y == P_AB + P_CD)
                else:                                     # a subset of the population
                    b = (range(0, P_AB + 1), range(0, P_CD + 1), None)
                keep = g3[k]["keep"]
                lab = g3[k]["label"]
                mk = {"tierC_counted_positive_b": slice(None)}.get(k)
                g3[k] = {"label": lab, "keep": keep, "drop": {x: W for x in ("A", "B", "C", "D", "recovery_share_pct", "corroboration_share_pct")},
                         "movers": {"A_to_B": W, "C_to_D": W}, "why": "its mover counts differ from the primary table's by 1-10"}
                A_, B_, C_ = keep["A"], keep["B"], keep["C"]
                combos = [(x, y) for x in b[0] for y in b[1] if b[2] is None or b[2](x, y)]
                g3[k]["drop_range_from_public_numbers"] = {
                    "recovery_share_pct": [pct(min(100 * (B_ + x) / (A_ + B_) for x, _ in combos)), pct(max(100 * (B_ + x) / (A_ + B_) for x, _ in combos))],
                    "corroboration_share_pct": [pct(min(100 * (A_ - x) / (A_ - x + C_ - y) for x, y in combos)),
                                                pct(max(100 * (A_ - x) / (A_ - x + C_ - y) for x, y in combos))]}
        elif g3[k]["drop_range_from_public_numbers"] == "one mover count is 1-10 and the other is not public; no range given":
            keep = g3[k]["keep"]
            A_, B_, C_ = keep["A"], keep["B"], keep["C"]
            combos = [(x, y) for x in range(0, P_AB + 1) for y in range(0, P_CD + 1)]
            g3[k]["drop_range_from_public_numbers"] = {
                "recovery_share_pct": [pct(min(100 * (B_ + x) / (A_ + B_) for x, _ in combos)), pct(max(100 * (B_ + x) / (A_ + B_) for x, _ in combos))],
                "corroboration_share_pct": [pct(min(100 * (A_ - x) / (A_ - x + C_ - y) for x, y in combos)),
                                            pct(max(100 * (A_ - x) / (A_ - x + C_ - y) for x, y in combos))],
                "basis": "a subset of the population: at most the primary table's 12 and 28 movers"}
    res["G3"] = g3

    # ---------------------------------------------------------------- G4 descriptives
    cellk = np.select([cp & nb, ~cp & nb, cp & ~nb], ["A", "B", "C"], "D")
    celld = np.select([cpd & nb, ~cpd & nb, cpd & ~nb], ["A", "B", "C"], "D")
    g4 = {}
    rzk, cck = f[cellk == "B"], f[cellk == "A"]
    rzd, ccd = f[celld == "B"], f[celld == "A"]
    movers_AB = f[(cellk == "A") & (celld == "B")]
    check(res, "G4 age SMD keep", round(smd_cont(rzk.age, cck.age), 3), -0.009)
    check(res, "G4 diagnoses SMD keep", round(smd_cont(rzk.n_diagnoses, cck.n_diagnoses), 3), -0.334)
    for lab, col in (("age", "age"), ("los_days", "los_days"), ("n_diagnoses", "n_diagnoses")):
        g4[lab] = {"keep": {"code_neg_note_pos": med_iqr(rzk[col]), "code_pos_note_pos": med_iqr(cck[col]),
                            "smd": round(smd_cont(rzk[col], cck[col]), 3)},
                   "drop": {"code_neg_note_pos": med_iqr(rzd[col]), "code_pos_note_pos": med_iqr(ccd[col]),
                            "smd": round(smd_cont(rzd[col], ccd[col]), 3)}}
    for lab in ("race", "insurance", "language", "admission_type"):
        g4[lab] = {"keep": {"smd_multinomial": round(smd_multi(rzk[lab], cck[lab]), 3)},
                   "drop": {"smd_multinomial": round(smd_multi(rzd[lab], ccd[lab]), 3)}}

    def binary(name, colk_a, colk_b, mask_fn, movers, n_movers):
        """Percentages in both groups; drop withheld when the movers carrying (or not carrying) the trait
        number 1-10, because the drop percentage over a public denominator would give that count back."""
        k_trait = int(mask_fn(movers).sum())
        ok = safe(k_trait, n_movers - k_trait)
        a, b = colk_a, colk_b
        out = {"keep": {"code_neg_note_pos_pct": pct(100 * mask_fn(rzk).mean(), 1), "code_pos_note_pos_pct": pct(100 * mask_fn(cck).mean(), 1),
                        "smd": round(smd_bin(mask_fn(rzk).mean(), mask_fn(cck).mean()), 3)}}
        out["drop"] = ({"code_neg_note_pos_pct": pct(100 * mask_fn(rzd).mean(), 1), "code_pos_note_pos_pct": pct(100 * mask_fn(ccd).mean(), 1),
                        "smd": round(smd_bin(mask_fn(rzd).mean(), mask_fn(ccd).mean()), 3)} if ok else W)
        return out
    nAB = len(movers_AB)
    g4["male"] = binary("male", None, None, lambda d: d.gender == "M", movers_AB, nAB)
    check(res, "G4 male pct keep", g4["male"]["keep"]["code_neg_note_pos_pct"], 53.0)
    for a in ["ALT", "AST", "Platelets", "Triglycerides", "HDL", "HbA1c", "Glucose", "Albumin", "Bilirubin_total", "Alkaline_phosphatase"]:
        g4[f"lab_available_{a}"] = binary(a, None, None, lambda d, a=a: ~d[f"miss_lab_{a}"].astype(bool), movers_AB, nAB)
    g4["movers_code_pos_note_pos_to_code_neg_note_pos"] = nAB if not small(nAB) else "<11"
    # the code+/note- cell
    cnk, cnd = f[cellk == "C"], f[celld == "C"]
    mov_CD = f[(cellk == "C") & (celld == "D")]
    nCD = len(mov_CD)
    check(res, "G4 code+/note- n keep", len(cnk), 713)

    def cn_bin(fn):
        k_trait = int(fn(mov_CD).sum())
        return {"keep_pct": pct(100 * fn(cnk).mean(), 1),
                "drop_pct": pct(100 * fn(cnd).mean(), 1) if safe(k_trait, nCD - k_trait) else W}
    seq_k = cnk.masld_min_seq
    seq_d = cnd.min_seq_other          # position of the first remaining phenotype code once 571.9 is removed
    g4["code_pos_note_neg"] = {
        "n": {"keep": len(cnk), "drop": len(cnd)},
        "has_discharge_summary": cn_bin(lambda d: d.has_dc.astype(bool)),
        "has_radiology": cn_bin(lambda d: d.has_rad.astype(bool)),
        "principal_diagnosis": cn_bin(lambda d: (d.masld_min_seq == 1) if d is cnk or d is mov_CD else (d.min_seq_other == 1)),
        "phenotype_code_position_median_iqr": {"keep": med_iqr(seq_k), "drop": med_iqr(seq_d)},
        "los_days_median_iqr": {"keep": med_iqr(cnk.los_days), "drop": med_iqr(cnd.los_days)}}
    check(res, "G4 has_dc keep", g4["code_pos_note_neg"]["has_discharge_summary"]["keep_pct"], 86.1)
    check(res, "G4 seq median keep", g4["code_pos_note_neg"]["phenotype_code_position_median_iqr"]["keep"][0], 8.0)
    # the principal-diagnosis share is 0.0% under keep; under drop, recount on the remaining codes
    pk = int((cnk.masld_min_seq == 1).sum())
    pdr = int((cnd.min_seq_other == 1).sum())
    g4["code_pos_note_neg"]["principal_diagnosis"] = {
        "keep_pct": pct(100 * pk / len(cnk), 1),
        "drop_pct": pct(100 * pdr / len(cnd), 1) if not small(pdr) and not small(abs(pdr - pk)) else W}
    res["G4"] = g4

    # ---------------------------------------------------------------- G6 partitions
    sp = con.execute("SELECT hadm_id, partition FROM read_parquet('data/processed/splits_v1.parquet')").fetchdf()
    f = f.merge(sp, on="hadm_id", how="left")
    parts = ["GOLD_HOLDOUT", "TEST", "DEV"]
    pub6 = {"GOLD_HOLDOUT": 479, "TEST": 1015, "DEV": 4246}
    mov = {p: int((solely & (f.partition == p).to_numpy()).sum()) for p in parts}
    keep6 = {p: int((cp & (f.partition == p).to_numpy()).sum()) for p in parts}
    for p in parts:
        check(res, f"G6 {p} code-positive keep", keep6[p], pub6[p])
    withheld = {p for p in parts if small(mov[p])}
    if len(withheld) == 1:          # the total of 40 movers is public: one withheld cell would follow by subtraction
        withheld.add(min((p for p in parts if p not in withheld), key=lambda p: mov[p]))
    res["G6"] = {"code_positive_by_partition": {p: {"keep": keep6[p], "drop": (W if p in withheld else keep6[p] - mov[p])} for p in parts},
                 "suppression": "a partition's drop count is withheld when its solely-571.9 count is 1-10; if only one were, a second is withheld so it cannot follow from the public total"}
    g = (f.partition == "GOLD_HOLDOUT").to_numpy()
    res["G6"]["gold_holdout_by_sampling_cell_b"] = two_way(cp[g], cpd[g], nb[g], "GOLD_HOLDOUT admissions by sampling cell, definition (b)")
    res["G6"]["gold_holdout_by_sampling_cell_b"].pop("_movers_private")
    check(res, "G6 gold cells keep", [res["G6"]["gold_holdout_by_sampling_cell_b"]["keep"][x] for x in "ABCD"], [387, 774, 92, 1612])

    # ---------------------------------------------------------------- G5 design-stage precision, domain path
    res["G5"] = design_stage_both_ways(con)
    res["all_keep_checks_pass"] = all(c["keep_matches_published"] for c in res["checks"])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    print(json.dumps({"checks": res["checks"], "all_keep_checks_pass": res["all_keep_checks_pass"]}, indent=1))


# ------------------------------------------------------------------------------------------------- G5
N_SIM, BOOT, SEED = 2000, 500, 20261218
NPOP_KEEP = {"A": 5027, "B": 22799, "C": 713, "D": 345453}
MOVERS_POP = {"A_to_B": 12, "C_to_D": 28}     # public (docs/run_2026-12-18/results/phase1_domain_5719.json)
NS = {"A": 80, "B": 150, "C": 70, "D": 100}
WT = {"A": 62.8375, "B": 151.9933, "C": 10.1857, "D": 3454.53}


def _nested_multinomial(rng, n, P, size):
    """Multinomial redraw of n with category probabilities P (..., K), vectorized via sequential binomials."""
    out, left, rem = [], np.full(P.shape[:-1] + (size,), n), np.ones(P.shape[:-1] + (size,))
    for j in range(P.shape[-1] - 1):
        pj = np.repeat(P[..., j][..., None], size, axis=-1)
        q = np.clip(np.where(rem > 0, pj / np.where(rem > 0, rem, 1), 0), 0, 1)
        x = rng.binomial(left, q)
        out.append(x)
        left = left - x
        rem = rem - pj
    out.append(left)
    return np.stack(out, axis=-1).astype(float)


def simulate(pB, pD, k, rng):
    """N_SIM adjudications of the drawn sample with k C charts in the code-/note- domain (k = 0 is the keep
    definition); returns the domain estimator's under-capture with bootstrap and coverage quantities."""
    pA, pC = 0.95, 0.50
    xA = rng.binomial(NS["A"], pA, N_SIM).astype(float)
    xB = rng.binomial(NS["B"], pB, N_SIM).astype(float)
    xD = rng.binomial(NS["D"], pD, N_SIM).astype(float)
    xCs = rng.binomial(NS["C"] - k, pC, N_SIM).astype(float)
    xCm = rng.binomial(k, pC, N_SIM).astype(float) if k else np.zeros(N_SIM)

    def uc(xA, xB, xCs, xCm, xD):
        num = WT["B"] * xB + WT["D"] * xD + WT["C"] * xCm
        tot = WT["A"] * xA + WT["B"] * xB + WT["C"] * (xCs + xCm) + WT["D"] * xD
        with np.errstate(invalid="ignore", divide="ignore"):
            return num / tot
    est = uc(xA, xB, xCs, xCm, xD)
    # bootstrap within design strata; the C stratum has four categories (stay +/-, moved +/-)
    bA = rng.binomial(NS["A"], (xA / NS["A"])[:, None], (N_SIM, BOOT)).astype(float)
    bB = rng.binomial(NS["B"], (xB / NS["B"])[:, None], (N_SIM, BOOT)).astype(float)
    bD = rng.binomial(NS["D"], (xD / NS["D"])[:, None], (N_SIM, BOOT)).astype(float)
    PC = np.stack([xCs, NS["C"] - k - xCs, xCm, k - xCm], axis=-1) / NS["C"]
    bC = _nested_multinomial(rng, NS["C"], PC, BOOT)
    b = uc(bA, bB, bC[..., 0], bC[..., 2], bD)
    lo, hi = np.nanpercentile(b, [2.5, 97.5], axis=1)
    return est, lo, hi


def design_stage_both_ways(con):
    rng = np.random.default_rng(SEED)
    T_of = lambda pB, pD: 0.95 * NPOP_KEEP["A"] + pB * NPOP_KEEP["B"] + 0.5 * NPOP_KEEP["C"] + pD * NPOP_KEEP["D"]
    rows = []
    for pB in (0.95, 0.85, 0.75):
        for d100 in (0, 1, 2, 3, 5):
            pD = d100 / 100
            T = T_of(pB, pD)
            truth_keep = (pB * NPOP_KEEP["B"] + pD * NPOP_KEEP["D"]) / T
            truth_drop = truth_keep + (0.95 * MOVERS_POP["A_to_B"] + 0.5 * MOVERS_POP["C_to_D"]) / T
            row = {"ppv_B": pB, "D_per_100": d100, "true_under_capture_keep_pct": pct(100 * truth_keep),
                   "true_under_capture_drop_pct": pct(100 * truth_drop), "by_k": {}}
            for k in range(0, FLOOR):
                est, lo, hi = simulate(pB, pD, k, rng)
                tr = truth_keep if k == 0 else truth_drop
                xd = NS["D"] * pD
                num = WT["B"] * NS["B"] * pB + WT["D"] * xd + WT["C"] * k * 0.5
                den = WT["A"] * NS["A"] * 0.95 + WT["B"] * NS["B"] * pB + WT["C"] * NS["C"] * 0.5 + WT["D"] * xd
                row["by_k"][k] = {"sim_mean_pct": 100 * float(np.nanmean(est)),
                                  "boot_mean_width_pct": 100 * float(np.nanmean(hi - lo)),
                                  "boot_coverage_pct": 100 * float(np.mean((lo <= tr) & (tr <= hi))),
                                  "shift_one_more_D_positive_pp": 100 * ((num + WT["D"]) / (den + WT["D"]) - num / den)}
            rows.append(row)
    # the drawn sample has a count below 11 of C charts that change cell (and none from A); only the range
    # over k = 1..10 is written, so the realised k cannot be read back from the figures
    out = {"method": ("vectorized domain estimator on the drawn design (80/150/70/100, design weights kept); "
                      "k C charts carry the code-/note- domain; 2,000 simulated adjudications x 500 bootstrap "
                      "replicates per scenario and k; seed 20261218"),
           "k_note": "k = 0 is the keep definition. Drop figures are given as the range over k = 1..10 (the realised k is <11).",
           "ppv_and_sensitivity": "do not involve the code axis; identical under keep and drop",
           "scenarios": []}
    for r in rows:
        kk = r["by_k"]
        drop = {q: [round(min(kk[k][q] for k in range(1, FLOOR)), 2), round(max(kk[k][q] for k in range(1, FLOOR)), 2)]
                for q in ("sim_mean_pct", "boot_mean_width_pct", "boot_coverage_pct", "shift_one_more_D_positive_pp")}
        out["scenarios"].append({"ppv_B": r["ppv_B"], "D_per_100": r["D_per_100"],
                                 "true_under_capture_keep_pct": r["true_under_capture_keep_pct"],
                                 "true_under_capture_drop_pct": r["true_under_capture_drop_pct"],
                                 "keep_this_simulation": {q: round(kk[0][q], 2) for q in kk[0]},
                                 "drop_range_over_k_1_to_10": drop})
    sc = out["scenarios"]

    def span(sel, q, side):
        vals = [s[side][q] if side == "keep_this_simulation" else s[side][q] for s in sc if sel(s)]
        if side == "keep_this_simulation":
            return [round(min(vals), 2), round(max(vals), 2)]
        return [round(min(v[0] for v in vals), 2), round(max(v[1] for v in vals), 2)]
    out["summary"] = {
        "true_under_capture_range_pct": {"keep": [min(s["true_under_capture_keep_pct"] for s in sc), max(s["true_under_capture_keep_pct"] for s in sc)],
                                         "drop": [min(s["true_under_capture_drop_pct"] for s in sc), max(s["true_under_capture_drop_pct"] for s in sc)]},
        "boot_width_D0_pct": {"keep": span(lambda s: s["D_per_100"] == 0, "boot_mean_width_pct", "keep_this_simulation"),
                              "drop": span(lambda s: s["D_per_100"] == 0, "boot_mean_width_pct", "drop_range_over_k_1_to_10")},
        "boot_width_D1to5_pct": {"keep": span(lambda s: s["D_per_100"] > 0, "boot_mean_width_pct", "keep_this_simulation"),
                                 "drop": span(lambda s: s["D_per_100"] > 0, "boot_mean_width_pct", "drop_range_over_k_1_to_10")},
        "shift_one_more_D_positive_pp": {"keep": span(lambda s: True, "shift_one_more_D_positive_pp", "keep_this_simulation"),
                                         "drop": span(lambda s: True, "shift_one_more_D_positive_pp", "drop_range_over_k_1_to_10")},
        "coverage_D1_pct": {"keep": span(lambda s: s["D_per_100"] == 1, "boot_coverage_pct", "keep_this_simulation"),
                            "drop": span(lambda s: s["D_per_100"] == 1, "boot_coverage_pct", "drop_range_over_k_1_to_10")},
        "coverage_D3plus_pct": {"keep": span(lambda s: s["D_per_100"] >= 3, "boot_coverage_pct", "keep_this_simulation"),
                                "drop": span(lambda s: s["D_per_100"] >= 3, "boot_coverage_pct", "drop_range_over_k_1_to_10")}}
    pubf = json.load(open("docs/run_2026-09-19/results/aim1a_precision_forecast.json"))["scenarios"]
    pick = lambda sel, f: [min(f(x) for x in pubf if sel(x)), max(f(x) for x in pubf if sel(x))]
    out["published_keep_for_reference"] = {
        "source": "docs/run_2026-09-19/results/aim1a_precision_forecast.json (seed 20260924; different random draws)",
        "true_under_capture_range_pct": pick(lambda x: True, lambda x: x["closed_form_under_capture_pct"]),
        "boot_width_D0_pct": pick(lambda x: x["D_positives_per_100"] == 0, lambda x: x["bootstrap_ci"]["mean_width_pct"]),
        "boot_width_D1to5_pct": pick(lambda x: x["D_positives_per_100"] > 0, lambda x: x["bootstrap_ci"]["mean_width_pct"]),
        "shift_one_more_D_positive_pp": pick(lambda x: True, lambda x: x["cell_D"]["shift_per_additional_D_positive_pct_points"]),
        "coverage_D1_pct": pick(lambda x: x["D_positives_per_100"] == 1, lambda x: x["bootstrap_ci"]["coverage_closed_form_pct"]),
        "coverage_D3plus_pct": pick(lambda x: x["D_positives_per_100"] >= 3, lambda x: x["bootstrap_ci"]["coverage_closed_form_pct"])}
    return out


if __name__ == "__main__":
    main()
