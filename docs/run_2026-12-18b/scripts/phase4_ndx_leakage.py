#!/usr/bin/env python3
"""run_2026-12-18b Phase 4.1 — how much `n_diagnoses` changes when the four phenotype codes are left out.

Descriptive only: counts, medians, standardized differences and rank statistics (AUROC of the single raw
feature, a Mann-Whitney statistic). No model is fitted or scored. GOLD_HOLDOUT admissions are excluded from
every statistic that involves the note label; only partition membership is read from the splits.

`n_diagnoses` = count(DISTINCT (seq_num, icd_version)) per admission (scripts/masld_config.py:61). The
phenotype-code-free count drops the (seq_num, icd_version) pairs whose code is in MASLD_PREDICATE.
Counts 1-10 are written "<11", with complementary suppression.

Writes docs/run_2026-12-18b/results/phase4_ndx_leakage.json.
"""
import json, sys, time
import duckdb, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score

sys.path.insert(0, "scripts")
from masld_config import DATA, MASLD_PREDICATE, SPLITS_V1

T0 = time.time()
FLOOR = 11
OUT = "docs/run_2026-12-18b/results/phase4_ndx_leakage.json"
con = duckdb.connect()
dx = con.execute(f"""
  SELECT hadm_id,
         count(DISTINCT (seq_num, icd_version)) AS n_dx,
         count(DISTINCT CASE WHEN {MASLD_PREDICATE} THEN (seq_num, icd_version) END) AS n_pheno
  FROM read_csv('{DATA}/diagnoses_icd.csv.gz', types={{'icd_code':'VARCHAR'}})
  GROUP BY hadm_id""").fetchdf()
fr = con.execute("SELECT hadm_id, code_positive, note_b, n_diagnoses FROM read_parquet('data/processed/aim1a_frame.parquet')").fetchdf()
ft = con.execute("SELECT hadm_id, n_diagnoses AS n_feat FROM read_parquet('data/processed/run_2026-09-19_features.parquet')").fetchdf()
sp = con.execute(f"SELECT hadm_id, partition FROM read_parquet('{SPLITS_V1}')").fetchdf()
d = fr.merge(dx, on="hadm_id", how="left").merge(ft, on="hadm_id", how="left").merge(sp, on="hadm_id", how="left")
d["n_free"] = d.n_dx - d.n_pheno
d["delta"] = d.n_pheno


def cnt(v):
    v = int(v)
    return "<11" if 0 < v < FLOOR else v


def med(x):
    q = np.percentile(x, [50, 25, 75])
    return [float(round(v, 1)) for v in q]


def smd(a, b):
    return float(round((a.mean() - b.mean()) / np.sqrt((a.var() + b.var()) / 2), 3))


res = {"population_admissions": int(len(d)),
       "checks": {"frame_n_diagnoses_equals_recomputed": bool((d.n_diagnoses == d.n_dx).all()),
                  "feature_file_n_diagnoses_equals_recomputed_where_present": bool((d.n_feat.dropna() == d.n_dx[d.n_feat.notna()]).all()),
                  "feature_file_rows_matched": int(d.n_feat.notna().sum()),
                  "code_negative_have_no_phenotype_rows": bool((d.delta[~d.code_positive] == 0).all()),
                  "code_positive_have_at_least_one": bool((d.delta[d.code_positive] >= 1).all())}}

by = {}
for lab, m in [("code_positive", d.code_positive), ("code_negative", ~d.code_positive)]:
    x = d[m]
    dist = {"1": int((x.delta == 1).sum()), "2": int((x.delta == 2).sum()), "3_or_more": int((x.delta >= 3).sum())}
    if lab == "code_negative":
        dist = {"0": int(len(x))}
    by[lab] = {"admissions": int(len(x)),
               "pct_changed": float(round(100 * (x.delta > 0).mean(), 2)),
               "change_distribution": dist,
               "mean_change": float(round(x.delta.mean(), 3)),
               "n_diagnoses_median_iqr": med(x.n_dx),
               "phenotype_free_median_iqr": med(x.n_free),
               "median_relative_reduction_pct": float(round(100 * np.median(x.delta / x.n_dx), 1))}
# complementary suppression on the change distribution of code-positive admissions
cd = by["code_positive"]["change_distribution"]
small = [k for k, v in cd.items() if 0 < v < FLOOR]
if small:
    for k in small:
        cd[k] = "<11"
    if len(small) == 1:                    # one suppressed cell would follow from the total: suppress the next smallest too
        k2 = min((k for k in cd if cd[k] != "<11"), key=lambda k: cd[k])
        cd[k2] = "withheld"
res["by_code_status"] = by

cp = d.code_positive.astype(int)
res["association_with_code_axis_population"] = {
    "smd_code_pos_vs_neg": {"n_diagnoses": smd(d.n_dx[d.code_positive], d.n_dx[~d.code_positive]),
                            "phenotype_free": smd(d.n_free[d.code_positive], d.n_free[~d.code_positive])},
    "auroc_single_feature_for_code_positive": {"n_diagnoses": float(round(roc_auc_score(cp, d.n_dx), 4)),
                                               "phenotype_free": float(round(roc_auc_score(cp, d.n_free), 4))}}

mt = d.partition.isin(["DEV", "TEST"])
lab = {}
for part in ["DEV", "TEST"]:
    x = d[d.partition == part]
    y = x.note_b.astype(int)
    lab[part] = {"admissions": int(len(x)),
                 "auroc_single_feature_for_note_b": {"n_diagnoses": float(round(roc_auc_score(y, x.n_dx), 4)),
                                                     "phenotype_free": float(round(roc_auc_score(y, x.n_free), 4))},
                 "auroc_within_code_positive": {"n_diagnoses": float(round(roc_auc_score(y[x.code_positive], x.n_dx[x.code_positive]), 4)),
                                                "phenotype_free": float(round(roc_auc_score(y[x.code_positive], x.n_free[x.code_positive]), 4))},
                 "auroc_within_code_negative_unchanged": float(round(roc_auc_score(y[~x.code_positive], x.n_dx[~x.code_positive]), 4)),
                 "rank_changes": {"pct_admissions_whose_value_changes": float(round(100 * (x.delta > 0).mean(), 2))}}
res["association_with_note_label_b"] = lab
res["note"] = ("AUROC of the raw feature alone is a rank statistic, not a model. The model-level effect needs a refit "
               "(amendment (s) draft) that this run does not perform.")
res["runtime_s"] = round(time.time() - T0, 1)
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps(res, indent=1))
