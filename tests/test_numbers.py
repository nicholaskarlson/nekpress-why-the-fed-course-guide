"""Anchor values: if a change to the code moves one of these, the text moves too."""

import bank_stress
import central_bank
import clearing
import districts
import farm_credit
import note_issue
import ownership
import regulation
import reserves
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
    numbers = all_numbers()
    assert {k.split(".")[0] for k in numbers} == {"m0", "m1", "m2", "m3", "m4", "m5", "m6", "m7", "m8", "m9"}


def test_module0_sensitivity():
    n = run_model.numbers()
    assert n["m0.fstar_L60"] == n["m0.fstar_pct"]
    values = [float(n[f"m0.fstar_L{x}"]) for x in (50, 60, 70, 80, 90)]
    assert values == sorted(values)  # a less costly fire sale makes a run harder to start
    assert n["m0.fstar_R130"] == "34.2"


def test_module1_crossing_discount():
    n = bank_stress.numbers()
    assert n["m1.d_cross_pct"] == "21.1"
    d = bank_stress.EQUITY / bank_stress.LOANS
    assert abs(bank_stress.insolvency_point(d) - bank_stress.max_payable(d)) < 1e-6


def test_module2_anchors():
    n = reserves.numbers()
    assert n["m2.central_ratio_pct"] == n["m2.report_central_pct"] == "26.18"
    assert n["m2.rc_ratio_pct"] == n["m2.report_rc_pct"] == "25.46"
    assert n["m2.cash_total"] == "$12,344"
    assert n["m2.per_thousand"] == "$156.25"
    assert n["m2.parts_gap"] == "$1"


def test_module3_anchors():
    n = clearing.numbers()
    assert (n["m3.gross"], n["m3.bilateral"], n["m3.multilateral"]) == ("$320,000", "$40,000", "$25,000")
    assert n["m3.days_from_first"] == "154" and n["m3.days_from_printed"] == "152"
    assert n["m3.ny_share_of_andrew_pct"] == "42.5"


def test_netting_sums_to_zero():
    assert abs(sum(clearing.net_positions().values())) < 1e-9


def test_module4_anchors():
    n = central_bank.numbers()
    assert (n["m4.to_customer"], n["m4.calm"], n["m4.panic"]) == ("$9,850", "$9,875", "$9,825")
    assert (n["m4.extra_45"], n["m4.extra_70"], n["m4.ship_cost"]) == ("125", "750", "500")
    assert (n["m4.fall_m"], n["m4.rise_dec_m"], n["m4.rise_jan_m"]) == ("3.0", "5.4", "9.8")
    assert n["m4.days_at_45"] == "77"


def test_module5_tallies():
    n = regulation.numbers()
    assert (n["m5.plan_capture"], n["m5.plan_mixed"], n["m5.plan_public"]) == ("3", "1", "0")
    assert (n["m5.law_capture"], n["m5.law_mixed"], n["m5.law_public"]) == ("1", "1", "2")
    assert n["m5.law_recoded_capture"] == n["m5.law_recoded_public"] == "2"
    assert n["m5.gap_aldrich"] == "2 months" and n["m5.gap_warburg"] == "18 years"


def test_every_feature_coded_once_per_document():
    for doc in ("plan", "law"):
        assert sum(regulation.tally(doc).values()) == 4


def test_module6_reproduces_the_house_committee():
    n = ownership.numbers()
    # House Report No. 69, pp. 37-38: $5,000,000, $2,000,000, then $1,200,000 and $800,000.
    assert (n["m6.house_dividend"], n["m6.house_surplus"]) == ("$5,000,000", "$2,000,000")
    assert (n["m6.house_us"], n["m6.house_banks"]) == ("$1,200,000", "$800,000")
    assert n["m6.law_small_dividend"] == "$180" and n["m6.house_small_dividend"] == "$150"


def test_module6_every_dollar_accounted_for():
    for v in ownership.RULES:
        for full in (False, True):
            parts = ownership.split(v, 9_000_000, surplus_full=full)
            assert abs(sum(parts.values()) - 9_000_000) < 1e-6


def test_module7_rules_and_paths():
    n = note_issue.numbers()
    assert n["m7.gold"] == "$400,000" and n["m7.notes_per_gold"] == "2.50"
    assert n["m7.rb_p10"] == "1.210"  # under real bills each shock stays
    assert float(n["m7.fx_p10"]) < 1.01  # with a fixed stock of notes prices come back
    assert n["m7.vote_house_final_pct"] == "83.2" and n["m7.house_final_members"] == "434"
    assert n["m7.h41_parts_gap"] == "0"


def test_module8_review_model_reproduces_the_board():
    n = districts.numbers()
    # First Annual Report, p. 10: proposals of 5 to 7 per cent, fixed at 5 1/2 to 6 1/2.
    assert (n["m8.pull1_low"], n["m8.pull1_high"]) == ("5.50", "6.50")
    assert (n["m8.pull0_low"], n["m8.pull0_high"]) == ("5.00", "7.00")


def test_module8_rates_and_concentration():
    n = districts.numbers()
    assert (n["m8.r90_nov16_range"], n["m8.r90_jan1_range"]) == ("0.5", "1.0")
    assert n["m8.r90_banks_changed"] == "10" and n["m8.r90_changes"] == "12"
    assert n["m8.resources_1914_gap"] == "0" and n["m8.capital_1914_gap"] == "0"
    assert int(n["m8.assets_2026_gap"]) <= 2 and int(n["m8.capital_2026_gap"]) <= 2
    assert float(n["m8.assets_2026_eff"]) < float(n["m8.resources_1914_eff"]) < 12


def test_module9_rules_paired_spreads_and_season():
    n = farm_credit.numbers()
    assert n["m9.reg5_total"] == "$4,512,750" and n["m9.reg5_minneapolis"] == "$203,500"
    assert n["m9.spread_nov16_mean"] == "0.00" and n["m9.spread_jan1_positive"] == "7"
    assert n["m9.farm_jan1_rates"] == "1"  # one rate for farm paper everywhere on 1 January 1915
    assert n["m9.sc_peak_month"] == "September" and n["m9.sc_dec16"] == "12"
    index = farm_credit.seasonal_index()
    assert abs(sum(index) / 12 - 100) < 1e-9
