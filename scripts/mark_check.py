"""Mark one of guide.json's release checks done, with a dated note (drop-in G9).

    python3 scripts/mark_check.py site_accessible_link "nekpress.ca/fed-guide links the v1.0 HTML"

The note is added to the check's existing note; guide.json keeps its layout.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def mark(guide: dict, name: str, note: str, today: str) -> dict:
    checks = guide.get("checks", {})
    if name not in checks:
        raise SystemExit(f"no check named {name!r}; checks are {sorted(checks)}")
    checks[name]["status"] = "done"
    old = checks[name].get("note", "").rstrip()
    checks[name]["note"] = f"{old} Done {today}: {note}".strip()
    return guide


def main(argv: list[str]) -> int:
    if len(argv) != 3 or not argv[2].strip():
        print(__doc__)
        return 2
    path = ROOT / "guide.json"
    raw = path.read_text(encoding="utf-8")
    second = raw.split("\n")[1]
    indent = len(second) - len(second.lstrip(" "))
    guide = mark(json.loads(raw), argv[1], argv[2].strip(), dt.date.today().isoformat())
    path.write_text(json.dumps(guide, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"check {argv[1]} marked done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
