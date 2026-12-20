"""Module 12: a central bank's balance sheet.

Part 1 works a made-up reserve cut and a made-up fair test of it. Part 2
reads the twelve Reserve Banks' combined balance sheet for the seven weeks
from 20 November to 31 December 1914, checks that every week balances,
and finds the week that does not. Part 3 sets the sheet of 1914 beside
the Reserve Banks' combined sheet of 16 December 2026.

Standard library only. Run:  python code/python/balance_sheet.py
"""

from __future__ import annotations

from guide_data import load, load_rows, money

WEEKS = load_rows("m12_exhibit_k_weekly.csv")
DEC4 = load("m12_dec4_reserve_deposits.csv")
OTHER = load("m12_1914_other.csv")
H41 = load("m12_h41_2026.csv")

DEPOSITS = 1_000_000  # a made-up bank's demand deposits, in dollars
# A made-up fair test: loans of national and state banks in the same towns, millions of dollars.
NATIONAL = (50.0, 53.0)  # before and after 16 November
STATE = (20.0, 20.8)

RESOURCES = ("total_cash", "bills_discounted", "investments", "other_resources")
LIABILITIES = ("reserve_deposits", "notes", "capital")


def n(row: dict[str, str], key: str) -> int:
    return int(row[key])


def balances(row: dict[str, str]) -> bool:
    res = sum(n(row, k) for k in RESOURCES)
    liab = sum(n(row, k) for k in LIABILITIES)
    return res == n(row, "total_resources") == liab == n(row, "total_liabilities")


def millions(thousands: float) -> str:
    return f"{thousands / 1000:.1f}"


def pct(part: float, whole: float, digits: int = 1) -> str:
    return f"{part / whole * 100:.{digits}f}"


def numbers() -> dict[str, str]:
    out: dict[str, str] = {}
    # Part 1: the reserve cut, per DEPOSITS of demand deposits.
    for cls in ("central_reserve", "reserve_city", "country"):
        old, new = OTHER[f"old_{cls}_pct"], OTHER[f"new_{cls}_pct"]
        out[f"m12.freed_{cls}"] = money(DEPOSITS * (old - new) / 100)
        out[f"m12.mult_old_{cls}"] = f"{100 / old:.2f}"
        out[f"m12.mult_new_{cls}"] = f"{100 / new:.2f}"
    out["m12.deposits"] = money(DEPOSITS)
    freed = DEPOSITS * (OTHER["old_reserve_city_pct"] - OTHER["new_reserve_city_pct"]) / 100
    out["m12.max_new_deposits"] = money(freed * 100 / OTHER["new_reserve_city_pct"])
    nat = (NATIONAL[1] / NATIONAL[0] - 1) * 100
    sta = (STATE[1] / STATE[0] - 1) * 100
    out["m12.did_national"] = f"{nat:.1f}"
    out["m12.did_state"] = f"{sta:.1f}"
    out["m12.did"] = f"{nat - sta:.1f}"
    # Part 2: the weekly sheets of 1914.
    out["m12.weeks"] = str(len(WEEKS))
    out["m12.weeks_balanced"] = str(sum(balances(r) for r in WEEKS))
    out["m12.cash_parts_ok"] = "yes" if all(
        n(r, "gold") + n(r, "legal_tender") == n(r, "total_cash") for r in WEEKS
    ) else "no"
    dec4 = next(r for r in WEEKS if r["date"] == "1914-12-04")
    column = sum(DEC4.values())
    out["m12.dec4_printed"] = f"{n(dec4, 'reserve_deposits'):,}"
    out["m12.dec4_column"] = f"{column:,.0f}"
    out["m12.dec4_gap"] = f"{n(dec4, 'reserve_deposits') - column:,.0f}"
    out["m12.dec4_gap_m"] = f"{(n(dec4, 'reserve_deposits') - column) / 1000:.0f}"
    for bank, value in DEC4.items():
        out[f"m12.dec4_{bank}"] = f"{value:,.0f}"
    fixed = column + n(dec4, "notes") + n(dec4, "capital")
    out["m12.dec4_fixed_balances"] = "yes" if fixed == n(dec4, "total_liabilities") else "no"
    first, last = WEEKS[0], WEEKS[-1]
    for tag, row in (("nov20", first), ("dec31", last)):
        total = n(row, "total_resources")
        out[f"m12.cash_share_{tag}"] = pct(n(row, "total_cash"), total)
        out[f"m12.bills_share_{tag}"] = pct(n(row, "bills_discounted"), total)
        out[f"m12.bills_{tag}"] = millions(n(row, "bills_discounted"))
        out[f"m12.notes_{tag}"] = millions(n(row, "notes"))
        out[f"m12.total_{tag}"] = millions(total)
    out["m12.cash_dec31"] = millions(n(last, "total_cash"))
    out["m12.deposits_share_dec31"] = pct(n(last, "reserve_deposits"), n(last, "total_liabilities"))
    out["m12.notes_share_dec31"] = pct(n(last, "notes"), n(last, "total_liabilities"))
    out["m12.capital_share_dec31"] = pct(n(last, "capital"), n(last, "total_liabilities"))
    out["m12.bills_growth"] = f"{n(last, 'bills_discounted') / n(first, 'bills_discounted'):.2f}"
    for i, row in enumerate(WEEKS, start=1):
        out[f"m12.w{i}_cash"] = millions(n(row, "total_cash"))
        out[f"m12.w{i}_bills"] = millions(n(row, "bills_discounted"))
        out[f"m12.w{i}_deposits"] = millions(n(row, "reserve_deposits"))
        out[f"m12.w{i}_notes"] = millions(n(row, "notes"))
        out[f"m12.w{i}_total"] = millions(n(row, "total_resources"))
        out[f"m12.w{i}_ok"] = "yes" if balances(row) else "no"
    out["m12.emergency_ratio"] = f"{OTHER['emergency_currency'] / n(last, 'notes'):.0f}"
    left = OTHER["emergency_currency"] - OTHER["emergency_withdrawn"]
    out["m12.emergency_left_ratio"] = f"{left / n(last, 'notes'):.0f}"
    out["m12.state_members"] = f"{OTHER['state_banks_joined'] + OTHER['trust_companies_joined']:.0f}"
    # Part 3: the combined sheet of 16 December 2026.
    assets = H41["total_assets"]
    out["m12.assets_2026_t"] = f"{assets / 1_000_000:.2f}"
    out["m12.securities_share_2026"] = pct(H41["securities_outright"], assets)
    out["m12.loans_share_2026"] = pct(H41["loans"], assets, 2)
    out["m12.gold_share_2026"] = pct(H41["gold_certificates"], assets, 2)
    out["m12.notes_share_2026"] = pct(H41["notes"], assets)
    out["m12.reserves_share_2026"] = pct(H41["reserve_balances"], assets)
    out["m12.tga_share_2026"] = pct(H41["treasury_general_account"], assets)
    out["m12.capital_share_2026"] = pct(H41["total_capital"], assets, 2)
    out["m12.h41_rounding"] = f"{H41['total_liabilities'] + H41['total_capital'] - assets:.0f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
