"""Assemble the guide's parts into build/guide.md and fill in every {{key}}.

Numbers come from build/numbers.json (written by code/python/guide_numbers.py);
guide.* keys come from guide.json. A key with no value stops the build, so
the text can never print a number the code did not compute.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEY = re.compile(r"\{\{([a-z0-9_.]+)\}\}", re.IGNORECASE)
NOTE_DEF = re.compile(r"^\[\^([^\]]+)\]:", re.MULTILINE)


def load_guide() -> dict:
    return json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))


def part_files(guide: dict) -> list[Path]:
    names = list(guide["front"])
    names += [m["file"] for m in guide["modules"] if m.get("file")]
    names += list(guide["back"])
    return [ROOT / "guide" / n for n in names]


def plan_rows(guide: dict) -> str:
    rows = []
    for m in guide["modules"]:
        rows.append(f"| {m['number']} | {m['book_part']} | {m['title']} |")
    return "\n".join(rows)


def status_note(guide: dict) -> str:
    """The paragraph "This version", written from guide.json so that it cannot go stale."""
    version = guide["version"]
    draft = "draft" in version.lower()
    checks = guide.get("checks", {})
    doi = guide.get("doi", "")
    out = [f"Version {version}, DOI {doi}." if doi else f"Version {version}."]
    if all(m.get("status") == "checked" for m in guide["modules"]):
        out.append("All fourteen modules, 0 to 13, are checked, and every quotation in them has been read on the "
                   "page it comes from.")
    else:
        out.append("All fourteen modules, 0 to 13, are written, and every quotation in them has been read on the "
                   "page it comes from.")
    if checks.get("schools_sources", {}).get("status") == "done":
        out.append("Each summary on the page on schools of thought has been checked against the works it cites "
                   "that can be read free online; that page says which were not.")
    else:
        out.append("Each summary on the page on schools of thought is still to be checked against the works it "
                   "cites.")
    if checks.get("blind_test", {}).get("status") == "done":
        out.append("In a blind test, a reviewer that did not know the author's views, the AI model GPT-6 Sol, "
                   "found a lean toward the public backstop in its first two reads; after each was answered, its "
                   "third read found no school favored (`docs/BLIND_READ.md`). That is evidence, not proof, and "
                   "readers are invited to say where the guide falls short.")
    else:
        out.append("A test of fairness is under way: readers who do not know the author's views try to tell which "
                   "school he favors (`docs/BLIND_READ.md`).")
    out.append("The page on how widely each school is taught and held is a plan; its counts will come in a later "
               "version.")
    if draft:
        out.append("This is a draft: cite it by version, and expect changes before release.")
    else:
        out.append("Later versions will correct what readers find, each with its own DOI; the guide's Zenodo "
                   "record lists them all.")
    return " ".join(out)


def title_date(guide: dict) -> str:
    """The title page's line under the author: the version and, once reserved, its DOI as a link (G9)."""
    line = f"Version {guide['version']}"
    doi = guide.get("doi", "")
    if doi:
        line += f" · DOI [{doi}](https://doi.org/{doi})"
    return line


def source_lists() -> dict[str, str]:
    """Bulleted lists of sources by kind, from research/SOURCES.csv."""
    with (ROOT / "research" / "SOURCES.csv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    out = {}
    for kind in ("record", "modern", "cited"):
        items = [f"- {r['display']}" for r in rows if r["kind"] == kind]
        out[f"guide.sources_{kind}"] = "\n".join(items)
    return out


def values(guide: dict) -> dict[str, str]:
    numbers_path = ROOT / "build" / "numbers.json"
    if not numbers_path.exists():
        raise SystemExit("build/numbers.json is missing: run `make numbers` first")
    vals = json.loads(numbers_path.read_text(encoding="utf-8"))
    vals["guide.version"] = guide["version"]
    vals["guide.plan_rows"] = plan_rows(guide)
    vals["guide.status_note"] = status_note(guide)
    vals.update(source_lists())
    return vals


NEGATIVE = re.compile(r"^-(?=\d)")


def typeset(value: str) -> str:
    """Print a negative number with a true minus sign (U+2212), not a hyphen (drop-in G8c).

    The programs print "-0.71"; numbers.json and the R check keep that form.
    """
    return NEGATIVE.sub("\u2212", value)


def fill(text: str, vals: dict[str, str], where: str) -> str:
    missing = sorted({k for k in KEY.findall(text) if k not in vals})
    if missing:
        raise SystemExit(f"{where}: no value for {', '.join(missing)}")
    return KEY.sub(lambda m: typeset(vals[m.group(1)]), text)


NOTE_REF = re.compile(r"\[\^([^\]]+)\](?!:)")


def check_note_labels(texts: dict[str, str]) -> None:
    """Each note is defined once in the whole guide and cited exactly once.

    Pandoc prints a note again for every reference to it, so a second
    citation needs its own short-form note.
    """
    seen: dict[str, str] = {}
    for name, text in texts.items():
        defined = NOTE_DEF.findall(text)
        for label in defined:
            if label in seen:
                raise SystemExit(f"footnote [^{label}] defined in both {seen[label]} and {name}")
            seen[label] = name
        refs = NOTE_REF.findall(text)
        for label in set(refs) | set(defined):
            n = refs.count(label)
            if n != 1:
                raise SystemExit(f"{name}: footnote [^{label}] is cited {n} times; cite each note once")


def metadata(guide: dict) -> str:
    def q(s: str) -> str:
        return json.dumps(s, ensure_ascii=False)

    return "\n".join(
        [
            "---",
            f"title: {q(guide['title'])}",
            f"subtitle: {q(guide['subtitle'])}",
            f"author: {q(guide['author'])}",
            f"date: {q(title_date(guide))}",
            "lang: en-US",
            "---",
            "",
        ]
    )


def render() -> str:
    guide = load_guide()
    vals = values(guide)
    texts = {p.name: p.read_text(encoding="utf-8") for p in part_files(guide)}
    check_note_labels(texts)
    parts = [fill(text, vals, name).rstrip() + "\n" for name, text in texts.items()]
    return metadata(guide) + "\n" + "\n".join(parts)


def main() -> int:
    out = ROOT / "build" / "guide.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")
    print(f"{out.relative_to(ROOT)} written")
    print("NEKPRESS_GUIDE_RENDER_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
