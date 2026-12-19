#!/usr/bin/env python3
"""run_2026-12-18b Phase 2 — write docs/run_2026-12-18b/aim1a_results_draft.md: yesterday's draft with every
D-01-dependent number given both ways (from docs/run_2026-12-18b/results/phase2_d01_both_ways.json).
Adapted from docs/run_2026-12-18/scripts/phase5_render.py.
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
P2 = json.load(open("docs/run_2026-12-18b/results/phase2_d01_both_ways.json"))
OUT = "docs/run_2026-12-18b/aim1a_results_draft.md"
W = "withheld"


def bv(keep, dropv, rng=None, fmt=str):
    """both(), with a withheld drop value replaced by its public range."""
    if dropv == W or dropv is None:
        return both(fmt(keep), (f"{fmt(rng[0])} to {fmt(rng[1])} (exact value withheld: it would disclose a count below 11)" if rng else "withheld (it would disclose a count below 11)"))
    return both(fmt(keep), fmt(dropv))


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
A("# Aim 1a — results section, draft (run_2026-12-18b, Phase 2: every D-01 number both ways)")
A("")
A("Written by `docs/run_2026-12-18b/scripts/phase2_render.py` from tracked results files and this run's `results/phase2_d01_both_ways.json`. It replaces yesterday's draft, which left six groups of numbers under the current code set only. Nothing has been adjudicated, so this draft holds the computable-stage results and the design of the chart review, and marks every sentence that has to wait.")
A("")
A("**Conventions.**")
A("- `⟦D-01 · keep … · drop …⟧` gives both values of a number that depends on the open decision about ICD-9 571.9. \"Keep\" is the code set as pre-specified; \"drop\" is with 571.9 removed.")
A("- `⟦ADJ⟧` marks a sentence that cannot be written until adjudication exists. Its blanks are not to be filled from any computable-stage number.")
A("- The source of each paragraph's numbers is named in the line beneath it. Section 8 lists every number with its file and field.")
A("- Counts from 1 to 10 are written `<11`. Suppression is applied to keep and drop **jointly**: a drop value that would differ from its keep value by a count of 1–10 (in any group it is built from, or by subtraction from another published table) is withheld, and the range that public numbers alone allow is given instead.")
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
G1 = P2["G1"]
A(f"Before the note restriction, {bv(n(G1['keep']['code_positive_pre_note_restriction']), G1['drop']['code_positive_pre_note_restriction'], [n(x) for x in G1['drop']['code_positive_pre_note_restriction_range_from_public_numbers']] if G1['drop']['code_positive_pre_note_restriction_range_from_public_numbers'] else None)} admissions were code-positive. "
  f"The note restriction removed {bv(str(G1['keep']['fall_code_positive_pct']) + '%', G1['drop']['fall_code_positive_pct'], [str(x) + '%' for x in G1['drop']['fall_code_positive_pct_range_from_public_numbers']] if G1['drop']['fall_code_positive_pct_range_from_public_numbers'] else None)} of code-positive admissions against {G1['keep']['fall_overall_pct']}% of all admissions. "
  f"In the population restricted to admissions with a discharge summary, {bv(n(G1['keep']['discharge_only_code_positive']), n(G1['drop']['discharge_only_code_positive']) if G1['drop']['discharge_only_code_positive'] != W else W)} were code-positive.")
A("")
A("*Source: `docs/run_2026-12-18b/results/phase2_d01_both_ways.json` (`G1`); keep values equal `docs/run_2026-09-19/results/cohort_flow.json`. Of the admissions code-positive through 571.9 alone, a count below 11 was removed by the note restriction; that is why the drop count before the restriction is given as a range.*")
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
A("**Sensitivity of the share, primary definition.**")
A("")
G3 = P2["G3"]


def g3line(key, label, n_text=""):
    g = G3[key]
    k, d = g["keep"], g["drop"]
    r = g.get("drop_range_from_public_numbers")
    rr = [f"{x:.2f}%" for x in r["recovery_share_pct"]] if isinstance(r, dict) else None
    return f"- {label}{n_text}: {bv(f'{k['recovery_share_pct']:.2f}%', (f'{d['recovery_share_pct']:.2f}%' if d['recovery_share_pct'] != W else W), rr)} ({n(k['B'])} uncoded of {n(k['A'] + k['B'])} under keep)."


A(g3line("tierC_counted_positive_b", "Hedged mentions counted positive"))
A(g3line("discharge_only_b", "Population restricted to admissions with a discharge summary", f" ({n(LE['discharge_only']['admissions'])} admissions)"))
A(g3line("liver_imaging_b", "Admissions with liver-inclusive imaging", f" ({n(G3['liver_imaging_b']['admissions'])})"))
A(g3line("excluding_alcohol_codes", "Steatosis excluding alcohol-related codes"))
A(g3line("at_least_one_cardiometabolic_criterion", "Steatosis with at least one cardiometabolic criterion"))
A(g3line("excluding_all_competing_causes", "Steatosis excluding all competing causes"))
A("")
A("*Source: `docs/run_2026-12-18b/results/phase2_d01_both_ways.json` (`G3`). Every keep value was recomputed and equals the published one (`loose_ends_43_44.json`, `docs/imaging_denominator.md`, `docs/sld_subclassification.md`). Hedged-positive and cardiometabolic drop values are withheld although their own mover counts clear 11: each differs from the primary table's movers (12 and 28) by a count below 11.*")
A("")
G2 = P2["G2"]
k2 = G2["keep"]
r2 = G2["drop_range_from_public_numbers"]
A(f"**At patient level** (a patient is positive on an axis if any admission is), definition (b): {n(k2['A'])} code+/note+, {n(k2['B'])} code−/note+, {n(k2['C'])} code+/note−, {n(k2['D'])} code−/note− of {n(G2['subjects'])} patients under keep. "
  f"The patient-level share with no code is {bv(f'{k2['recovery_share_pct']:.2f}%', W, [f'{x:.2f}%' for x in r2['recovery_share_pct']])}; the code-positive patients with a positive note {bv(f'{k2['corroboration_share_pct']:.2f}%', W, [f'{x:.2f}%' for x in r2['corroboration_share_pct']])}.")
A("")
A("*Source: `G2` of the same file. The drop table is withheld: fewer than 11 patients move from code+/note+ to code−/note+.*")
A("")
A("## 3. The uncoded note-positive admissions, described")
A("")
G4 = P2["G4"]


def posn(cn, side):
    v = cn["phenotype_code_position_median_iqr"][side]
    return f"{v[0]:.0f} (IQR {v[1]:.0f} to {v[2]:.0f})"


def kd(x, key="smd", f="{:+.3f}"):
    return both(f.format(x["keep"][key]), f.format(x["drop"][key]))


A(f"Compared with admissions that were both coded and note-positive, the uncoded note-positive admissions were similar in age (median 58 against 59 years under both code sets; standardized difference {kd(G4['age'])}) "
  f"and sex (53.0% against 50.4% male under keep; +0.052; the drop percentages are withheld because the 12 admissions that change group would be recoverable from them). "
  f"They carried fewer diagnoses (median 12 against 15 under both; {kd(G4['n_diagnoses'])}) and differed in admission type ({kd(G4['admission_type'], 'smd_multinomial')}) "
  f"and recorded race ({kd(G4['race'], 'smd_multinomial')}). No test of significance was made.")
A("")
cn = G4["code_pos_note_neg"]
A(f"The admissions that were coded but note-negative ({both(n(cn['n']['keep']), n(cn['n']['drop']))}) all had a linked note: {both(str(cn['has_discharge_summary']['keep_pct']) + '%', str(cn['has_discharge_summary']['drop_pct']) + '%')} a discharge summary and "
  f"{bv(str(cn['has_radiology']['keep_pct']) + '%', cn['has_radiology']['drop_pct'])} a radiology report. "
  f"The phenotype code was never the principal diagnosis under either code set; its median position was {both(posn(cn, 'keep'), posn(cn, 'drop'))}. "
  "Under drop the position is that of the first remaining phenotype code.")
A("")
A("**Laboratory availability, the two note-positive groups.** Drop values are given where the 12 admissions that change group cannot be recovered from them (all or none of them carry the trait); otherwise withheld.")
A("")
A("| analyte | code−/note+ keep | code+/note+ keep | SMD keep | drop |")
A("| --- | --: | --: | --: | --- |")
for a in ["ALT", "AST", "Platelets", "Triglycerides", "HDL", "HbA1c", "Glucose", "Albumin", "Bilirubin_total", "Alkaline_phosphatase"]:
    x = G4[f"lab_available_{a}"]
    dtxt = "withheld" if x["drop"] == W else f"{x['drop']['code_neg_note_pos_pct']}% / {x['drop']['code_pos_note_pos_pct']}%; SMD {x['drop']['smd']:+.3f}"
    A(f"| {a.replace('_', ' ')} | {x['keep']['code_neg_note_pos_pct']}% | {x['keep']['code_pos_note_pos_pct']}% | {x['keep']['smd']:+.3f} | {dtxt} |")
A("")
A("*Source: `G4` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`; keep values equal `docs/aim1a_crosstab.md`, Step 2.*")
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
G5 = P2["G5"]["summary"]
PK = P2["G5"]["published_keep_for_reference"]
rg = lambda v, d=2: f"{v[0]:.{d}f} to {v[1]:.{d}f}"
A(f"Across the {len(sc)} design scenarios the true under-capture would lie between {both(rg(PK['true_under_capture_range_pct']) + '%', rg(G5['true_under_capture_range_pct']['drop']) + '%')}. "
  f"If the true rate of positives in the code−/note− cell is zero, the 95% interval averages {both(rg(PK['boot_width_D0_pct']), rg(G5['boot_width_D0_pct']['drop']))} points wide. "
  f"At one to five per 100 it averages {both(rg(PK['boot_width_D1to5_pct']), rg(G5['boot_width_D1to5_pct']['drop']))} points, because each chart in that cell stands for {n(FC['admissions_per_D_chart'])} admissions: one more positive there moves the estimate by {both(rg(PK['shift_one_more_D_positive_pp']), rg(G5['shift_one_more_D_positive_pp']['drop']))} points. "
  f"At one true positive per 100 in that cell the bootstrap interval covered the truth in only {both(rg(PK['coverage_D1_pct'], 1) + '%', rg(G5['coverage_D1_pct']['drop'], 1) + '%')} of simulations; at three or more, {both(rg(PK['coverage_D3plus_pct'], 1) + '%', rg(G5['coverage_D3plus_pct']['drop'], 1) + '%')}.")
A("")
A("*Sources: keep, `docs/run_2026-09-19/results/aim1a_precision_forecast.json`. Drop, `G5` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`: the domain estimator on the drawn design, design weights kept, with k code+/note− charts in the code−/note− domain. The sample's own k is below 11, so each drop figure is the range over k = 1 to 10 and k cannot be read back from it. The drop truth counts the 12 and 28 reclassified population admissions at their own cells' rates. Note-rule PPV and sensitivity do not involve the code axis and are the same under both. This run's own keep simulation (other random draws) is in the same file and agrees with the published figures within Monte Carlo error.*")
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
A("- The estimator now has a domain path (run_2026-12-18b, Phase 1): the drop version of sentences 2, 3, 6, 7, 8 and 11 is computed with `--domain` and a file giving each chart's cell under drop. Each chart keeps its design weight.")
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
A("## 9. D-01 numbers: what is now both ways")
A("")
A("Yesterday's draft listed six groups of numbers that existed under the current code set only. All six are now computed under both code sets (`docs/run_2026-12-18b/results/phase2_d01_both_ways.json`), and every keep value was checked against the value already published. Where a drop value is withheld, the reason is a count below 11, and the range from public numbers is given:")
A("")
A("| group | where in this draft | drop values written | drop values given as a range |")
A("| --- | --- | --- | --- |")
A("| code-positive before the note restriction; the differential fall; discharge-only code-positive | section 1 | discharge-only count | pre-restriction count, fall |")
A("| patient-level cross-tabulation | section 2 | none | both shares |")
A("| sensitivity variants of the share | section 2 | discharge-only | hedged, liver imaging, the three etiology variants |")
A("| descriptive comparison; the coded note-negative cell | section 3 | continuous measures, SMDs, two availability rows, discharge-summary share, code position | binary percentages where the 12 or 28 admissions that change group would be recoverable (withheld, no range) |")
A("| design-stage precision | section 5 | true under-capture | simulated widths, shifts, coverage (range over k = 1 to 10) |")
A("| code-positive by partition; GOLD_HOLDOUT by cell | section 10 | DEV | GOLD_HOLDOUT and TEST counts (withheld); GOLD_HOLDOUT shares (range) |")
A("")
G6 = P2["G6"]
A("## 10. Modelling partitions")
A("")
A("| partition | code-positive, keep | code-positive, drop |")
A("| --- | --: | --: |")
for p_, v_ in G6["code_positive_by_partition"].items():
    A(f"| {p_} | {n(v_['keep'])} | {('withheld' if v_['drop'] == W else n(v_['drop']))} |")
gh = G6["gold_holdout_by_sampling_cell_b"]
A("")
A(f"GOLD_HOLDOUT by sampling cell under definition (b), keep: code+/note+ {n(gh['keep']['A'])}, code−/note+ {n(gh['keep']['B'])}, code+/note− {n(gh['keep']['C'])}, code−/note− {n(gh['keep']['D'])}. "
  f"Under drop, fewer than 11 admissions move in each direction; the cells are withheld and the GOLD_HOLDOUT share with no code lies between {gh['drop_range_from_public_numbers']['recovery_share_pct'][0]:.2f}% and {gh['drop_range_from_public_numbers']['recovery_share_pct'][1]:.2f}% (keep {gh['keep']['recovery_share_pct']:.2f}%).")
A("")
A("*Source: `G6` of `docs/run_2026-12-18b/results/phase2_d01_both_ways.json`; keep values equal `docs/manuscript_results_skeleton.md` Table 1b. Two partition counts are withheld, not one, so that neither follows from the public total of 40. Counts of the partition file and the frame only; no GOLD_HOLDOUT outcome, label or prediction was read.*")
A("")
open(OUT, "w").write("\n".join(L) + "\n")
print("wrote", OUT, len(L), "lines")
