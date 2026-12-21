"""Anchor values: if a change to the code moves one of these, the text moves too."""

import balance_sheet
import bank_stress
import central_bank
import clearing
import districts
import farm_credit
import market_areas
import networks
import note_issue
import ownership
import policy_tools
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
    assert {k.split(".")[0] for k in numbers} == {f"m{i}" for i in range(14)}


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


def test_module10_two_rules_and_the_edges():
    n = market_areas.numbers()
    # The committee's 167 and 128 (S. Doc. 485, p. 349), and the book's points count.
    assert (n["m10.richmond_first"], n["m10.baltimore_first"]) == ("167", "128")
    assert (n["m10.richmond_points"], n["m10.baltimore_points"]) == ("648", "707")
    assert n["m10.first_matches_table"] == "yes" and n["m10.gap_candidates"] == "0"
    assert (n["m10.gap_total"], n["m10.gap_pittsburgh"], n["m10.gap_new_york"]) == ("8", "7", "1")
    assert int(n["m10.baltimore_points_worst"]) > int(n["m10.richmond_points"])
    # At the crossing weight the two first-and-second counts are equal.
    r1, r2, b1, b2 = 167, 61, 128, 119
    w = (r1 - b1) / (b2 - r2)
    assert abs((r1 + w * r2) - (b1 + w * b2)) < 1e-9
    assert (n["m10.outside_richmond"], n["m10.outside_baltimore"]) == ("71", "22")  # Decision, p. 24
    assert n["m10.statement_gap"] == "10" and n["m10.loans_ratio"] == "4.86"


def test_module10_edge_moves_half_the_head_office_premium():
    for h in (0.0, 0.5, 1.0, 2.0):
        x = market_areas.edge(h)
        # At the edge a bank's cost is the same either way.
        assert abs((market_areas.LINE_HOURS - x) - h - x) < 1e-12
        assert abs(market_areas.edge(0.0) - x - h / 2) < 1e-12


def test_module11_lock_in_and_the_committee_summaries():
    n = networks.numbers()
    assert (n["m11.b0_late"], n["m11.b5_late"], n["m11.b10_early"]) == ("100", "100", "103")
    assert networks.arrivals(6.6) == (3, 100) and networks.arrivals(6.7) == (103, 0)  # hundredths
    assert (n["m11.lead_needed_b5"], n["m11.lead_strict_b5"]) == ("4", "5")  # a tie goes to the older hub
    assert (n["m11.d9_total"], n["m11.d9_minneapolis"], n["m11.d9_twin"]) == ("645", "365", "500")
    assert (n["m11.d9_minneapolis_pct"], n["m11.d9_twin_pct"]) == ("56.6", "77.5")  # the book: 57 and 78
    assert n["m11.accounts_total"] == "3,329" and n["m11.d9_scattered"] == "27"
    assert n["m11.sd_all_but"] == "91" and n["m11.mt_twin"] == "48"
    assert float(n["m11.rho_shares"]) < float(n["m11.rho_counts"]) <= 1
    assert networks.spearman([1, 2, 3], [1, 2, 3]) == 1 and networks.spearman([1, 2, 3], [3, 2, 1]) == -1


def test_module12_the_sheets_balance_but_one():
    n = balance_sheet.numbers()
    assert (n["m12.weeks"], n["m12.weeks_balanced"], n["m12.w3_ok"]) == ("7", "6", "no")
    # The twelve banks' column for 4 December adds to 251,067; the total printed 261,067.
    assert (n["m12.dec4_column"], n["m12.dec4_gap"], n["m12.dec4_fixed_balances"]) == ("251,067", "10,000", "yes")
    # The book's Chapter 12 box: about $92 of every $100 was cash, under $4 loans.
    assert (n["m12.cash_share_dec31"], n["m12.bills_share_dec31"]) == ("92.0", "3.8")
    assert n["m12.freed_reserve_city"] == "$100,000" and n["m12.max_new_deposits"] == "$666,667"
    assert n["m12.did"] == "2.0" and n["m12.state_members"] == "13"


def test_module13_lag_model_formula_and_simulation_agree():
    for lag in range(0, 5):
        ratio, rho = policy_tools.simulate(lag)
        assert abs(ratio - policy_tools.amplitude(lag)) < 1e-9
        # Var(x + y) = Var x + Var y + 2 rho sd(x) sd(y), with sd(x) = 1 and sd(y) = k.
        k = policy_tools.STRENGTH
        assert abs(ratio**2 - (1 + k * k + 2 * rho * k)) < 1e-9
    lag = policy_tools.threshold_lag()
    assert abs(policy_tools.amplitude(lag) - 1) < 1e-12
    assert policy_tools.amplitude(lag - 0.01) < 1 < policy_tools.amplitude(lag + 0.01)
    n = policy_tools.numbers()
    assert (n["m13.own_share_1914"], n["m13.investments_parts_ok"], n["m13.iorb_inside"]) == ("2.4", "yes", "yes")



def test_g8_blind_read_additions():
    """Figures added in G8 so that a reader can redo each step by hand."""
    n = run_model.numbers()
    # Below the threshold a waiter still gets more than the promise; above it, less.
    assert float(n["m0.case40_waiter"]) > 1 > float(n["m0.case45_waiter"])
    n = bank_stress.numbers()
    # At 10 and 20 per cent equity the insolvency point is beyond what a one-day run can pay.
    assert [n[f"m1.reach_{k}"] for k in (10, 20, 30, 40, 50)] == ["no", "no", "yes", "yes", "yes"]
    n = regulation.numbers()
    assert (n["m5.law_capture"], n["m5.law_mixed"], n["m5.law_public"]) == ("1", "1", "2")
    assert (n["m5.law_recoded_capture"], n["m5.law_recoded_public"]) == ("2", "2")
    n = districts.numbers()
    assert n["m8.t_boston_r90_nov16"] == "6" and n["m8.t_boston_resources_1914"] == "14,076"
    # The seasonal index can be rebuilt from the monthly means the guide prints.
    n = farm_credit.numbers()
    months = ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
    avg = [sum(float(n[f"m9.mm_{y}_{m}"]) for y in (2024, 2025, 2026)) / 3 for m in months]
    overall = sum(avg) / 12
    assert [f"{100 * a / overall:.0f}" for a in avg] == [n[f"m9.sc_index_{m}"] for m in months]
    # The twelve 4 December entries the guide prints add to the column it reports.
    n = balance_sheet.numbers()
    banks = [k for k in n if k.startswith("m12.dec4_") and k[9:] in balance_sheet.DEC4]
    assert len(banks) == 12
    assert f"{sum(int(n[k].replace(',', '')) for k in banks):,}" == n["m12.dec4_column"]
    assert n["m12.dec4_gap_m"] == "10"
    # The worked quarters: output is the cycle plus the policy's effect.
    n = policy_tools.numbers()
    for t in range(policy_tools.PERIOD):
        c, e, o = (float(n[f"m13.q{t}_{part}"]) for part in ("cycle", "effect", "output"))
        assert abs(c + e - o) <= 0.011
    assert n["m13.q1_output"] == "1.06"


def test_g8b_second_read_additions():
    """Figures added in G8b, after the second blind read."""
    n = run_model.numbers()
    # The worked line of the sound bank: invested × R, shared among the patient.
    ret = float(n["m0.project_return"])
    assert abs(ret / float(n["m0.n_patient"]) - float(n["m0.good_patient"])) < 0.005
    # Try it in Module 6: the increases are the 12 per cent levels less the 9 per cent levels.
    n = ownership.numbers()
    assert n["m6.try12_law_us_more"] == "$1,500,000"
    assert n["m6.try12_house_us_more"] == "$900,000"
    assert n["m6.try12_house_banks_more"] == "$600,000"
    # Module 8: the column of changes adds to the count in the text.
    n = districts.numbers()
    keys = [k for k in n if k.startswith("m8.t_") and k.endswith("_r90_changes")]
    assert len(keys) == 12
    assert sum(int(n[k]) for k in keys) == int(n["m8.r90_changes"])
    assert sum(1 for k in keys if int(n[k]) > 0) == int(n["m8.r90_banks_changed"])
    assert n["m8.resources_1914_ny_sq"] == f"{float(n['m8.resources_1914_ny_share']) ** 2:.4f}"
    # Module 10: the points by state add to the totals, and to the Try it.
    n = market_areas.numbers()
    tags = ("dc", "md", "va", "wv", "nc", "sc")
    for city in ("richmond", "baltimore"):
        assert sum(int(n[f"m10.pts_{t}_{city}"]) for t in tags) == int(n[f"m10.{city}_points"])
        outside = sum(int(n[f"m10.pts_{t}_{city}"]) for t in tags if t not in ("md", "va"))
        assert outside == int(n[f"m10.outside_{city}_points"])
    # Module 12: no ratio of stocks dated differently, nor of a flow to a stock (G8e).
    n = balance_sheet.numbers()
    assert "m12.emergency_ratio" not in n and "m12.emergency_left_ratio" not in n
    # Module 13: the quarters' largest output is below the smooth cycle's height.
    n = policy_tools.numbers()
    assert float(n["m13.q_peak_output"]) < float(n["m13.amp_lag2"])


def test_g8e_third_read_additions():
    """Figures added in G8e, after the third blind read."""
    # Module 11: the brief's eight figures, six in the table and two in the text, add to its total.
    n = networks.numbers()
    tags = ("minnesota", "north_dakota", "south_dakota", "montana", "wisconsin", "iowa", "washington", "other")
    total = sum(int(n[f"m11.t_{t}_accounts"].replace(",", "")) for t in tags)
    assert f"{total:,}" == n["m11.accounts_total"] == "3,329"
    # Module 10: the day's cost as printed: checks x rate / 365.
    n = market_areas.numbers()
    checks = float(n["m10.checks_per_day"].strip("$").replace(",", ""))
    assert f"{checks * float(n['m10.rate']) / 365:.2f}" == n["m10.day_cost"]


def test_g8f_bills_growth_from_exact_thousands():
    """The ratio printed beside its exact figures can be redone from them (G8f)."""
    n = balance_sheet.numbers()
    a = int(n["m12.bills_nov20_k"].replace(",", ""))
    b = int(n["m12.bills_dec31_k"].replace(",", ""))
    assert f"{b / a:.2f}" == n["m12.bills_growth"]
