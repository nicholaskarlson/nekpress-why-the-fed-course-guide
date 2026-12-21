# Module 5. Two Theories of Regulation

*With the book's Chapter 5, "The Meeting on an Island".*

## Learning goals

After this module a reader should be able to:

- state the public-interest and capture theories of regulation, and the
  prediction each makes;
- explain why a small group with much at stake can outweigh a large
  group with little at stake, using numbers;
- code the 1912 plan and the 1913 law feature by feature, and say how
  much a tally rests on one coding choice;
- date each account of the meeting on the island and weigh it by its
  distance from the event and the writer's access.

## The model

### Two theories

Chapter 5's *Economics* box sets out two answers to the question of why
governments regulate an industry and whom the rules serve.

- The **public-interest theory**: regulation arises to fix a failure of
  the market, such as the bank runs of Chapter 1. It predicts rules that
  protect people outside the industry, with public officials holding
  real authority over it.
- The **capture theory**: the regulated industry has the most at stake
  and knows the most, so it tends to shape the rules in its own favor. It
  predicts rules that favor the industry, by whatever route: who writes
  the draft, who lobbies, who is appointed, and how the new body later
  decides.

Both are positive claims: each predicts what the records will show. The
schools page lists George Stigler's 1971 article, the classic statement
of the second.

### Why a few can outweigh many

Suppose a rule would give each of 100 banks a gain of $10,000, and its
cost, {{m5.total_gain}} in all, would fall on 20 million households.
Each household loses {{m5.cost_per_household_cents}} cents. The gain and
the cost are the same size in total, but a bank's stake is
{{m5.stakes_ratio}} times a household's. A bank will pay lawyers,
lobbyists and its own time to win; a household will not cross the
street to stop a five-cent loss. The capture theory rests on that
difference in stakes, not on bad character. The numbers are made up;
the logic is the one Mancur Olson set out in *The Logic of Collective
Action* (1965).

::: further
**Going further: when does a group organize?** Let *n* members of a
group each gain *g* from a rule, and let *m* people each bear a cost *c*,
with *ng* = *mc*. Suppose organizing costs each member *k*. Members of
the first group organize if *g* > *k*; the second, only if *c* > *k*.
With *n* small and *m* large, *g* = *mc*/*n* is large and *c* = *ng*/*m*
is small, so for most values of *k* only the first group organizes.
The rule that a group organizes if *g* > *k* is a simplification: a member may still wait
for the others to pay, hoping to gain *g* without spending *k* (the
*free-rider problem*), so even the small group may fail to act. Olson's
point is that a small group overcomes it more easily, because each
member's share of the gain is large and the others can see who did not
pay. The
public-interest theory needs a reason for the outcome to differ: for
example, elected officials who answer to the many, or a crisis that
makes the cost to the many visible all at once.
:::

### Keeping score

The book's box warns against declaring a winner. A careful reader keeps
score feature by feature. That means turning words into data: reading
each feature of the 1912 plan and the 1913 law and coding who controls
it, which is where each theory says to look first. The rule used here:
a feature is coded *banker control* if it puts the power it describes
with banks or bankers, or was settled in private by a group drawn
largely from banking; *public control* if officials who answer to the
President or Congress hold that power, or Congress settled it in public;
and *mixed* if the power is split between the two. The codes record
control and process, not results: a feature under public control can
still serve the banks, and one under banker control can still serve the
public. Whose interests each feature served is a separate question
(Module 6 takes up one part of it). Four features, coded in the guide's
data file (which writes the codes as *capture*, *mixed* and *public*):

| Feature (what it records) | 1912 plan | Code | 1913 law | Code |
| -------------------- | ------------------------------ | -------- | ------------------------------ | -------- |
| Who drafted it (process) | A senator and five others, three from New York banking houses, in a private week | banker | Committees of the House and Senate, reporting to Congress | public |
| Who owned it (ownership) | National banks only, 20 per cent of their capital | banker | Member banks, 6 per cent of capital and surplus | banker |
| Who chose the district directors (authority) | Member banks elected all of them | banker | Member banks elected six of nine; the Board appointed three | mixed |
| Who sat on the top board (authority) | Forty-six members, with government officers and members for interests other than banking; the President to choose the governor from the board's list | mixed | Seven: the Secretary of the Treasury, the Comptroller and five appointed by the President with the Senate's consent | public |

The tally, with the one hard case coded both ways:

| | Banker control | Mixed | Public control |
| --- | ---: | ---: | ---: |
| 1912 plan | {{m5.plan_capture}} | {{m5.plan_mixed}} | {{m5.plan_public}} |
| 1913 law, directors coded mixed (as above) | {{m5.law_capture}} | {{m5.law_mixed}} | {{m5.law_public}} |
| 1913 law, directors coded banker control | {{m5.law_recoded_capture}} | {{m5.law_recoded_mixed}} | {{m5.law_recoded_public}} |

Read the rows one at a time first. They record different things: how
the text was drafted, who owned the banks, and two kinds of authority.
The drafting row also compares two different stages, a private first
draft and Congress's public process. Row by row, three of the four
moved away from banker control and none moved toward it.[^m5a] The tally
adds the rows with equal weights; it is an exercise in coding, not a
measure of overall control. On that tally, whether the law leans toward
public control or ends in a tie depends on how the district directors
are coded: by who elected them, member banks chose six of
nine; by whom they were meant to represent, only three (Try it). Report
both.

## On the records

1. **The party.** By Forbes's list and later accounts, six men met:
   three from New York banking houses, one from the Treasury, the senator
   and his secretary.[^m5b] What share came from New York banking houses,
   and which groups that a law would touch were missing?
2. **Distance and access.** Date each account of the week against
   November 1910: Aldrich's dated letter, Forbes's article and book,
   Warburg's footnote and Vanderlip's memoir. Which writers were in the
   room?
3. **Later words.** Warburg called the 1910 draft a plan for a "National
   Reserve Association," the name the commission's bill carried in 1912.
   Aldrich's outline, printed in 1911, says "Reserve Association of
   America." What does the difference tell you about when Warburg's
   account was written?
4. **One word, two witnesses.** Forbes says every man voted for a
   central bank; Aldrich's dated letter says the plan would work "without
   the creation of such a central bank." Is this a disagreement about
   what happened, or about what the words meant?

## Work the numbers

**Files.** In `data/`: `m05_governance.csv` and `m05_accounts.csv`.
Programs: `code/python/regulation.py` and `code/r/regulation.R`.

**The idea: turning words into data.** To count anything in a text,
you must first decide what each passage counts as. That decision is a
*code*, and the rules for making it are a *codebook*. Every tally rests
on its codebook, so a careful analyst publishes both, and shows how much
the tally changes if a hard case is coded the other way. In the data
file every feature carries its document, its description, its code and
its source.

**The code.** Python counts the codes for each document:

```python
def tally(document, recode=None):
    recode = recode or {}
    out = {c: 0 for c in CODES}
    for row in FEATURES:
        if row["document"] == document:
            out[recode.get(row["key"], row["code"])] += 1
    return out
```

R does the same with `ifelse` and `sum`:

```r
tally <- function(document, recode = character(0)) {
  rows <- features[features$document == document, ]
  codes <- ifelse(rows$key %in% names(recode), recode[rows$key], rows$code)
  sapply(CODES, function(cd) sum(codes == cd))
}
```

**Check it.** Each document has four features, so each tally must add
to four; a test in the repository checks that it does. The accounts file
gives the gap for each account: Aldrich's letter {{m5.gap_aldrich}},
Forbes's article {{m5.gap_forbes_article}}, his book
{{m5.gap_forbes_book}}, Warburg's footnote {{m5.gap_warburg}} (by his own
count), Vanderlip's memoir {{m5.gap_vanderlip}}. The programs count in
months when the month is known and in years when only the year is.

**Try it.** The hard case is the 1913 law's district directors. Member
banks elected six of nine ({{m5.law_elected_pct}} per cent). But by
statute only the three in class A represented the banks
({{m5.law_represent_banks_pct}} per cent); the three in class B had to
be engaged in commerce, agriculture or another industry.[^m5c] Recode
the feature from "mixed" to banker control (`capture` in the data
file), as a reader who counts who *elected* the directors might, and
run the program. (Answer: the law becomes {{m5.law_recoded_capture}}
banker control and {{m5.law_recoded_public}} public control, a tie. One
coding choice decides whether the law leans one way or neither.)

## Then and now

The structure Congress chose in 1913 is still the Reserve Banks'
structure. The Board of Governors describes each Reserve Bank's board as
nine directors in three classes of three. The Board appoints the three
in class C to represent the public and names the chair and deputy chair
from among them. Member banks elect classes A and B; class B directors
are elected to represent the public, and class A directors to represent
the member banks.[^m5d] In 2010 the Dodd–Frank Act provided that a
Reserve Bank's president be appointed by its class B and class C
directors, with the Board's approval, leaving the class A directors out
of the choice.[^m5e]

1. By election, member banks choose six of nine directors; by
   representation, six of nine are there for the public. Which count
   matters for the capture theory, and why?
2. Which theory predicts the change of 2010, and what would the other
   theory say about it?
3. Name a record that would show whether the change of 2010 made any
   difference to whom the Reserve Banks chose as presidents.

## How each school reads it

The week on the island, read by each school. Most of these readings
belong to public choice and its critics; the others ask a different
question.

- **Public backstop.** The draft answered the defects the commission had
  found (Module 4), whoever held the pen. A feature can answer a defect
  and serve its drafters too, so the test looks for features that
  separate the two. *Prediction:* where a feature that answered a
  listed defect cost the drafters' banks something, it stayed in the
  plan.
- **Free banking and private order.** The defects the commission listed
  came from law: unit banking, notes tied to bonds, and reserves pushed
  up a pyramid. Repealing those laws, and letting banks branch, issue
  notes on their assets and cooperate through clearinghouses, would have
  cured them without a new public body. *Prediction:* a country that had
  those freedoms and no central bank, such as Canada, showed few of the
  defects the commission listed in 1912.
- **Monetarist.** The rules for money the law contained matter most,
  together with how the bodies that applied them carried them out.
  *Prediction:* the law's note and reserve rules, as the Board and the
  Reserve Banks applied them, explain what the system did in its first
  crises better than who drafted the law.
- **Keynesian.** The question is whether the new body could lean against
  a slump. *Prediction:* the 1913 law gave its banks tools for crises
  and seasons, not a mandate for employment or output.
- **Austrian.** A bankers' lender of last resort lets banks lend on
  easier terms than savers alone would supply. *Prediction:* after 1914,
  bank credit grew faster than saving, and the extra went mostly into
  long-lived investment and assets whose prices later fell.
- **Public choice.** The question is how the incentives of bankers,
  legislators and officials, under the rules by which each stage was
  decided, shaped the law. Capture is one result it tests for, not its
  premise. *Prediction:* each change between the private draft and the
  law moved toward the interests of those who decided at that stage,
  and the provisions kept for the largest banks went further than the
  defects of 1912 required.
- **Modern Monetary Theory.** Money is a system of obligations: the
  government's own, and bank deposits that settle in them. The contest
  was over whose obligation would stand at the top of that system, an
  association of banks' or the government's. *Prediction:* the fight
  between plan and law centered on whose obligation the notes would be
  (Chapter 7), and on how bank deposits would settle in them.

**Exercise.** Take the public-choice reading. Using the scorecard above,
say which features support it and which do not.

## Answers and further reading

**"On the records".** (1) {{m5.party_ny_pct}} per cent: three of
{{m5.party_total}}. On the list, no one ran a country bank and no one sat
in the House of Representatives, where any bill would also have to pass.
(2) Aldrich {{m5.gap_aldrich}}, Forbes {{m5.gap_forbes_article}} and
{{m5.gap_forbes_book}}, Warburg {{m5.gap_warburg}}, Vanderlip
{{m5.gap_vanderlip}}. Aldrich, Warburg and Vanderlip were in the room;
Forbes was not, and said his source was not Warburg. (3) That it was
written after the plan acquired its later name: Warburg used the words
of 1912 for a draft of 1910. (4) Probably about words. To Warburg a
central bank "on the European order" meant one great bank with one
board; the draft was an association with regional branches. Forbes did
not draw the line.

**Chapter 5's review questions.**

1. The scorecard above gives the two columns. Ownership by banks and
   election of directors by banks put control with bankers, which is
   what the capture theory looks for; the public Board appointed by the
   President and confirmed by the Senate puts control with officials,
   which is what the public-interest theory looks for; the plan's mixed
   national board fits both. Neither column shows whose interests the
   features served.
2. Accept, from Warburg, who was there: that a week of work produced an
   agreed rough draft, that the meeting was kept secret, and that he
   disagreed on several points. Want a record of 1910 to confirm, from
   Forbes, who was not: the island's name, the first names, the vote for
   a central bank and who dictated the draft.
3. Records of the men's own holdings and earnings after 1914: their
   banks' annual reports, their tax and estate records, and their
   personal papers, where an archive holds them. A gain would still need
   to be traced to the plan, not merely to the years after it.
4. For example: the law kept the rediscounting of short-term paper and
   ownership of the system's stock by banks; it changed one national
   association with fifteen branches into eight to twelve Reserve Banks
   with a public Board above them.
5. *(normative)* No single answer. A good answer names a gain (for
   example, rules that work because their writers understand the
   business) and a risk (rules that serve the writers), and marks which
   evidence could measure (for example, whether provisions favoring the
   drafters' banks survived) and which rests on values.

**Open assignments (no answer printed).**

- Add two features of your own to the scorecard, from the book's
  Chapters 6 to 8, with a code and a source for each. Does the tally
  change? Write the rule you used, so that another reader could apply
  it and reach the same codes.
- Weight the four features by how much each mattered, and defend the
  weights in a paragraph. How does weighting change the verdict?

**Further reading.** The book's Chapter 5. George J. Stigler, "The
Theory of Economic Regulation" (1971). Mancur Olson, *The Logic of
Collective Action* (1965). Paul M. Warburg, *The Federal Reserve
System: Its Origin and Growth*, vol. 1 (1930), pp. 58–60. B. C. Forbes,
*Men Who Are Making America* (1917), pp. 398–400. The Federal Reserve
History essay on the meeting at Jekyll Island.

[^m5a]: Coded from Nelson W. Aldrich, *Suggested Plan for Monetary
  Legislation*, revised edition (1911), printed p. 6; *Report of the
  National Monetary Commission* (1912), printed pp. 11–13; *Federal
  Reserve Act*, 23 December 1913, §§ 2, 4 and 10, 38 Stat. 251, 255–256
  and 260; and the book's Chapters 5 and 6. Each feature's source is in
  `data/m05_governance.csv`.
[^m5b]: B. C. Forbes, *Men Who Are Making America* (1917), printed p.
  398, <https://archive.org/details/menwhoaremakinga00for>; Gary
  Richardson and Jessie Romero, "The Meeting at Jekyll Island," Federal
  Reserve History,
  <https://www.federalreservehistory.org/essays/jekyll-island-conference>,
  for Shelton.
[^m5c]: *Federal Reserve Act*, § 4, 38 Stat. 255,
  <https://www.govinfo.gov/content/pkg/STATUTE-38/pdf/STATUTE-38-Pg251-2.pdf>.
  The book's ledger row EH1-031.
[^m5d]: Board of Governors of the Federal Reserve System, "Overview:
  Federal Reserve System Boards of Directors," last updated 5 January
  2024, read 18 December 2026,
  <https://www.federalreserve.gov/aboutthefed/directors/about.htm>.
[^m5e]: *Dodd–Frank Wall Street Reform and Consumer Protection Act*,
  Pub. L. 111-203, §§ 1107–1108, 124 Stat. 2126,
  <https://www.govinfo.gov/content/pkg/STATUTE-124/pdf/STATUTE-124-Pg1376.pdf>.
  The book's page "From 1914 to Today" and ledger row EH1-304.
