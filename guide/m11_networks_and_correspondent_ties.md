# Module 11. Networks and Correspondent Ties

*With the book's Chapter 11, "Why Minneapolis?".*

## Learning goals

After this module a reader should be able to:

- give three reasons a country bank of 1914 kept a balance with a bank in
  a larger city, its *correspondent*;
- show with a small model how a network effect can keep an early hub in
  place against a better site, and say what *path dependence* means;
- read a ladder of first, second and third choices, and check a report's
  summary against its own table;
- compare two measures of one network with a rank correlation, and say
  what a common cause such as size does to the comparison.

## The model

### Why keep money in someone else's bank?

Chapter 11's *Economics* box draws three reasons from the Chicago hearing
of January 1914.[^m11a]

| Reason | What it meant | At the hearing |
| --- | --- | --- |
| The law counted it | Part of a national bank's reserve could be a balance with a bank in a reserve city: the reserve pyramid of Module 2 | Joseph Chapman of Minneapolis reminded the committee that balances counted as reserves in the three central reserve cities |
| It paid | The city bank paid interest on bankers' balances | Asked what Minneapolis banks paid, Chapman answered, "Two per cent." |
| It moved money | A check on a distant bank had to be collected through someone, and the Twin Cities banks charged for checks coming into their territory | "There are no free collections of checks." |

A country bank's account in the city was how it collected checks and paid
bills there. So the more banks that kept accounts at one hub, the more of
the checks the next bank had to collect were drawn on banks already in
the network. That is a *network effect*: each member makes the hub more
useful to the next.

### A network effect in numbers

Two hubs compete for new members. Hub A came first and already has
{{m11.early_lead}} members; on its own it is worth {{m11.early_value}} to a
joining bank. Hub B is the better site, worth {{m11.late_value}} on its
own, but has no members yet. Each member a hub already has adds $\beta$ to its
worth. Then {{m11.new_banks}} new banks arrive one at a time, and each
joins the hub worth more to it on the day it joins; a bank that finds
the two worth the same joins the older hub (all the numbers are made
up, and the program counts worth in hundredths so that a tie is exactly
a tie):

| Worth of each member, $\beta$ | 0 | {{m11.beta_b5}} | {{m11.beta_b10}} |
| --- | ---: | ---: | ---: |
| Members of A at the end | {{m11.b0_early}} | {{m11.b5_early}} | {{m11.b10_early}} |
| Members of B at the end | {{m11.b0_late}} | {{m11.b5_late}} | {{m11.b10_late}} |

With no network effect, or a weak one, every new bank goes to the better
site. With a stronger one, every new bank goes to the early hub, because
the first arrival finds A's head start worth more than B's better site,
and each arrival after that makes A's lead larger. The tipping point is
where the head start just pays for the difference in site:

$$\beta^* = \frac{V_B - V_A}{n_A},$$

with *V*~A~ and *V*~B~ the two hubs' worth on their own and *n*~A~ the
early hub's members; here $\beta^* =$ {{m11.lock_in_beta}}. Above it, the
order of arrival decides, not the quality of the site. An arrangement
that lasts because of where it started, not because it is best now, is
*path dependent*.

### Stated and revealed preference

The committee's poll asked banks which city they wanted: a *stated
preference*. The Minneapolis banks' account books show where banks
actually kept money: a *revealed preference*, which economists usually
trust more because it costs something. In the Northwest the two agree.
Chapter 11 warns that agreement between them is not two independent
witnesses. A banker filling in the ballot had every reason to name the
city where he already kept his balance. Work the numbers measures how
far the two agree.

::: further
**Going further: increasing returns and lock-in.** Let banks of two
kinds arrive in random order, one kind preferring hub A on its own and
the other hub B, and let each member add $\beta$ to a hub's worth. W. Brian
Arthur showed that when $\beta$ is positive the lead of whichever hub gets
ahead early grows until every newcomer joins it: one hub takes the whole
market, and which one depends on the order of the first arrivals. When
each member makes a hub worth less, as crowding would, the two hubs
share the market instead. Michael Katz and Carl Shapiro called the gain
from joining a large network a *network externality* (see Further
reading).
:::

## On the records

1. **"The great majority."** The committee wrote that San Francisco and
   Minneapolis were "the first choice of the great majority of the
   national banks in their respective sections."[^m11b] The District No.
   9 table gives Minneapolis {{m11.d9_minneapolis}} of {{m11.d9_total}}
   first choices, {{m11.d9_minneapolis_pct}} per cent; with St. Paul and
   the "Twin Cities," {{m11.d9_twin}}, or {{m11.d9_twin_pct}} per cent.
   What must "Minneapolis" mean for the committee's words to fit?
2. **"All but eight."** Answering Omaha, the committee wrote: "All but
   eight of the banks in South Dakota insisted upon being connected with
   Minneapolis."[^m11c] South Dakota's {{m11.sd_total}} first choices
   gave Minneapolis {{m11.sd_minneapolis}}, the two Twin Cities together
   {{m11.sd_twin}}, Chicago {{m11.sd_chicago}} and Omaha 8. On what
   reading does the sentence fit the table?
3. **A misprint.** The same statement gives Cincinnati 37 first choices
   in District No. 5, where the table gives 27. With 37 the statement's
   own figures add to {{m10.statement_sum}}, not the table's 431; and the
   statement says that "Of the remaining 21 votes, 19 were for Charlotte,
   N. C., and 2 for New York." Which number is the misprint?
4. **Chapman's balances.** Chapman said the exchange charge had driven off
   accounts from Illinois, Indiana and Ohio that were kept only to collect
   checks, leaving balances as "nearly legitimate" as any. The Secretary
   then asked whether, once exchange between the Reserve Banks was at par,
   "the necessity for carrying these artificial balances in different
   cities for exchange purposes is going to largely disappear any way."
   Chapman agreed.[^m11d] Of the three reasons in the table above, which
   would the new system remove, and which would it leave?

## Work the numbers

**Files.** In `data/`: `m11_poll_district9.csv` (first choices in District
No. 9 by state), `m11_ladder.csv` (first, second and third choices in
Minnesota, Montana and North Dakota), `m11_accounts_1914.csv` (Chart I's
accounts by state) and `m11_other.csv` (Iowa's ballots, Rounds's figures
and the committee's counts), with Module 8's `m08_reserve_banks.csv`.
Programs: `code/python/networks.py` and `code/r/networks.R`.

**The idea: two measures of one network.** The Minneapolis brief counted
3,329 banks "carrying reserve and exchange accounts with the banks of
Minneapolis" on 15 January 1914, by state.[^m11e] The poll gives each
state's first choices.[^m11f] Set them side by side, counting a vote for
Minneapolis, St. Paul or the "Twin Cities" as a vote for the Twin Cities:

| State | Accounts in Minneapolis | First choices for the Twin Cities | All first choices | Share, % |
| --- | ---: | ---: | ---: | ---: |
| Minnesota | {{m11.t_minnesota_accounts}} | {{m11.t_minnesota_votes}} | {{m11.t_minnesota_ballots}} | {{m11.t_minnesota_share}} |
| North Dakota | {{m11.t_north_dakota_accounts}} | {{m11.t_north_dakota_votes}} | {{m11.t_north_dakota_ballots}} | {{m11.t_north_dakota_share}} |
| South Dakota | {{m11.t_south_dakota_accounts}} | {{m11.t_south_dakota_votes}} | {{m11.t_south_dakota_ballots}} | {{m11.t_south_dakota_share}} |
| Montana | {{m11.t_montana_accounts}} | {{m11.t_montana_votes}} | {{m11.t_montana_ballots}} | {{m11.t_montana_share}} |
| Wisconsin | {{m11.t_wisconsin_accounts}} | {{m11.t_wisconsin_votes}} | {{m11.t_wisconsin_ballots}} | {{m11.t_wisconsin_share}} |
| Iowa | {{m11.t_iowa_accounts}} | {{m11.t_iowa_votes}} | {{m11.t_iowa_ballots}} | {{m11.t_iowa_share}} |

The brief's other two figures, {{m11.t_washington_accounts}} accounts
in Washington and {{m11.t_other_accounts}} elsewhere, complete its
{{m11.accounts_total}}.

Two cautions. Wisconsin's accounts are for the whole state, but only its
northern part voted in District No. 9. Iowa voted in District No. 7,
Chicago's.

A *rank correlation* asks whether the states that rank high on one
measure rank high on the other. Rank the six states on each, take the
difference *d* between each state's two ranks, and compute Spearman's

$$\rho = 1 - \frac{6\sum d^2}{n(n^2 - 1)},$$

which is 1 when the two orders agree exactly and −1 when they are
reversed. Accounts against votes gives $\rho =$ {{m11.rho_counts}}
(six states; the accounts and the votes need not come from the same
banks; both counts grow with a state's size, as the next paragraph
shows). Accounts against the share of a state's ballots gives
{{m11.rho_shares}}.

Why does the agreement fall? Both counts grow with the number of banks
in a state: a state with more banks has more accounts in Minneapolis and
more ballots of every kind. Size is a *common cause* that makes two
counts agree even when nothing else links them. Dividing the votes by
the state's ballots takes size out of one side. (Taking it out of the
other would need the number of national banks in each state, which these
files do not hold.) The agreement that is left is still strong: where
more banks kept accounts in Minneapolis, a larger share voted for it.
It is a description, not an estimate of cause: the accounts are still
raw counts, not adjusted for the number of banks, and six states is a
small number. It is also a statement about states, not about banks. A correlation across
states cannot say that the banks with accounts in Minneapolis were the
ones that voted for it; the accounts and the votes could come from
different banks in the same state. Reading a link between individuals
from totals for groups is the *ecological fallacy*, and only the
individual banks' records could rule it out.

The ladder tells the same story within a state. In Minnesota,
Minneapolis had {{m11.mn_first_mpls_pct}} per cent of the first choices,
St. Paul {{m11.mn_second_stp_pct}} per cent of the seconds and Chicago
{{m11.mn_third_chi_pct}} per cent of the thirds; in North Dakota,
{{m11.nd_first_mpls_pct}}, {{m11.nd_second_stp_pct}} and
{{m11.nd_third_chi_pct}}.[^m11g] At the ladder's top, Iowa's banks gave
Chicago {{m11.iowa_chicago_pct}} per cent of their first choices, and
Minneapolis or the Twin Cities {{m11.iowa_twin}}; J. G. Rounds of Des Moines said his own
bank sent 67.3 per cent of its business to Chicago and 3.7 per cent to
Minneapolis and St. Paul combined, {{m11.rounds_ratio}} times as
much.[^m11h]

**The code.** Python, Spearman's $\rho$:

```python
def ranks(values):
    order = sorted(range(len(values)), key=lambda i: -values[i])
    out = [0] * len(values)
    for rank, i in enumerate(order, start=1):
        out[i] = rank
    return out

def spearman(x, y):
    n = len(x)
    d2 = sum((a - b) ** 2 for a, b in zip(ranks(x), ranks(y)))
    return 1 - 6 * d2 / (n * (n * n - 1))
```

R:

```r
ranks <- function(values) {
  r <- integer(length(values))
  r[order(-values)] <- seq_along(values)
  r
}
spearman <- function(x, y) {
  n <- length(x)
  1 - 6 * sum((ranks(x) - ranks(y))^2) / (n * (n * n - 1))
}
```

R's own `cor(x, y, method = "spearman")` gives the same answer when
there are no ties.

**Check it.** The rows of the District No. 9 table add to its printed
total in every state column, the columns add to {{m11.d9_total}}, and the
brief's eight state figures add to its {{m11.accounts_total}}; tests check
all three. In the model, a test checks the tipping point: just below
$\beta^*$ every new bank joins B, and just above it every new bank joins A.

**Try it.** Leave out Iowa, which voted in another district, and compute
both correlations for the five states of District No. 9. (Answer:
{{m11.rho_counts_d9}} and {{m11.rho_shares_d9}}. With five states, one
pair of ranks swapping places moves $\rho$ a long way: a correlation from a
handful of cases is fragile.) Then, in the model, find the smallest head
start with which hub A wins at $\beta =$ {{m11.beta_b5}}. (Answer:
{{m11.lead_needed_b5}} members, because at that head start the two hubs
are worth exactly the same to the first arrival and a tie goes to the
older hub; {{m11.lead_strict_b5}} for A to be worth strictly more.)

## Then and now

The Ninth District is still the map of 1914. The committee's District No.
9 was Montana, North Dakota, South Dakota, Minnesota, and the parts of
Wisconsin and Michigan not placed in Chicago's district.[^m11i] On 19
December 2026 the Federal Reserve Bank of Minneapolis described its
district as Montana, North Dakota, South Dakota, Minnesota, 26 counties
in northwestern Wisconsin and Michigan's Upper Peninsula, served from
Minneapolis and from a branch in Helena, Montana, which joined it in
1921.[^m11j] Jaremski and Wheelock, using new data on the ties among
national banks, found that the banks' choices of 1914 followed their
existing correspondent relationships, that later changes to district
lines also followed the banks' preferences, and that the structure has
changed little since: the new system was built on top of the network it
was meant to replace.[^m11k]

The reserve rule that built the pyramid is gone. The Board cut reserve
requirements to zero from 26 March 2020. Before that, a bank could hold
its required balance at a Reserve Bank directly or through another
institution in what the Board calls a pass-through relationship: the
correspondent tie, written into the rule.[^m11l]

Minneapolis has also become a smaller part of the system. At the end of
1914 it held {{m11.mpls_share_1914}} per cent of the twelve Reserve Banks'
total resources and ranked {{m11.mpls_rank_1914}} among the twelve; on 16
December 2026 it held {{m11.mpls_share_2026}} per cent of their total
assets and ranked {{m11.mpls_rank_2026}} (Module 8's file).[^m11m]

1. The Ninth District's lines have hardly moved since 1914. Which of the
   box's two views of the network does that fit: the network as a sound
   guide for a new map, or as a hierarchy the new system would keep?
   Could a record of stable lines tell them apart?
2. With no reserve requirement, which of the three reasons for keeping a
   balance with a correspondent still applies?
3. Minneapolis's share of the system's assets has fallen from
   {{m11.mpls_share_1914}} to {{m11.mpls_share_2026}} per cent. Does that show that the district's
   banks rely less on their Reserve Bank? What else could explain it?

## How each school reads it

- **Public backstop.** A lender of last resort belongs at the hub where
  reserves already gather, so it can reach them in a run. *Prediction:*
  in the first strains after 1914, the Reserve Banks lent most in the
  cities where bankers' balances had been largest.
- **Free banking and private order.** The correspondent network was the
  banks' own answer to the cost of moving money, and banks kept
  rearranging it as trade and costs changed; a map drawn along it used
  knowledge no committee had, but froze that knowledge on the day it was
  drawn. *Prediction:* after 1914, banks' correspondent ties kept
  shifting across district lines, and the counties that later asked to
  change districts were those whose ties had moved (the box's first
  view, with the free banker's caveat).
- **Monetarist.** Reserves pyramided on a few hubs made the money stock
  swing when country banks pulled their balances (Module 2).
  *Prediction:* as reserves moved from correspondents to the Reserve
  Banks, the autumn swings in the money stock and in spending shrank; a
  change in where reserves were held would not show this by itself.
- **Keynesian.** A network spreads a shock from its hub to every spoke;
  a central bank can stop the spread by lending to the hub. *Prediction:*
  in later banking troubles, lending by country banks fell less where
  their correspondents' city had a Reserve Bank office.
- **Austrian.** The network was a spontaneous order that kept changing as
  trade changed; a public system laid over it froze it. *Prediction:*
  district lines changed less after 1914 than the banks' correspondent
  ties did.
- **Public choice.** The banks voted to keep their hubs, and a committee
  that wanted approval ratified their choice; the network's incumbents
  shaped the map alongside whatever service they gave. *Prediction:* the
  cities that held the most bankers' balances in 1913 got head offices
  even where measured service favored a rival (the box's second
  view).
- **Modern Monetary Theory.** Balances between banks are claims in a
  payments system that the currency's issuer can settle on its own books.
  *Prediction:* once the Reserve Banks settled payments between districts,
  bankers' balances with city correspondents fell, as the Secretary
  predicted at Chicago.

**Exercise.** The box's two views both predict that the map of 1914 would
last. Name one record from after 1914 on which they predict different
things, and say what each predicts it would show.

## Answers and further reading

**"On the records".** (1) The Twin Cities counted as one place, as
Wheeler had asked: then the figure is about three-quarters, a great
majority; Minneapolis alone had a majority, but not a great one. (2) If
it means that all but eight preferred Minneapolis to Omaha, it fits:
eight is Omaha's count. Read as written, it does not, because
{{m11.sd_chicago}} South Dakota banks put Chicago first. (3) The 37. The statement's "remaining
21" (19 for Charlotte and 2 for New York) is what is left of the table's
431 after the other figures with Cincinnati at 27, and the table's rows
and columns add up with 27. (4) Exchange at par would remove the
balances kept only to collect checks. The interest a city bank paid
would remain, and so would the other services a correspondent sold.
Whether a balance still counted as a reserve was a matter for the Act's
reserve rules, not for par exchange.

**Chapter 11's review questions.**

1. Minneapolis {{m11.d9_minneapolis}} ({{m11.d9_minneapolis_pct}} per
   cent), St. Paul 93 ({{m11.d9_st_paul_pct}} per cent), the Twin Cities
   named together 42 ({{m11.d9_twin_cities_pct}} per cent).
2. That their balances ran first to Minneapolis, then to St. Paul, with
   Chicago above both: the reserve pyramid. Chart I's accounts by state
   point the same way, but count accounts by state, not bank by bank; the
   Minneapolis banks' own books would check it bank by bank.
3. Any two of: the interest the Minneapolis banks paid on bankers'
   balances (two per cent); the collection of checks, since there were no
   free collections and the Twin Cities banks charged on checks coming
   into their territory; and the law's counting part of such balances as
   reserves (Chapter 2).
4. A banker naming a city on the ballot would name the city where he
   already kept his balance, so the poll and the map record one fact
   twice: the network as it was. That is strong evidence that the map
   followed the network. Neither source tests how well Minneapolis, or
   St. Paul, would have served, so it is weak evidence on that.
5. *(normative)* No single answer. A good answer names who else had a
   stake (borrowers, merchants, farmers, the public), says what evidence
   could show whether the districts served them (for example, the cost
   and speed of collections after 1914), and marks which part of its
   answer rests on values, such as whose convenience a public map should
   serve.

**Open assignments (no answer printed).**

- Test Chapman's agreement with the Secretary. In the Comptroller of the
  Currency's annual reports for 1913 and 1920, find national banks'
  balances due to other banks in Minneapolis and St. Paul. Did the
  artificial balances largely disappear? What else changed between the
  two years?
- Read Jaremski and Wheelock (2017) in full. Which of their measures
  tests the ladder of this module, and what do they find for District
  No. 9?

**Further reading.** The book's Chapter 11. Senate Document 485 (1914),
pp. 235 and 349–354. The committee's decision and statement, pp. 7, 17,
22 and 24. Matthew S. Jaremski and David C. Wheelock, "Banker
Preferences, Interbank Connections, and the Enduring Structure of the
Federal Reserve System," *Explorations in Economic History* 66 (2017):
21–43. W. Brian Arthur, "Competing Technologies, Increasing Returns, and
Lock-In by Historical Events," *Economic Journal* 99 (1989): 116–131.
Michael L. Katz and Carl Shapiro, "Network Externalities, Competition,
and Compatibility," *American Economic Review* 75 (1985): 424–440.

[^m11a]: Reserve Bank Organization Committee, hearing at Chicago, 19
  January 1914, stenographer's minutes, pp. 1384–1385 and 1400,
  <https://fraser.stlouisfed.org/title/hearings-reserve-bank-organization-committee-chicago-illinois-584>.
  Pages are the minutes' own numbers.
[^m11b]: Committee statement of 10 April 1914, in Reserve Bank
  Organization Committee, *Decision* (1914), printed p. 24,
  <https://fraser.stlouisfed.org/files/docs/historical/Misc/ReserveBankDecision1914.pdf>.
[^m11c]: Same statement, printed p. 22.
[^m11d]: Chicago minutes, 19 January 1914, pp. 1384–1385 and 1400.
[^m11e]: Minneapolis brief, Chart I, in Reserve Bank Organization
  Committee, *Location of Reserve Districts in the United States*, Senate
  Document 485 (1914), printed p. 235,
  <https://fraser.stlouisfed.org/files/docs/historical/federal%20reserve%20history/rboc_locationdistricts.pdf>.
  The brief's count of the Minneapolis banks' own books.
[^m11f]: Senate Document 485, "First-choice vote for reserve-bank
  cities, by districts," District No. 9, printed p. 350, and District
  No. 7 (Iowa), p. 349.
[^m11g]: Senate Document 485, "First, second, and third choice votes for
  reserve-bank cities, by States," printed pp. 353 (Minnesota, Montana)
  and 354 (North Dakota).
[^m11h]: Chicago minutes, 19 January 1914, p. 1340. One bank's
  business, by its president's account.
[^m11i]: *Decision* (1914), printed p. 7.
[^m11j]: Federal Reserve Bank of Minneapolis, "About Us," read 19
  December 2026, <https://www.minneapolisfed.org/about-us>.
[^m11k]: Matthew S. Jaremski and David C. Wheelock, NBER Working Paper
  21553 (2015, revised 2016), abstract, read 19 December 2026,
  <https://www.nber.org/papers/w21553>. Paraphrased; the methods and
  tables were not read.
[^m11l]: Board of Governors of the Federal Reserve System, "Reserve
  Requirements," read 19 December 2026,
  <https://www.federalreserve.gov/monetarypolicy/reservereq.htm>.
[^m11m]: Federal Reserve Board, *First Annual Report* (1914), Exhibit K,
  printed pp. 196–197; Board of Governors, H.4.1 release of 17 December
  2026, table 6,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>.
