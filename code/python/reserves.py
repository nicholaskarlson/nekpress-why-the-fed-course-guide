"""Module 2: reserves, the reserve pyramid and the Comptroller's count of 1907.

Part 1 follows the made-up country bank of the book's Chapter 2 box: $100,000
of deposits, a 15 per cent reserve, two-fifths of it in its own vault. Part 2
follows its $15,000 balance up the reserve pyramid at the legal minimums and
counts the cash that stands behind it. Part 3 recomputes the Comptroller's own
percentages for 22 August 1907 from the dollar figures he printed.

Standard library only. Run:  python code/python/reserves.py
"""

from __future__ import annotations

from guide_data import load, millions, money, pct

# Part 1: the made-up bank (book, Chapter 2 box).
DEPOSITS = 100_000
VAULT = 10_000
BALANCE = 15_000  # on deposit with its correspondent in a reserve city

# The 1907 rules (Comptroller's report, 1907, p. 15).
COUNTRY_RATE = 0.15  # country banks' required reserve
COUNTRY_VAULT_SHARE = 0.40  # two-fifths of it in the bank
RC_RATE = 0.25  # reserve city banks' required reserve
RC_NY_SHARE = 0.50  # half of it may be on deposit in a central reserve city
CENTRAL_RATE = 0.25  # central reserve city banks: all of it in the vault

C1907 = load("m02_reserves_1907.csv")


def made_up_bank() -> dict[str, float]:
    required = COUNTRY_RATE * DEPOSITS
    return {
        "required": required,
        "required_vault": COUNTRY_VAULT_SHARE * required,
        "held": VAULT + BALANCE,
        "excess": VAULT + BALANCE - required,
    }


def cash_per_balance_dollar(rc_ny_share: float = RC_NY_SHARE) -> float:
    """Cash, anywhere in the pyramid, behind one dollar of a country bank's balance.

    The reserve city bank must hold RC_RATE of the deposit as reserve; it may keep
    RC_NY_SHARE of that in New York and must keep the rest as cash. The New York
    bank must keep CENTRAL_RATE of what it holds for the reserve city bank as cash.
    """
    rc_reserve = RC_RATE
    rc_cash = rc_reserve * (1 - rc_ny_share)
    ny_cash = rc_reserve * rc_ny_share * CENTRAL_RATE
    return rc_cash + ny_cash


def pyramid() -> dict[str, float]:
    c = cash_per_balance_dollar()
    behind_balance = BALANCE * c
    return {
        "rc_reserve": BALANCE * RC_RATE,
        "rc_cash": BALANCE * RC_RATE * (1 - RC_NY_SHARE),
        "ny_deposit": BALANCE * RC_RATE * RC_NY_SHARE,
        "ny_cash": BALANCE * RC_RATE * RC_NY_SHARE * CENTRAL_RATE,
        "behind_balance": behind_balance,
        "cash_total": VAULT + behind_balance,
        "cash_share": (VAULT + behind_balance) / (VAULT + BALANCE),
        "per_dollar": c,
        "legal_minimum_share": COUNTRY_VAULT_SHARE + (1 - COUNTRY_VAULT_SHARE) * c,
    }


def comptroller() -> dict[str, float]:
    """Ratios from the dollar figures the Comptroller printed for 22 August 1907."""
    d = C1907
    parts = d["rc_with_central"] + d["rc_redemption"] + d["rc_cash"]
    central_excess = d["central_held"] - CENTRAL_RATE * d["central_liab"]
    rc_excess = d["rc_held"] - RC_RATE * d["rc_liab"]
    return {
        "central_ratio": d["central_held"] / d["central_liab"],
        "rc_ratio": d["rc_held"] / d["rc_liab"],
        "rc_elsewhere": d["rc_with_central"] / d["rc_held"],
        "rc_cash_share": d["rc_cash"] / d["rc_held"],
        "parts_minus_total": parts - d["rc_held"],
        "country_ratio_required": d["country_required"] / d["country_liab"],
        "central_excess": central_excess,
        "rc_excess": rc_excess,
        "excess_total": central_excess + rc_excess,
        "treasury_vs_rc_reserve": d["treasury_deposits"] / d["rc_held"],
        "treasury_vs_excess": d["treasury_deposits"] / (central_excess + rc_excess),
    }


def numbers() -> dict[str, str]:
    b = made_up_bank()
    p = pyramid()
    c = comptroller()
    return {
        "m2.required": money(b["required"]),
        "m2.required_vault": money(b["required_vault"]),
        "m2.held": money(b["held"]),
        "m2.excess": money(b["excess"]),
        "m2.rc_reserve": money(p["rc_reserve"]),
        "m2.rc_cash": money(p["rc_cash"]),
        "m2.ny_deposit": money(p["ny_deposit"]),
        "m2.ny_cash": money(p["ny_cash"]),
        "m2.behind_balance": money(p["behind_balance"]),
        "m2.cash_total": money(p["cash_total"]),
        "m2.behind_balance_h100": money(BALANCE * cash_per_balance_dollar(1.0)),
        "m2.cash_share_pct": pct(p["cash_share"]),
        "m2.per_thousand": f"${p['per_dollar'] * 1000:,.2f}",
        "m2.legal_minimum_pct": pct(p["legal_minimum_share"]),
        "m2.central_ratio_pct": pct(c["central_ratio"], 2),
        "m2.rc_ratio_pct": pct(c["rc_ratio"], 2),
        "m2.report_central_pct": f"{C1907['report_central_pct']:.2f}",
        "m2.report_rc_pct": f"{C1907['report_rc_pct']:.2f}",
        "m2.rc_elsewhere_pct": pct(c["rc_elsewhere"]),
        "m2.rc_cash_share_pct": pct(c["rc_cash_share"]),
        "m2.parts_gap": money(abs(c["parts_minus_total"])),
        "m2.country_required_pct": pct(c["country_ratio_required"], 2),
        "m2.central_excess": millions(c["central_excess"]),
        "m2.rc_excess": millions(c["rc_excess"]),
        "m2.excess_total": millions(c["excess_total"]),
        "m2.treasury": money(C1907["treasury_deposits"]),
        "m2.treasury_vs_rc_pct": pct(c["treasury_vs_rc_reserve"]),
        "m2.treasury_vs_excess": f"{c['treasury_vs_excess']:.2f}",
    }


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
