#!/usr/bin/env python3
"""Phase 7.1 suppression sweep (run_2026-12-18b).

Reads only the TRACKED markdown, JSON and YAML files under docs/ (git ls-files docs/), or the same paths with
corrected copies laid over them (--overlay). Looks for three patterns:

  (a) a value written <11, 'withheld' or as a 1-10 range that the other published numbers give back
      (in-table totals, total rows, the stratum cell tables across files, a before/after pair);
  (b) a percentage or proportion over a published denominator whose numerator or complement is 1-10;
  (c) a plain count from 1 to 10 in a count position.

It never prints, stores or returns a recovered value: each finding says WHERE and HOW, and whether the
recovery is exact ('recoverable') or only narrows the value ('narrowed'). Every finding is a lead for a reader;
the final table in phase7_suppression_sweep.md is a judgment made by reading the lines.

    scripts/run0919_env.sh docs/run_2026-12-18b/scripts/phase7_suppression_sweep.py [--overlay DIR] [--out FILE]
"""
import argparse
import json
import math
import re
import subprocess
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
FLOOR = 11
POP = {"admissions": 373992, "subjects": 161119, "code_pos": 5740}
CELL_TOT = {"A": 5027, "B": 22799, "C": 713, "D": 345453}          # primary definition (b)

# Numbers that are not counts of people, admissions, notes, charts, sentences or units.
NOT_COUNT_TOKENS = {
    "seed", "seeds", "year", "years", "line", "lines", "version", "versions", "section", "sections", "model",
    "models", "replicate", "replicates", "reps", "fold", "folds", "epoch", "epochs", "hours", "minutes", "min",
    "seconds", "s", "bytes", "files", "file", "chars", "characters", "words", "tokens", "phases", "checks", "tests",
    "attempts", "attempt", "divergences", "ess", "rank", "top", "per", "scenario", "design", "cap", "threshold",
    "median", "mean", "q1", "q3", "p10", "p25", "p50", "p75", "p90", "p95", "max", "maximum", "minimum", "iqr",
    "digits", "decimals", "commits", "scripts", "options", "strata", "bins", "stages", "decisions", "references",
    "floor", "pct", "share", "rate", "smd", "warmup", "chains", "reviewers", "configs", "learners", "item",
    "shards", "steps", "batch", "lr", "depth", "estimators", "leaves", "seq", "num", "seq_num", "positives_per_100",
    "passed", "failed", "count_of_checks", "distinct", "values", "days", "weeks", "months", "age", "window",
    "words_per_minute", "packets_per_reviewer", "per_stratum_target", "target", "dimension", "dims", "k",
}
COUNT_HEADER = re.compile(r"\bn\b|count|charts|admissions|subjects|positives|hits|units|sentences|patients|notes"
                          r"|code[+−-]/note|nulled|affected|extreme|impossible|would move|\badm\b|mentions|reports"
                          r"|^[abcd]$|^[abcd] |code-positive|code-negative|overall|total|^all$|yes|no\b|unclear")
COUNT_KEY = {"n", "x", "count", "counts", "charts", "admissions", "subjects", "positives", "hits", "units",
             "sentences", "patients", "notes", "mentions", "reports", "unparsed", "errors", "nulled", "yes", "no",
             "unclear", "a", "b", "c", "d", "all", "total", "dev_positives"}
TOTAL_LABEL = re.compile(r"^(total|overall|all|all classes|sum|all strata|all admissions)$")
SUPP_TEXT = re.compile(r"^(<\s*11\*?|withheld.*|suppressed|1\s*[–-]\s*10)$", re.I)


def tracked():
    out = subprocess.run(["git", "ls-files", "docs/"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    return [p for p in out if p.endswith((".md", ".json", ".yaml"))]


def read(path, overlay):
    if overlay and (overlay / path).exists():
        return (overlay / path).read_text(encoding="utf-8")
    return (ROOT / path).read_text(encoding="utf-8")


def clean(s):
    return s.replace("**", "").replace("−", "-").replace(" ", " ").strip()


def parse_cell(s):
    """('I', int, pct|None) | ('S',) | ('W',) | ('P', value, decimals) | ('F', value, decimals) | None"""
    t = clean(s).strip("*").strip()
    if not t:
        return None
    if SUPP_TEXT.match(t) or re.match(r"^<\s*11\b", t):
        return ("W",) if t.lower().startswith(("withheld", "suppressed")) else ("S",)
    m = re.fullmatch(r"(-?\d{1,3}(?:,\d{3})+|-?\d+)\s*(?:\((-?\d+(?:\.\d+)?)%?\))?", t)
    if m:
        return ("I", int(m.group(1).replace(",", "")), float(m.group(2)) if m.group(2) else None)
    m = re.fullmatch(r"(-?\d+(?:\.(\d+))?)\s*%(?:\s*\(.*\))?(?:\s*[†*‡]+)?", t)
    if m:
        return ("P", float(m.group(1)), len(m.group(2) or ""))
    m = re.fullmatch(r"(-?\d+\.(\d+))", t)
    if m:
        return ("F", float(m.group(1)), len(m.group(2)))
    return None


# --------------------------------------------------------------------------------------------- markdown tables
def md_tables(text):
    """Yield dicts: start line, header cells, rows [(line, cells)], heading context."""
    lines = text.splitlines()
    heading, i = "", 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("#"):
            heading = ln.lstrip("#").strip()
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            header = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, [c.strip() for c in lines[j].strip().strip("|").split("|")]))
                j += 1
            yield {"line": i + 1, "header": header, "rows": rows, "heading": heading}
            i = j
            continue
        i += 1


# --------------------------------------------------------------------------------------------- linear solver
def determined(unknowns, equations):
    """unknowns: list of ids; equations: list of sets of unknown ids (coefficient 1; constants irrelevant).
    Returns the ids fixed exactly by the equations (e_i lies in the row space)."""
    if not unknowns or not equations:
        return set()
    idx = {u: k for k, u in enumerate(unknowns)}
    M = np.zeros((len(equations), len(unknowns)))
    for r, eq in enumerate(equations):
        for u in eq:
            M[r, idx[u]] = 1
    base = np.linalg.matrix_rank(M)
    out = set()
    for u, k in idx.items():
        e = np.zeros((1, len(unknowns)))
        e[0, k] = 1
        if np.linalg.matrix_rank(np.vstack([M, e])) == base:
            out.add(u)
    return out


def table_grid(t):
    """Rows x columns of parsed cells for a markdown table."""
    return [(ln, [parse_cell(c) for c in cells], cells) for ln, cells in t["rows"]]


def count_val(c):
    return c is not None and c[0] in ("I", "S", "W")


def in_table_recovery(path, t):
    """Total row / total column of the same table give a hidden cell back."""
    found = []
    hdr = [clean(h).lower() for h in t["header"]]
    grid = table_grid(t)
    ncol = len(hdr)
    tot_cols = [k for k, h in enumerate(hdr) if TOTAL_LABEL.match(re.sub(r"\s*\(.*\)$", "", h)) and k > 0]
    tot_rows = [r for r, (ln, pc, raw) in enumerate(grid) if raw and TOTAL_LABEL.match(clean(raw[0]).lower())]
    unknown = [(r, k) for r, (ln, pc, raw) in enumerate(grid) for k, c in enumerate(pc) if c and c[0] in ("S", "W")]
    if not unknown:
        return found
    eqs = []

    def countlike(k):
        vals = [pc[k] for ln, pc, raw in grid if k < len(pc) and pc[k] is not None]
        return bool(vals) and all(v[0] in ("I", "S", "W") for v in vals) and not re.search(r"smd|%|median|mean", hdr[k])

    for T in tot_cols:
        parts = [k for k in range(1, ncol) if k != T and k not in tot_cols and countlike(k)]
        # verify the partition on rows where every part and the total are integers
        ok, seen = True, 0
        for ln, pc, raw in grid:
            vals = [pc[k] if k < len(pc) else None for k in parts + [T]]
            if all(v and v[0] == "I" for v in vals):
                seen += 1
                ok &= sum(v[1] for v in vals[:-1]) == vals[-1][1]
        if ok and seen:
            for r, (ln, pc, raw) in enumerate(grid):
                cells = [(r, k) for k in parts + [T] if k < len(pc) and pc[k] and pc[k][0] in ("S", "W")]
                if cells and all(k < len(pc) and count_val(pc[k]) for k in parts + [T]):
                    eqs.append(set(cells))
    for R in tot_rows:
        others = [r for r in range(len(grid)) if r != R and r not in tot_rows]
        for k in range(1, ncol):
            colv = [grid[r][1][k] if k < len(grid[r][1]) else None for r in others + [R]]
            if not all(count_val(v) for v in colv):
                continue
            # verify on the column itself when fully known is impossible; verify on other fully-known columns
            cells = [(r, k) for r, v in zip(others + [R], colv) if v[0] in ("S", "W")]
            if cells:
                eqs.append(set(cells))
        # verification of the row partition on fully known columns
        good = False
        for k in range(1, ncol):
            colv = [grid[r][1][k] if k < len(grid[r][1]) else None for r in others + [R]]
            if all(v and v[0] == "I" for v in colv):
                good = sum(v[1] for v in colv[:-1]) == colv[-1][1]
                if not good:
                    break
        if not good:
            eqs = [e for e in eqs if not any(r == R for r, _ in e)] if tot_rows else eqs
    # Table 1 style: categorical blocks are exhaustive, so each block's column sums are the population margins
    if hdr and "characteristic" in hdr[0]:
        margins = {"code-positive": POP["code_pos"], "code-negative": POP["admissions"] - POP["code_pos"],
                   "overall": POP["admissions"]}
        mcols = {k: margins[h] for k, h in enumerate(hdr) if h in margins}
        blocks, cur = [], None
        for r, (ln, pc, raw) in enumerate(grid):
            if "n (%)" in raw[0] or all(c is None for c in pc[1:]):
                cur = [] if "n (%)" in raw[0] and "missing" not in raw[0].lower() else None
                if cur is not None:
                    blocks.append(cur)
                continue
            if cur is not None:
                cur.append(r)
        for b in blocks:
            if len(b) < 2:
                continue
            exhaustive = any(all(grid[r][1][k] and grid[r][1][k][0] == "I" for r in b) and
                             sum(grid[r][1][k][1] for r in b) == tot for k, tot in mcols.items())
            if not exhaustive:
                continue
            for k in mcols:
                cells = [(r, k) for r in b if grid[r][1][k] and grid[r][1][k][0] in ("S", "W")]
                if cells and all(count_val(grid[r][1][k]) for r in b):
                    eqs.append(set(cells))
    det = determined(unknown, eqs)
    for (r, k) in sorted(det):
        ln = grid[r][0]
        kind = grid[r][1][k][0]
        found.append({"file": path, "loc": f"line {ln}, column '{t['header'][k]}'", "pattern": "a", "detector": "in_table_total",
                      "status": "recoverable", "small_cell": kind == "S",
                      "how": f"cell in column '{t['header'][k]}' is fixed by the table's own total row/column "
                             f"minus the published cells"})
    return found


# --------------------------------------------------------------------------------------------- percentages
def consistent_counts(p, decimals, n):
    slack = 0.5 * 10 ** (-decimals) + 1e-9
    lo, hi = math.ceil((p - slack) * n / 100 - 1e-9), math.floor((p + slack) * n / 100 + 1e-9)
    return list(range(max(lo, 0), min(hi, n) + 1))


def pct_flag(p, decimals, n):
    """'recoverable' when the percentage fixes a count (or complement) of 1-10 exactly; 'narrowed' when every
    consistent count lies in 1-10 but there is more than one; None otherwise."""
    if not n or n <= 0:
        return None
    K = consistent_counts(p, decimals, n)
    if not K:
        return None
    small = all(1 <= k < FLOOR for k in K)
    comp = all(1 <= n - k < FLOOR for k in K)
    if small or comp:
        return ("recoverable" if len(K) == 1 else "narrowed"), ("numerator" if small else "complement")
    return None


def decimals_of(v):
    s = repr(v)
    if "e" in s:
        return 6
    if "." not in s:
        return 0
    d = len(s.split(".")[1])
    return 2 if d > 6 else d          # float noise such as 62.25000000000001 comes from a 2-decimal value


def shift_flag(p1, d1, p2, d2, n):
    K1, K2 = consistent_counts(p1, d1, n), consistent_counts(p2, d2, n)
    if not K1 or not K2:
        return None
    shifts = {abs(b - a) for a in K1 for b in K2}
    if shifts and all(1 <= x < FLOOR for x in shifts):
        return "recoverable" if len(shifts) == 1 else "narrowed"
    return None


def md_percentages(path, text, t, file_denoms):
    found = []
    hdr = [clean(h) for h in t["header"]]
    col_n = {}
    for k, h in enumerate(hdr):
        m = re.search(r"\(n\s*=\s*([\d,]+)\)", h)
        if m:
            col_n[k] = int(m.group(1).replace(",", ""))
        else:
            key = re.sub(r"\s*\(.*\)$", "", h).strip()
            if key in file_denoms:
                col_n[k] = file_denoms[key]
    n_cols = [k for k, h in enumerate(hdr) if re.fullmatch(r"(n|admissions|subjects|charts|stratum n|population n|"
                                                           r"note-positive admissions|mentions|n_sample)", h.lower())]
    pct_cols = {k for k, h in enumerate(hdr) if "%" in h or "share" in h.lower() or "rate" in h.lower()}
    for ln, cells in t["rows"]:
        pcs = [parse_cell(c) for c in cells]
        row_n = None
        for k in n_cols:
            if k < len(pcs) and pcs[k] and pcs[k][0] == "I":
                row_n = pcs[k][1]
        for k, c in enumerate(pcs):
            raw = cells[k] if k < len(cells) else ""
            arrow = re.fullmatch(r"(\d+(?:\.(\d+))?)%?\s*→\s*(\d+(?:\.(\d+))?)%?", clean(raw))
            if arrow and row_n and k not in n_cols:
                p1, d1, p2, d2 = float(arrow.group(1)), len(arrow.group(2) or ""), float(arrow.group(3)), len(arrow.group(4) or "")
                for side, (pp, dd) in (("left", (p1, d1)), ("right", (p2, d2))):
                    fl = pct_flag(pp, dd, row_n)
                    if fl:
                        found.append({"file": path, "loc": f"line {ln}, column '{hdr[k]}' ({side} of the arrow)",
                                      "pattern": "b", "detector": "md_pct_over_denominator", "status": fl[0],
                                      "which": fl[1], "denominator": row_n,
                                      "how": f"percentage times the row's published n gives a {fl[1]} of 1-10"})
                sh = shift_flag(p1, d1, p2, d2, row_n)
                if sh:
                    found.append({"file": path, "loc": f"line {ln}, column '{hdr[k]}' (arrow pair)", "pattern": "b",
                                  "detector": "pct_shift", "status": sh, "denominator": row_n,
                                  "how": "two percentages over the same published n fix the number of admissions that "
                                         "moved between them to 1-10 (the test of scripts/public_counts.py pins_small_shift)"})
                continue
            if c is None:
                # "<11 (0.3)" style: a hidden count printed beside its percentage
                if re.match(r"^\**<\s*11\*?\**\s*\(", clean(raw)):
                    found.append({"file": path, "loc": f"line {ln}", "pattern": "b", "detector": "md_hidden_with_pct",
                                  "status": "review", "how": f"a <11 cell in column '{hdr[k] if k < len(hdr) else k}' "
                                                             f"carries its percentage beside it"})
                continue
            if k == 0:
                continue
            p = None
            if c[0] == "P":
                p, d = c[1], c[2]
            elif c[0] == "F" and k in pct_cols:
                p, d = c[1], c[2]
            elif c[0] == "I" and k in pct_cols and c[2] is None and k not in n_cols:
                p, d = float(c[1]), 0
            if p is None:
                continue
            # in a 'measure | n | %' table the n is the numerator, not the denominator
            numerator_n = hdr[k].strip() == "%"
            n = col_n.get(k) or (row_n if k not in n_cols and not numerator_n else None)
            if not n:
                continue
            fl = pct_flag(p, d, n)
            if fl:
                found.append({"file": path, "loc": f"line {ln}, column '{hdr[k] if k < len(hdr) else k}'", "pattern": "b", "detector": "md_pct_over_denominator",
                              "status": fl[0], "which": fl[1], "denominator": n,
                              "how": f"percentage in column '{hdr[k] if k < len(hdr) else k}' times the published "
                                     f"denominator ({'column header' if k in col_n else 'row n'}) gives a "
                                     f"{fl[1]} of 1-10"})
    return found


def prose_percentages(path, text):
    found = []
    in_table = False
    for i, ln in enumerate(text.splitlines(), 1):
        if ln.lstrip().startswith("|"):
            continue
        for m in re.finditer(r"(\d+(?:\.(\d+))?)\s*%\s+of\s+(?:the\s+|all\s+|its\s+)?(\d{1,3}(?:,\d{3})+|\d{2,})\b", ln):
            p, d, n = float(m.group(1)), len(m.group(2) or ""), int(m.group(3).replace(",", ""))
            fl = pct_flag(p, d, n)
            if fl:
                found.append({"file": path, "loc": f"line {i}", "pattern": "b", "detector": "prose_pct_of_n",
                              "status": fl[0], "which": fl[1], "denominator": n,
                              "how": f"'p% of N' in prose gives a {fl[1]} of 1-10"})
        for m in re.finditer(r"(?<![\w.,/-])(\d{1,3}(?:,\d{3})+|\d+)\s+(?:of|out of)\s+(?:the\s+)?(\d{1,3}(?:,\d{3})+|\d+)\b(?!\s*(?:files|checks|fields|tests|phases|items|scripts|lines|commits|decisions|references|strata|models|replicates|levels|seeds|keys))", ln):
            k, n = int(m.group(1).replace(",", "")), int(m.group(2).replace(",", ""))
            if n >= FLOOR and 0 <= k <= n and (1 <= k < FLOOR or 1 <= n - k < FLOOR):
                found.append({"file": path, "loc": f"line {i}", "pattern": "c" if 1 <= k < FLOOR else "a",
                              "detector": "prose_k_of_n", "status": "review",
                              "how": "'k of N' in prose where k or N minus k is 1-10 (check the unit)"})
    return found


# --------------------------------------------------------------------------------------------- plain counts
def tokens(s):
    return set(t for t in re.split(r"[^a-z0-9+]+", s.lower()) if t)


def md_plain_counts(path, t):
    found = []
    hdr = [clean(h).lower() for h in t["header"]]
    first = hdr[0] if hdr else ""
    for ln, cells in t["rows"]:
        for k, (h, c) in enumerate(zip(hdr, cells)):
            if k == 0 or not COUNT_HEADER.search(h) or tokens(h) & NOT_COUNT_TOKENS:
                continue
            pc = parse_cell(c)
            if pc and pc[0] == "I" and 1 <= pc[1] < FLOOR:
                found.append({"file": path, "loc": f"line {ln}", "pattern": "c", "detector": "md_count_column",
                              "status": "review", "how": f"integer 1-10 in count column '{t['header'][k]}'"})
    return found


SMALL_PROSE = re.compile(r"(?<![\w.,/#:-])([1-9]|10)\s+(?:(?:more|other|further|additional|distinct|sampled|"
                         r"unique|such|of\s+the|of\s+these|of\s+them)\s+)?(patients?|admissions?|subjects?|"
                         r"charts?|sentences?|units?|notes?|people|persons?|cases?|stays?|encounters?|reports?)\b",
                         re.I)


def prose_plain_counts(path, text):
    found = []
    for i, ln in enumerate(text.splitlines(), 1):
        if ln.lstrip().startswith("|"):
            continue
        for m in SMALL_PROSE.finditer(ln):
            found.append({"file": path, "loc": f"line {i}", "pattern": "c", "detector": "prose_small_count",
                          "status": "review", "how": f"'{m.group(2)}' preceded by a number 1-10 in prose"})
        for m in re.finditer(r"\(\s*(\d{1,2})\s*\)", ln):
            if 1 <= int(m.group(1)) < FLOOR and re.search(r"[A-Za-z]\s*\(\s*\d{1,2}\s*\)", ln[max(0, m.start() - 3):m.end()]):
                pre = ln[max(0, m.start() - 60):m.start()].lower()
                if re.search(r"below floor|not analysable|not analyzable|n\s*=|stratum|charge|race|language", pre):
                    found.append({"file": path, "loc": f"line {i}", "pattern": "c", "detector": "prose_label_count",
                                  "status": "review", "how": "a label followed by a parenthesised number 1-10"})
    return found


# --------------------------------------------------------------------------------------------- JSON walkers
def walk(o, p=()):
    if isinstance(o, dict):
        yield p, o
        for k, v in o.items():
            yield from walk(v, p + (str(k),))
    elif isinstance(o, list):
        yield p, o
        for i, v in enumerate(o):
            yield from walk(v, p + (str(i),))


def is_supp(v):
    return isinstance(v, str) and bool(SUPP_TEXT.match(v.strip()))


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def json_plain_counts(path, d):
    found = []
    for p, o in walk(d):
        if not isinstance(o, dict):
            continue
        for k, v in o.items():
            if not is_int(v) or not (1 <= v < FLOOR):
                continue
            kt = tokens(k)
            ctx = set().union(*[tokens(x) for x in p[-2:]]) if p else set()
            if kt & NOT_COUNT_TOKENS or "/" in k or re.search(r"\.[a-z]{2,4}$", k):
                continue
            if kt & COUNT_KEY or (kt & {"admissions", "subjects", "charts", "sentences", "notes", "units"}):
                found.append({"file": path, "loc": "/".join(p + (k,)), "pattern": "c", "detector": "json_count_key",
                              "status": "review", "how": f"integer 1-10 under count-like key '{k}'"})
            elif ctx & {"counts", "per_stratum", "v3_answers", "answers"} and not kt & NOT_COUNT_TOKENS:
                found.append({"file": path, "loc": "/".join(p + (k,)), "pattern": "c", "detector": "json_count_ctx",
                              "status": "review", "how": f"integer 1-10 in a counts block under '{k}'"})
    return found


PCT_KEY = re.compile(r"(pct|percent|share|_rate$|^rate$|proportion)", re.I)


def json_percentages(path, d):
    """A dict that holds an integer denominator ('n' or *_n / admissions / subjects / charts) and percentage
    fields, at its own level or in child dicts that have no denominator of their own."""
    found = []

    def denom(o):
        for k in ("n", "admissions", "n_charts", "subjects", "denominator", "units_answered", "project_n"):
            if is_int(o.get(k)) and o[k] > 0:
                return k, o[k]
        return None

    def scan(o, p, n, nkey):
        for k, v in o.items():
            if isinstance(v, dict):
                if denom(v):
                    continue
                if any(x in k.lower() for x in ("smd", "ci", "quantile", "weights")):
                    continue
                scan(v, p + (k,), n, nkey)
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                kp = "/".join(p + (k,))
                if PCT_KEY.search(k) or any(PCT_KEY.search(x) for x in p[-1:]) or k == "est":
                    if k in ("lo", "hi") or "minus" in kp or any(x in k.lower() for x in ("smd", "_ci", "width", "wilson")):
                        continue
                    if "smd" in kp.lower() or "_ci" in kp.lower():
                        continue
                    fl = pct_flag(float(v), decimals_of(v), n)
                    if fl:
                        found.append({"file": path, "loc": kp, "pattern": "b", "detector": "json_pct_over_n",
                                      "status": fl[0], "which": fl[1], "denominator": n,
                                      "how": f"percentage times the published denominator '{nkey}' of its block "
                                             f"gives a {fl[1]} of 1-10"})

    for p, o in walk(d):
        if isinstance(o, dict):
            dn = denom(o)
            if dn:
                scan(o, p, dn[1], dn[0])
    # binary per-chart variables summarised as mean/total with max 1 (counts of charts with the item)
    for p, o in walk(d):
        if isinstance(o, dict) and o.get("max") == 1.0 and "total" in o and "mean" in o:
            # find the enclosing n
            n = None
            q = d
            for k in p:
                if isinstance(q, dict) and is_int(q.get("n")):
                    n = q["n"]
                q = q[k] if isinstance(q, dict) else q[int(k)]
            if n and isinstance(o["total"], (int, float)):
                t = int(round(o["total"]))
                if 1 <= t < FLOOR or 1 <= n - t < FLOOR:
                    found.append({"file": path, "loc": "/".join(p) + "/total|mean", "pattern": "b",
                                  "detector": "json_binary_total", "status": "recoverable",
                                  "denominator": n, "which": "numerator" if 1 <= t < FLOOR else "complement",
                                  "how": "a 0/1 per-chart item summarised as total and mean over a published n; "
                                         "the total or n minus the total is 1-10"})
    return found


def json_crosstabs(path, d):
    """dict-of-dicts with 'All' margins, and lists of row dicts with a total row; plus x/n complements."""
    found = []
    for p, o in walk(d):
        if isinstance(o, dict) and "All" in o and all(isinstance(v, dict) for v in o.values()) and len(o) > 1:
            rows = list(o.keys())
            cols = sorted({c for v in o.values() for c in v.keys() if not c.endswith("%")})
            if "All" not in cols:
                continue
            unknown = [(r, c) for r in rows for c in cols if is_supp(o[r].get(c))]
            eqs = []
            for r in rows:
                cells = [(r, c) for c in cols if is_supp(o[r].get(c))]
                if cells:
                    eqs.append(set(cells))
            for c in cols:
                cells = [(r, c) for r in rows if is_supp(o[r].get(c))]
                if cells:
                    eqs.append(set(cells))
            for (r, c) in sorted(determined(unknown, eqs)):
                found.append({"file": path, "loc": "/".join(p + (r, c)), "pattern": "a", "detector": "json_crosstab",
                              "status": "recoverable", "small_cell": o[r][c].startswith("<"),
                              "how": "row and column 'All' margins of the same table minus the published cells"})
            # a percentage of a hidden cell over a published margin
            for r in rows:
                for c, v in o[r].items():
                    if c.endswith("%") and isinstance(v, (int, float)) and is_int(o[r].get("All")):
                        fl = pct_flag(float(v), decimals_of(v), o[r]["All"])
                        if fl:
                            found.append({"file": path, "loc": "/".join(p + (r, c)), "pattern": "b",
                                          "detector": "json_crosstab_pct", "status": fl[0], "which": fl[1],
                                          "denominator": o[r]["All"],
                                          "how": "row percentage over the row's published 'All'"})
        if isinstance(o, dict):
            # {n, x}: x hidden but the complement published elsewhere in the same block is out of scope here;
            # check the published x for a small complement
            if is_int(o.get("n")) and is_int(o.get("x")) and o["n"] >= FLOOR and 1 <= o["n"] - o["x"] < FLOOR:
                found.append({"file": path, "loc": "/".join(p) + "/x", "pattern": "a", "detector": "json_x_complement",
                              "status": "recoverable", "how": "n minus the published x is 1-10"})
            # parts that sum to a published total, one part hidden
            ints = {k: v for k, v in o.items() if is_int(v)}
            hidden = [k for k, v in o.items() if is_supp(v)]
            if len(hidden) == 1 and len(ints) >= 2:
                for tk in ("n", "total", "units_sampled", "units_answered", "All"):
                    if tk in ints:
                        parts = [k for k in ints if k != tk and not tokens(k) & NOT_COUNT_TOKENS]
                        if parts and tokens(hidden[0]) & COUNT_KEY | {hidden[0].lower()} and \
                                all(tokens(k) & {"yes", "no", "unclear"} or k.isupper() for k in parts + hidden):
                            found.append({"file": path, "loc": "/".join(p) + "/" + hidden[0], "pattern": "a",
                                          "detector": "json_parts_of_total", "status": "recoverable",
                                          "how": f"published '{tk}' minus the other published parts of the block"})
            if "n" in ints and isinstance(o.get("rerun_identical"), int) and 1 <= o["n"] - o["rerun_identical"] < FLOOR:
                found.append({"file": path, "loc": "/".join(p) + "/rerun_identical", "pattern": "a",
                              "detector": "json_complement", "status": "recoverable",
                              "how": "published n minus the published identical count is 1-10"})
    return found


# --------------------------------------------------------------------------------------------- strata system
VARS = {"race": "race", "insurance": "insurance", "language": "language", "sex": "gender", "gender": "gender",
        "age": "age_band"}


def norm_label(s):
    s = clean(s).replace("–", "-").replace("—", "-")
    s = re.sub(r"\s*[†‡*]+$", "", s).strip()
    s = re.sub(r"\s+", " ", s).upper()
    s = {"MISSING": "(MISSING)", "FEMALE": "F", "MALE": "M"}.get(s, s)
    return s


def var_of(text):
    t = text.lower()
    for k, v in VARS.items():
        if re.search(rf"\b{k}", t):
            return v
    return None


def collect_strata(docs):
    """Gather per (variable, stratum): values of A, B, C, D, n, code+ (A+C), code- (B+D), recovery share
    (B/(A+B)) and corroboration share (A/(A+C)), with the files that publish or hide each."""
    pub = defaultdict(lambda: defaultdict(dict))      # pub[(var, s)][field][file] = int | 'S' | 'W' | share tuple
    for path, text in docs.items():
        if path.endswith(".json") and path.endswith("aim1c_level1.json"):
            d = json.loads(text)
            for var, rows in d["strata"].items():
                for r in rows:
                    key = (var, norm_label(r["stratum"]))
                    for c in "ABCD":
                        v = r[c]
                        pub[key][c][path] = v if is_int(v) else ("W" if str(v).startswith("w") else "S")
                    if is_int(r.get("mech", {}).get("n")):
                        pub[key]["n"][path] = r["mech"]["n"]
                    if isinstance(r.get("recovery_share_pct"), (int, float)):
                        pub[key]["rec"][path] = (r["recovery_share_pct"], decimals_of(r["recovery_share_pct"]))
                    if isinstance(r.get("corroboration_share_pct"), (int, float)):
                        pub[key]["cor"][path] = (r["corroboration_share_pct"], decimals_of(r["corroboration_share_pct"]))
            continue
        if not path.endswith(".md"):
            continue
        # prose lists of the code-/note+ cell: "**Analysable (race, code-/note+ >= 11):** WHITE (14785), ..."
        for i, ln in enumerate(text.splitlines(), 1):
            m = re.match(r"^\*\*(?:NOT )?[Aa]nalysable \(?(\w+)?.*?\*\*\s*(.*)$", ln)
            if m and "code" in ln:
                v = var_of(m.group(1) or "")
                for lab, num in re.findall(r"([A-Z][A-Za-z /\-]+?) \((\d[\d,]*)\)", m.group(2)):
                    if v:
                        pub[(v, norm_label(lab))]["B"][f"{path}:{i}"] = int(num.replace(",", ""))
            elif re.match(r"^\*\*NOT analysable", ln):
                for lab, num in re.findall(r"([A-Z][A-Za-z /\-]+?) \((\d[\d,]*)\)", ln.split("**")[-1]):
                    for v in ("insurance", "race", "language"):
                        if (v, norm_label(lab)) in pub:
                            pub[(v, norm_label(lab))]["B"][f"{path}:{i}"] = int(num.replace(",", ""))
        for t in md_tables(text):
            hdr = [clean(h).lower() for h in t["header"]]
            first = hdr[0] if hdr else ""
            if first in ("definition", "version", "cell", "variant", "analysis"):
                continue
            cmap = {}
            for k, h in enumerate(hdr):
                hh = h.replace("−", "-")
                if re.match(r"^a\b|code\+/note\+", hh):
                    cmap[k] = "A"
                elif re.match(r"^b\b|code-/note\+", hh):
                    cmap[k] = "B"
                elif re.match(r"^c\b|code\+/note-", hh):
                    cmap[k] = "C"
                elif re.match(r"^d\b|code-/note-", hh) and "≥" not in hh:
                    cmap[k] = "D"
                elif hh == "code-positive":
                    cmap[k] = "AC"
                elif hh == "code-negative":
                    cmap[k] = "BD"
                elif hh == "overall" and "characteristic" in first:
                    cmap[k] = "n"
                elif hh == "n" and any("available" in x for x in hdr):
                    cmap[k] = "n"
                elif hh.startswith("recovery") and "%" in hh and "571.9" not in hh:
                    cmap[k] = "rec"
                elif hh.startswith("corroboration") and "%" in hh:
                    cmap[k] = "cor"
            if not cmap or (set(cmap.values()) & {"A", "B", "C", "D", "AC", "BD", "n", "rec", "cor"}) == set():
                continue
            var = var_of(first) or var_of(t["heading"])
            block_var = var
            for ln, cells in t["rows"]:
                lab = cells[0] if cells else ""
                if "characteristic" in first and not lab.startswith(" ") and "n (%)" in lab:
                    block_var = var_of(lab)
                    continue
                v = block_var if "characteristic" in first else var
                if not v:
                    continue
                key = (v, norm_label(lab))
                for k, f in cmap.items():
                    if k >= len(cells):
                        continue
                    c = cells[k]
                    if f in ("rec", "cor"):
                        m = re.match(r"^\**\s*(\d+(?:\.(\d+))?)", clean(c))
                        if m:
                            pub[key][f][f"{path}:{ln}"] = (float(m.group(1)), len(m.group(2) or ""))
                        continue
                    pc = parse_cell(c)
                    if pc is None:
                        continue
                    pub[key][f][f"{path}:{ln}"] = pc[1] if pc[0] == "I" else pc[0]
    return pub


def solve_strata(pub):
    """Per variable: unknown cells among A-D of every stratum. Equations: the stratum n (A+B+C+D), Table 1's
    code-positive (A+C) and code-negative (B+D), copies of a cell published elsewhere, the recovery share
    B/(A+B) and corroboration share A/(A+C) (rounding intervals), and - when the strata are exhaustive (their
    n sum to the population) - the column totals of the primary 2x2. Propagates until nothing changes.
    Returns findings naming each place a hidden cell is written and the sources used."""
    findings = []
    byvar = defaultdict(list)
    for (var, s) in pub:
        byvar[var].append(s)
    for var, strata in byvar.items():
        vals, used, hidden_at, nk = {}, defaultdict(set), defaultdict(list), {}
        for s in strata:
            fields = pub[(var, s)]
            for f in ("A", "B", "C", "D", "n", "AC", "BD"):
                for where, v in fields.get(f, {}).items():
                    if is_int(v):
                        if f in "ABCD":
                            vals.setdefault((s, f), v)
                            used[(s, f)].add(where.split(":")[0])
                        else:
                            nk.setdefault((s, f), (v, set()))[1].add(where.split(":")[0])
                    else:
                        hidden_at[(s, f)].append(where)
        if not any(k[1] in "ABCD" for k in hidden_at) and not any(k[1] in ("AC", "BD") for k in hidden_at):
            continue
        ns = [nk.get((s, "n"), (None,))[0] for s in strata]
        exhaustive = all(n is not None for n in ns) and sum(ns) == POP["admissions"]
        changed = True
        while changed:
            changed = False
            eqs = []
            for s in strata:
                for f, fs in (("n", "ABCD"), ("AC", "AC"), ("BD", "BD")):
                    if (s, f) in nk:
                        eqs.append(([(s, x) for x in fs], nk[(s, f)][0], nk[(s, f)][1]))
            if exhaustive:
                for c in "ABCD":
                    eqs.append(([(s, c) for s in strata], CELL_TOT[c], {"population 2x2 (primary definition)"}))
            for cells, tot, sset in eqs:
                miss = [k for k in cells if k not in vals]
                if len(miss) == 1:
                    vals[miss[0]] = tot - sum(vals[k] for k in cells if k != miss[0])
                    used[miss[0]] |= set(sset) | set().union(*[used[k] for k in cells if k != miss[0]])
                    changed = True
            for s in strata:
                fields = pub[(var, s)]
                for share, (num, oth) in (("rec", ("B", "A")), ("cor", ("A", "C"))):
                    for where, (p, d) in fields.get(share, {}).items():
                        a, b = vals.get((s, num)), vals.get((s, oth))
                        h = 0.5 * 10 ** -d
                        ks = []
                        if a is not None and b is None and p - h > 0:
                            lo, hi = a * 100 / (p + h) - a, a * 100 / (p - h) - a
                            ks, tgt = list(range(math.ceil(lo - 1e-9), math.floor(hi + 1e-9) + 1)), (s, oth)
                        elif b is not None and a is None and p + h < 100:
                            lo, hi = b * (p - h) / (100 - (p - h)), b * (p + h) / (100 - (p + h))
                            ks, tgt = list(range(math.ceil(lo - 1e-9), math.floor(hi + 1e-9) + 1)), (s, num)
                        if len(ks) == 1:
                            vals[tgt] = ks[0]
                            used[tgt] |= {where.split(":")[0]} | used[(s, num if tgt[1] == oth else oth)]
                            changed = True
        for (s, f), wheres in hidden_at.items():
            parts = f if f in ("AC", "BD") else (f if f in "ABCD" else None)
            if parts is None or not all((s, x) in vals for x in parts):
                continue
            src = set().union(*[used[(s, x)] for x in parts])
            for where in wheres:
                fn = where.split(":")[0]
                findings.append({"file": fn, "loc": f"line {where.split(':')[1]}" if ":" in where else f"strata/{var}/{s}/{f}",
                                 "pattern": "a", "detector": "strata_cross_file", "status": "recoverable",
                                 "variable": var, "stratum": s, "cell": f,
                                 "small_cell": pub[(var, s)][f][where] == "S",
                                 "sources": sorted(src - {fn}) or sorted(src),
                                 "how": f"{var} stratum '{s}', {'cell ' + f if len(f) == 1 else ('code-positive' if f == 'AC' else 'code-negative') + ' count'}: "
                                        f"fixed by the stratum total and the other cells or shares published in the "
                                        f"listed sources" + (" (with the 2x2 column totals)" if exhaustive else "")})
    return findings


# --------------------------------------------------------------------------------------------- targeted checks
def targeted(docs):
    """Before/after pairs that the generic detectors cannot see."""
    out = []
    # F-01: revised minus current allocation (and N_pop / revised weight) in the 571.9 sensitivity
    for path in ("docs/sensitivity_5719.md",):
        text = docs.get(path, "")
        for t in md_tables(text):
            hdr = [clean(h).lower() for h in t["header"]]
            if "current n" in hdr and "revised n" in hdr:
                ci, ri = hdr.index("current n"), hdr.index("revised n")
                for ln, cells in t["rows"]:
                    a, b = parse_cell(cells[ci]), parse_cell(cells[ri])
                    if a and b and a[0] == b[0] == "I" and 1 <= abs(a[1] - b[1]) < FLOOR:
                        out.append({"file": path, "loc": f"line {ln}", "pattern": "a", "detector": "before_after",
                                    "status": "recoverable", "how": "revised n minus current n in the same row gives "
                                    "the sampled-chart move written as a 1-10 range; the revised weight divided into "
                                    "the public cell total gives the revised n as well"})
    p = "docs/run_2026-09-19/results/sens_5719.json"
    if p in docs:
        d = json.loads(docs[p])
        s = d.get("sample", {})
        ra, cw, rw = s.get("revised_allocation_if_dropped", {}), s.get("current_weights", {}), s.get("revised_weights_if_dropped", {})
        for cell, n2 in ra.items():
            if is_int(n2) and isinstance(cw.get(cell), (int, float)):
                pop = {"code+/note+": 5027, "code-/note+": 22799, "code+/note-": 713, "code-/note-": 345453}[cell]
                n1 = round(pop / cw[cell])
                if 1 <= abs(n1 - n2) < FLOOR:
                    out.append({"file": p, "loc": f"sample/revised_allocation_if_dropped/{cell}", "pattern": "a",
                                "detector": "before_after", "status": "recoverable",
                                "how": "public cell total divided by the current weight gives the current n; minus the "
                                       "revised n gives the move written as a 1-10 range"})
            if isinstance(rw.get(cell), (int, float)) and is_supp(s.get("C_to_D")):
                out.append({"file": p, "loc": f"sample/revised_weights_if_dropped/{cell}", "pattern": "a",
                            "detector": "before_after", "status": "recoverable" if cell == "code+/note-" else "review",
                            "how": "the 571.9-removed cell total divided by the revised weight gives the revised n"})
    # cap sweep: admissions reaching a cap minus admissions exceeding it = admissions with exactly 'cap' sentences
    p = "docs/run_2026-11-10/results/diag_cap_sweep.json"
    if p in docs:
        d = json.loads(docs[p])
        rows = d["rows"]
        reach = {(r["stratum"]): (i, r) for i, r in enumerate(rows) if r["metric"].startswith("admissions reaching cap") and r["metric"].endswith(", n")}
        exc = {(r["stratum"]): (i, r) for i, r in enumerate(rows) if r["metric"].startswith("admissions exceeding cap") and r["metric"].endswith(", n")}
        for s, (i, r) in reach.items():
            if s not in exc:
                continue
            j, e = exc[s]
            for c in d["caps"]:
                a, b = r.get(c), e.get(c)
                if is_int(a) and is_int(b) and 1 <= a - b < FLOOR:
                    out.append({"file": p, "loc": f"rows/{i}/{c} and rows/{j}/{c} (stratum {s}; the % rows beside them too)",
                                "pattern": "a", "detector": "nested_difference", "status": "recoverable",
                                "how": "admissions reaching the cap minus admissions exceeding it (same stratum, same cap) "
                                       "is the count of admissions with exactly that many sentences, 1-10; the project's "
                                       "own rule withholds such a pair elsewhere in the same table"})
    # unclear audit: the tables share margins (old-prompt answer totals, new-prompt answer totals), so they are
    # solved together. Every table covers the same pilot sentences (checked on the published margins).
    p = "docs/run_2026-11-10/results/diag_unclear_audit.json"
    if p in docs:
        tabs = json.loads(docs[p])["tables"]
        ans = ("NO", "UNCLEAR", "YES")
        cells = {}
        for tn, t in tabs.items():
            if "All" not in t:
                continue
            for r, row in t.items():
                for c in ans + ("All",):
                    if c in row:
                        cells[(tn, r, c)] = row[c]
        eqs = []
        for tn, t in tabs.items():
            if "All" not in t:
                continue
            rows = [r for r in t if r != "All"]
            for r in list(t):
                eqs.append(({(tn, r, c): 1 for c in ans} | {(tn, r, "All"): -1}))
            for c in ans + ("All",):
                eqs.append(({(tn, r, c): 1 for r in rows} | {(tn, "All", c): -1}))
        oldnew = "gemma old prompt (rows) vs new prompt (columns)"
        gq = "gemma (rows) vs qwen (columns), both on the OLD prompt"
        for tn in tabs:
            if tn.endswith("x old-prompt answer"):
                for r in ans + ("All",):
                    eqs.append({(tn, "All", r): 1, (oldnew, r if r != "All" else "All", "All"): -1})
                    eqs.append({(tn, "All", r): 1, (gq, r if r != "All" else "All", "All"): -1})
            if tn.endswith("x NEW-prompt answer"):
                for c in ans + ("All",):
                    eqs.append({(tn, "All", c): 1, (oldnew, "All", c): -1})
        mt_old, mt_new = "model-assigned topic x old-prompt answer", "model-assigned topic x NEW-prompt answer"
        if mt_old in tabs and mt_new in tabs:          # the same sentences, so each topic's row total is shared
            for r in tabs[mt_old]:
                if r in tabs[mt_new]:
                    eqs.append({(mt_old, r, "All"): 1, (mt_new, r, "All"): -1})
        unknown = sorted(k for k, v in cells.items() if is_supp(v))
        uidx = {u: i for i, u in enumerate(unknown)}
        rowsM = []
        for e in eqs:
            vec = np.zeros(len(unknown))
            if any(k not in cells for k in e):
                continue
            for k, co in e.items():
                if k in uidx:
                    vec[uidx[k]] += co
            if vec.any():
                rowsM.append(vec)
        M = np.array(rowsM)
        base = np.linalg.matrix_rank(M)
        for u, i in uidx.items():
            e = np.zeros((1, len(unknown)))
            e[0, i] = 1
            if np.linalg.matrix_rank(np.vstack([M, e])) == base:
                out.append({"file": p, "loc": f"tables/{u[0]}/{u[1]}/{u[2]}", "pattern": "a",
                            "detector": "linked_crosstabs", "status": "recoverable",
                            "small_cell": cells[u].startswith("<"),
                            "how": "the tables in this file share their answer margins (old-prompt totals, new-prompt "
                                   "totals); solving the row and column sums of all tables together fixes this cell"})
    # availability windows: the same stratum and analyte under two windows, over the same published n
    p = "docs/run_2026-09-19/results/avail_windows.json"
    if p in docs:
        w = json.loads(docs[p])["windows"]
        keys = list(w)
        if len(keys) == 2:
            a_, b_ = w[keys[0]], w[keys[1]]
            for var in [k for k in a_ if k.startswith("by_")]:
                for s, blk in a_[var].items():
                    blk2 = b_.get(var, {}).get(s)
                    if not blk2 or not is_int(blk.get("n")) or blk.get("n") != blk2.get("n"):
                        continue
                    for an, v in blk.items():
                        if isinstance(v, dict) and "pct" in v and isinstance(blk2.get(an), dict):
                            p1, p2 = v["pct"], blk2[an]["pct"]
                            if not all(isinstance(x, (int, float)) for x in (p1, p2)):
                                continue
                            sh = shift_flag(p1, decimals_of(p1), p2, decimals_of(p2), blk["n"])
                            if sh:
                                out.append({"file": p, "loc": f"windows/*/{var}/{s}/{an}/pct (both windows)", "pattern": "b",
                                            "detector": "pct_shift", "status": sh, "denominator": blk["n"],
                                            "how": "the two windows' percentages over the same published stratum n fix the "
                                                   "number of admissions gained by widening the window to 1-10"})
    # fib4 sensitivity 2: computable x withheld but its three parts are published
    p = "docs/run_2026-11-10/results/fib4_by_cell.json"
    if p in docs:
        d = json.loads(docs[p])
        for an, cells in d["analyses"].items():
            prim = d["analyses"]["primary_first_result"]
            for c, blk in cells.items():
                comp = blk.get("computable", {})
                parts = [blk.get(k, {}).get("x") for k in ("below_low_cutoff", "indeterminate", "above_2_67")]
                if is_supp(comp.get("x")) and all(is_int(x) for x in parts):
                    out.append({"file": p, "loc": f"analyses/{an}/{c}/computable/x", "pattern": "a",
                                "detector": "parts_sum", "status": "recoverable",
                                "how": "the three FIB-4 category counts published below sum to the withheld computable "
                                       "count, whose difference from the primary analysis' published count is the "
                                       "1-10 figure the withholding protects"})
    return out


# --------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--overlay", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=ROOT / "docs/run_2026-12-18b/results/phase7_sweep_findings.json")
    a = ap.parse_args()
    overlay = (ROOT / a.overlay) if a.overlay and not a.overlay.is_absolute() else a.overlay
    paths = tracked()
    docs = {p: read(p, overlay) for p in paths}
    findings = []
    for p, text in docs.items():
        if p.endswith(".md"):
            file_denoms = {}
            for t in md_tables(text):
                for h in t["header"]:
                    m = re.match(r"^(.*?)\s*\(n\s*=\s*([\d,]+)\)", clean(h))
                    if m:
                        file_denoms[m.group(1).strip()] = int(m.group(2).replace(",", ""))
            for t in md_tables(text):
                findings += in_table_recovery(p, t)
                findings += md_percentages(p, text, t, file_denoms)
                findings += md_plain_counts(p, t)
            findings += prose_percentages(p, text)
            findings += prose_plain_counts(p, text)
        elif p.endswith(".json"):
            try:
                d = json.loads(text)
            except json.JSONDecodeError:
                continue
            findings += json_plain_counts(p, d)
            findings += json_percentages(p, d)
            findings += json_crosstabs(p, d)
    findings += solve_strata(collect_strata(docs))
    findings += targeted(docs)
    # de-duplicate
    seen, uniq = set(), []
    for f in findings:
        k = (f["file"], f["loc"], f["detector"], f.get("cell"))
        if k not in seen:
            seen.add(k)
            uniq.append(f)
    for f in uniq:
        f.pop("denominator", None) if f.get("pattern") != "b" else None
    a.out.parent.mkdir(parents=True, exist_ok=True)
    summary = defaultdict(int)
    for f in uniq:
        summary[(f["pattern"], f["detector"], f["status"])] += 1
    a.out.write_text(json.dumps({"overlay": str(a.overlay) if a.overlay else None, "files_scanned": len(paths),
                                 "n_findings": len(uniq),
                                 "by_pattern_detector_status": [["|".join(k), v] for k, v in sorted(summary.items())],   # pairs, so the gate does not read "k_of_n" keys as counts
                                 "findings": uniq}, indent=1, ensure_ascii=False))
    print(f"scanned {len(paths)} tracked files; {len(uniq)} leads")
    for k, v in sorted(summary.items()):
        print("  ", "|".join(k), v)


if __name__ == "__main__":
    main()
