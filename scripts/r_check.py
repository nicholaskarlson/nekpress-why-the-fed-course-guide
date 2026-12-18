"""Run the R programs on this machine and record that they match Python.

R runs only here, never on GitHub. When both R programs print exactly the
numbers the Python programs compute, this script writes research/R_CHECK.json
with the R version and fingerprints of the numbers and of the R code. CI
does not run R; it checks that the record is there and that its fingerprints
match the code being pushed (tests/test_r_record.py). So a change to the
numbers or to the R code needs one local `make check` (or `make r-check`)
before it is pushed.

The record is rewritten only when a fingerprint or the R version changes,
so an ordinary build leaves the working tree clean.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code" / "python"))

from guide_numbers import all_numbers  # noqa: E402

R_DIR = ROOT / "code" / "r"
HELPERS = ("guide_data.R",)  # sourced by the module scripts, not run on their own
R_SCRIPTS = tuple(sorted(p.name for p in R_DIR.glob("*.R") if p.name not in HELPERS))
RECORD = ROOT / "research" / "R_CHECK.json"


def numbers_fingerprint(numbers: dict[str, str]) -> str:
    text = json.dumps(numbers, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def r_code_fingerprints() -> dict[str, str]:
    out = {}
    for name in sorted(p.name for p in R_DIR.glob("*.R")):
        data = (R_DIR / name).read_bytes().replace(b"\r\n", b"\n")
        out[name] = hashlib.sha256(data).hexdigest()
    return out


def run_r() -> dict[str, str]:
    out: dict[str, str] = {}
    for name in R_SCRIPTS:
        res = subprocess.run(
            ["Rscript", str(ROOT / "code" / "r" / name)],
            capture_output=True,
            text=True,
            check=True,
        )
        for line in res.stdout.splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                out[key.strip()] = value.strip()
    return out


def r_version() -> str:
    res = subprocess.run(["Rscript", "--version"], capture_output=True, text=True, check=True)
    text = (res.stdout or res.stderr).strip().splitlines()
    return text[0] if text else "unknown"


def record_problems() -> list[str]:
    """What is wrong with the committed record, if anything (used by CI and the release gate)."""
    if not RECORD.exists():
        return ["no research/R_CHECK.json: run `make check` on a machine with R"]
    rec = json.loads(RECORD.read_text(encoding="utf-8"))
    out = []
    if rec.get("match") is not True:
        out.append("research/R_CHECK.json does not record a match")
    if rec.get("numbers_sha256") != numbers_fingerprint(all_numbers()):
        out.append("the numbers changed since R was last run: run `make check` on a machine with R")
    if rec.get("r_code_sha256") != r_code_fingerprints():
        out.append("the R code changed since R was last run: run `make check` on a machine with R")
    return out


def main() -> int:
    if shutil.which("Rscript") is None:
        print("R is not installed here: the R check runs on Nick's machine, not in CI")
        return 0
    python_numbers = all_numbers()
    r_numbers = run_r()
    if r_numbers != python_numbers:
        for key in sorted(set(python_numbers) | set(r_numbers)):
            if python_numbers.get(key) != r_numbers.get(key):
                print(f"MISMATCH {key}: Python {python_numbers.get(key)!r}, R {r_numbers.get(key)!r}")
        print("R and Python disagree: research/R_CHECK.json not updated")
        return 1
    record = {
        "numbers": len(python_numbers),
        "numbers_sha256": numbers_fingerprint(python_numbers),
        "r_code_sha256": r_code_fingerprints(),
        "r_version": r_version(),
        "match": True,
    }
    old = json.loads(RECORD.read_text(encoding="utf-8")) if RECORD.exists() else {}
    if {k: old.get(k) for k in record} == record:
        print(f"R matches Python ({record['numbers']} numbers); record unchanged ({old.get('checked')})")
    else:
        record["checked"] = dt.date.today().isoformat()
        RECORD.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"R matches Python ({record['numbers']} numbers); wrote {RECORD.relative_to(ROOT)}")
    print("NEKPRESS_GUIDE_R_CHECK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
