"""Module 5: two theories of regulation, put to the records.

Part 1 is a made-up illustration of concentrated gains and spread-out costs.
Part 2 codes the 1912 plan and the 1913 law feature by feature
(data/m05_governance.csv) and tallies which theory each feature fits, then
recodes one feature to show how much a tally can rest on one choice.
Part 3 dates each account of the island (data/m05_accounts.csv).

Standard library only. Run:  python code/python/regulation.py
"""

from __future__ import annotations

from guide_data import load_rows

# Part 1: concentrated gains, spread-out costs (made up).
BANKS = 100
GAIN_PER_BANK = 10_000
HOUSEHOLDS = 20_000_000

CODES = ("capture", "mixed", "public")
FEATURES = load_rows("m05_governance.csv")
ACCOUNTS = {row["key"]: row for row in load_rows("m05_accounts.csv")}
MEETING_YEAR, MEETING_MONTH = 1910, 11

# The six men on Forbes's list and in later accounts (book, Chapter 5).
PARTY = {"New York banking houses": 3, "Treasury": 1, "Senate": 1, "the senator's secretary": 1}


def tally(document: str, recode: dict[str, str] | None = None) -> dict[str, int]:
    recode = recode or {}
    out = {c: 0 for c in CODES}
    for row in FEATURES:
        if row["document"] == document:
            out[recode.get(row["key"], row["code"])] += 1
    return out


def gap(key: str) -> tuple[int, str]:
    """How long after November 1910 an account was written: months if the month is known, else years."""
    row = ACCOUNTS[key]
    year = int(row["year"])
    if row["month"]:
        return (year - MEETING_YEAR) * 12 + int(row["month"]) - MEETING_MONTH, "months"
    return year - MEETING_YEAR, "years"


def numbers() -> dict[str, str]:
    total_gain = BANKS * GAIN_PER_BANK
    out = {
        "m5.total_gain": f"${total_gain:,.0f}",
        "m5.cost_per_household_cents": f"{total_gain / HOUSEHOLDS * 100:.0f}",
        "m5.stakes_ratio": f"{GAIN_PER_BANK / (total_gain / HOUSEHOLDS):,.0f}",
        "m5.party_total": f"{sum(PARTY.values())}",
        "m5.party_ny_pct": f"{PARTY['New York banking houses'] / sum(PARTY.values()) * 100:.0f}",
        "m5.plan_elected_pct": f"{5 / 5 * 100:.0f}",
        "m5.law_elected_pct": f"{6 / 9 * 100:.1f}",
        "m5.law_represent_banks_pct": f"{3 / 9 * 100:.1f}",
    }
    for doc in ("plan", "law"):
        for code, n in tally(doc).items():
            out[f"m5.{doc}_{code}"] = f"{n}"
    for code, n in tally("law", {"law_directors": "capture"}).items():
        out[f"m5.law_recoded_{code}"] = f"{n}"
    for key in ACCOUNTS:
        n, unit = gap(key)
        out[f"m5.gap_{key}"] = f"{n} {unit}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
