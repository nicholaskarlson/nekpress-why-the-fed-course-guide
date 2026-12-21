# Module 2. Reserves and an Inelastic Currency

*With the book's Chapter 2, "The Money That Could Not Move".*

## Learning goals

After this module a reader should be able to:

- work out a bank's required reserve under the rules of 1907, and the part
  of it that had to be cash in its own vault;
- follow a reserve dollar up the reserve pyramid and count the cash that
  stood behind it;
- explain why a currency whose supply cannot grow turns a seasonal demand
  for cash into a higher interest rate;
- set the case for a central bank beside the case for changing the rules,
  and name a record that could decide between them.

## The model

### A required reserve

Chapter 2's *Economics* box returns to the made-up country bank. Under the
rules the Comptroller of the Currency set out in his report for 1907, a
country bank needed a reserve of 15 per cent of its deposits, two-fifths
of it in its own vault; the rest could sit with a correspondent bank in a
reserve city.[^m2a]

| | Amount |
| --- | ---: |
| Deposits | $100,000 |
| Required reserve (15 per cent) | {{m2.required}} |
| of which cash in its own vault (two-fifths) | {{m2.required_vault}} |
| Reserve held: vault cash $10,000, balance in the reserve city $15,000 | {{m2.held}} |
| More than the law required | {{m2.excess}} |

On paper the bank is safe, with {{m2.excess}} more than the law asked.

### Up the pyramid

Now follow the $15,000 balance. To the reserve city bank it is a deposit,
and that bank must hold a reserve of 25 per cent against it, half of which
it may keep on deposit with a bank in New York, Chicago or St. Louis. The
New York bank, in turn, must keep its whole reserve in its own
vault.[^m2b] At the legal minimums:

| Step | Amount |
| --- | ---: |
| The country bank's balance in the reserve city | $15,000 |
| Reserve the reserve city bank must hold against it (25 per cent) | {{m2.rc_reserve}} |
| of which cash in its own vault (half) | {{m2.rc_cash}} |
| of which on deposit in New York (half) | {{m2.ny_deposit}} |
| Cash the New York bank must hold against that deposit (25 per cent) | {{m2.ny_cash}} |
| Cash in the two city vaults behind the country bank's $15,000 | {{m2.behind_balance}} |

The country bank counts $25,000 of reserve. Its $15,000 in the reserve
city stays a claim it can make; it is not cash the country bank holds.
The cash that stands behind its reserve, in its own vault and in the two
vaults above it, comes to {{m2.cash_total}} at the legal minimums:
{{m2.cash_share_pct}} per cent.
Read it as claims and cash. The country bank holds a claim of $15,000 on
the reserve city bank. That bank holds {{m2.rc_cash}} in its vault and a
claim of {{m2.ny_deposit}} on the New York bank, which holds
{{m2.ny_cash}} in its vault. Each bank counts its claims as reserve, but
any given dollar of cash sits in one vault only. That is what the
book's box means when it says the same cash in one New York vault can
stand behind reserves counted by three banks. Each bank's reserve was
real money under the law. The last line of the table is not
what the country bank could draw: it could ask for its whole $15,000.
It is the cash that would be on hand in the two city vaults, at the
legal minimums, if every bank up the chain asked at once. What the
pyramid could not do was pay all of them in cash on the same day.

::: further
**Going further: cash per dollar of balance.** Write *r*~c~ for the
reserve city's required ratio, *h* for the share of it that may sit in a
central reserve city, and *r*~n~ for the central reserve city's ratio. A
dollar deposited with a reserve city bank is backed by

$$c = r_c\,(1-h) + r_c\,h\,r_n$$

dollars of cash at the legal minimums. With *r*~c~ = 0.25, *h* = 0.5 and
*r*~n~ = 0.25, that is {{m2.per_thousand}} for every $1,000. A country bank
that held exactly its legal minimum, two-fifths in its vault and the rest
with a correspondent, had 0.4 + 0.6*c* of its reserve in cash somewhere:
{{m2.legal_minimum_pct}} per cent. Try *h* = 1, as if reserve city banks
could keep all of their reserve in New York: *c* falls, and the pyramid
grows taller on the same cash.
:::

### A currency that could not stretch

The box's second idea is an *elastic currency*: one whose supply grows
when people want more cash and shrinks when they want less. In 1907 the
supply of cash could not follow the seasons. When the crops moved each
autumn, country banks called their balances home, and the demand for
cash rose against a supply that stayed put. When the demand for anything
rises and its supply cannot, its price rises, and the price of borrowed
money is the rate of interest. Kemmerer's nineteen years of figures show
that pattern: from about the first week of August, call rates rose and
reserves fell, until about the first of October.[^m2c]

Picture the market for cash as a supply curve that stands straight up,
because the quantity is fixed, and a demand curve that shifts to the
right each autumn. The quantity cannot change, so the whole adjustment
falls on the price. An elastic currency would make the supply curve lean
to the right, so that part of the autumn's extra demand is met by more
cash and less of it by a higher rate.

## On the records

The Comptroller's report for 1907 counts the reserves of the national
banks on 22 August 1907, two months before the run on the
Knickerbocker.[^m2d]

1. **Reserve ratios.** The national banks of New York, Chicago and St.
   Louis held $315,549,993 against liabilities of $1,205,487,206. The
   banks of the other reserve cities held $362,346,068 against
   $1,423,433,236. Work out each class's reserve as a percentage of its
   liabilities, and compare with the law's 25 per cent.
2. **Where it was.** Of the other reserve cities' $362,346,068,
   $165,736,796 was with correspondents in the central reserve cities,
   $6,305,035 in the fund that redeemed their notes, and $190,304,236
   in coin and legal-tender notes in their own vaults. What share was in
   someone else's vault?
3. **Country banks.** The law asked country banks to hold two-fifths of
   their reserve as cash in the bank; the report says they held half.
   What might a country banker have been guarding against?
4. **Two witnesses.** Kemmerer found an autumn squeeze caused by moving
   the crops; the Secretary of the Treasury wrote that the crop-moving
   shipments before the crisis of 1907 had been small and blamed
   hoarding.[^m2e] Who observed what, and can both be right?

## Work the numbers

**Files.** In `data/`: `m02_reserves_1907.csv`. Programs:
`code/python/reserves.py` and `code/r/reserves.R`.

**The idea: one numerator, two denominators.** A ratio answers the
question its denominator asks. The same reserve divided by liabilities
says how much reserve stood behind each dollar owed; divided by the
reserve itself, its parts say where that reserve was kept. Choose the
denominator before you compute.

**Reproduce the report.** The report prints its own percentages: 26.18
for the central reserve cities and 25.46 for the other reserve cities.
From the dollar figures, the programs get {{m2.central_ratio_pct}} and
{{m2.rc_ratio_pct}}. When your arithmetic reproduces a source's own
figures, you know you have read its numbers and its definitions the way
it meant them. The share held with correspondents is
{{m2.rc_elsewhere_pct}} per cent: the book's "nearly half".

**Add up the parts.** The three parts of the reserve city banks' reserve
add to {{m2.parts_gap}} less than the total the report prints. A gap that
small is a printing or rounding slip, not a finding, but it is worth
noticing: a total and its parts are two claims, and a careful reader
checks that they agree.

**How big is big?** The Treasury deposited {{m2.treasury}} of government
money from late August.[^m2f] Against the reserve city banks' whole
reserve, that is {{m2.treasury_vs_rc_pct}} per cent. Against the reserve
the two classes of city banks held above the legal minimum,
{{m2.excess_total}} ({{m2.central_excess}} in the central reserve cities
and {{m2.rc_excess}} in the others), it is {{m2.treasury_vs_excess}} times
as much. Small beside the total, large beside the margin: both statements
are true, and which one matters depends on the question.

**The code.** Python:

```python
d = load("m02_reserves_1907.csv")
central_ratio = d["central_held"] / d["central_liab"]
rc_ratio = d["rc_held"] / d["rc_liab"]
parts = d["rc_with_central"] + d["rc_redemption"] + d["rc_cash"]
```

R:

```r
d <- load_data(root, "m02_reserves_1907.csv")
central_ratio <- d[["central_held"]] / d[["central_liab"]]
rc_ratio <- d[["rc_held"]] / d[["rc_liab"]]
parts <- d[["rc_with_central"]] + d[["rc_redemption"]] + d[["rc_cash"]]
```

**Try it.** Change `RC_NY_SHARE` from 0.5 to 1 in the program and run it
again. How much cash stands behind the country bank's $15,000 now?
(Answer: {{m2.behind_balance_h100}}, down from {{m2.behind_balance}}. The
reserve city bank no longer keeps any cash of its own against the deposit;
only New York's quarter of a quarter is left.)

## Then and now

The rules that built the pyramid are gone, and so is the requirement
itself. As the Board of Governors announced on 15 March 2020, it cut
reserve requirement ratios to zero, effective 26 March 2020, which ended
reserve requirements for every depository institution. Before the change,
transaction accounts above an exempt amount had carried ratios of 3 and
10 per cent, and the Board estimated that the cut lowered required
reserves by about $200 billion. Its page on reserve requirements describes
them as a tool for carrying out monetary policy, and notes that under the
old rules a bank could meet its requirement with vault cash, with a
balance at a Reserve Bank, or with a balance held through another
institution in what it calls a pass-through relationship.[^m2g]

1. In 1907 a reserve was meant to stand between a bank and a run. In 2020
   the Board described reserve requirements as a tool of monetary policy.
   What changed in what a reserve is for?
2. With no reserve required, what stands between a bank and a run today?
   Name three things, and say which of them a bank chooses and which the
   law or a public body supplies.
3. A pass-through relationship let one institution hold another's
   required balance. Where have you seen that arrangement before?

## How each school reads it

The same autumn squeeze, read by each school. Each reading is a claim the
records could test.

- **Public backstop.** The cash a country needs changes with the
  seasons; a lender able to issue currency against sound assets, and to
  lend it to any bank in the system, can make its supply follow. *Prediction:* the autumn rise in
  interest rates shrank after the Reserve Banks opened in 1914.
- **Free banking and private order.** The squeeze came from rules: a
  reserve pyramid that pulled cash into a few cities, and bank notes tied
  to government bonds. *Prediction:* banking systems with branch banks
  and notes backed by bank assets had milder autumns.
- **Monetarist.** The trouble was a quantity of money that could not
  follow the demand for it. *Prediction:* where the quantity of money
  rose each autumn with the demand for it, the part of the seasonal swing
  in interest rates that came from scarce cash was smaller; seasonal
  demand for credit and risk could still move rates.
- **Keynesian.** Where credit grew scarce and dear in the autumn,
  borrowers who could not get it spent less, and the cut could spread
  through incomes. A harvest raises both activity and the demand for
  credit, so the season alone does not test this. *Prediction:* among
  borrowers facing like seasonal demand, those with less access to
  credit when rates rose cut their spending and output more.
- **Austrian.** Reserves lent out in New York's call market were credit
  resting on other banks' reserves, not on savings. *Prediction:* call
  loans grew fastest when bankers' balances in New York were highest,
  and fell hardest when they were called home.
- **Public choice.** The pyramid favored the banks that held the
  balances. *Prediction:* the New York banks that paid interest on
  bankers' balances opposed changing the reserve rules.
- **Modern Monetary Theory.** A currency tied to bonds and gold cannot
  follow what the economy needs. An issuer able to supply currency as
  seasonal demand rises, and withdraw it as demand falls, can remove the
  squeeze; whether prices rise then depends on spare capacity, on
  bottlenecks at harvest, and on how the issue is withdrawn.
  *Prediction:* after an elastic currency arrived, the seasonal swing in
  interest rates shrank, and any rise in prices at harvest began where
  labor, transport or other capacity ran short, spreading further only
  where demand pressed on capacity more widely.

**Exercise.** Choose the first two readings. Name the record, of 1907 or
of the years after 1914, that would show which prediction held. (Further
reading names one study that tests the first.)

## Answers and further reading

**"On the records".** (1) {{m2.central_ratio_pct}} and {{m2.rc_ratio_pct}}
per cent, matching the report's own 26.18 and 25.46: both classes held a
little more than the 25 per cent the law required. (2)
{{m2.rc_elsewhere_pct}} per cent, nearly half. (3) The report does not
say. A banker who held more cash than the law asked may have doubted that
a balance in a distant city would come home when it was needed, which is
what happened in October; or the bank may simply have needed the cash for
its own customers at harvest. Either is a hypothesis to test, not a fact.
(4) Kemmerer observed nineteen years and described a typical one; the
Secretary watched a single autumn from inside the Treasury. A pattern
that holds on average can fail in a given year, so both can be right.

**Chapter 2's review questions.**

1. Its required reserve is {{m2.required}}, of which {{m2.required_vault}}
   must be cash in its own vault. It holds {{m2.held}}, so it exceeds the
   requirement by {{m2.excess}}.
2. $165,736,796 ÷ $362,346,068 = 0.457: about {{m2.rc_elsewhere_pct}} per
   cent, nearly half.
3. A week-by-week record of the cash that moved between New York's banks
   and the interior in the autumn of 1907, set beside Kemmerer's averages;
   or the weekly statements of the New York banks for August to October
   1907, which would show when their reserves fell. If the shipments were
   small before the crisis, the Secretary's account fits better.
4. They competed for other banks' deposits, which they could lend, and
   paid 2 per cent to attract them. The interest pulled reserves into New
   York, so that much of the country's reserve was a balance in a few
   cities. When the crops moved, the interior called those balances home,
   and the New York banks' reserves, deposits and loans fell together.
5. *(normative)* No single answer. A good answer chooses, gives reasons,
   and marks which parts evidence could test (for example, whether
   seasonal swings in interest rates shrank after 1914) and which rest on
   values (for example, how far a public body should be trusted with the
   supply of money).

**Open assignments (no answer printed).**

- Using the *Going further* formula, find the share *h* at which the cash
  behind $1,000 of a country bank's balance falls to $100. Explain what
  the answer says about letting banks count deposits in other banks as
  reserve.
- Write a page that sets Kemmerer's typical autumn beside the Secretary's
  account of 1907, and name the record that would settle which fits
  October 1907.

**Further reading.** The book's Chapter 2. Kemmerer, *Seasonal Variations
in the Relative Demand for Money and Capital in the United States*
(National Monetary Commission, 1910), especially pp. 13 and 29. The Comptroller's report for 1907, p. 15. For a test of the
first prediction above: Jeffrey A. Miron, "Financial Panics, the
Seasonality of the Nominal Interest Rate, and the Founding of the Fed,"
*American Economic Review* 76, no. 1 (1986): 125–140. The Board's page on
reserve requirements, which lists every change since 1959.

[^m2a]: *Annual Report of the Comptroller of the Currency, 1907*, printed
  p. 15,
  <https://fraser.stlouisfed.org/files/docs/publications/comp/1900s/1907/compcurr_1907.pdf>.
  The book's ledger row EH1-114.
[^m2b]: Same report, p. 15; the 25 per cent ratios also on p. 72. The
  book's ledger rows EH1-020 and EH1-114.
[^m2c]: Edwin Walter Kemmerer, *Seasonal Variations in the Relative
  Demand for Money and Capital in the United States* (National Monetary
  Commission, 1910), printed pp. 13 and 29,
  <https://fraser.stlouisfed.org/title/seasonal-variations-relative-demand-money-capital-united-states-653>.
  The book's ledger rows EH1-111 and EH1-112.
[^m2d]: Comptroller's report, 1907, p. 15. The book's ledger row EH1-070.
[^m2e]: *Annual Report of the Secretary of the Treasury, 1907*, printed
  p. 53,
  <https://fraser.stlouisfed.org/title/annual-report-secretary-treasury-state-finances-194/annual-report-secretary-treasury-state-finances-fiscal-year-ended-june-30-1907-5553>.
  The book's ledger row EH1-109.
[^m2f]: Secretary's report, 1907, p. 52. The book's ledger row EH1-108.
[^m2g]: Board of Governors of the Federal Reserve System, "Reserve
  Requirements," read 18 December 2026,
  <https://www.federalreserve.gov/monetarypolicy/reservereq.htm>.
