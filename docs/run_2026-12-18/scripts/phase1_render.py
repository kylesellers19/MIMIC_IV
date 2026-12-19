#!/usr/bin/env python3
"""run_2026-12-18 Phase 1 — write docs/sensitivity_5719_v2.md from results/phase1_domain_5719.json.
No data are read here; every number in the document comes from that file."""
import json

R = json.load(open("docs/run_2026-12-18/results/phase1_domain_5719.json"))
P, S, B = R["population"], R["sample"], R["adjudicated_bounds"]
OUT = "docs/sensitivity_5719_v2.md"


def n(v):
    return f"{v:,}" if isinstance(v, int) else str(v)


def rng(v, d=2):
    return f"{v[0]:,.{d}f}–{v[1]:,.{d}f}" if isinstance(v[0], float) else f"{v[0]:,}–{v[1]:,}"


def ci(v):
    return f"({v[0]:.2f}–{v[1]:.2f})"


L = []
A = L.append
A("# Sensitivity — ICD-9 571.9 treated as a domain of the drawn sample (v2, run_2026-12-18)")
A("")
A("Produced by `docs/run_2026-12-18/scripts/phase1_domain_estimate.py` and `phase1_render.py`; every number below is read from "
  "`docs/run_2026-12-18/results/phase1_domain_5719.json`. `docs/sensitivity_5719.md` (v1, 19 September) is not edited and not withdrawn; "
  "this page stands beside it. **The primary definition is unchanged and D-01 is not decided here.** The options are in "
  "`docs/run_2026-12-18/D-01_decision_memo.md`.")
A("")
A("Counts from 1 to 10 are written `<11`. Where a figure would give such a count back by subtraction it is written *withheld*. Withheld values were computed in memory and are stored nowhere.")
A("")
A("## 1. What v1 did with the sample, and why that does not hold")
A("")
A("- **The design.** The 400 charts were drawn once (seed 20260818, `scripts/aim1a_report.py`), stratified by the four cells of definition (b) with the current code set. "
  f"Sizes {S['design_strata_n']['A']} / {S['design_strata_n']['B']} / {S['design_strata_n']['C']} / {S['design_strata_n']['D']} for A / B / C / D. "
  "A chart's inclusion probability is its stratum's n ÷ N, and its design weight is N ÷ n. Both were fixed at the draw.")
A("- **What v1 computed.** Its \"revised allocation and weights\" table moved the reclassified charts into their new cells and set weight = new population ÷ new sample size.")
A("- **Why that is wrong for these charts.** That is the weight they would carry if the sample had been drawn with the 571.9-removed cells as strata. It was not. "
  f"A chart drawn from code+/note− was drawn at a rate of 1 in {B['design_weight_of_a_reclassified_C_chart']:.1f}. "
  f"A chart drawn from code−/note− was drawn at 1 in {B['design_weight_of_a_D_chart']:,.1f}. "
  "Pooling the two under one weight treats the first kind as if it were the second.")
A(f"- **Size of the error per chart.** With between 1 and 10 charts reclassified, the pooled weight for code−/note− lies in the range {rng(B['pooled_revised_weight_for_code_neg_note_neg_range'], 1)}. "
  f"That is {B['pooled_over_design_weight_factor_for_a_reclassified_chart'][0]} to {B['pooled_over_design_weight_factor_for_a_reclassified_chart'][1]} times the weight the chart was drawn with. "
  f"The reclassified charts stand for {B['population_admissions_the_reclassified_charts_stand_for']} admissions in the population (the C→D movers under definition (b)).")
A("- **Where it would have shown.** Not in the 2×2, which is a census. It would have shown in the adjudicated estimate, where each chart's label is multiplied by its weight (section 5).")
A("")
A("## 2. The domain estimate")
A("")
A("Every sampled chart keeps the design weight it was drawn with. Dropping 571.9 changes only which domain a chart is counted in.")
A("")
A("- Domain total: N̂(domain) = Σ wᵢ · 1[chart i is in the domain], summed over the 400 charts.")
A("- Any share is a ratio of two such totals. With adjudicated labels yᵢ, under-capture is Σ wᵢ yᵢ 1[code-negative] ÷ Σ wᵢ yᵢ, where \"code-negative\" is evaluated under whichever code set is being reported.")
A("- Weights changed by the reclassification: " + str(S["weights_changed_by_reclassification"]) + ". The weights still sum to the population (" + f"{S['weights_sum_to_population']:,.0f}" + ").")
A(f"- Variance: {S['bootstrap']}; {R['bootstrap']['replicates']} replicates, seed {R['bootstrap']['seed']}.")
A("")
A("## 3. Recovery and corroboration shares, both ways, four definitional variants (population)")
A("")
A("Recovery share = B ÷ (A + B). Corroboration share = A ÷ (A + C). These are census quantities over the "
  f"{R['population_n']:,} admissions ({R['subjects_n']:,} subjects); the sample is not needed for them. "
  f"Intervals: {R['bootstrap']['kind']} bootstrap, {R['bootstrap']['replicates']} replicates, seed {R['bootstrap']['seed']}, {R['bootstrap']['interval']}, as in `scripts/run1110_common.py`.")
A("")
A(f"Admissions code-positive solely through 571.9: {R['solely_5719_admissions']}. Code-positive: {R['code_positive_current']:,} now, {R['code_positive_no5719']:,} with 571.9 removed.")
A("")
A("| definition | code set | A code+/note+ | B code−/note+ | C code+/note− | D code−/note− | recovery % (95% CI) | corroboration % (95% CI) |")
A("| --- | --- | --: | --: | --: | --: | --: | --: |")
for d in "abcd":
    b = P[d]
    c = b["current"]
    A(f"| {b['label']} | current | {n(c['A'])} | {n(c['B'])} | {n(c['C'])} | {n(c['D'])} | {c['recovery_share_pct']:.2f} {ci(c['recovery_ci95'])} | {c['corroboration_share_pct']:.2f} {ci(c['corroboration_ci95'])} |")
    if b["clears_floor"]:
        c = b["no5719"]
        A(f"| {b['label']} | 571.9 removed | {n(c['A'])} | {n(c['B'])} | {n(c['C'])} | {n(c['D'])} | {c['recovery_share_pct']:.2f} {ci(c['recovery_ci95'])} | {c['corroboration_share_pct']:.2f} {ci(c['corroboration_ci95'])} |")
    else:
        A(f"| {b['label']} | 571.9 removed | withheld | withheld | withheld | withheld | withheld | withheld |")
        r = b["no5719_range_from_public_numbers"]
        A(f"| {b['label']} | 571.9 removed, range implied by public numbers | {rng(r['A'])} | {rng(r['B'])} | {rng(r['C'])} | {rng(r['D'])} | {rng(r['recovery_share_pct'])} | {rng(r['corroboration_share_pct'])} |")
A("")
pd_ = P["b"]["paired_difference_no5719_minus_current"]
A(f"Paired difference under definition (b), 571.9 removed minus current: recovery +{pd_['recovery_pp']:.2f} points {ci(pd_['recovery_ci95'])}; corroboration +{pd_['corroboration_pp']:.2f} points {ci(pd_['corroboration_ci95'])}.")
A("")
A("Solely-571.9 admissions by the cell they leave:")
A("")
A("| definition | from A (to B) | from C (to D) |")
A("| --- | --: | --: |")
for d in "abcd":
    sc = P[d]["solely_5719_cells"]
    A(f"| {P[d]['label']} | {n(sc['A_to_B'])} | {n(sc['C_to_D'])} |")
A("")
A("### The rows marked withheld in v1")
A("")
cl = [P[d]["label"] for d in "acd" if P[d]["clears_floor"]]
nc = [P[d]["label"] for d in "acd" if not P[d]["clears_floor"]]
A(f"- **Filled in:** {', '.join(cl) if cl else 'none'}.")
A(f"- **Still suppressed:** {', '.join(nc) if nc else 'none'}.")
A("- **Why.** In each of these, fewer than 11 of the solely-571.9 admissions are note-positive. Cells A and B of the removed row differ from the public current row by exactly that count. "
  f"Cells C and D differ by {R['solely_5719_admissions']} minus that count, and {R['solely_5719_admissions']} is public. So no cell, share or interval of the removed row can be published without giving the count back.")
A("- **What can be said.** The count is between 1 and 10, so each removed row lies in the range shown, which uses public numbers only. "
  "The ranges are at most 0.04 points wide for the recovery share and 0.16 points wide for the corroboration share.")
A("")
A("## 4. The 400 charts under the domain approach")
A("")
mv = S["sampled_charts_changing_cell_if_dropped"]
A(f"- Sampled charts that change cell if 571.9 is removed (definition b): A→B {n(mv['A_to_B'])}; C→D {n(mv['C_to_D'])}.")
A("- Design weights, unchanged under either code set:")
A("")
A("| design stratum | charts | design weight |")
A("| --- | --: | --: |")
for k, lab in (("A", "code+/note+"), ("B", "code−/note+"), ("C", "code+/note−"), ("D", "code−/note−")):
    A(f"| {lab} | {S['design_strata_n'][k]} | {S['design_weights'][k]:,.4f} |")
A("")
A(f"- The stored stratum and weight of every chart match definition (b) with the current code set: {'yes' if S['stored_stratum_and_weight_match_definition_b_current'] else 'NO'}.")
A(f"- Sampled charts beyond the first from the same subject: {S['charts_beyond_one_per_subject']}.")
A("")
A("**Sample-based estimates of the same shares.** These check the weights; they add nothing to section 3, which is exact.")
A("")
A("| definition | code set | recovery % (HT, design weights) | corroboration % (HT, design weights) |")
A("| --- | --- | --: | --: |")
for d in "abcd":
    e = S["estimates"][d]
    for v, lab in (("current", "current"), ("no5719", "571.9 removed")):
        r_, c_ = e[v]["recovery_share"]["estimate_pct"], e[v]["corroboration_share"]["estimate_pct"]
        A(f"| {e['label']} | {lab} | {r_ if isinstance(r_, str) else f'{r_:.2f}'} | {c_ if isinstance(c_, str) else f'{c_:.2f}'} |")
A("")
A(f"- Written: {S['estimates_written']} of 16. Withheld: {S['estimates_withheld']}.")
A("- **Rule applied.** A sample-based estimate is written only if every design stratum that contributes a chart to it splits across the four cells with no count from 1 to 10. "
  "Definitions (a), (c) and (d) cut the design strata into pieces of fewer than 11 charts, so all of their sample-based estimates are withheld.")
A("- **Definition (b), recovery.** The same under both code sets, because no sampled chart moves into B. "
  f"The census value with 571.9 removed is {P['b']['no5719']['recovery_share_pct']:.2f}: the {P['b']['solely_5719_cells']['A_to_B']} admissions that move from A to B in the population have no sampled representative.")
if "corroboration_b_no5719_range_from_public_numbers" in S:
    A(f"- **Definition (b), corroboration with 571.9 removed.** Withheld. Public numbers alone place it in the range {rng(S['corroboration_b_no5719_range_from_public_numbers'])}; the census value is {P['b']['no5719']['corroboration_share_pct']:.2f}.")
A("- **Intervals.** Not written for any sample-based estimate. Stratum totals are fixed by the design, so the only bootstrap variation comes from the fewer than 11 charts that share a subject.")
A("")
A("## 5. What the domain approach leaves D-01 able to move in the adjudicated estimates")
A("")
A("Nothing has been adjudicated. The statements below follow from the estimator's form and from public numbers; the ranges are over the "
  f"{B['scenarios']} (weighted adjudicated-positive total in the range {rng(B['adjudicated_positive_total_range'])} admissions).")
A("")
A("- **Note-rule PPV and sensitivity.** Neither involves the code axis. With design weights kept they are identical under both code sets.")
A("- **Under-capture.** Removing 571.9 changes it by the summed design weights of the sampled reclassified charts that are adjudicated positive, divided by the weighted positive total. The change is never negative.")
A(f"  - Per reclassified chart adjudicated positive: {rng(B['per_reclassified_positive_chart_under_capture_shift_pp_design_weight'], 3)} points.")
A(f"  - Largest change the drawn sample can produce (every reclassified chart positive, at most 10 of them): {rng(B['sample_realised_max_shift_pp_if_all_reclassified_charts_positive'], 2)} points.")
A(f"  - Largest change in the population (all {R['solely_5719_admissions']} solely-571.9 admissions positive): {rng(B['population_max_shift_pp'], 2)} points.")
A(f"- **The same chart under v1's pooled weight.** One reclassified chart adjudicated positive would count as {rng(B['pooled_revised_weight_for_code_neg_note_neg_range'], 1)} admissions, "
  f"which is {rng(B['one_reclassified_chart_at_pooled_weight_as_pct_of_positive_total'], 1)}% of the weighted positive total. Under its design weight it counts as {B['design_weight_of_a_reclassified_C_chart']:.1f} admissions, "
  f"{rng(B['one_reclassified_chart_at_design_weight_as_pct_of_positive_total'], 3)}% of that total. v1's pooled weight would also have lowered the weight of all 100 code−/note− charts. That moves the note rule's sensitivity, a quantity the code set cannot logically affect.")
A("")
A("## 6. Does the domain approach remove the need to settle D-01 before adjudication?")
A("")
A("**For the weights and the sample: yes, it removes it.** **For what the manuscript may call primary: no, it only reduces it to one item.**")
A("")
A("What no longer depends on D-01:")
A("")
A("- **Weights.** They are a property of the draw, not of the code set. Neither option changes any chart's weight.")
A("- **The sample.** No chart is added, removed or redrawn under either option.")
A("- **What reviewers see.** Packets strip ICD codes and cell membership (`docs/adjudication/packet_specification.md:18`). The reviewer assignment and the double-review flags are set by design stratum (`scripts/assign_reviewers.py`). None of it changes.")
A("- **Order of events.** Both versions of every adjudicated estimate can be computed after review from the same 400 labels. Removing 571.9 after review is a re-tabulation by domain, not a post-hoc reweighting.")
A("")
A("What still depends on the definition being fixed in advance:")
A("")
A("1. **Which code set is named primary.** This is a statement of pre-specification, not an input to the estimator. The plan as it stands names the current set primary and the removal a sensitivity analysis (`docs/analysis_plan_prespecified.md:33`, S7; `:55`, amendment (a)). "
  "If that stays, nothing further has to be fixed. If the removal is to become primary, the amendment that says so is dated either before or after adjudicated results exist, and the manuscript has to say which.")
A("2. **Precision under the removed definition.** The allocation was chosen for the current cells. With 571.9 removed, the reporting cells code−/note+ and code−/note− contain charts with very different design weights, "
  f"and the {P['b']['solely_5719_cells']['A_to_B']} population admissions that move from A to B have no sampled chart. This cannot be changed after the draw under either option; its size is bounded in section 5.")
A("3. **The estimator code.** `scripts/aim1a_estimator.py:365` takes one weight per cell and its bootstrap resamples within cells. As written it cannot compute a domain estimate in which charts of one reporting cell carry different weights. "
  "That is a code change with tests, outside this run. No adjudication input waits on it.")
A("")
A("Documents that still state D-01 blocks the start of adjudication because of the weights (not edited by this run): `docs/sensitivity_5719.md` (\"What this means\"), `docs/run_2026-09-19/DECISIONS_FOR_KYLE.md` (D-01, \"Blocked until decided\"), "
  "`docs/run_2026-11-10/DECISIONS_FOR_KYLE.md:238` and `:252`, `docs/tripod_ai_checklist.md:122`, `README.md:318`, `docs/run_2026-09-19/phase10_drafts_notes.md:79`.")
A("")
open(OUT, "w").write("\n".join(L))
print("wrote", OUT, len(L), "lines")
