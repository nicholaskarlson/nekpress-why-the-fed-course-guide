# Module 10. Location and Market Areas

*With the book's Chapter 10, "Every City Makes Its Case".*

## Learning goals

After this module a reader should be able to:

- draw the market areas of two centers and find the edge between them;
- show how a head office worth more than a branch moves that edge, and
  by how much;
- count one set of ranked ballots under two rules, and find the weight on
  second choices at which the winner changes;
- tell a stated preference (a letter, a ballot) from a costly one (a
  balance kept where it earns no reserve credit), and say which kind of
  evidence the committee leaned on.

## The model

### Two centers on one line

Chapter 10's *Economics* box defines a *market area*: the territory whose
people find it cheaper to deal with one center than with any other. Its
edge runs where the cost of reaching two centers is the same. For a bank
in 1914 the cost was time. A check in the mail earned nothing until it
arrived, so the witnesses measured distance in hours of mail. O. J.
Sands of Richmond put Baltimore "four and a half to five hours further
from all of these southern points."[^m10a]

Put the two cities on one railway, {{m10.line_hours}} hours of mail apart
(a made-up round figure). A bank on the line between them, *x* hours from
Baltimore, is {{m10.line_hours}} − *x* hours from Richmond. If it simply
deals with the nearer city, the edge is halfway: {{m10.edge_h0}} hours
from each. Every bank south of Richmond, in the Carolinas, is in
Richmond's area on this measure, unless a head office in Baltimore were
worth more to it than the whole {{m10.line_hours}} hours.

### A head office worth more than a branch

The Act told each Reserve Bank to open branches, and the Secretary of the
Treasury pressed every delegation with the same point: with branches,
the head office "would not disturb the course of business a
particle."[^m10b] The witnesses disagreed. "I do not believe that you
ever get the same service and facilities with a branch that you do with
a headquarters," said A. C. Clapham of Washington; Sands said the head
office was better "because that is the court of last resort."[^m10c]

Write their claim as a number. Suppose dealing with the head office,
rather than a branch, is worth *h* hours of mail to a bank. If the head
office is at Richmond and Baltimore has a branch, a bank deals with
Richmond whenever ({{m10.line_hours}} − *x*) − *h* < *x*, that is,
whenever *x* > ({{m10.line_hours}} − *h*)/2. The edge moves toward
Baltimore by *h*/2:

| Head office worth, in hours | 0 (the Secretary) | 1 | 2 |
| --- | ---: | ---: | ---: |
| Edge, hours from Baltimore | {{m10.edge_h0}} | {{m10.edge_h1}} | {{m10.edge_h2}} |

The model turns the box's two readings into one parameter. If *h* is near
zero, branches do the daily work, service hardly depends on where the
head office sits, and what the cities were competing for was the prize
itself: the box's "prize decides" reading, in which spending to win a
privilege is *rent seeking*. If *h* is large, the head office belongs
where most of the district's banks already are: "service decides."

### What an hour costs

George A. Holderness of the North Carolina Bankers' Association said a
mail that left his town at seven in the evening reached Richmond the next
morning, but reached Baltimore about noon, "most too late for the
clearing."[^m10d] Missing the clearing cost a day. Take a made-up bank
with {{m10.checks_per_day}} of checks in the mail each day and money worth
{{m10.rate_pct}} per cent a year. Interest is reckoned by the calendar
day, so a day's delay costs 1/365 of a year's interest on each day's
checks: {{m10.checks_per_day}} × {{m10.rate}} ÷ 365 =
${{m10.day_cost}}. The bank sends checks on each of
{{m10.business_days}} business days a year, so the loss comes
{{m10.business_days}} times: {{m10.year_cost}} (computed before the
day's cost is rounded to the cent). Small for one bank; summed over hundreds of banks and
every year, it is what the delegations meant by service.

::: further
**Going further: the law of market areas.** On a map rather than a line,
let a bank's cost of dealing with center A be *p*~A~ + *t d*~A~, where
*d*~A~ is its distance from A, *t* the cost per mile and *p*~A~ a fixed
cost of dealing there, and likewise for B. The edge is where the costs are
equal:

$$d_A - d_B = \frac{p_B - p_A}{t}.$$

With *p*~A~ = *p*~B~ the edge is the straight line halfway between the
centers. With a difference in fixed costs, such as a head office worth
more than a branch, the difference of distances is constant along the
edge, so the edge is one branch of a hyperbola, curving around the
center that costs more to deal with. Frank Fetter named this the
economic law of market areas (see Further reading).
:::

## On the records

1. **The letters' sample.** Waldo Newcomer told the committee that of
   1,052 letters filed, 752 named Baltimore first and 280 named it second,
   which leaves {{m10.letters_other}} for other cities.[^m10e] That is
   {{m10.letters_first_pct}} per cent first choices for Baltimore. In the
   Comptroller's poll Baltimore had {{m10.baltimore_first_pct}} per cent
   of the district's first choices. Baltimore's own printed exhibit says
   its typical letter was "addressed by the Baltimore clearing house banks
   to their own southern correspondents only."[^m10f] Which difference
   between the two instruments explains most of the gap?
2. **The mail hours.** Holderness and Sands gave hours of mail from
   memory. Name a record of 1914 that would test
   them, and say what you would look up in it.
3. **Loans and balances.** The committee reported, from the
   Comptroller's sworn special reports, which it did not print, that Richmond's national banks were lending
   {{m10.loans_richmond}} in thirteen southern states on 13 January 1914,
   against {{m10.loans_baltimore}} for Baltimore's: {{m10.loans_ratio}}
   times as much. It added that southern banks kept $9,876,000 on deposit
   in Richmond, slightly more than in Baltimore, and called it suggestive
   that they did so "where they could not be counted in their
   reserves."[^m10g] Which of the two figures is the better evidence of
   where the southern banks chose to do business, and why?
4. **Leave out the candidates' states.** The committee said that outside
   Maryland and Virginia, Richmond had three times Baltimore's first
   choices.[^m10h] The state tables give {{m10.outside_richmond}} to
   {{m10.outside_baltimore}}, a ratio of {{m10.outside_ratio}}. Why might
   a fair count leave out the two candidates' own states?

## Work the numbers

**Files.** In `data/`: `m10_poll_district5.csv` (first, second and third
choices by state for Richmond, Baltimore, Washington, Pittsburgh and New
York, with each state's totals), `m10_district5_first.csv` (the district
table of first choices) and `m10_committee.csv` (the committee's figures
and Newcomer's letters). Programs: `code/python/market_areas.py` and
`code/r/market_areas.R`.

**The idea: the same ballots, different rules.** The Comptroller's poll
asked every national bank for a first, a second and a third choice: a
*ranked ballot*. A ranked ballot can be counted more than one way, and the
rule is a choice the counter makes. Adding the six state tables for the
District of Columbia, Maryland, North Carolina, South Carolina, Virginia
and West Virginia:[^m10i]

| City | First | Second | Third | Points, 3-2-1 |
| --- | ---: | ---: | ---: | ---: |
| Richmond | {{m10.richmond_first}} | {{m10.richmond_second}} | {{m10.richmond_third}} | {{m10.richmond_points}} |
| Baltimore | {{m10.baltimore_first}} | {{m10.baltimore_second}} | {{m10.baltimore_third}} | {{m10.baltimore_points}} |
| Washington | {{m10.washington_first}} | {{m10.washington_second}} | {{m10.washington_third}} | {{m10.washington_points}} |

Counting first choices alone (*plurality*), Richmond wins. Giving three
points for a first choice, two for a second and one for a third (a
*points count*), Baltimore wins: it had {{m10.second_ratio}} times
Richmond's second choices.

Where does the winner change? Count a first choice as 1 and a second as
*w*, and leave out thirds. With *R*~1~ and *R*~2~ Richmond's first and
second choices, and *B*~1~ and *B*~2~ Baltimore's, Richmond scores
*R*~1~ + *R*~2~*w* and Baltimore *B*~1~ + *B*~2~*w*. They are equal at

$$w^* = \frac{R_1 - B_1}{B_2 - R_2},$$

which with the table's figures is {{m10.crossing_weight}}. At *w* = 0.5 the scores are {{m10.w5_richmond}} and {{m10.w5_baltimore}};
at *w* = 1 they are {{m10.w10_richmond}} and {{m10.w10_baltimore}}. If a
second choice counts for more than about two-thirds of a first, Baltimore
wins. Finding the value of a parameter at which a conclusion flips is a
*sensitivity analysis*: it tells you how much the conclusion depends on
a choice nobody can prove right.

**The code.** Python:

```python
def score(city, weights, rows=POLL):
    return sum(w * n for w, n in zip(weights, totals(city, rows)))

r1, r2, _ = totals("richmond")
b1, b2, _ = totals("baltimore")
crossing = (r1 - b1) / (b2 - r2)
```

R:

```r
score <- function(city, weights, rows = poll) sum(weights * totals(city, rows))
r <- totals("richmond")
b <- totals("baltimore")
crossing <- (r[1] - b[1]) / (b[2] - r[2])
```

**Check it.** The state tables give Richmond and Baltimore the same first
choices as the district table, {{m10.richmond_first}} and
{{m10.baltimore_first}} (match: {{m10.first_matches_table}}). The state
tables hold {{m10.gap_total}} more first choices than the district's
{{m10.district_total}}, because the West Virginia table counts the whole
state, including banks in the four counties that went to Cleveland. The
program finds where they went: {{m10.gap_pittsburgh}} more for Pittsburgh
and {{m10.gap_new_york}} for New York, none for the three candidates. So
none of those banks put Baltimore first. Suppose, at worst, that every
one put Baltimore second. Removing them takes away at most two points
each, and Baltimore still has {{m10.baltimore_points_worst}} to
Richmond's {{m10.richmond_points}}. The points result does not hang on
the edge of the table.

The points each state's banks gave the two leading candidates (3 for
a first choice, 2 for a second, 1 for a third):

| Banks of | Richmond | Baltimore |
| --- | ---: | ---: |
| District of Columbia | {{m10.pts_dc_richmond}} | {{m10.pts_dc_baltimore}} |
| Maryland | {{m10.pts_md_richmond}} | {{m10.pts_md_baltimore}} |
| Virginia | {{m10.pts_va_richmond}} | {{m10.pts_va_baltimore}} |
| West Virginia | {{m10.pts_wv_richmond}} | {{m10.pts_wv_baltimore}} |
| North Carolina | {{m10.pts_nc_richmond}} | {{m10.pts_nc_baltimore}} |
| South Carolina | {{m10.pts_sc_richmond}} | {{m10.pts_sc_baltimore}} |
| All six | {{m10.richmond_points}} | {{m10.baltimore_points}} |

**Try it.** Leave out Maryland and Virginia and count points again. Who
wins? (Answer: Richmond, {{m10.outside_richmond_points}} to
{{m10.outside_baltimore_points}}. Baltimore's lead on points comes from
its home state: Maryland's banks gave it a margin of {{m10.md_margin}}
points over Richmond, while Virginia's gave Richmond a margin of
{{m10.va_margin}}.)

## Then and now

The map of 1914 is still the map of the Fifth District. On 19 December
2026 the Federal Reserve Bank of Richmond described its district as North
and South Carolina, Virginia, Maryland, the District of Columbia and most
of West Virginia, with its head office in Richmond and branches in
Baltimore and Charlotte.[^m10j] Baltimore, which lost the head office,
and Charlotte, which drew 19 first choices in the poll, both have
branches.

The mail trains have gone. In late 2003 the Reserve Banks processed paper
checks at 45 offices. By 26 February 2010 they had closed all but one,
in Cleveland. When the Check Clearing for the 21st Century Act took
effect in October 2004, every item the Reserve Banks processed was paper;
by March 2010 almost all were processed as images.[^m10k]

1. Holderness's case was about hours of mail. With checks cleared as
   images, what is left of the reason for a nearby head office? Name one
   thing a head office does that a branch or an image cannot.
2. In the model, what value of *h* does electronic clearing suggest? If
   *h* is near zero, which of the box's two readings does today's map of
   head offices and branches fit?
3. The district's boundaries have hardly moved since 1914, though the
   cost of reaching a Reserve Bank has fallen to almost nothing. What
   besides the cost of distance could hold a map in place? (Module 11
   takes this up.)

## How each school reads it

- **Public backstop.** A lender of last resort must reach the district's
  banks quickly in a run, so service decides: how soon a bank can get
  credit, and on what terms. *Prediction:* in the strains after 1914,
  banks near a head office got credit sooner, or on easier terms, than
  banks of the same size whose nearest office was a branch.
- **Free banking and private order.** The banks' own trade had already
  drawn the market areas; the poll and the balances were the map.
  *Prediction:* when counties later asked to move from one district to
  another, they moved toward the city where their banks kept balances.
- **Monetarist.** What matters is the quantity of money for the whole
  country, relative to the demand for it; where a head office sits
  changes little. *Prediction:* after 1914, national money and nominal
  spending explain the district's prices and output better than the site
  of its offices does; local differences in deposits, where they appear,
  follow local trade rather than the head office.
- **Keynesian.** A lender close to a region's trade can keep credit
  flowing when its trade slumps. *Prediction:* in regional downturns of
  the 1920s, among similarly affected regions, credit and employment
  held up better where banks had quicker access to a Reserve Bank
  office.
- **Austrian.** The knowledge that decides the best site is spread among
  thousands of banks and shows in what they pay for, such as balances
  kept where they earn no reserve credit; a committee can read some of
  it, but its map, once drawn, cannot change as trade changes.
  *Prediction:* where the committee's lines departed from the banks'
  balances, or where trade later moved, requests to change districts
  were most frequent.
- **Public choice.** The prize decides: cities spent on delegations,
  briefs and resolutions to win the prestige and business of a head
  office. *Prediction:* the effort cities spent rose with the size of
  the prize, not with any difference in service, and close calls went to
  the city with more political weight on the committee or in Congress.
- **Modern Monetary Theory.** The Reserve Banks are offices of the
  currency's issuer, and what moves money is its settlement of payments
  on its own books, not a city's address. *Prediction:* once payments
  between districts were settled on the Reserve Banks' books, the time a
  payment took no longer depended on whether a bank's city had a head
  office or a branch.

**Exercise.** The box's two readings, "service decides" and "the prize
decides," predict different things about the Baltimore branch after it
opened. Name one record of the Baltimore branch that would show which
held, and say what each reading predicts it would show.

## Answers and further reading

**"On the records".** (1) The sample. Baltimore's banks wrote to their
own correspondents, banks already doing business with Baltimore, and
merchants wrote to their own customers; the Comptroller polled every
national bank. The question differed too: Newcomer's letter named one city
and asked for a recommendation. (2) The *Official Guide of the Railways*
or a railroad's own timetable for January 1914, and the Post Office's
schedules of mail trains: the departure of the evening mail from a North
Carolina town and its arrival at Richmond and at Baltimore. (3) The
balances. A loan shows where Richmond's banks reached; a balance shows
where the southern banks chose to keep money, and a balance kept where it
could not count as a reserve cost the bank something, so it is a revealed
preference. Both figures are the committee's own, from reports it did not
print, so both stand on the committee's word until the Comptroller's
special reports of 13 January 1914 are found and the sums redone. (4) Each candidate city's own state votes heavily for it, as a
candidate votes for himself. Leaving those states out asks how the rest
of the district ranked the two, and the answer, about three to one, is
the committee's.

**Chapter 10's review questions.**

1. Whether Baltimore would be the writer's first choice, and if not,
   whether it would be the second. The letters went from Baltimore banks
   to their own correspondents and from merchants to their customers. The
   design favored Baltimore by naming only Baltimore and asking for a
   recommendation, and by being sent from a supplier to a customer.
2. Because a check in the mail earned nothing until it arrived, so time,
   not miles, was the cost. A timetable would test the hours the
   witnesses gave, such as an evening mail from North Carolina reaching
   Richmond the next morning and Baltimore about noon.
3. Clapham said a branch never gave the same service and facilities as a
   headquarters; Sands said a branch could not handle business with the
   same facility and despatch, because the head office was the court of
   last resort. Evidence after 1914: how long the Baltimore branch took
   to handle discounts and collections compared with the head office, and
   whether banks in its territory used the Reserve Bank less.
4. Because the balances could not count toward the banks' reserves in
   Richmond, which was not a reserve city, so keeping them there was a
   costly choice. A deposit shows where a bank actually put its money; a
   letter shows only what it was willing to say.
5. *(normative)* No single answer. A good answer separates the parts: the
   positive part (which rule did the committee use, and which city did
   each rule favor, as in Work the numbers) and the part that rests on
   values (whether a broad second-choice support should count against a
   larger block of first choices).

**Open assignments (no answer printed).**

- Find a railway timetable for January 1914 and test Holderness's
  account: when did the evening mail from a central North Carolina town
  reach Richmond, and when Baltimore?
- Using the Federal Reserve Board's annual reports of the 1920s, compare
  the discounts handled at the Baltimore branch and at the Richmond head
  office, per member bank in each territory. Which reading of the box do
  your figures support?

**Further reading.** The book's Chapter 10. Senate Document 485 (1914),
pp. 10–11 and 349–355. The committee's decision and statement of 2 and
10 April 1914, pp. 5 and 24–25. Frank A. Fetter, "The Economic Law of
Market Areas," *Quarterly Journal of Economics* 38 (1924): 520–529.
Kenneth J. Arrow, *Social Choice and Individual Values* (1951), on why no
rule for counting ranked ballots is free of choices.

[^m10a]: Reserve Bank Organization Committee, hearing at Washington, 15
  January 1914, stenographer's minutes, p. 898,
  <https://fraser.stlouisfed.org/title/hearings-reserve-bank-organization-committee-washington-dc-598>.
  Pages are the minutes' own numbers.
[^m10b]: Same minutes, 15 January 1914, p. 895; on branches, p. 827. The
  Act's § 3 told each Reserve Bank to establish branch banks in its
  district: *Federal Reserve Act*, Public Law 43, printed p. 3,
  <https://fraser.stlouisfed.org/files/docs/historical/fr_act/1913_fedresact_publiclaw43.pdf>.
[^m10c]: Same minutes, 14 January 1914, p. 690 (Clapham), and 15
  January 1914, p. 898 (Sands).
[^m10d]: Same minutes, 15 January 1914, p. 915.
[^m10e]: Same minutes, 14 January 1914, p. 715. The count is
  Newcomer's own.
[^m10f]: Reserve Bank Organization Committee, *Location of Reserve
  Districts in the United States*, Senate Document 485 (1914), printed
  p. 10,
  <https://fraser.stlouisfed.org/files/docs/historical/federal%20reserve%20history/rboc_locationdistricts.pdf>.
[^m10g]: Committee statement of 10 April 1914, in Reserve Bank
  Organization Committee, *Decision* (1914), printed p. 25,
  <https://fraser.stlouisfed.org/files/docs/historical/Misc/ReserveBankDecision1914.pdf>.
  The sworn reports themselves are not printed.
[^m10h]: Same statement, printed p. 24.
[^m10i]: Senate Document 485, "First, second, and third choice votes for
  reserve-bank cities, by States," printed pp. 352–355; the district
  table, p. 349. Ballots naming two cities ("Baltimore or Washington")
  are counted for neither.
[^m10j]: Federal Reserve Bank of Richmond, "About Us," read 19 December
  2026, <https://www.richmondfed.org/about_us>.
[^m10k]: Federal Reserve Banks, "Federal Reserve Banks Complete Check
  Processing Infrastructure Changes," press release, 2 March 2010,
  <https://www.federalreserve.gov/newsevents/pressreleases/other20100302a.htm>.
