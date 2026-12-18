"""Refuse to call the guide a release until it is one.

A release needs: version 1.0 or later; every part's status "checked"; every
check in guide.json "done"; and a DOI. Until then this prints what is left
and exits 1. It is a list of work, not an error.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def version_number(version: str) -> float:
    m = re.match(r"\s*(\d+(?:\.\d+)?)", version)
    return float(m.group(1)) if m else 0.0


def release_problems(g: dict, r_problems: list[str] | None = None) -> list[str]:
    """Everything left before release. r_problems defaults to the committed R record's."""
    out: list[str] = []
    if version_number(g["version"]) < 1.0 or "draft" in g["version"].lower():
        out.append(f"version is {g['version']!r}; a release needs 1.0 or later, not a draft")
    for m in g["modules"]:
        if m.get("status") != "checked":
            out.append(f"module {m['number']} ({m['title']}) is {m.get('status')!r}, not 'checked'")
    for name, status in g.get("pages_status", {}).items():
        if status != "checked":
            out.append(f"page {name} is {status!r}, not 'checked'")
    for name, check in g.get("checks", {}).items():
        if check.get("status") != "done":
            out.append(f"check {name} is {check.get('status')!r}: {check.get('note', '')}")
    if r_problems is None:
        import r_check

        r_problems = r_check.record_problems()
    out += [f"R check: {p}" for p in r_problems]
    if not g.get("doi"):
        out.append("no DOI: reserve one on Zenodo and put it in guide.json, CITATION.cff and the book")
    return out


def main() -> int:
    g = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))
    found = release_problems(g)
    for p in found:
        print(f"NOT YET: {p}")
    if found:
        print(f"{len(found)} items before release")
        return 1
    print("NEKPRESS_GUIDE_RELEASE_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
