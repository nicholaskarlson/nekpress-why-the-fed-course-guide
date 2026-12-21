# Module 9. Seasonal Credit and the Farm

*With the book's Chapter 9, "Paper from the Field".*

## Learning goals

After this module a reader should be able to:

- tell working capital from fixed capital, and say which section of the
  Act of 1913 served each;
- price a crop note, and apply section 24's rules to a loan on farm land;
- explain a maturity mismatch, and why the Act kept long farm loans away
  from the Reserve Banks;
- compare two rates bank by bank with a paired difference, and find a
  season in weekly data with a seasonal index.

## The model

### Two needs, two sections

Chapter 9's *Economics* box separates the two reasons a farm borrows.
*Working capital* pays for what a season uses up and is repaid when the
crop is sold. *Fixed capital*, with the land, is bought or improved once
and paid for over years. The Act of 1913 gave each its own section and
its own lender.[^m9a]

| Need | Section | Lender | Longest term | Other limits |
| --- | --- | --- | --- | --- |
| Working capital: seed, feed and wages, repaid from the crop | § 13 | A Reserve Bank, rediscounting a member bank's paper | 90 days; {{m9.ag_months}} months for agricultural and live-stock paper | Farm paper of up to 90 days was rediscounted like other commercial paper; the Board limited farm paper of more than three but less than six months to 25 per cent of each Reserve Bank's paid-in capital (Regulation No. 5, November 1914) |
| Land and improvements | § 24 | A national bank outside the central reserve cities, lending its own money | {{m9.land_years}} years | No more than half the land's actual value; a limit on the bank's total of such loans |

### A crop note

In the spring a farmer signs a note promising to pay {{m9.crop_note}} in
six months, when the crop is sold. The bank *discounts* the note: it
takes the interest off the face in advance, so the farmer receives less
than {{m9.crop_note}} today and repays the full face later. Suppose the
farmer's bank discounts the note at 6 per cent a year, a made-up rate.
The interest for six months is {{m9.note_discount6}}, and the farmer
receives {{m9.note_proceeds6}} today.

Two loans, two rates. The farmer borrows from a member bank, at
whatever rate that bank charges. The member bank may then rediscount
the note at its Reserve Bank, at the Reserve Bank's rate: for farm
paper on 1 January 1915, 6 per cent at every Reserve Bank. A farmer did
not borrow from a Reserve Bank.

The six-month rule mattered to the farmer's bank. A note's term was
counted on the day the Reserve Bank discounted it, so ordinary paper
with six months to run had to wait in the bank's own portfolio until
only ninety days were left. Farm paper could go to the Reserve Bank at
once, within the Board's limit.

### A loan on the land

The same farmer's land is worth {{m9.farm_value}}. Under section 24 a
national bank could lend at most {{m9.land_loan_max}} on it, for up to
{{m9.land_years}} years. The House bill had allowed
{{m9.house_land_months}} months; the term in the law was
{{m9.land_term_ratio}} times as long (Chapter 9).

### A maturity mismatch

A country bank's deposits can be withdrawn on demand. Its five-year
farm loans cannot be called before they are due, and a farm cannot be
sold in a week. Lending short money long earns more in a quiet year and
can sink a bank in a run, which is why the Act let the Reserve Banks
take only short paper. A bank's long farm loans were its own to carry.
The design kept the Reserve Banks' assets quick to turn into cash, and
capped long farm credit by each member bank's own size.

::: further
**Going further: what a discount really costs.** A note of face *F*
discounted at rate *d* a year for *t* years pays out *F*(1 − *dt*) today
and is repaid *F*. The interest, *Fdt*, is paid on less money than the
face, so the rate on the money actually received is

$$\frac{d}{1 - dt}.$$

At 6 per cent for six months that is {{m9.true_rate6}} per cent a year;
for three months, {{m9.true_rate3}}. The longer the note, the more a
discount rate understates the cost of borrowing.
:::

## On the records

1. **Room for longer farm paper.** Regulation No. 5 let each Reserve
   Bank rediscount farm and live-stock paper of more than three but less
   than six months up to 25 per cent of its paid-in capital; the
   regulation did not limit shorter farm paper.[^m9b] At the end of 1914 the limit came to
   {{m9.reg5_total}} for all twelve banks together,
   {{m9.reg5_of_resources_pct}} per cent of their total resources, and
   {{m9.reg5_minneapolis}} at Minneapolis. The House committee had
   guessed that loans on farm land by national banks under its own
   section "might run as high as $150,000,000."[^m9c] How many times the
   Reserve Banks' room for the longer farm paper was that guess? What
   does the comparison say about where the Act put long farm credit?
2. **Two lists of rates.** The Board printed separate tables for paper
   of over 60 to 90 days and for live-stock and agricultural paper of
   over 90 days.[^m9d] On 16 November 1914 each bank charged the same
   for both. By 1 January 1915, at how many banks did farm paper cost
   more, and by how much?
3. **What the committee wanted.** The committee said section 26 was not
   meant to supply farmers with working capital, then described its
   borrowers as farmers who need working capital. Which kind of capital
   does a loan on land, repaid from the crop, actually supply?
4. **Who could lend.** The House bill let only banks outside the reserve
   and central reserve cities lend on farm land; the Senate dropped
   "reserve city or," leaving out only the central reserve cities.[^m9e]
   Which banks gained the power, and why might a farm district care?

## Work the numbers

**Files.** In `data/`: `m09_farm_paper_1914.csv` and
`m09_seasonal_credit.csv`, with Module 8's `m08_discount_rates_1914.csv`
and `m08_reserve_banks.csv`. Programs: `code/python/farm_credit.py` and
`code/r/farm_credit.R`.

**The idea: compare within pairs, and find the season.** Two methods,
one for each kind of record.

*Paired differences.* The twelve Reserve Banks charged different rates
because their districts differed. To ask whether farm paper cost more
than other paper, compare each bank's farm rate with that same bank's
own 90-day rate. The difference takes out whatever made one district
dearer than another. On 16 November 1914 the average difference was
{{m9.spread_nov16_mean}} points. On 1 January 1915 it was
{{m9.spread_jan1_mean}}, and {{m9.spread_jan1_positive}} of the twelve
banks charged more for farm paper, by up to {{m9.spread_jan1_max}} point.
The ninety-day rates had fallen to {{m9.r90_jan1_rates}} different
levels; farm paper cost the same everywhere.

*A seasonal index.* The Federal Reserve still lends to banks with
seasonal needs (see Then and now). Its weekly balance sheet gives the
amount outstanding every Wednesday: {{m9.sc_weeks}} weeks from
{{m9.sc_first}} to {{m9.sc_last}}.[^m9f] To find the season, average the
weeks of each month in each year, average each calendar month over the
years, and divide by the average month. An index of 100 is an ordinary
month. The monthly averages, in millions of dollars, and the index they
give:

| Month | 2024 | 2025 | 2026 | Seasonal index |
| --- | ---: | ---: | ---: | ---: |
| January | {{m9.mm_2024_jan}} | {{m9.mm_2025_jan}} | {{m9.mm_2026_jan}} | {{m9.sc_index_jan}} |
| February | {{m9.mm_2024_feb}} | {{m9.mm_2025_feb}} | {{m9.mm_2026_feb}} | {{m9.sc_index_feb}} |
| March | {{m9.mm_2024_mar}} | {{m9.mm_2025_mar}} | {{m9.mm_2026_mar}} | {{m9.sc_index_mar}} |
| April | {{m9.mm_2024_apr}} | {{m9.mm_2025_apr}} | {{m9.mm_2026_apr}} | {{m9.sc_index_apr}} |
| May | {{m9.mm_2024_may}} | {{m9.mm_2025_may}} | {{m9.mm_2026_may}} | {{m9.sc_index_may}} |
| June | {{m9.mm_2024_jun}} | {{m9.mm_2025_jun}} | {{m9.mm_2026_jun}} | {{m9.sc_index_jun}} |
| July | {{m9.mm_2024_jul}} | {{m9.mm_2025_jul}} | {{m9.mm_2026_jul}} | {{m9.sc_index_jul}} |
| August | {{m9.mm_2024_aug}} | {{m9.mm_2025_aug}} | {{m9.mm_2026_aug}} | {{m9.sc_index_aug}} |
| September | {{m9.mm_2024_sep}} | {{m9.mm_2025_sep}} | {{m9.mm_2026_sep}} | {{m9.sc_index_sep}} |
| October | {{m9.mm_2024_oct}} | {{m9.mm_2025_oct}} | {{m9.mm_2026_oct}} | {{m9.sc_index_oct}} |
| November | {{m9.mm_2024_nov}} | {{m9.mm_2025_nov}} | {{m9.mm_2026_nov}} | {{m9.sc_index_nov}} |
| December | {{m9.mm_2024_dec}} | {{m9.mm_2025_dec}} | {{m9.mm_2026_dec}} | {{m9.sc_index_dec}} |

December 2026 is the average of three weeks, to 16 December, not of a
whole month. The level also fell over the three years, so the index
describes the average shape of the season in these years, not a fixed
one; the same index for January to November alone is a fair check.

The repository's file is a frozen copy of the series as it stood when it
was read; the live series can be revised, so a later download may differ
slightly.

Borrowing is lowest in {{m9.sc_low_month}}, with an index of
{{m9.sc_low_index}}, and highest in {{m9.sc_peak_month}}, at
{{m9.sc_peak_index}}: it builds through the growing season and is paid
down after the harvest.

**The code.** Python, the seasonal index:

```python
def seasonal_index():
    by_month = {}
    for (_year, month), mean in monthly_means().items():
        by_month.setdefault(month, []).append(mean)
    month_avg = [statistics.fmean(by_month[m]) for m in range(1, 13)]
    overall = statistics.fmean(month_avg)
    return [100 * a / overall for a in month_avg]
```

R:

```r
ym <- aggregate(value, by = list(year = year, month = month), FUN = mean)
names(ym)[3] <- "mean"
month_avg <- sapply(1:12, function(m) mean(ym$mean[ym$month == m]))
index <- 100 * month_avg / mean(month_avg)
```

**Check it.** By construction the twelve index numbers average exactly
100; a test checks that they do. The last week in the file,
{{m9.sc_dec16}} million dollars on 16 December 2026, is the figure the
Board's own table printed for that Wednesday.

**Try it.** Find the peak month for each year separately. Does it move?
(Answer: {{m9.sc_peak_month_2024}} in 2024, {{m9.sc_peak_month_2025}} in
2025 and {{m9.sc_peak_month_2026}} in 2026. The peaks themselves shrank,
from {{m9.sc_max_2024}} million dollars (week of
{{m9.sc_max_2024_date}}) to {{m9.sc_max_2025}} (week of
{{m9.sc_max_2025_date}}) and then {{m9.sc_max_2026}} (week of
{{m9.sc_max_2026_date}}): a season can hold steady while its size
changes. The weekly figures are in the data file; the monthly averages
in the table above cannot show a single week's peak.)

## Then and now

The Reserve Banks still lend for seasons. Their seasonal credit program
is for smaller depository institutions, with deposits under $500
million, that can show a recurring pattern of swings in deposits and
loans within the year from seasonal business: construction, colleges,
farming, resorts and municipal finance are the examples given. An
eligible institution can borrow for up to {{m9.seasonal_months_2026}}
months. The rate floats with the market: the average of the federal
funds rate and the rate on three-month certificates of deposit, rounded
to the nearest five hundredths of a point and reset every two weeks.[^m9g]
On 19 December 2026 it was {{m9.seasonal_rate_2026}} per cent, just
below the primary credit rate of {{m9.primary_rate_2026}}.[^m9h]

1. Farm paper in 1913 could run {{m9.ag_months}} months; seasonal credit
   today can run {{m9.seasonal_months_2026}}. Which is the larger change
   since 1913: the term, or who may borrow?
2. Seasonal credit peaks in {{m9.sc_peak_month}}. Kemmerer's autumn
   squeeze ran from about the first week of August to about the first of
   October (Module 2). Is it the same season? What has changed about who
   meets it?
3. The seasonal rate floats a little below the primary credit rate.
   Bagehot's rule for a panic (Module 1) asked for a high rate. Why might
   a lender charge a market rate for a season but a high rate in a
   crisis?

## How each school reads it

- **Public backstop.** A lender that meets the season spares sound
  country banks a squeeze every autumn. *Prediction:* after 1914 the
  autumn rise in interest rates shrank most in the farm districts.
- **Free banking and private order.** Correspondents and branch networks
  can carry funds to the farm belt, as the reserve pyramid once did
  (Module 2). *Prediction:* where branch banking was allowed, farm banks
  used the Reserve Banks' farm paper window less.
- **Monetarist.** Seasonal lending that is repaid within the year adds
  money for a season; whether it matters for prices depends on whether
  spending and prices move with it within the year, and on whether it
  changes the growth of money from year to year. *Prediction:* the
  seasonal rise in Reserve Bank credit met the seasonal demand for money
  without a lasting change in the growth of nominal spending or in
  inflation.
- **Keynesian.** Credit for planting keeps farm output and work going
  when money is tight. *Prediction:* in years of tight credit, farm
  output fell less where seasonal credit could be had.
- **Austrian.** Long credit on land, made cheap relative to what saving
  would supply, can feed a boom in land prices that later breaks; rising
  land values can also draw more lending, so the order of events
  matters. *Prediction:* where farm-land credit was easiest relative to
  saving, its growth came before the rise in land values, and land
  values later fell hardest there.
- **Public choice.** The hypothesis is that senators from farm states
  traded their support for the bill for longer terms on farm loans.
  *Prediction:* the Senate's changes to the farm sections favored states
  with many farms and few people, and their senators' votes on the bill
  followed the changes (the book's "farm vote" reading).
- **Modern Monetary Theory.** Credit that finances real production while
  workers and land would otherwise sit idle need not raise prices in
  general, though prices of inputs that run short at harvest, such as
  railway cars or hired labor, can still rise, and the rise can spread
  through costs and spending. *Prediction:* during the seasonal peak in
  Reserve Bank credit, price pressure began in inputs in short supply,
  and spread to prices in general only where demand pressed on capacity
  more widely.

**Exercise.** The book's box gives two readings of the farm sections,
"the banker's rule" and "the farm vote." Name one record of 1915 that
each reading predicts differently, and say what each predicts it would
show.

## Answers and further reading

**"On the records".** (1) About {{m9.guess_over_reg5}} times. The Act
put long farm credit, on land, with the member banks and their own
money. At the Reserve Banks, farm paper of up to 90 days could be
rediscounted like other commercial paper; only the longer farm paper,
of more than three but less than six months, was held to the 25 per
cent limit, a small window
beside the committee's guess for land loans. The comparison is of
scale, not of like with like: land loans and crop paper of a few months are
different credit. (2) At
{{m9.spread_jan1_positive}} banks: by one point at
{{m9.spread_jan1_one_banks}}, and by half a point at
{{m9.spread_jan1_half_banks}}. Every bank charged 6 per cent for farm paper; the difference came
from cuts in the 90-day rate. (3) Working capital in its use, since it
is repaid from the crop; fixed capital in its security, since it rests
on the land. The committee's paragraph describes both. (4) The national
banks of the reserve cities. They were larger than country banks and
held many country banks' balances (Module 2), so the change added
lenders with more capital, and more room under the section's limits, to
the farm districts' choices.

**Chapter 9's review questions.**

1. Find every printed version of the bill from the summer of 1913 (the
   bill as introduced, any committee print, and the bill printed with the
   report) and note the term each gives. Lindbergh's views were printed
   in the same report, but he may have been reading an earlier draft; the
   book found nine months in none of the versions it read.
2. It said the section followed the advice of practical bankers: in many
   parts of the country the main business of national banks was lending
   to farmers, on loans repaid from the crop but secured by the only
   security a farmer had, a lien on his land and its products. The
   paragraph's end does not quite agree: it describes the borrowers as
   farmers who need working capital.
3. Twelve months in the House bill; struck out and replaced by five
   years in the Senate; five years in the conference report and in the
   law. It changed in the Senate.
4. A cotton loan fund, pledged by banks in New York, in other states
   outside the cotton belt and in the cotton states, approved by the
   Board on 24 October 1914. The Reserve Banks did not open until 16
   November.
5. *(normative)* No single answer. A good answer names what it would
   want to know first, for example how much farm paper the Reserve Banks
   held, how often farm notes were renewed, and whether losses on them
   were higher, and marks which parts of its answer rest on values, such
   as how much a central bank should do for one industry.

**Open assignments (no answer printed).**

- The Board's *Second Annual Report* (1915) reports the Reserve Banks'
  holdings of discounted paper. How much was agricultural and live-stock
  paper in each district, and how close did any bank come to its limit
  under Regulation No. 5?
- The seasonal credit series begins in 2002. Using the whole series,
  build the seasonal index again. In which years did the peak fall
  outside September, and what else happened in those years?

**Further reading.** The book's Chapter 9. House Report No. 69 (1913),
pp. 15, 72–73, 128 and 147. House Report No. 163 (1913), p. 86. Federal
Reserve Board, *First Annual Report* (1914), Regulation No. 5 (pp.
61–62) and Exhibit M. The discount window's page on the seasonal credit
program.

[^m9a]: *Federal Reserve Act* (23 December 1913), § 13, 38 Stat.
  263–264, and § 24, 38 Stat. 273,
  <https://www.govinfo.gov/content/pkg/STATUTE-38/pdf/STATUTE-38-Pg251-2.pdf>;
  Regulation No. 5, in Federal Reserve Board, *First Annual Report*
  (1914), printed pp. 61–62,
  <https://fraser.stlouisfed.org/files/docs/publications/arfr/1910s/arfr_1914.pdf>.
  The book's Chapter 9.
[^m9b]: *First Annual Report*, pp. 61–62; the paid-in capital of each
  Reserve Bank on 31 December 1914 is in Exhibit K, printed p. 197.
[^m9c]: House Report No. 69 (1913), printed p. 73,
  <https://fraser.stlouisfed.org/title/changes-banking-currency-system-united-states-394>.
[^m9d]: *First Annual Report*, Exhibit M, tables No. 3 and No. 4,
  printed p. 203.
[^m9e]: House Report No. 69, the bill, § 26, printed p. 128; *Report of
  the Committee of Conference*, House Report No. 163 (22 December 1913),
  printed p. 86,
  <https://fraser.stlouisfed.org/title/report-committee-conference-two-houses-congress-bill-hr-7837-427>.
[^m9f]: Board of Governors, H.4.1, seasonal credit, Wednesday level, as
  published in FRED, series WLCFLSECL, read 19 December 2026,
  <https://fred.stlouisfed.org/series/WLCFLSECL>; the last figure
  matches table 1 of the H.4.1 release of 17 December 2026,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>.
[^m9g]: Federal Reserve Discount Window, "Seasonal Credit Program," page
  last updated 1 December 2025, read 19 December 2026,
  <https://www.frbdiscountwindow.org/pages/general-information/seasonal-credit-program>.
[^m9h]: Federal Reserve Discount Window, home page, current interest
  rates, read 19 December 2026, <https://www.frbdiscountwindow.org/>.
