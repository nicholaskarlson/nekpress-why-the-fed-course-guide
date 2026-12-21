"""Module 11: networks and correspondent ties.

Part 1 is a made-up model of a network effect: banks join one of two hubs
one at a time, each choosing the hub worth more to it, and a hub is worth
more the more banks it already has. Part 2 works the national banks' ballots
for District No. 9 and the ladder of first, second and third choices.
Part 3 sets the Minneapolis banks' own count of their correspondent
accounts beside the ballots, state by state, with a rank correlation, and
compares Minneapolis's weight in the system in 1914 and 2026.

Standard library only. Run:  python code/python/networks.py
"""

from __future__ import annotations

from guide_data import load, load_rows

POLL = {row["key"]: row for row in load_rows("m11_poll_district9.csv")}
LADDER = {row["key"]: row for row in load_rows("m11_ladder.csv")}
ACCOUNTS = load("m11_accounts_1914.csv")
OTHER = load("m11_other.csv")
BANKS = {row["key"]: row for row in load_rows("m08_reserve_banks.csv")}

STATES = ("montana", "north_dakota", "south_dakota", "minnesota", "wisconsin_n", "michigan_n")
TWIN = ("minneapolis", "st_paul", "twin_cities")

# Part 1: the made-up network model. Worth is counted in hundredths, as whole numbers, so that a
# tie is exactly a tie (no rounding in floating point). A tie goes to the older hub.
EARLY_VALUE = 100  # what the early hub is worth on its own (1.00)
LATE_VALUE = 120  # what the later hub is worth on its own: a better site (1.20)
EARLY_LEAD = 3  # banks already in the early hub
NEW_BANKS = 100
BETAS = (0, 5, 10)  # what each member already in a hub adds to its worth (0, 0.05, 0.10)


def arrivals(beta: float) -> tuple[int, int]:
    """Members of (early, late) hubs after NEW_BANKS banks each join the hub worth more to them.

    A bank that finds the two hubs worth the same joins the older one.
    """
    early, late = EARLY_LEAD, 0
    for _ in range(NEW_BANKS):
        if EARLY_VALUE + beta * early >= LATE_VALUE + beta * late:
            early += 1
        else:
            late += 1
    return early, late


def lead_needed(beta: float, strict: bool = False) -> int:
    """The smallest head start with which the first new bank joins the early hub.

    With strict=True, the smallest with which the early hub is worth strictly more (no tie).
    """
    n = 0
    while EARLY_VALUE + beta * n < LATE_VALUE or (strict and EARLY_VALUE + beta * n == LATE_VALUE):
        n += 1
    return n


def ranks(values: list[float]) -> list[int]:
    """Rank 1 for the largest; the values here have no ties."""
    order = sorted(range(len(values)), key=lambda i: -values[i])
    out = [0] * len(values)
    for rank, i in enumerate(order, start=1):
        out[i] = rank
    return out


def spearman(x: list[float], y: list[float]) -> float:
    rx, ry = ranks(x), ranks(y)
    n = len(x)
    d2 = sum((a - b) ** 2 for a, b in zip(rx, ry))
    return 1 - 6 * d2 / (n * (n * n - 1))


def cell(city: str, state: str) -> int:
    return int(POLL[city][state])


def numbers() -> dict[str, str]:
    out: dict[str, str] = {}
    for beta in BETAS:
        early, late = arrivals(beta)
        tag = str(beta)
        out[f"m11.b{tag}_early"] = str(early)
        out[f"m11.b{tag}_late"] = str(late)
    out["m11.lock_in_beta"] = f"{(LATE_VALUE - EARLY_VALUE) / EARLY_LEAD / 100:.3f}"
    out["m11.early_value"] = f"{EARLY_VALUE / 100:.1f}"
    out["m11.late_value"] = f"{LATE_VALUE / 100:.1f}"
    out["m11.beta_b5"] = f"{BETAS[1] / 100:.2f}"
    out["m11.beta_b10"] = f"{BETAS[2] / 100:.2f}"
    out["m11.lead_needed_b5"] = str(lead_needed(BETAS[1]))
    out["m11.lead_strict_b5"] = str(lead_needed(BETAS[1], strict=True))
    out["m11.new_banks"] = str(NEW_BANKS)
    out["m11.early_lead"] = str(EARLY_LEAD)
    # Part 2: District No. 9.
    total = sum(cell("total", s) for s in STATES)
    mpls = sum(cell("minneapolis", s) for s in STATES)
    twin = sum(cell(c, s) for c in TWIN for s in STATES)
    chicago = sum(cell("chicago", s) for s in STATES)
    out["m11.d9_total"] = str(total)
    out["m11.d9_minneapolis"] = str(mpls)
    out["m11.d9_twin"] = str(twin)
    out["m11.d9_chicago"] = str(chicago)
    out["m11.d9_minneapolis_pct"] = f"{mpls / total * 100:.1f}"
    out["m11.d9_twin_pct"] = f"{twin / total * 100:.1f}"
    out["m11.d9_chicago_pct"] = f"{chicago / total * 100:.1f}"
    for city in ("st_paul", "twin_cities"):
        n = sum(cell(city, s) for s in STATES)
        out[f"m11.d9_{city}_pct"] = f"{n / total * 100:.1f}"
    out["m11.d9_scattered"] = str(sum(cell("others", s) for s in STATES))
    mt = sum(cell(c, "montana") for c in TWIN)
    out["m11.mt_twin"] = str(mt)
    out["m11.mt_twin_pct"] = f"{mt / cell('total', 'montana') * 100:.1f}"
    sd_total = cell("total", "south_dakota")
    out["m11.sd_total"] = str(sd_total)
    out["m11.sd_minneapolis"] = str(cell("minneapolis", "south_dakota"))
    out["m11.sd_twin"] = str(sum(cell(c, "south_dakota") for c in TWIN))
    out["m11.sd_chicago"] = str(cell("chicago", "south_dakota"))
    out["m11.sd_all_but"] = f"{sd_total - OTHER['sd_all_but']:.0f}"
    for st in ("mn", "nd"):
        for city, col, tag in (("minneapolis", "first", "first_mpls"), ("st_paul", "second", "second_stp"),
                               ("chicago", "third", "third_chi")):
            share = int(LADDER[f"{st}_{city}"][col]) / int(LADDER[f"{st}_all"][col])
            out[f"m11.{st}_{tag}_pct"] = f"{share * 100:.1f}"
    # Part 3: two measures of one network, state by state.
    pairs = (
        ("minnesota", "minnesota"),
        ("north_dakota", "north_dakota"),
        ("south_dakota", "south_dakota"),
        ("montana", "montana"),
        ("wisconsin", "wisconsin_n"),
    )
    accounts = [ACCOUNTS[a] for a, _ in pairs] + [ACCOUNTS["iowa"]]
    votes = [float(sum(cell(c, p) for c in TWIN)) for _, p in pairs]
    votes.append(OTHER["iowa_minneapolis"] + OTHER["iowa_twin_cities"])
    ballots = [float(cell("total", p)) for _, p in pairs] + [OTHER["iowa_total"]]
    shares = [v / b for v, b in zip(votes, ballots)]
    for (tag, _), a, v, b, sh in zip(pairs + (("iowa", ""),), accounts, votes, ballots, shares):
        out[f"m11.t_{tag}_accounts"] = f"{a:,.0f}"
        out[f"m11.t_{tag}_votes"] = f"{v:.0f}"
        out[f"m11.t_{tag}_ballots"] = f"{b:.0f}"
        out[f"m11.t_{tag}_share"] = f"{sh * 100:.1f}"
    out["m11.rho_counts"] = f"{spearman(accounts, votes):.2f}"
    out["m11.rho_shares"] = f"{spearman(accounts, shares):.2f}"
    out["m11.rho_counts_d9"] = f"{spearman(accounts[:-1], votes[:-1]):.2f}"
    out["m11.rho_shares_d9"] = f"{spearman(accounts[:-1], shares[:-1]):.2f}"
    out["m11.accounts_total"] = f"{sum(ACCOUNTS.values()):,.0f}"
    for k in ("washington", "other"):
        out[f"m11.t_{k}_accounts"] = f"{ACCOUNTS[k]:,.0f}"
    out["m11.accounts_mn_pct"] = f"{ACCOUNTS['minnesota'] / sum(ACCOUNTS.values()) * 100:.1f}"
    out["m11.iowa_chicago_pct"] = f"{OTHER['iowa_chicago'] / OTHER['iowa_total'] * 100:.1f}"
    out["m11.iowa_twin"] = f"{OTHER['iowa_minneapolis'] + OTHER['iowa_twin_cities']:.0f}"
    out["m11.rounds_ratio"] = f"{OTHER['rounds_chicago'] / OTHER['rounds_twin_cities']:.1f}"
    # Minneapolis's weight in the system, from Module 8's file.
    for name, tag in (("resources_1914", "1914"), ("assets_2026", "2026")):
        total_sys = sum(float(b[name]) for b in BANKS.values())
        out[f"m11.mpls_share_{tag}"] = f"{float(BANKS['minneapolis'][name]) / total_sys * 100:.1f}"
        out[f"m11.mpls_rank_{tag}"] = str(
            1 + sum(1 for b in BANKS.values() if float(b[name]) > float(BANKS["minneapolis"][name]))
        )
    return out


if __name__ == "__main__":
    for key, value in numbers().items():
        print(f"{key}={value}")
