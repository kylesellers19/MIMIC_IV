# Phase 5: decisions applied (run_2026-12-18c)

`docs/run_2026-12-18b/DECISIONS.yaml` was read at the start of the run and again at Phase 5 (SHA-256 `a9a1510b…`, both times). **Every one of its 36 `choice:` fields is empty. No decision was applied.**

`scripts/apply_decisions.py` was not run with `--allow-real`. There was nothing to stage.

**So nothing that waits on a filled choice was started:**
- no amendment was appended to `docs/analysis_plan_prespecified.md` (unchanged, `8b7e84cf…`);
- the `n_diagnoses` refit (`scripts/run1218_ndx_sensitivity.py`) was not run on DEV and TEST;
- the metric check was not redone against an amendment (t);
- D-01 was not applied;
- no S24 training code was written for amendment (r);
- no registration packet was prepared for submission;
- the rule-tag push is not authorised.

**Skipped (all 36, the order of the file):**

| id | decision | decided by | blocks adjudication |
| --- | --- | --- | --- |
| N-08 | What prospective reviewers are offered | kyle | yes |
| CRIT-D1-D8 | Adjudication criteria D1–D8, C2 and clinician sign-off | clinician | yes |
| N-06 | Chart criteria against the locked language-model prompt | kyle_with_clinician | yes |
| P6-06 | Which positive levels collapse to 'positive' (criteria D1) | clinician | yes |
| P6-04 | Alcohol question 6b option labels (criteria D6) | clinician | yes |
| P6-02 | Final label for double-reviewed charts that disagree (criteria D8) | kyle_with_clinician | yes |
| P6-05 | Precision at low prevalence in cell D | kyle | yes |
| N-03 | Sample admissions with no kept sentence | kyle | yes |
| registration | Registration (D-04 / N-07) | kyle | yes |
| D-01 | Keep or drop ICD-9 571.9 in the primary code set | kyle | no |
| rule_tag_push | Push the two local rule tags, or narrow the 'git-tagged' sentences | kyle | no |
| retag_v1_1_1 | Re-tag the rule file as v1.1.1 or not | kyle | no |
| rewrite_disclosure | Whether and where the 27 November history rewrite is disclosed | kyle | no |
| D-05 | What remains of the 'pre-registered' correction | kyle | no |
| timing_sentences | Timing sentences unsupported under every registration option | kyle | no |
| D-02 | Chunked Bio_ClinicalBERT instead of Clinical-Longformer | kyle | no |
| D-03 | License and timing of the public code release | kyle | no |
| D-06 | What the manuscript may claim from transformer vs TF-IDF | kyle | no |
| D-07 | How the notes arm is ultimately trained | kyle | no |
| P6-01 | 'Insufficient information' in the headline estimate | kyle | no |
| P6-03 | Weighting of the four-level kappa | kyle | no |
| N-02 | Prompt-version difference between dev/test and GOLD_HOLDOUT | kyle | no |
| N-04 | Note axis for Aim 1a | kyle | no |
| N-05 | The alternative section-closing rule | kyle | no |
| D-04 | Public registration versus the git audit trail | kyle | no |
| N-07 | Registration (updates D-04) | kyle | no |
| N-09 | Material the push gate flags (held-back files, public lines) | kyle | no |
| amendment_r_2 | Amendment (r), decision 2 — Clinical-Longformer (S25) | kyle | no |
| amendment_r_3 | Amendment (r), decision 3 — class imbalance | kyle | no |
| amendment_r_4 | Amendment (r), decision 4 — hypothesis | kyle | no |
| amendment_r_5 | Amendment (r), decision 5 — departures from Prompt 2 | kyle | no |
| amendment_s | Amendment (s) — phenotype-code-free n_diagnoses and a sensitivity refit | kyle | no |
| amendment_t | Amendment (t) — the Aim 1b metric list | kyle | no |
| suppression_cleanup | Already-public files with recoverable small counts (F-01, F-02 and the sweep) | kyle | no |
| references | R24–R27 | kyle | no |
| commit_this_run | Whether this run's working-tree changes are committed | kyle | no |
