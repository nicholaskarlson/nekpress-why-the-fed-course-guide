"""The R programs must print exactly the numbers the Python programs compute.

Runs only on a machine with R, never in CI (GitHub sets CI=true). CI checks
the local record instead: tests/test_r_record.py.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from guide_numbers import all_numbers

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(
    shutil.which("Rscript") is None or os.environ.get("CI") == "true",
    reason="R runs on Nick's machine, not here",
)
def test_r_matches_python():
    out = {}
    for script in ("run_model.R", "bank_stress.R"):
        res = subprocess.run(
            ["Rscript", str(ROOT / "code" / "r" / script)],
            capture_output=True, text=True, check=True,
        )
        for line in res.stdout.splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                out[key.strip()] = value.strip()
    assert out == all_numbers()
