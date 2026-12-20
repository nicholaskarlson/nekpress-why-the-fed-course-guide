"""The data files are the programs' inputs: every row has a key, a value and
a source, and the figures the book's ledger already holds agree with it."""

import csv
from pathlib import Path

import bank_stress
import reserves
from guide_data import load, load_dates

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def test_model_bank():
    amounts = {r["item"]: int(r["amount_usd"]) for r in rows("m01_model_bank.csv")}
    assert amounts["cash in vault"] == bank_stress.VAULT
    assert amounts["balance with a Portland bank"] == bank_stress.PORTLAND
    assert amounts["loans to farmers and merchants"] == bank_stress.LOANS
    assert amounts["deposits"] == bank_stress.DEPOSITS
    assert amounts["owners' equity"] == bank_stress.EQUITY


def test_knickerbocker_rate_matches_the_dispatch():
    k = load("m01_knickerbocker.csv")
    assert round(k["run_cash"] / k["run_minutes"]) == k["dispatch_rate"]
    assert k["sprague_run_cash"] == k["run_cash"]


def test_comptroller_percentages_reproduced():
    d = load("m02_reserves_1907.csv")
    assert f"{d['central_held'] / d['central_liab'] * 100:.2f}" == f"{d['report_central_pct']:.2f}"
    assert f"{d['rc_held'] / d['rc_liab'] * 100:.2f}" == f"{d['report_rc_pct']:.2f}"
    assert round(d["country_required"] / d["country_liab"], 4) == d["required_country_pct"] / 100


def test_parts_of_the_reserve_as_printed():
    d = load("m02_reserves_1907.csv")
    parts = d["rc_with_central"] + d["rc_redemption"] + d["rc_cash"]
    assert d["rc_held"] - parts == 1  # the report's parts add to $1 less than its total


def test_made_up_bank_matches_the_book_box():
    b = reserves.made_up_bank()
    assert (b["required"], b["required_vault"], b["held"]) == (15_000, 6_000, 25_000)


def test_stock_below_flow_and_days():
    ny = load("m03_clearing_1907.csv")
    dates = load_dates("m03_dates_1907.csv")
    assert ny["max_outstanding"] < ny["gross_issue"]
    assert (dates["final_cancellation"] - dates["first_issue"]).days == 154


def test_every_row_has_a_key_and_a_source():
    for path in DATA.glob("*.csv"):
        for row in rows(path.name):
            assert row["source"].strip(), f"{path.name}: row without a source"
            if "value" in row or "date" in row:
                assert row.get("key", "").strip(), f"{path.name}: row without a key"


def test_boe_rates_rise_in_order():
    rated = [r for r in rows("m04_boe_1907.csv") if r["rate_pct"]]
    rates = [float(r["rate_pct"]) for r in rated[:4]]
    assert rates == sorted(rates) == [4.5, 5.5, 6.0, 7.0]


def test_governance_codes_are_known():
    for row in rows("m05_governance.csv"):
        assert row["code"] in {"capture", "mixed", "public"}
        assert row["document"] in {"plan", "law"}


def test_earnings_rules_divide_the_whole_excess():
    for row in rows("m06_earnings_rules.csv"):
        parts = sum(float(row[k]) for k in ("excess_us_pct", "excess_banks_pct", "excess_depositors_pct"))
        assert parts == 100, row["key"]
    house = {r["key"]: r for r in rows("m06_earnings_rules.csv")}["house"]
    assert (house["dividend_pct"], house["excess_us_pct"], house["excess_banks_pct"]) == ("5", "60", "40")


def test_votes_as_printed():
    v = {r["key"]: r for r in rows("m07_votes_1913.csv")}
    final = v["house_final"]
    assert (final["yeas"], final["nays"], final["not_voting"]) == ("298", "60", "76")
    assert (v["house_sept"]["yeas"], v["senate_dec19"]["nays"]) == ("287", "34")


def test_h41_table_adds_up():
    h = load("m07_h41_2026.csv")
    assert h["notes_outstanding"] - h["not_collateralized"] == h["to_collateralize"] == h["collateral"]
    parts = h["gold_certificates"] + h["sdr_certificates"] + h["securities"] + h["other_assets"]
    assert parts == h["collateral"]


def test_reserve_banks_add_to_the_printed_totals():
    banks = rows("m08_reserve_banks.csv")
    totals = load("m08_totals.csv")
    assert len(banks) == 12
    assert sum(int(b["resources_1914"]) for b in banks) == totals["resources_1914"]  # Exhibit K, 277,844
    assert sum(int(b["capital_1914"]) for b in banks) == totals["capital_1914"]  # Exhibit K, 18,051
    assert abs(sum(int(b["assets_2026"]) for b in banks) - totals["assets_2026"]) <= 2  # H.4.1: rounding
    assert abs(sum(int(b["capital_2026"]) for b in banks) - totals["capital_2026"]) <= 2


def test_discount_rates_as_printed():
    rates = {r["key"]: r for r in rows("m08_discount_rates_1914.csv")}
    assert set(rates) == {r["key"] for r in rows("m08_reserve_banks.csv")}
    allowed = {"5", "5.5", "6", "6.5"}
    for r in rates.values():
        assert {r["r90_nov16"], r["r90_jan1"], r["farm_nov16"], r["farm_jan1"]} <= allowed
    assert rates["new_york"]["r90_jan1"] == "5" and rates["minneapolis"]["r90_nov16"] == "6.5"
    assert rates["cleveland"]["r90_changes"] == "0" and rates["atlanta"]["r90_changes"] == "2"


def test_seasonal_credit_is_weekly_and_ends_with_the_h41_figure():
    import datetime as dt

    weeks = rows("m09_seasonal_credit.csv")
    dates = [dt.date.fromisoformat(w["date"]) for w in weeks]
    assert all((b - a).days == 7 for a, b in zip(dates, dates[1:]))
    assert all(float(w["value"]) >= 0 for w in weeks)
    assert weeks[-1]["date"] == "2026-12-16" and weeks[-1]["value"] == "12"  # H.4.1 table 1, Wednesday level


def test_district9_rows_add_to_the_printed_totals():
    table = {r["key"]: r for r in rows("m11_poll_district9.csv")}
    states = ("montana", "north_dakota", "south_dakota", "minnesota", "wisconsin_n", "michigan_n")
    for s in states:
        parts = sum(int(r[s]) for k, r in table.items() if k != "total")
        assert parts == int(table["total"][s])  # S. Doc. 485, p. 350: 53, 125, 99, 259, 79, 30
    assert sum(int(table["total"][s]) for s in states) == 645


def test_district5_state_tables_match_the_district_table():
    poll = rows("m10_poll_district5.csv")
    first = load("m10_district5_first.csv")
    named = sum(first[k] for k in first if k != "total")
    assert named == first["total"] == 431  # S. Doc. 485, p. 349
    for city in ("richmond", "baltimore", "washington"):
        assert sum(int(r["first"]) for r in poll if r["city"] == city) == first[city]
    for r in poll:
        if r["city"] != "all":
            total = next(t for t in poll if t["state"] == r["state"] and t["city"] == "all")
            assert all(int(r[c]) <= int(total[c]) for c in ("first", "second", "third"))
    extra = sum(int(r["first"]) for r in poll if r["city"] == "all") - first["total"]
    assert extra == load("m10_committee.csv")["wv_cleveland_banks"]  # the book, Chapter 10, note 25


def test_minneapolis_accounts_add_to_the_brief():
    assert sum(load("m11_accounts_1914.csv").values()) == 3329  # S. Doc. 485, p. 235
    ladder = {r["key"]: r for r in rows("m11_ladder.csv")}
    assert ladder["mn_st_paul"]["second"] == "164" and ladder["nd_chicago"]["third"] == "95"


def test_exhibit_k_weekly_rows_and_the_misprint():
    weeks = rows("m12_exhibit_k_weekly.csv")
    assert [w["date"][5:] for w in weeks] == ["11-20", "11-27", "12-04", "12-11", "12-18", "12-24", "12-31"]
    for w in weeks:
        assert int(w["gold"]) + int(w["legal_tender"]) == int(w["total_cash"])
        assert int(w["total_resources"]) == int(w["total_liabilities"])
    last = weeks[-1]
    totals = load("m08_totals.csv")  # Module 8 read the same page for 31 December
    assert int(last["total_resources"]) == totals["resources_1914"] and int(last["capital"]) == totals["capital_1914"]
    assert sum(load("m12_dec4_reserve_deposits.csv").values()) == 251067  # printed p. 197: total 261,067


def test_h41_2026_parts():
    h = load("m12_h41_2026.csv")
    assert h["treasury"] + h["mbs"] + h["agency_debt"] == h["securities_outright"]
    assert abs(h["total_liabilities"] + h["total_capital"] - h["total_assets"]) <= 1  # rounding, as the release notes

