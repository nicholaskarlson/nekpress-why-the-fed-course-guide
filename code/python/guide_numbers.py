"""Collect every computed number the guide prints into build/numbers.json.

The guide's text never types a computed number. It writes {{key}}, and
scripts/render.py fills in the value computed here, so the text and the code
cannot disagree.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import balance_sheet  # noqa: E402
import bank_stress  # noqa: E402
import central_bank  # noqa: E402
import clearing  # noqa: E402
import districts  # noqa: E402
import farm_credit  # noqa: E402
import market_areas  # noqa: E402
import networks  # noqa: E402
import note_issue  # noqa: E402
import ownership  # noqa: E402
import policy_tools  # noqa: E402
import regulation  # noqa: E402
import reserves  # noqa: E402
import run_model  # noqa: E402

MODULES = (
    run_model,
    bank_stress,
    reserves,
    clearing,
    central_bank,
    regulation,
    ownership,
    note_issue,
    districts,
    farm_credit,
    market_areas,
    networks,
    balance_sheet,
    policy_tools,
)


def all_numbers() -> dict[str, str]:
    out: dict[str, str] = {}
    for module in MODULES:
        for key, value in module.numbers().items():
            if key in out:
                raise SystemExit(f"duplicate key {key}")
            out[key] = value
    return out


def main() -> int:
    target = HERE.parents[1] / "build" / "numbers.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    data = all_numbers()
    target.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{target.relative_to(HERE.parents[1])}: {len(data)} numbers")
    print("NEKPRESS_GUIDE_NUMBERS_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
