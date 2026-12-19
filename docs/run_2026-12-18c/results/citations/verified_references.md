# Verified references — run_2026-12-18c Phase 4 (strict rule)

Generated 2026-12-19T01:30:38+00:00 by `scripts/verify_citations.py` from `docs/references/registry.yaml`. Every field below is copied from the PubMed (efetch XML) or Crossref (REST JSON) response that confirmed the entry; nothing is written from memory. Raw responses: `data/processed/run_2026-12-18c_scratch/citations/` (untracked). Entries marked *lower confidence* were matched on first author + year (+ journal / keywords) with exactly one candidate returned, because the repo gives no title or identifier; Kyle should eyeball those before they go in a manuscript.

## R02_rinella_2023

- **Confirmed by:** PubMed by PMID
- **As cited in repo:** Rinella ME, Lazarus JV, Ratziu V, et al. A multisociety Delphi consensus statement on new fatty liver disease nomenclature. J Hepatol. 2023 Dec;79(6):1542–1556. doi:10.1016/j.jhep.2023.06.003. PMID: 37364790.  
  files: `docs/sld_subclassification.md`, `scripts/sld_report.py`, `docs/aim1a_crosstab.md`, `scripts/cmrf.py`
- **Authors:** Rinella ME, Lazarus JV, Ratziu V, Francque SM, Sanyal AJ, Kanwal F, Romero D, Abdelmalek MF, Anstee QM, Arab JP, Arrese M, Bataller R, Beuers U, Boursier J, Bugianesi E, Byrne CD, Castro Narro GE, Chowdhury A, Cortez-Pinto H, Cryer DR, Cusi K, El-Kassas M, Klein S, Eskridge W, Fan J, Gawrieh S, Guy CD, Harrison SA, Kim SU, Koot BG, Korenjak M, Kowdley KV, Lacaille F, Loomba R, Mitchell-Thain R, Morgan TR, Powell EE, Roden M, Romero-Gómez M, Silva M, Singh SP, Sookoian SC, Spearman CW, Tiniakos D, Valenti L, Vos MB, Wong VW, Xanthakos S, Yilmaz Y, Younossi Z, Hobbs A, Villota-Rivas M, Newsome PN, NAFLD Nomenclature consensus group
- **Title:** A multisociety Delphi consensus statement on new fatty liver disease nomenclature
- **Journal:** Journal of hepatology (J Hepatol)
- **Year:** 2023
- **Volume(issue):pages:** 79(6):1542-1556
- **DOI:** 10.1016/j.jhep.2023.06.003
- **PMID:** 37364790
- **Trail:** efetch by PMID 37364790: 1 record; DOI, first author, year, title agree

## R03_kahn_2016

- **Confirmed by:** PubMed by DOI
- **As cited in repo:** Kahn MG, Callahan TJ, Barnard J, et al. "A Harmonized Data Quality Assessment Terminology and Framework for the Secondary Use of Electronic Health Record Data." EGEMS (Wash DC). 2016;4(1):1244. doi:10.13063/2327-9214.1244  
  files: `docs/cleaning_spec.md`, `scripts/conformance.py`, `scripts/completeness_differential.py`, `scripts/plausibility_atemporal.py`, `scripts/plausibility_temporal.py`, `scripts/masld_config.py`, `scripts/make_tables.py`
- **Authors:** Kahn MG, Callahan TJ, Barnard J, Bauck AE, Brown J, Davidson BN, Estiri H, Goerg C, Holve E, Johnson SG, Liaw ST, Hamilton-Lopez M, Meeker D, Ong TC, Ryan P, Shang N, Weiskopf NG, Weng C, Zozus MN, Schilling L
- **Title:** A Harmonized Data Quality Assessment Terminology and Framework for the Secondary Use of Electronic Health Record Data
- **Journal:** EGEMS (Washington, DC) (EGEMS (Wash DC))
- **Year:** 2016
- **Volume(issue):pages:** 4(1):1244
- **DOI:** 10.13063/2327-9214.1244
- **PMID:** 27713905
- **Trail:** esearch by DOI 10.13063/2327-9214.1244: exactly 1 record with that DOI; first author, year, title agree

## R04_chapman_2001

- **Confirmed by:** PubMed by title
- **As cited in repo:** Chapman WW, et al. A simple algorithm for identifying negated findings and diseases in discharge summaries. J Biomed Inform. 2001;34(5):301-310.  
  files: `docs/note_phenotype_spec.md`, `scripts/note_phenotype.py`
- **Authors:** Chapman WW, Bridewell W, Hanbury P, Cooper GF, Buchanan BG
- **Title:** A simple algorithm for identifying negated findings and diseases in discharge summaries
- **Journal:** Journal of biomedical informatics (J Biomed Inform)
- **Year:** 2001
- **Volume(issue):pages:** 34(5):301-10
- **DOI:** 10.1006/jbin.2001.1029
- **PMID:** 12123149
- **Trail:** esearch by quoted title returned 0 results | esearch by title: 1 result(s); exactly 1 with an identical normalised title; first author and year agree

## R05_harkema_2009

- **Confirmed by:** PubMed by title
- **As cited in repo:** Harkema H, Dowling JN, Thornblade T, Chapman WW. ConText: An algorithm for determining negation, experiencer, and temporal status from clinical reports. J Biomed Inform. 2009;42(5):839-851.  
  files: `docs/note_phenotype_spec.md`, `scripts/note_phenotype.py`, `docs/llm_review_protocol.md`
- **Authors:** Harkema H, Dowling JN, Thornblade T, Chapman WW
- **Title:** ConText: an algorithm for determining negation, experiencer, and temporal status from clinical reports
- **Journal:** Journal of biomedical informatics (J Biomed Inform)
- **Year:** 2009
- **Volume(issue):pages:** 42(5):839-51
- **DOI:** 10.1016/j.jbi.2009.05.002
- **PMID:** 19435614
- **Trail:** esearch by quoted title returned 0 results | esearch by title: 1 result(s); exactly 1 with an identical normalised title; first author and year agree
