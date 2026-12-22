"""Build the guide's release file for Zenodo from one tagged version (drop-in G9c).

    python3 scripts/release_zip.py v1.0     # or `make release-zip`, which takes the tag from guide.json
    # writes build/why-the-fed-course-guide-1.0-data-and-code.zip

The file holds what the guide's back page "Reproducing This Guide" promises: the exact data,
programs and records of checks of that version, with the text sources and layout files needed to
rebuild it from a clean copy. Every file is read from the tag itself (`git show`), not from the
working tree, so the zip is exactly that version. A README and a list of SHA-256 fingerprints are
added; the dates inside the zip are the tag's, so building it twice gives the same bytes.

Working notes (docs/), the blind-read transcripts and replies, the author's reading notes and the
CI settings stay in the public repository, which keeps the whole history at the same tag.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/nicholaskarlson/nekpress-why-the-fed-course-guide"

# What goes in: exact files, folders (ending "/"), and one family of files by prefix.
PACKAGE = (
    "LICENSE",
    "CITATION.cff",
    ".zenodo.json",
    "Makefile",
    "pyproject.toml",
    "guide.json",
    "guide/",
    "latex/",
    "css/",
    "code/",
    "data/",
    "scripts/",
    "tests/",
    "research/SOURCES.csv",
    "research/QUOTE_EXEMPTIONS.txt",
    "research/R_CHECK.json",
    "research/PAGE_CHECKS_",
)


def included(path: str) -> bool:
    """True if a repository file belongs in the release file."""
    for rule in PACKAGE:
        if rule.endswith("/") and path.startswith(rule):
            return True
        if rule.endswith("_") and path.startswith(rule) and path.endswith(".md"):
            return True
        if path == rule:
            return True
    return False


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def readme(guide: dict, tag: str, names: list[str]) -> str:
    doi = guide["doi"]
    return f"""# Data and code for {guide['title']}, version {guide['version']}

This file is part of the Zenodo record of version {guide['version']} of the guide,
DOI [{doi}](https://doi.org/{doi}), beside the PDF and the web (HTML) edition.
It holds what the guide's back page "Reproducing This Guide" promises: the
exact data, programs and records of checks of this version, with the text
and layout files needed to rebuild the guide from a clean copy.

| Here | What it is |
| --- | --- |
| `data/` | The data, one row per figure, each with its unit and source (`data/README.md`) |
| `code/python/`, `code/r/` | The programs that compute every number in the guide, in Python and in R |
| `guide/`, `guide.json` | The text, with a key where each computed number goes |
| `scripts/`, `tests/`, `Makefile`, `pyproject.toml` | The build, its checks and the tests |
| `latex/`, `css/` | The layout of the PDF and of the web page |
| `research/SOURCES.csv` | Every source, with its web address and the pages read |
| `research/PAGE_CHECKS_*.md`, `research/QUOTE_EXEMPTIONS.txt` | Where each quotation of five words or more was read |
| `research/R_CHECK.json` | The last run comparing the R programs' numbers with Python's |
| `CITATION.cff`, `.zenodo.json` | How to cite the guide, and the Zenodo record's description |
| `SHA256SUMS` | A fingerprint of each of the {len(names)} files above, to check a copy |

To rebuild, follow "Reproducing This Guide" at the back of the guide. In
short: `python3 code/python/guide_numbers.py` computes every number (Python
3.10 or later, nothing else); `make all` also runs the checks, the R
comparison where R is installed, the tests, and builds the PDF and the web
page with pandoc and XeLaTeX.

Text is licensed CC BY 4.0, code MIT and data CC BY 4.0 (`LICENSE`); records
of the time are in the public domain. To cite the guide, see `CITATION.cff`.

The guide's public repository keeps everything else at the tag `{tag}`: the
history of every change, the blind-read prompt and replies with the answer
to each finding (`docs/BLIND_READ.md` and `research/BLIND_READ_FIXES.md`,
which the guide's text mentions), and the working notes. Corrections and
suggestions are welcome there:
<{REPOSITORY}>.
"""


def build(tag: str) -> Path:
    try:
        git("rev-parse", "--verify", f"refs/tags/{tag}")
    except subprocess.CalledProcessError:
        raise SystemExit(f"no tag {tag!r} in this repository")
    guide = json.loads(git("show", f"{tag}:guide.json"))
    version = guide["version"]
    if tag != f"v{version}":
        raise SystemExit(f"tag {tag} holds guide.json version {version!r}; expected tag v{version}")
    if not guide.get("doi"):
        raise SystemExit(f"guide.json at {tag} has no DOI")
    names = sorted(p for p in git("ls-tree", "-r", "--name-only", tag).decode().splitlines() if included(p))
    stamp = dt.datetime.fromisoformat(git("log", "-1", "--format=%cI", tag).decode().strip())
    when = stamp.timetuple()[:6]
    top = f"why-the-fed-course-guide-{version}"
    out = ROOT / "build" / f"{top}-data-and-code.zip"
    out.parent.mkdir(exist_ok=True)

    def add(z: zipfile.ZipFile, name: str, data: bytes) -> None:
        info = zipfile.ZipInfo(f"{top}/{name}", date_time=when)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, data)

    sums = []
    with zipfile.ZipFile(out, "w") as z:
        add(z, "README.md", readme(guide, tag, names).encode("utf-8"))
        for name in names:
            data = git("show", f"{tag}:{name}")
            sums.append(f"{hashlib.sha256(data).hexdigest()}  {name}")
            add(z, name, data)
        add(z, "SHA256SUMS", ("\n".join(sums) + "\n").encode("utf-8"))
    print(f"{out.relative_to(ROOT)}: {len(names)} files from {tag}, plus README.md and SHA256SUMS")
    left = sorted(p for p in git("ls-tree", "-r", "--name-only", tag).decode().splitlines() if not included(p))
    groups = sorted({p.split("/")[0] + ("/" if "/" in p else "") for p in left})
    print(f"left in the repository only ({len(left)} files): " + ", ".join(groups))
    return out


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(__doc__)
        sys.exit(2)
    current = json.loads((ROOT / "guide.json").read_text(encoding="utf-8"))["version"]
    build(sys.argv[1] if len(sys.argv) == 2 else f"v{current}")
