"""Tests for the domain-estimation path of scripts/aim1a_estimator.py (run_2026-12-18b, Phase 1).

Synthetic data only: no credentialed file is read. The locked design weights and cell sizes are used as
constants, as in tests/test_aim1a_estimator.py, which is not modified.
"""
from fractions import Fraction

import numpy as np
import pandas as pd
import pytest

from scripts import aim1a_estimator as E

A, B, C, D = E.CELLS
W = {A: 62.8375, B: 151.9933, C: 10.1857, D: 3454.53}
NPOP = {A: 5027, B: 22799, C: 713, D: 345453}
NS = {A: 80, B: 150, C: 70, D: 100}


def charts_from_counts(counts, weights=W):
    """Expand {cell: {n, x, ins}} into per-chart arrays (stratum, outcome, weight), pos first then neg, ins."""
    h, y, w = [], [], []
    for c in E.CELLS:
        n, x, ins = counts[c]["n"], counts[c]["x"], counts[c].get("ins", 0)
        h += [c] * n
        y += ["pos"] * x + ["neg"] * (n - x - ins) + ["ins"] * ins
        w += [weights[c]] * n
    return h, y, w


HAND = {A: {"n": 80, "x": 76, "ins": 0}, B: {"n": 150, "x": 128, "ins": 0},
        C: {"n": 70, "x": 35, "ins": 0}, D: {"n": 100, "x": 1, "ins": 0}}
WITH_INS = {A: {"n": 80, "x": 70, "ins": 3}, B: {"n": 150, "x": 120, "ins": 12},
            C: {"n": 70, "x": 30, "ins": 5}, D: {"n": 100, "x": 4, "ins": 20}}


# ------------------------------------------------------------------ domain == stratum: equals the estimator
@pytest.mark.parametrize("counts", [HAND, WITH_INS])
@pytest.mark.parametrize("ins", ["exclude", "negative"])
def test_domain_equal_to_stratum_point_estimates_identical(counts, ins):
    h, y, w = charts_from_counts(counts)
    assert E.domain_point_estimates(h, h, y, w, ins) == E.point_estimates(counts, W, ins)


@pytest.mark.parametrize("counts", [HAND, WITH_INS])
@pytest.mark.parametrize("ins", ["exclude", "negative"])
def test_domain_equal_to_stratum_linearized_equal(counts, ins):
    h, y, w = charts_from_counts(counts)
    a, b = E.domain_linearized_se(h, h, y, w, ins), E.linearized_se(counts, W, ins)
    for q in ("under_capture", "ppv", "sensitivity"):
        assert a[q]["se"] == pytest.approx(b[q]["se"], rel=1e-12, abs=0)
        for c in E.CELLS:
            assert a[q]["variance_share"][c] == pytest.approx(b[q]["variance_share"][c], rel=1e-9, abs=1e-15)


@pytest.mark.parametrize("counts", [HAND, WITH_INS])
@pytest.mark.parametrize("ins", ["exclude", "negative"])
def test_domain_equal_to_stratum_bootstrap_bit_identical(counts, ins):
    h, y, w = charts_from_counts(counts)
    a = E.domain_bootstrap(h, h, y, w, reps=700, seed=11, insufficient=ins)
    b = E.bootstrap_counts(counts, W, reps=700, seed=11, insufficient=ins)
    for q in ("under_capture", "ppv", "sensitivity"):
        assert np.array_equal(a[q], b[q], equal_nan=True)


def test_domain_equal_to_stratum_full_estimate():
    h, y, w = charts_from_counts(WITH_INS)
    a = E.domain_full_estimate(h, h, y, w, reps=300, seed=5)
    b = E.full_estimate(WITH_INS, W, reps=300, seed=5)
    for q in ("under_capture", "ppv", "sensitivity"):
        assert a[q]["estimate_pct"] == b[q]["estimate_pct"]
        assert a[q]["bootstrap_ci_pct"] == b[q]["bootstrap_ci_pct"]
        assert a[q]["linearized_se_pct"] == pytest.approx(b[q]["linearized_se_pct"], rel=1e-12)


# ------------------------------------------------------------------ known answers with cells redefined
TINY_W = {A: 10.0, B: 20.0, C: 5.0, D: 100.0}


def tiny(ins_in_D=False):
    h = [A] * 4 + [B] * 4 + [C] * 4 + [D] * 4
    y = ["pos", "pos", "pos", "neg"] + ["pos", "pos", "neg", "neg"] + ["pos", "neg", "neg", "neg"] + \
        ["pos", "neg", "neg", "ins" if ins_in_D else "neg"]
    d = list(h)
    d[0] = B     # an A chart (positive) whose code no longer counts: A -> B
    d[8] = D     # a C chart (positive): C -> D
    w = [TINY_W[c] for c in h]
    return h, d, y, w


def test_known_answer_domain_totals():
    h, d, y, w = tiny()
    # T_A = 10*2, T_B = 10*1 + 20*2, T_C = 0, T_D = 5*1 + 100*1  -> total 175
    est = E.domain_point_estimates(h, d, y, w, "exclude")
    assert est["under_capture"] == pytest.approx(155 / 175, rel=1e-15)
    assert est["sensitivity"] == pytest.approx(70 / 175, rel=1e-15)
    # N_A = 10*3, N_B = 10*1 + 20*4 -> PPV = 70 / 120
    assert est["ppv"] == pytest.approx(70 / 120, rel=1e-15)
    assert E.domain_population_sizes(h, d, w) == {A: 30.0, B: 90.0, C: 15.0, D: 405.0}


def test_known_answer_insufficient_excluded_reweights_within_design_stratum():
    h, d, y, w = tiny(ins_in_D=True)
    # D stratum: 4 charts, 1 insufficient -> each answered D chart carries 100 * 4/3
    TD = Fraction(5) + Fraction(400, 3)
    tot = Fraction(20) + Fraction(50) + TD
    ex = E.domain_point_estimates(h, d, y, w, "exclude")
    assert ex["under_capture"] == pytest.approx(float((Fraction(50) + TD) / tot), rel=1e-14)
    ng = E.domain_point_estimates(h, d, y, w, "negative")
    assert ng["under_capture"] == pytest.approx(155 / 175, rel=1e-15)


def test_weights_sum_to_population_under_any_domain():
    rng = np.random.default_rng(7)
    h, y, w = charts_from_counts(HAND)
    for _ in range(20):
        d = list(rng.choice(E.CELLS, size=len(h)))
        sizes = E.domain_population_sizes(h, d, w)
        assert sum(sizes.values()) == pytest.approx(sum(W[c] * NS[c] for c in E.CELLS), rel=1e-12)
        assert abs(sum(sizes.values()) - sum(NPOP.values())) < 0.01   # 4-decimal weights: 373,991.994
    same = E.domain_population_sizes(h, h, w)
    for c in E.CELLS:
        assert same[c] == pytest.approx(NPOP[c], abs=0.5)    # weights are N_h / n_h rounded to 4 decimals


def test_reclassification_does_not_change_any_weight():
    h, y, w = charts_from_counts(HAND)
    d = list(h)
    for i in range(5):
        d[i] = B                       # five A charts move to domain B
    before = list(w)
    E.domain_full_estimate(h, d, y, w, reps=50, seed=1)
    assert w == before


def test_weights_must_be_constant_within_stratum():
    h, y, w = charts_from_counts(HAND)
    w[3] = w[3] * 2
    with pytest.raises(ValueError):
        E.domain_point_estimates(h, h, y, w)


# ------------------------------------------------------------------ variance against a brute-force bootstrap
def brute_force_bootstrap(h, d, y, w, reps, seed, insufficient):
    """Independent implementation: resample chart indices with replacement within each design stratum and
    recompute the domain point estimates from the resampled charts."""
    rng = np.random.default_rng(seed)
    h, d, y, w = (np.asarray(v, dtype=object if k < 3 else float) for k, v in enumerate((h, d, y, w)))
    idx_by = {c: np.where(h == c)[0] for c in E.CELLS}
    out = {q: [] for q in ("under_capture", "ppv", "sensitivity")}
    for _ in range(reps):
        take = np.concatenate([rng.choice(ix, size=len(ix), replace=True) for ix in idx_by.values() if len(ix)])
        e = E.domain_point_estimates(h[take], d[take], y[take], w[take], insufficient)
        for q in out:
            out[q].append(e[q])
    return {q: np.array(v) for q, v in out.items()}


def five71_like():
    """Cell D with 5 positives in 100; ten A charts and ten C charts move to the code-negative domain."""
    counts = {A: {"n": 80, "x": 72, "ins": 2}, B: {"n": 150, "x": 120, "ins": 6},
              C: {"n": 70, "x": 30, "ins": 3}, D: {"n": 100, "x": 5, "ins": 4}}
    h, y, w = charts_from_counts(counts)
    d = list(h)
    a_idx = [i for i, c in enumerate(h) if c == A]
    c_idx = [i for i, c in enumerate(h) if c == C]
    for i in a_idx[::8][:10]:
        d[i] = B
    for i in c_idx[::7][:10]:
        d[i] = D
    return h, d, y, w


@pytest.mark.parametrize("ins", ["exclude", "negative"])
def test_linearized_and_multinomial_bootstrap_agree_with_brute_force(ins):
    h, d, y, w = five71_like()
    bf = brute_force_bootstrap(h, d, y, w, reps=1500, seed=20261218, insufficient=ins)
    mb = E.domain_bootstrap(h, d, y, w, reps=4000, seed=3, insufficient=ins)
    lin = E.domain_linearized_se(h, d, y, w, ins)
    for q in ("under_capture", "ppv", "sensitivity"):
        sd_bf = float(np.std(bf[q], ddof=1))
        assert abs(float(np.std(mb[q], ddof=1)) - sd_bf) / sd_bf < 0.10
        assert abs(lin[q]["se"] - sd_bf) / sd_bf < 0.15
        assert abs(float(np.mean(mb[q])) - float(np.mean(bf[q]))) < 2 * sd_bf / np.sqrt(1500) + 0.01


# ------------------------------------------------------------------ the file-level entry point
def _key(tmp_path):
    rows, i = [], 0
    for c in E.CELLS:
        for _ in range(NS[c]):
            i += 1
            rows.append((f"R{i:04d}", 30000000 + i, 40000000 + i, c, False, W[c]))
    key = pd.DataFrame(rows, columns=["review_id", "hadm_id", "subject_id", "cell", "double_review", "weight"])
    p = tmp_path / "key.parquet"
    key.to_parquet(p)
    return key, str(p)


def test_run_domain_end_to_end_and_run_unchanged(tmp_path):
    key, kp = _key(tmp_path)
    resp = []
    for c in E.CELLS:
        ids = key[key.cell == c].review_id.tolist()
        resp += [(rid, "Definite" if k < HAND[c]["x"] else "Absent") for k, rid in enumerate(ids)]
    f1 = pd.DataFrame(resp, columns=["review_id", "primary_response"])
    p1 = tmp_path / "f1.csv"
    f1.to_csv(p1, index=False)
    # domain file equal to the stratum: domain estimates equal the stratum estimates
    dom = key[["review_id"]].assign(domain_cell=key["cell"])
    dp = tmp_path / "dom.csv"
    dom.to_csv(dp, index=False)
    base = E.run([str(p1)], master_key=kp, reps=100, seed=3)
    assert "domain_estimates" not in base
    de = E.run_domain([str(p1)], str(dp), master_key=kp, reps=100, seed=3)
    for ins in ("insufficient_excluded", "insufficient_counted_negative"):
        for q in ("under_capture", "ppv", "sensitivity"):
            assert de["estimates"][ins][q]["estimate_pct"] == base["estimates"][ins][q]["estimate_pct"]
            assert de["estimates"][ins][q]["bootstrap_ci_pct"] == base["estimates"][ins][q]["bootstrap_ci_pct"]
    assert de["charts_with_domain_different_from_stratum"] == 0
    # small counts are written <11 in the domain block too
    dom2 = dom.copy()
    dom2.loc[dom2.domain_cell == A, "domain_cell"] = [B] * 3 + [A] * (NS[A] - 3)
    dom2.to_csv(dp, index=False)
    de2 = E.run_domain([str(p1)], str(dp), master_key=kp, reps=50, seed=3)
    assert de2["charts_with_domain_different_from_stratum"] == "<11"
    assert de2["counts_by_stratum_and_domain"]["A"]["B"]["n"] == "<11"
    import json
    txt = json.dumps(de2, default=float)
    assert "30000001" not in txt and "40000001" not in txt
