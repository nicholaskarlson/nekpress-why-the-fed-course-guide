# Module 8. Central and Regional Decisions

*With the book's Chapter 8, "One Board, Many Banks".*

## Learning goals

After this module a reader should be able to:

- say what a center gains by deciding and what a region gains, using
  local knowledge and spillovers between districts;
- model a center that reviews its districts' choices, and reproduce the
  Board's first rate decision of 1914 with it;
- measure how alike twelve banks' choices were (range and standard
  deviation) and how evenly the system's weight was spread (largest
  share, Herfindahl index and effective number);
- compare how rates and resources were divided among the twelve Reserve
  Banks in 1914 and in December 2026.

## The model

### Local knowledge and spillovers

Chapter 8's *Economics* box sets out the trade. A Reserve Bank in a
district knows its crops, its seasons and its borrowers better than a
board in Washington can: that is *local knowledge*. But districts affect
one another. When gold drains from one region, or a run in one city
frightens depositors in another, a choice that suits one district can
harm the rest: a cost that falls outside the decision, an
*externality*. Most designs mix the two by *delegation*: the center hands
a decision to a local body and keeps a check on it. The Act of 1913 let
each Reserve Bank set its own discount rates, subject to review and
determination by the Board.[^m8a]

### A center that reviews

Suppose each district proposes a rate, and the center sets the final
rate to balance two aims: staying close to what the district proposed,
which uses its local knowledge, and staying close to a common level,
because rates that differ widely pull funds from one district to
another. Give the second aim a weight, written $\lambda$ (lambda), against a
weight of 1 on the first. The rate that balances them moves each
proposal part of the way toward the common level.

Work one case before the general rule. A district proposes 5 per cent
when the common level is 6: its proposal is 1 point below. With equal
weight on the two aims ($\lambda = 1$), the center splits the
difference and keeps half of that point, so the rate becomes
{{m8.pull1_low}}. With three times the weight on keeping districts
alike ($\lambda = 3$), it keeps a quarter of the point, and the rate
becomes {{m8.pull3_low}}.

In November 1914 the Reserve Banks proposed rates from 5 to 7 per cent
for 90-day paper, and the Board fixed rates from 5½ to 6½.[^m8b] Take
the common level as 6 per cent, the middle of the proposals:

| Weight on keeping districts alike ($\lambda$) | Share of each proposal kept | 5 per cent becomes | 7 per cent becomes |
| ---: | ---: | ---: | ---: |
| 0 | {{m8.pull0_weight}} | {{m8.pull0_low}} | {{m8.pull0_high}} |
| 1 | {{m8.pull1_weight}} | {{m8.pull1_low}} | {{m8.pull1_high}} |
| 3 | {{m8.pull3_weight}} | {{m8.pull3_low}} | {{m8.pull3_high}} |

With $\lambda = 0$ the districts decide alone: the box's "twelve banks." As $\lambda$
grows without limit every rate goes to 6: "one bank with branches." The
Board's decision matches $\lambda = 1$ at both ends of the range. The report
gives only the ends, so it cannot show whether the Board moved every
proposal halfway or simply set a floor and a ceiling.

::: further
**Going further: shrinkage.** For a district that proposes $p$, the
center chooses $r$ to minimize $(r - p)^2 + \lambda (r - c)^2$, where $c$ is
the common level. Setting the derivative to zero gives

$$r = c + \frac{p - c}{1 + \lambda}.$$

Each proposal keeps the share $1/(1 + \lambda)$ of its distance from the common
level. Statisticians call a pull of this kind toward a shared value
*shrinkage*: it gives up a little of each unit's own information to
gain agreement among the units. The same arithmetic appears whenever
many local estimates are combined with one overall estimate.
:::

## On the records

1. **A head office in all but name.** The Glass committee said that its
   bill's power to make one Reserve Bank rediscount for another "is not
   different in nature from that which is exerted by the head office of
   a central bank possessing several branches."[^m8c] Which reading in
   the box does that power fit? How did the bill fence it in?
2. **The farm seat.** The House bill put the Secretary of Agriculture on
   the Board ex officio, as "the natural representative" of the
   producing regions; the law did not.[^m8d] Using the box's ideas, does
   a seat on the Board give a region local knowledge, a vote, or both?
3. **The Board's third.** In 1914 the Board appointed 36 directors, three
   for each Reserve Bank's board of nine (Chapter 8). What share of each
   board did Washington choose, and what did the member banks choose?
4. **Twelve columns.** Lindbergh warned of "one central bank controlled
   by Wall Street stockholders."[^m8e] The Board's weekly statements
   printed a column for every Reserve Bank. At the end of 1914, New York
   held {{m8.resources_1914_ny_pct}} per cent of the system's total
   resources. Does that share support his fear, refute it, or neither?

## Work the numbers

**Files.** In `data/`: `m08_discount_rates_1914.csv`,
`m08_reserve_banks.csv` and `m08_totals.csv`. Programs:
`code/python/districts.py` and `code/r/districts.R`.

**The idea: spread and concentration.** Two different questions get
two different measures. *How alike were the banks' choices?* is a
question about spread: the range (highest less lowest) and the standard
deviation (roughly, the typical distance from the average). *How evenly
was the system's weight shared?* is a question about concentration: the
largest share; the Herfindahl index, the sum of every bank's squared
share; and its inverse, the *effective number* of banks, which says how
many equal banks would give the same index. Twelve equal banks would
each hold {{m8.equal_share_pct}} per cent, for an index of
{{m8.equal_hhi}} and an effective number of 12.

Every figure the measures below use is in this table, so each can be
redone by hand:[^m8t]

Discount rates, per cent a year:

| Reserve Bank | 90 days, 16 Nov. 1914 | 90 days, 1 Jan. 1915 | Times the 90-day rate changed in between | Farm paper, 1 Jan. 1915 |
| ---------------- | ---------: | ---------: | ---------: | ---------: |
| Boston | {{m8.t_boston_r90_nov16}} | {{m8.t_boston_r90_jan1}} | {{m8.t_boston_r90_changes}} | {{m8.t_boston_farm_jan1}} |
| New York | {{m8.t_new_york_r90_nov16}} | {{m8.t_new_york_r90_jan1}} | {{m8.t_new_york_r90_changes}} | {{m8.t_new_york_farm_jan1}} |
| Philadelphia | {{m8.t_philadelphia_r90_nov16}} | {{m8.t_philadelphia_r90_jan1}} | {{m8.t_philadelphia_r90_changes}} | {{m8.t_philadelphia_farm_jan1}} |
| Cleveland | {{m8.t_cleveland_r90_nov16}} | {{m8.t_cleveland_r90_jan1}} | {{m8.t_cleveland_r90_changes}} | {{m8.t_cleveland_farm_jan1}} |
| Richmond | {{m8.t_richmond_r90_nov16}} | {{m8.t_richmond_r90_jan1}} | {{m8.t_richmond_r90_changes}} | {{m8.t_richmond_farm_jan1}} |
| Atlanta | {{m8.t_atlanta_r90_nov16}} | {{m8.t_atlanta_r90_jan1}} | {{m8.t_atlanta_r90_changes}} | {{m8.t_atlanta_farm_jan1}} |
| Chicago | {{m8.t_chicago_r90_nov16}} | {{m8.t_chicago_r90_jan1}} | {{m8.t_chicago_r90_changes}} | {{m8.t_chicago_farm_jan1}} |
| St. Louis | {{m8.t_st_louis_r90_nov16}} | {{m8.t_st_louis_r90_jan1}} | {{m8.t_st_louis_r90_changes}} | {{m8.t_st_louis_farm_jan1}} |
| Minneapolis | {{m8.t_minneapolis_r90_nov16}} | {{m8.t_minneapolis_r90_jan1}} | {{m8.t_minneapolis_r90_changes}} | {{m8.t_minneapolis_farm_jan1}} |
| Kansas City | {{m8.t_kansas_city_r90_nov16}} | {{m8.t_kansas_city_r90_jan1}} | {{m8.t_kansas_city_r90_changes}} | {{m8.t_kansas_city_farm_jan1}} |
| Dallas | {{m8.t_dallas_r90_nov16}} | {{m8.t_dallas_r90_jan1}} | {{m8.t_dallas_r90_changes}} | {{m8.t_dallas_farm_jan1}} |
| San Francisco | {{m8.t_san_francisco_r90_nov16}} | {{m8.t_san_francisco_r90_jan1}} | {{m8.t_san_francisco_r90_changes}} | {{m8.t_san_francisco_farm_jan1}} |

Size: the 1914 figures are for 31 December 1914, in thousands of
dollars; the 2026 figures are for 16 December 2026, in millions of
dollars.

| Reserve Bank | Resources, 1914 | Capital paid in, 1914 | Assets, 2026 | Capital paid in, 2026 |
| ---------------- | ---------: | ---------: | ---------: | ---------: |
| Boston | {{m8.t_boston_resources_1914}} | {{m8.t_boston_capital_1914}} | {{m8.t_boston_assets_2026}} | {{m8.t_boston_capital_2026}} |
| New York | {{m8.t_new_york_resources_1914}} | {{m8.t_new_york_capital_1914}} | {{m8.t_new_york_assets_2026}} | {{m8.t_new_york_capital_2026}} |
| Philadelphia | {{m8.t_philadelphia_resources_1914}} | {{m8.t_philadelphia_capital_1914}} | {{m8.t_philadelphia_assets_2026}} | {{m8.t_philadelphia_capital_2026}} |
| Cleveland | {{m8.t_cleveland_resources_1914}} | {{m8.t_cleveland_capital_1914}} | {{m8.t_cleveland_assets_2026}} | {{m8.t_cleveland_capital_2026}} |
| Richmond | {{m8.t_richmond_resources_1914}} | {{m8.t_richmond_capital_1914}} | {{m8.t_richmond_assets_2026}} | {{m8.t_richmond_capital_2026}} |
| Atlanta | {{m8.t_atlanta_resources_1914}} | {{m8.t_atlanta_capital_1914}} | {{m8.t_atlanta_assets_2026}} | {{m8.t_atlanta_capital_2026}} |
| Chicago | {{m8.t_chicago_resources_1914}} | {{m8.t_chicago_capital_1914}} | {{m8.t_chicago_assets_2026}} | {{m8.t_chicago_capital_2026}} |
| St. Louis | {{m8.t_st_louis_resources_1914}} | {{m8.t_st_louis_capital_1914}} | {{m8.t_st_louis_assets_2026}} | {{m8.t_st_louis_capital_2026}} |
| Minneapolis | {{m8.t_minneapolis_resources_1914}} | {{m8.t_minneapolis_capital_1914}} | {{m8.t_minneapolis_assets_2026}} | {{m8.t_minneapolis_capital_2026}} |
| Kansas City | {{m8.t_kansas_city_resources_1914}} | {{m8.t_kansas_city_capital_1914}} | {{m8.t_kansas_city_assets_2026}} | {{m8.t_kansas_city_capital_2026}} |
| Dallas | {{m8.t_dallas_resources_1914}} | {{m8.t_dallas_capital_1914}} | {{m8.t_dallas_assets_2026}} | {{m8.t_dallas_capital_2026}} |
| San Francisco | {{m8.t_san_francisco_resources_1914}} | {{m8.t_san_francisco_capital_1914}} | {{m8.t_san_francisco_assets_2026}} | {{m8.t_san_francisco_capital_2026}} |

**The rates, six weeks.** The Board's report prints every change in each
Reserve Bank's discount rates from the opening on 16 November 1914 to 1
January 1915.[^m8f] For paper of over 60 to 90 days:

| | 16 November 1914 | 1 January 1915 |
| --- | ---: | ---: |
| Average of twelve banks (per cent) | {{m8.r90_nov16_mean}} | {{m8.r90_jan1_mean}} |
| Standard deviation (points) | {{m8.r90_nov16_sd}} | {{m8.r90_jan1_sd}} |
| Lowest and highest | {{m8.r90_nov16_low}} and {{m8.r90_nov16_high}} | {{m8.r90_jan1_low}} and {{m8.r90_jan1_high}} |
| Range (points) | {{m8.r90_nov16_range}} | {{m8.r90_jan1_range}} |

In six weeks {{m8.r90_banks_changed}} of the twelve banks changed this
rate, {{m8.r90_changes}} times in all (the column of changes in the
first table), each on its own date, and every change was a cut; the
dates are in the data file. Rates fell and spread apart: the range doubled.

**The weight, two dates.** The same report prints each bank's total
resources and capital paid in at the end of each week; the table uses
31 December 1914.[^m8g] The Board's weekly table gives each bank's total
assets and capital paid in; the table uses Wednesday, 16 December
2026.[^m8h]

| Measure | New York's share (per cent) | Herfindahl index | Effective number of banks |
| --- | ---: | ---: | ---: |
| Total resources, 1914 | {{m8.resources_1914_ny_pct}} | {{m8.resources_1914_hhi}} | {{m8.resources_1914_eff}} |
| Capital paid in, 1914 | {{m8.capital_1914_ny_pct}} | {{m8.capital_1914_hhi}} | {{m8.capital_1914_eff}} |
| Total assets, 2026 | {{m8.assets_2026_ny_pct}} | {{m8.assets_2026_hhi}} | {{m8.assets_2026_eff}} |
| Capital paid in, 2026 | {{m8.capital_2026_ny_pct}} | {{m8.capital_2026_hhi}} | {{m8.capital_2026_eff}} |

One index worked through: in 1914 New York held a share of
{{m8.resources_1914_ny_share}} of total resources; squared, that is
{{m8.resources_1914_ny_sq}}. Doing the same for each of the twelve banks
and adding the squares gives the Herfindahl index,
{{m8.resources_1914_hhi}}, and 1 ÷ {{m8.resources_1914_hhi}} gives the
effective number, {{m8.resources_1914_eff}}.

Measured by resources, the twelve banks of 1914 were worth about
{{m8.resources_1914_eff}} equal banks; measured by the capital the
member banks had paid in, about {{m8.capital_1914_eff}}. The answer to
"how concentrated?" depends on what is counted.

**The code.** Python:

```python
def concentration(values):
    total = sum(values)
    shares = [v / total for v in values]
    hhi = sum(s * s for s in shares)
    return total, max(shares), hhi, 1 / hhi
```

R:

```r
concentration <- function(values) {
  total <- sum(values)
  shares <- values / total
  hhi <- sum(shares^2)
  c(total = total, top = max(shares), hhi = hhi, eff = 1 / hhi)
}
```

**Check it.** The twelve columns of 1914 must add to the system totals
the Board printed, $277,844 thousand of resources and $18,051 thousand
of capital; a test checks that they do, to the thousand. The twelve
columns of 2026 add to within $2 million of the printed total, which the
Board notes can happen because of rounding.

**Try it.** Set $\lambda$ to 3 in the review model. Where do the proposals of
5 and 7 per cent end up? (Answer: {{m8.pull3_low}} and
{{m8.pull3_high}}. The more weight the center puts on keeping districts
alike, the less of each district's own proposal survives.)

## Then and now

Today the twelve Reserve Banks charge one rate. On 19 December 2026 the
discount window's own page listed the same primary credit rate, 4.25 per
cent, and the same secondary credit rate, 4.75 per cent, for all twelve
districts, each effective 10 December 2026: a spread of zero.[^m8i] The
form of 1913 survives. When the Board raised the primary credit rate to
4.25 per cent, its implementation note said it had "approved requests to
establish that rate submitted by the Board of Directors" of eleven
Reserve Banks; Minneapolis was not among those it named.[^m8j]

The main decision of monetary policy has moved to one committee. The
Federal Open Market Committee has twelve members: the seven members of
the Board of Governors, the president of the Federal Reserve Bank of New
York, and four of the other eleven Reserve Bank presidents, who vote for
a year at a time in rotation among four groups of banks. The presidents
who do not vote still attend and take part.[^m8k]

The weight is less even than in 1914. On Wednesday, 16 December 2026,
the twelve banks held total assets of ${{m8.assets_2026_total_tn}}
trillion; New York held {{m8.assets_2026_ny_pct}} per cent, and the
effective number of banks was {{m8.assets_2026_eff}}. The same table
shows the Treasury's own account, about $924 billion, held entirely at
New York.[^m8l]

1. The discount window page shows Minneapolis at the same rate, from the
   same date, as the eleven banks the Board named. How could both
   records be right? Which record would settle it?
2. New York's share of the system's assets rose from
   {{m8.resources_1914_ny_pct}} to {{m8.assets_2026_ny_pct}} per cent.
   Name two reasons a Reserve Bank's assets can be large that have
   nothing to do with who makes policy.
3. The rotation groups Minneapolis with Kansas City and San Francisco.
   What does a rotation give up, and what does it gain, compared with
   one seat for every bank?

## How each school reads it

- **Public backstop.** Runs and drains of gold cross district lines, so
  someone must be able to act for the whole country. *Prediction:* in
  crises, the Board overruled district rates or moved funds between
  Reserve Banks.
- **Free banking and private order.** Decisions near the facts use
  knowledge a center lacks, and competing banks with branches would
  price credit to local conditions without any districts or
  administered rates at all. *Prediction:* where district rates
  differed, the differences followed the local market rates that
  competing banks set, and a single rate would have been out of line
  with them in some districts.
- **Monetarist.** What matters is the quantity of money for the whole
  country, and twelve rates can pull against one another. *Prediction:*
  the growth of money was steadier once rate decisions moved to one
  body.
- **Keynesian.** A single center can lean against a national slump.
  *Prediction:* once decisions were centralized, rate cuts came together
  across districts when the economy turned down.
- **Austrian.** One center's mistake becomes everyone's. *Prediction:*
  after centralization, booms and busts in credit became national rather
  than regional.
- **Public choice.** Each body seeks room for its own judgment, and
  crises are when the center gains power. *Prediction:* the laws that
  moved decisions to Washington followed crises.
- **Modern Monetary Theory.** The currency's issuer settles payments for
  the whole country on its own books, so one policy rate reaches every
  district; what rate to set is a public choice on which the school's
  writers differ. A uniform rate still leaves local access to credit
  unequal.
  *Prediction:* when rates became uniform, local differences in lending
  persisted, and followed local demand and access to credit rather than
  the district rate.

**Exercise.** The public-backstop and free-banking readings predict
opposite things about district rates. Name the record of 1915 or 1916,
from Chapter 8's verdict, that would show which held.

## Answers and further reading

**"On the records".** (1) The "one bank with branches" reading: the
power let the center move one district's resources to another. The
bill allowed it only in time of emergency, by a unanimous vote of the
Board, and with an extra charge of 1 to 3 per cent above the going rate;
the law kept a vote of at least five members and dropped the rest.
(2) Both, as the committee saw it: knowledge of the producing regions
and a member to speak for them. Only the vote is a matter of structure;
the knowledge could also come from a district's own directors.
(3) One third of each board, three of nine; the member banks elected the
other six. (4) Neither on its own. A share of {{m8.resources_1914_ny_pct}}
per cent is large but not total, and Lindbergh's fear was that the other
districts would never organize: all twelve opened, which refutes that
part. Whether New York's weight gave it control is a question the share
cannot answer.

**Chapter 8's review questions.**

1. The power to permit or require one Reserve Bank to rediscount the
   paper of another. The House bill allowed it only in time of
   emergency, by a unanimous vote of the reserve board, and with a charge
   of 1 to 3 per cent above the going rate.
2. The Secretary of the Treasury, the Secretary of Agriculture and the
   Comptroller of the Currency, with four members chosen by the
   President. The law dropped the Secretary of Agriculture. The
   committee had included him because conditions in the producing
   regions would deserve special consideration, and he was their natural
   representative.
3. The Reserve Banks proposed 5 to 7 per cent for 90-day paper; the
   Board, deciding to act with prudence and conservatism, fixed the
   rates at 5½ to 6½. It narrowed the range without making the rates
   uniform, so it fits neither reading cleanly: between the two, as the
   box says. The Board's exhibit adds that in the next six weeks the
   banks cut their rates on their own dates and the range doubled, which
   leans toward "twelve banks."
4. The Board's weekly statements, with a column for each Reserve Bank,
   and the date each opened. All twelve opened for business on 16
   November 1914, so the prediction that the other districts would drop
   out did not come true.
5. *(normative)* No single answer. A good answer chooses, gives
   reasons, and marks which parts evidence could test (for example,
   whether district rates followed local conditions) and which rest on
   values (for example, whether a region should have a voice of its own
   in national decisions).

**Open assignments (no answer printed).**

- The Board's *Second Annual Report* (1915) continues the table of rate
  changes. Extend the table above to the end of 1915. Did the twelve
  rates move together or apart, and when?
- Recompute the concentration measures for December 2026 using Federal
  Reserve notes instead of total assets (H.4.1, table 6). Which bank's
  share changes most, and why might it?

**Further reading.** The book's Chapter 8. Federal Reserve Board, *First
Annual Report* (1914), pp. 7–23 and Exhibits K and M. House Report No. 69
(1913), pp. 11–18 and 43–45. The Board's page on the Federal Open
Market Committee. On the Herfindahl index and its use in judging
concentration among firms, any textbook of industrial organization.

[^m8a]: *Federal Reserve Act* (23 December 1913), § 14(d), 38 Stat.
  265,
  <https://www.govinfo.gov/content/pkg/STATUTE-38/pdf/STATUTE-38-Pg251-2.pdf>.
  The book's Chapter 8.
[^m8b]: Federal Reserve Board, *First Annual Report* (1914), printed
  p. 10,
  <https://fraser.stlouisfed.org/files/docs/publications/arfr/1910s/arfr_1914.pdf>.
[^m8c]: House Report No. 69 (1913), printed p. 45,
  <https://fraser.stlouisfed.org/title/changes-banking-currency-system-united-states-394>;
  the bill's § 12(b), printed p. 119.
[^m8d]: House Report No. 69, printed p. 43; the bill's § 11, printed
  p. 117. *Federal Reserve Act*, § 10, 38 Stat. 260.
[^m8e]: House Report No. 69, "Minority Views" submitted by Mr.
  Lindbergh, printed p. 141.
[^m8t]: *First Annual Report*, Exhibit M, tables No. 3 and No. 4, printed
  p. 203 (the rates); Exhibit K, printed pp. 196–197 (1914, thousands of
  dollars); H.4.1, release of 17 December 2026, table 6 (2026, millions
  of dollars). The repository's files `data/m08_discount_rates_1914.csv`
  and `data/m08_reserve_banks.csv` hold the same figures.
[^m8f]: *First Annual Report*, Exhibit M, "Changes in discount rates of
  each of the Federal reserve banks and dates when made effective from
  Nov. 16, 1914, to Jan. 1, 1915," table No. 3, printed p. 203. The
  figures are in `data/m08_discount_rates_1914.csv`.
[^m8g]: *First Annual Report*, Exhibit K, "Resources and liabilities of
  each of the 12 Federal reserve banks," printed pp. 196–197, in
  thousands of dollars.
[^m8h]: Board of Governors, H.4.1, release of 17 December 2026, table 6,
  "Statement of Condition of Each Federal Reserve Bank," for Wednesday,
  16 December 2026, read 19 December 2026,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>.
[^m8i]: Federal Reserve Discount Window, "Current Discount Rates," read
  19 December 2026, <https://www.frbdiscountwindow.org/pages/discount-rates>.
[^m8j]: Board of Governors, "Implementation Note issued December 9,
  2026," read 19 December 2026,
  <https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm>.
[^m8k]: Board of Governors, "Federal Open Market Committee," page last
  updated 9 December 2026, read 19 December 2026,
  <https://www.federalreserve.gov/monetarypolicy/fomc.htm>.
[^m8l]: H.4.1, 17 December 2026, table 6, "U.S. Treasury, General
  Account."
