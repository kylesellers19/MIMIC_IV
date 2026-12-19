# Unresolved references — run_2026-09-19 Phase 10.4

Generated 2026-12-19T00:51:04+00:00 by `scripts/verify_citations.py`. Each entry lists exactly what was tried and what came back. No guess is recorded; these need a human decision or a fuller citation string in the source document.

## R24_chen_2026_rule_based_notes_structured

- **As cited in repo:** (not in repo)  
  files: —
- **As named in the task brief:** Chen et al. (medRxiv, 2 Oct 2026, rule-based notes-plus-structured phenotype, 240 charts reviewed)
- **Registry note:** medRxiv is recorded in `brief_string` only: a Crossref preprint record has no journal title, so a `journal` value would make the verifier's journal check fail.
- **Tried:**
  1. esearch by author/year [Chen[1au] AND 2026[dp] NOT "published erratum"[pt] NOT "retraction of publication"[pt]]: 26025 result(s) — not exactly one, rejected
  2. Crossref by author/year [Chen 2026]: 5 candidates, 4 pass first-author+year+keyword filter — not exactly one, rejected ('A dataset of gastroenteroscopic polyp object                         d' (2026, journal-article); 'Transmusic Soundwaves: Translation and Communication of Contemporary O' (2026, monograph); 'Gorenstein contractions of multiscale differentials' (2026, journal-article); 'Acoustic Tomography on Turbulent Shear Layers' (2026, proceedings-article))
- **Candidates returned by the APIs (NOT accepted — human review only; fields copied from the API response):**
  - Crossref (author query) | CHEN Shaobin | 2026 | China Scientific Data | 'A dataset of gastroenteroscopic polyp object                         detection' | DOI 10.11922/11-6035.nbsdc.2025.0091.zh | PMID —
  - Crossref (author query) | CHEN Henghan | 2026 | ? | 'Transmusic Soundwaves: Translation and Communication of Contemporary Overseas Chinese Pop Songs' | DOI 10.6914/978-988-79866-2-1 | PMID —
  - Crossref (author query) | Chen Dawei | 2026 | Moduli | 'Gorenstein contractions of multiscale differentials' | DOI 10.1017/s2949764726100204 | PMID —
