"""Read the guide's data files: one row per figure, with its source.

Every data file has a `key` column and a `value` column (and dates files a
`date` column), so the programs look figures up by name, never by position.
"""

from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


def load(name: str) -> dict[str, float]:
    """{key: value} from data/<name>."""
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return {row["key"]: float(row["value"]) for row in csv.DictReader(fh)}


def load_dates(name: str) -> dict[str, dt.date]:
    """{key: date} from a dates file in data/."""
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return {row["key"]: dt.date.fromisoformat(row["date"]) for row in csv.DictReader(fh)}


def money(x: float) -> str:
    """Whole dollars with commas: 56666.67 -> '$56,667'."""
    return f"${x:,.0f}"


def millions(x: float) -> str:
    """Dollars in millions to one decimal: 14178191.5 -> '$14.2 million'."""
    return f"${x / 1e6:,.1f} million"


def pct(x: float, places: int = 1) -> str:
    """A share as a per-cent figure: 0.45741 -> '45.7'."""
    return f"{x * 100:.{places}f}"


def load_rows(name: str) -> list[dict[str, str]]:
    """Every row of data/<name>, as text, for files with several columns of values."""
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))
