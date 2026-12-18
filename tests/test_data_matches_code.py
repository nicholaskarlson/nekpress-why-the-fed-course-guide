"""The data files and the programs' constants must give the same figures."""

import csv
from pathlib import Path

import bank_stress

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


def test_knickerbocker():
    r = rows("m01_knickerbocker.csv")
    values = [int(x["value"]) for x in r]
    assert values[0] == bank_stress.KNICK_CASH
    assert values[1] == bank_stress.KNICK_MINUTES
    assert values[2] == round(bank_stress.KNICK_CASH / bank_stress.KNICK_MINUTES)
    assert values[3] == bank_stress.KNICK_DEPOSITS


def test_svb():
    r = {x["item"]: int(x["value"]) for x in rows("m01_svb_2023.csv")}
    assert r["deposit outflow, 9 March 2023"] == bank_stress.SVB_OUTFLOW_BN
    assert r["share of deposit base"] == bank_stress.SVB_SHARE_PCT


def test_every_row_has_a_source():
    for path in DATA.glob("*.csv"):
        for row in rows(path.name):
            assert row["source"].strip(), f"{path.name}: row without a source"
