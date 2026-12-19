#!/usr/bin/env python3
"""run_2026-12-18b, Phase 4.4 — sensitivity refit for draft amendment (s): the structured arms that contain
`n_diagnoses` (FS-A, FS-AVAIL) refit with a phenotype-code-free count in its place.

STATUS: written and validated on SIMULATED data only. It has never been run on MIMIC. On real data it refuses
to start unless amendment (s) has been committed to the plan (see `--signed-commit`).

What it does, per arm (default: CatBoost FS-A and FS-AVAIL, unweighted, the tuned configuration of record):
  1. builds `n_diagnoses_codefree` = n_diagnoses - (distinct (seq_num, icd_version) pairs whose code is in
     MASLD_PREDICATE), and checks it is >= 0 and equals n_diagnoses on every code-negative admission;
  2. fits two models with the same seed, folds and inner early-stopping split: one with `n_diagnoses` (a refit
     of record, so that refit noise is not read as an effect) and one with `n_diagnoses_codefree` instead;
  3. DEV: 5-fold out-of-fold predictions by `splits_v1.fold`. TEST: one model fit on all of DEV.
  4. reports AUROC, AUPRC, Brier, calibration intercept and slope for both, on TEST and on code-negative TEST
     admissions, and the paired difference with a subject-cluster bootstrap interval on TEST;
  5. reports the rank of the count among CatBoost PredictionValuesChange importances in both fits.
GOLD_HOLDOUT rows are dropped right after loading and never fitted, predicted or scored. No locked file is
written or overwritten: outputs go to new paths only.

Usage
  scripts/run0919_env.sh scripts/run1218_ndx_sensitivity.py --simulate            # validation, synthetic data
  scripts/run0919_env.sh scripts/run1218_ndx_sensitivity.py --real --signed-commit <sha>   # NOT RUN
"""
import argparse, json, os, subprocess, sys, time
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

SEED = 20260919          # the structured arm's seed of record
REPS = 500
CFG_OF_RECORD = {"lr": 0.05, "depth": 8, "l2": 10}   # aim1b_structured.json tuning.cat.best
CAT = ["gender", "admission_type", "admission_location", "icd_era", "marital_status"]
PLAN = "docs/analysis_plan_prespecified.md"
AMENDMENT_MARK = "(s) Phenotype-code-free `n_diagnoses`"


# ---------------------------------------------------------------- guards
def require_signed(commit):
    """Refuse real data unless `commit` is an ancestor of HEAD and the plan at that commit holds amendment (s)."""
    if not commit:
        sys.exit("refusing: --real needs --signed-commit <sha> of the commit that added amendment (s) to the plan")
    if subprocess.run(["git", "merge-base", "--is-ancestor", commit, "HEAD"]).returncode != 0:
        sys.exit(f"refusing: {commit} is not an ancestor of HEAD")
    txt = subprocess.run(["git", "show", f"{commit}:{PLAN}"], capture_output=True, text=True).stdout
    if AMENDMENT_MARK not in txt:
        sys.exit(f"refusing: the plan at {commit} does not contain amendment (s)")


def drop_gold(df):
    out = df[df.partition != "GOLD_HOLDOUT"].reset_index(drop=True)
    assert (out.partition != "GOLD_HOLDOUT").all()
    return out


# ---------------------------------------------------------------- data
def add_codefree(df):
    """`n_pheno` = phenotype-code (seq_num, icd_version) pairs per admission."""
    df = df.copy()
    df["n_diagnoses_codefree"] = df.n_diagnoses - df.n_pheno
    assert (df.n_diagnoses_codefree >= 0).all(), "phenotype rows exceed all rows"
    assert (df.loc[~df.code_positive.astype(bool), "n_pheno"] == 0).all(), "a code-negative admission has a phenotype row"
    assert (df.loc[df.code_positive.astype(bool), "n_pheno"] >= 1).all(), "a code-positive admission has no phenotype row"
    return df


def load_real():
    import duckdb
    sys.path.insert(0, "scripts")
    from masld_config import DATA, MASLD_PREDICATE, SPLITS_V1
    con = duckdb.connect()
    ph = con.execute(f"""SELECT hadm_id, count(DISTINCT CASE WHEN {MASLD_PREDICATE} THEN (seq_num, icd_version) END) AS n_pheno
                         FROM read_csv('{DATA}/diagnoses_icd.csv.gz', types={{'icd_code':'VARCHAR'}}) GROUP BY hadm_id""").fetchdf()
    df = con.execute(f"""SELECT x.*, s.partition, s.fold, f.note_b, f.code_positive
                         FROM read_parquet('data/processed/run_2026-09-19_features.parquet') x
                         JOIN read_parquet('{SPLITS_V1}') s USING (hadm_id)
                         JOIN read_parquet('data/processed/aim1a_frame.parquet') f USING (hadm_id)""").fetchdf()
    df = drop_gold(df.merge(ph, on="hadm_id", how="left"))
    df["y"] = df.note_b.astype(int)
    cls = json.load(open("docs/run_2026-09-19/results/feature_classification.json"))
    fs = {"FS-A": cls["clinical"] + cls["availability"], "FS-AVAIL": cls["availability"]}
    cfg = json.load(open("docs/run_2026-09-19/results/aim1b_structured.json"))["tuning"]["cat"]["best"]
    assert cfg == CFG_OF_RECORD, cfg
    return df, fs


def simulate(n_subj=3000, seed=7, leak=True, no_pheno=False):
    """Synthetic admissions with the study's columns. The label depends on a latent liver state; the code axis
    depends on it too; `n_diagnoses` carries +1 per phenotype row, as in MIMIC."""
    r = np.random.default_rng(seed)
    subj = np.repeat(np.arange(n_subj), r.integers(1, 4, n_subj))
    n = len(subj)
    part = np.where(r.random(n_subj) < 0.8, "DEV", np.where(r.random(n_subj) < 0.9, "TEST", "GOLD_HOLDOUT"))[subj]
    fold = r.integers(0, 5, n_subj)[subj]
    liver = r.random(n) < 0.08
    code = liver & (r.random(n) < 0.25) | (~liver & (r.random(n) < 0.01))
    n_pheno = np.where(code, 1 + (r.random(n) < 0.002), 0) * (0 if no_pheno else 1)
    code = code if not no_pheno else np.zeros(n, bool)
    base = r.poisson(10 + 3 * liver)
    df = pd.DataFrame({"hadm_id": np.arange(n), "subject_id": subj, "partition": part, "fold": fold,
                       "code_positive": code, "y": (liver & (r.random(n) < 0.7)).astype(int),
                       "age": r.normal(60, 15, n).round(), "omr_BMI": r.normal(28 + 3 * liver, 5, n),
                       "first_val_ALT": r.lognormal(3.3 + 0.3 * liver, 0.5, n), "n_rx_orders": r.poisson(20, n),
                       "gender": pd.Categorical(r.choice(["F", "M"], n)), "icd_era": pd.Categorical(r.choice(["9", "10"], n)),
                       "n_pheno": n_pheno})
    df["n_diagnoses"] = base + (df.n_pheno if leak else 0)
    fs = {"FS-A": ["age", "omr_BMI", "first_val_ALT", "gender", "icd_era", "n_rx_orders", "n_diagnoses"],
          "FS-AVAIL": ["n_rx_orders", "n_diagnoses"]}
    return df, fs


# ---------------------------------------------------------------- model
def make_model(iters):
    from catboost import CatBoostClassifier
    c = CFG_OF_RECORD
    return CatBoostClassifier(iterations=iters, learning_rate=c["lr"], depth=c["depth"], l2_leaf_reg=c["l2"], thread_count=4, verbose=0,
                              random_seed=SEED, eval_metric="Logloss", early_stopping_rounds=50, allow_writing_files=False)


def inner_split(tr, rng):
    subj = tr.subject_id.unique()
    es = set(rng.choice(subj, max(1, int(0.1 * len(subj))), replace=False))
    m = tr.subject_id.isin(es)
    return tr[~m], tr[m]


def fit_predict(tr, ap, feats, rng, iters):
    a, b = inner_split(tr, rng)
    m = make_model(iters)
    m.fit(a[feats], a.y, cat_features=[f for f in feats if f in CAT], eval_set=(b[feats], b.y))
    return np.clip(m.predict_proba(ap[feats])[:, 1], 1e-6, 1 - 1e-6), m


def metrics(y, p):
    import statsmodels.api as sm
    lg = np.log(p / (1 - p))
    out = {"n": int(len(y)), "auroc": float(roc_auc_score(y, p)), "auprc": float(average_precision_score(y, p)),
           "brier": float(brier_score_loss(y, p))}
    try:
        f = sm.GLM(y, sm.add_constant(lg), family=sm.families.Binomial()).fit()
        out["cal_slope"] = float(f.params[1])
        out["cal_intercept"] = float(sm.GLM(y, np.ones_like(lg), family=sm.families.Binomial(), offset=lg).fit().params[0])
    except Exception:          # tiny synthetic sets can be separable
        out["cal_slope"] = out["cal_intercept"] = None
    return out


def paired_boot(y, p0, p1, subj, reps, seed):
    """Subject-cluster bootstrap of (codefree - with-codes) for AUROC, AUPRC, Brier."""
    r = np.random.default_rng(seed)
    codes, inv = np.unique(subj, return_inverse=True)
    idx_by = pd.Series(np.arange(len(y))).groupby(inv).apply(np.array).values
    d = {"auroc": [], "auprc": [], "brier": []}
    for _ in range(reps):
        take = np.concatenate([idx_by[i] for i in r.integers(0, len(codes), len(codes))])
        yy = y[take]
        if yy.min() == yy.max():
            continue
        d["auroc"].append(roc_auc_score(yy, p1[take]) - roc_auc_score(yy, p0[take]))
        d["auprc"].append(average_precision_score(yy, p1[take]) - average_precision_score(yy, p0[take]))
        d["brier"].append(brier_score_loss(yy, p1[take]) - brier_score_loss(yy, p0[take]))
    return {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for k, v in d.items()}


def importance_rank(m, feats, name):
    imp = pd.Series(m.get_feature_importance(), index=feats).sort_values(ascending=False)
    return {"rank": int(list(imp.index).index(name) + 1), "of": len(feats), "value": float(imp[name])}


def run_arm(df, feats, iters, reps):
    dev, test = df[df.partition == "DEV"].reset_index(drop=True), df[df.partition == "TEST"].reset_index(drop=True)
    alt = [("n_diagnoses_codefree" if f == "n_diagnoses" else f) for f in feats]
    res = {}
    preds = {}
    for tag, fset in [("with_codes", feats), ("codefree", alt)]:
        rng = np.random.default_rng(SEED)                 # same draws for both versions
        oof = np.zeros(len(dev))
        for k in range(5):
            tr, ap = dev[dev.fold != k], dev[dev.fold == k]
            oof[ap.index], _ = fit_predict(tr, ap, fset, rng, iters)
        pt, m = fit_predict(dev, test, fset, rng, iters)
        cneg = ~test.code_positive.astype(bool).values
        res[tag] = {"dev_oof": metrics(dev.y.values, oof), "test": metrics(test.y.values, pt),
                    "test_code_negative_only": metrics(test.y.values[cneg], pt[cneg]),
                    "importance_of_count": importance_rank(m, fset, fset[feats.index("n_diagnoses")])}
        preds[tag] = pt
    res["test_difference_codefree_minus_with_codes"] = {
        k: res["codefree"]["test"][k] - res["with_codes"]["test"][k] for k in ("auroc", "auprc", "brier")}
    res["test_difference_ci95"] = paired_boot(test.y.values, preds["with_codes"], preds["codefree"], test.subject_id.values, reps, SEED)
    res["max_abs_prediction_change_test"] = float(np.max(np.abs(preds["codefree"] - preds["with_codes"])))
    return res


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--simulate", action="store_true")
    g.add_argument("--real", action="store_true")
    ap.add_argument("--signed-commit")
    ap.add_argument("--arms", default="FS-A,FS-AVAIL")
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    if a.real:
        require_signed(a.signed_commit)
        df, fs = load_real()
        iters, reps = 1000, REPS
        out = a.out or "docs/run_ndx_sensitivity/results/aim1b_ndx_sensitivity.json"
    else:
        out = a.out or "docs/run_2026-12-18b/results/run1218_ndx_sensitivity_SIMULATED.json"
        iters, reps = 200, 100
        res = {"data": "SIMULATED — no MIMIC data", "validation": {}}
        # V1: with a leak, the code-free count no longer separates code-positive admissions by the extra row
        df, fs = simulate(leak=True)
        df = add_codefree(drop_gold(df))
        res["validation"]["gold_rows_after_drop"] = int((df.partition == "GOLD_HOLDOUT").sum())
        res["validation"]["codefree_equals_count_on_code_negative"] = bool(
            (df.n_diagnoses_codefree[~df.code_positive] == df.n_diagnoses[~df.code_positive]).all())
        res["validation"]["mean_gap_code_pos_minus_neg"] = {
            "with_codes": float(df.n_diagnoses[df.code_positive].mean() - df.n_diagnoses[~df.code_positive].mean()),
            "codefree": float(df.n_diagnoses_codefree[df.code_positive].mean() - df.n_diagnoses_codefree[~df.code_positive].mean())}
        res["arms_leak"] = {arm: run_arm(df, fs[arm], iters, reps) for arm in a.arms.split(",")}
        # V2: with no phenotype rows at all, both versions must give identical predictions (same seed, same data)
        df0, fs0 = simulate(leak=True, no_pheno=True)
        df0 = add_codefree(drop_gold(df0))
        r0 = run_arm(df0, fs0["FS-A"], iters, reps)
        res["validation"]["no_phenotype_rows_identical_predictions"] = r0["max_abs_prediction_change_test"] == 0.0
        # V3: the real-data guard refuses without a signed commit
        res["validation"]["real_guard_refuses_without_commit"] = subprocess.run(
            [sys.executable, __file__, "--real"], capture_output=True).returncode != 0
        res["validation"]["real_guard_refuses_unsigned_head"] = subprocess.run(
            [sys.executable, __file__, "--real", "--signed-commit", "HEAD"], capture_output=True).returncode != 0
        res["runtime_s"] = round(time.time() - t0, 1)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        json.dump(res, open(out, "w"), indent=1)
        ok = (res["validation"]["gold_rows_after_drop"] == 0 and res["validation"]["codefree_equals_count_on_code_negative"]
              and res["validation"]["no_phenotype_rows_identical_predictions"] and res["validation"]["real_guard_refuses_without_commit"]
              and res["validation"]["real_guard_refuses_unsigned_head"])
        print(json.dumps(res["validation"], indent=1))
        print("VALIDATION", "PASS" if ok else "FAIL", "->", out)
        sys.exit(0 if ok else 1)
    df = add_codefree(df)
    res = {"arms": {arm: run_arm(df, fs[arm], iters, reps) for arm in a.arms.split(",")},
           "signed_commit": a.signed_commit, "runtime_s": round(time.time() - t0, 1)}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
