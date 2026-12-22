"""The guide renders with every value filled, passes its checks, and is not
called a release while it is a draft."""

import json
import re
from pathlib import Path

import pytest

import check_guide
import release_check
import render

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True, scope="module")
def numbers_built():
    import guide_numbers as nums

    target = ROOT / "build" / "numbers.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(nums.all_numbers()), encoding="utf-8")


def test_render_fills_every_key():
    text = render.render()
    assert "{{" not in text
    assert "40.9 per cent" in text
    assert "$56,667" in text
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    assert f"Version {g['version']}" in text


def test_negative_numbers_print_a_true_minus_sign():
    assert render.fill("{{a}} and {{b}}", {"a": "-0.71", "b": "2024-01-03"}, "test") == "\u22120.71 and 2024-01-03"


def test_missing_key_stops_the_build():
    with pytest.raises(SystemExit):
        render.fill("cash {{m9.nothing}}", {}, "test")


def test_note_cited_twice_stops_the_build():
    text = "One.[^x] Two.[^x]\n\n[^x]: A note.\n"
    with pytest.raises(SystemExit):
        render.check_note_labels({"a.md": text})


def test_guide_checks_pass():
    assert check_guide.problems() == []


def test_unread_quotation_is_caught(tmp_path, monkeypatch):
    fake = ROOT / "guide" / "zz_test_tmp.md"
    monkeypatch.setattr(check_guide, "guide_json", lambda: _with_front(fake.name))
    fake.write_text('# T\n\nHe wrote "these words were never read on any page."\n', encoding="utf-8")
    try:
        found = check_guide.problems()
    finally:
        fake.unlink()
    assert any("quotation not in a PAGE_CHECKS file" in p for p in found)


def test_camp_label_is_caught(monkeypatch):
    fake = ROOT / "guide" / "zz_test_tmp.md"
    monkeypatch.setattr(check_guide, "guide_json", lambda: _with_front(fake.name))
    fake.write_text("# T\n\nA libertarian would say so.\n", encoding="utf-8")
    try:
        found = check_guide.problems()
    finally:
        fake.unlink()
    assert any("libertarian" in p for p in found)


def _with_front(name):
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    g["front"] = g["front"] + [name]
    return g


def test_release_blocked_while_draft():
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    g["version"] = "0.9 (draft)"
    g["doi"] = ""
    found = release_check.release_problems(g, r_problems=[])
    assert any("draft" in p for p in found)
    assert any("DOI" in p for p in found)


def test_version_1_0_waits_only_on_pending_checks():
    """G9: the version, the DOI and every part's status are set; what is left is a check still pending."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    assert g["version"] == "1.0" and re.fullmatch(r"10\.5281/zenodo\.\d+", g["doi"])
    found = release_check.release_problems(g, r_problems=[])
    assert all(p.startswith("check ") for p in found), found
    pending = [name for name, c in g["checks"].items() if c["status"] != "done"]
    assert set(pending) <= {"site_accessible_link"}


def test_release_passes_when_everything_is_done():
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    g["version"] = "1.0"
    g["doi"] = "10.5281/zenodo.0000000"
    for m in g["modules"]:
        m["status"] = "checked"
    g["pages_status"] = {k: "checked" for k in g["pages_status"]}
    for c in g["checks"].values():
        c["status"] = "done"
    assert release_check.release_problems(g, r_problems=[]) == []


def test_release_lists_r_problems():
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    found = release_check.release_problems(g, r_problems=["the numbers changed"])
    assert "R check: the numbers changed" in found


def test_ap_is_named_with_the_trademark_notice():
    """The College Board asks that its marks carry its notice (drop-in G8d)."""
    text = render.render()
    if "AP Macroeconomics" in text:
        flat = " ".join(text.split())
        assert "AP® is a trademark registered by the College Board" in flat
        assert "does not endorse, this guide" in flat


def test_status_note_follows_guide_json():
    """'This version' is written from guide.json, so a release cannot carry draft words (G8f)."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    note = render.status_note(g)
    assert note.startswith(f"Version {g['version']}, DOI {g['doi']}." if g["doi"] else f"Version {g['version']}.")
    assert ("still to be checked" in note) == (g["checks"]["schools_sources"]["status"] != "done")
    g["version"] = "1.0"
    for m in g["modules"]:
        m["status"] = "checked"
    for c in g["checks"].values():
        c["status"] = "done"
    final = render.status_note(g)
    assert "draft" not in final.lower() and "still to be" not in final and "under way" not in final
    assert "draft" not in render.plan_rows(g).lower()


def test_no_draft_words_outside_the_status_note():
    """Pages other than the generated status note do not call this version a draft (G8f)."""
    text = render.render()
    note = render.status_note(json.loads((ROOT / "guide.json").read_text(encoding="utf-8")))
    rest = text.replace(note, "")
    for phrase in ("in this draft", "Sources used in this draft", "This draft", "marked *planned*"):
        assert phrase not in rest


def test_fairness_is_stated_as_an_aim():
    """Neutrality is an aim the guide works toward, not a claim it makes (G7b)."""
    text = (ROOT / "guide" / "00_how_to_use.md").read_text(encoding="utf-8")
    assert "## Aiming to be fair to every school" in text
    assert "## Fair to every school" not in text
    flat = " ".join(text.split())
    assert "Neutrality is the aim, and a hard one" in flat
    assert 'see "How to take part"' in flat


def test_schools_page_says_what_the_source_check_left_out():
    """Once the source check is done, the schools page names the works it could not read (G7b)."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    flat = " ".join((ROOT / "guide" / "01_schools.md").read_text(encoding="utf-8").split())
    if g["checks"]["schools_sources"]["status"] == "done":
        assert "were not part of that check" in flat
        assert (ROOT / "research" / "PAGE_CHECKS_G7b.md").exists()
    # The G8e wording that Diamond and Dybvig do not bear out is gone.
    assert "The two answer different problems" not in flat
    assert "import costs" not in flat


def test_blind_test_note_says_evidence_not_proof():
    """The status note reports what the blind test showed and no more (G7b)."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    g["checks"]["blind_test"]["status"] = "done"
    note = render.status_note(g)
    assert "evidence, not proof" in note
    assert "could not tell" not in note


def test_accessible_edition_is_linked_from_the_site():
    """Readers are sent to the HTML edition by way of nekpress.ca/fed-guide, not a deep link (G7b)."""
    flat = " ".join((ROOT / "guide" / "99_sources.md").read_text(encoding="utf-8").split())
    assert "use the web (HTML) edition, linked from <https://nekpress.ca/fed-guide>" in flat
    z = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert "linked from nekpress.ca/fed-guide" in z["description"]


def test_mmt_prediction_is_the_same_wherever_it_appears():
    """G7b dropped "import costs" from the schools page; Module 13 follows (G8g)."""
    m13 = " ".join((ROOT / "guide" / "m13_monetary_policy_then_and_now.md").read_text(encoding="utf-8").split())
    schools = " ".join((ROOT / "guide" / "01_schools.md").read_text(encoding="utf-8").split())
    for path in sorted((ROOT / "guide").glob("*.md")):
        assert "import costs" not in path.read_text(encoding="utf-8"), path.name
    phrase = "bottlenecks in particular sectors can start rises before the economy as a whole reaches full capacity"
    assert phrase in m13 and phrase in schools
    # The book's epilogue box (044a) no longer predicts busts before "each collapse".
    assert "before each collapse" not in m13


def test_mark_check_sets_done_with_a_dated_note():
    """scripts/mark_check.py closes a release check and keeps its history (G9)."""
    import mark_check

    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    g = mark_check.mark(g, "site_accessible_link", "the link is live", "2026-12-22")
    assert g["checks"]["site_accessible_link"]["status"] == "done"
    assert g["checks"]["site_accessible_link"]["note"].endswith("Done 2026-12-22: the link is live")
    with pytest.raises(SystemExit):
        mark_check.mark(g, "no_such_check", "x", "2026-12-22")


def test_the_doi_is_on_the_title_page_and_in_this_version():
    """Version 1.0 prints its own DOI, reserved before the files were built (G9)."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    text = render.render()
    head = text.split("---", 2)[1]
    assert f"DOI [{g['doi']}](https://doi.org/{g['doi']})" in head
    assert f"Version {g['version']}, DOI {g['doi']}." in text
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert f'version: "{g["version"]}"' in cff and f"doi: {g['doi']}" in cff
    assert zen["version"] == g["version"] and zen["doi"] == g["doi"]


def test_the_book_year_is_the_same_everywhere():
    """The guide and its Zenodo record give the book's year alike (G9b: 2026)."""
    how = (ROOT / "guide" / "00_how_to_use.md").read_text(encoding="utf-8")
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))["description"]
    years = re.findall(r"1907–1914\* \(NEKpress,\s+(\d{4})\)", how)
    assert years and re.findall(r"NEKpress Economics Series, (\d{4})", zen) == years


def test_release_file_holds_what_reproducing_promises():
    """The Zenodo release file takes data, programs, sources and check records, and leaves working notes (G9c)."""
    import release_zip

    files = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()]
    files = [f for f in files if not f.startswith((".git/", "build/", ".venv/", ".pytest_cache/", ".ruff_cache/"))
             and "__pycache__" not in f]
    taken = {f for f in files if release_zip.included(f)}
    for folder in ("data/", "code/python/", "code/r/", "scripts/", "tests/", "guide/", "latex/", "css/"):
        assert all(f in taken for f in files if f.startswith(folder)), folder
    # Every file "Reproducing This Guide" names goes in.
    named = re.findall(r"`(?:python3 )?((?:code|scripts|research)/[\w./]+\.(?:py|json))`",
                       (ROOT / "guide" / "99_sources.md").read_text(encoding="utf-8"))
    assert named and all(n in taken for n in named), named
    assert "research/SOURCES.csv" in taken and any(f.startswith("research/PAGE_CHECKS_") for f in taken)
    left = set(files) - taken
    assert all(f.startswith(".github/") or f in {"README.md", ".gitignore"} for f in left), sorted(left)


def test_public_repository_holds_no_working_notes():
    """Since G9e the public repository holds the guide's files only; notes and review records are kept privately."""
    stray = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
             and not p.relative_to(ROOT).as_posix().startswith((".git/", ".venv/", "build/"))
             and (p.relative_to(ROOT).as_posix().startswith("docs/")
                  or p.name.startswith(("BLIND_READ", "NICK_READ", "DROPIN_")))]
    assert not stray, f"working notes belong in the private archive, not here: {stray}"


def test_concept_doi_is_recorded_beside_the_version_doi():
    """After publication the concept DOI (all versions) is in guide.json and CITATION.cff (G9d)."""
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    assert re.fullmatch(r"10\.5281/zenodo\.\d+", g["concept_doi"]) and g["concept_doi"] != g["doi"]
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert f"value: {g['concept_doi']}" in cff and f"doi: {g['doi']}" in cff
