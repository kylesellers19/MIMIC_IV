# Phase 9: R24–R27 through `scripts/verify_citations.py` (run_2026-12-18b)

**How it was run.**
- `docs/run_2026-12-18b/scripts/phase9_verify_r24_r27.py` imports the verifier unchanged. It points the verifier at a copy of the registry holding R24–R27 only, and redirects every output to this run's folder:
  - `results/phase9_verified_r24_r27.md`
  - `results/phase9_unresolved_r24_r27.md`
  - `results/phase9_citations_r24_r27.json`
- Raw API responses went to the untracked `data/processed/run_2026-12-18b_scratch/citations/`.
- No tracked file was written. `git status` shows the verifier's three tracked outputs unchanged (copies had been set aside first). `docs/references/registry.yaml` was not edited today; it still carries yesterday's uncommitted R24–R27 rows with `status: unverified`.
- Only citation strings left the machine.
- The two abstracts below were fetched from PubMed E-utilities (`efetch`, by PMID) after the verifier had run.

## What the verifier reported, and what that means

| id | verifier's result | matched record (fields from the API response) | does the record match the brief? |
| --- | --- | --- | --- |
| R24 Chen et al., medRxiv | **unresolved** | none. PubMed by author and year gave 26,025 results; Crossref gave 4 candidates passing its filter, none on the topic | — |
| R25 Suenghataiphorn et al. | **verified**, lower confidence (Crossref, author + year + keywords; PMID added via PubMed by DOI) | Suenghataiphorn T, Boonpiraks K, Prasitsumrit V, Kulthamrongsri N, Danpanichkul P. *Evaluating a large language model for identifying key comorbidities in discharge summaries of patients with obesity: a comparative validation study against ICD codes using MIMIC-IV.* Int J Obes (Lond), 2026 (online 8 Jul). DOI 10.1038/s41366-026-02145-9; PMID 42420600 | yes: journal, date, MIMIC-IV, LLM and 350 discharge summaries all agree |
| R26 Yardeni et al. | **verified**, lower confidence (PubMed, author + year + journal; one candidate) | Yardeni D, Liu J, Mukherjee P, … Summers RM, Rotman Y. *Automated Deep Learning Detection of Hepatic Steatosis on Noncontrast Computed Tomography Scans and Discrepancy With Scan Reports.* Clin Gastroenterol Hepatol, 2026 (online 21 Jul). DOI 10.1016/j.cgh.2026.07.009; PMID 42480641; PMCID PMC13550851 | yes: journal, date, deep learning and 3,646 CT scans all agree |
| R27 Priya et al., Nat Commun | **verified by the script, but the record is a different paper** (Crossref, author + year + keywords) | Priya R, Horbach J, Karmakar S. *Tunable yielding and emergent rheology in amorphous solids with active particle doping.* Nat Commun 17, 2026. DOI 10.1038/s41467-026-75709-y | **no.** A physics paper, not Mayo Clinic disease subtypes. The lower-confidence rule (a single candidate after a keyword filter) accepted a wrong record. **R27 is not confirmed** |

**Lower confidence.** The verifier marks R25 and R26 this way because the registry gave neither a title nor an identifier. Its own report asks Kyle to check such entries before they go in a manuscript.

**Two follow-ups for the registry** (left for Kyle, under `references` in `DECISIONS.yaml`):
- R27 needs a DOI or PMID before it can be looked up directly.
- R24 needs the medRxiv DOI.

## One line each: what it would be cited for, and where in the introduction

Nothing here goes beyond the verified fields and the abstract.

- **R25.** Its abstract reports an LLM run on 350 MIMIC-IV discharge summaries to find four comorbidities, compared with ICD-9/10 codes and with manual review of all 350. It would be cited in the introduction's paragraph on prior note-versus-code comparisons in MIMIC-IV, as recent work comparing note-derived and coded comorbidity in the same database (for comorbidities other than steatosis).
- **R26.** Its abstract reports that, of 480 noncontrast CT scans with steatosis on automated attenuation measurement, radiologists reported it in 157 (32.7%). It would be cited in the introduction's paragraph on under-recognition of hepatic steatosis, as evidence that imaging-detectable steatosis often goes unreported, which bears on what a note-based phenotype can capture.
- **R24.** Not confirmed; no line.
- **R27.** Not confirmed (wrong record); no line.

The introduction itself is not in the repository (`docs/` has a methods draft and a results skeleton only), so "where" names the kind of paragraph, not a line.
