# Module 7. Who Should Supply the Money?

*With the book's Chapter 7, "The Substance and the Shadow".*

## Learning goals

After this module a reader should be able to:

- compare three possible issuers of paper money and say what stands
  behind each one's notes;
- apply section 16 of the Act of 1913 to a note issue: collateral and
  gold;
- state the real bills doctrine and its critics' objection, and show the
  difference with a small model run forward in time;
- compare what stood behind a Federal Reserve note in 1913 with what
  stands behind one today, from the Board's own weekly table.

## The model

### Three issuers

Chapter 7's *Economics* box names the three candidates of 1913:

| Issuer | Whose debt is the note? | What stands behind it | How it can fail |
| --- | --- | --- | --- |
| A bank | The bank's | Its loans and its capital | The bank lends badly and cannot pay |
| The government | The government's | Its power to tax, and the trust of those who use the note | Too many notes, issued to pay for spending, lower the value of each |
| A central bank | The central bank's, under public rules | Its assets, and the rules it must follow | The rules, or the people who apply them, fail |

The Act of 1913 mixed all three. Section 16 made Federal Reserve notes
"obligations of the United States," but a Reserve Bank could get them
only by handing its Federal reserve agent collateral equal to the notes,
in notes and bills it had rediscounted for its member banks, and it had
to hold gold of at least 40 per cent of its notes in circulation.[^m7a]

### Section 16 in numbers

For a made-up issue of {{m7.notes}} of notes, a Reserve Bank needed
{{m7.collateral}} of rediscounted paper with its agent and
{{m7.gold}} of gold. Turned around, each dollar of gold could support
${{m7.notes_per_gold}} of notes, provided the collateral was there too.
The same section required reserves in gold or lawful money of at least
35 per cent against a Reserve Bank's deposits.

### Real bills and its critics

The collateral rule rests on the *real bills doctrine*: if notes are
issued only against short-term loans that finance real trade, the supply
of notes grows when trade grows and shrinks when the loans are repaid.
Its critics answer that the value of a bill is goods times their price.
If prices rise for any reason, the same goods make larger bills, larger
bills support more notes, and nothing in the rule pulls prices back. The
rule ties the notes to trade *at whatever prices happen to rule*.

::: further
**Going further: the missing anchor.** Write the equation of exchange as
*MV* = *PT*. Here *M* is the stock of notes, in dollars; *V* is how many
times a year each dollar is spent; *P* is the price level, an index; and
*T* is the volume of trade, in goods a year. As written it is an
identity: spending, counted two ways. The real bills rule sets *M* in proportion to
the value of the bills, which is proportional to *PT*. Put that into
the equation, with *V* taken as steady, and *P* cancels: the equation no longer says which price
level will rule. The rule settles how many notes go with a given level
of prices; it cannot settle the level itself. Something else must: a gold reserve, a fixed quantity, or the
judgment of the people who decide. That is the critics' point, and the
model below shows it at work.
:::

## On the records

1. **Agree and disagree.** Bryan and Vanderlip both said the government
   issued the note and lent it to the banks; Glass said the government's
   promise was hardly there.[^m7d] Which of their statements describe the
   text of section 16, and which judge it?
2. **Votes and their denominators.** The House passed the bill 287 to 85,
   the Senate 54 to 34, and the House agreed to the final version 298 to
   60, with 76 not voting.[^m7e] What share of those voting said yea each time?
   What share of all 434 members recorded in the final vote?
3. **A witness with a stake.** Glass told the White House story fourteen
   years later, in a book written to win an argument about credit. Which
   part of his story does Vanderlip's speech of October 1913 support, and
   which part does nothing in 1913 confirm?[^m7f]
4. **A banker for public control.** Vanderlip wanted one central bank,
   perhaps owned wholly by the government, with a board of seven serving
   fourteen-year terms.[^m7g] Does a banker asking for that fit the capture
   theory of Module 5?

## Work the numbers

**Files.** In `data/`: `m07_votes_1913.csv` and `m07_h41_2026.csv`.
Programs: `code/python/note_issue.py` and `code/r/note_issue.R`.

**The idea: shocks that last and shocks that fade.** Some quantities,
knocked off course, drift back toward a level; statisticians call that
*mean reversion*. Others keep every knock they are given: each shock is
*permanent*. A series of that second kind, fed a stream of random
shocks, is a *random walk*. Which kind a series is changes everything
about how to read it. A toy model shows that the
choice of note rule decides which kind of series the price level
becomes.

The model has three assumptions, each stated apart. *Trade:* the same
100 units every period. *How prices move:* each period, halfway toward
the notes per unit of trade. *Shocks:* two shocks from outside banking,
a poor harvest say, push prices up 10 per cent in periods 1 and 6, and
there are no others. Then one rule for notes or the other: under a real
bills rule the notes follow the value of trade; under the other rule the
stock of notes stays fixed.

| Period | 0 | 1 | 2 | 5 | 6 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Real bills rule | 1.000 | {{m7.rb_p1}} | {{m7.rb_p2}} | {{m7.rb_p5}} | {{m7.rb_p6}} | {{m7.rb_p10}} |
| Fixed stock of notes | 1.000 | {{m7.fx_p1}} | {{m7.fx_p2}} | {{m7.fx_p5}} | {{m7.fx_p6}} | {{m7.fx_p10}} |

Under the real bills rule each shock stays, and the two together leave
prices {{m7.rb_p10}} times where they began: in this toy path the
shocks persist. In symbols, with $s_t$ the shock in period $t$ (0.10
in periods 1 and 6, otherwise zero), the real bills rule and a fixed
stock of notes give

$$P_t = P_{t-1}\,(1 + s_t) \qquad\text{and}\qquad P_t = \left[P_{t-1} + \tfrac{1}{2}\,(1 - P_{t-1})\right](1 + s_t).$$
(Fed random shocks instead of two fixed ones, it is the
logarithm of the price level that would follow a random walk, since
each shock multiplies prices rather than adding to them.) With a fixed
stock of notes, each shock fades by half each period: mean
reversion. The
model is made up and far simpler than any economy; it shows the logic of
the critics' argument, not what happened after 1914.

**The code.** Python:

```python
def path(rule, adjust=ADJUST):
    prices = [1.0]
    fixed_notes = GOODS * prices[0]
    for t in range(1, PERIODS + 1):
        p = prices[-1]
        notes = GOODS * p if rule == "real_bills" else fixed_notes
        nxt = p + adjust * (notes / GOODS - p)
        prices.append(nxt * (1 + SHOCKS.get(t, 0.0)))
    return prices
```

R:

```r
for (t in 1:PERIODS) {
  p <- prices[t]
  notes <- if (rule == "real_bills") GOODS * p else fixed_notes
  nxt <- p + adjust * (notes / GOODS - p)
  prices[t + 1] <- nxt * (1 + shock)
}
```

**Check it.** R counts from 1 and Python from 0, so the price for period
*t* is `prices[t + 1]` in R and `prices[t]` in Python. An off-by-one slip
here would shift the whole table by a period; the comparison of the two
programs catches it.

**Try it.** Make prices adjust a quarter of the way each period instead
of half (`adjust = 0.25`). Where does each rule leave prices in period
10? (Answer: {{m7.fx_slow_p10}} with a fixed stock of notes, slower to
come back; {{m7.rb_slow_p10}} under real bills, unchanged, because under
that rule there is nothing for prices to come back to.)

## Then and now

Since 30 January 1934, when Congress amended section 16, Federal Reserve
notes have not been redeemable in gold. The amended section kept the
promise that the notes "shall be obligations of the United States" and
made them redeemable in lawful money. Congress still requires each
Reserve Bank to hold collateral equal in value to the notes it puts into
circulation, now chiefly Treasury, agency and government-sponsored
enterprise securities.[^m7b]

The Board's weekly balance sheet shows the collateral. On Wednesday, 16
December 2026, ${{m7.h41_notes_tn}} trillion of notes were outstanding;
${{m7.h41_collateral_tn}} trillion of them were to be collateralized,
and collateral of the same sum was held against them. The gold
certificate account was ${{m7.h41_gold_bn}} billion of the collateral,
{{m7.h41_gold_pct}} per cent; Treasury, agency and mortgage-backed
securities were {{m7.h41_securities_pct}} per cent.[^m7c]

1. In 1913 the law asked for gold of 40 per cent of the notes; the
   gold certificates now come to {{m7.h41_gold_pct}} per cent of the
   collateral. If not gold, what anchors the value of a note today?
2. The collateral rule survived, but the collateral changed from
   merchants' bills to government securities. What does that do to the
   real bills idea behind the rule?
3. Using the three issuers in the table above, who supplies the money
   today?

## How each school reads it

- **Public backstop.** Notes issued by a central bank under public rules,
  against good collateral, can be both trusted and supplied in a run; a
  gold requirement adds to trust but can limit how many notes can be
  issued when they are most needed. Their test is whether people can
  get them and pay with them in a run.
  *Prediction:* in later strains, banks and the public could obtain the
  new notes when they needed them, and fewer payments failed than in
  the panics under the old notes.
- **Free banking and private order.** Banks that must redeem their own
  notes on demand cannot overissue for long. *Prediction:* where banks
  issued their own notes under strict redemption, overissue was rare.
- **Monetarist.** Neither collateral nor real bills anchors the price
  level; a rule for the quantity of money does. *Prediction:* after the
  gold link weakened, prices followed a broad measure of money, notes
  and bank deposits together, once changes in how fast it was spent are
  allowed for.
- **Keynesian.** The question is less whether notes follow trade than
  whether policy, monetary and fiscal, keeps spending up in a slump
  without lasting inflation. An elastic note answers the seasons, not a
  slump, and issue against trade bills leaves prices unanchored (Work the
  numbers). *Prediction:* after 1914 the seasonal swing in interest rates
  shrank (Module 2), while slumps were milder only where policy held up
  total spending.
- **Austrian.** The concern is credit issued beyond what voluntary saving
  provides; a note that can be turned into gold is one check on it, not
  the whole of it. *Prediction:* across regimes, periods when credit was
  easiest relative to saving were followed by a shift toward long-lived
  investment and later busts, once other shocks are allowed for; gold
  convertibility, where it held, made such periods rarer.
- **Public choice.** Board members are appointed by the President with
  the Senate's consent and answer to Congress, so those who appoint and
  oversee them can press them. *Prediction:* the supply of notes and
  credit grew faster when the President or Congress wanted easier money,
  for example before elections or while the Treasury borrowed heavily,
  than at other times.
- **Modern Monetary Theory.** A government's note is money because taxes
  can be paid with it; section 16 made the notes receivable "for all
  taxes, customs, and other public dues." *Prediction:* the notes stayed
  in demand after the gold link ended.

**Exercise.** The monetarist and Austrian readings both tie prices to
the quantity of notes once gold no longer limits it. Where do they part,
and what record would separate them?

## Answers and further reading

**"On the records".** (1) That the government issued the notes and lent
them to the banks describes section 16 (Bryan and Vanderlip). "This is in
harmony with the democratic contention" (Bryan) and "fiat money"
(Vanderlip) judge it. Glass's view that the promise was hardly there is
a judgment too: of how much the promise added with collateral and gold
already behind each note. (2) {{m7.vote_house_sept_pct}}, {{m7.vote_senate_dec19_pct}}
and {{m7.vote_house_final_pct}} per cent of those voting; in the final
vote, yeas were {{m7.house_final_of_all_pct}} per cent of the
{{m7.house_final_members}} members recorded. The first two counts are
Glass's. (3) Vanderlip supports Glass's reason: no bill could pass
without the government control Bryan's wing demanded. Nothing of 1913
confirms the meeting itself or Wilson's words. (4) Not simply. The
capture theory predicts that bankers seek rules that serve them;
Vanderlip sought one central bank, perhaps owned by the government, run
by a board he thought would be removed from partisan politics, and
issuing notes that would be its own obligations, not the government's.
A capture theorist might say he wanted a board insulated from direct
electoral control for bankers' sake; another might say he wanted what
he said, a board removed from partisan politics. The record shows what
he asked for, not why.

**Chapter 7's review questions.**

1. Collateral equal to the notes, in notes and bills the Reserve Bank had
   rediscounted for its member banks, handed to its Federal reserve agent;
   and gold of at least 40 per cent of its notes in circulation. The Board
   could refuse.
2. Bryan and Vanderlip agreed that the government issued the notes and
   lent them to the banks. Glass disagreed with both on the facts: to him
   the member bank, the Reserve Bank, the gold and the commercial paper
   stood behind each note, and the government's promise was hardly there.
3. Bryan's statement of 22 June 1913 is one: it already describes the
   notes as the government's, so the decision came before it. Letters or
   notes from May and June 1913 among Wilson, Glass, Owen, Bryan and
   McAdoo could date the meeting; look in each man's published or
   archived papers, for example Wilson's at the Library of Congress.
4. The supply of notes should rise in the autumn, as farmers borrow to
   move the crops, and fall as the loans are repaid. The critic says
   that if prices rise instead, the same goods make larger bills, which
   support more notes, which can push prices higher still.
5. *(normative)* No single answer. A good answer chooses, gives
   reasons, and marks which parts evidence could test (for example,
   whether notes under one rule held their value better) and which rest
   on values (for example, whether voters or bankers should be trusted
   with the supply of money).

**Open assignments (no answer printed).**

- Rewrite the toy model so that notes follow the value of trade only up
  to a ceiling of 2.5 times the gold held. Run it with the same shocks.
  Does the ceiling bring prices back?
- Find the Federal Reserve notes outstanding in the Board's weekly table
  for the third Wednesday of each month over the past two years. Is
  there a seasonal pattern, and how does it compare with Kemmerer's
  autumns (Module 2)?

**Further reading.** The book's Chapter 7. Carter Glass, *An Adventure
in Constructive Finance* (1927), pp. 123–125. Frank A. Vanderlip, *A Plan
for a Government Central Bank* (1913). *The Commoner*, 27 June 1913.
Irving Fisher, *The Purchasing Power of Money* (1911), for the equation
of exchange. The Board's FAQ on whether currency is backed by gold, and
its weekly H.4.1 release, table 7.

[^m7a]: *Federal Reserve Act* (23 December 1913), § 16, 38 Stat.
  265–266,
  <https://www.govinfo.gov/content/pkg/STATUTE-38/pdf/STATUTE-38-Pg251-2.pdf>.
  The book's Chapter 7.
[^m7b]: Board of Governors of the Federal Reserve System, "Is U.S.
  currency still backed by gold?," page last updated 2 August 2013, read
  19 December 2026,
  <https://www.federalreserve.gov/faqs/currency_12770.htm>.
[^m7c]: Board of Governors, *Factors Affecting Reserve Balances*, H.4.1,
  release of 17 December 2026, table 7, "Collateral Held against Federal
  Reserve Notes," for Wednesday, 16 December 2026, read 19 December 2026,
  <https://www.federalreserve.gov/releases/h41/current/h41.htm>. The
  current release changes each week; the figures are in
  `data/m07_h41_2026.csv`.
[^m7d]: *The Commoner* (Lincoln, Nebraska), 27 June 1913, printed p. 1,
  <https://nebnewspapers.unl.edu/lccn/46032385/1913-06-27/ed-1/seq-1/>;
  Frank A. Vanderlip, *A Plan for a Government Central Bank*, address of
  30 October 1913, printed pp. 1–3,
  <https://fraser.stlouisfed.org/title/a-plan-a-government-central-bank-9923>;
  Carter Glass, *An Adventure in Constructive Finance* (1927), printed
  pp. 124–125,
  <https://fraser.stlouisfed.org/title/adventure-constructive-finance-5307>.
[^m7e]: Glass, *An Adventure in Constructive Finance*, printed pp. 154
  and 212 (his counts); *Congressional Record*, 63d Cong., 2d sess., vol.
  51, pt. 2 (22 December 1913), pp. 1463–1464,
  <https://www.govinfo.gov/content/pkg/GPO-CRECB-1914-pt2-v51/pdf/GPO-CRECB-1914-pt2-v51-5-2.pdf>.
[^m7f]: Glass, printed pp. 123–125 and viii–x; Vanderlip, printed p. 10.
[^m7g]: Vanderlip, printed pp. 5–6.
