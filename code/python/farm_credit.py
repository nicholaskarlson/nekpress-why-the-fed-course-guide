"""Module 9: seasonal credit and the farm.

Part 1 applies the Act's farm rules to made-up loans: a farm-land loan under
section 24, and a six-month crop note discounted at a Reserve Bank. Part 2
works the Board's own records of 1914: the limit Regulation No. 5 put on
six-month farm paper at each Reserve Bank, and the difference between the
rate for farm paper and the rate for 90-day paper at each bank (a paired
comparison). Part 3 finds the season in the Federal Reserve's seasonal credit
of 2024 to 2026: an average for each calendar month and a seasonal index.

Standard library only. Run:  python code/python/farm_credit.py
"""

from __future__ import annotations

import datetime as dt
import statistics

from guide_data import load, load_rows, money

RULES = load("m09_farm_paper_1914.csv")
RATES = load_rows("m08_discount_rates_1914.csv")
BANKS = load_rows("m08_reserve_banks.csv")
WEEKS = load_rows("m09_seasonal_credit.csv")

# Part 1: made-up loans.
FARM_VALUE = 10_000  # actual value of an improved farm
CROP_NOTE = 1_000  # a spring note, repaid when the crop is sold
NOTE_RATE = 0.06  # per cent a year, the farm-paper rate at every Reserve Bank on 1 January 1915

MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)


def discount(face: float, rate: float, months: int) -> float:
    """Interest taken off the face of a note discounted for some months."""
    return face * rate * months / 12


def monthly_means() -> dict[tuple[int, int], float]:
    """Average of the Wednesday levels in each year and month."""
    groups: dict[tuple[int, int], list[float]] = {}
    for row in WEEKS:
        d = dt.date.fromisoformat(row["date"])
        groups.setdefault((d.year, d.month), []).append(float(row["value"]))
    return {k: statistics.fmean(v) for k, v in sorted(groups.items())}


def seasonal_index() -> list[float]:
    """For each calendar month, its average over the years, as a share of the average month (100 = average)."""
    by_month: dict[int, list[float]] = {}
    for (_year, month), mean in monthly_means().items():
        by_month.setdefault(month, []).append(mean)
    month_avg = [statistics.fmean(by_month[m]) for m in range(1, 13)]
    overall = statistics.fmean(month_avg)
    return [100 * a / overall for a in month_avg]


def numbers() -> dict[str, str]:
    out = {
        "m9.farm_value": money(FARM_VALUE),
        "m9.land_loan_max": money(FARM_VALUE * RULES["land_share"] / 100),
        "m9.land_years": f"{RULES['land_years']:.0f}",
        "m9.house_land_months": f"{RULES['house_land_months']:.0f}",
        "m9.land_term_ratio": f"{RULES['land_years'] * 12 / RULES['house_land_months']:.0f}",
        "m9.crop_note": money(CROP_NOTE),
        "m9.note_discount6": money(discount(CROP_NOTE, NOTE_RATE, 6)),
        "m9.note_proceeds6": money(CROP_NOTE - discount(CROP_NOTE, NOTE_RATE, 6)),
        "m9.note_discount3": money(discount(CROP_NOTE, NOTE_RATE, 3)),
        "m9.true_rate6": f"{NOTE_RATE / (1 - NOTE_RATE * 6 / 12) * 100:.2f}",
        "m9.true_rate3": f"{NOTE_RATE / (1 - NOTE_RATE * 3 / 12) * 100:.2f}",
    }
    # Part 2a: Regulation No. 5, 25 per cent of each Reserve Bank's paid-in capital (31 December 1914).
    share = RULES["reg5_share"] / 100
    limits = {row["key"]: float(row["capital_1914"]) * 1000 * share for row in BANKS}
    total_limit = sum(limits.values())
    resources = sum(float(row["resources_1914"]) * 1000 for row in BANKS)
    for key in ("minneapolis", "kansas_city", "dallas", "atlanta", "new_york"):
        out[f"m9.reg5_{key}"] = money(limits[key])
    mpls = next(row for row in BANKS if row["key"] == "minneapolis")
    out["m9.reg5_minneapolis_pct"] = f"{limits['minneapolis'] / (float(mpls['resources_1914']) * 1000) * 100:.1f}"
    out["m9.reg5_total"] = money(total_limit)
    out["m9.reg5_of_resources_pct"] = f"{total_limit / resources * 100:.1f}"
    out["m9.committee_guess"] = money(RULES["committee_guess"])
    out["m9.guess_over_reg5"] = f"{RULES['committee_guess'] / total_limit:.0f}"
    # Part 2b: farm paper against 90-day paper at the same bank (a paired difference, in points).
    for when in ("nov16", "jan1"):
        diffs = [float(r[f"farm_{when}"]) - float(r[f"r90_{when}"]) for r in RATES]
        out[f"m9.spread_{when}_mean"] = f"{statistics.fmean(diffs):.2f}"
        out[f"m9.spread_{when}_max"] = f"{max(diffs):.1f}"
        out[f"m9.spread_{when}_positive"] = str(sum(1 for d in diffs if d > 0))
    farm_jan1 = {float(r["farm_jan1"]) for r in RATES}
    out["m9.farm_jan1_rates"] = str(len(farm_jan1))
    for points, tag in ((1.0, "one"), (0.5, "half")):
        names = [r["bank"] for r in RATES if float(r["farm_jan1"]) - float(r["r90_jan1"]) == points]
        out[f"m9.spread_jan1_{tag}_banks"] = ", ".join(names[:-1]) + " and " + names[-1]
    out["m9.r90_jan1_rates"] = str(len({float(r["r90_jan1"]) for r in RATES}))
    # Part 3: seasonal credit, 2024 to 2026.
    index = seasonal_index()
    peak = max(range(12), key=lambda m: index[m])
    low = min(range(12), key=lambda m: index[m])
    out["m9.sc_weeks"] = str(len(WEEKS))
    out["m9.sc_first"] = WEEKS[0]["date"]
    out["m9.sc_last"] = WEEKS[-1]["date"]
    out["m9.sc_peak_month"] = MONTHS[peak]
    out["m9.sc_peak_index"] = f"{index[peak]:.0f}"
    out["m9.sc_low_month"] = MONTHS[low]
    out["m9.sc_low_index"] = f"{index[low]:.0f}"
    for m in range(12):
        out[f"m9.sc_index_{MONTHS[m][:3].lower()}"] = f"{index[m]:.0f}"
    means = monthly_means()
    # The monthly means behind the index, printed so a reader can redo it.
    for (year, month), mean in means.items():
        out[f"m9.mm_{year}_{MONTHS[month - 1][:3].lower()}"] = f"{mean:.2f}"
    for year in (2024, 2025, 2026):
        weeks = [r for r in WEEKS if r["date"].startswith(str(year))]
        top = max(weeks, key=lambda r: float(r["value"]))
        out[f"m9.sc_max_{year}"] = f"{float(top['value']):.0f}"
        out[f"m9.sc_max_{year}_date"] = top["date"]
        out[f"m9.sc_sep_{year}"] = f"{means[(year, 9)]:.1f}"
        top_month = max(range(1, 13), key=lambda m: means[(year, m)])
        out[f"m9.sc_peak_month_{year}"] = MONTHS[top_month - 1]
    out["m9.sc_dec16"] = f"{float(WEEKS[-1]['value']):.0f}"
    out["m9.seasonal_months_2026"] = f"{RULES['seasonal_months_2026']:.0f}"
    out["m9.ag_months"] = f"{RULES['ag_months']:.0f}"
    out["m9.seasonal_rate_2026"] = f"{RULES['seasonal_rate_2026']:.2f}"
    out["m9.primary_rate_2026"] = f"{RULES['primary_rate_2026']:.2f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
