# Module 0. Why Money and Banks Matter

*With the book's prologue, "The Map on the Table".*

## Learning goals

After this module a reader should be able to:

- state four things an economy needs from its money and banks, and name
  a measure for each;
- explain, with numbers, how a sound bank can fall to a run;
- say what a breakdown of money and banking costs, and why the losses
  last;
- set the public-backstop view of bank runs beside the view that much of
  the fragility is made by law, and say what record could decide between
  them.

## The model

### Four things people count on

The prologue defines a working economy by four things people can count
on. Each can be measured.

| What people count on | How it can be measured |
| --- | --- |
| Money that holds its value | The change in a price index over a year |
| Promises that are kept | Bank failures and suspensions; payments that clear |
| Savings that reach good uses | What borrowing costs, and whether it can be had at all |
| Shocks that stay small | Unemployment, and how far output falls in a bad year |

How the income an economy produces should be shared is a question of
value. The book and the guide leave it to the reader.

### A run in numbers

The book's prologue explains in words why a bank is fragile. Here is the
same idea with numbers. It is a simple version of the model for which
Douglas Diamond and Philip Dybvig shared the 2022 prize in economics with
Ben Bernanke.[^m0a]

{{m0.n}} depositors each put $1 in a bank. {{m0.pi_pct}} per cent of
them will need their money early, in period 1; the rest can wait until
period 2. Each knows only their own case.

The bank promises ${{m0.r1}} to anyone who withdraws in period 1. It
keeps ${{m0.cash}} in cash, enough to pay the early group, and lends the
other ${{m0.invested}} for a long project. Each dollar in the project
returns ${{m0.R}} in period 2, but only ${{m0.L}} if the bank must cut
the project short in period 1, as a bank must sell loans in a hurry.

**When no one panics.** Only the early group withdraws. The project pays
off: ${{m0.invested}} × {{m0.R}} = ${{m0.project_return}}, shared among
the {{m0.n_patient}} depositors who waited, or ${{m0.good_patient}} each,
more than the ${{m0.r1}} they could have taken early. Waiting pays, so
the patient wait. In this model a bank is *sound* if it can pay every
depositor what it promised when only those who truly need their money
take it early; this bank can.

**When enough people fear a run.** Suppose a depositor who could wait
expects many others to withdraw early. Every early withdrawal beyond the
cash forces the bank to cut the project short and lose part of its
value. Take two cases. If 40 or 45 per cent of depositors are expected
to withdraw early:

| Expected to withdraw early | 40 per cent | 45 per cent |
| ------------------------------------ | ----------: | ----------: |
| Paid out in period 1, at ${{m0.r1}} each | ${{m0.case40_paid}} | ${{m0.case45_paid}} |
| Project cut short to raise what the cash does not cover | ${{m0.case40_cut}} | ${{m0.case45_cut}} |
| Project left to pay those who wait | ${{m0.case40_left}} | ${{m0.case45_left}} |
| Each depositor who waits receives | ${{m0.case40_waiter}} | ${{m0.case45_waiter}} |

At 40 per cent, waiting still pays a little more than the ${{m0.r1}} on
offer today; at 45 per cent it pays less. Between them lies the
threshold: once more than {{m0.fstar_pct}} per cent of depositors are
expected to withdraw early, the patient depositor gets more by
withdrawing at once than by waiting. So everyone runs.

**The full run.** If all {{m0.n}} come in period 1, the bank has its
cash plus the cut-short project: ${{m0.run_available}}. It pays
{{m0.run_paid}} depositors in full, the next one ${{m0.run_partial}},
and {{m0.run_nothing}} nothing. Nothing about the project changed.
Inside the model, the bank was sound by the test above, and it failed
because people expected it to. Whether real banks have failed this way,
and how often, is a question for the records, not for the model.

**Two ways to stop it.** In this model, a bank that pays only the first
{{m0.pi_pct}} depositors who ask, and then suspends payment until period
2, removes the reason to run: no patient depositor can lose by waiting.
That works only if the bank knows how many people truly need their money
early. If it does not, suspension may turn away people in real need. A
public guarantee of deposits, paid for by taxes if it is ever called on,
also removes the reason to run in the model, and it does not need to
know that number. Each remedy has a cost. Suspension leaves some people without
cash when they need it; a guarantee can let banks take risks they would
not take if their depositors were watching. Diamond and Dybvig worked
out this comparison in general. The 1907 chapters show the first remedy
in use, when banks restricted payments (Chapters 1 and 3); the second is
the model's alternative.

::: further
**Going further: the run threshold.** Write *N* for the number of
depositors, *π* for the share who need money early, *r* for the promised
early payment, *R* for the project's return and *L* for its value if cut
short. The bank holds cash *C* = *Nπr* and invests *I* = *N* − *C*. If a
share *f* > *π* withdraws early, the bank must cut short
(*Nfr* − *C*)/*L* of the project, and each depositor who waits receives

$$c_2(f) = \frac{\left(I - \frac{Nfr - C}{L}\right) R}{N(1-f)}.$$

Here *f* is the share that withdraws early and is paid in full, the
bank cutting short as much of the project as it must. Put in the cases
of the table above: *f* = 0.40 gives *c*~2~ = ${{m0.case40_waiter}} and
*f* = 0.45 gives ${{m0.case45_waiter}}. The first is more than the
promised ${{m0.r1}}, the second less, so the crossing lies between them.

Setting *c*~2~(*f*) = *r* and solving for *f* gives the threshold

$$f^{*} = \frac{rN - IR - CR/L}{rN\,(1 - R/L)},$$

which is {{m0.fstar_pct}} per cent with the numbers above. Try *L* =
0.9: a project that loses little when cut short makes runs harder to
start. That is one reason banks hold assets they can sell quickly.
:::

## On the records

The prologue's evidence comes from three kinds of record: a writer of
1873, a survey of 1908, and a database of 2026.

1. Bagehot wrote that "a million in the hands of a single banker is a
   great power" because the banker can lend it where he will, while
   "the same sum scattered in tens and fifties through a whole nation is
   no power at all."[^m0b] Which of the four things people count on is
   he describing?
2. Laeven and Valencia add up the output lost over a crisis year and the
   three years after it, measured against the economy's earlier trend.
   In the median crisis the loss came to about 32 per cent of a year's
   trend output in high-income countries and about 11 per cent in low-
   and middle-income countries.[^m0c] (An example: if trend output is
   $100 a year, four years' shortfalls that add up to $32 make a loss of
   32 per cent of a year's output; that is not a fall of 32 per cent in
   each year, and the authors do not say all of it was caused by the
   crisis.) Why might a median be a better summary than an average for
   losses like these?
3. The same authors warn that the losses happened around the crises and
   were not all caused by them. Name two other things that could lower
   a country's output in the same years.
4. In late October 1907, which of the four things failed in Oregon, by
   the account of the governor's proclamation in Chapter 1?
5. A. Piatt Andrew wrote to the banks of every American city of 25,000
   people or more. He found that at least 71 of the 145 largest
   independent cities had used substitutes for cash.[^m0d] Which of the
   four things does his count measure? Why does a careful writer say
   "at least"?

## Work the numbers

**Files.** Programs: `code/python/run_model.py` and `code/r/run_model.R`.
The model has no data file: its inputs are assumptions, set at the top of each
program, and the programs print every number this module uses.

**The idea: sensitivity.** A result that rests on an assumption should be
shown across a range of that assumption, not at one value. The run
threshold of {{m0.fstar_pct}} per cent rests on *L*, what a dollar of the
project fetches if it is cut short. The programs recompute the threshold
for five values of *L*:

| What a dollar of the project fetches if cut short (*L*) | Run threshold (per cent of depositors) |
| ---: | ---: |
| $0.50 | {{m0.fstar_L50}} |
| $0.60 | {{m0.fstar_L60}} |
| $0.70 | {{m0.fstar_L70}} |
| $0.80 | {{m0.fstar_L80}} |
| $0.90 | {{m0.fstar_L90}} |

The less a fire sale loses, the more depositors must expect a run
before it pays to join one; the more it loses, the easier a run is to
start. Nothing in the model sets *L*; markets do, and in a panic they
set it low.

**The code.** The programs find the threshold by bisection: try a share
halfway between two bounds, keep the half where the answer lies, and
repeat. Python, abridged:

```python
def run_threshold(n=N, pi=PI, r1=R1, r=R, liq=L):
    lo, hi = pi, 0.999999
    for _ in range(200):
        mid = (lo + hi) / 2
        if patient_payout(mid, n, pi, r1, r, liq) > r1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
```

The same in R:

```r
run_threshold <- function(R_ = R, L_ = L) {
  lo <- PI; hi <- 0.999999
  for (i in 1:200) {
    mid <- (lo + hi) / 2
    if (patient_payout(mid, R_, L_) > R1) lo <- mid else hi <- mid
  }
  (lo + hi) / 2
}
```

**Check it.** The bisection and the formula in the *Going further* box
must agree; a test in the repository checks that they do. When two ways
of computing a number agree, a slip in either one is unlikely.

**Try it.** Lower the project's return *R* from $1.50 to $1.30 and run
the program again. What does a depositor who waits receive when no one
panics, and where is the threshold now? (Answer: ${{m0.good_patient_R130}},
and {{m0.fstar_R130}} per cent. A less profitable bank is easier to run.)

## Then and now

Banking crises are not only history. Laeven and Valencia's update,
published in May 2026, finds that systemic banking crises remained
relatively rare from 2020 through 2025, and it notes the banking turmoil
of 2023, notably in the United States and Switzerland.[^m0c2] Module 1
looks at one bank of 2023 beside the Knickerbocker of 1907.

- Using the four things people count on, which ones did the 2023
  turmoil threaten, and which held?
- The database counts *systemic* crises. What would you need to know to
  decide whether a single bank's failure should count?

## How each school reads it

The same run, read by each school. Each reading is a claim the records
could test.

- **Public backstop.** The model shows a way a sound bank can fall to
  fear alone, and a guarantee or a lender of last resort removes that
  way. Whether a given panic happened like that is for the records to
  show. *Prediction:* runs on banks that later proved solvent are rarer
  where depositors are insured.
- **Free banking and private order.** The rules banks work under shape
  both the chance of a run and the harm it does: banks that may branch
  hold varied loans and can move cash among offices, notes redeemable on
  demand discipline issuers, clearinghouses pool reserves, and contracts
  such as suspension clauses limit the damage once fear starts.
  *Prediction:* banking systems whose laws allowed branching, note
  issue and clearing arrangements had fewer and less harmful runs than
  otherwise similar systems that did not.
- **Monetarist.** A run matters most when it shrinks the quantity of
  money, as people swap deposits for cash. *Prediction:* the damage
  tracks the fall in money, and a central bank that replaces the lost
  money limits it.
- **Keynesian.** A run cuts lending, and with it spending and jobs.
  *Prediction:* output falls with lending, and support for spending
  shortens the slump.
- **Austrian.** Credit made unusually cheap relative to voluntary saving
  draws investment into long projects that cannot all be finished; banks
  that funded such projects with deposits payable on demand are exposed
  when that is found out. A run is the last step, not the test.
  *Prediction:* the banks run on in a panic had lent more heavily into
  projects begun when credit was unusually easy relative to saving, and
  those projects later proved impossible to sustain.
- **Public choice.** A guarantee changes who decides which banks
  survive, and officials answer to their own incentives. *Prediction:*
  among banks of like solvency, size and place in the payment system,
  those with closer ties to the officials deciding were more likely to
  be rescued.
- **Modern Monetary Theory.** A government that issues its own currency
  can always make deposits good in that currency; the limit is real
  resources and inflation, and prices can rise where particular goods or
  skills run short before the whole economy is fully employed.
  *Prediction:* the price effect of a guarantee paid in new money
  depends on how much of the economy's capacity is in use, sector by
  sector, not on the sum guaranteed.

**Exercise.** Choose two of these that disagree. Name one record, from
the book or from public data, that could show which prediction held.

## Answers and further reading

The prologue has no review questions; these answers go with the
questions in "On the records".

1. Savings that reach good uses. Bagehot's point is that pooled savings
   can be lent; scattered savings cannot.
2. A few very large losses would pull an average up, so a median shows
   the typical crisis better when losses are spread unevenly. The
   authors' figure shows the whole spread for each group of
   countries.[^m0c3]
3. Any shock that struck at the same time: for example, a fall in the
   prices of a country's exports, a war or a disaster, or a cut in
   government spending. The point is that the crisis and the loss can
   share a cause.
4. Promises that are kept: Eastern banks did not send the balances they
   owed. And shocks that stay small: a problem that began in New York
   closed Oregon's banks, although Portland's depositors, by the
   newspaper's account, had made no run.
5. Promises that are kept, in the sense of payments that clear: in those
   cities a check could not be turned into cash in the usual way. "At
   least" because the count includes only what Andrew could confirm;
   a city that used substitutes and did not tell him is missing, so
   the true number could be higher but not lower.

**Open assignments (no answer printed).**

- Using the model above, find the promised early payment *r* above
  which the bank can be run even when only the early group withdraws.
  Explain what that says about banks that promise too much.
- Write one paragraph for each side of this question: is the fragility
  in the model built into banking, or could a rule remove it at little
  cost?

**Further reading.** The book's prologue and Chapter 1. Bagehot's
*Lombard Street*, chapter 1. The Royal Swedish Academy of Sciences'
press release for the 2022 prize, which explains the Diamond–Dybvig
model in plain words.[^m0a2]

[^m0a]: Royal Swedish Academy of Sciences, press release on the
  Sveriges Riksbank Prize in Economic Sciences in Memory of Alfred
  Nobel 2022, 10 October 2022,
  <https://www.nobelprize.org/prizes/economic-sciences/2022/press-release/>.
[^m0b]: Walter Bagehot, *Lombard Street: A Description of the Money
  Market* (1873; New York: Scribner, 1902), 5–6,
  <https://archive.org/details/lombardstreet00bage>.
[^m0d]: A. Piatt Andrew, "Substitutes for Cash in the Panic of 1907,"
  *Quarterly Journal of Economics* 22 (August 1908): 497, 501–502,
  <https://archive.org/details/sim_quarterly-journal-of-economics_1908-08_22>.
  The book's Chapter 3 tells what he found.
[^m0c]: Luc Laeven and Fabian Valencia, "Systemic Banking Crises
  Database: 1970–2025," IMF Working Paper WP/26/94 (May 2026), 19–20
  and figure 8,
  <https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf>.
[^m0c2]: Laeven and Valencia, "Systemic Banking Crises Database," 20.
[^m0c3]: Laeven and Valencia, "Systemic Banking Crises Database," figure 8.
[^m0a2]: Royal Swedish Academy of Sciences, press release, 10 October 2022.
