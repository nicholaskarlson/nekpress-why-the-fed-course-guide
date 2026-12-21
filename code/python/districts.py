"""Module 8: central and regional decisions.

Part 1 is a made-up model of a center that reviews its districts' choices: the
Board pulls each proposed rate part of the way toward a common level. Part 2
works the Board's own table of the discount rates the twelve Reserve Banks put
into effect from 16 November 1914 to 1 January 1915, for paper of over 60 to
90 days: their average, their spread and how many changed. Part 3 measures how
evenly the system's resources were spread over the twelve banks, at the end of
1914 and in December 2026, by the largest share and the effective number of
banks.

Standard library only. Run:  python code/python/districts.py
"""

from __future__ import annotations

import statistics

from guide_data import load, load_rows

RATES = load_rows("m08_discount_rates_1914.csv")
BANKS = load_rows("m08_reserve_banks.csv")
TOTALS = load("m08_totals.csv")

# Part 1: the review model (made up, except the 1914 endpoints from the Board's report).
CENTER = 6.0  # the common level the Board pulls toward, per cent
LAMBDAS = (0.0, 1.0, 3.0)  # weight on keeping districts alike, against each district's own choice


def pull(proposed: float, lam: float, center: float = CENTER) -> float:
    """The rate that minimizes (r - proposed)^2 + lam * (r - center)^2."""
    weight = 1 / (1 + lam)
    return center + weight * (proposed - center)


def spread(values: list[float]) -> tuple[float, float, float, float, float]:
    """Mean, standard deviation (dividing by n), lowest, highest and range."""
    return (
        statistics.fmean(values),
        statistics.pstdev(values),
        min(values),
        max(values),
        max(values) - min(values),
    )


def concentration(values: list[float]) -> tuple[float, float, float, float]:
    """Total, the largest share, the Herfindahl index and the effective number of banks."""
    total = sum(values)
    shares = [v / total for v in values]
    hhi = sum(s * s for s in shares)
    return total, max(shares), hhi, 1 / hhi


def column(name: str) -> list[float]:
    return [float(row[name]) for row in BANKS]


def numbers() -> dict[str, str]:
    out: dict[str, str] = {}
    for lam in LAMBDAS:
        tag = f"{lam:.0f}"
        out[f"m8.pull{tag}_weight"] = f"{1 / (1 + lam):.2f}"
        out[f"m8.pull{tag}_low"] = f"{pull(TOTALS['proposed_low'], lam):.2f}"
        out[f"m8.pull{tag}_high"] = f"{pull(TOTALS['proposed_high'], lam):.2f}"
    for when in ("nov16", "jan1"):
        mean, sd, low, high, rng = spread([float(r[f"r90_{when}"]) for r in RATES])
        out[f"m8.r90_{when}_mean"] = f"{mean:.2f}"
        out[f"m8.r90_{when}_sd"] = f"{sd:.2f}"
        out[f"m8.r90_{when}_low"] = f"{low:.1f}"
        out[f"m8.r90_{when}_high"] = f"{high:.1f}"
        out[f"m8.r90_{when}_range"] = f"{rng:.1f}"
    out["m8.r90_banks_changed"] = str(sum(1 for r in RATES if int(r["r90_changes"]) > 0))
    out["m8.r90_changes"] = str(sum(int(r["r90_changes"]) for r in RATES))
    out["m8.r90_fell"] = str(sum(1 for r in RATES if float(r["r90_jan1"]) < float(r["r90_nov16"])))
    for name, unit in (("resources_1914", 1e3), ("capital_1914", 1e3), ("assets_2026", 1e6), ("capital_2026", 1e6)):
        values = column(name)
        total, _top, hhi, eff = concentration(values)
        ny = float(next(r for r in BANKS if r["key"] == "new_york")[name])
        out[f"m8.{name}_ny_pct"] = f"{ny / total * 100:.1f}"
        out[f"m8.{name}_hhi"] = f"{hhi:.3f}"
        out[f"m8.{name}_eff"] = f"{eff:.1f}"
        out[f"m8.{name}_gap"] = f"{abs(total - TOTALS[name]):.0f}"
        out[f"m8.{name}_ny_share"] = f"{ny / total:.4f}"
        out[f"m8.{name}_ny_sq"] = f"{(ny / total) ** 2:.4f}"
    out["m8.resources_1914_total_m"] = f"{TOTALS['resources_1914'] * 1e3 / 1e6:.1f}"
    out["m8.assets_2026_total_tn"] = f"{TOTALS['assets_2026'] / 1e6:.2f}"
    out["m8.equal_share_pct"] = f"{100 / len(BANKS):.1f}"
    out["m8.equal_hhi"] = f"{1 / len(BANKS):.3f}"
    # The twelve banks' own figures, printed so a reader can redo every measure.
    rate = {r["key"]: r for r in RATES}
    for b in BANKS:
        k = b["key"]
        out[f"m8.t_{k}_r90_nov16"] = f"{float(rate[k]['r90_nov16']):g}"
        out[f"m8.t_{k}_r90_jan1"] = f"{float(rate[k]['r90_jan1']):g}"
        out[f"m8.t_{k}_farm_jan1"] = f"{float(rate[k]['farm_jan1']):g}"
        out[f"m8.t_{k}_r90_changes"] = str(int(rate[k]["r90_changes"]))
        for col in ("resources_1914", "capital_1914", "assets_2026", "capital_2026"):
            out[f"m8.t_{k}_{col}"] = f"{float(b[col]):,.0f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
