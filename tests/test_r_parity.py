"""The R programs must print exactly the numbers the Python programs compute."""

import shutil
import subprocess
from pathlib import Path

import pytest

from guide_numbers import all_numbers

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(shutil.which("Rscript") is None, reason="R is not installed here")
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
