"""Module 4: what a central bank does.

Part 1 prices a rediscount: a country bank's three-month bill, discounted
for a customer and then rediscounted at a central bank, in calm times and
in a panic. Part 2 shows why a higher bank rate draws gold, with a made-up
shipping cost. Part 3 works with the Bank of England's own figures for the
autumn of 1907 (data/m04_boe_1907.csv): changes, percentage changes and the
days between them.

Standard library only. Run:  python code/python/central_bank.py
"""

from __future__ import annotations

import datetime as dt

from guide_data import load_rows, money

# Part 1: a made-up bill (illustration).
FACE = 10_000
MONTHS = 3
CUSTOMER_RATE = 0.06  # what the country bank charges its customer, a year
CALM_RATE = 0.05  # a central bank's rate in calm times (made up)
PANIC_RATE = 0.07  # the Bank of England's rate from 7 November 1907

# Part 2: a made-up lender choosing between two money markets.
SUM = 100_000  # pounds
FOREIGN_RATE = 0.04  # rate abroad, a year (made up)
SHIP_COST = 0.005  # cost of shipping and insuring gold, as a share of the sum (made up)
BOE_RATES = (0.045, 0.07)

BOE = {row["key"]: row for row in load_rows("m04_boe_1907.csv")}


def discount(face: float, rate: float, months: float = MONTHS) -> float:
    """What a lender pays today for a bill of `face` due in `months`, at a yearly rate."""
    return face - face * rate * months / 12


def extra_interest(london: float, foreign: float = FOREIGN_RATE, months: float = MONTHS) -> float:
    return SUM * (london - foreign) * months / 12


def bullion(key: str) -> float:
    return float(BOE[key]["bullion_thousand_gbp"])


def proportion(key: str) -> float:
    return float(BOE[key]["reserve_proportion_pct"])


def date(key: str) -> dt.date:
    return dt.date.fromisoformat(BOE[key]["date"])


def numbers() -> dict[str, str]:
    to_customer = discount(FACE, CUSTOMER_RATE)
    calm = discount(FACE, CALM_RATE)
    panic = discount(FACE, PANIC_RATE)
    cost = SUM * SHIP_COST
    out = {
        "m4.face": money(FACE),
        "m4.to_customer": money(to_customer),
        "m4.calm": money(calm),
        "m4.panic": money(panic),
        "m4.calm_gain": money(calm - to_customer),
        "m4.panic_loss": money(to_customer - panic),
        "m4.ship_cost": f"{cost:,.0f}",
        "m4.breakeven_gap": f"{SHIP_COST / (MONTHS / 12) * 100:.1f}",
    }
    for r in BOE_RATES:
        out[f"m4.extra_{round(r * 1000)}"] = f"{extra_interest(r):,.0f}"
    fall = bullion("oct31") - bullion("nov07")
    rise_dec = bullion("dec11") - bullion("nov07")
    rise_jan = bullion("jan_end") - bullion("nov07")
    days_dec = (date("dec11") - date("nov07")).days
    out.update(
        {
            "m4.fall_m": f"{fall / 1000:.1f}",
            "m4.fall_pct": f"{fall / bullion('oct31') * 100:.1f}",
            "m4.rise_dec_m": f"{rise_dec / 1000:.1f}",
            "m4.rise_dec_pct": f"{rise_dec / bullion('nov07') * 100:.1f}",
            "m4.rise_jan_m": f"{rise_jan / 1000:.1f}",
            "m4.rise_jan_pct": f"{rise_jan / bullion('nov07') * 100:.1f}",
            "m4.oct_to_jan_pct": f"{(bullion('jan_end') / bullion('oct31') - 1) * 100:.1f}",
            "m4.days_dec": f"{days_dec}",
            "m4.per_week_m": f"{rise_dec / days_dec * 7 / 1000:.1f}",
            "m4.days_at_45": f"{(date('oct31') - date('aug15')).days}",
            "m4.proportion_rise": f"{proportion('jan_end') - proportion('nov07'):.1f}",
            **{f"m4.gold_{k}_m": f"{bullion(k) / 1000:.1f}" for k in ("oct31", "nov07", "dec11", "jan_end")},
        }
    )
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
