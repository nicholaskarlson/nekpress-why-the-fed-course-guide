"""Module 7: who should supply the money?

Part 1 applies section 16 of the Act of 1913 to a made-up note issue:
collateral equal to the notes, and gold of 40 per cent. Part 2 is a toy
model, run forward eleven periods: prices under a real bills rule, where
notes follow the value of trade, and under a fixed stock of notes. Part 3
works the vote counts of 1913 and the Board's table of the collateral held
against Federal Reserve notes in December 2026.

Standard library only. Run:  python code/python/note_issue.py
"""

from __future__ import annotations

from guide_data import load, load_rows, money

# Part 1: section 16 (38 Stat. 265-266).
COLLATERAL_SHARE = 1.00
GOLD_SHARE = 0.40
NOTES = 1_000_000  # a made-up issue

# Part 2: the toy model (made up).
GOODS = 100  # units of trade, the same every period
ADJUST = 0.5  # how far prices move each period toward notes per unit of trade
PERIODS = 10
SHOCKS = {1: 0.10, 6: 0.10}  # price shocks from outside banking, e.g. a poor harvest

VOTES = {row["key"]: row for row in load_rows("m07_votes_1913.csv")}
H41 = load("m07_h41_2026.csv")


def path(rule: str, adjust: float = ADJUST) -> list[float]:
    """Price level, periods 0 to PERIODS, under 'real_bills' or 'fixed' notes."""
    prices = [1.0]
    fixed_notes = GOODS * prices[0]
    for t in range(1, PERIODS + 1):
        p = prices[-1]
        notes = GOODS * p if rule == "real_bills" else fixed_notes
        nxt = p + adjust * (notes / GOODS - p)
        prices.append(nxt * (1 + SHOCKS.get(t, 0.0)))
    return prices


def share(key: str) -> tuple[float, float]:
    v = VOTES[key]
    yeas, nays = int(v["yeas"]), int(v["nays"])
    return yeas / (yeas + nays), yeas


def numbers() -> dict[str, str]:
    out = {
        "m7.notes": money(NOTES),
        "m7.collateral": money(NOTES * COLLATERAL_SHARE),
        "m7.gold": money(NOTES * GOLD_SHARE),
        "m7.notes_per_gold": f"{1 / GOLD_SHARE:.2f}",
    }
    for rule, tag in (("real_bills", "rb"), ("fixed", "fx")):
        p = path(rule)
        for t in (1, 2, 5, 6, 10):
            out[f"m7.{tag}_p{t}"] = f"{p[t]:.3f}"
    out["m7.fx_slow_p10"] = f"{path('fixed', 0.25)[10]:.3f}"
    out["m7.rb_slow_p10"] = f"{path('real_bills', 0.25)[10]:.3f}"
    for key in VOTES:
        s, _ = share(key)
        out[f"m7.vote_{key}_pct"] = f"{s * 100:.1f}"
    final = VOTES["house_final"]
    members = int(final["yeas"]) + int(final["nays"]) + int(final["not_voting"])
    out["m7.house_final_members"] = f"{members}"
    out["m7.house_final_of_all_pct"] = f"{int(final['yeas']) / members * 100:.1f}"
    out["m7.h41_notes_tn"] = f"{H41['notes_outstanding'] / 1e6:.2f}"
    out["m7.h41_collateral_tn"] = f"{H41['collateral'] / 1e6:.2f}"
    out["m7.h41_gold_bn"] = f"{H41['gold_certificates'] / 1e3:.1f}"
    out["m7.h41_gold_pct"] = f"{H41['gold_certificates'] / H41['collateral'] * 100:.2f}"
    out["m7.h41_securities_pct"] = f"{H41['securities'] / H41['collateral'] * 100:.1f}"
    parts = H41["gold_certificates"] + H41["sdr_certificates"] + H41["securities"] + H41["other_assets"]
    out["m7.h41_parts_gap"] = f"{abs(parts - H41['collateral']):.0f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
