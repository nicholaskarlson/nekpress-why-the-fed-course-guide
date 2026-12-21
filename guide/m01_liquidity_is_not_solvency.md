# Module 1. Liquidity Is Not Solvency

*With the book's Chapter 1, "When a Trust Closed".*

## Learning goals

After this module a reader should be able to:

- tell a bank that is illiquid from one that is insolvent, using a
  balance sheet;
- show with numbers how selling loans in a hurry can turn a problem of
  liquidity into one of solvency;
- state Bagehot's rule for a panic and test the remedies of October
  1907 against it;
- compare the speed of a run in 1907 with one in 2023, using the
  sources' own figures.

## The model

### A country bank's balance sheet

Chapter 1's *Economics* box invents a country bank of 1907. Set out as a
balance sheet, it looks like this.

| What the bank owns (assets) | | What the bank owes (liabilities), and its owners' equity | |
| --- | ---: | --- | ---: |
| Cash in its vault | {{m1.vault}} | Deposits | {{m1.deposits}} |
| Balance with a bank in Portland | {{m1.portland}} | | |
| Loans to farmers and merchants | {{m1.loans}} | Owners' equity (the difference) | {{m1.equity}} |

Owners' equity is not a debt: it is what would be left for the owners
if every debt were paid, so assets = liabilities + equity. The bank is
*solvent*: it owns {{m1.equity}} more than it owes. Whether
it is *liquid* depends on how much it can pay today. On the first day of
trouble it can pay {{m1.first_day}} from its vault, or {{m1.with_portland}}
if Portland sends the balance at once. Beyond that, the money must come
from the loans, and a farmer cannot repay before the harvest.

### Selling loans in a hurry

Suppose Portland will not send the balance, as Oregon's banks said of
their Eastern balances in October 1907, and the bank must sell loans to
another lender before they are due. A buyer in a hurry pays less than
the loans are worth. Call the discount *d*: a 20 per cent discount means
that a loan worth $100 sells for $80. It is a loss on a hurried sale, not
a rate of interest.

In the book's example depositors ask for $20,000 in one day. The vault
covers {{m1.vault}}. At a 20 per cent discount, raising the other
$10,000 means selling {{m1.sold_20}} of loans. The bank loses
{{m1.loss_20}}, and its equity falls to {{m1.equity_after_20}}. It is
still solvent, but poorer, and the next day's run starts from a weaker
bank.

The table shows, for each discount, the most the bank can pay in one
day without Portland, and the withdrawals at which fire-sale losses
would use up all its equity. The second figure comes from a formula
(Going further, below), and at small discounts it is more than the bank
can pay, or even owes: the last column says whether a one-day run could
get there.

| Discount on loans sold | Most it can pay in a day | Withdrawals that would wipe out its equity | Can a one-day run reach that point? |
| ---: | ---: | ---: | :---: |
| 10% | {{m1.cap_10}} | {{m1.wstar_10}} | {{m1.reach_10}} |
| 20% | {{m1.cap_20}} | {{m1.wstar_20}} | {{m1.reach_20}} |
| 30% | {{m1.cap_30}} | {{m1.wstar_30}} | {{m1.reach_30}} |
| 40% | {{m1.cap_40}} | {{m1.wstar_40}} | {{m1.reach_40}} |
| 50% | {{m1.cap_50}} | {{m1.wstar_50}} | {{m1.reach_50}} |

At small discounts the bank runs out of cash before it runs out of
equity: it is illiquid but solvent, and time would save it. At 30 per
cent or more, a large enough run makes it insolvent before its loans
are gone: the run has turned a problem of liquidity into one of
solvency. The discount is what a lender in a panic can change.

::: further
**Going further: the insolvency point.** Paying withdrawals *W* beyond
the vault cash *V* means selling (*W* − *V*)/(1 − *d*) of loans and
losing *d*/(1 − *d*) of every dollar raised. Equity *E* is gone when

$$\frac{d}{1-d}\,(W - V) = E, \qquad\text{that is,}\qquad W^{*} = V + E\,\frac{1-d}{d}.$$

With *V* = {{m1.vault}} and *E* = {{m1.equity}}, a 30 per cent discount
gives *W*^\*^ = {{m1.wstar_30}}. A lender who stands ready to lend against
the loans at their value in calm times, even at a high rate, keeps *d*
near zero, and *W*^\*^ rises out of reach.
:::

### Bagehot's rule

The book's box quotes Walter Bagehot's rule of 1873: in a panic, whoever
holds the country's final reserve should lend freely, on good security,
at a high rate. The high rate keeps away borrowers who do not need the
money; free lending stops the alarm. In the table's terms, the rule
works by keeping the discount small for a bank that is solvent.

## On the records

1. **The Knickerbocker's three hours.** The New York dispatch that
   Portland read on 23 October 1907 said the Knickerbocker Trust Company
   paid out $8,000,000 between 9:30 and 12:30 on 22 October. Check the
   dispatch's rate: {{m1.knick_per_minute}} a minute.[^m1a]
2. **How big a share?** Sprague, writing for the National Monetary
   Commission in 1910, gave the Knickerbocker's deposits as
   $62,000,000.[^m1b] On the next page he wrote that the company
   suspended "after a run of three hours, during which $8,000,000 were
   paid out."[^m1d] What share of its deposits went out in those three
   hours? Sprague wrote three years after the dispatch. Is he an
   independent witness for the $8,000,000, or could he have taken it
   from the newspapers? What would you look for to decide?
3. **Which ranking?** The dispatch ranked the Knickerbocker as New
   York's second largest financial institution; Sprague called it "the
   third largest trust company in New York." Can both be right if they
   use the same measure on the same date? What would each ranking be
   measured by?
4. **"Perfectly solvent."** The trust's officers said so during the run.
   What record, made later, could show whether they were right?

## Work the numbers

**Files.** In `data/`: `m01_knickerbocker.csv` and `m01_model_bank.csv`.
Programs: `code/python/bank_stress.py` and `code/r/bank_stress.R`.

**The idea: rates and shares.** A rate divides an amount by a length of
time; a share divides a part by its whole. Both need a numerator and a
denominator that describe the same thing at the same time. Each row of the
data file gives one figure, its unit and its source, so you can see where
each part of a ratio comes from:

| Key | Value | Source |
| --- | ---: | --- |
| `run_cash` | $8,000,000 | *Morning Oregonian*, 23 October 1907, p. 1 |
| `run_minutes` | 180 | the same dispatch: 9:30 to 12:30 |
| `deposits` | $62,000,000 | Sprague, *History of Crises*, p. 251 |
| `sprague_run_cash` | $8,000,000 | Sprague, *History of Crises*, p. 252 |

**The code.** The programs read the file by key, never by row number, so
adding a row cannot break them. Python:

```python
KNICK = load("m01_knickerbocker.csv")
per_minute = KNICK["run_cash"] / KNICK["run_minutes"]
share = KNICK["run_cash"] / KNICK["deposits"]
```

R:

```r
KNICK <- load_data(root, "m01_knickerbocker.csv")
per_minute <- KNICK[["run_cash"]] / KNICK[["run_minutes"]]
share <- KNICK[["run_cash"]] / KNICK[["deposits"]]
```

**Check it.** Eight million divided by 180 is 44,444.44. The dispatch
printed {{m1.knick_per_minute}}: it dropped the cents, as the programs do.
A figure printed in a source can be checked by redoing its arithmetic;
the repository's tests redo this one.

**Try it.** At what discount does the made-up bank run out of equity at
the same withdrawal at which it runs out of loans to sell? Set the two
expressions for *W* in the stress table equal and solve. (Answer: the
discount equals equity divided by loans, $20,000 ÷ $95,000, or
{{m1.d_cross_pct}} per cent. Below it, the bank runs out of cash first and
is illiquid but solvent; above it, a big enough run makes it insolvent
first. That is why the table's verdict changes between the 20 and 30 per
cent rows.)

## Then and now

In 2023 the Board of Governors reviewed its own supervision of Silicon
Valley Bank, which failed on 10 March 2023. Its report gives figures
that can be set beside the Knickerbocker's.[^m1c]

- On 9 March 2023 the bank lost over ${{m1.svb_outflow_bn}} billion in
  deposits, and its management expected to lose over $100 billion more
  the next day. The report puts the two together, the withdrawals made
  and those expected, at roughly {{m1.svb_share_pct}} per cent of the
  bank's deposit base.
- For comparison, the report cites estimates that Wachovia's failure in
  2008 included about $10 billion of outflows over 8 days, and
  Washington Mutual's $19 billion over 16 days.
- The report found that the bank had not tested its ability to borrow at
  the Federal Reserve's discount window in 2022, and lacked the
  collateral arrangements to do so.
- It drew lessons on both sides: the bank's board and management failed
  to manage its risks, and the Federal Reserve's supervisors did not
  fully appreciate the bank's vulnerabilities, or act firmly enough when
  they found them.

Questions:

1. The Knickerbocker paid out {{m1.knick_share_pct}} per cent of its
   deposits in three hours. Silicon Valley Bank paid out over
   ${{m1.svb_outflow_bn}} billion in one day, and its management expected
   requests for over $100 billion more the next morning; the report's
   {{m1.svb_share_pct}} per cent adds the withdrawals made to those
   expected. Compare actual with actual: what would you need to know to
   set the bank's one real day beside the Knickerbocker's three hours?
   What changed between 1907 and 2023 that could make a run faster?
2. Bagehot's rule needs good security that a lender can take quickly.
   What does the report's finding about the discount window suggest
   about how a rule written in 1873 works in practice?
3. The report blames both a private bank and its public supervisors.
   Using the idea of comparing imperfect arrangements, write two
   sentences, one on each.

## How each school reads it

- **Public backstop.** The Knickerbocker looks like a run on a company
  that was illiquid and, by Sprague's later account, probably not
  insolvent, and no lender stood ready. *Prediction:* where a lender of
  last resort acts early, runs on institutions that later prove solvent
  stop within days.
- **Free banking and private order.** New York's clearinghouse, a
  private body, lent to its members in 1907 (Chapter 3). Sprague judged
  that had the Knickerbocker "been a bank and a member of the clearing
  house, it is highly probable that it would have been assisted."[^m1d2]
  *Prediction:* institutions inside a strong private network survive
  runs better than those outside it.
- **Monetarist.** The panic mattered because cash disappeared from use,
  as banks and people held it back. *Prediction:* the slump that
  followed tracks the fall in money.
- **Keynesian.** The run cut lending and spending far from New York.
  *Prediction:* business activity fell where credit was cut, even where
  no bank failed.
- **Austrian.** The Austrian account holds that credit had grown faster
  than voluntary saving before the panic, a premise the records must
  test first, and that the trust companies funded long and risky assets
  with deposits payable on demand. *Prediction:* the institutions that failed held more assets
  tied to the boom, such as loans against speculative securities, and
  less cash, than those that survived; growth alone does not test it.
- **Public choice.** The remedies of 1907 were chosen by the people with
  most at stake. *Prediction:* the institutions saved were the ones
  closest to the decision makers.
- **Modern Monetary Theory.** The trouble in 1907 was a shortage of the
  money that banks and people would accept, under a currency tied to
  gold and bonds. The limits on any issue are real resources and
  inflation, and in 1907 the promise to pay in gold as well.
  *Prediction:* with output falling and capacity idle, currency supplied
  to meet the demand to hold it, and withdrawn as that demand fell,
  would have ended the scramble without a lasting rise in prices, within
  what the gold promise allowed.

**Exercise.** For the Silicon Valley Bank figures above, write the
prediction of any two schools, and name a record that could test each.

## Answers and further reading

**"On the records".** (1) $8,000,000 ÷ 180 minutes =
{{m1.knick_per_minute}}. (2) {{m1.knick_share_pct}} per cent. Sprague
gives no source for the run on that page, and the figure is the one the
trust itself announced as its cash on hand, so agreement between him and
the dispatch may mean only that both repeated the trust. A source he
names elsewhere, or a figure from the trust's own books, would settle
it. (3) Not on the same measure and date. Trust companies are among
the financial institutions, so a company second among all of them could
be no lower than second among the trust companies. Both can be right
only if they rank by different measures (deposits, say, against total
resources) or at different dates. Neither source says which, so until a
record such as a list of the trust companies' resources settles it, the
two rankings stand as conflicting testimony. (4) Sprague reported that the
company resumed business the following March under a plan agreed by
its depositors and shareholders, so its assets "could not have been
hopelessly unsatisfactory," though the plan showed them "even then far
from being in liquid condition."[^m1d3] That is the chapter's
distinction in one sentence: illiquid, and probably not insolvent.

**Chapter 1's review questions.**

1. Depositors could withdraw {{m1.first_day}} in one day before the
   bank needed its Portland balance. If Portland would not send it, the
   bank could borrow against its loans from another bank, if one would
   lend; sell loans at a discount (at 20 per cent, raising $10,000 costs
   {{m1.loss_20}} of equity); call in loans early, which farmers could
   not repay before the harvest; or stop paying, in full or in part, and
   ask for time, as Oregon's banks did through their holidays. Each
   choice costs money, customers or the bank's good name.
2. Letters or telegrams between the Portland bank and its correspondent
   in the East; the bank's own books, which show balances due from other
   banks; for a national bank, the examiners' reports in the records of
   the Comptroller of the Currency at the National Archives; for a state
   bank or trust company, Oregon's state banking records, where they
   survive.
3. Closest to the rule: the New York Clearing House's loan certificates
   of 26 October, which let members settle with one another against
   collateral, and the Treasury's deposits of government money in New
   York banks. Neither was offered to all comers, and Chapter 1 does not
   give their terms; Chapter 3 gives the certificates'. Furthest from
   it: the limits on shipping currency out of New York, the Twin Cities
   banks' refusal to pay their correspondents in cash, and Oregon's
   holidays, which stopped payment instead of lending. Call money at 70
   per cent a year was a high rate, but nobody stood ready to lend at it.
4. Depositors of other trust companies that faced runs in the following
   days, borrowers in the call market, banks across the country whose
   balances in New York could not come home, and Oregon's depositors and
   businesses during the holidays. An *externality* is a cost that falls
   on people who were not party to the decision that caused it: none of
   these had any say in the Knickerbocker's affairs.
5. *(normative)* No single answer. A good answer chooses, gives reasons,
   and then marks which of its claims evidence could test (for example,
   whether insured banks have fewer runs) and which rest on values (for
   example, whether bankers or public officials should bear the risk).

**Open assignments (no answer printed).**

- Rebuild the stress table for a bank that keeps $25,000 in its vault
  instead of $10,000, with the same deposits and equity. What does the
  extra cash buy, and what does it cost the bank in lost interest?
- Read Chapter 3. Did the clearinghouse certificates meet Bagehot's
  rule? Judge each part of the rule separately.

**Further reading.** Bagehot, *Lombard Street* (1873): chapter 1, and
the pages on the rule that Chapter 1 quotes (56–57 and 197). Sprague, *History of Crises Under the National Banking System*
(1910), on 1907. Jon R. Moen and Ellis W. Tallman, "The Transmission of
the Financial Crisis in 1907: An Empirical Investigation," Federal
Reserve Bank of Cleveland Working Paper 14-09 (2014), cited in
Chapter 1. The Board's 2023
review, Key Takeaways and pages 1–5.[^m1c2]

[^m1a]: *Morning Oregonian*, 23 October 1907, p. 1, New York dispatch of
  22 October,
  <https://oregonnews.uoregon.edu/lccn/sn83025138/1907-10-23/ed-1/seq-1/>.
  The book's ledger rows EH1-089 and EH1-093.
[^m1b]: O. M. W. Sprague, *History of Crises Under the National Banking
  System*, S. Doc. 538 (National Monetary Commission, 1910), p. 251,
  <https://fraser.stlouisfed.org/title/history-crises-national-banking-system-633>.
  The book's ledger row EH1-311.
[^m1c]: Board of Governors of the Federal Reserve System, *Review of the
  Federal Reserve's Supervision and Regulation of Silicon Valley Bank*
  (April 2023), Key Takeaways (pp. i–ii) and p. 4,
  <https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf>.
[^m1d]: Sprague, *History of Crises*, p. 252.
[^m1d2]: Sprague, *History of Crises*, p. 252.
[^m1d3]: Sprague, *History of Crises*, p. 252.
[^m1c2]: Board of Governors, *Review*, Key Takeaways and pp. 1–5.
