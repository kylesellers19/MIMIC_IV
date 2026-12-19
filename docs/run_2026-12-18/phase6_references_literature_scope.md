# Phase 6 — references, literature and scope (run_2026-12-18)

Options only; no preferred answer. Nothing was looked up on the network for this page and the citation verifier was not run. The checklist reconciliation (item 4) is a separate file: `docs/run_2026-12-18/phase6_tripod_reconciliation.md`.

## 1. R12, R16 and R22 — the three references the verifier cannot confirm

`scripts/verify_citations.py` accepts a reference only from a PubMed or Crossref record. None of these three is in either index, so no rerun can change the result. Each needs a decision of a different kind.

### R12 · MIMIC-IV-Note v2.2

- **What it is.** A PhysioNet data resource, not a paper. Tried on 11 November: the candidate DOI `10.13026/1n74-ne17` returned nothing from PubMed and HTTP 404 from Crossref (`docs/references/unresolved.md:5-13`).
- **Seen on 2026-12-18.** The resource's own PhysioNet page was opened for Phase 7 through an automated page reader. It shows a "please cite" text for version 2.2 and the same DOI, `10.13026/1n74-ne17`. So the citation form exists and the DOI is the provider's; it is simply not in the two indexes the verifier uses. Nothing from that page was written into the registry.
- **Claim it supports.** That the note corpus is MIMIC-IV-Note v2.2. Stated at `docs/manuscript_methods_draft.md:11` (which carries the words "MIMIC-IV-Note citation unverified"), `README.md:138`, `docs/note_coverage.md:1` and `:42`, and `docs/reference_standard.md:5`.

| option | what it involves | what it changes |
| --- | --- | --- |
| Accept with a non-indexed citation form | A dataset citation: creators, title, version, publisher (PhysioNet), year, DOI. A person copies each field from the resource's own page; the registry holds no year or title for it. The entry is marked as accepted outside the verifier's rule. | The registry gains a class of entry that is true by inspection, not by API. Methods `:11` loses "citation unverified". |
| Replace with an indexed equivalent | Cite the verified MIMIC-IV paper (R11, Johnson et al. 2023, *Sci Data*) for the database and name the note module and version in the text only. A person first checks that the paper covers the note module. | No unverifiable entry remains. The note module itself has no reference entry. PhysioNet resources ask to be cited in a stated form; whether text-only naming meets that is on the resource page and was not checked here. |
| Drop the claim | Not available in substance: the data source has to be named. | — |

### R16 · PhysioNet, "Use of MIMIC data with large language models and online services", 24 Sep 2025

- **What it is.** A news post on the data provider's site, with no author, DOI or PMID. The URL in the protocol was never fetched, by the verifier or by this run (`docs/references/unresolved.md:15-23`).
- **Claim it supports.** One sentence, `docs/llm_review_protocol.md:37`: the local-only rule "Follows PhysioNet's 24 Sep 2025 guidance, which strongly recommends locally deployed LLMs."

| option | what it involves | what it changes |
| --- | --- | --- |
| Accept with a non-indexed citation form | A web citation: organisation, title, date, URL, date accessed. A person opens the page, confirms the title, the date and that it says what `:37` says, and records the access date. | The sentence stands as written. The registry gains an entry accepted by inspection. |
| Replace with an indexed equivalent | R20 (Wiest et al. 2024, *npj Digit Med*, verified) is in the registry and concerns locally run language models on MIMIC-IV. It supports local deployment as practice. It does not say the data provider recommends it. | `:37` would be reworded from following the provider's guidance to being consistent with published practice. The provider's guidance is no longer cited. |
| Drop the claim | `:37` states the rule (cloud-served models are refused) with no attribution. | The rule is a design fact and needs no reference. What goes is the statement that the study followed the data provider's guidance, which is where a reader checking data-use compliance would look. |

### R22 · Sclar et al., prompt formatting sensitivity, ICLR 2024 (arXiv:2310.11324)

- **What it is.** A conference paper cited by arXiv identifier. PubMed returned nothing and Crossref returned no candidate passing the author, year and keyword filter (`docs/references/unresolved.md:25-37`). R23, the other arXiv-cited entry, was confirmed through a Crossref proceedings record; no such record came back for this one.
- **Claim it supports.** No sentence cites it. It sits in the protocol's reference list (`docs/llm_review_protocol.md:185`) as background to the prompt-variant analysis (`:66-73`). It is not cited in the methods draft.

| option | what it involves | what it changes |
| --- | --- | --- |
| Accept with a non-indexed citation form | A proceedings citation with the arXiv identifier. The registry holds no title; a person copies it from the paper. | The reference list keeps the entry. Accepted by inspection. |
| Replace with an indexed equivalent | None is in the registry. A person would have to find an indexed paper making the same point. | Depends on what is found. |
| Drop the claim | Remove the entry from the reference list. | No sentence changes, because none cites it. The prompt-variant analysis is reported as a method either way. |

**Common to all three.** "Accept" means deciding that the registry may hold entries confirmed by a person and not by an API, and how they are labelled. That is one decision, not three.

## 2. Four papers added to the registry as unverified

Added to `docs/references/registry.yaml` as R24–R27, each with `status: unverified`. Every value is copied from the prompt of 2026-12-18. No title, DOI or PMID is recorded because none was given, and nothing was filled in from memory. The papers post-date anything this run could check without the network.

| id | as named in the prompt | verification route |
| --- | --- | --- |
| R24 | Chen et al., medRxiv, 2 Oct 2026: rule-based notes-plus-structured phenotype, 240 charts reviewed | Preprint. PubMed does not index it; Crossref registers medRxiv DOIs. The surname is too common for the verifier's author rule to return one candidate. A person adds the DOI from the preprint page, then the verifier confirms by direct lookup. |
| R25 | Suenghataiphorn et al., Int J Obesity, 8 Jul 2026: LLM on 350 MIMIC-IV discharge summaries | PubMed, then Crossref, by first author, year and journal. Accepted only on exactly one agreeing candidate. |
| R26 | Yardeni et al., Clin Gastroenterol Hepatol, 21 Jul 2026: deep learning on 3,646 CT scans | As R25. |
| R27 | Priya et al., Nat Commun, 2 Sep 2026: Mayo Clinic subtypes | As R25. More than one candidate is likely; the DOI or PMID makes it a direct lookup. |

**R24 is flagged as the closest comparator.** The flag in the registry records both things the prompt says about it:

- **Positioning.** A rule-based phenotype that combines notes with structured data and is checked by chart review is the nearest published design to this study's. What this study adds beyond it has to be stated against it, and that cannot be written until someone has read the paper.
- **Precedent.** It reports 240 reviewed charts. This study's sample is 400. That bears on how the sample size is justified, and on what a reviewer will compare it with.

Neither point has been checked against the paper. The description is the prompt's.

**Not done.** The verifier was not run on the new entries. None of the four is cited in any document yet.

## 3. MIMIC-IV-ED — the methods sentence, in both forms

**What the repository shows.** No script, SQL file or Spark stage reads an ED table. The module is named once in a tracked document, `docs/reference_standard.md:5` ("MIMIC-IV / MIMIC-IV-Note / MIMIC-IV-ED"). It appears otherwise only in a download script that is marked broken (`scripts/download_mimic.sh.broken:23`, version 2.2) and as a public demo archive under `test files/`. The methods draft (`docs/manuscript_methods_draft.md:11`) names `hosp` v3.1 and Note v2.2 and is silent on ED.

**Form A — includes it.**

> We used MIMIC-IV v3.1 (`hosp` module) linked to MIMIC-IV-Note v2.2 and to MIMIC-IV-ED v2.2 (`ed` module); emergency department stays were linked to hospital admissions through the `edstays` table.

- What it requires first: the ED module on this machine under the same credentialing, an ingest step, and a plan amendment saying what the ED data are used for (features, a wider population, or description only). None of that exists. The sentence cannot be used until it does.
- What it changes: any ED-derived feature would mean new models, and the locked predictions were made without one.

**Form B — scopes it out.**

> We used MIMIC-IV v3.1 (`hosp` module) linked to MIMIC-IV-Note v2.2. MIMIC-IV-ED was not used: the unit of analysis is the hospital admission, so emergency department visits that did not lead to an admission are outside the population, and emergency department triage data, vital signs and diagnoses were not available to any model or to reviewers.

- What it requires first: nothing computational. It describes what was done.
- What it changes: `docs/reference_standard.md:5` names the ED module and would no longer match. That line was not edited by this run.
- What it leaves as a limitation: patients whom the emergency department sends home without admission are not represented, and admissions that arrived through it are present only as hospital admissions.
