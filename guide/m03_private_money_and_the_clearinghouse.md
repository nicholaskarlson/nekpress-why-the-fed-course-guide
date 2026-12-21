# Module 3. Private Money and the Clearinghouse

*With the book's Chapter 3, "A Temporary Kind of Money".*

## Learning goals

After this module a reader should be able to:

- show how a clearinghouse nets a day's payments, and how much cash that
  saves;
- explain a loan certificate as a loan against collateral, with a
  cushion and an interest rate;
- tell a stock from a flow, and compare like with like;
- set the view that clearinghouses did a central bank's work beside the
  view that they could not, and name a record that could decide.

## The model

### Netting

Banks pay each other all day, as their customers' checks move. A
clearinghouse lets its members settle only what is left at the end. Take
four made-up banks and what each owes the others at the close of a day:

| Pays / to | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| A | | $50,000 | $30,000 | $20,000 |
| B | $40,000 | | $25,000 | $10,000 |
| C | $35,000 | $30,000 | | $15,000 |
| D | $20,000 | $15,000 | $30,000 | |

Paid check by check, the banks would move {{m3.gross}} in cash. If each
pair settled only the difference between them, they would move
{{m3.bilateral}}. Through a clearinghouse, each bank settles only its net
position with all the others together: A {{m3.net_A}}, B {{m3.net_B}}, C
{{m3.net_C}} and D {{m3.net_D}}. The cash that has to change hands is
{{m3.multilateral}}, {{m3.multilateral_pct}} per cent of the gross. The
net positions add to zero: what the debtors pay, the creditors receive.

### A loan certificate

Netting leaves a few banks with debts to settle in cash. In October 1907,
New York's banks agreed to accept certificates instead. The resolution of
26 October set the terms: a member brought bills receivable and other
securities to the clearinghouse committee and, if the committee approved
them, received certificates up to 75 per cent of their market value,
bearing interest at 6 per cent a year, which the other members would
accept in settling balances.[^m3a]

Bank D, above, owes {{m3.debit}} at the clearing. To settle it in
certificates, it must pledge collateral worth at least
{{m3.collateral}}, since {{m3.debit}} is 75 per cent of that. For each
month the certificates are out, it pays {{m3.interest_month}} in
interest, and the banks that hold the certificates earn it. In effect the
members lend to one another, on the strength of the collateral and of
their joint promise to accept the paper.

Follow D's certificates from start to finish. *Issue:* D brings
collateral worth {{m3.collateral}} to the committee and receives
{{m3.debit}} of certificates. *Settlement:* at the clearing D hands them
in where it would have paid cash, and they pass to the banks that are
owed on net, here B and C. Bank A, the other bank that owes on net,
settles in cash: A {{m3.net_A}}. So B and C together receive D's
{{m3.debit}} in certificates and A's cash: B {{m3.net_B}} and C
{{m3.net_C}}. *Interest:* while they are out, D pays
{{m3.interest_month}} a month, which the holders earn. *Cancellation:*
when D can pay its debt in cash, the certificates are paid off and
cancelled, and D gets its collateral back. Nothing new is lent to
anyone outside the association: the certificates only move a settlement
from today to later. In this example they pass only among the member
banks, at the clearing.

| Step | D's collateral | The certificates | Who is owed what |
| --- | --- | --- | --- |
| Issue | Held by the committee | Held by D | Nothing yet |
| Settlement | Held by the committee | Held by B and C, the banks owed on net | B and C hold claims on D, through the certificates, earning interest |
| Cancellation | Back with D | Paid off and cancelled | Nothing: D has paid in cash |

The 75 per cent is a cushion. The collateral could lose a quarter of its
market value before the certificates stopped being covered. Chicago's
clearinghouse issued small checks for public circulation, backed by loan
certificates that were themselves backed by collateral worth 133 per cent
of their face. That is the same cushion seen from the other side: 100 ÷ 133 is {{m3.chicago_ltv_pct}} per
cent.[^m3b]

### A premium on cash

The same Saturday, New York's banks began to restrict cash payments
(Chapters 1 and 3). Once a deposit could not be turned into cash on demand, the
two stopped being the same thing. People who needed cash, for payrolls or
for shipments, paid more than a dollar of bank money for a dollar of
currency. Sprague reported such a premium in New York from 31 October to
31 December 1907.[^m3c] A price for cash, quoted in bank money, is a
measure of how far the two kinds of money had come apart.

::: further
**Going further: the cushion and a price fall.** Let *V* be the market
value of the collateral, *m* the most a bank may borrow per dollar of it
(0.75 in New York), and *x* the share by which the collateral's price
falls. The loan *mV* stays covered while (1 − *x*)*V* ≥ *mV*, that is,
while *x* ≤ 1 − *m*: a fall of up to {{m3.cushion_pct}} per cent. A lender
who values collateral at more than its market value has a cushion below
zero from the start.
:::

## On the records

The New York committee's report of 7 April 1908, printed in Sprague's
*History of Crises*, ends with a list of figures.[^m3d]

1. **Stock and flow.** The gross issue of certificates was {{m3.gross_issue}};
   the maximum outstanding was {{m3.max_outstanding}}, on 16 December 1907.
   Which is a stock and which a flow? Why is the first larger?
2. **Like with like.** Andrew's national total of large certificates was
   {{m3.andrew_large}}, a sum of gross issues in many cities.[^m3e] What
   share of it was New York's, and which New York figure belongs beside it?
3. **Who borrowed.** Of the association's 52 banks, 32 took out
   certificates, and one bank took $17,000,000. What share of the gross
   issue did that one bank take? What does the answer suggest about who
   the certificates mainly helped?
4. **Count the days.** The report's dated list gives the first issue as
   26 October 1907, but a later sentence says "October 28" and calls the
   time to the final cancellation, 28 March 1908, twenty-two weeks or 154
   days. Which date fits the count?

## Work the numbers

**Files.** In `data/`: `m03_clearing_1907.csv` and `m03_dates_1907.csv`.
Programs: `code/python/clearing.py` and `code/r/clearing.R`.

**The idea: stocks and flows.** A *flow* is counted over a period; a
*stock* is counted at a moment. A flow can be larger than the largest
stock on any day, because what is repaid can be lent again. The gross
issue was {{m3.gross_issue}}; the peak stock was {{m3.peak_share_pct}} per
cent of it. Set flows beside flows: New York's gross issue is
{{m3.ny_share_of_andrew_pct}} per cent of Andrew's national gross, the
book's "about four-tenths". Set New York's stock beside Andrew's flow and
the share would be understated.

**Dates are data.** Count the days with the computer, not by hand: from
26 October 1907 to 28 March 1908 is {{m3.days_from_first}} days,
{{m3.weeks_from_first}} weeks, as the report says; from 28 October it is
{{m3.days_from_printed}}. 1908 was a leap year, and the programs know it.

**The code.** Netting, in Python:

```python
def net_positions():
    out = {b: 0.0 for b in BANKS}
    for payer, row in OWES.items():
        for payee, amount in row.items():
            out[payer] -= amount
            out[payee] += amount
    return out
```

In R, with the payments as a matrix (rows pay columns):

```r
net <- colSums(OWES) - rowSums(OWES)   # receives minus pays
multilateral <- sum(-net[net < 0])
days <- as.numeric(as.Date("1908-03-28") - as.Date("1907-10-26"))
```

**Try it.** In the netting table, cut what A owes B from $50,000 to
$30,000 and rerun the program. Which banks' net positions change, and
by how much? Does the total cash that must change hands rise or fall?

## Then and now

On Sunday, 12 March 2023, two days after Silicon Valley Bank failed, the
Board of Governors announced a Bank Term Funding Program. It offered
loans of up to one year to banks and other depository institutions that
pledged Treasury securities, agency debt, mortgage-backed securities and
other qualifying assets, and it said those assets would be valued at par,
their face value. The purpose, the Board wrote, was to spare an
institution the need to sell such securities quickly in a time of stress.
The Treasury, with the Secretary's approval, set aside up to $25 billion
from its Exchange Stabilization Fund as a backstop. The same release said
the failures of Silicon Valley Bank and Signature Bank would be resolved
in a way that protected all depositors, insured and uninsured, and that
the discount window would apply the same margins to the same kinds of
securities.[^m3f]

1. New York's committee in 1907 lent up to 75 per cent of market value.
   The Board in 2023 valued eligible securities at par. When interest
   rates have risen, a bond's market value is below its face value. What
   does valuing at par do to the cushion, and who bears the loss if a
   borrower fails?
2. Both arrangements meant that a bank need not sell its assets in a
   hurry. Using Module 1's fire-sale table, explain why that matters.
3. The 1907 certificates were a private association lending to its own
   members; the 2023 program was a public lender with a backstop from the
   Treasury. Compare them as imperfect arrangements: who decided, who was
   eligible, and who stood to pay.

## How each school reads it

- **Public backstop.** The clearinghouses helped their members, but the
  trust companies and the interior were outside the circle, and New
  York's restriction cut the interior off. Which banks a public lender
  can reach, directly or through a correspondent, decides how much it
  helps; the Reserve Banks of 1914 lent only to their member banks.
  *Prediction:* in later strains, banks with access to a Reserve Bank,
  as members or through a member correspondent, fared better than
  comparable banks without it.
- **Free banking and private order.** The clearinghouses did much of a
  central bank's work without one. *Prediction:* cities that issued
  certificates early saw fewer failures than cities that did not (the
  book's Chapter 3 box).
- **Monetarist.** The emergency currency replaced money that hoarding had
  taken out of use. *Prediction:* where substitutes circulated, spending
  and payments fell less.
- **Keynesian.** Pay checks and small certificates kept wages flowing,
  and with them spending. *Prediction:* towns where employers paid in
  such paper saw smaller falls in trade.
- **Austrian.** A suspension can keep a sound bank from selling good
  assets into a panic; the danger is a general restriction, agreed for
  all at once, that also shelters banks whose loans went bad in the
  boom and hides which is which. *Prediction:* among banks in like
  condition before October 1907, those that leaned longest on the
  general restriction and on certificates had larger losses later.
- **Public choice.** The banks that ran the clearinghouse decided when to
  restrict cash payments, and their own reserves were at stake.
  *Prediction:* the restriction protected member banks more than the
  interior correspondents that depended on them.
- **Modern Monetary Theory.** Private emergency money filled a gap that
  the public currency, tied to gold and bonds, left in 1907.
  *Prediction:* where a public issuer supplies enough of the asset banks
  settle in, on demand, emergency substitutes such as clearinghouse
  certificates and pay checks are not needed, while ordinary bank
  deposits and lending go on as before.

**Exercise.** Take the second and fifth readings. Andrew named 53 cities
whose banks never restricted payments; say how you would use them to test
both predictions, and what else you would need to know about those
cities.

## Answers and further reading

**"On the records".** (1) {{m3.max_outstanding}} on 16 December is a
stock; {{m3.gross_issue}} is a flow, larger because certificates repaid
early made room for new ones. (2) {{m3.ny_share_of_andrew_pct}} per cent,
using New York's gross issue, a flow, beside Andrew's flow. (3)
{{m3.largest_share_pct}} per cent: one bank took about a sixth of the
gross issue, and only {{m3.banks_took_pct}} per cent of the members took
any. The borrowing was concentrated, though every member relied on the
certificates to keep the daily clearing going. (4) 26 October: from it, the count is
{{m3.days_from_first}} days, twenty-two weeks; from 28 October it is
{{m3.days_from_printed}}. The "28" is probably a misprint, and Cannon also
gives 26 October.[^m3g]

**Chapter 3's review questions.**

1. It brought bills receivable and other securities to the clearinghouse
   committee. If the committee approved them, it received loan
   certificates up to 75 per cent of their market value, bearing 6 per
   cent a year, and it could use them to settle what it owed other member
   banks at the clearinghouse. It could not pay its own depositors with
   them.
2. Once banks refused to pay deposits in cash on demand, a deposit and a
   dollar bill stopped being the same thing. Cash became scarce relative
   to bank money, so people who needed cash paid more than a dollar of
   bank money to get it: a premium.
3. The maximum outstanding, {{m3.max_outstanding}} on 16 December 1907, is
   a stock; the gross issue, {{m3.gross_issue}}, is a flow. The gross
   issue is larger because it adds up every certificate issued, including
   those issued after earlier ones were repaid.
4. Compare bankruptcies and bank suspensions in the 53 cities with those
   in the cities that restricted payments and issued substitutes. You
   would need to know how alike the two groups were otherwise: their
   size, their trade, their distance from New York, how much their banks
   kept with correspondents there, and the condition of their banks
   before October. Without that, a difference in failures could come from
   the cities, not from the currency.
5. *(normative)* No single answer. A good answer chooses, gives reasons,
   and marks which parts evidence could test (for example, whether
   restricting payments protected New York's reserve) and which rest on
   values (for example, whether bankers or a public body should decide
   when depositors may have their cash).

**Open assignments (no answer printed).**

- Change the netting table so that one bank owes much more than it is
  owed. How large a cushion of collateral would it need to settle in
  certificates? What would happen to the other banks if its collateral
  lost a third of its value?
- Read the book's Chapter 3 and Module 1. Did New York's certificates meet
  Bagehot's rule? Judge lending freely, good security and a high rate
  separately.

**Further reading.** The book's Chapter 3. James G. Cannon,
*Clearing-House Methods and Practices* (National Monetary Commission,
1910), pp. 117–123. A. Piatt Andrew, "Substitutes for Cash in the Panic of
1907" (1908). Sprague, *History of Crises* (1910), Note J and the chapter
on 1907. Ellis Tallman and Jon Moen, "Liquidity Creation without a Central
Bank: Clearing House Loan Certificates in the Banking Panic of 1907,"
*Journal of Financial Stability* 8, no. 4 (2012): 277–291. The Board's
release of 12 March 2023 and the program's term sheet.

[^m3a]: James G. Cannon, *Clearing-House Methods and Practices*
  (National Monetary Commission, 1910), printed p. 118,
  <https://fraser.stlouisfed.org/title/clearing-house-methods-practices-619>.
  The book's Chapter 3.
[^m3b]: Cannon, *Clearing-House Methods*, printed p. 123.
[^m3c]: O. M. W. Sprague, *History of Crises Under the National Banking
  System*, S. Doc. 538 (National Monetary Commission, 1910), pp. 278–279,
  <https://fraser.stlouisfed.org/title/history-crises-national-banking-system-633>.
[^m3d]: "Report of the New York Clearing-House Committee, Acting as a
  Loan Committee in 1907," 7 April 1908, printed in Sprague, *History of
  Crises*, Note J, pp. 428–430.
[^m3e]: A. Piatt Andrew, "Substitutes for Cash in the Panic of 1907,"
  *Quarterly Journal of Economics* 22 (August 1908): 507,
  <https://archive.org/details/sim_quarterly-journal-of-economics_1908-08_22>.
[^m3f]: Board of Governors of the Federal Reserve System, press release,
  12 March 2023, read 18 December 2026,
  <https://www.federalreserve.gov/newsevents/pressreleases/monetary20230312a.htm>.
[^m3g]: Cannon, *Clearing-House Methods*, printed p. 118.
