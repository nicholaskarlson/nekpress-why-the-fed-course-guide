# Module 4. What a Central Bank Does

*With the book's Chapter 4, "Congress Sends Investigators".*

## Learning goals

After this module a reader should be able to:

- name the four jobs of a central bank, and say who, if anyone, did each
  in the United States in 1907;
- price a rediscount, and explain how a central bank's rate works as the
  price of its money;
- explain why raising the bank rate drew gold from abroad;
- say what a before-and-after comparison can and cannot show, using the
  Bank of England's own figures for 1907.

## The model

### Four jobs

Chapter 4's *Economics* box names four jobs a central bank did in 1908,
as now. Set beside them what the United States had in 1907:

| Job | Bank of England, 1907 | United States, 1907 |
| --- | --- | --- |
| Holds the reserve: a bankers' bank | Other banks kept balances with it | Reserves scattered up a pyramid of correspondents (Module 2) |
| Issues notes | Its own notes | National bank notes, whose volume, the commission found, depended largely on the amount and price of United States bonds; from 1908, emergency notes if the Secretary of the Treasury approved |
| Lends in a crisis | Ready to discount good bills "for its customers or for the market" | Clearinghouse certificates among members (Module 3); Treasury deposits (Chapter 1) |
| Sets a price for its money | The bank rate, set by its directors each week | No single rate; call money reached 70 per cent a year in October 1907 (Chapter 1) |

The Bank of England did all four from one place. In the United States
some were done in part, by several bodies, and no one body did all four.
Whether doing them from one place is what made the difference is the
question this module's figures cannot settle alone (Work the
numbers).[^m4a]

### A rediscount, priced

A *rediscount* turns a bank's good loan into cash. Take a made-up
country bank that lends a customer {{m4.face}} on a bill due in three
months, at 6 per cent a year. It pays the customer {{m4.to_customer}}:
the face less three months' interest: {{m4.face}} × 6 per cent × 3/12
taken off the face. Suppose the bank needs cash at once, on the day it
made the loan, so that all three months still remain. It can sell the
bill to a central bank, which pays the face less three months' interest
at *its* rate: {{m4.face}} × the rate × 3/12 taken off.

| The central bank's rate | It pays the country bank | The country bank's gain or loss |
| --- | ---: | ---: |
| 5 per cent, a calm year (made up) | {{m4.calm}} | gains {{m4.calm_gain}} |
| 7 per cent, the Bank of England's rate from 7 November 1907 | {{m4.panic}} | loses {{m4.panic_loss}} |

At 5 per cent the country bank earns a little by rediscounting; at 7
per cent rediscounting costs it money, and it will do so only if it
needs the cash.
That is how the bank rate works as the price of a central bank's money,
and why Bagehot's high rate in a panic sorts the banks that need cash
from those that merely want it.

### Why a higher rate draws gold

The Bank of England told the commission that it raised its rate to
keep gold from leaving the country or to draw gold in.[^m4b] Take a made-up
lender with £100,000 who can lend for three months in London or in
another money market at 4 per cent a year. Moving the money to London
means shipping and insuring gold, at a made-up cost of half of one per
cent of the sum: £{{m4.ship_cost}}. A second made-up assumption keeps
the table simple: that the lender earns the Bank's own rate in London.
Market rates in London need not equal the Bank's rate, so in a fuller
version the extra interest depends on how far the Bank's rate pulled
market rates up with it.

| London's rate (assumed equal to the bank rate) | Extra interest from lending in London for three months | Worth moving the gold? |
| ---: | ---: | --- |
| 4½ per cent | £{{m4.extra_45}} | no: less than the £{{m4.ship_cost}} it costs |
| 7 per cent | £{{m4.extra_70}} | yes |

The same holds the other way: at a high enough rate in London, gold
that would have left stays.

::: further
**Going further: the gold point.** Let *r*~L~ be London's rate, *r*~F~ the
rate abroad, *t* the length of the loan in years, and *c* the cost of
moving the gold as a share of the sum. Moving pays when

$$(r_L - r_F)\,t > c, \qquad\text{that is,}\qquad r_L - r_F > \frac{c}{t}.$$

With *c* = 0.005 and *t* = 0.25, London's rate must exceed the foreign
rate by more than {{m4.breakeven_gap}} percentage points. A shorter loan
needs a wider gap, which is one reason the rate had to stay high to stay
*effective*, in the Bank's word.
:::

## On the records

The Bank of England's printed answer to the commission gives dates and
figures for the autumn of 1907. The table gives its gold in millions of
pounds.[^m4c]

| Date | Bank rate | Gold (bullion) held | Reserve as a share of deposits |
| --- | ---: | ---: | ---: |
| 15 August 1907 | 4½ per cent | | |
| 31 October | 5½ | £{{m4.gold_oct31_m}} million | 39.9 per cent |
| 4 November | 6 | | |
| 7 November | 7 | £{{m4.gold_nov07_m}} million | 35.2 per cent |
| 11 December | | £{{m4.gold_dec11_m}} million | 47 per cent |
| End of January 1908 | 4 (reduced "gradually") | £{{m4.gold_jan_end_m}} million | 56.6 per cent |

A London cable of 23 January 1908, printed in a newspaper two days
later, also gives the rate as 4 per cent, the third cut since 1
January.[^m4g]

1. What happened to the Bank's gold in the week after its first increase
   of the rate? What happened in the five weeks after 7 November?
2. The Bank said that from 7 November the inflow of gold was greater
   than the outflow, "thus demonstrating the power of an effective
   increase of rate." What kind of claim is that: a description, an
   explanation or a prediction?
3. The commission chose England, France and Germany because their
   conditions "most closely resemble our own." Name one way each
   differed from the United States besides having a central bank.
4. Lindbergh and the commission told two causal stories about the same
   panic (Chapter 4). Name a record that could test each.

## Work the numbers

**Files.** In `data/`: `m04_boe_1907.csv`. Programs:
`code/python/central_bank.py` and `code/r/central_bank.R`.

**The idea: before and after is not cause.** A before-and-after
comparison shows what changed. It shows a cause only if nothing else
that matters changed at the same time. Here are the Bank's own figures,
worked:

- From 31 October, when the rate went from 4½ to 5½ per cent, to 7
  November, while it rose twice more, to 7 per cent, the Bank's gold *fell* by £{{m4.fall_m}} million,
  {{m4.fall_pct}} per cent.
- In the {{m4.days_dec}} days from 7 November to 11 December it rose by
  £{{m4.rise_dec_m}} million, {{m4.rise_dec_pct}} per cent, or about
  £{{m4.per_week_m}} million a week.
- By the end of January it was £{{m4.rise_jan_m}} million above its low,
  {{m4.rise_jan_pct}} per cent, and the reserve's share of deposits had
  risen by {{m4.proportion_rise}} points.

The figures fit the Bank's account: the gold came back after the rate
reached 7 per cent. They do not by themselves show that the rate brought
it back. Other things were changing in the same weeks: in New York,
loan certificates and a premium on cash lasted until late December
(Module 3). A careful reader asks what else changed between the two
dates, as Chapter 12 asks of the Board's account of 1914.

**The code.** Python reads the file row by row, because each row holds
several figures:

```python
BOE = {row["key"]: row for row in load_rows("m04_boe_1907.csv")}
fall = bullion("oct31") - bullion("nov07")
days = (date("dec11") - date("nov07")).days
```

R:

```r
boe <- load_rows(root, "m04_boe_1907.csv")
rownames(boe) <- boe$key
fall <- bullion("oct31") - bullion("nov07")
days <- as.numeric(day("dec11") - day("nov07"))
```

**Check it.** The rate stood at 4½ per cent from 15 August to 31 October:
the programs count {{m4.days_at_45}} days. The Bank's answer gives the
gold on four dates only, so the programs never fill in a figure the
Bank did not print; the blank cells in the table stay blank.

**Try it.** Compare the end of January with 31 October instead of with
7 November. By what share had the gold grown? (Answer:
{{m4.oct_to_jan_pct}} per cent. The choice of starting date changes the
size of the effect, which is why a before-and-after claim should say
which dates it compares.)

## Then and now

The Bank of England began, by its own account, as a private bank founded
in 1694 to act as banker to the government. In 1910 it told the
commission that the government had no voice in its management and owned
none of its stock.[^m4d] It was nationalised in 1946: owned since then
by the government, which gained the power to appoint its governors and
directors and to issue it directions, a power the Bank says has never
been used.[^m4e] Today a Monetary Policy Committee of nine members sets
Bank Rate eight times a year, to keep inflation at a 2 per cent target
that the government sets. Bank Rate is now the interest the Bank pays
on money that banks and other eligible firms leave with it overnight.
On 17 December 2026 the committee kept it at 4 per cent, the level it
had set on 5 November.[^m4f]

1. In 1907 the bank rate was raised to stop gold leaving. Today it is set
   to hit an inflation target. What changed in what the rate is for?
2. In 1907 the bank rate was the price at which the Bank *lent*; today
   Bank Rate is the rate it *pays* on deposits. What does that change
   suggest about how a central bank now steers interest rates?
3. Chapter 4 asks who should control a nation's reserve. The Bank of
   England went from private owners to public ownership with a committee
   that decides the rate. Name one gain and one risk of each
   arrangement.

## How each school reads it

The same autumn of 1907 in London, read by each school.

- **Public backstop.** On this reading, one reserve and a lender ready
  to discount good bills are what calmed London, though the
  before-and-after figures in Work the numbers cannot by themselves show
  that they caused the calm. *Prediction:* countries
  with such a bank had fewer and shorter suspensions of payment (the
  book's Chapter 4 box).
- **Free banking and private order.** London had other advantages:
  a few large banks with many branches and a deep market for bills.
  *Prediction:* a country with large branch banks and no central bank,
  such as Canada, came through 1907 about as well.
- **Monetarist.** Under the gold standard, the Bank's rate served the
  gold reserve; what matters for spending is how gold flows, the Bank's
  reserve and bank deposits together changed the quantity of money
  relative to the demand for it. *Prediction:* any slowing of British
  spending after November 1907 followed a fall in money relative to the
  demand for it, traced through gold, the Bank's reserve and bank
  deposits.
- **Keynesian.** A 7 per cent rate to defend gold raised the cost of
  borrowing for trade at home. *Prediction:* British trade and output
  slowed in the months after November 1907.
- **Austrian.** Lending to a sound bank in a panic, at a high rate and
  on good security, is not the danger. The danger is that a lender
  standing behind the banks comes to keep credit cheap in ordinary
  times, below the rate that voluntary saving would set, and draws
  investment into long projects that cannot all be finished.
  *Prediction:* after such backing became expected, interest rates in
  ordinary times fell below their earlier relation to saving,
  investment shifted toward long-lived projects, and many of those
  projects were later abandoned or left unfinished.
- **Public choice.** Concentrating a country's reserve concentrates
  power. *Prediction:* the central bank's choices favored the largest
  banks and cities (the book's Chapter 4 box).
- **Modern Monetary Theory.** The Bank's rate was tied to defending
  gold; a currency not tied to gold has no such constraint.
  *Prediction:* after convertibility ended, the rate no longer had to
  rise to stop a drain of gold.

**Exercise.** Take the first two readings. Say what you would compare
between Britain and Canada in the autumn of 1907, and what else you
would need to hold equal.

## Answers and further reading

**"On the records".** (1) It fell by £{{m4.fall_m}} million in the week
to 7 November, as the rate rose; it then rose by £{{m4.rise_dec_m}}
million in the next {{m4.days_dec}} days. (2) An explanation: it names a
cause (the rate) for a change (the inflow). The Bank's figures are
consistent with it, but the Bank is describing its own action, and
other things changed in the same weeks. (3) Any one for each, for
example: England far smaller, with its money market centered in London
(Chapter 4); for France and Germany, their own banking laws, and how much
of their banking was done by a few large banks. A census and the countries' banking returns would check
size and structure. (4) For the commission's story, records of where
the reserves were and how they moved in October 1907 (Chapters 2 and
3). For Lindbergh's, records of who profited from the panic and how:
the accounts of the banks and firms he blamed.

**Chapter 4's review questions.**

1. By its account, it raised its rate to 6 per cent on 4 November (the
   governor, acting on his own power) and to 7 per cent on 7 November
   (the directors), and stood ready to discount good bills for its
   customers or for the market. From 7 November, it said, more gold
   came in than went out, from twenty-four countries; its gold rose from
   £{{m4.gold_nov07_m}} million on 7 November to £{{m4.gold_dec11_m}} million on 11 December.
2. The first defect: "We have no provision for the concentration of the
   cash reserves of the banks" for their use "wherever needed in times
   of trouble." It names the scattering that the Comptroller's figures
   showed in Chapter 2.
3. A higher rate in London lets a lender earn more by lending there or
   holding bills payable there. Lenders abroad move funds to London, and
   when the gain exceeds the cost of shipping gold, gold is shipped in;
   at home, a higher rate also makes borrowers slower to send gold out.
4. Any two, for example: size (England was far smaller), and a money
   market centered in one city. Records: each country's census, and its
   banking returns showing how much of its banking was done in the
   capital.
5. *(normative)* No single answer. A good answer chooses, gives
   reasons, and marks which parts evidence could test (for example,
   whether countries with a central bank had fewer suspensions) and
   which rest on values (for example, whether bankers or elected
   officials should control the reserve).

**Open assignments (no answer printed).**

- Find the Bank of England's weekly returns for October 1907 to January
  1908 and check the Bank's account against them. Do they show the same
  turning point?
- Find a record of how Canada's banks met the autumn of 1907, and write
  a page on what it shows, and does not show, about the value of a
  central bank.

**Further reading.** The book's Chapter 4. National Monetary
Commission, *Interviews on the Banking and Currency Systems of England,
Scotland, France, Germany, Switzerland, and Italy* (1910), pp. 7–8 and
26–28. *Report of the National Monetary Commission* (1912), pp. 6–8.
Bagehot, *Lombard Street*, chapter 7. The Bank of England's pages on its
history and on monetary policy.

[^m4a]: Book, Chapters 1–4; for the Bank of England, National Monetary
  Commission, *Interviews on the Banking and Currency Systems of
  England, Scotland, France, Germany, Switzerland, and Italy*, S. Doc.
  405 (1910), printed pp. 26 and 28,
  <https://fraser.stlouisfed.org/title/interviews-banking-currency-systems-england-scotland-france-germany-switzerland-italy-638>;
  for the bank notes, *Report of the National Monetary Commission*, S.
  Doc. 243 (1912), printed p. 7, defect 4,
  <https://fraser.stlouisfed.org/files/docs/historical/nmc/nmc_243_1912.pdf>;
  for the emergency notes, Act of 30 May 1908, § 1, 35 Stat. 546–548.
[^m4b]: *Interviews*, printed p. 26.
[^m4c]: *Interviews*, printed p. 27. The answer prints its gold figures in
  thousands of pounds with a small m, so that £31,700m means £31.7
  million, not £31.7 billion.
[^m4d]: Bank of England, "Our History," read 18 December 2026,
  <https://www.bankofengland.co.uk/about/history>; *Interviews*, printed
  p. 8.
[^m4e]: Bank of England, "Our History," entry for 1946.
[^m4g]: *Dominion* (Wellington), 25 January 1908, p. 5, "Financial
  Outlook," cable from London dated 23 January, read in Papers Past
  20 December 2026,
  <https://paperspast.natlib.govt.nz/newspapers/DOM19080125.2.17>.
[^m4f]: Bank of England, "Monetary policy," page last updated 16
  December 2026, read 18 December 2026, with its listed announcements of
  5 November and 17 December 2026,
  <https://www.bankofengland.co.uk/monetary-policy>.
