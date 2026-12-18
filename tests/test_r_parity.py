"""The R programs must print exactly the numbers the Python programs compute.

Runs only on a machine with R, never in CI (GitHub sets CI=true). CI checks
the local record instead: tests/test_r_record.py.
"""

import os
import shutil

import pytest
import r_check

from guide_numbers import all_numbers


@pytest.mark.skipif(
    shutil.which("Rscript") is None or os.environ.get("CI") == "true",
    reason="R runs on Nick's machine, not here",
)
def test_r_matches_python():
    assert r_check.run_r() == all_numbers()


def test_every_r_module_has_a_python_twin():
    from pathlib import Path

    python_dir = Path(__file__).resolve().parents[1] / "code" / "python"
    for name in r_check.R_SCRIPTS:
        assert (python_dir / name.replace(".R", ".py")).exists(), name
