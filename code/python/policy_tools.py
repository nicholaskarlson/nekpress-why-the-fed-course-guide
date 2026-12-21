"""Module 13: monetary policy, then and now.

Part 1 measures how much of the Reserve Banks' lending and investing was
done at a member's request (discounts and loans) and how much on their
own initiative (purchases), on 31 December 1914 and 16 December 2026.
Part 2 is a made-up model of policy with a lag: a cycle in output, and a
central bank that leans against it with some delay. It finds the delay
beyond which leaning against the cycle makes the swings larger, both by
formula and by running the model quarter by quarter and measuring the
swings with a standard deviation.

Standard library only. Run:  python code/python/policy_tools.py
"""

from __future__ import annotations

import math

from guide_data import load, load_rows

WEEKS = load_rows("m12_exhibit_k_weekly.csv")
OTHER = load("m12_1914_other.csv")
H41 = load("m12_h41_2026.csv")
POLICY = load("m13_policy_2026.csv")

PERIOD = 8  # quarters in one made-up cycle
STRENGTH = 0.5  # how hard policy leans: it offsets this share of the swing it sees
WORKED_LAG = 2  # the lag used in the quarter-by-quarter table
LAGS = (0, 1, 2, 3, 4)  # quarters between the swing and the policy that answers it
QUARTERS = 400  # how long the model runs


def amplitude(lag: float, k: float = STRENGTH, period: int = PERIOD) -> float:
    """Size of the swings with policy, when they are 1 without it: |1 - k e^{-i w lag}|."""
    w = 2 * math.pi / period
    return math.sqrt(1 + k * k - 2 * k * math.cos(w * lag))


def simulate(lag: int, k: float = STRENGTH, period: int = PERIOD, quarters: int = QUARTERS) -> tuple[float, float]:
    """Run the model quarter by quarter over whole cycles.

    Returns the standard deviation of output with policy divided by that without it, and the
    correlation between the cycle and the policy's effect.
    """
    w = 2 * math.pi / period
    cycle = [math.sin(w * t) for t in range(quarters)]
    effect = [-k * math.sin(w * (t - lag)) for t in range(quarters)]
    output = [c + e for c, e in zip(cycle, effect)]

    def sd(xs: list[float]) -> float:
        m = sum(xs) / len(xs)
        return math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))

    mc, me = sum(cycle) / quarters, sum(effect) / quarters
    cov = sum((c - mc) * (e - me) for c, e in zip(cycle, effect)) / quarters
    return sd(output) / sd(cycle), cov / (sd(cycle) * sd(effect))


def threshold_lag(k: float = STRENGTH, period: int = PERIOD) -> float:
    """The lag at which policy neither helps nor harms: cos(w L) = k / 2."""
    return math.acos(k / 2) * period / (2 * math.pi)


def numbers() -> dict[str, str]:
    out: dict[str, str] = {}
    # Part 1: at a member's request, or on the bank's own initiative.
    last = WEEKS[-1]
    bills, invest = int(last["bills_discounted"]), int(last["investments"])
    out["m13.bills_1914"] = f"{bills:,}"
    out["m13.investments_1914"] = str(invest)
    out["m13.investments_parts_ok"] = "yes" if (
        OTHER["investments_new_york"] + OTHER["investments_chicago"] == invest
    ) else "no"
    out["m13.own_share_1914"] = f"{invest / (bills + invest) * 100:.1f}"
    bought = H41["securities_outright"] + H41["repo"]
    out["m13.own_share_2026"] = f"{bought / (bought + H41['loans']) * 100:.2f}"
    out["m13.loans_per_100_2026"] = f"{H41['loans'] / (bought + H41['loans']) * 100:.2f}"
    out["m13.loans_2026_b"] = f"{H41['loans'] / 1000:.1f}"
    out["m13.securities_2026_t"] = f"{H41['securities_outright'] / 1_000_000:.2f}"
    # Today's tools, from the implementation note.
    out["m13.target_low"] = f"{POLICY['target_low']:.2f}"
    out["m13.target_high"] = f"{POLICY['target_high']:.2f}"
    out["m13.iorb"] = f"{POLICY['iorb']:.2f}"
    out["m13.primary_credit"] = f"{POLICY['primary_credit']:.2f}"
    out["m13.rrp_rate"] = f"{POLICY['rrp_rate']:.2f}"
    out["m13.srp_rate"] = f"{POLICY['srp_rate']:.2f}"
    out["m13.iorb_inside"] = "yes" if POLICY["target_low"] < POLICY["iorb"] < POLICY["target_high"] else "no"
    out["m13.inflation_goal"] = f"{POLICY['inflation_goal']:.0f}"
    # Part 2: policy with a lag.
    out["m13.period"] = str(PERIOD)
    out["m13.cycles"] = str(QUARTERS // PERIOD)
    out["m13.strength"] = f"{STRENGTH:.1f}"
    # A worked case, quarter by quarter: lag 2, one whole cycle.
    w = 2 * math.pi / PERIOD
    out["m13.worked_lag"] = str(WORKED_LAG)
    peak = 0.0
    for t in range(PERIOD):
        cycle = math.sin(w * t)
        effect = -STRENGTH * math.sin(w * (t - WORKED_LAG))
        out[f"m13.q{t}_cycle"] = f"{round(cycle, 10) + 0.0:.2f}"
        out[f"m13.q{t}_effect"] = f"{round(effect, 10) + 0.0:.2f}"
        out[f"m13.q{t}_output"] = f"{round(cycle + effect, 10) + 0.0:.2f}"
        peak = max(peak, abs(cycle + effect))
    out["m13.q_peak_output"] = f"{peak:.2f}"
    for lag in LAGS:
        out[f"m13.amp_lag{lag}"] = f"{amplitude(lag):.2f}"
        ratio, rho = simulate(lag)
        out[f"m13.sim_lag{lag}"] = f"{ratio:.2f}"
        out[f"m13.rho_lag{lag}"] = f"{round(rho, 10) + 0.0:.2f}"  # + 0.0 turns -0.0 into 0.0
    out["m13.threshold_lag"] = f"{threshold_lag():.2f}"
    out["m13.threshold_rho"] = f"{-STRENGTH / 2:.2f}"
    out["m13.threshold_share"] = f"{threshold_lag() / PERIOD * 100:.0f}"
    # A gentler policy: half the strength.
    out["m13.threshold_lag_gentle"] = f"{threshold_lag(STRENGTH / 2):.2f}"
    out["m13.amp_lag4_gentle"] = f"{amplitude(4, STRENGTH / 2):.2f}"
    out["m13.amp_lag0_gentle"] = f"{amplitude(0, STRENGTH / 2):.2f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
