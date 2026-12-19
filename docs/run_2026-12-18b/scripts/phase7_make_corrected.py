#!/usr/bin/env python3
"""Phase 7.2 (run_2026-12-18b): corrected copies with complementary suppression.

Each affected tracked file is copied from its committed version (git show HEAD:<path>) into
docs/run_2026-12-18b/suppression_corrected/<same path>, the cells found by phase7_suppression_sweep.py are
suppressed together with enough other cells that they cannot be recovered, and a short footnote is added to
markdown copies. Nothing else in a copy changes. Originals are not touched. Writes MANIFEST.md beside the copies.

The script never prints or stores a recovered value. It decides what to hide from the published numbers only.

    scripts/run0919_env.sh docs/run_2026-12-18b/scripts/phase7_make_corrected.py
"""
import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phase7_suppression_sweep as S  # noqa: E402

ROOT = S.ROOT
OUT = ROOT / "docs/run_2026-12-18b/suppression_corrected"
FLOOR = 11
SMALL, SUPP = "<11", "suppressed"
NOTE = "_Phase 7.2 copy (run_2026-12-18b)._ "


def head(path):
    return subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def sha(b):
    return hashlib.sha256(b).hexdigest()


CHANGES = {}            # path -> number of values changed
BASES = {}              # path -> sha of the committed text used as the base


def set_cell(line, k, new):
    """Replace the k-th cell (0-based, first cell after the leading pipe) of a markdown table row."""
    parts = line.split("|")
    old = parts[k + 1]
    lead = len(old) - len(old.lstrip())
    parts[k + 1] = " " * max(lead, 1) + new + " "
    return "|".join(parts), old.strip() != new


def cells_of(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def pct_mask(p, d, n):
    """'small' | 'complement' | None for a percentage over a published n (exact or narrowed)."""
    fl = S.pct_flag(p, d, n)
    return None if not fl else ("small" if fl[1] == "numerator" else "complement")


def count_in(p, d, n):
    K = S.consistent_counts(p, d, n)
    return K[len(K) // 2] if K else None


def md_after_table(lines, table_line, footnote):
    """Insert a footnote paragraph after the table that starts at 1-based line table_line."""
    i = table_line - 1
    while i < len(lines) and lines[i].lstrip().startswith("|"):
        i += 1
    lines[i:i] = ["", footnote]


class Doc:
    def __init__(self, path):
        self.path = path
        self.text = head(path)
        BASES[path] = sha(self.text.encode("utf-8"))
        self.lines = self.text.split("\n")
        self.n = 0
        self.notes = []

    def cell(self, ln, k, new):
        self.lines[ln - 1], ch = set_cell(self.lines[ln - 1], k, new)
        self.n += ch

    def sub(self, ln, old, new):
        if old in self.lines[ln - 1]:
            self.lines[ln - 1] = self.lines[ln - 1].replace(old, new, 1)
            self.n += 1
        else:
            raise SystemExit(f"{self.path}:{ln}: expected text not found")

    def footnote(self, table_line, text):
        self.notes.append((table_line, text))

    def save(self):
        for tl, text in sorted(self.notes, reverse=True):
            md_after_table(self.lines, tl, text)
        dst = OUT / self.path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text("\n".join(self.lines), encoding="utf-8")
        CHANGES[self.path] = self.n


class JDoc:
    def __init__(self, path):
        self.path = path
        self.text = head(path)
        BASES[path] = sha(self.text.encode("utf-8"))
        self.d = json.loads(self.text)
        self.n = 0
        self.indent = 1 if '\n "' in self.text[:200] else 2

    def set(self, keys, new):
        o = self.d
        for k in keys[:-1]:
            o = o[int(k)] if isinstance(o, list) else o[k]
        last = keys[-1]
        last = int(last) if isinstance(o, list) else last
        if o[last] != new:
            o[last] = new
            self.n += 1

    def get(self, keys):
        o = self.d
        for k in keys:
            o = o[int(k)] if isinstance(o, list) else o[k]
        return o

    def save(self):
        dst = OUT / self.path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(self.d, indent=self.indent, ensure_ascii=self.text.isascii()) +
                       ("\n" if self.text.endswith("\n") else ""), encoding="utf-8")
        CHANGES[self.path] = self.n


# ------------ F-01 (571.9)
def fix_sens():
    d = Doc("docs/sensitivity_5719.md")
    t = next(t for t in S.md_tables("\n".join(d.lines)) if "revised n" in [h.lower() for h in t["header"]])
    hdr = [h.lower() for h in t["header"]]
    for ln, cells in t["rows"]:
        if cells[0] in ("code+/note-", "code-/note-"):
            d.cell(ln, hdr.index("revised n"), "withheld")
            d.cell(ln, hdr.index("revised weight"), "withheld")
    t = next(t for t in S.md_tables("\n".join(d.lines)) if "revised n" in [h.lower() for h in t["header"]])
    d.footnote(t["line"], NOTE + "The revised n and revised weight of the code+/note− and code−/note− "
                   "rows are withheld: either, set against the current allocation or the public cell totals, gives back "
                   "the number of sampled charts that would change cell, which this page writes as a range of 1–10.")
    ln = next(i for i, x in enumerate(d.lines, 1) if x.startswith("- Admissions carrying 571.9 at all:"))
    d.sub(ln, d.lines[ln - 1][len("- Admissions carrying 571.9 at all: "):],
          "withheld (the solely-571.9 count above plus <11). " + NOTE + "Written exactly, this count less the "
          "solely-571.9 count is a number of admissions of 1–10.")
    d.save()
    j = JDoc("docs/run_2026-09-19/results/sens_5719.json")
    j.set(["any_5719_admissions"], SUPP)
    for blk in ("revised_allocation_if_dropped", "revised_weights_if_dropped"):
        for cell in ("code+/note-", "code-/note-"):
            j.set(["sample", blk, cell], SUPP)
    j.save()


# ------------ F-02 (packets)
PF = "docs/run_2026-09-19/results/packet_feasibility.json"
SECTIONS = ("availability_pct", "labs_present_pct_hadm_linked", "labs_present_pct_in_admission")


def packet_masks():
    """{(section, item): {cell: 'small'|'complement'|'comp'}} for the four sampled cells, with a complementary
    cell added wherever only one cell of an item would be hidden (the overall column over n = 400 would give it
    back). The complementary cell is the one whose count and complement are both furthest from the floor."""
    d = json.loads(head(PF))
    cells = d["sample_by_cell"]
    masks = {}
    for sec in SECTIONS:
        for item in d["sample_overall"][sec]:
            m = {}
            for c, blk in cells.items():
                v = blk[sec][item]
                mk = pct_mask(v, S.decimals_of(v), blk["n"])
                if mk:
                    m[c] = mk
            if len(m) == 1:
                best, score = None, -1
                for c, blk in cells.items():
                    if c in m:
                        continue
                    k = count_in(blk[sec][item], S.decimals_of(blk[sec][item]), blk["n"])
                    sc = min(k, blk["n"] - k)
                    if sc >= FLOOR and sc > score:
                        best, score = c, sc
                m[best] = "comp"
            if m:
                masks[(sec, item)] = m
    # the 0/1 discharge-note count in reading_burden is the same quantity as discharge_summary availability
    return masks


def fix_packets():
    masks = packet_masks()
    j = JDoc(PF)
    for (sec, item), m in masks.items():
        for c, how in m.items():
            j.set(["sample_by_cell", c, sec, item], SMALL if how == "small" else SUPP)
    ds = masks.get(("availability_pct", "discharge_summary"), {})
    for c in ds:
        for f in ("mean", "total"):
            j.set(["sample_by_cell", c, "reading_burden", "discharge_notes_per_admission", f], SUPP)
    tr = j.get(["training_overall"])
    n = tr["n"]
    for sec in SECTIONS:
        for item, v in list(tr[sec].items()):
            mk = pct_mask(v, S.decimals_of(v), n)
            if mk:
                j.set(["training_overall", sec, item], SMALL if mk == "small" else SUPP)
    rb = tr["reading_burden"]["discharge_notes_per_admission"]
    t = int(round(rb["total"]))
    if 1 <= t < FLOOR or 1 <= n - t < FLOOR:
        for f in ("mean", "total"):
            j.set(["training_overall", "reading_burden", "discharge_notes_per_admission", f], SUPP)
    j.save()

    # the markdown rendering: availability rows and the in-admission lab rows
    rowmap = {"discharge summary present": "discharge_summary", "≥1 inpatient radiology report": "any_inpatient_radiology",
              "≥1 outpatient radiology report in window": "any_outpatient_radiology_window",
              "≥1 radiology report of either kind": "any_radiology",
              "≥1 liver-inclusive imaging report (exam-name rule)": "any_liver_inclusive_radiology",
              "≥1 of the ten labs in admission": "any_lab_row_inadm", "BMI in omr window": "omr_BMI",
              "blood pressure in omr window": "omr_BP", "weight in omr window": "omr_weight",
              "height in omr window": "omr_height", "≥1 prescription": "any_prescription"}
    labmap = {"ALT": "ALT", "AST": "AST", "Platelets": "Platelets", "Triglycerides": "Triglycerides", "HDL": "HDL",
              "HbA1c": "HbA1c", "Glucose": "Glucose", "Albumin": "Albumin", "Bilirubin total": "Bilirubin_total",
              "Alkaline phosphatase": "Alkaline_phosphatase"}
    d = Doc("docs/adjudication/packet_specification.md")
    col = {"A": 2, "B": 3, "C": 4, "D": 5}
    tables = list(S.md_tables("\n".join(d.lines)))
    for t in tables:
        h = [S.clean(x).lower() for x in t["header"]]
        if h[:2] == ["element", "overall"] or h[:2] == ["analyte", "overall"]:
            sec = "availability_pct" if h[0] == "element" else "labs_present_pct_in_admission"
            mp = rowmap if h[0] == "element" else labmap
            for ln, cells in t["rows"]:
                key = mp.get(cells[0])
                for c, how in masks.get((sec, key), {}).items():
                    d.cell(ln, col[c], "<11 charts" if how == "small" else
                           ("all but <11" if how == "complement" else "suppressed"))
            d.footnote(t["line"], NOTE + "A cell percentage whose count of charts, or count of charts "
                           "without the item, is 1–10 reads `<11 charts` or `all but <11`; where that would leave one "
                           "hidden cell in a row, a second cell reads `suppressed`, since the overall column over 400 "
                           "charts would otherwise give it back.")
        if h[:2] == ["token", "hits"]:
            for ln, cells in t["rows"]:
                if "B32" in cells[0]:
                    d.cell(ln, 1, "withheld")
            d.footnote(t["line"], NOTE + "The B32 count is withheld: the two token rows add up to the "
                           "20 ICD-10-shaped hits in the table above, so one published row gave the other back.")
    d.save()
    j = JDoc("docs/run_2026-09-19/results/packet_dryrun.json")
    j.set(["leak_checks", "matched_tokens_structured_excl_values", "icd10-shaped: B32 (section 5)"], SUPP)
    j.save()


# ------------ Table 1
def fix_table1(path):
    d = Doc(path)
    t = next(S.md_tables("\n".join(d.lines)))
    hdr = [S.clean(h).lower() for h in t["header"]]
    cp, cn, ov = hdr.index("code-positive"), hdr.index("code-negative"), hdr.index("overall")
    for ln, cells in t["rows"]:
        if cells[cp].startswith("<11") and not cells[cn].startswith("<11"):
            d.cell(ln, cn, "withheld")
        if cells[0] == "ICD-10 only":
            d.cell(ln, cn, "withheld")
            d.cell(ln, ov, "withheld")
    d.footnote(t["line"], "- " + NOTE + "Where the code-positive count reads <11*, the code-negative count "
                   "of the same row is withheld, since the overall count minus the code-negative count gave it back. "
                   "In the ICD-version block the code-negative and overall counts of 'ICD-10 only' are withheld as well, "
                   "since the block's column sums are the population totals and would give back the 'Both' row.")
    d.save()


# ------------ Level 1 strata
L1 = "docs/run_2026-09-19/results/aim1c_level1.json"


def level1():
    return json.loads(head(L1))


def strat_index():
    out = {}
    for var, rows in level1()["strata"].items():
        for r in rows:
            out[(var, S.norm_label(r["stratum"]))] = r
    return out


MECH_KEYS = {"ALT available %": "ALT_avail_pct", "HbA1c available %": "HbA1c_avail_pct",
             "triglycerides available %": "TG_avail_pct", "HDL available %": "HDL_avail_pct",
             "liver-inclusive imaging in window %": "liver_imaging_in_window_pct",
             "CMRF unascertainable (all five) %": "cmrf_unascertainable_all_pct"}


def mech_label(v, n):
    mk = pct_mask(v, S.decimals_of(v), n)
    return mk


def fix_level1_md(path):
    d = Doc(path)
    for t in S.md_tables("\n".join(d.lines)):
        hdr = [S.clean(h) for h in t["header"]]
        if "n" not in [h.lower() for h in hdr] or not any("available %" in h for h in hdr):
            continue
        ni = [h.lower() for h in hdr].index("n")
        hit = False
        for ln, cells in t["rows"]:
            pn = S.parse_cell(cells[ni])
            if not pn or pn[0] != "I":
                continue
            for k, h in enumerate(hdr):
                if h in MECH_KEYS and k < len(cells):
                    pc = S.parse_cell(cells[k])
                    if pc and pc[0] in ("F", "I", "P"):
                        v, dd = (pc[1], pc[2]) if pc[0] != "I" else (float(pc[1]), 0)
                        mk = pct_mask(v, dd, pn[1])
                        if mk:
                            d.cell(ln, k, "<11 adm." if mk == "small" else "all but <11")
                            hit = True
        if hit:
            d.footnote(t["line"], NOTE + "A percentage whose count of admissions, or count without the "
                           "measure, is 1–10 over the stratum n printed beside it reads `<11 adm.` or `all but <11`.")
    d.save()


def fix_level1_json():
    j = JDoc(L1)
    for var, rows in j.d["strata"].items():
        for i, r in enumerate(rows):
            n = r["mech"]["n"]
            for k, v in list(r["mech"].items()):
                if k.endswith("_pct") and isinstance(v, (int, float)):
                    mk = pct_mask(v, S.decimals_of(v), n)
                    if mk:
                        j.set(["strata", var, str(i), "mech", k], SMALL if mk == "small" else SUPP)
    j.save()


def fix_skeleton():
    """Bring the compact Table 3 rows in line with the level-1 masks: a cell the level-1 results hide is hidden
    here too, and so are the shares and the SMD the level-1 results withhold for that stratum."""
    idx = strat_index()
    d = Doc("docs/manuscript_results_skeleton.md")
    var_of_heading = {"3a": "race", "3b": "insurance", "3c": "gender", "3d": "age_band", "3e": "language"}
    for t in S.md_tables("\n".join(d.lines)):
        m = re.match(r"^(3[a-e])\.", t["heading"])
        if not m:
            continue
        var = var_of_heading[m.group(1)]
        hdr = [S.clean(h) for h in t["header"]]
        hit = False
        for ln, cells in t["rows"]:
            r = idx.get((var, S.norm_label(cells[0])))
            if not r:
                continue
            for k, h in enumerate(hdr):
                if h in ("A", "B", "C", "D") and isinstance(r[h], str):
                    want = SMALL if r[h] == "<11" else "withheld"
                    if cells[k] != want:
                        d.cell(ln, k, want)
                        hit = True
                hl = h.lower()
                if hl.startswith("recovery") and r.get("recovery_share_pct") is None and "not analyzable" not in cells[k]:
                    d.cell(ln, k, "withheld")
                    hit = True
                if hl.startswith("claim") and r.get("rec_claim_supported") is None and cells[k] not in ("", "—"):
                    d.cell(ln, k, "withheld")
                    hit = True
                if hl.startswith("corroboration") and r.get("corroboration_share_pct") is None and "not analyzable" not in cells[k]:
                    d.cell(ln, k, "withheld")
                    hit = True
                if hl.startswith("smd") and r.get("smd_coding_rate_vs_rest") is None and cells[k] not in ("", "—"):
                    d.cell(ln, k, "withheld")
                    hit = True
        if hit:
            d.footnote(t["line"], NOTE + "Cells and shares that the level-1 results "
                           "(`docs/run_2026-09-19/results/aim1c_level1.json`) hide for a stratum are hidden here too: "
                           "printed beside the stratum n published in the level-1 tables and Table 1, they gave back a "
                           "cell those tables write as <11.")
    d.save()


def fix_crosstab():
    idx = strat_index()
    d = Doc("docs/aim1a_crosstab.md")
    for i, ln in enumerate(d.lines, 1):
        m = re.match(r"^\*\*Analysable \((\w+),", ln)
        if m:
            var = S.var_of(m.group(1))
            new = ln
            for lab, num in re.findall(r"([A-Z][A-Za-z /\-]+?) \((\d[\d,]*)\)", ln.split(":**", 1)[1]):
                r = idx.get((var, S.norm_label(lab)))
                if r and isinstance(r["B"], str):
                    new = new.replace(f"{lab} ({num})", f"{lab} (withheld)", 1)
                    d.n += 1
            if new != ln:
                d.lines[i - 1] = new + " " + NOTE.strip() + " Counts of strata whose code−/note+ cell the table " \
                                                            "withholds are withheld here too."
        if ln.startswith("**NOT analysable (below floor):**") and re.search(r"\(\d+\)", ln):
            d.lines[i - 1] = re.sub(r"\((\d+)\)", lambda mm: "(<11)" if int(mm.group(1)) < FLOOR else mm.group(0), ln)
            d.lines[i - 1] += " " + NOTE.strip() + " A count of 1–10 reads <11."
            d.n += 1
    d.save()


# ------------ others
def fix_sld():
    d = Doc("docs/sld_subclassification.md")
    t = next(t for t in S.md_tables("\n".join(d.lines)) if S.clean(t["header"][0]).lower() == "sld class")
    for ln, cells in t["rows"]:
        if cells[0] in ("Unclassifiable", "ALD"):
            d.cell(ln, 1, SMALL if cells[0] == "Unclassifiable" else "withheld")
            d.cell(ln, 2, "withheld")
    d.footnote(t["line"], NOTE + "The code+/note+ count of 'Unclassifiable' is 1–10 and reads <11. Its "
                   "code−/note+ count, and both cell counts of 'ALD', are withheld with their percentages, so that the "
                   "row totals and the column totals (5,027 and 22,799) cannot give it back.")
    d.save()


def fix_llm_prelim():
    j = JDoc("docs/run_2026-10-27/results/llm_review_preliminary.json")
    j.set(["pilot_dev", "v3_answers", "YES"], SUPP)
    j.set(["pilot_dev", "rerun_identical"], SUPP)
    j.save()
    d = Doc("docs/llm_review_preliminary.md")
    for i, ln in enumerate(d.lines, 1):
        if "identical answers on rerun 499/500" in ln:
            d.sub(i, "identical answers on rerun 499/500", "identical answers on rerun for all but <11 of 500")
            d.lines[i - 1] += " " + NOTE.strip() + " The count of differing answers is 1–10."
    d.save()


def fix_unclear():
    """Hide the old-by-new answer table's interior and the new-prompt YES total, so that the shared margins
    (old-prompt totals published in every 'x old-prompt answer' table) no longer solve it."""
    j = JDoc("docs/run_2026-11-10/results/diag_unclear_audit.json")
    on = "gemma old prompt (rows) vs new prompt (columns)"
    for r in ("NO", "UNCLEAR", "YES"):
        for c in ("NO", "UNCLEAR", "YES"):
            v = j.d["tables"][on][r][c]
            if not isinstance(v, str) and v != 0:
                j.set(["tables", on, r, c], SUPP)
    j.set(["tables", "model-assigned topic x NEW-prompt answer", "All", "YES"], SUPP)
    # the new-prompt NO total, published in both tables, closes the system; hide it in both
    j.set(["tables", "model-assigned topic x NEW-prompt answer", "All", "NO"], SUPP)
    j.set(["tables", on, "All", "NO"], SUPP)
    j.save()


def fix_capsweep():
    j = JDoc("docs/run_2026-11-10/results/diag_cap_sweep.json")
    rows = j.d["rows"]
    reach = {r["stratum"]: i for i, r in enumerate(rows) if r["metric"].startswith("admissions reaching cap") and r["metric"].endswith(", n")}
    exc = {r["stratum"]: i for i, r in enumerate(rows) if r["metric"].startswith("admissions exceeding cap") and r["metric"].endswith(", n")}
    for s, i in reach.items():
        e = exc.get(s)
        if e is None:
            continue
        for c in j.d["caps"]:
            a, b = rows[i].get(c), rows[e].get(c)
            if S.is_int(a) and S.is_int(b) and 1 <= a - b < FLOOR:
                j.set(["rows", str(e), c], SUPP)
                j.set(["rows", str(e + 1), c], SUPP)          # the % row that follows
    j.save()


def fix_fib4():
    j = JDoc("docs/run_2026-11-10/results/fib4_by_cell.json")
    for c, blk in j.d["analyses"]["sens2_last_result"].items():
        if S.is_supp(blk["computable"].get("x")):
            for part in ("below_low_cutoff", "indeterminate", "above_2_67"):
                j.set(["analyses", "sens2_last_result", c, part, "x"], SUPP)
    j.save()


def fix_predef():
    d = Doc("docs/predefinition_descriptives.md")
    for t in S.md_tables("\n".join(d.lines)):
        hdr = [S.clean(h).lower() for h in t["header"]]
        if "unasc-all %" not in hdr or "n" not in hdr:
            continue
        ni, ui, no = hdr.index("n"), hdr.index("unasc-all %"), hdr.index("none %")
        hit = False
        for ln, cells in t["rows"]:
            pn, pu = S.parse_cell(cells[ni]), S.parse_cell(cells[ui])
            if pn and pn[0] == "I" and pu and pu[0] in ("F", "I"):
                v, dd = (pu[1], pu[2]) if pu[0] == "F" else (float(pu[1]), 0)
                if pct_mask(v, dd, pn[1]):
                    d.cell(ln, ui, "<11 adm.")
                    d.cell(ln, no, SUPP)
                    hit = True
        if hit:
            d.footnote(t["line"], NOTE + "Where 'unasc-all %' over the row's n is a count of 1–10 "
                           "admissions it reads `<11 adm.`; 'none %' of the same row is suppressed, since the three "
                           "percentages add to 100.")
    d.save()


def fix_avail():
    """Small-count percentages, and for a stratum whose two windows differ by 1-10 admissions the narrower
    window's percentage; each with its SMD, and any maximum SMD that equals a hidden one."""
    j = JDoc("docs/run_2026-09-19/results/avail_windows.json")
    w = j.d["windows"]
    keys = list(w)
    hidden = set()
    for wk in keys:
        for var in [k for k in w[wk] if k.startswith("by_")]:
            for s, blk in w[wk][var].items():
                n = blk.get("n")
                for an, v in blk.items():
                    if isinstance(v, dict) and isinstance(v.get("pct"), (int, float)):
                        mk = pct_mask(v["pct"], S.decimals_of(v["pct"]), n)
                        if mk:
                            hidden.add((wk, var, s, an, mk))
    if len(keys) == 2:
        a_, b_ = keys
        for var in [k for k in w[a_] if k.startswith("by_")]:
            for s, blk in w[a_][var].items():
                blk2 = w[b_][var].get(s)
                for an, v in blk.items():
                    if isinstance(v, dict) and "pct" in v and blk2 and isinstance(blk2.get(an), dict):
                        if S.shift_flag(v["pct"], S.decimals_of(v["pct"]), blk2[an]["pct"],
                                        S.decimals_of(blk2[an]["pct"]), blk["n"]):
                            narrow = a_ if a_.startswith("90") else b_
                            hidden.add((narrow, var, s, an, "shift"))
    smds = {}
    for wk, var, s, an, mk in hidden:
        smds[(wk, var, an, round(abs(w[wk][var][s][an].get("smd_vs_rest", 0) or 0), 3))] = True
    for wk, var, s, an, mk in sorted(hidden, key=lambda x: x[4] != "small"):
        if isinstance(w[wk][var][s][an]["pct"], str):
            continue
        j.set(["windows", wk, var, s, an, "pct"], SMALL if mk == "small" else SUPP)
        if "smd_vs_rest" in w[wk][var][s][an]:
            j.set(["windows", wk, var, s, an, "smd_vs_rest"], SUPP)
    mx = j.d.get("max_abs_smd_comparison", {})
    for var, blk in mx.items():
        for an, v in blk.items():
            for key, wk in (("max_abs_smd_90_30", "90/30"), ("max_abs_smd_365_30", "365/30")):
                if isinstance(v.get(key), (int, float)) and (wk, var, an, round(v[key], 3)) in smds:
                    j.set(["max_abs_smd_comparison", var, an, key], SUPP)
                    j.set(["max_abs_smd_comparison", var, an, "shrinks_when_widened"], SUPP)
    j.save()
    return hidden


def fix_loose_ends(hidden):
    d = Doc("docs/aim1a_loose_ends.md")
    aw = json.loads(head("docs/run_2026-09-19/results/avail_windows.json"))["windows"]
    colmap = {"ALT": "ALT", "HbA1c": "HbA1c", "triglycerides": "Triglycerides", "HDL": "HDL", "liver imaging": "liver_imaging"}
    hid = {(wk, var, S.norm_label(s), an) for wk, var, s, an, mk in hidden}
    for t in S.md_tables("\n".join(d.lines)):
        hdr = [S.clean(h) for h in t["header"]]
        if hdr[:2] == ["insurance", "n"] or hdr[:2] == ["race", "n"]:
            var = "by_" + hdr[0]
            hit = False
            for ln, cells in t["rows"]:
                for k, h in enumerate(hdr):
                    an = colmap.get(h)
                    if not an or k >= len(cells) or "→" not in cells[k]:
                        continue
                    left, right = [x.strip() for x in cells[k].split("→")]
                    s = S.norm_label(cells[0])
                    if ("90/30", var, s, an) in hid:
                        left = "suppressed"
                    if ("365/30", var, s, an) in hid:
                        right = "suppressed"
                    if f"{left} → {right}" != cells[k]:
                        d.cell(ln, k, f"{left} → {right}")
                        hit = True
            if hit:
                d.footnote(t["line"], NOTE + "A window's percentage is suppressed where it, or its "
                               "difference from the other window over the same n, is a count of 1–10 admissions.")
        if hdr and hdr[0] == "measure" and "max" in " ".join(t["header"]).lower() and "shrinks?" in " ".join(t["header"]):
            # the header's "max |SMD|" splits on its pipes; data rows have no pipes, so row indices are as below
            cj = json.loads((OUT / "docs/run_2026-09-19/results/avail_windows.json").read_text(encoding="utf-8"))
            mx = cj["max_abs_smd_comparison"]
            cols = {("by_race", "max_abs_smd_90_30"): 5, ("by_race", "max_abs_smd_365_30"): 6,
                    ("by_race", "shrinks_when_widened"): 7, ("by_insurance", "max_abs_smd_90_30"): 8,
                    ("by_insurance", "max_abs_smd_365_30"): 9, ("by_insurance", "shrinks_when_widened"): 10}
            hit = False
            for ln, cells in t["rows"]:
                for (var, key), k in cols.items():
                    if mx.get(var, {}).get(cells[0], {}).get(key) == SUPP:
                        d.cell(ln, k, "suppressed")
                        hit = True
            if hit:
                d.footnote(t["line"], NOTE + "A maximum |SMD| is suppressed where it belongs to a stratum whose "
                               "percentage is suppressed in `avail_windows.json` (a one-versus-rest SMD over a published "
                               "n gives the percentage back), with the 'shrinks?' answer that compares it.")
    ln = next(i for i, x in enumerate(d.lines, 1) if "this recomputation finds 42,414 admissions" in x)
    d.sub(ln, "of which 42,413 are removed", "of which all but <11 are removed")
    d.sub(ln, "a one-admission discrepancy in a subtotal", "a discrepancy of <11 admissions in a subtotal")
    d.save()


# ------------ anchor 2020-2022
def fix_anchor():
    """The 2020-2022 anchor group's size less the number removed from it is a count of 1-10 admissions; the removed
    count from earlier groups gives it back from the public note-restriction total, so both are hidden."""
    d = Doc("docs/manuscript_methods_draft.md")
    ln = next(i for i, x in enumerate(d.lines, 1) if "of the removed admissions, 42,413 fall" in x)
    d.sub(ln, "42,413 fall in the 2020–2022 group and 129,092 in earlier groups",
          "all but <11 of the 2020–2022 group are among them, and the split by group is withheld")
    d.sub(ln, "finds 42,414 of which 42,413 were removed", "finds 42,414 of which all but <11 were removed")
    d.sub(ln, "A one-admission discrepancy exists", "A discrepancy of <11 admissions exists")
    d.save()
    d = Doc("docs/run_2026-09-19/RUN_LOG.md")
    for i, x in enumerate(d.lines, 1):
        if "one-admission discrepancy in table0" in x:
            d.sub(i, "a one-admission discrepancy in table0", "a discrepancy of <11 admissions in table0")
        if "a one-admission difference in a" in x:
            d.sub(i, "a one-admission difference in a", "a difference of <11 admissions in a")
    d.save()
    d = Doc("docs/run_2026-09-19/phase10_drafts_notes.md")
    ln = next(i for i, x in enumerate(d.lines, 1) if "A one-admission subtotal discrepancy" in x)
    d.sub(ln, "of which 42,413 were removed", "of which all but <11 were removed")
    d.sub(ln, "A one-admission subtotal discrepancy", "A subtotal discrepancy of <11 admissions")
    d.sub(ln, "the JSON's 42,414 / 42,413 are used", "the JSON's figures are used")
    d.save()
    j = JDoc("docs/run_2026-09-19/results/cohort_flow.json")
    j.set(["window_framing", "removed_with_anchor_2020_2022"], SUPP)
    j.set(["window_framing", "removed_with_anchor_before_2020"], SUPP)
    j.save()


# ------------ fatty classes
def fix_fatty():
    """Class a lists every phrase with its hit count but one (<11); the class total less the listed counts gives
    that one back. Classes a and b totals are withheld (the three add up to the published ONLY-admission total)."""
    d = Doc("docs/fatty_trigger_diagnostic.md")
    t = next(t for t in S.md_tables("\n".join(d.lines)) if [h.lower() for h in t["header"]] == ["class", "description", "hits"])
    for ln, cells in t["rows"]:
        if cells[0] in ("a", "b"):
            d.cell(ln, 2, "withheld")
    d.footnote(t["line"], NOTE + "The hit totals of classes a and b are withheld: each phrase list below is "
                   "followed by its counts, and a class total less the listed counts gave back a phrase count "
                   "written <11.")
    d.save()


# ------------ main
def main():
    fix_sens()
    fix_packets()
    fix_table1("docs/tables/table1.md")
    fix_table1("docs/tables/clean/table1.md")
    for p in ("docs/aim1c_level1.md", "docs/tables/aim1c_level1_race.md", "docs/tables/aim1c_level1_insurance.md",
              "docs/tables/aim1c_level1_language.md"):
        fix_level1_md(p)
    fix_level1_json()
    fix_skeleton()
    fix_crosstab()
    fix_sld()
    fix_llm_prelim()
    fix_unclear()
    fix_capsweep()
    fix_fib4()
    fix_predef()
    h = fix_avail()
    fix_loose_ends(h)
    fix_anchor()
    fix_fatty()
    rows = []
    for p in sorted(CHANGES):
        wt = (ROOT / p).read_bytes()
        rows.append((p, BASES[p], sha(wt), CHANGES[p]))
    lines = ["# Suppression-corrected copies (Phase 7.2, run_2026-12-18b)", "",
             "Written by `docs/run_2026-12-18b/scripts/phase7_make_corrected.py`. Each copy is the committed version "
             "(`git show HEAD:<path>`) of the original with complementary suppression applied; nothing else changed. "
             "The originals were not edited. Findings are in `docs/run_2026-12-18b/phase7_suppression_sweep.md`.", "",
             "SHA-256 is of the committed text the copy was made from. Where the working-tree file differs (another "
             "phase of this run has uncommitted edits in it), its SHA-256 is given as well; those edits are not in "
             "the copy.", "",
             "| corrected copy | original | SHA-256 of original (HEAD) | working tree differs? | values changed |",
             "| --- | --- | --- | --- | --: |"]
    for p, b, w, n in rows:
        diff = "no" if b == w else f"yes (working tree {w})"
        lines.append(f"| `suppression_corrected/{p}` | `{p}` | `{b}` | {diff} | {n} |")
    lines += ["", f"Total: {len(rows)} corrected copies, {sum(r[3] for r in rows)} values changed.", ""]
    (OUT / "MANIFEST.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(rows)} copies, {sum(r[3] for r in rows)} values changed")
    for p, b, w, n in rows:
        print(f"  {n:4d}  {p}")


if __name__ == "__main__":
    main()
