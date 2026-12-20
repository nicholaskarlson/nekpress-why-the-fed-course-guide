"""Module 1: liquidity and solvency for the made-up country bank of 1907.

The bank of the book's Chapter 1 box owes depositors $100,000 and owns
$10,000 in vault cash, a $15,000 balance with a bank in Portland and $95,000
in loans. If Portland will not send its balance, every dollar paid beyond the
vault cash must come from selling loans before they are due, at a discount d.

Standard library only. Run:  python code/python/bank_stress.py
"""

from __future__ import annotations

from guide_data import load, money

DEPOSITS = 100_000
VAULT = 10_000
PORTLAND = 15_000
LOANS = 95_000
EQUITY = VAULT + PORTLAND + LOANS - DEPOSITS  # 20,000
DISCOUNTS = (0.10, 0.20, 0.30, 0.40, 0.50)

# The Knickerbocker run (22 October 1907) and Silicon Valley Bank (9 March 2023)
# come from the data files, each row with its source.
KNICK = load("m01_knickerbocker.csv")
SVB = load("m01_svb_2023.csv")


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
        # A one-day run can reach the insolvency point only if the bank can pay that much.
        out[f"m1.reach_{k}"] = "yes" if row["w_star"] <= row["cap"] else "no"
    # Loss on raising the second $10,000 of the book's $20,000 day, at a 20 per cent discount.
    sold = 10_000 / (1 - 0.20)
    out["m1.sold_20"] = money(sold)
    out["m1.loss_20"] = money(sold - 10_000)
    out["m1.equity_after_20"] = money(EQUITY - (sold - 10_000))
    out.update(knickerbocker())
    out["m1.svb_outflow_bn"] = f"{SVB['outflow_9mar_bn']:.0f}"
    out["m1.svb_share_pct"] = f"{SVB['share_pct']:.0f}"
    # The discount at which running out of equity and running out of cash meet:
    # VAULT + EQUITY (1 - d) / d = VAULT + LOANS (1 - d)  gives  d = EQUITY / LOANS.
    out["m1.d_cross_pct"] = f"{EQUITY / LOANS * 100:.1f}"
    return out


def knickerbocker() -> dict[str, str]:
    """A rate and a share from the data file (Work the numbers)."""
    per_minute = KNICK["run_cash"] / KNICK["run_minutes"]
    share = KNICK["run_cash"] / KNICK["deposits"]
    return {
        "m1.knick_per_minute": money(per_minute),
        "m1.knick_share_pct": f"{share * 100:.1f}",
    }


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
