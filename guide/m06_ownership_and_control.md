# Module 6. Ownership and Control

*With the book's Chapter 6, "Whose Bank Would It Be?"*

## Learning goals

After this module a reader should be able to:

- separate cash-flow rights from control rights, and name the residual
  claimant of a Federal Reserve Bank in 1913;
- trace one year's earnings through the House bill, the Senate bill and
  the law, and reproduce the House committee's own example;
- explain the principal–agent problem in a bank owned by the banks that
  use it;
- compare what member banks were paid in 1913 with what they are paid
  today.

## The model

### Two bundles of rights

Chapter 6's *Economics* box splits ownership into two bundles.
*Cash-flow rights* are claims on the money a firm makes; *control
rights* are the say in how it is run. Under the Act of 1913:

| | Member banks | The United States |
| --- | --- | --- |
| Cash-flow rights | A dividend of 6 per cent a year on paid-in stock, cumulative, and no more | Everything above the dividend, after half went to the surplus, as a franchise tax; whatever was left if a Reserve Bank closed |
| Control rights | All the voting stock; they elected six of each Reserve Bank's nine directors | The Board of seven, appointed or sitting by office, with powers over the whole system; three directors at each Reserve Bank |

Follow one made-up year under the law. On {{m6.capital}} of capital
the Reserve Banks earn {{m6.earnings}}. The member banks' dividend comes
first, {{m6.law_dividend}}; half of what remains, {{m6.law_surplus}},
goes to surplus; the other {{m6.law_us}} goes to the United States. The
*residual claimant*, the one who takes what is left after everyone else
is paid, was the United States, which took the rest as a franchise
tax.[^m6a] That is a statement
about who received the leftover earnings under the law, not about who
benefited from the Reserve Banks' work.

### One rule, three versions

The House bill, the Senate bill and the law each divided a Reserve
Bank's earnings differently. The House committee worked an example: a
capital of {{m6.capital}} earning 9 per cent, roughly the rate it took
for national banks, brings in {{m6.earnings}} a year.[^m6b] Run that year through each version:

| Where the {{m6.earnings}} goes | House bill | Senate bill | The law |
| --- | ---: | ---: | ---: |
| Dividend to member banks | {{m6.house_dividend}} | {{m6.senate_dividend}} | {{m6.law_dividend}} |
| Surplus fund | {{m6.house_surplus}} | {{m6.senate_surplus}} | {{m6.law_surplus}} |
| The United States | {{m6.house_us}} | {{m6.senate_us}} | {{m6.law_us}} |
| Member banks, by their balances | {{m6.house_banks}} | {{m6.senate_banks}} | {{m6.law_banks}} |
| A fund for depositors of failed banks | {{m6.house_depositors}} | {{m6.senate_depositors}} | {{m6.law_depositors}} |

Once the surplus fund is full, nothing more goes into it, and the whole
excess is divided. Then the next dollar of earnings goes 60 cents to the
United States and 40 cents to member banks under the House bill; half to
the United States as a tax and half to the United States as trustee for
depositors under the Senate bill; and all of it to the United States
under the law. However much its Reserve Bank earned, a member bank's
dividend stayed capped; only the House bill would have paid it more for
keeping larger balances.

::: further
**Going further: the agent's temptation.** Suppose a Reserve Bank lends
its member banks $10,000,000 for a year and its directors cut the rate
by one percentage point. The members save {{m6.rate_cut_saving}}. Once
the dividend is paid and the surplus is full, the Reserve Bank's earnings
fall by the same amount. Under the law, the United States bears all of
it: the franchise tax falls by {{m6.rate_cut_law_us_loss}}. Under the
House bill, the United States would have lost {{m6.rate_cut_house_us_loss}}
and the members' 40 per cent share would have fallen too, leaving them
{{m6.rate_cut_house_banks_net}} better off. Either way the members gain:
a capped dividend limits what members can take *out* of the bank, not
what they can get *from* it. That is the principal–agent problem the
book's box describes, with the public as principal and directors elected
by the members as agents.
:::

## On the records

1. **The $180.** The book's lesson takes a bank with $100,000 of
   capital and surplus and $3,000 paid in. What is its largest dividend
   under each version? Under which version could it get more by keeping
   larger balances with its Reserve Bank?
2. **Which right?** The Glass committee's first objection to the Aldrich
   bill was its lack of public control; its second, a tendency to throw
   voting control to the larger banks.[^m6d] Is each about cash-flow
   rights or control rights?
3. **Check the committee.** Redo the House committee's example: $9,000,000
   of earnings, a 5 per cent dividend on $100,000,000, half the rest to
   the surplus, and the last part split 60 and 40. Does your answer match
   the report's $1,200,000 and $800,000?
4. **Three readings, one clause.** The majority saw a cooperative; five
   members saw banks forced to buy stock; Lindbergh saw a private
   monopoly.[^m6e] For each reading, is the stock mainly a claim on benefits, a
   cost, or a grant of control?

## Work the numbers

**Files.** In `data/`: `m06_earnings_rules.csv`. Programs:
`code/python/ownership.py` and `code/r/ownership.R`.

**The idea: a counterfactual by rule.** To see what a rule did, run the
same numbers through the rules that were proposed and rejected. Each row
of the data file is one version of section 7: its dividend, its surplus
cap and how it divided the rest. The program applies each to the same
year's earnings. Before trusting the program, make it reproduce a worked
example from the source: the House committee's $5,000,000, $2,000,000,
$1,200,000 and $800,000. A test in the repository checks that it does,
and that every version accounts for every dollar.

**The code.** Python:

```python
def split(version, earnings, capital=CAPITAL, surplus_full=False):
    r = RULES[version]
    dividend = min(earnings, capital * r["dividend_pct"] / 100)
    rest = earnings - dividend
    to_surplus = 0.0 if surplus_full else rest * r["surplus_share_pct"] / 100
    remainder = rest - to_surplus
    ...
```

R:

```r
split_earnings <- function(v, earnings, capital = CAPITAL, surplus_full = FALSE) {
  dividend <- min(earnings, capital * pct_of(v, "dividend_pct"))
  rest <- earnings - dividend
  to_surplus <- if (surplus_full) 0 else rest * pct_of(v, "surplus_share_pct")
  ...
}
```

**Try it.** Raise the earning rate from 9 to 12 per cent and run the
program again. What does the United States get under the law, and what
do the United States and the member banks (by their balances) get under
the House bill, and how much more is each than at 9 per cent?

| At 12 per cent | Amount | More than at 9 per cent |
| ---------------------------------------------- | ---------------: | ---------------------: |
| The law: the United States | {{m6.try12_law_us}} | {{m6.try12_law_us_more}} |
| The House bill: the United States | {{m6.try12_house_us}} | {{m6.try12_house_us_more}} |
| The House bill: member banks, by their balances | {{m6.try12_house_banks}} | {{m6.try12_house_banks_more}} |

(The higher the earnings, the more the House's balance-sharing would
have been worth to the banks.)

## Then and now

Section 7 still divides the Reserve Banks' earnings, and the Board
prints its current text. Since an amendment of 4 December 2015, a member
bank with more than $10 billion of total consolidated assets receives a
dividend of the smaller of 6 per cent and the high yield of the 10-year
Treasury note at the last auction before the dividend is paid; smaller
members still receive 6 per cent. The dividend is still cumulative, and
the Board adjusts the $10 billion line each year for inflation. Instead
of half the earnings going to surplus until it reached 40 per cent of
paid-in stock, the surplus of all the Reserve Banks together is now
capped at a fixed sum, cut by a law of 2021 to $6,785,000,000, and
anything above it goes to the Treasury. The clause of 1913 that gives
the United States whatever surplus is left if a Reserve Bank is
dissolved has never been amended.[^m6c]

1. Who is the residual claimant of a Reserve Bank today?
2. Large member banks now earn less on their Reserve Bank stock when the
   10-year Treasury yield is below 6 per cent. Which theory of Module 5
   would predict that change, and what would the other say?
3. The book's normative question was whether banks made to provide a
   public bank's capital should elect its directors. Does a lower
   dividend change your answer? Why or why not?

## How each school reads it

- **Public backstop.** The Reserve Banks were public bodies with bank
  shareholders; what matters is whether their credit reached solvent
  banks in a strain, quickly and on fair terms, whoever owned the stock.
  *Prediction:* in the strains after 1914, otherwise similar member
  banks got Reserve Bank credit with like speed and on like terms,
  whatever their district's directors preferred.
- **Free banking and private order.** National banks had to join or give
  up their charters, and the new body held public powers, the issue of
  Federal reserve notes among them. That is not a cooperative the banks
  chose; it is a public privilege with bank shareholders. The
  clearinghouses had shown how banks cooperate when they are free to
  choose (Module 3). *Prediction:* banks free to stay out, the state
  banks and trust companies, joined slowly (Module 12 counts them).
- **Monetarist.** Who owned the stock mattered less than the rules for
  the quantity of money. *Prediction:* the earnings rule made little
  difference to how much the Reserve Banks lent.
- **Keynesian.** What matters in a slump is whether credit and spending
  are kept up. A capped return to shareholders leaves a Reserve Bank
  freer to do that, though governance alone does not decide it.
  *Prediction:* in the strains after 1914, Reserve Bank credit helped
  keep total credit and spending up, compared with a fair comparison
  such as similar banks or regions with less access to it.
- **Austrian.** Bank-owned lenders backed by public power can keep
  credit cheaper than voluntary saving would. *Prediction:* where
  Reserve Bank credit was cheapest relative to a rate consistent with
  saving, member banks' lending grew most and shifted toward long-lived
  projects that later proved impossible to sustain.
- **Public choice.** Directors elected by members serve members.
  *Prediction:* where member-elected directors dominated, discount rates
  were set below what the Board preferred.
- **Modern Monetary Theory.** For money, the Reserve Banks and the
  Treasury are parts of one public sector: the franchise tax sent the
  earnings above a capped dividend to the Treasury, and the notes the
  Reserve Banks issued were obligations of the United States (Module 7).
  *Prediction:* in the combined accounts of the Treasury and the Reserve
  Banks, interest the Treasury pays on securities the Reserve Banks hold
  comes back to it, less costs and the dividend.

**Exercise.** The public-choice reading predicts that member-elected
directors set discount rates below what the Board preferred. Name the
record, from Chapter 6's verdict, that would test it, and say what the
public-backstop reading would want to know about the same months
instead.

## Answers and further reading

**"On the records".** (1) The paid-in $3,000 earns the dividend:
{{m6.house_small_dividend}} a year at 5 per cent under the House bill,
{{m6.senate_small_dividend}} at 6 per cent under the Senate bill and
{{m6.law_small_dividend}} under the law. Only the House bill, with its 40
per cent of the excess paid by balances, would have paid more for larger
balances. (2) The
first is about control rights (public control); the second is about
control rights too (voting control). Neither is about the dividend,
which shows where the fight was. (3) $9,000,000 − $5,000,000 =
$4,000,000; half, $2,000,000, to the surplus; the last $2,000,000 split
{{m6.house_us}} and {{m6.house_banks}}. It matches. (4) The majority: a
shared claim on the benefits, for the community and for the banks. The
five: a cost, imposed on pain of losing a charter. Lindbergh: control,
of the money and credit of the nation.

**Chapter 6's review questions.**

1. Morgan meant gold; Untermyer meant the power to decide who got
   credit.[^m6f] Morgan's "No, sir; not always," to whether those who control
   credit control money, is true in his sense and false in Untermyer's.
2. It conceded that it would be absurd to suggest any set of men could
   corral the bulk of the nation's wealth. It still claimed that a group
   could dictate the credits extended or withheld from the most
   important enterprises. It said it lacked data from the banks.[^m6g]
3. Cash-flow rights: member banks held a capped, cumulative 6 per cent
   dividend; the United States held the earnings above it after the
   surplus, as a franchise tax, and what was left if a Reserve Bank
   closed. Control rights: only member banks' stock voted, and they
   elected six of nine directors at each Reserve Bank; the Board, which
   the banks did not elect, held the powers that reached across the
   system and appointed three directors at each bank.
4. It would have paid member banks more the larger their average
   balances, so each bank would have had a reason to keep more money at
   its Reserve Bank. The law dropped the share and the reason with it.
5. *(normative)* No single answer. A good answer chooses, gives
   reasons, and marks which parts evidence could test (for example,
   whether member-elected directors set terms that favored members) and
   which rest on values (for example, whether those who supply a public
   body's capital deserve a say in it).

**Open assignments (no answer printed).**

- Find the returns of the first elections of Reserve Bank directors in
  1914 for one district. Which banks' candidates won in each group?
- A large member bank holds $100 million of paid-in Reserve Bank stock.
  Look up the high yield at the most recent auction of 10-year Treasury
  notes and work out its dividend under today's section 7, and under the
  rule of 1913.

**Further reading.** The book's Chapter 6. House Report No. 69 (1913),
pp. 10–11 and 36–39. The conference report, House Report No. 163 (1913),
p. 51. The Pujo report, House Report No. 1593 (1913), pp. 129–130. The
Board's page for section 7 of the Federal Reserve Act.

[^m6a]: *Federal Reserve Act*, Public Law 43 (23 December 1913), §§ 2,
  4, 7 and 10, printed pp. 2–9, 38 Stat. 251–260,
  <https://fraser.stlouisfed.org/files/docs/historical/fr_act/1913_fedresact_publiclaw43.pdf>.
  The book's Chapter 6.
[^m6b]: House Committee on Banking and Currency, *Changes in the Banking
  and Currency System of the United States*, House Report No. 69 (9
  September 1913), printed pp. 37–38 and, for the bill's § 7, pp.
  115–116,
  <https://fraser.stlouisfed.org/title/changes-banking-currency-system-united-states-394>;
  for the Senate column, House Report No. 163 (22 December 1913), printed
  p. 51.
[^m6c]: Board of Governors of the Federal Reserve System, "Section 7.
  Division of Earnings," page last updated 17 January 2023, read 19
  December 2026,
  <https://www.federalreserve.gov/aboutthefed/section7.htm>, citing the
  amendments of 4 December 2015 (129 Stat. 1312, 1739–40) and 1 January
  2021 (Pub. L. 116–283, 134 Stat. 4633).
[^m6d]: House Report No. 69, printed pp. 10–11.
[^m6e]: House Report No. 69, printed p. 17 (the majority); "Views of the
  Minority," printed pp. 133–134 (the five); Lindbergh's "Minority
  Views," printed p. 135.
[^m6f]: *Money Trust Investigation*, hearings before a subcommittee of
  the House Committee on Banking and Currency, part 15 (19 December
  1912), printed pp. 1081–1082,
  <https://fraser.stlouisfed.org/title/money-trust-investigation-80/part-15-23671>.
[^m6g]: *Report of the Committee Appointed Pursuant to House Resolutions
  429 and 504 to Investigate the Concentration of Control of Money and
  Credit*, House Report No. 1593 (28 February 1913), printed pp. 129–130,
  <https://fraser.stlouisfed.org/title/report-committee-appointed-pursuant-house-resolutions-429-504-investigate-concentration-control-money-credit-1329>.
