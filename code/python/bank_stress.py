"""Module 1: liquidity and solvency for the made-up country bank of 1907.

The bank of the book's Chapter 1 box owes depositors $100,000 and owns
$10,000 in vault cash, a $15,000 balance with a bank in Portland and $95,000
in loans. If Portland will not send its balance, every dollar paid beyond the
vault cash must come from selling loans before they are due, at a discount d.

Standard library only. Run:  python code/python/bank_stress.py
"""

from __future__ import annotations

DEPOSITS = 100_000
VAULT = 10_000
PORTLAND = 15_000
LOANS = 95_000
EQUITY = VAULT + PORTLAND + LOANS - DEPOSITS  # 20,000
DISCOUNTS = (0.10, 0.20, 0.30, 0.40, 0.50)

# The Knickerbocker run, 22 October 1907 (Morning Oregonian, 23 October 1907, p. 1;
# Sprague, History of Crises, 1910, p. 251). See data/m01_knickerbocker.csv.
KNICK_CASH = 8_000_000
KNICK_MINUTES = 180  # 9:30 to 12:30
KNICK_DEPOSITS = 62_000_000

# Silicon Valley Bank, 9 March 2023 (Board of Governors, Review, April 2023, p. 4).
SVB_OUTFLOW_BN = 40  # "over $40 billion" in one day
SVB_SHARE_PCT = 85  # outflow plus the $100 billion expected next day, "roughly 85 percent"


def max_payable(d: float, portland_sent: bool = False) -> float:
    """Most the bank can pay in one day: cash on hand plus everything its loans fetch at discount d."""
    cash = VAULT + (PORTLAND if portland_sent else 0)
    return cash + LOANS * (1 - d)


def insolvency_point(d: float) -> float:
    """Withdrawals W at which fire-sale losses use up the bank's $20,000 of equity.

    Paying W beyond the vault cash means selling (W - VAULT) / (1 - d) of loans,
    losing d / (1 - d) of every dollar raised. Equity is gone when that loss
    reaches EQUITY: W* = VAULT + EQUITY * (1 - d) / d.
    """
    return VAULT + EQUITY * (1 - d) / d


def stress_table() -> list[dict[str, float]]:
    rows = []
    for d in DISCOUNTS:
        w_star = insolvency_point(d)
        cap = max_payable(d)
        rows.append({"d": d, "w_star": w_star, "cap": cap, "binding": min(w_star, cap)})
    return rows


def money(x: float) -> str:
    return f"${x:,.0f}"


def numbers() -> dict[str, str]:
    out = {
        "m1.deposits": money(DEPOSITS),
        "m1.vault": money(VAULT),
        "m1.portland": money(PORTLAND),
        "m1.loans": money(LOANS),
        "m1.equity": money(EQUITY),
        "m1.first_day": money(VAULT),
        "m1.with_portland": money(VAULT + PORTLAND),
    }
    for row in stress_table():
        k = f"{row['d'] * 100:.0f}"
        out[f"m1.wstar_{k}"] = money(row["w_star"])
        out[f"m1.cap_{k}"] = money(row["cap"])
    # Loss on raising the second $10,000 of the book's $20,000 day, at a 20 per cent discount.
    sold = 10_000 / (1 - 0.20)
    out["m1.sold_20"] = money(sold)
    out["m1.loss_20"] = money(sold - 10_000)
    out["m1.equity_after_20"] = money(EQUITY - (sold - 10_000))
    per_minute = KNICK_CASH / KNICK_MINUTES
    out["m1.knick_per_minute"] = money(per_minute)
    out["m1.knick_share_pct"] = f"{KNICK_CASH / KNICK_DEPOSITS * 100:.1f}"
    out["m1.svb_outflow_bn"] = f"{SVB_OUTFLOW_BN}"
    out["m1.svb_share_pct"] = f"{SVB_SHARE_PCT}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
