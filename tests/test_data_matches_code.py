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
