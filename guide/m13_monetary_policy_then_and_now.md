# Module 13. Monetary Policy, Then and Now

*With the book's epilogue, "The Institution We Inherited".*

## Learning goals

After this module a reader should be able to:

- tell a tool used at a borrower's request from one used on the central
  bank's own initiative, and measure how much of each the Reserve Banks
  held in 1914 and in 2026;
- name the three laws the epilogue dates, and compare the purposes
  written in 1913 with the goals written in 1977;
- show with a small model why a policy that leans against swings can make
  them larger if it acts late;
- state the epilogue's five positions as predictions that records could
  test.

## The model

### Waiting and acting

Module 12 showed that a discount and a purchase change a Reserve Bank's
balance sheet the same way: each adds to a member bank's reserve
deposit. What differs is who starts it. A discount waits for a member
to bring paper in; a purchase is made on the Reserve Bank's own
judgment. On 18 December 1914 the Board gave the Reserve Banks
authority to buy government bonds "within the limits of prudence, as
they might see fit," so that there would be "ample employment" for their
funds when no one came to borrow.[^m13a]

The first purchases show in the weekly sheet. On 31 December 1914 the
system held ${{m13.investments_1914}} thousand of investments, $50
thousand at New York and $205 thousand at Chicago, against
${{m13.bills_1914}} thousand of bills discounted: {{m13.own_share_1914}}
per cent of what the banks had lent or invested was on their own
initiative.[^m13b] On 16 December 2026, securities held outright and
repurchase agreements were {{m13.own_share_2026}} per cent of the
Reserve Banks' securities and loans; loans to borrowers who came to the
window were ${{m13.loans_2026_b}} billion, {{m13.loans_per_100_2026}}
dollars in every hundred.[^m13c] Between the two dates the central bank
went from waiting to acting.

### Leaning with a lag

The epilogue's box sets the school that would "steady the economy"
against the school that would "follow a rule." Much of their dispute
turns on timing. A small made-up model shows why.

Let output swing up and down in a regular cycle that takes
{{m13.period}} quarters, with swings of size 1 if the central bank does
nothing. The central bank leans against the cycle: it offsets
{{m13.strength}} of the swing it sees. But its action takes effect *L*
quarters after the swing it answers. Running the model forward:

| Lag, quarters | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Size of the swings with policy (the smooth cycle's height) | {{m13.amp_lag0}} | {{m13.amp_lag1}} | {{m13.amp_lag2}} | {{m13.amp_lag3}} | {{m13.amp_lag4}} |

To see how a lag turns help into harm, follow one cycle quarter by
quarter with a lag of {{m13.worked_lag}}. Each quarter, the policy's
effect is minus {{m13.strength}} times the swing {{m13.worked_lag}}
quarters earlier (the cycle ran before quarter 0 too), and output is the
cycle plus that effect:

| Quarter | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| ------------------------ | -----: | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| Cycle without policy | {{m13.q0_cycle}} | {{m13.q1_cycle}} | {{m13.q2_cycle}} | {{m13.q3_cycle}} | {{m13.q4_cycle}} | {{m13.q5_cycle}} | {{m13.q6_cycle}} | {{m13.q7_cycle}} |
| Policy's effect | {{m13.q0_effect}} | {{m13.q1_effect}} | {{m13.q2_effect}} | {{m13.q3_effect}} | {{m13.q4_effect}} | {{m13.q5_effect}} | {{m13.q6_effect}} | {{m13.q7_effect}} |
| Output with policy | {{m13.q0_output}} | {{m13.q1_output}} | {{m13.q2_output}} | {{m13.q3_output}} | {{m13.q4_output}} | {{m13.q5_output}} | {{m13.q6_output}} | {{m13.q7_output}} |

In quarter 1 the economy is already rising, but the policy is still
answering the fall of two quarters before, so it pushes output up
further: {{m13.q1_output}} against {{m13.q1_cycle}} without policy. In
quarter 3 it leans against the rise just as the rise is fading. The
quarters only sample the cycle. The largest output in this table is
{{m13.q_peak_output}}; between the quarters the smooth cycle with
policy reaches {{m13.amp_lag2}}, the size of the swings in the table
above, at moments that fall between two quarters. Over the whole cycle
the policy's effect is as often with the cycle as against it (their
correlation is {{m13.rho_lag2}}; see Work the numbers), so it adds swings
of its own and takes none away.

Acting at once halves the swings. Acting half a cycle late, the policy
pushes in the same direction as the cycle and makes the swings half as
large again. The break-even lag, at which leaning neither helps nor
harms, is {{m13.threshold_lag}} quarters, about {{m13.threshold_share}}
per cent of the cycle. A central bank that cannot act faster than that,
or cannot tell where in the cycle the economy is, adds to the swings it
means to calm.

The model does not settle the dispute. It says what the dispute is
about: how long the lags are, how steady, and how well a central bank
can read the present. Those who favor active policy hold that the
lags can be shortened and the reading improved: policy can act on
forecasts rather than on the swing already seen, and automatic
stabilizers, such as taxes that fall and benefits that rise in a
slump, respond within the quarter without any decision. Those who favor
a rule hold that forecasts are too poor, and the lags too long and too
variable, for judgment to beat a steady rule on average.

::: further
**Going further: the variance of a sum.** Let *x* be output's swing
without policy and *y* the policy's effect, so output with policy is
*x* + *y*. Then

$$\text{Var}(x + y) = \text{Var}(x) + \text{Var}(y) + 2\rho\,\text{sd}(x)\,\text{sd}(y),$$

where $\rho$ is the correlation between the two. Policy makes output
steadier only if $\text{Var}(y) + 2\rho\,\text{sd}(x)\,\text{sd}(y) < 0$.
With $\text{sd}(y) = k\,\text{sd}(x)$ that needs $\rho < -k/2$: here
$\rho <$ {{m13.threshold_rho}}. A policy must be not just opposed to the
cycle but opposed strongly enough to pay for the swings it adds itself.
Milton Friedman set out this argument in 1953 (see Further reading); it
is the formal core of the case for rules.
:::

## On the records

1. **The authority of 18 December.** The Board's report gave its reason
   for allowing purchases: "ample employment" for funds at times when no
   one came to borrow.[^m13d] Which of Chapter 12's two readings, "a
   reserve that waits" or "a regulator that acts," does the reason fit?
2. **Purposes in 1913.** The Act's long title gave its purposes: "to
   furnish an elastic currency, to afford means of rediscounting
   commercial paper, to establish a more effective supervision of banking
   in the United States, and for other purposes." Discount rates were to
   be fixed "with a view of accommodating commerce and business."[^m13e]
   Which of the goals written in 1977, maximum employment, stable prices
   and moderate long-term interest rates, does the law of 1913 name?
3. **The sentence of 1977.** Section 2A, as Congress wrote it in 1977,
   told the Board and the open market committee to "maintain long run
   growth of the monetary and credit aggregates commensurate with the
   economy's long run potential to increase production," so as to promote
   the three goals.[^m13f] Which school's language does the first half
   of that sentence use?
4. **Three laws.** The Banking Act of 1933 added section 12A, with an open
   market committee chosen from the districts. The Banking Act of 1935
   made all seven members of the renamed Board of Governors presidential
   appointees, took the Secretary of the Treasury and the Comptroller of
   the Currency off it by 1 February 1936, and from 1 March 1936 made the
   committee the seven governors and five representatives of the Reserve
   Banks. The act of 1977 added section 2A.[^m13g] For each law, did it
   change who decides, what is decided, or what it is for?

## Work the numbers

**Files.** In `data/`: Module 12's `m12_exhibit_k_weekly.csv`,
`m12_1914_other.csv` and `m12_h41_2026.csv`, and
`m13_policy_2026.csv` (the policy rates of 10 December 2026 and the
inflation goal). Programs: `code/python/policy_tools.py` and
`code/r/policy_tools.R`.

**The idea: timing matters as much as size.** The model's table comes
from a formula, and the programs check it a second way, by running the
model quarter by quarter over {{m13.cycles}} whole cycles and measuring the
swings with a *standard deviation*, the root of the average squared
distance from the mean. Dividing the standard deviation of output with
policy by that without it gives the size of the swings in the table. The
programs also measure the correlation between the cycle and the
policy's effect:

| Lag, quarters | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Swings, by simulation | {{m13.sim_lag0}} | {{m13.sim_lag1}} | {{m13.sim_lag2}} | {{m13.sim_lag3}} | {{m13.sim_lag4}} |
| Correlation, cycle and policy | {{m13.rho_lag0}} | {{m13.rho_lag1}} | {{m13.rho_lag2}} | {{m13.rho_lag3}} | {{m13.rho_lag4}} |

At a lag of 2 quarters the policy's effect is uncorrelated with the cycle,
and it still makes the swings larger: a policy that is merely unrelated
to the cycle adds its own variance. Only a correlation below
{{m13.threshold_rho}} helps.

**The code.** Python:

```python
def simulate(lag, k=STRENGTH, period=PERIOD, quarters=QUARTERS):
    w = 2 * math.pi / period
    cycle = [math.sin(w * t) for t in range(quarters)]
    effect = [-k * math.sin(w * (t - lag)) for t in range(quarters)]
    output = [c + e for c, e in zip(cycle, effect)]
    ...
    return sd(output) / sd(cycle), cov / (sd(cycle) * sd(effect))
```

R:

```r
simulate <- function(lag, k = STRENGTH, period = PERIOD, quarters = QUARTERS) {
  w <- 2 * pi / period
  t <- 0:(quarters - 1)
  cycle <- sin(w * t)
  effect <- -k * sin(w * (t - lag))
  output <- cycle + effect
  ...
}
```

**Check it.** The formula and the simulation agree to nine decimal
places at every lag, and the formula of the Going further box holds
exactly for the simulated series; tests check both. The two banks'
investments of 31 December add to the system's printed
{{m13.investments_1914}} (match: {{m13.investments_parts_ok}}).

**Try it.** Halve the policy's strength, so that it offsets a quarter of
the swing it sees, and run the model again. (Answer: acting at once, the
swings are {{m13.amp_lag0_gentle}}; half a cycle late, {{m13.amp_lag4_gentle}};
the break-even lag lengthens to {{m13.threshold_lag_gentle}} quarters. A
gentler policy gains less when it is on time and loses less when it is
late.)

## Then and now

On 9 December 2026 the Federal Open Market Committee raised its target
range for the federal funds rate by a quarter of a point, to 4 to 4¼ per
cent, by a vote of 12 to 0, and said it would continue to maintain ample
reserves in the banking system.[^m13h] (Module 12 says what *ample*
means, and sets it beside the limited reserves of 1914.) The Board's implementation note
of the same day shows the tools. The Board raised the interest it pays
on reserve balances to {{m13.iorb}} per cent, inside the range. The
committee directed the open market desk at the Federal Reserve Bank of
New York to keep the federal funds rate in the range; to offer
overnight repurchase agreements at {{m13.srp_rate}} per cent and
take overnight reverse repurchase agreements at {{m13.rrp_rate}} per
cent; and to buy Treasury bills when needed to keep reserves ample. The
primary credit rate rose to {{m13.primary_credit}} per cent.[^m13i]

The goals are the law's. Section 2A of the Federal Reserve Act, amended
in 1978, 1988 and 2000, now holds one sentence, the same as the first
sentence of 1977, naming maximum employment, stable prices and moderate
long-term interest rates.[^m13j] The committee has judged that inflation of
{{m13.inflation_goal}} per cent over the longer run, measured by the
price index for personal consumption expenditures, is most consistent
with its mandate.[^m13k]

The kind of model behind such decisions was honored in 2026. On 12
October the Royal Swedish Academy of Sciences awarded the prize in
economic sciences to Robert E. Hall and Michael Woodford "for
microeconomic foundations of macroeconomic stabilisation." In the
Academy's account, the Keynesian models of the 1970s seemed to fail
during the oil crises, and the laureates rebuilt the models on the
forward-looking decisions of households and firms instead of on
statistical links between totals; the Academy wrote that central banks
and governments now use models built on that foundation.[^m13l]

1. In 1914 the Reserve Banks' main price was a discount rate for
   commercial paper, set "with a view of accommodating commerce and
   business." In 2026 it is a target range for a rate at which banks lend
   to each other, held in place by rates the Federal Reserve pays and
   charges. What changed in what the rate is for?
2. The committee's target is a range, and the rates it pays and charges
   sit at or inside its edges. Why might a central bank that wants a
   market rate inside a range set its own rates at the edges?
3. The goal for inflation is a number the committee chose, not one
   written in the law. Using the epilogue's normative question, give one
   argument for writing such a number into law and one against.
4. The Academy credits the laureates' models with reviving
   stabilisation policy. Using the lag model above, what would the
   school that would "follow a rule" want to see before agreeing that
   judgment now does better than a rule?

## How each school reads it

The epilogue's box gives five positions. Here they are in the box's
order, each set beside the schools page:

- **Keynesian.** Spending can fall short of what the economy could
  produce, and a central bank should lean against slumps and booms with
  its judgment, acting on forecasts and alongside automatic stabilizers
  in the budget. Uncertainty can raise the demand for liquidity and
  weaken investment, so easing works only as far as those respond.
  *Prediction:* where demand was clearly deficient, early easing
  shortened the downturn, more so where forecasts were good.
- **Monetarist.** Judgment acts with lags that are long, uncertain and
  changing, so even well-meant action can add to the swings it means to
  calm (the lag model above). Well-timed judgment can calm them; the
  claim is that a steady, announced rate of money growth does better on
  average. *Prediction:* the worst slumps follow large monetary
  disturbances: falls in money relative to the demand to hold it,
  including failures to meet a sharp rise in that demand.
- **Austrian.** Sustained credit expansion by a central bank can hold
  borrowing rates below the level consistent with voluntary saving; it
  draws investment into a pattern of long-lived projects that cannot all
  be completed or kept up, and the boom ends when that is found out.
  *Prediction:* in busts attributed to credit-driven malinvestment,
  credit expansion had pushed borrowing rates below levels consistent
  with saving and induced investment that could not all be sustained
  when financing conditions changed; booms financed from saving end
  without a comparable bust.
- **Public choice.** Officials at a central bank
  answer to their own incentives and to whoever can reward or punish
  them, so the rules that govern the bank matter as much as its theory.
  *Prediction:* changes in who can reward or punish the bank's officials,
  or in the rules they decide by, are followed by changes in policy that
  the bank's stated goals alone do not explain.
- **Modern Monetary Theory.** For the issuer of a currency that floats
  and is not convertible, the limit on spending is real resources and
  inflation, not tax revenue. Fiscal policy should aim at full
  employment within those limits, adjusting spending and taxes when
  resources or prices bind; many of the school's writers propose a
  public job guarantee as an anchor for both employment and prices.
  *Prediction:* when public spending, given taxes and other demand,
  presses on the labor and materials available, prices rise broadly and
  persist; bottlenecks in particular sectors can start rises before the
  economy as a whole reaches full capacity, so each rise is traced to
  its source.

Two schools of the guide are not in the box, because the epilogue's
question is how to use the tools, not whether to have them:

- **Public backstop.** Whatever else it does, the central bank must stand
  ready to lend in a panic. *Prediction:* crises after 1914 were shorter
  where the Reserve Banks lent early and freely.
- **Free banking and private order.** Much of what the central bank does
  could be done by banks and clearing houses under better rules, and its
  discretion is itself a source of risk. *Prediction:* in the crises
  after 1914, countries with large branch banks, such as Canada (Module
  4), had fewer bank failures than the United States.

**Exercise.** Take the Keynesian and monetarist readings and the lag
model above. Name a record that would show how long the lag between a
change in policy and a change in output actually was, and say what each
reading needs the answer to be.

## Answers and further reading

**"On the records".** (1) "A regulator that acts", in a balanced sense:
the Board said a Reserve Bank's resources should not lie idle, nor
should all of them be in use all the time; a considerable part should
normally be kept invested, even when no member asked, so that the bank
was always in the market.[^m13m] That is the Board's view of Chapter
12. (2) None of them by name. The law of 1913 named an elastic
currency, rediscounting, the supervision of banking, and rates set to
accommodate commerce and business. Its purposes were about the working
of banks and credit; the goals of 1977 are about the whole economy. (3)
The monetarist school's: growth of the money and credit aggregates in
line with the economy's potential to produce is the language of a
money-growth rule. The section stopped short of one, though: it also
said that nothing in it required the ranges to be met if the Board and
the committee judged that, because of changing conditions, they could
not or should not be. (4) 1933: who decides, by creating a committee for open market
operations. 1935: who decides again, by making the Board wholly
appointed, removing the two Treasury officers and fixing the committee's
membership. 1977: what it is for, by naming goals, and to whom it
answers, by requiring the Board to consult Congress twice a year.

**The epilogue's review questions.**

1. Government bonds, within the limits of prudence, as the Reserve Banks
   saw fit; rules for buying the warrants and revenue bonds of states and
   cities followed, and rules for buying acceptances were drafted. A
   Reserve Bank pays for a bond by adding to the seller's bank's reserve
   deposit, so the purchase adds reserves, as a discount does.
2. The Banking Act of 1933: section 12A and an open market committee
   chosen from the districts. The Banking Act of 1935: the Board of
   Governors, all seven members appointed, without the Secretary of the
   Treasury and the Comptroller; and a committee of the seven governors
   and five Reserve Bank representatives. The Federal Reserve Reform Act
   of 1977: section 2A, with its three goals and consultation with
   Congress twice a year.
3. For example: Keynesian, the dates of the Federal Reserve's first
   easing in each downturn set beside the downturn's length;
   monetarist, the quantity of money before and during the depression of
   the 1930s; Austrian, bank credit beside saving before busts and before
   booms that saving paid for; public choice, the Federal Reserve's
   decisions set beside the dates and pressures of elections or of
   Treasury borrowing; Modern Monetary Theory, prices and shortages in
   particular industries set beside idle labor and capacity as spending
   rose.
4. Supports: the Board, of public officials, could review and determine
   discount rates and appointed three of each Reserve Bank's nine
   directors, and earnings above the capped dividend went to the United
   States. Cuts against: the member banks owned all the stock and elected
   six of the nine directors.
5. *(normative)* No single answer. A good answer names what a written goal
   gives (a standard to judge the bank by, and a check on its power) and
   what it gives up (room to respond to the unforeseen), and marks which
   parts evidence could test, such as whether goals written in law
   changed what the bank did, and which rest on values.

**Open assignments (no answer printed).**

- Using the Board's annual reports for 1915 to 1917, follow the Reserve
  Banks' investments (bonds, warrants and acceptances) beside their bills
  discounted. When did purchases first exceed discounts?
- Choose one recession dated by the National Bureau of Economic Research.
  Find when the Federal Open Market Committee first eased, and when
  output turned up. Put the lag you find into the model and say what it
  predicts.

**Further reading.** The book's epilogue and its page "From 1914 to
Today". Federal Reserve Board, *First Annual Report* (1914), pp. 16–18.
The Banking Acts of 1933 and 1935 and the Federal Reserve Reform Act of
1977. Milton Friedman, "The Effects of a
Full-Employment Policy on Economic Stability: A Formal Analysis," in
*Essays in Positive Economics* (1953). For each school, the
readings on the page "Schools of Thought on Money and Banking".

[^m13a]: Federal Reserve Board, *First Annual Report* (1914), printed p.
  16,
  <https://fraser.stlouisfed.org/files/docs/publications/arfr/1910s/arfr_1914.pdf>.
[^m13b]: Same report, Exhibit K, printed p. 196, "Investments, Dec. 31".
[^m13c]: Board of Governors, H.4.1, release of 17 December 2026, table 5,
  for Wednesday, 16 December 2026, read 20 December 2026,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>.
[^m13d]: *First Annual Report*, printed p. 16.
[^m13m]: *First Annual Report*, printed p. 18.
[^m13e]: *Federal Reserve Act*, Public Law 43 (23 December 1913), title,
  <https://fraser.stlouisfed.org/files/docs/historical/fr_act/1913_fedresact_publiclaw43.pdf>;
  § 14(d), as quoted in the *First Annual Report*, printed p. 10.
[^m13f]: *Federal Reserve Reform Act of 1977*, Pub. L. 95-188, § 202, 91
  Stat. 1387,
  <https://www.govinfo.gov/content/pkg/STATUTE-91/pdf/STATUTE-91-Pg1387.pdf>.
[^m13g]: *Banking Act of 1933*, 16 June 1933, § 8, 48 Stat. 168,
  <https://www.govinfo.gov/content/pkg/STATUTE-48/pdf/STATUTE-48-Pg162-2.pdf>;
  *Banking Act of 1935*, 23 August 1935, §§ 203 and 205, 49 Stat.
  704–706,
  <https://www.govinfo.gov/content/pkg/STATUTE-49/pdf/STATUTE-49-Pg684.pdf>;
  and the act of 1977 above.
[^m13h]: Board of Governors, "Federal Reserve issues FOMC statement," 9
  December 2026, read 20 December 2026,
  <https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm>.
[^m13i]: Board of Governors, "Implementation Note issued December 9,
  2026," read 20 December 2026,
  <https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a1.htm>.
[^m13j]: Board of Governors, "Section 2A. Monetary policy objectives,"
  Federal Reserve Act, page last updated 13 February 2017, read 20
  December 2026,
  <https://www.federalreserve.gov/aboutthefed/section2a.htm>.
[^m13k]: Board of Governors, "Why does the Federal Reserve aim for
  inflation of 2 percent over the longer run?," FAQ, page last updated 22
  August 2025, read 20 December 2026,
  <https://www.federalreserve.gov/faqs/economy_14400.htm>.

[^m13l]: Royal Swedish Academy of Sciences, press release, Prize in
  Economic Sciences 2026, 12 October 2026, read 20 December 2026,
  <https://www.nobelprize.org/prizes/economic-sciences/2026/press-release/>.