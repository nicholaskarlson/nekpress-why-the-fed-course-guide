# Module 12. A Central Bank's Balance Sheet

*With the book's Chapter 12, "The Doors Open".*

## Learning goals

After this module a reader should be able to:

- read a central bank's balance sheet, and show how a deposit of gold, a
  discount, a note issue and a purchase of bonds each change it;
- work out what the reserve cut of 16 November 1914 freed for a bank, and
  say why the textbook multiplier gives a ceiling, not a forecast;
- use an accounting identity to check a printed table, and find the week
  that does not balance;
- design a fair test of a policy with a comparison group, and say what
  the test assumes.

## The model

### Four entries

Chapter 12's *Economics* box sets out the twelve Reserve Banks' combined
balance sheet for 31 December 1914, and shows that a discount adds to
both sides at once. Four kinds of entry, each for a made-up $10,000,
cover most of what a Reserve Bank did:

| What happens | Assets | Liabilities |
| --- | --- | --- |
| A member bank pays in $10,000 of gold | Cash +$10,000 | Reserve deposits +$10,000 |
| The Reserve Bank discounts $10,000 of a member's notes | Bills discounted +$10,000 | Reserve deposits +$10,000 |
| The member takes $10,000 of its deposit in Federal reserve notes | No change | Reserve deposits −$10,000; notes +$10,000 |
| The Reserve Bank buys a $10,000 bond from a member | Investments +$10,000 | Reserve deposits +$10,000 |

The first entry moves cash that already existed from a member's vault to
the Reserve Bank: the member's reserves change form, from gold in its
vault to a deposit at the Reserve Bank, but its total reserves stay the
same. The third changes the form of what the Reserve Bank owes, not how
much. The second and fourth add to member banks' total reserves, counting
vault cash and Reserve Bank deposits together, and they differ in one
way: a discount waits for a
member to ask, while a purchase is made on the Reserve Bank's own
judgment. Module 13 takes up that difference.

### What the reserve cut freed

On opening day the law cut the reserves member banks had to hold against
demand deposits.[^m12a] For a made-up bank with {{m12.deposits}} of
demand deposits:

| Class of bank | Before, per cent | After, per cent | Reserve freed |
| --- | ---: | ---: | ---: |
| Central reserve city | 25 | 18 | {{m12.freed_central_reserve}} |
| Reserve city | 25 | 15 | {{m12.freed_reserve_city}} |
| Country | 15 | 12 | {{m12.freed_country}} |

A. L. Mills of Portland's First National Bank expected no change in his
bank's lending: "I don't think there is a bank in Portland or in the
Northwest that is going to relax any of its rules governing
loans."[^m12b] The Federal Reserve Board conceded that the amount freed
across the country "has not been accurately estimated and probably can
not be."[^m12c]

::: further
**Going further: the multiplier is a ceiling.** Suppose every bank lends
out every dollar it is not required to hold, every loan comes back to
some bank as a deposit, and the public holds no more cash. Then a dollar
of reserves can support 1/*r* dollars of deposits, where *r* is the
required ratio: {{m12.mult_old_reserve_city}} at 25 per cent and
{{m12.mult_new_reserve_city}} at 15 per cent. On those assumptions the
{{m12.freed_reserve_city}} freed at a reserve city bank could support at
most {{m12.max_new_deposits}} of new deposits across the banking system.
Step by step at 15 per cent: the bank lends the
{{m12.freed_reserve_city}}; the borrower pays it out, and it comes back
to some bank as a new deposit; that bank keeps 15 per cent and lends 85
per cent; and so on. The new deposits add up to
{{m12.freed_reserve_city}} ÷ 0.15. That is a ceiling for the whole
banking system, not a forecast for one bank. Each assumption can fail:
a bank may keep the freed reserve, as Mills said his would, and a
borrower may take cash. The textbook multiplier
measures how far deposits *could* grow, not how far they will.
:::

### A fair test

Chapter 12 proposes a test of the Board's claim that the cut eased the
banks: set the lending of national banks, which got the cut, beside that
of state banks in the same towns, which did not, before and after 16
November. The gold fund, the cotton fund and the revival of exports
touched both groups; the cut touched only one. Comparing the two
*changes* takes out what they share.

Take made-up figures. Suppose national banks' loans in a group of towns
rose from $50.0 million to $53.0 million over the weeks around the
opening, {{m12.did_national}} per cent, while state banks' loans in the
same towns rose from $20.0 million to $20.8 million, {{m12.did_state}}
per cent. The state banks' change stands in for what would have
happened to the national banks without the cut, and the difference,
{{m12.did_national}} − {{m12.did_state}} = {{m12.did}} percentage
points, is the estimate of the cut's effect. Statisticians
call this a *difference in differences*.

The test rests on one assumption: without the cut, the two groups'
lending would have grown at the same percentage rate (a *parallel
trend*, here in percentage growth). Weekly figures from before 16 November
can check whether they did. The test is also weakened if the comparison
group gets part of the treatment, and in Portland it could: state and
private banks could share in the new system through the national
banks (On the records, question 4).

## On the records

1. **Two predictions.** Mills said: "We will have no more money and no
   more resources after the new system gets to working than we have had
   before. But we will have more confidence." The Board said that the new
   system had eased the member banks, so that "there was consequently
   little occasion to resort to the Federal reserve banks for
   accommodation."[^m12d] On which line of a member bank's balance sheet
   would each prediction show itself, and over what weeks?
2. **How elastic?** On 31 December the Reserve Banks had
   ${{m12.notes_dec31}} million of Federal reserve notes in circulation.
   The Treasury had issued about $380,000,000 of emergency currency in
   1914; by the time of the report some $280,000,000 had been withdrawn,
   leaving less than $100,000,000 in circulation.[^m12e] Which two of
   these amounts can fairly be compared, and what does the comparison
   say about where the country's elastic currency came from in 1914?
3. **The Board's account.** The Board credited the fall in interest rates
   to "the added strength brought to our banking organization through the
   establishment of the new system."[^m12f] Name four other things the
   same report records as changing in the same weeks.
4. **Who was treated?** By the date of the report, 9 state banks and 4
   trust companies had joined the system.[^m12g] The *Oregonian* reported
   that Portland's state and private banks "can participate in its
   benefits by operating through the National banks."[^m12h] What does
   that do to the fair test above?

## Work the numbers

**Files.** In `data/`: `m12_exhibit_k_weekly.csv` (the twelve banks'
combined balance sheet for each week from 20 November to 31 December
1914), `m12_dec4_reserve_deposits.csv` (each bank's reserve deposits on 4
December), `m12_1914_other.csv` (the reserve ratios and other figures
from the Board's report) and `m12_h41_2026.csv` (the combined balance
sheet of 16 December 2026). Programs: `code/python/balance_sheet.py`
and `code/r/balance_sheet.R`.

**The idea: an identity is a free check.** A balance sheet must balance:
the resources add to their printed total, the liabilities add to theirs,
and the two totals are equal. Those are identities, true by
construction, so they cost nothing to check and catch errors that a
reader would never see. The Board printed the combined sheet for seven
weeks:[^m12i]

| Week to | Cash | Bills discounted | Reserve deposits | Notes | Total | Balances? |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 20 Nov. | {{m12.w1_cash}} | {{m12.w1_bills}} | {{m12.w1_deposits}} | {{m12.w1_notes}} | {{m12.w1_total}} | {{m12.w1_ok}} |
| 27 Nov. | {{m12.w2_cash}} | {{m12.w2_bills}} | {{m12.w2_deposits}} | {{m12.w2_notes}} | {{m12.w2_total}} | {{m12.w2_ok}} |
| 4 Dec. | {{m12.w3_cash}} | {{m12.w3_bills}} | {{m12.w3_deposits}} | {{m12.w3_notes}} | {{m12.w3_total}} | {{m12.w3_ok}} |
| 11 Dec. | {{m12.w4_cash}} | {{m12.w4_bills}} | {{m12.w4_deposits}} | {{m12.w4_notes}} | {{m12.w4_total}} | {{m12.w4_ok}} |
| 18 Dec. | {{m12.w5_cash}} | {{m12.w5_bills}} | {{m12.w5_deposits}} | {{m12.w5_notes}} | {{m12.w5_total}} | {{m12.w5_ok}} |
| 24 Dec. | {{m12.w6_cash}} | {{m12.w6_bills}} | {{m12.w6_deposits}} | {{m12.w6_notes}} | {{m12.w6_total}} | {{m12.w6_ok}} |
| 31 Dec. | {{m12.w7_cash}} | {{m12.w7_bills}} | {{m12.w7_deposits}} | {{m12.w7_notes}} | {{m12.w7_total}} | {{m12.w7_ok}} |

Millions of dollars; the Board printed thousands. Capital and other
resources are in the data file. The last column checks every line of
each week's sheet in the data file, not only the columns shown here.

Of the {{m12.weeks}} weeks, {{m12.weeks_balanced}} balance. On 4
December the printed system total of reserve deposits is
{{m12.dec4_printed}} thousand dollars, but the twelve banks' own figures
for that week, printed in the same exhibit, add to {{m12.dec4_column}}
(thousands of dollars):

| Reserve Bank | Reserve deposits | Reserve Bank | Reserve deposits |
| --- | ---: | --- | ---: |
| Boston | {{m12.dec4_boston}} | Chicago | {{m12.dec4_chicago}} |
| New York | {{m12.dec4_new_york}} | St. Louis | {{m12.dec4_st_louis}} |
| Philadelphia | {{m12.dec4_philadelphia}} | Minneapolis | {{m12.dec4_minneapolis}} |
| Cleveland | {{m12.dec4_cleveland}} | Kansas City | {{m12.dec4_kansas_city}} |
| Richmond | {{m12.dec4_richmond}} | Dallas | {{m12.dec4_dallas}} |
| Atlanta | {{m12.dec4_atlanta}} | San Francisco | {{m12.dec4_san_francisco}} |
| **Sum of the twelve** | **{{m12.dec4_column}}** | **Printed system total** | **{{m12.dec4_printed}}** |

The printed total is {{m12.dec4_gap}} thousand dollars, that is
${{m12.dec4_gap_m}} million, too high. With the twelve banks' sum in its place, the
week balances (match: {{m12.dec4_fixed_balances}}). The total of
liabilities was printed correctly; one figure above it was not.

The sheet's shape changed little in six weeks. Cash was
{{m12.cash_share_nov20}} per cent of the total on 20 November and
{{m12.cash_share_dec31}} per cent on 31 December; bills discounted were
{{m12.bills_share_nov20}} and then {{m12.bills_share_dec31}} per cent.
Discounts grew {{m12.bills_growth}} times over the six weeks, from
${{m12.bills_nov20_k}} thousand to ${{m12.bills_dec31_k}} thousand (the
ratio uses these exact figures, not the rounded millions in the table),
but not
steadily: they rose, fell back in the third week of December, and rose
again at the year's end.

**The code.** Python:

```python
def balances(row):
    res = sum(n(row, k) for k in RESOURCES)
    liab = sum(n(row, k) for k in LIABILITIES)
    return res == n(row, "total_resources") == liab == n(row, "total_liabilities")
```

R:

```r
balances <- function(i) {
  res <- sum(sapply(RESOURCES, function(k) num(i, k)))
  liab <- sum(sapply(LIABILITIES, function(k) num(i, k)))
  res == num(i, "total_resources") && res == liab && liab == num(i, "total_liabilities")
}
```

**Check it.** Gold plus legal-tender notes equals total cash in every
week (match: {{m12.cash_parts_ok}}). The sheet of 31 December agrees with
the figures Module 8 read from the same exhibit, to the thousand; a test
checks it. Investments are printed for 31 December only; in every other
week the sheet balances with none, so there were none.

**Try it.** For 31 December, what share of the liabilities were member
banks' reserve deposits, Federal reserve notes and capital? (Answer:
{{m12.deposits_share_dec31}}, {{m12.notes_share_dec31}} and
{{m12.capital_share_dec31}} per cent. Almost the whole sheet was the
member banks' reserves: Mills's "reserve banks", in figures.)

## Then and now

On Wednesday, 16 December 2026, the twelve Reserve Banks together held
total assets of ${{m12.assets_2026_t}} trillion. Securities held
outright, Treasury securities, agency debt and mortgage-backed
securities, were {{m12.securities_share_2026}} per cent of them; loans
to depository institutions and others were {{m12.loans_share_2026}} per
cent; the gold certificate account was {{m12.gold_share_2026}} per cent.
On the other side, Federal Reserve notes were {{m12.notes_share_2026}}
per cent of the total, the deposits of depository institutions, their
reserves, {{m12.reserves_share_2026}} per cent, the Treasury's own
account {{m12.tga_share_2026}} per cent, and capital
{{m12.capital_share_2026}} per cent.[^m12j] Liabilities and capital
differ from total assets by ${{m12.h41_rounding}} million, which the
release explains as rounding. From 10 December 2026 the Board paid
interest of 4.15 per cent on reserve balances.[^m12k]

The two sheets also show two settings for a central bank. In 1914 member
banks had to hold reserves set by law, the Reserve Banks' sheet was
small, and they added to reserves by discounting and by buying
securities, as in the four entries above. The AP Macroeconomics course
framework teaches a model of *limited* reserves, in which the central
bank moves short-term rates by changing the quantity of reserves, and
one of *ample* reserves, in which it moves them with the rates it
sets.[^m12l] Whether the system of 1914 worked like the first model is
a question for the records of its own time; here the model is an
analogy. Today's system is the second. Reserve requirements have been
zero since March 2020 (Module 11). Separately, the Federal Reserve
operates with ample reserves: banks hold so many that routine changes in
their supply do not materially change the federal funds rate.[^m12m] It
steers that rate mainly through the rates it sets, above all the
interest on reserve balances, and also uses open market operations when
needed to keep reserves ample (Module 13).

1. In 1914, cash was {{m12.cash_share_dec31}} per cent of the sheet; in
   2026, securities were {{m12.securities_share_2026}} per cent. Which of
   the box's two readings, "a reserve that waits" or "a regulator that
   acts," does each sheet fit?
2. Loans to banks were {{m12.bills_share_dec31}} per cent of the sheet
   then and {{m12.loans_share_2026}} per cent now. Does a small loan line
   mean that banks rely less on the central bank? What else could explain
   it?
3. The Treasury's account is a large line today. Which of the four jobs
   of Module 4 does holding the government's account belong to, if any?

## How each school reads it

- **Public backstop.** A central bank's sheet should be able to grow fast
  when banks need cash. *Prediction:* in the next strain after 1914,
  bills discounted rose within weeks, as the emergency currency of 1914
  had.
- **Free banking and private order.** The emergency of 1914 was met by
  private and Treasury tools before the Reserve Banks opened, and the new
  banks' first sheet shows little use. A fair test sets strains of like
  size side by side, not a calm year against a panic, and compares what
  each arrangement offered: who could get help, against what collateral,
  with what restrictions on paying out cash, and with what losses.
  *Prediction:* in a later strain of comparable size, such as 1920,
  banks with strong private arrangements, clearing-house lending and
  branches where the law allowed them, did about as well as member
  banks of like condition with access to the discount window, once
  allowance is made for which banks joined the System and for the legal
  limits both groups faced.
- **Monetarist.** What matters is what the sheet does to the quantity of
  money, relative to the demand for it: the reserves and notes it
  supplies, and the bank deposits built on them. *Prediction:* sustained
  changes in money relative to the demand for it, traced through the
  Reserve Banks' reserve deposits and notes, explain later changes in
  spending and prices better than rival shocks do.
- **Keynesian.** A central bank that only waits to be asked may not keep
  spending up in a slump; what counts is the whole response, not one
  tool. *Prediction:* in downturns after 1914, spending held up better
  when the Reserve Banks acted on their own, by buying securities or
  easing terms, than when they only waited for discounts.
- **Austrian.** A sheet that can grow at the central bank's own wish
  invites credit beyond savings. *Prediction:* the years when the
  Reserve Banks' investments grew fastest were followed by the sharpest
  contractions.
- **Public choice.** Once the sheet can grow on its managers' judgment,
  its size reflects their incentives. *Prediction:* the sheet grew
  fastest when the Treasury needed to borrow.
- **Modern Monetary Theory.** The sheet's large lines today are claims
  between the government's own bodies: securities the Treasury issued,
  and the Treasury's account. *Prediction:* the Treasury's account and
  the banks' reserves move against each other, week by week, as the
  government taxes and spends.

**Exercise.** The box's two readings predict different paths for 1915.
Name the record, from the Board's *Second Annual Report*, that would show
which held, and say what each reading predicts it would show.

## Answers and further reading

**"On the records".** (1) Mills's prediction would show in member banks'
loans, which should not rise faster than before; the Board's in the
member banks' borrowing from the Reserve Banks, which should stay small,
and in their reserves above the new minimum. Both need weekly figures
from before and after 16 November. (2) Stock with stock on one date
would be fair, and these figures do not quite give it: the
${{m12.notes_dec31}} million of notes is for 31 December, the less than
$100 million of emergency currency still out is for the date of the
report, early in 1915. A statement of money in circulation for a single
date would settle the ratio. The $380,000,000 is what was issued over
the year, a flow, and cannot fairly be set against notes out on one
day. What the figures do settle is the timing: the emergency currency
was issued after war began in Europe that summer, months before the
Reserve Banks opened on 16 November. The elastic currency of the 1914
crisis came from the old system's tool, the Treasury's emergency
currency under the Act of 1908. (3) The gold fund, whose work was done before
the opening, when the premium on exchange had gone; the cotton loan
fund, sanctioned on 24 October; the revival of export trade, with which
the opening was timed to coincide; the reserve cut on the opening day;
and the retirement of emergency currency and clearing-house
certificates. (4) It blurs the comparison: if state banks shared in the
new system through their national correspondents, part of the treatment
reached the comparison group, and a difference in differences would
understate the effect.

**Chapter 12's review questions.**

1. He expected more confidence, a form of financial Christian Science in
   his words, and expected no more money or resources and no easing of
   banks' rules for loans.
2. Bills discounted rise by $10,000 on the assets side; on the other side,
   the member's reserve deposit rises by $10,000, or Federal reserve notes
   by $10,000 if the member takes notes. Both sides grow by the same sum;
   nothing is taken from anyone else.
3. Any three of: the gold fund, which had closed the premium on foreign
   exchange before the opening; the cotton loan fund, sanctioned on 24
   October; the revival of exports; and the cut in reserve requirements
   on the opening day.
4. Compare the loans of national banks, which got the cut, with those of
   state banks in the same towns, which did not, before and after 16
   November. A fair comparison needs weekly figures for both groups,
   banks of like size and business, evidence that the two moved alike
   before the cut, and a check that the state banks did not share in the
   cut through their national correspondents.
5. *(normative)* No single answer. A good answer says what can go wrong
   with each choice, for example a lender that waits may come too late,
   and one that acts may act wrongly or for the wrong reasons, and marks
   which parts evidence could test (whether early action shortened past
   crises) and which rest on values (how much judgment to entrust to
   officials).

**Open assignments (no answer printed).**

- Extend the weekly table through 1915 from the Board's *Second Annual
  Report*. Did bills discounted rise and fall with the seasons of trade,
  as the first reading predicts, and did investments grow, as the second
  predicts?
- For one state, find the Comptroller's figures for national banks' loans
  and the state banking department's figures for state banks' loans, at
  the nearest dates before and after 16 November 1914. Work the
  difference in differences, and say how far you trust it.

**Further reading.** The book's Chapter 12. Federal Reserve Board,
*First Annual Report* (1914), pp. 5–23 and Exhibit K. The Board's weekly
H.4.1 release, table 5. Any principles textbook's chapter on the money
supply, for the multiplier and its assumptions.

[^m12a]: Federal Reserve Board, *First Annual Report* (1914), printed p.
  11,
  <https://fraser.stlouisfed.org/files/docs/publications/arfr/1910s/arfr_1914.pdf>.
  Each requirement also included 5 per cent of time deposits.
[^m12b]: *Morning Oregonian* (Portland), 17 November 1914, printed p. 15,
  "Portland Bankers Laud New System,"
  <https://oregonnews.uoregon.edu/lccn/sn83025138/1914-11-17/ed-1/seq-15/>.
[^m12c]: *First Annual Report*, printed p. 11.
[^m12d]: *Morning Oregonian*, 17 November 1914, p. 15; *First Annual
  Report*, printed p. 12.
[^m12e]: *First Annual Report*, printed pp. 15–16; Exhibit K, printed p.
  197, for the notes.
[^m12f]: Same report, printed p. 12.
[^m12g]: Same report, printed p. 20.
[^m12h]: *Morning Oregonian*, 17 November 1914, p. 15.
[^m12i]: *First Annual Report*, Exhibit K, "Resources and liabilities of
  each of the 12 Federal reserve banks and combined resources and
  liabilities of the Federal reserve system at the end of each week
  beginning Nov. 20 and ending Dec. 31, 1914," System total, printed
  pp. 196–197. The figures for 20 November are the Board's corrected
  figures.
[^m12j]: Board of Governors, H.4.1, release of 17 December 2026, table 5,
  "Consolidated Statement of Condition of All Federal Reserve Banks," for
  Wednesday, 16 December 2026, read 20 December 2026,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>.
[^m12k]: Board of Governors, "Implementation Note issued December 9,
  2026," read 20 December 2026,
  <https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm>.
[^m12l]: College Board, *AP Macroeconomics Course and Exam Description*,
  effective Fall 2026, Unit 4, Topic 4.6, printed pp. 82–83 (paraphrased),
  <https://apcentral.collegeboard.org/media/pdf/ap-macroeconomics-course-and-exam-description.pdf>.
[^m12m]: Jane Ihrig, Zeynep Senyuz and Gretchen C. Weinbach,
  "Implementing Monetary Policy in an 'Ample-Reserves' Regime: The
  Basics (Note 1 of 3)," FEDS Notes, Board of Governors, 1 July 2020,
  read 20 December 2026,
  <https://www.federalreserve.gov/econres/notes/feds-notes/implementing-monetary-policy-in-an-ample-reserves-regime-the-basics-note-1-of-3-20200701.html>;
  the implementation note of 9 December 2026 (note above) for the tools.
