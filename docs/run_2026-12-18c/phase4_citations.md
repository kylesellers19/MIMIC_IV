# Phase 4: the citation verifier (run_2026-12-18c)

## 4.1 Why R27 was "verified" against an unrelated paper, and the tightened rule

**The cause.** The registry entry for R27 held surname (Priya), year (2026) and journal (Nat Commun). It held no title, DOI, PMID or keywords.
- PubMed's author route returned 2 results, so it rejected the entry correctly.
- The Crossref author route (`try_crossref_author`) asked for 5 relevance-ranked rows. It accepted the one row whose first author, year and journal matched.
- With an empty keyword list, its keyword filter was always true. "Exactly one of the top five" was taken to mean "the only one".
- A unique row in a truncated page is not a unique paper. The same weakness let R25 through; that match happened to be the right paper.

**The rule now** (`scripts/verify_citations.py`, `strict_failures`):
- Whatever route finds a record, it is accepted only when the record's **first author, year, journal and title** all agree with what the registry states.
- A field the registry does not state cannot agree. So an entry without a title or a journal is never verified; it is listed with the record that was found and the reason it was rejected.
- Identifier routes are held to the same rule.

**Tests.** `tests/test_verify_citations_c.py`, 5 tests with the services faked:
- the R27 case: the old route still finds the wrong paper, and the strict rule refuses it;
- all four fields have to agree;
- a missing registry field is a failure;
- a resolving DOI alone is not enough;
- a candidate DOI is reported but never accepted.

**Other changes.**
- `--out-dir` and `--raw-dir` options; the tracked defaults were not used.
- Crossref date fields (posted, published-online, issued) are kept, so dates can be compared.

## 4.2 Whole registry under the strict rule

**Result: 4 of 28 entries verified:** R02, R03, R04, R05, the four whose registry entries state a title and a journal. 24 are unresolved.

**Where the outputs are.** `results/citations/` holds `verified_references.md`, `unresolved.md` and `citations.json`. The status comparison is `results/phase4_citation_status.json`. The tracked reference files are unchanged: `docs/references/verified_references.md`, `unresolved.md` and both runs' `citations.json`.

**Status changes (20).** "Before" is the last full run (10 November, R01–R23), or run (b) Phase 9 for R24–R27.

| entry | before | after | reason under the strict rule |
| --- | --- | --- | --- |
| R01_hagstrom_2021 | verified (PubMed by PMID) | **unresolved** | title not stated in registry |
| R06_quan_2005 | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R07_charlson_1987 | verified (PubMed by author+year+keywords (unique candidate; lower confidence)) | **unresolved** | journal not stated in registry; title not stated in registry |
| R08_vacs_steatosis_nlp_2024 | verified (PubMed by PMID) | **unresolved** | title not stated in registry |
| R09_alsentzer_2019_bio_clinicalbert | verified (Crossref by DOI) | **unresolved** | journal not stated in registry; title not stated in registry |
| R10_li_2022_clinical_longformer | verified (Crossref by DOI) | **unresolved** | journal not stated in registry; title not stated in registry |
| R11_johnson_2023_mimic_iv | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R13_collins_2024_tripod_ai | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R14_gallifant_2025_tripod_llm | verified (PubMed by DOI) | **unresolved** | title not stated in registry |
| R15_miao_2025_mi_claim_gen | verified (PubMed by DOI) | **unresolved** | title not stated in registry |
| R17_vong_2025_incidental_steatosis_llm | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R18_john_2025_masld_nlp_valid | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R19_van_vleck_2019_nlp_nafld | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R20_wiest_2024_privacy_preserving_llm | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R21_mukherjee_2023_vicuna_radiology | verified (PubMed by author+year+journal (unique candidate; lower confidence)) | **unresolved** | title not stated in registry |
| R23_egami_2023_imperfect_surrogates | verified (Crossref by author+year+keywords (unique candidate; lower confidence)) | **unresolved** | journal not stated in registry; title not stated in registry |
| R25_suenghataiphorn_2026_llm_mimic_iv_discharge | verified in run (b) Phase 9 (Crossref by author+year+keywords (unique candidate; lower confidence)); registry status unverified | **unresolved** | title not stated in registry |
| R26_yardeni_2026_deep_learning_ct | verified in run (b) Phase 9 (PubMed by author+year+journal (unique candidate; lower confidence)); registry status unverified | **unresolved** | title not stated in registry |
| R27_priya_2026_mayo_subtypes | verified in run (b) Phase 9 (Crossref by author+year+keywords (unique candidate; lower confidence)); registry status unverified | **unresolved** | title not stated in registry |
| R28_chung_2013_variance_prior | not in registry | **unresolved** | journal not stated in registry; title not stated in registry |

**Draft lines that cite an entry that is no longer verified (14 lines).** The search ran over:
- the methods draft;
- the results skeleton;
- the (q) methods draft;
- the Aim 1a results draft.

A line is listed when it has the entry's surname, or the name the drafts use for the tool or guideline. Methods `:381` is the reference-notes paragraph. **No citation was edited.**

| file | line | entries |
| --- | --: | --- |
| `docs/manuscript_methods_draft.md` | 11 | R11, R12 |
| `docs/manuscript_methods_draft.md` | 67 | R01 |
| `docs/manuscript_methods_draft.md` | 75 | R08 |
| `docs/manuscript_methods_draft.md` | 186 | R06, R07 |
| `docs/manuscript_methods_draft.md` | 231 | R09 |
| `docs/manuscript_methods_draft.md` | 279 | R09, R10 |
| `docs/manuscript_methods_draft.md` | 281 | R09 |
| `docs/manuscript_methods_draft.md` | 334 | R09 |
| `docs/manuscript_methods_draft.md` | 335 | R09 |
| `docs/manuscript_methods_draft.md` | 381 | R01, R06, R07, R08, R09, R10, R11, R12, R13 |
| `docs/manuscript_results_skeleton.md` | 283 | R09 |
| `docs/run_2026-12-18b/methods_p_q_DRAFT.md` | 53 | R28 |
| `docs/run_2026-12-18b/methods_p_q_DRAFT.md` | 77 | R28 |
| `docs/run_2026-12-18b/methods_p_q_DRAFT.md` | 110 | R28 |

## 4.3 R24 and R27 by the DOIs given

Both DOIs are recorded in the registry as `candidate_doi`, with their secondary-source note. The `doi` field, which is a claim, stays empty. Both resolve in both services; the medRxiv prefix `10.64898` resolves in PubMed and Crossref.

| entry | DOI | first author (publisher record) | date (publisher record) | title (publisher record) | brief |
| --- | --- | --- | --- | --- | --- |
| R24 | `10.64898/2026.09.26.26364078` | Chen Yuanhan | posted 2026-10-2 (openRxiv, posted-content) | Improving MASLD Identification in Patients with T2D: A Computable Phenotype Framework Integrating Structured Data and Clinical Notes | Chen et al., medRxiv, 2 Oct 2026, rule-based notes-plus-structured phenotype, 240 charts reviewed |
| R27 | `10.1038/s41467-026-77410-6` | Priya Tahmina Sultana | online 2026-9-2 (Nature Communications) | Subtyping metabolic dysfunction-associated steatotic liver disease using electronic health record-linked genomic cohorts reveals diverse etiologies and progression | Priya et al., Nat Commun, 2 Sep 2026, Mayo Clinic subtypes |

**What the records confirm.**
- **Author and date:** the publisher records agree with the briefs (surname; 2 Oct 2026 posting; 2 Sep 2026 online).
- **Title:** neither brief states a title, so there is no claimed title for the record to confirm.
- **Not checked:** "240 charts reviewed" and "Mayo Clinic" (the metadata hold neither).

**Status.** Both stay candidates, unresolved under the strict rule. To make either verifiable, a person checks the paper, moves `candidate_doi` to `doi`, and writes its title and journal (or "medRxiv") into the registry from the paper itself. If the title were copied from the same API response, the check would agree with itself and prove nothing.

## 4.4 The paper the (q) text cites

The plan cites "Chung et al. 2013" (`docs/analysis_plan_prespecified.md:158`, amendment (q)), and so does `methods_p_q_DRAFT.md`.

**Registry entry R28** gives what the plan gives: surname and year. The keyword "prior" comes from the citing sentence. No title or journal was supplied from memory.

**Result: unresolved.** The verifier listed its candidates in `results/citations/unresolved.md`. A person adds the title and journal from the paper.
