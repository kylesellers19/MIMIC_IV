#!/usr/bin/env python3
"""run_2026-12-18 Phase 5 — write docs/run_2026-12-18/aim1a_results_draft.md.
Reads tracked results files only (aggregates); no data file is opened. Numbers that exist only in a
rendered document (docs/aim1a_crosstab.md, docs/sld_subclassification.md, docs/imaging_denominator.md)
are copied from that document and marked with its name."""
import json

R9 = "docs/run_2026-09-19/results/"
G = json.load(open(R9 + "integrity_gate.json"))["reproduced"]
CF = json.load(open(R9 + "cohort_flow.json"))
LE = json.load(open(R9 + "loose_ends_43_44.json"))
RA = json.load(open(R9 + "reviewer_assignment.json"))
PF = json.load(open(R9 + "packet_feasibility.json"))
FC = json.load(open(R9 + "aim1a_precision_forecast.json"))
P1 = json.load(open("docs/run_2026-12-18/results/phase1_domain_5719.json"))
DR = json.load(open("docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json"))
OUT = "docs/run_2026-12-18/aim1a_results_draft.md"

pop, b = P1["population"], P1["population"]["b"]
cur, drop = b["current"], b["no5719"]
pd_ = b["paired_difference_no5719_minus_current"]
S, AB = P1["sample"], P1["adjudicated_bounds"]
N = G["pop_admissions"]


def n(v):
    return f"{v:,}"


def ci(v):
    return f"{v[0]:.2f}–{v[1]:.2f}"


def both(keep, dropv):
    return f"⟦D-01 · keep {keep} · drop {dropv}⟧"


sc = FC["scenarios"]
cf = [s["closed_form_under_capture_pct"] for s in sc]
w0 = [s["bootstrap_ci"]["mean_width_pct"] for s in sc if s["D_positives_per_100"] == 0]
w1 = [s["bootstrap_ci"]["mean_width_pct"] for s in sc if s["D_positives_per_100"] >= 1]
c1 = [s["bootstrap_ci"]["coverage_closed_form_pct"] for s in sc if s["D_positives_per_100"] == 1]
c3 = [s["bootstrap_ci"]["coverage_closed_form_pct"] for s in sc if s["D_positives_per_100"] >= 3]
sh = [s["cell_D"]["shift_per_additional_D_positive_pct_points"] for s in sc]
av = PF["sample_overall"]["availability_pct"]
tc = LE["tierC_positive"]["b"]["tierC_counted_positive"]
do = LE["discharge_only"]["b"]

L = []
A = L.append
A("# Aim 1a — results section, draft (run_2026-12-18, Phase 5)")
A("")
A("Written by `docs/run_2026-12-18/scripts/phase5_render.py` from tracked results files. Nothing has been adjudicated, so this draft holds the computable-stage results and the design of the chart review, and marks every sentence that has to wait.")
A("")
A("**Conventions.**")
A("- `⟦D-01 · keep … · drop …⟧` gives both values of a number that depends on the open decision about ICD-9 571.9. \"Keep\" is the code set as pre-specified; \"drop\" is with 571.9 removed.")
A("- `⟦ADJ⟧` marks a sentence that cannot be written until adjudication exists. Its blanks are not to be filled from any computable-stage number.")
A("- The source of each paragraph's numbers is named in the line beneath it. Section 8 lists every number with its file and field.")
A("- Counts from 1 to 10 are written `<11`.")
A("")
A("## 1. Population")
A("")
A(f"MIMIC-IV v3.1 held {n(CF['all_admissions'])} hospital admissions of {n(CF['all_subjects'])} patients. After removing {n(CF['zero_dx_excluded'])} admissions with no diagnosis row, {n(CF['analysis_population'])} remained. "
  f"Requiring at least one linked discharge summary or radiology report removed {n(CF['note_restriction']['removed_total'])} more: {n(CF['note_restriction']['part_i_release_lineage_subject_absent_from_note_module'])} whose patient does not appear in the note module at all, "
  f"and {n(CF['note_restriction']['part_ii_encounter_level_subject_has_notes_elsewhere_not_this_admission'])} whose patient has notes for other admissions only. "
  f"The analysis population is {n(CF['locked_population'])} admissions of {n(CF['locked_subjects'])} patients.")
A("")
A("*Source: `docs/run_2026-09-19/results/cohort_flow.json`.*")
A("")
A(f"Of these, {both(n(P1['code_positive_current']), n(P1['code_positive_no5719']))} carried a diagnosis code from the phenotype's code set. "
  f"{P1['solely_5719_admissions']} admissions are code-positive through 571.9 alone.")
A("")
A("*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`.*")
A("")
A("## 2. Codes against notes")
A("")
A(f"Under the primary note definition, {n(G['note_pos_primary'])} admissions ({100 * G['note_pos_primary'] / N:.2f}%) had a note documenting hepatic steatosis by the frozen rule. "
  f"Of those, {both(n(cur['B']), n(drop['B']))} had no code: {both(str(cur['recovery_share_pct']) + '% (95% CI ' + ci(cur['recovery_ci95']) + ')', str(drop['recovery_share_pct']) + '% (' + ci(drop['recovery_ci95']) + ')')}. "
  f"In the other direction, of the code-positive admissions, {both(n(cur['A']), n(drop['A']))} also had a positive note: {both(str(cur['corroboration_share_pct']) + '% (' + ci(cur['corroboration_ci95']) + ')', str(drop['corroboration_share_pct']) + '% (' + ci(drop['corroboration_ci95']) + ')')}. "
  f"Removing 571.9 moves the first share by +{pd_['recovery_pp']:.2f} points ({ci(pd_['recovery_ci95'])}) and the second by +{pd_['corroboration_pp']:.2f} points ({ci(pd_['corroboration_ci95'])}).")
A("")
A("These are comparisons of two computable definitions. Neither share is an estimate of missed disease.")
A("")
A("| | code+/note+ | code−/note+ | code+/note− | code−/note− |")
A("| --- | --: | --: | --: | --: |")
A(f"| Primary definition (b), keep | {n(cur['A'])} | {n(cur['B'])} | {n(cur['C'])} | {n(cur['D'])} |")
A(f"| Primary definition (b), drop | {n(drop['A'])} | {n(drop['B'])} | {n(drop['C'])} | {n(drop['D'])} |")
A("")
A("*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json` (cells, shares, subject-cluster bootstrap intervals, 500 replicates); the current-definition cells equal `docs/run_2026-09-19/results/integrity_gate.json`.*")
A("")
A("**Other note definitions.** The share of note-positive admissions with no code was:")
A("")
A("| note definition | keep, % (95% CI) | drop, % |")
A("| --- | --: | --: |")
for d in "acd":
    c_ = pop[d]["current"]
    r_ = pop[d]["no5719_range_from_public_numbers"]["recovery_share_pct"]
    A(f"| {pop[d]['label']} | {c_['recovery_share_pct']:.2f} ({ci(c_['recovery_ci95'])}) | {r_[0]:.2f} to {r_[1]:.2f} (exact value withheld: it would disclose a count below 11) |")
A("")
A("*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`.*")
A("")
A("**Sensitivity of the share, primary definition, current code set.**")
A("")
A(f"- Hedged mentions counted positive: {tc['recovery_share_pct']}% ({n(tc['B'])} uncoded of {n(tc['A'] + tc['B'])}).")
A(f"- Population restricted to admissions with a discharge summary ({n(LE['discharge_only']['admissions'])} admissions): {do['recovery_share_pct']}% ({n(do['B'])} of {n(do['A'] + do['B'])}).")
A("- Admissions with liver-inclusive imaging (138,603): 83.7%. Steatosis excluding alcohol-related codes: 80.9%. Steatosis with at least one cardiometabolic criterion: 81.4%. Steatosis excluding all competing causes: 83.4%.")
A("")
A("*Sources: `docs/run_2026-09-19/results/loose_ends_43_44.json` for the first two; `docs/imaging_denominator.md` and `docs/sld_subclassification.md` for the third line. None of these has been recomputed with 571.9 removed (section 9).*")
A("")
A("**At patient level** (a patient is positive on an axis if any admission is), definition (b), current code set: 3,292 code+/note+, 11,709 code−/note+, 383 code+/note−, 145,735 code−/note−, of 161,119 patients.")
A("")
A("*Source: `docs/aim1a_crosstab.md`, Step 1. Not recomputed with 571.9 removed (section 9).*")
A("")
A("## 3. The uncoded note-positive admissions, described")
A("")
A("Compared with admissions that were both coded and note-positive, the uncoded note-positive admissions were similar in age (median 58 against 59 years; standardized difference −0.009) and sex (53.0% against 50.4% male; +0.052). "
  "They carried fewer diagnoses (median 12 against 15; −0.334) and differed in admission type (+0.268) and recorded race (+0.214). No test of significance was made.")
A("")
A("The admissions that were coded but note-negative (713) all had a linked note: 86.1% a discharge summary and 78.5% a radiology report. The phenotype code was never the principal diagnosis; its median position was 8 (interquartile range 4 to 13).")
A("")
A("*Source: `docs/aim1a_crosstab.md`, Step 2. Current code set only. With 571.9 removed, 12 admissions leave the coded comparison group and 28 leave the coded note-negative group; the descriptive figures were not recomputed (section 9).*")
A("")
A("## 4. The chart-review sample")
A("")
al, wt = G["alloc"], G["weights"]
A(f"Four hundred admissions were drawn at random within the four cells of the primary definition: {al['A']} code+/note+, {al['B']} code−/note+, {al['C']} code+/note− and {al['D']} code−/note−. "
  f"Each chart stands for {wt['A']}, {wt['B']}, {wt['C']} and {n(wt['D'])} admissions respectively. "
  f"{RA['double_review_total']} charts are assigned to both of {RA['n_reviewers']} reviewers and {RA['single_review_total']} to one, {RA['adjudications_total']} adjudications in all.")
A("")
A("*Source: `docs/run_2026-09-19/results/integrity_gate.json`, `reviewer_assignment.json`.*")
A("")
mv = S["sampled_charts_changing_cell_if_dropped"]
A(f"**D-01 and the sample.** The cells above are the cells under the current code set. With 571.9 removed, {mv['A_to_B']} sampled charts move from code+/note+ to code−/note+ and {mv['C_to_D']} move from code+/note− to code−/note−. "
  "No chart's weight changes under either option: each keeps the weight of the cell it was drawn from.")
A("")
A("*Source: `docs/run_2026-12-18/results/phase1_domain_5719.json`; `docs/sensitivity_5719_v2.md`.*")
A("")
A(f"**What a reviewer will have.** A discharge summary is available for {av['discharge_summary']}% of the 400 charts, any radiology report for {av['any_radiology']}%, a liver-inclusive imaging report for {av['any_liver_inclusive_radiology']}%, "
  f"in-admission laboratory values for {av['any_lab_row_inadm']}% and medication orders for {av['any_prescription']}%. "
  f"A dry run on 18 December 2026 produced all {DR['files_generated']} packets (400 sample, 20 practice) with no error.")
A("")
A("*Source: `docs/run_2026-09-19/results/packet_feasibility.json` (`sample_overall`); `docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json`.*")
A("")
A("## 5. What the sample can resolve (design stage; simulated, no patient data)")
A("")
A(f"Across the {len(sc)} design scenarios the true under-capture would lie between {min(cf):.2f}% and {max(cf):.2f}%. "
  f"If the true rate of positives in the code−/note− cell is zero, the 95% interval averages {min(w0):.2f} to {max(w0):.2f} points wide. "
  f"At one to five per 100 it averages {min(w1):.2f} to {max(w1):.2f} points, because each chart in that cell stands for {n(FC['admissions_per_D_chart'])} admissions: one more positive there moves the estimate by {min(sh):.2f} to {max(sh):.2f} points. "
  f"At one true positive per 100 in that cell the bootstrap interval covered the truth in only {min(c1):.1f}% to {max(c1):.1f}% of simulations; at three or more, {min(c3):.1f}% to {max(c3):.1f}%.")
A("")
A("*Source: `docs/run_2026-09-19/results/aim1a_precision_forecast.json` (`scenarios`). These figures assume the current cells. They were not rerun for the 571.9-removed definition.*")
A("")
A("## 6. Adjudicated results — sentences that cannot be written yet")
A("")
A("Every sentence in this section is `⟦ADJ⟧`. The D-01 column says whether the number will also need both values once it exists.")
A("")
A("| # | sentence | depends on D-01? |")
A("| --- | --- | --- |")
rows = [
    ("Of the 400 sampled charts, […] were adjudicated; […] were resolved after disagreement and […] remained unresolved.", "No"),
    ("Reviewers judged steatosis definite or probable in […] of 80, […] of 150, […] of 70 and […] of 100 charts in the four cells.", "Yes, the cell a chart is reported in. The counts per chart do not change"),
    ("**Headline.** Among admissions adjudicated as having documented steatosis, the population-weighted share with no diagnosis code was […]% (95% CI […] to […]).",
     f"Yes. Drop is higher than keep by at most {AB['sample_realised_max_shift_pp_if_all_reclassified_charts_positive'][0]:.2f} to {AB['sample_realised_max_shift_pp_if_all_reclassified_charts_positive'][1]:.2f} points with this sample"),
    ("The note rule's positive predictive value was […]% ([…] to […]).", "No. It does not involve the code axis"),
    ("The note rule's sensitivity was […]% ([…] to […]).", "No, for the same reason"),
    ("The diagnosis codes' positive predictive value was […]% ([…] to […]).", "Yes"),
    ("[…] code−/note− charts were adjudicated positive; the cell's prevalence is at most […]% with 95% confidence.", "Yes, slightly: with drop the reporting cell also holds the reclassified charts, at their own weight"),
    ("Results with \"insufficient information\" excluded and counted negative were […]% and […]%.", "Yes, as the headline"),
    ("Agreement between reviewers on the 100 double-reviewed charts: kappa […] (binary), […] (four levels, weighted).", "No"),
    ("Reviewers spent a median of […] minutes per chart.", "No"),
    ("By subgroup, the adjudicated share with no code was […] (each stratum with at least 11 adjudicated charts).", "Yes, as the headline"),
    ("Under the steatotic liver disease subclassification, […] of adjudicated-positive charts met […].", "No"),
]
for i, (s_, d_) in enumerate(rows, 1):
    A(f"| {i} | ⟦ADJ⟧ {s_} | {d_} |")
A("")
A("Also waiting, and not on adjudication alone:")
A("")
A("- Which handling of \"insufficient information\" is primary (P6-01), which kappa weighting is reported (P6-03), and how disagreements are resolved (D8, P6-02). Sentences 3, 8 and 9 take their final form from these.")
A("- Whether \"possible\" counts as positive in a secondary analysis (D1).")
A("- The estimator as written takes one weight per cell. The drop version of sentences 2, 3, 6, 7, 8 and 11 needs it to take a weight per chart (`docs/sensitivity_5719_v2.md`, section 6).")
A("")
A("## 7. Sentences in the computable stage that carry a caveat")
A("")
A("- Any sentence built on the recovery share must keep the statement that it compares two computable definitions (section 2). The results skeleton makes this mandatory caption text.")
A("- The interval on a census share is a subject-cluster bootstrap interval. It expresses variation between patients, not sampling error.")
A("- The withheld drop values for definitions (a), (c) and (d) can be given only as ranges.")
A("")
A("## 8. Where each number comes from")
A("")
A("| number | file | field |")
A("| --- | --- | --- |")
T = [
    ("546,028; 223,452; 531; 545,497; 171,505; 100,029; 71,476; 373,992; 161,119", "`docs/run_2026-09-19/results/cohort_flow.json`", "`all_admissions`, `all_subjects`, `zero_dx_excluded`, `analysis_population`, `note_restriction.*`, `locked_population`, `locked_subjects`"),
    ("5,740; 5,700; 40", "`docs/run_2026-12-18/results/phase1_domain_5719.json`", "`code_positive_current`, `code_positive_no5719`, `solely_5719_admissions`"),
    ("27,826", "`docs/run_2026-09-19/results/integrity_gate.json`", "`reproduced.note_pos_primary`"),
    ("cells, shares and intervals for (b), keep and drop; paired differences", "`docs/run_2026-12-18/results/phase1_domain_5719.json`", "`population.b.current`, `.no5719`, `.paired_difference_no5719_minus_current`"),
    ("shares and ranges for (a), (c), (d)", "same", "`population.<d>.current`, `.no5719_range_from_public_numbers`"),
    ("82.23%; 23,353", "`docs/run_2026-09-19/results/loose_ends_43_44.json`", "`tierC_positive.b.tierC_counted_positive`"),
    ("81.06%; 21,134; 331,604", "same", "`discharge_only.b`, `discharge_only.admissions`"),
    ("83.7%; 138,603", "`docs/imaging_denominator.md`", "document"),
    ("80.9%; 81.4%; 83.4%", "`docs/sld_subclassification.md`", "document"),
    ("patient-level cells; section 3 figures", "`docs/aim1a_crosstab.md`", "Steps 1 and 2"),
    ("80 / 150 / 70 / 100 and the four weights", "`docs/run_2026-09-19/results/integrity_gate.json`", "`reproduced.alloc`, `.weights`"),
    ("100; 300; 500; 2", "`docs/run_2026-09-19/results/reviewer_assignment.json`", "`double_review_total`, `single_review_total`, `adjudications_total`, `n_reviewers`"),
    ("charts changing cell", "`docs/run_2026-12-18/results/phase1_domain_5719.json`", "`sample.sampled_charts_changing_cell_if_dropped`"),
    ("availability percentages", "`docs/run_2026-09-19/results/packet_feasibility.json`", "`sample_overall.availability_pct`"),
    ("420 packets", "`docs/run_2026-12-18/results/packet_dryrun_2026-12-18.json`", "`files_generated`"),
    ("section 5 figures", "`docs/run_2026-09-19/results/aim1a_precision_forecast.json`", "`scenarios[*]`, `admissions_per_D_chart`"),
    ("bound on the D-01 shift in the headline", "`docs/run_2026-12-18/results/phase1_domain_5719.json`", "`adjudicated_bounds.sample_realised_max_shift_pp_if_all_reclassified_charts_positive`"),
]
for a_, b_, c_ in T:
    A(f"| {a_} | {b_} | {c_} |")
A("")
A("## 9. Numbers that depend on D-01 and exist under the current code set only")
A("")
A("The prompt asks for both values wherever a number depends on D-01. For the numbers below no 571.9-removed value has been computed anywhere, and this run computed only what Phase 1 names. They are given above under the current code set and marked.")
A("")
A("- Code-positive admissions before the note restriction (9,143) and the differential fall it shows (`cohort_flow.json`; Table 1 of the results skeleton).")
A("- The patient-level cross-tabulation (section 2).")
A("- The sensitivity variants of the share other than the 571.9 one (section 2).")
A("- The descriptive comparison of cells and the description of the coded note-negative cell (section 3).")
A("- The design-stage precision figures (section 5).")
A("- Code-positive counts by partition (GOLD_HOLDOUT, TEST, DEV) in the results skeleton's Table 1b.")
A("")
A("The Aim 1c stratum shares already exist both ways (`docs/aim1c_level1.md`, S12) and are outside this section.")
A("")
open(OUT, "w").write("\n".join(L))
print("wrote", OUT, len(L), "lines")
