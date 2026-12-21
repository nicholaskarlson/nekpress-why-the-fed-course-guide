"""Module 6: ownership and control of a Federal Reserve Bank.

Part 1 runs the same year's earnings through the three versions of the
earnings rule in 1913 (data/m06_earnings_rules.csv): the House bill, the
Senate bill and the law. It reproduces the House committee's own worked
example and asks who gets the next dollar once the surplus is full.
Part 2 is a made-up case of the principal-agent problem: what a cut in the
rate charged to member banks gains the members and costs the United States.

Standard library only. Run:  python code/python/ownership.py
"""

from __future__ import annotations

from guide_data import load_rows, money

RULES = {
    row["key"]: {k: float(v) for k, v in row.items() if k.endswith("_pct")}
    for row in load_rows("m06_earnings_rules.csv")
}

# The House committee's own example (House Report No. 69, pp. 37-38).
CAPITAL = 100_000_000
RATE = 0.09  # "roughly" the national banks' earning rate, the committee's assumption

# A made-up member bank (book, Chapter 6): $100,000 of capital and surplus, $3,000 paid in.
PAID_IN = 3_000

# Part 2, made up: a Reserve Bank's loans to its members, and a cut in its rate.
MEMBER_LOANS = 10_000_000
RATE_CUT = 0.01


def split(version: str, earnings: float, capital: float = CAPITAL, surplus_full: bool = False) -> dict[str, float]:
    """Where one year's net earnings go under a version of section 7."""
    r = RULES[version]
    dividend = min(earnings, capital * r["dividend_pct"] / 100)
    rest = earnings - dividend
    to_surplus = 0.0 if surplus_full else rest * r["surplus_share_pct"] / 100
    remainder = rest - to_surplus
    return {
        "dividend": dividend,
        "surplus": to_surplus,
        "us": remainder * r["excess_us_pct"] / 100,
        "banks": remainder * r["excess_banks_pct"] / 100,
        "depositors": remainder * r["excess_depositors_pct"] / 100,
    }


def numbers() -> dict[str, str]:
    out = {"m6.capital": money(CAPITAL), "m6.earnings": money(CAPITAL * RATE)}
    for v in RULES:
        for part, x in split(v, CAPITAL * RATE).items():
            out[f"m6.{v}_{part}"] = money(x)
        for part, x in split(v, CAPITAL * RATE, surplus_full=True).items():
            out[f"m6.{v}_full_{part}"] = money(x)
        out[f"m6.{v}_small_dividend"] = money(PAID_IN * RULES[v]["dividend_pct"] / 100)
    for v in ("house", "law"):
        base = split(v, CAPITAL * RATE)
        for part, x in split(v, CAPITAL * 0.12).items():
            out[f"m6.try12_{v}_{part}"] = money(x)
            out[f"m6.try12_{v}_{part}_more"] = money(x - base[part])
    saving = MEMBER_LOANS * RATE_CUT
    out["m6.rate_cut_saving"] = money(saving)
    out["m6.rate_cut_law_us_loss"] = money(saving * RULES["law"]["excess_us_pct"] / 100)
    house_banks_loss = saving * RULES["house"]["excess_banks_pct"] / 100
    out["m6.rate_cut_house_us_loss"] = money(saving * RULES["house"]["excess_us_pct"] / 100)
    out["m6.rate_cut_house_banks_net"] = money(saving - house_banks_loss)
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
