"""run_2026-12-18c Phase 4: the citation verifier's strict acceptance rule. No network: the services are faked.

The R27 case: a registry entry with surname, year and journal but no title. In run_2026-12-18b the Crossref author
route returned five rows, one of which had that surname, year and journal (an unrelated physics paper), and the entry
was marked verified. Under the strict rule the record is found but rejected, and the entry stays unresolved."""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scripts import verify_citations as V

R27 = {"id": "R27_priya_2026_mayo_subtypes", "first_author": "Priya", "year": 2026, "journal": "Nat Commun",
       "title": None, "doi": None, "pmid": None, "keywords": []}


def _item(title, family, year, journal="Nature Communications", short="Nat Commun", doi="10.0000/x"):
    return {"DOI": doi, "title": [title], "container-title": [journal], "short-container-title": [short],
            "issued": {"date-parts": [[year, 9, 2]]}, "type": "journal-article", "author": [{"family": family, "given": "R"}]}


WRONG = _item("Tunable yielding and emergent rheology in amorphous solids with active particle doping", "Priya", 2026)


def test_r27_case_found_by_author_route_but_rejected(monkeypatch):
    rows = [WRONG] + [_item(f"Other paper {i}", "Someone", 2026) for i in range(4)]
    monkeypatch.setattr(V, "crossref", lambda label, path="", **p: ({"message": {"items": rows}}, None))
    log = []
    found = V.try_crossref_author(R27, log)
    assert found is not None                       # the old route still finds the single surname/year/journal row ...
    fails = V.strict_failures(R27, found[0])
    assert fails == ["title not stated in registry"]   # ... and the strict rule refuses it


def test_strict_rule_accepts_only_when_all_four_agree():
    title = "Tunable yielding and emergent rheology in amorphous solids with active particle doping"
    rec = V.parse_crossref_item(WRONG)
    ok = dict(R27, title=title)
    assert V.strict_failures(ok, rec) == []
    assert V.strict_failures(dict(ok, title="Mayo Clinic subtypes of steatotic liver disease"), rec) == ["title differs"]
    assert V.strict_failures(dict(ok, journal="Hepatology"), rec)[0].startswith("journal differs")
    assert V.strict_failures(dict(ok, year=2025), rec)[0].startswith("year differs")
    assert V.strict_failures(dict(ok, first_author="Chen"), rec)[0].startswith("first author differs")


def test_missing_registry_fields_are_failures_not_passes():
    rec = V.parse_crossref_item(WRONG)
    fails = V.strict_failures({"id": "x"}, rec)
    assert fails == ["first author not stated in registry", "year not stated in registry",
                     "journal not stated in registry", "title not stated in registry"]


def test_identifier_route_also_needs_title_and_journal(monkeypatch):
    """A DOI that resolves is not enough: the entry must state a title and journal that agree."""
    e = {"id": "Rx", "first_author": "Priya", "year": 2026, "journal": None, "title": None, "doi": "10.0000/x"}
    monkeypatch.setattr(V, "crossref", lambda label, path="", **p: ({"status": "ok", "message": WRONG}, None))
    found = V.try_crossref_doi(e, [])
    assert found is not None
    assert set(V.strict_failures(e, found[0])) == {"journal not stated in registry", "title not stated in registry"}


def test_candidate_doi_is_reported_never_accepted(monkeypatch):
    e = dict(R27, candidate_doi="10.0000/x")
    monkeypatch.setattr(V, "pubmed_search", lambda term, label, retmax=20: ({"count": 0, "ids": []}, None))
    monkeypatch.setattr(V, "crossref", lambda label, path="", **p: ({"status": "ok", "message": WRONG}, None))
    out = V.lookup_candidate_doi(e)
    assert [s for s, _, _ in out] == ["PubMed", "Crossref"]
    assert out[0][1] is None and out[1][1]["title"].startswith("Tunable")
    assert out[1][1]["date_parts"]["issued"] == [2026, 9, 2]
    assert "doi" not in e or e["doi"] is None      # the candidate is not promoted to a claim
