"""Checks every part of the guide must pass before it is built.

1. Each module has the seven parts, in order, as its H2 headings.
2. Each module offers at least one open assignment.
3. Every web address in the guide is listed in research/SOURCES.csv.
4. No labels for today's political camps outside quotation marks
   (the series' rule "Name ideas, not tribes").
5. Every file named in guide.json exists, and every module file is named.
6. Work the numbers names its files and shows both Python and R.
7. Every quotation of five words or more is recorded in a research/PAGE_CHECKS
   file (it was read on its page) or listed in research/QUOTE_EXEMPTIONS.txt
   (a title or heading, not a quotation).
8. No source's display text in research/SOURCES.csv has a doubled quotation
   mark, which prints as two pairs on the sources page (drop-in G5).
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SEVEN_PARTS = [
    "Learning goals",
    "The model",
    "On the records",
    "Work the numbers",
    "Then and now",
    "How each school reads it",
    "Answers and further reading",
]

BANNED = [
    r"\bDSA\b",
    r"\bMAGA\b",
    r"\bneoliberal\w*",
    r"\bsocialis[mt]\w*",
    r"\bleft-wing\b",
    r"\bright-wing\b",
    r"\bleftists?\b",
    r"\bfar-(left|right)\b",
    r"\bwoke\b",
    r"\bTea Party\b",
    r"\blibertarian\w*",
    r"\bclassical liberal\w*",
]

URL = re.compile(r"https?://[^\s>)\]]+")
QUOTED = re.compile(r"“[^”]*”|\"[^\"\n]*\"")


def norm(s: str) -> str:
    return " ".join(s.split()).strip(" .,;:")


def receipts() -> tuple[str, set[str]]:
    checks = " ".join(
        p.read_text(encoding="utf-8") for p in sorted((ROOT / "research").glob("PAGE_CHECKS_*.md"))
    )
    exempt_path = ROOT / "research" / "QUOTE_EXEMPTIONS.txt"
    exempt = {
        norm(line)
        for line in exempt_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }
    return norm(checks), exempt


def h2(text: str) -> list[str]:
    return [line[3:].strip() for line in text.splitlines() if line.startswith("## ")]


def guide_json() -> dict:
    return json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))


def registered_urls() -> set[str]:
    with (ROOT / "research" / "SOURCES.csv").open(encoding="utf-8", newline="") as fh:
        return {row["url"].strip() for row in csv.DictReader(fh) if row.get("url")}


def problems() -> list[str]:
    out: list[str] = []
    g = guide_json()
    module_files = [m["file"] for m in g["modules"] if m.get("file")]
    named = set(g["front"]) | set(g["back"]) | set(module_files)
    for name in sorted(named):
        if not (ROOT / "guide" / name).exists():
            out.append(f"guide.json names guide/{name}, which does not exist")
    for path in sorted((ROOT / "guide").glob("*.md")):
        if path.name not in named:
            out.append(f"guide/{path.name} is not named in guide.json")
    urls = registered_urls()
    with (ROOT / "research" / "SOURCES.csv").open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if '""' in row.get("display", ""):
                out.append(f"research/SOURCES.csv: {row['id']} display has a doubled quotation mark")
    checks, exempt = receipts()
    for path in sorted((ROOT / "guide").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if path.name in module_files:
            heads = h2(text)
            if heads != SEVEN_PARTS:
                out.append(f"{path.name}: H2 headings are {heads}, expected {SEVEN_PARTS}")
            if "Open assignments" not in text:
                out.append(f"{path.name}: no open assignments")
            work = text.split("## Work the numbers", 1)[-1].split("\n## ", 1)[0]
            for lang in ("python", "r"):
                if f"```{lang}\n" not in work:
                    out.append(f"{path.name}: Work the numbers has no {lang} code")
            if "**Files.**" not in work:
                out.append(f"{path.name}: Work the numbers does not name its files")
        for url in URL.findall(text):
            if url not in urls:
                out.append(f"{path.name}: {url} is not in research/SOURCES.csv")
        flat = " ".join(text.split())
        for q in re.findall(r'"([^"]+)"', flat):
            if len(q.split()) >= 5 and norm(q) not in exempt and norm(q) not in checks:
                out.append(f"{path.name}: quotation not in a PAGE_CHECKS file: {q[:60]!r}")
        unquoted = QUOTED.sub("", text)
        for pattern in BANNED:
            for hit in re.finditer(pattern, unquoted, flags=re.IGNORECASE):
                out.append(f"{path.name}: label {hit.group(0)!r} outside quotation marks")
    return out


def main() -> int:
    found = problems()
    for p in found:
        print(f"PROBLEM: {p}")
    if found:
        return 1
    print("NEKPRESS_GUIDE_CHECK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
