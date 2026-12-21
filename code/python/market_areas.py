"""Module 10: location and market areas.

Part 1 is a made-up model of two market areas along one railway: where the
edge falls when banks deal with the nearer city, and how far it moves if the
head office is worth some hours of mail to a bank. Part 2 counts the
national banks' ballots of 1914 for District No. 5 two ways, by first
choices alone and by points for first, second and third choices, finds the
weight on second choices at which the winner changes, and checks the
result against the edges of the tables. Part 3 works the committee's own
figures and Newcomer's letters.

Standard library only. Run:  python code/python/market_areas.py
"""

from __future__ import annotations

from guide_data import load, load_rows, money

POLL = load_rows("m10_poll_district5.csv")
FIRST = load("m10_district5_first.csv")
COMMITTEE = load("m10_committee.csv")

# Part 1: the made-up line.
LINE_HOURS = 5.0  # hours of mail from Baltimore to Richmond along the line (made up)
HEAD_OFFICE_HOURS = (0.0, 1.0, 2.0)  # what dealing with the head office, not a branch, is worth, in hours
CHECKS_PER_DAY = 20_000  # a made-up bank's checks in the mail each day, in dollars
RATE = 0.06  # interest a year
BUSINESS_DAYS = 300

CITIES = ("richmond", "baltimore", "washington")
POINTS = (3, 2, 1)
HOME = ("Maryland", "Virginia")  # the two candidates' own states
STATE_TAGS = (("District of Columbia", "dc"), ("Maryland", "md"), ("Virginia", "va"),
              ("West Virginia", "wv"), ("North Carolina", "nc"), ("South Carolina", "sc"))


def edge(head_office_hours: float, line: float = LINE_HOURS) -> float:
    """Hours south of Baltimore at which a bank is indifferent between the two cities.

    A bank x hours from Baltimore is (line - x) from Richmond. With the head office at
    Richmond worth h hours, it deals with Richmond when (line - x) - h < x.
    """
    return (line - head_office_hours) / 2


def totals(city: str, rows: list[dict[str, str]] | None = None) -> tuple[int, int, int]:
    rows = POLL if rows is None else rows
    mine = [r for r in rows if r["city"] == city]
    return tuple(sum(int(r[col]) for r in mine) for col in ("first", "second", "third"))


def score(city: str, weights: tuple[float, float, float], rows: list[dict[str, str]] | None = None) -> float:
    return sum(w * n for w, n in zip(weights, totals(city, rows)))


def numbers() -> dict[str, str]:
    out = {"m10.line_hours": f"{LINE_HOURS:.0f}"}
    for h in HEAD_OFFICE_HOURS:
        out[f"m10.edge_h{h:.0f}"] = f"{edge(h):.1f}"
    daily = CHECKS_PER_DAY * RATE / 365
    out["m10.checks_per_day"] = money(CHECKS_PER_DAY)
    out["m10.rate_pct"] = f"{RATE * 100:.0f}"
    out["m10.rate"] = f"{RATE:.2f}"
    out["m10.business_days"] = str(BUSINESS_DAYS)
    out["m10.day_cost"] = f"{daily:.2f}"
    out["m10.year_cost"] = money(daily * BUSINESS_DAYS)
    # Part 2: the ballots.
    for city in CITIES:
        first, second, third = totals(city)
        out[f"m10.{city}_first"] = str(first)
        out[f"m10.{city}_second"] = str(second)
        out[f"m10.{city}_third"] = str(third)
        out[f"m10.{city}_points"] = f"{score(city, POINTS):.0f}"
    out["m10.first_matches_table"] = "yes" if (
        totals("richmond")[0] == FIRST["richmond"] and totals("baltimore")[0] == FIRST["baltimore"]
    ) else "no"
    out["m10.district_total"] = f"{FIRST['total']:.0f}"
    out["m10.richmond_first_pct"] = f"{FIRST['richmond'] / FIRST['total'] * 100:.1f}"
    out["m10.baltimore_first_pct"] = f"{FIRST['baltimore'] / FIRST['total'] * 100:.1f}"
    r1, r2, _ = totals("richmond")
    b1, b2, _ = totals("baltimore")
    out["m10.second_ratio"] = f"{b2 / r2:.2f}"
    out["m10.crossing_weight"] = f"{(r1 - b1) / (b2 - r2):.2f}"
    for w in (0.5, 1.0):
        tag = f"{w * 10:.0f}"
        out[f"m10.w{tag}_richmond"] = f"{r1 + w * r2:.1f}"
        out[f"m10.w{tag}_baltimore"] = f"{b1 + w * b2:.1f}"
    # The edges of the tables: the state tables count more banks than the district table.
    gap = {c: totals(c)[0] - FIRST[c] for c in ("richmond", "baltimore", "washington", "pittsburgh", "new_york")}
    out["m10.gap_total"] = f"{totals('all')[0] - FIRST['total']:.0f}"
    out["m10.gap_pittsburgh"] = f"{gap['pittsburgh']:.0f}"
    out["m10.gap_new_york"] = f"{gap['new_york']:.0f}"
    out["m10.gap_candidates"] = f"{gap['richmond'] + gap['baltimore'] + gap['washington']:.0f}"
    # At worst, every extra bank put Baltimore second.
    worst = score("baltimore", POINTS) - 2 * (totals("all")[0] - FIRST["total"])
    out["m10.baltimore_points_worst"] = f"{worst:.0f}"
    # Leave out the candidates' own states.
    outside = [r for r in POLL if r["state"] not in HOME]
    rich_out = totals("richmond", outside)[0]
    balt_out = totals("baltimore", outside)[0]
    out["m10.outside_richmond"] = str(rich_out)
    out["m10.outside_baltimore"] = str(balt_out)
    out["m10.outside_ratio"] = f"{rich_out / balt_out:.1f}"
    out["m10.outside_richmond_points"] = f"{score('richmond', POINTS, outside):.0f}"
    out["m10.outside_baltimore_points"] = f"{score('baltimore', POINTS, outside):.0f}"
    # Points by state, so the Try it can be redone by hand.
    for state, tag in STATE_TAGS:
        rows = [r for r in POLL if r["state"] == state]
        for city in ("richmond", "baltimore"):
            out[f"m10.pts_{tag}_{city}"] = f"{score(city, POINTS, rows):.0f}"
    for state, tag in (("Maryland", "md"), ("Virginia", "va")):
        rows = [r for r in POLL if r["state"] == state]
        out[f"m10.{tag}_margin"] = f"{abs(score('baltimore', POINTS, rows) - score('richmond', POINTS, rows)):.0f}"
    # Part 3: the committee's figures, and Newcomer's letters.
    out["m10.loans_ratio"] = f"{COMMITTEE['loans_richmond'] / COMMITTEE['loans_baltimore']:.2f}"
    out["m10.loans_richmond"] = money(COMMITTEE["loans_richmond"])
    out["m10.loans_baltimore"] = money(COMMITTEE["loans_baltimore"])
    other = COMMITTEE["letters_filed"] - COMMITTEE["letters_first"] - COMMITTEE["letters_second"]
    out["m10.letters_other"] = f"{other:.0f}"
    out["m10.letters_first_pct"] = f"{COMMITTEE['letters_first'] / COMMITTEE['letters_filed'] * 100:.1f}"
    statement = FIRST["total"] - FIRST["cincinnati"] + COMMITTEE["cincinnati_statement"]
    out["m10.statement_sum"] = f"{statement:.0f}"
    out["m10.statement_gap"] = f"{statement - FIRST['total']:.0f}"
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
