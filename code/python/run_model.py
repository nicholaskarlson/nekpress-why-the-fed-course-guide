"""Module 0: a bank run in numbers (a simple version of Diamond and Dybvig, 1983).

One hundred depositors each put $1 in a bank. A quarter of them will need
their money early (period 1); the rest can wait (period 2). Each knows only
their own type. The bank keeps enough cash to pay the early group a promised
$1.10 and invests the rest in a long project that returns $1.50 per dollar at
period 2, or only $0.60 per dollar if it is cut short at period 1.

Standard library only. Run:  python code/python/run_model.py
"""

from __future__ import annotations

N = 100  # depositors, $1 each
PI = 0.25  # share who need their money early
R1 = 1.10  # promised payment at period 1
R = 1.50  # long project's return per dollar at period 2
L = 0.60  # value per dollar if the project is cut short at period 1


def setup(n: int = N, pi: float = PI, r1: float = R1) -> dict[str, float]:
    cash = n * pi * r1
    invested = n - cash
    return {"cash": cash, "invested": invested}


def patient_payout(f: float, n: int = N, pi: float = PI, r1: float = R1, r: float = R, liq: float = L) -> float:
    """What each depositor who waits receives if a share f of all depositors withdraws at period 1."""
    s = setup(n, pi, r1)
    owed_now = n * f * r1
    if owed_now <= s["cash"]:
        left_cash = s["cash"] - owed_now
        remaining = s["invested"]
    else:
        needed = owed_now - s["cash"]
        cut = needed / liq
        if cut > s["invested"]:
            return 0.0  # the bank fails at period 1; those who wait get nothing
        left_cash = 0.0
        remaining = s["invested"] - cut
    waiting = n * (1 - f)
    return (remaining * r + left_cash) / waiting if waiting else 0.0


def run_threshold(n: int = N, pi: float = PI, r1: float = R1, r: float = R, liq: float = L) -> float:
    """The withdrawal share above which waiting pays less than withdrawing (bisection)."""
    lo, hi = pi, 0.999999
    for _ in range(200):
        mid = (lo + hi) / 2
        if patient_payout(mid, n, pi, r1, r, liq) > r1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def full_run(n: int = N, pi: float = PI, r1: float = R1, liq: float = L) -> dict[str, float]:
    s = setup(n, pi, r1)
    available = s["cash"] + s["invested"] * liq
    return {"available": available, "paid_in_full": available / r1}


def numbers() -> dict[str, str]:
    s = setup()
    good = patient_payout(PI)
    fstar = run_threshold()
    run = full_run()
    return {
        "m0.n": f"{N}",
        "m0.pi_pct": f"{PI * 100:.0f}",
        "m0.r1": f"{R1:.2f}",
        "m0.R": f"{R:.2f}",
        "m0.L": f"{L:.2f}",
        "m0.cash": f"{s['cash']:.2f}",
        "m0.invested": f"{s['invested']:.2f}",
        "m0.good_patient": f"{good:.2f}",
        "m0.project_return": f"{s['invested'] * R:.2f}",
        "m0.n_patient": f"{N * (1 - PI):.0f}",
        "m0.fstar_pct": f"{fstar * 100:.1f}",
        "m0.run_available": f"{run['available']:.2f}",
        "m0.run_paid": f"{int(run['paid_in_full'])}",
        "m0.run_partial": f"{run['available'] - int(run['paid_in_full']) * R1:.2f}",
        "m0.run_nothing": f"{N - int(run['paid_in_full']) - 1}",
        **sensitivity(),
    }


SENSITIVITY_L = (0.5, 0.6, 0.7, 0.8, 0.9)
CASES = (0.40, 0.45)  # shares expected to withdraw early, for the worked cases


def sensitivity() -> dict[str, str]:
    """How the run threshold moves with the assumptions (Work the numbers)."""
    out = {}
    for liq in SENSITIVITY_L:
        out[f"m0.fstar_L{round(liq * 100)}"] = f"{run_threshold(liq=liq) * 100:.1f}"
    # Two worked cases for the text: what a patient depositor gets if 40 or 45 per cent run.
    s = setup()
    for f in CASES:
        tag = f"{round(f * 100)}"
        paid = N * f * R1
        cut = (paid - s["cash"]) / L
        out[f"m0.case{tag}_paid"] = f"{paid:.2f}"
        out[f"m0.case{tag}_cut"] = f"{cut:.2f}"
        out[f"m0.case{tag}_left"] = f"{s['invested'] - cut:.2f}"
        out[f"m0.case{tag}_waiter"] = f"{patient_payout(f):.3f}"
    out["m0.fstar_R130"] = f"{run_threshold(r=1.30) * 100:.1f}"
    out["m0.good_patient_R130"] = f"{patient_payout(PI, r=1.30):.2f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
