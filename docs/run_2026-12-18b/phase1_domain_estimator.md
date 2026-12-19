# Phase 1 — Domain estimation in the estimator of record

Written 2026-12-18 by the unattended run `run_2026-12-18b`. Nothing is committed.

## 1. What was added to `scripts/aim1a_estimator.py`

A new code path. Lines were only inserted; no existing line was changed or removed (`diff` against the copy taken at the start of the run shows insertions only: five hunks, all `a`).

| Function | What it does |
| --- | --- |
| `domain_point_estimates(strata, domains, outcomes, weights)` | Under-capture, note-rule PPV and sensitivity with the cells defined by `domains`. Each chart keeps the design weight of the stratum it was drawn from. |
| `domain_population_sizes(strata, domains, weights)` | Estimated population of each domain cell, Σ wᵢ 1[dᵢ = d]. Sums to the population whatever the domains are. |
| `domain_linearized_se(...)` | Delta-method SE, stratified by **design** stratum, with each chart's contribution attributed to its domain cell. |
| `domain_bootstrap(...)` | Charts resampled within design strata (as a multinomial redraw of the domain × outcome categories in each stratum). Weights never change. |
| `domain_full_estimate(...)` | The domain analogue of `full_estimate`. |
| `domain_counts(...)`, `run_domain(...)` | Per-stratum × per-domain counts (`<11` applied) and the file-level entry point. |
| `--domain <file>` (command line) | Optional. A review_id-keyed file with a `domain_cell` column. Adds a `domain_estimates` block. Without it the output is byte-for-byte what it was. |

"Insufficient information" is handled as in the stratum estimator. When it is **excluded**, the answered charts of a design stratum share that stratum's weight, w′ = w_h · n_h / (n_h − ins_h). When it is **counted negative**, weights are unchanged.

Design weights must be constant within each design stratum. The function refuses input where they are not.

## 2. Existing behaviour untouched

- **Existing tests.** `tests/test_aim1a_estimator.py` is unchanged, and its 6 tests pass.
- **Whole suite.** 153 tests pass (`pytest tests/`, 202 s), including the 21 new ones.
- **Existing outputs.** `scripts/run0919_precision_forecast.py` is the one tracked script whose output goes through the estimator. It was re-run, with its two tracked outputs copied aside first. The Markdown page came out identical. The JSON differs in one field only, `runtime_s` (12.5 → 9.2), and every estimate is identical to the last digit. The JSON was then restored, and `git status` shows both files unchanged.

## 3. New tests — `tests/test_aim1a_domain.py` (synthetic data only)

| Test | What it shows |
| --- | --- |
| domain = stratum, point estimates | `==` to `point_estimates`, both ways of handling Insufficient, with and without insufficient charts |
| domain = stratum, linearized SE | equal to `linearized_se` within 1e-12 (relative); variance shares within 1e-9 |
| domain = stratum, bootstrap | every replicate **bit-identical** to `bootstrap_counts` (same seed) |
| domain = stratum, full estimate | estimates and bootstrap intervals identical |
| known answer | a 16-chart design with one A→B and one C→D reclassification: domain totals, under-capture 155/175, sensitivity 70/175, PPV 70/120 and domain sizes 30/90/15/405, computed by hand |
| known answer, Insufficient excluded | the answered charts of the design stratum carry its weight (exact fractions) |
| weights sum to the population | for 20 random domain assignments; and per cell when domain = stratum |
| reclassification changes no weight | the weight list is unchanged after a domain estimate |
| weights must be fixed per stratum | refused otherwise |
| variance against a brute-force bootstrap | an independent loop that resamples chart indices within strata, 1,500 replicates. The multinomial bootstrap SD agrees within 10% and the linearized SE within 15%, both ways of handling Insufficient |
| file-level run | `run_domain` with domain = stratum equals `run`; `run` without a domain file has no new key; small counts are `<11`; no identifier appears in the output |

## 4. Yesterday's result reproduced through the new path

Script: `docs/run_2026-12-18b/scripts/phase1_reproduce_5719.py`. Results: `docs/run_2026-12-18b/results/phase1_reproduce_5719.json`.

The two sample shares are estimator quantities with a pseudo-outcome:

- the recovery share is the under-capture estimate with y = note-positive;
- the corroboration share is the sensitivity with y = code-positive.

In both, the domain cell is the (code, note) cell under the definition and code set in question, and every chart keeps its stored stratum and weight.

| Compared | Result |
| --- | --- |
| Sample estimates published in the original | 3 of 3 agree (to the published two decimals) |
| Sample estimates the original withheld | 13 of 13 agree with the original's formula, recomputed in memory (difference ≤ 1e-9 pp). Still withheld; no value written |
| Design weights; their sum (373,992.0) | agree |
| Census cell counts published in the original | 20 of 20 agree (recounted; the census is not an estimator quantity) |
| Bound per reclassified positive chart (w_C / T) | the estimator moves the under-capture estimate by exactly w_C / T in all 15 design scenarios; the published range (0.0231–0.0458 pp) agrees |
| **Differences** | **none** |

**Not compared: the intervals.** The original used a subject-cluster bootstrap and withheld every sample interval. The estimator's bootstrap resamples charts within strata. With these pseudo-outcomes, under definition (b) with the current code set, the outcome is constant within each stratum, so the interval is a single point. Elsewhere its spread comes only from the charts that change cell, which number below 11. It is not written, for the same reason as the original's.

**One field left out on purpose.** The number of sampled charts whose cell differs from their stratum is not written. Under (a), (c) and (d) the current and removed counts can each clear 11 while their difference is the count of charts that change cell, which is below 11.
