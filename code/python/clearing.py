"""Module 3: clearing, loan certificates, and stocks and flows.

Part 1 nets a day's payments among four made-up banks, to show how much cash
clearing saves. Part 2 prices a loan certificate on the New York terms of
1907: up to 75 per cent of the market value pledged, at 6 per cent a year.
Part 3 works with the committee's and Andrew's own figures: stocks, flows,
shares and a count of days.

Standard library only. Run:  python code/python/clearing.py
"""

from __future__ import annotations

from guide_data import load, load_dates, money, pct

BANKS = ("A", "B", "C", "D")
# What each made-up bank owes each other bank at the end of a day, in dollars
# (row pays column). Invented for illustration.
OWES = {
    "A": {"B": 50_000, "C": 30_000, "D": 20_000},
    "B": {"A": 40_000, "C": 25_000, "D": 10_000},
    "C": {"A": 35_000, "B": 30_000, "D": 15_000},
    "D": {"A": 20_000, "B": 15_000, "C": 30_000},
}

NY = load("m03_clearing_1907.csv")
DATES = load_dates("m03_dates_1907.csv")


def gross_total() -> float:
    return sum(sum(row.values()) for row in OWES.values())


def net_positions() -> dict[str, float]:
    """What each bank receives minus what it pays: positive = owed money at the clearing."""
    out = {b: 0.0 for b in BANKS}
    for payer, row in OWES.items():
        for payee, amount in row.items():
            out[payer] -= amount
            out[payee] += amount
    return out


def bilateral_total() -> float:
    """Cash needed if each pair of banks settles only the difference between them."""
    total = 0.0
    for i, a in enumerate(BANKS):
        for b in BANKS[i + 1 :]:
            total += abs(OWES[a].get(b, 0) - OWES[b].get(a, 0))
    return total


def multilateral_total() -> float:
    """Cash needed when the clearinghouse nets everyone at once: the sum of the net debits."""
    return sum(-x for x in net_positions().values() if x < 0)


def certificate(debit: float, months: float = 1) -> dict[str, float]:
    """Collateral needed and interest owed to cover a clearing debit with certificates."""
    ltv = NY["ltv_pct"] / 100
    return {
        "collateral": debit / ltv,
        "interest": debit * NY["interest_pct"] / 100 * months / 12,
        "cushion": 1 - ltv,
    }


def numbers() -> dict[str, str]:
    net = net_positions()
    debtor = min(net, key=net.get)
    debit = -net[debtor]
    cert = certificate(debit)
    first, printed, last = DATES["first_issue"], DATES["printed_first_issue"], DATES["final_cancellation"]
    out = {
        "m3.gross": money(gross_total()),
        "m3.bilateral": money(bilateral_total()),
        "m3.multilateral": money(multilateral_total()),
        "m3.multilateral_pct": pct(multilateral_total() / gross_total()),
        "m3.debtor": debtor,
        "m3.debit": money(debit),
        "m3.collateral": money(cert["collateral"]),
        "m3.interest_month": money(cert["interest"]),
        "m3.cushion_pct": pct(cert["cushion"], 0),
        "m3.chicago_ltv_pct": pct(100 / NY["chicago_cover_pct"]),
        "m3.gross_issue": money(NY["gross_issue"]),
        "m3.max_outstanding": money(NY["max_outstanding"]),
        "m3.andrew_large": money(NY["andrew_large"]),
        "m3.peak_share_pct": pct(NY["max_outstanding"] / NY["gross_issue"]),
        "m3.ny_share_of_andrew_pct": pct(NY["gross_issue"] / NY["andrew_large"]),
        "m3.largest_share_pct": pct(NY["largest_bank"] / NY["gross_issue"]),
        "m3.banks_took_pct": pct(NY["banks_took"] / NY["banks_members"], 0),
        "m3.avg_certificate": money(NY["gross_issue"] / NY["certificates"]),
        "m3.cities_used_pct": pct(NY["andrew_cities_used"] / NY["andrew_cities"]),
        "m3.days_from_first": f"{(last - first).days}",
        "m3.days_from_printed": f"{(last - printed).days}",
        "m3.weeks_from_first": f"{(last - first).days / 7:g}",
    }
    for b in BANKS:
        out[f"m3.net_{b}"] = ("receives " if net[b] > 0 else "pays " if net[b] < 0 else "") + money(abs(net[b]))
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
