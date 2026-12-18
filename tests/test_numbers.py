"""Anchor values: if a change to the code moves one of these, the text moves too."""

import bank_stress
import run_model
from guide_numbers import all_numbers


def test_module0_anchors():
    n = run_model.numbers()
    assert n["m0.cash"] == "27.50"
    assert n["m0.good_patient"] == "1.45"
    assert n["m0.fstar_pct"] == "40.9"
    assert n["m0.run_paid"] == "64"
    assert n["m0.run_partial"] == "0.60"
    assert n["m0.run_nothing"] == "35"


def test_run_threshold_matches_closed_form():
    s = run_model.setup()
    r, big_n, big_r, big_l = run_model.R1, run_model.N, run_model.R, run_model.L
    closed = (r * big_n - s["invested"] * big_r - s["cash"] * big_r / big_l) / (
        r * big_n * (1 - big_r / big_l)
    )
    assert abs(run_model.run_threshold() - closed) < 1e-6


def test_patient_payout_equals_promise_at_threshold():
    f = run_model.run_threshold()
    assert abs(run_model.patient_payout(f) - run_model.R1) < 1e-6


def test_module1_anchors():
    n = bank_stress.numbers()
    assert n["m1.equity"] == "$20,000"
    assert n["m1.wstar_30"] == "$56,667"
    assert n["m1.cap_20"] == "$86,000"
    assert n["m1.loss_20"] == "$2,500"
    assert n["m1.knick_per_minute"] == "$44,444"
    assert n["m1.knick_share_pct"] == "12.9"


def test_illiquid_before_insolvent_at_small_discounts():
    rows = {round(r["d"] * 100): r for r in bank_stress.stress_table()}
    assert rows[10]["cap"] < rows[10]["w_star"]
    assert rows[20]["cap"] < rows[20]["w_star"]
    assert rows[30]["w_star"] < rows[30]["cap"]


def test_no_duplicate_keys():
    assert len(all_numbers()) == 37
