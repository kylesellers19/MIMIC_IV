# Phase 8.2 — methods text for amendments (p) and (q): DRAFT, not applied

2026-12-18 (run_2026-12-18b). `docs/manuscript_methods_draft.md` (METH) was **not** edited. Line numbers below refer to METH as it stands in the working tree today (381 lines; its one uncommitted change, at line 5, does not move any line).

PLAN = `docs/analysis_plan_prespecified.md`; HIER = `docs/aim1b_hier_fusion.md`; HIER23 = `docs/aim1b_hier_fusion_S23.md`; HJ = `docs/run_2026-11-27/results/hier_fusion.json`; HJ23 = `docs/run_2026-11-27/results/hier_fusion_S23.json`; DI = `docs/run_2026-11-10/results/decisions_inputs.json`. Every number below is copied from HJ, HJ23 or DI with the key named; rounding follows the rendered pages.

## 1. What the methods draft says now

Searched for "(p)", "(q)", "hierarch", "Bayes", "classifier", "S23", "noisy", "P(YES)".

| Amendment | In METH | What is missing |
| --- | --- | --- |
| (p), classifier only | One sentence, METH:363: the arm "is evaluated as a classifier: no admission-level probability is defined for it, and no measure that needs one is reported (amendment (p), fixed on 2026-11-11 before any adjudication result was seen)." | What is reported against chart review (PLAN:137); that the arm does not enter a stacked model as a probability (PLAN:138); the two options not taken (PLAN:139); what had been seen (PLAN:140); the stated reason (PLAN:141); what it does not change (PLAN:142). METH:347 names "Amendments (h)–(k)" as governing the arm and does not name (p). |
| (q), hierarchical Bayesian fusion, S23 | Absent. No occurrence of "(q)", "hierarch", "Bayes" or "S23". §10's source list (METH:158) names no amendment (q) file. | The whole amendment: reason, inputs, strata, never-inputs, model and priors, sampler and its tests, convergence policy and outcome, evaluation, S23, labels, GOLD_HOLDOUT not scored, results. |

So both are incomplete: (p) partly, (q) entirely.

## 2. Amendment (p)

**Where.** METH §14, a new paragraph directly after the "Admission rule" paragraph (METH:363) and before "Lock" (METH:365). METH:363's last sentence could then stay as it is or be shortened to a pointer; that choice is not made here.

**Draft paragraph.**

> **Evaluation as a classifier (amendment (p)).** [1] On 2026-11-11 the study lead fixed how this arm is evaluated against chart review, before any adjudication result was seen (amendment (p)). [2] It is reported with the classification measures reported for the frozen keyword rule: sensitivity, specificity and predictive values, with the sampling weights. [3] No admission-level probability is defined for it; AUROC, AUPRC, calibration and any other measure that needs a score are not reported, and the arm does not enter a stacked model as a probability. [4] Two admission-level scores were considered and not taken: the maximum P(YES) over kept sentences with timing CURRENT or PAST, and a noisy-OR over those sentences. [5] Their distributions on the 29,980 admissions of the dev/test notes subsample had been seen when the amendment was written. [6] Cutting either score at 0.5 gave exactly the admission rule's labels; the rank correlation between the two scores was 0.996; of the 2,252 positive admissions, 2,208 had a maximum above 0.99. [7] The reason recorded is that the first-token probabilities are close to 0 or 1, so a score would add almost nothing to the label, and a discrimination or calibration measure on it would not be comparable with the continuous model arms. [8] No stored answer, label, lock or result was changed, and the three probabilities remain in the locked answers file.

**Sources, by sentence.**

| # | Source |
| --: | --- |
| 1 | PLAN:134 ("Decided by Kyle Sellers on 2026-11-11"), :136 ("Fixed on 2026-11-11, before any adjudication result was seen"); commit `646a027` (2026-11-11 07:35:31 −0500), pushed alone (`docs/run_2026-12-18/phase2_registration.md:69`) |
| 2 | PLAN:137 |
| 3 | PLAN:136, :138 |
| 4 | PLAN:139 |
| 5 | PLAN:140; DI key `n01.admissions` = 29980 (DI:5) |
| 6 | DI keys `n01.options.max_p.at_or_above_0_5_but_primary_negative` = 0 and `…below_0_5_but_primary_positive` = 0, and the same two keys under `n01.options.noisy_or` = 0 (DI:35–36, :63–64); `n01.noisy_or_minus_max.spearman` = 0.996 (DI:69); `n01.classifier_only.primary_positive_admissions` = 2252 and `n01.options.max_p.admissions_at_or_above_0_5` = 2252 (DI:33); `n01.options.max_p.admissions_above_0_99` = 2208 (DI:34). The noisy-OR count above 0.99 is withheld in DI (DI:62) and is not used. |
| 7 | PLAN:141 |
| 8 | PLAN:142 |

**Related line, not drafted.** METH:347 ("Amendments (h)–(k) … govern it") omits (p). `docs/run_2026-12-18/phase2_candidate_lines.md:80` lists it as a pre-specification claim that is only partly supported; how such timing sentences are worded is open (`docs/run_2026-12-18/FINAL_REPORT.md` §2, row 8a). No wording is proposed here.

## 3. Amendment (q)

**Where.** A new subsection in METH §10, after the end of §10.6 "Fusion stack" (last text line METH:268, blank lines :269–270) and before "### 10.7 Locked predictions as an audit trail" (METH:271), headed "### 10.6a Hierarchical Bayesian fusion (amendment (q); exploratory)". Numbering it 10.7 would renumber §10.7–§10.8 and change the cross-references to "§10.8" at METH:231, :233 and :275; that choice is not made here.

Single lines elsewhere in METH that describe what §10 contains and would no longer be complete (no wording proposed): METH:158 (§10 status note and source list: no `hier_fusion*.json`, HIER or HIER23); METH:315 (interval types: no posterior intervals); METH:319 (seeds: no 20261127); METH:321 (software: the NumPy sampler is not listed).

**Draft subsection.**

> **Why it was added.** [1] The stacked fusion of §10.6 is a single logistic regression. [2] A working paper outside this repository describes the fusion as a hierarchical Bayesian combination of the structured and notes models, and amendment (q), approved by the study lead on 2026-11-27, added such a model beside the stacked fusion. [3] The stacked fusion, its results and its locked GOLD_HOLDOUT predictions are unchanged, and it remains the version of record. [4] No hypothesis was recorded for the hierarchical model. [5] When the amendment was written, the stacked fusion's DEV and TEST results had been seen; the hierarchical model had been run only on simulated data, and no result for any of its strata had been computed on MIMIC. [6] `[TIMING — depends on D-04 / N-07 and on whether the 27 November history rewrite is disclosed]` The amendment was committed before the model was fitted on MIMIC.
>
> **Inputs and strata.** [7] The model takes the two Layer-0 predictions of the stacked fusion, structured `cat|FS-B|unweighted` and notes `tfidf|S|unweighted`, on the notes subsample; it is fitted on their DEV out-of-fold predictions and evaluated on TEST. [8] Each logit is standardised with its DEV mean and standard deviation. [9] Admissions fall into eight strata defined by three availability flags known at discharge: a linked discharge summary; liver imaging in the stay or in the 365 days before it; and AST, ALT and platelets all measured in the stay. [10] The strata follow the finding of H1b-i that what was measured carries much of the signal, so the weights on the two predictions may differ where the record differs. [11] Code status, race, insurance, language, sex and age are never inputs; they are equity strata (Aim 1c) and do not shape the weights.
>
> **Model.** [12] For admission *i* in stratum *g*, *y_i* ~ Bernoulli(sigmoid(α_g + β_s,g *z_s,i* + β_n,g *z_n,i*)). [13] Each stratum's intercept and two weights are drawn from Normal(μ, τ), component by component, with μ ~ Normal(0, 5) for the intercept and Normal(0, 2.5) for each weight, and τ ~ Gamma(2, rate 2), that is mode 0.5 and mean 1, a prior that keeps τ away from zero with only eight strata (Chung et al. 2013 `[reference not in docs/references/registry.yaml]`). [14] Two parameterizations of this one model, a marginal form in which μ is integrated out and drawn afterwards from its exact conditional, and a non-centred form, target the same posterior; the convergence policy below chooses between them, and the choice does not change what is estimated. [15] A stratum seen in TEST but not in DEV would draw its parameters from the population distribution.
>
> **Fitting and convergence.** [16] The sampler is Hamiltonian Monte Carlo written for this study in NumPy (`scripts/hier_bayes.py`); no probabilistic-programming library was installed. [17] Its tests check analytic gradients against finite differences, recovery of known parameters, the maximum-likelihood answer with one stratum, partial pooling of a small stratum, and the R̂ and effective-sample-size estimators on chains with known behaviour (`tests/test_hier_bayes.py`). [18] Settings: 4 chains of 1,000 draws, seed 20261127. [19] The convergence criteria, fixed in the amendment, were split R̂ ≤ 1.01 and effective sample size ≥ 400 for every sampled parameter and μ, with no divergent transition. [20] Up to four attempts were allowed, in a fixed order, stopping at the first that met every criterion: marginal form at target acceptance 0.9 with 1,000 warm-up iterations; non-centred, 0.9, 1,000; marginal, 0.99, 2,000; non-centred, 0.99, 2,000. [21] Had none met them, the fit would have been reported as not converged and TEST not touched. [22] For the primary fit, the first attempt had 1 divergent transition and the second had 7; the third met every criterion, with a maximum R̂ of 1.0039 and a minimum effective sample size of 1,295. [23] For S23 the first attempt met every criterion (maximum R̂ 1.0048, minimum effective sample size 655, no divergent transition).
>
> **Evaluation.** [24] TEST was scored once. [25] The comparator is the stacked fusion refit on the same DEV rows; its refit coefficients equal those of §10.6 (intercept 1.235, structured logit 0.519, notes logit 0.993). [26] The measures are AUROC, AUPRC, Brier score, log loss, and calibration intercept and slope, for all TEST admissions of the subsample and for code-negative admissions only; differences are hierarchical minus stacked, with paired subject-cluster bootstrap intervals (500 replicates); calibration in the large is reported by stratum. [27] Sensitivity S23 uses FS-A (`cat|FS-A|unweighted`) as the structured input, as S14 does for the stacked fusion. [28] The labels are the silver labels of §10.1, and the notes input shares a source with the label, so every result is a development diagnostic, not an accuracy estimate. [29] GOLD_HOLDOUT is not scored under this amendment; scoring it would need a further amendment, committed before any adjudication exists.
>
> **Results** (`docs/run_2026-11-27/results/hier_fusion.json`, rendered in `docs/aim1b_hier_fusion.md`). [30] On the 6,164 TEST admissions of the subsample (383 silver-positive), the hierarchical model gave AUROC 0.859, AUPRC 0.452, Brier score 0.0447, log loss 0.1676, calibration intercept −0.21 and slope 0.94; the refit stacked fusion gave 0.853, 0.435, 0.0455, 0.1704, −0.21 and 0.93. [31] Paired differences, hierarchical minus stacked: AUROC +0.0064 (95% interval +0.0022 to +0.0105), AUPRC +0.0177 (+0.0007 to +0.0339), Brier score −0.0008 (−0.0016 to +0.0000). [32] On the 6,057 code-negative TEST admissions (286 silver-positive): AUROC 0.854 against 0.847, AUPRC 0.369 against 0.353. [33] The population means of the stratum weights were 0.79 (95% interval 0.60 to 1.03) for the structured logit and 1.18 (0.95 to 1.43) for the notes logit, with spreads across strata (τ) of 0.21 and 0.25. [34] Calibration in the large by stratum is in the rendered page; rates are withheld for the four strata without a linked discharge summary, where a count of positives is suppressed. [35] Under S23 (`hier_fusion_S23.json`), the hierarchical model gave AUROC 0.866 and AUPRC 0.481 against 0.860 and 0.464 for the refit stacked fusion; paired differences were AUROC +0.0058 (−0.0012 to +0.0135), AUPRC +0.0166 (−0.0003 to +0.0334) and Brier score −0.0010 (−0.0020 to −0.0002).

**Sources, by sentence.**

| # | Source |
| --: | --- |
| 1 | PLAN:149; METH:252 |
| 2 | PLAN:149, :146 ("Approved by Kyle Sellers on 2026-11-27") |
| 3 | PLAN:149; README:68 ("the version of record") |
| 4 | PLAN:146 ("No hypothesis is recorded") |
| 5 | PLAN:146 |
| 6 | PLAN:146 ("Committed before the hierarchical model was fitted on MIMIC"). Flag: `docs/run_2026-12-18/phase2_registration.md:70–74` and `phase2_inventory.md:163–173` record that the amendment and its results reached the remote in the same push, that the order rests on local commit dates, and that the three commits of 27 November were rewritten before the push with dates kept. Open: registration (D-04 / N-07) and the disclosure of the rewrite (`docs/run_2026-12-18/FINAL_REPORT.md` §2, rows 4 and 7). |
| 7 | PLAN:150; HJ key `inputs` (HJ:4–8) |
| 8 | PLAN:150; HJ key `standardisation` |
| 9 | PLAN:151–154 |
| 10 | PLAN:156 |
| 11 | PLAN:157 |
| 12 | PLAN:158 |
| 13 | PLAN:158; HJ key `priors` (`mu_sd` [5.0, 2.5, 2.5]). Chung et al. 2013 is cited in PLAN:158 only; `grep -i chung` finds no entry in `docs/references/registry.yaml`, `verified_references.md` or `unresolved.md`. |
| 14 | PLAN:158 |
| 15 | PLAN:179 |
| 16 | PLAN:159 |
| 17 | PLAN:159–164 |
| 18 | PLAN:166; HJ key `seed` = 20261127 (HJ:3) |
| 19 | PLAN:167; HJ key `convergence.criteria` (HJ:34–37) |
| 20 | PLAN:167–171 |
| 21 | PLAN:173 |
| 22 | HJ `convergence.attempts[0].divergences` = 1 (HJ:46), `attempts[1].divergences` = 7 (HJ:54), `attempts[2].rhat_max` = 1.00388 and `attempts[2].ess_min` = 1294.7, `divergences` = 0 (HJ:60–62); HIER:11–17 |
| 23 | HJ23 `convergence.attempts[0].rhat_max` = 1.00479, `ess_min` = 654.78, `divergences` = 0 (HJ23:44–46); HIER23:11–15 |
| 24 | PLAN:174; HIER:34 ("scored once") |
| 25 | PLAN:175; HJ `test.stacked_refit.coefficients` (HJ:365–368) = 1.2355, 0.5190, 0.9930; METH:253 |
| 26 | PLAN:176–178 |
| 27 | PLAN:180, :40 |
| 28 | PLAN:181; HIER:5 |
| 29 | PLAN:183; README:74 |
| 30 | HJ `test.hierarchical.all` (HJ:323–331): n 6164, positives 383, auroc 0.8594, auprc 0.4525, brier 0.04474, log_loss 0.16761, cal_intercept −0.2092, cal_slope 0.9383; HJ `test.stacked_refit.all` (HJ:345–353): 0.8529, 0.4348, 0.04552, 0.17042, −0.2074, 0.9336; HIER:36–39 |
| 31 | HJ `test.paired_differences_hierarchical_minus_stacked` (HJ:371–393): auroc 0.00639 [0.00216, 0.01049]; auprc 0.01768 [0.00070, 0.03386]; brier −0.00077 [−0.00157, 0.00003]; HIER:41 |
| 32 | HJ `test.hierarchical.code_negative_only` (HJ:333–341): n 6057, positives 286, auroc 0.8538, auprc 0.3691; HJ `test.stacked_refit.code_negative_only` (HJ:355–363): auroc 0.8470, auprc 0.3534 |
| 33 | HJ `posterior.mu.w_structured` mean 0.792, q2.5 0.597, q97.5 1.031; `posterior.mu.w_notes` 1.183, 0.954, 1.435 (HJ:94–113); `posterior.tau.w_structured` mean 0.212, `posterior.tau.w_notes` mean 0.253 (HJ:114–133); HIER:31–32 |
| 34 | HJ `test.calibration_in_the_large_by_stratum` (HJ:394 onward); HIER:45–52 (the four "discharge summary no" rows show `<11` or *withheld* positives and no rates) |
| 35 | HJ23 `test.hierarchical.all` (HJ23:307–315): auroc 0.8663, auprc 0.4814; `test.stacked_refit.all` (HJ23:329–337): 0.8603, 0.4642; `test.paired_differences_hierarchical_minus_stacked` (HJ23:355–376): auroc 0.00575 [−0.00124, 0.01352], auprc 0.01663 [−0.00034, 0.03338], brier −0.00104 [−0.00200, −0.00020]; HIER23:36–39 |

## 4. Small counts

The only counts in the draft are 29,980; 2,252; 2,208; 6,164 and 383; 6,057 and 286; and the divergent-transition counts 1 and 7, which are counts of sampler events, not of patients, admissions, notes or charts, and are already public at HIER:13–14. None of the patient or admission counts is between 1 and 10. Sentence 34 states only that four strata are withheld; it gives no count of positives for them. The noisy-OR count above 0.99, withheld in DI, is not used, and no number in the draft allows it to be recovered.

## 5. Not settled here

- Whether METH:363's existing (p) sentence is kept beside the new paragraph or shortened.
- The subsection number for (q) (10.6a, or 10.7 with renumbering).
- Sentence 6 of (q) and the timing clause of (p) sentence 1 depend on how timing claims are worded under D-04 / N-07 (and, for (q), on the rewrite disclosure).
- Chung et al. 2013 has no registry entry; the sentence citing it cannot be verified by the reference verifier as things stand.
- The four single lines in METH listed above (158, 315, 319, 321) would need a clause each; no wording is proposed.
