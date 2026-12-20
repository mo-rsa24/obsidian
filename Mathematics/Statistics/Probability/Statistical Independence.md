---
aliases: [statistical independence, independence, independent events, independent random variables, statistically independent, mutually independent, independent and identically distributed]
link-skip-in: [finance/]
link-skip: [Parametrization Independence, independence contract]
sources:
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, piece: independence checked on a card with a coin and a card drawn twice"
  - "Chan, Introduction to Probability for Data Science, section 2.4.2, Definitions 2.23 and 2.24 (PDF pp. 101 to 102): the vault's shelf copy"
standard: vault-note v2
---

# Statistical Independence

Up: [[Probability]] · ⬅️ [[Conditional Probability]] · [[Where Independence Breaks]] ➡️

Mathematics, Statistics, Probability. Two of its consequences already have notes: [[The Average Of A Product Of Independent Variables]] and [[Sums Of Independent Gaussians]]. [[Conditional Independence]] is the same idea inside each slice of a third variable.

**Two events or random variables are independent when knowing one tells you nothing about the other, so the probability of both is the product of their separate probabilities.**

> [!warning]- Unfinished
> - No quiz page for this note yet.
> - Drawn pictures waiting: the form, the mechanism and the deep-dive sheet, prompts in `.prompts/Statistical Independence.md`.

Claims marked stated: 0.

**Colour key.** In the pictures and the equations, A is blue and B is orange. In the card and coin table, the purple cell is the one the check reads.

## Table of contents

- [[#Does being told one thing change my guess]]
- [[#Counting independence yourself]]
- [[#Reading the independence output]]
- [[#Why independence is checked on one cell]]
- [[#Where to learn this]]

## Does being told one thing change my guess

Navigation: 📋 [[#Table of contents|TOC]] | [[#Counting independence yourself]] ➡️

Textbook: [Introduction to probability for data science, Definitions 2.23 and 2.24, PDF pp. 101 to 102](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101)

**Two events are independent when being told one of them happened leaves your guess about the other unchanged.**

**Independence**, also statistical independence, independent events. *Cited:* [Chan, Definition 2.23, $P[A \cap B] = P[A]\,P[B]$, and the form $P[A \mid B] = P[A]$ in equation 2.29, PDF p. 101](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101).

**When to reach for it.** Reach for it when a calculation multiplies two chances together, or when you must say whether one thing is evidence about another. A product of two chances is only the chance of both when the two are independent, so the check comes before the multiplication.

### Independent

**What the word means.** Independent means not depending on. Two things are independent when neither one's result depends on the other's.

**On the toy.** Draw one card from a deck and flip one coin. Nothing the coin does can reach the card, so being told it landed heads leaves your guess about the card where it was.

**The move.** Take the second card of two drawn from the same deck and keep the first one out. Now being told the first card changes what the second can be, and the two are no longer independent. This is the case in [[Where Independence Breaks#A deck that changes]].

### All the words together: the formula

One question, "does the news change my guess?", is asked two ways. Both are the same statement.

$$P(A \mid B) = P(A) \iff P(A, B) = P(A)\,P(B)$$

$$\underbrace{P(\textcolor{#2563c9}{A} \mid \textcolor{#c2620c}{B})}_{\text{guess after the news}} = \underbrace{P(\textcolor{#2563c9}{A})}_{\text{guess before}} \iff \underbrace{P(\textcolor{#2563c9}{A}, \textcolor{#c2620c}{B})}_{\text{both, from the cell}} = \underbrace{P(\textcolor{#2563c9}{A})\,P(\textcolor{#c2620c}{B})}_{\text{both, from the two edges}}$$

**What the equation says.** If hearing B leaves the chance of A alone, then the chance of both is the two single chances multiplied, and the other way round. The right side is the one to compute, because it is read off one cell and two edges of a [[Joint Probability#Reading two questions off one table|joint table]].

**Why the product is there.** Start from $P(A \mid B) = P(A, B)/P(B)$ and set it equal to $P(A)$. Multiply both sides by $P(B)$ and what is left is $P(A, B) = P(A)\,P(B)$. *Derived*, and *cited* as [Chan, equation 2.29](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101). On the card and coin, the product gives $0.25 \times 0.5 = 0.1250$, which is the cell. Adding the two chances instead would give $0.75$, which is not.

**Why the check needs $P(B) > 0$.** The step multiplies by $P(B)$ and the conditional divides by it, so the guess after the news does not exist for an event that cannot happen. This is the same condition as in [[Conditional Probability#Deleting what B rules out, then rescaling|conditioning]].

### The consequence: one cell is enough on a 2 by 2 table

On a 2 by 2 table whose edges are fixed, one cell that matches its product forces the other three to match. Take the cell for A and not B. Its chance is the edge for A minus the cell already checked:

$$P(A, \text{not } B) = P(A) - P(A, B) = P(A) - P(A)\,P(B) = P(A)\,\big(1 - P(B)\big) = P(A)\,P(\text{not } B)$$

The other two cells follow the same way. *Derived.* *Shown:* on the card and coin table below, the cells $0.1250$ and $0.3750$ match their products $0.25 \times 0.5$ and $0.75 \times 0.5$.

### A card and a coin

Draw one card from a deck of 52 and flip a coin. The 104 outcomes are all equally likely. A is "the card is a club" and B is "the coin lands heads".

<table>
<tr><th></th><th>B: heads</th><th>not B: tails</th><th>row total</th></tr>
<tr><th>A: a club</th><td style="border:2px solid #7b3fa0;background:#e8d9f2;text-align:center"><b>13</b> of 104</td><td style="border:1px solid #888;text-align:center">13</td><td style="border:1px solid #888;text-align:center"><b>26</b> (0.25)</td></tr>
<tr><th>not A</th><td style="border:1px solid #888;text-align:center">39</td><td style="border:1px solid #888;text-align:center">39</td><td style="border:1px solid #888;text-align:center"><b>78</b> (0.75)</td></tr>
<tr><th>column total</th><td style="border:1px solid #888;text-align:center"><b>52</b> (0.50)</td><td style="border:1px solid #888;text-align:center"><b>52</b> (0.50)</td><td style="border:1px solid #888;text-align:center"><b>104</b></td></tr>
</table>

**How to read this table.** Each cell counts outcomes out of 104. The boxed purple cell is a club with heads, and the bold numbers are the edges.

**What to look for.** The cell is $13/104 = 0.1250$ and the edges multiplied are $0.25 \times 0.5 = 0.1250$. They match, so the card and the coin are independent. *Shown:* markers 2 and 3 in [[#Reading the independence output]].

> [!example]- The script that draws the card and coin figure (card_and_coin_figure.py)
> ```python
> # A card and a coin flip: the table of the 104 outcomes, with its edges, and the one-cell check.
> from fractions import Fraction as F
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> INK, BLUE, ORANGE, PURPLE, OK = "#1b1d21", "#2563c9", "#c2620c", "#7b3fa0", "#2e7d52"
> cells = {(c, f): F(13 if c == "club" else 39, 104) for c in ("club", "not club") for f in ("heads", "tails")}
> row = {c: sum(v for (cc, _), v in cells.items() if cc == c) for c in ("club", "not club")}
> col = {f: sum(v for (_, ff), v in cells.items() if ff == f) for f in ("heads", "tails")}
> assert sum(cells.values()) == 1 and cells[("club", "heads")] == row["club"] * col["heads"]
>
> fig, ax = plt.subplots(figsize=(11, 5.2), dpi=130)
> ax.set_xlim(0, 11); ax.set_ylim(0, 5.2); ax.axis("off")
> ax.text(0.2, 4.85, "Draw one card and flip one coin: 52 x 2 = 104 equally likely outcomes", fontsize=15, fontweight="bold", color=INK)
> def box(x, y, text, edge="#c9ccd3", color=INK, size=17):
>     ax.add_patch(Rectangle((x, y), 1.5, 0.95, facecolor="white", edgecolor=edge, linewidth=2.5))
>     ax.text(x + 0.75, y + 0.475, text, ha="center", va="center", fontsize=size, fontweight="bold", color=color)
> for k, f in enumerate(("heads", "tails")):
>     ax.text(2.6 + k * 1.5, 4.05, f, ha="center", fontsize=13, color=INK)
> ax.text(5.6, 4.05, "row total", ha="center", fontsize=13, color=INK)
> for k, c in enumerate(("club", "not club")):
>     y = 2.9 - k * 1.05
>     ax.text(1.75, y + 0.475, c, ha="right", va="center", fontsize=13, color=INK)
>     for j, f in enumerate(("heads", "tails")):
>         box(1.85 + j * 1.5, y, f"{float(cells[(c, f)]):.4f}", PURPLE if c == "club" and f == "heads" else BLUE)
>     box(4.85, y, f"{float(row[c]):.2f}")
> ax.text(1.75, 0.8 + 0.475, "column total", ha="right", va="center", fontsize=13, color=INK)
> box(1.85, 0.8, f"{float(col['heads']):.2f}"); box(3.35, 0.8, f"{float(col['tails']):.2f}"); box(4.85, 0.8, "1", INK)
> ax.text(7.0, 3.55, "check the club and heads cell", fontsize=14, fontweight="bold", color=PURPLE)
> ax.text(7.0, 3.0, f"edges say {float(row['club']):.2f} x {float(col['heads']):.2f} = {float(row['club'] * col['heads']):.4f}", fontsize=13.5, color=INK)
> ax.text(7.0, 2.5, f"table says 13/104 = {float(cells[('club', 'heads')]):.4f}", fontsize=13.5, color=INK)
> ax.text(7.0, 1.7, "match: independent", fontsize=17, fontweight="bold", color=OK)
> ax.text(7.0, 1.15, "Learning the coin landed heads\nleaves the guess about the card alone.", fontsize=12.5, color=INK, va="top")
> fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.99)
> fig.savefig("statistical-independence-card-and-coin.svg")
> ```

Save it in the sandbox folder as `card_and_coin_figure.py` and run `python3 card_and_coin_figure.py` before the clean-up in [[#Counting independence yourself]]. It needs matplotlib.

![The 2 by 2 table of a card and a coin: 0.1250, 0.1250, 0.3750, 0.3750 with edges 0.25, 0.75, 0.50, 0.50, and the club with heads cell checked: edges say 0.25 times 0.50 equals 0.1250, table says 13/104 equals 0.1250, a match|800](assets/statistical-independence-card-and-coin.svg)

**How to read this.** Rows are club and not club, columns are heads and tails, and each cell is its chance. The check on the right takes the purple cell and compares the product of its edges with the cell itself.

### A card drawn twice, put back or kept out

Draw a card, note it, then draw again. The deck either gets the first card back or does not.

**Put back.** The second draw is from the same 52 cards, so the first draw tells you nothing. Two clubs has chance $169/2704 = 0.0625$, and one club times one club is $0.25 \times 0.25 = 0.0625$. They match, so the two draws are independent.

**Kept out.** The second draw is from 51 cards, and the first card is gone from them. Two clubs has chance $156/2652 = 0.0588$, against the product $0.0625$, so the draws are not independent.

**The cleanest case.** Guess that the second card is the 8 of clubs. Before any news it is $1/52 = 0.0192$. Told the first card was the 8 of clubs and it went back, it is still $1/52$. Told it was kept out, the chance is $0/51 = 0$, because that card is no longer in the deck. *Shown:* markers 6 and 9.

> [!example]- The script that draws the card figure (cards_figure.py)
> ```python
> # The reader's examples: does being told something change the guess "the next card is the 8 of clubs"?
> from fractions import Fraction
> from pathlib import Path
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> BLUE, GREY, INK, OK, BAD = "#2563c9", "#e3e6ea", "#1b1d21", "#2e7d52", "#c0392b"
> rows = [("No news: a full deck of 52", 52, True, False, Fraction(1, 52), "start", INK),
>         ("Told: the first card was the 8 of clubs, and it went back in", 52, True, False, Fraction(1, 52), "no change", OK),
>         ("Told: the first card was the 8 of clubs, and it stays out", 51, False, True, Fraction(0, 51), "it changed", BAD)]
> fig, ax = plt.subplots(figsize=(12, 6.2), dpi=130)
> ax.set_xlim(0, 12); ax.set_ylim(0, 6.2); ax.axis("off")
> ax.text(0.2, 5.8, "Guess: the next card drawn is the 8 of clubs", fontsize=18, fontweight="bold", color=INK)
> w = 0.135
> for r, (title, n, has8, gap, p, verdict, col) in enumerate(rows):
>     y = 4.05 - r * 1.75
>     ax.text(0.2, y + 0.95, title, fontsize=14, fontweight="bold", color=INK)
>     for k in range(52):
>         x = 0.2 + k * (w + 0.015)
>         if k == 25:
>             if gap:
>                 ax.add_patch(Rectangle((x, y), w, 0.7, facecolor="white", edgecolor="#b9bec6", linestyle="--", linewidth=1.2))
>                 continue
>             ax.add_patch(Rectangle((x, y), w, 0.7, facecolor=BLUE))
>             ax.annotate("8 of clubs", (x + w / 2, y), (x + w / 2, y - 0.4), ha="center", fontsize=12, color=BLUE,
>                         arrowprops=dict(arrowstyle="-", color=BLUE))
>         else:
>             ax.add_patch(Rectangle((x, y), w, 0.7, facecolor=GREY))
>     ax.text(8.9, y + 0.5, f"{'1' if has8 else '0'} of {n} = {float(p):.4f}", fontsize=16, fontweight="bold", color=INK)
>     ax.text(8.9, y + 0.05, verdict, fontsize=15, fontweight="bold", color=col)
> ax.text(0.2, 0.05, "Each thin box is one card. Putting the card back leaves the deck as it was; keeping it out removes one box.",
>         fontsize=12.5, color=INK)
> fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.99)
> fig.savefig("statistical-independence-card-put-back-or-kept-out.svg")
> ```

Save it in the sandbox folder as `cards_figure.py` and run `python3 cards_figure.py`, as above.

![Guess the next card is the 8 of clubs: with no news 1 of 52 equals 0.0192; told the first card was the 8 of clubs and it went back in, 1 of 52 with no change; told it stays out, 0 of 51 equals 0.0000 and it changed|800](assets/statistical-independence-card-put-back-or-kept-out.svg)

**How to read this.** Each thin box is one card, and the blue box is the 8 of clubs. The number on the right is the chance the next card is the 8 of clubs, and the word under it says whether the news changed it. In the last row the dashed gap is the card kept out.

### The same check on one roll of two dice

The two questions can be about one roll, as in the [[Joint Probability#Reading two questions off one table|joint table]] of A, the first die is even, against D, the roll is doubles. The cell is $3/36 = 0.0833$ and the edges multiplied are $0.5 \times 0.1667 = 0.0833$, so they match. Against B, the sum is at least 10, the cell is $4/36 = 0.1111$ against the same product $0.0833$, so they do not.

Both questions are about the same roll, so the story does not say which pair is independent. The table does. *Shown:* markers 5 and 6 in [[Joint Probability#Reading the counting output]].

**Next.** [[Where Independence Breaks]] says why a pair that looks separate can still fail the check.

## Counting independence yourself

Navigation: ⬅️ [[#Does being told one thing change my guess]] | 📋 [[#Table of contents|TOC]] | [[#Reading the independence output]] ➡️

**Where you work.** A terminal with Python 3.6 or later and a new empty folder. The counting script uses the standard library only, and the two figure scripts need matplotlib, as in [[Joint Probability#Counting it yourself]].

**1. What you need.** Python 3.6 or later, checked with `python3 --version`. When it is missing, install Python 3 from python.org. Not run here, since this machine has Python 3.12.9.

**2. Make something to act on.** Make an empty folder and go into it:

```bash
mkdir -p ~/playground/sandbox/statistical-independence && cd ~/playground/sandbox/statistical-independence
```

**3. The technique: count both sides of the check.** Save this as `independence_cards.py`. It builds the 104 card and coin outcomes and the ordered pairs of two cards, then compares each chance with the product of its single chances.

```python
# Independence by counting: a card with a coin, a card drawn twice with and without putting it back.
from fractions import Fraction
from itertools import product

deck = [(r, s) for s in "CDHS" for r in range(1, 14)]               # 52 cards, clubs are suit C
club = lambda c: c[1] == "C"
eight_clubs = (8, "C")

def p(count, total):
    return f"{count}/{total} = {count / total:.4f}"

# a card and a coin flip: 52 x 2 = 104 equally likely outcomes
cc = list(product(deck, "HT"))
n_both = sum(1 for c, f in cc if club(c) and f == "H")
n_club = sum(1 for c, f in cc if club(c))
n_heads = sum(1 for c, f in cc if f == "H")
print(f"card and coin, {len(cc)} outcomes")
print(f"P(club and heads) = {p(n_both, len(cc))}")
print(f"P(club) x P(heads) = {n_club}/{len(cc)} x {n_heads}/{len(cc)} = {n_club / len(cc) * n_heads / len(cc):.4f}")

# two cards in order, put back (52 x 52) and kept out (52 x 51)
back = list(product(deck, deck))
out = [(a, b) for a, b in back if a != b]
for name, pairs in (("put back", back), ("kept out", out)):
    both = sum(1 for a, b in pairs if club(a) and club(b))
    first = sum(1 for a, b in pairs if club(a))
    second = sum(1 for a, b in pairs if club(b))
    print(f"{name}, {len(pairs)} ordered pairs")
    print(f"  P(two clubs) = {p(both, len(pairs))}")
    print(f"  P(club first) x P(club second) = {first / len(pairs) * second / len(pairs):.4f}")
    first8 = [(a, b) for a, b in pairs if a == eight_clubs]
    again = sum(1 for a, b in first8 if b == eight_clubs)
    print(f"  P(8 of clubs second | 8 of clubs first) = {p(again, len(first8))}")
```

```bash
python3 independence_cards.py
```

![The run of independence_cards.py: card and coin, 104 outcomes, P(club and heads) = 13/104 = 0.1250 against 26/104 times 52/104 = 0.1250; put back, 2704 ordered pairs, two clubs 169/2704 = 0.0625 and the 8 of clubs second given first 1/52; kept out, 2652 ordered pairs, two clubs 156/2652 = 0.0588 against 0.0625 and the 8 of clubs second given first 0/51|800](assets/statistical-independence-cards-output.png)

**4. Another way to get the same answer.** Count the boxes in the card figure by eye: a full deck has 52 and the 8 of clubs is one of them, and with the first card kept out there are 51 and none is the 8 of clubs.

**5. Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/statistical-independence
ls ~/playground/sandbox/statistical-independence; echo $?
```

You should see `No such file or directory`, then `2`.

## Reading the independence output

Navigation: ⬅️ [[#Counting independence yourself]] | 📋 [[#Table of contents|TOC]] | [[#Why independence is checked on one cell]] ➡️

| # | Field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | `card and coin` | `104 outcomes` | 52 cards times 2 faces, all equally likely | shown |
| 2 | `P(club and heads)` | `13/104 = 0.1250` | the purple cell | shown |
| 3 | `P(club) x P(heads)` | `26/104 x 52/104 = 0.1250` | the two edges multiplied, equal to the cell | shown |
| 4 | `put back` | `2704 ordered pairs` | 52 first cards times 52 second cards | shown |
| 5 | put back, `P(two clubs)` | `169/2704 = 0.0625` | equal to the product on the next line, $0.0625$ | shown |
| 6 | put back, `P(8 of clubs second \| 8 of clubs first)` | `1/52 = 0.0192` | the same as the chance before any news | shown |
| 7 | `kept out` | `2652 ordered pairs` | 52 first cards times 51 second cards, since the same card cannot come twice | shown |
| 8 | kept out, `P(two clubs)` | `156/2652 = 0.0588` | off from the product on the next line, $0.0625$ | shown |
| 9 | kept out, `P(8 of clubs second \| 8 of clubs first)` | `0/51 = 0.0000` | the news removed the card, so the guess fell to 0 | shown |

## Why independence is checked on one cell

Navigation: ⬅️ [[#Reading the independence output]] | 📋 [[#Table of contents|TOC]] | [[#Where to learn this]] ➡️

**The check compares a cell with the product of its two edges, and on a 2 by 2 table one cell stands for all four.** The derivation is under [[#The consequence: one cell is enough on a 2 by 2 table]], and the numbers are markers 2 and 3.

**Other ways.** Compare the guess before and after the news, $P(A \mid B)$ against $P(A)$, as the card figure does. It gives the same verdict, by the equation above. On a roll of two dice it needs a conditional for each cell, and the product needs only one.

**Why this matters.** The multiplication rule used all through probability, "chance of both is the product", is only true for a pair that passes this check. A model that treats two things as independent is making this claim about them. [[Where Independence Breaks]] shows how a pair that looks separate fails it.

**Taught in.**

- [Plan 01, task 5, independence, checked and then broken](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#5--independence-checked-and-then-broken): the product check on a cell, taught on a card with a coin and a card drawn with and without putting it back.
- [Chapter 1, section 1.3, independence checked cell by cell](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md#13-independence-checked-cell-by-cell): the same check worked on dice in the chapter's notation.
- [The dice-grid walk, frame 3](https://claude.ai/code/artifact/8a033775-8495-44cf-8502-955310f7b6ae): a table whose joint cell can be moved against the product of its two edges.

**Applied in.** No project has used it yet.

## Where to learn this

**Statistical independence**, P(A ∩ B) = P(A) P(B). Also: independence, independent events, independent random variables.

**Textbooks**

- Introduction to statistics (Wits lecture notes), section 3.7.4: [pages 70 to 71](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=70). Works with numbers: the product rule for independent events, with a man promoted with probability 0.3 and his wife, at another firm, with 0.7, so both are promoted with probability 0.21.
- Introduction to probability for data science, section 2.4.2: [pages 101 to 104](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101). Independence of two events as P[A ∩ B] = P[A] P[B] (Definition 2.23) and as P[A | B] = P[A] (Definition 2.24), and why independent and disjoint are different ideas.
- Introduction to probability for data science, section 5.1.6: [pages 267 to 269](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=267). Independent random variables, whose joint PDF is the product of the marginals, checked on two joint PDFs (Examples 5.8 and 5.9), then independent and identically distributed sequences.
- Mathematics for machine learning, section 6.4.5: [pages 200 to 201](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=200). Statistical independence of two random variables (Definition 6.10), why zero covariance does not imply it, and i.i.d. data.
- Deep learning textbook, section 3.7: [page 76](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=76). Independence as p(x, y) = p(x) p(y) for every pair of values, with the notation x ⊥ y.

**Videos**

- Professor Leonard, Statistics lecture 4.4, The Multiplication Rule for "And" Probabilities, 24:07 to 29:53: [watch](https://www.youtube.com/watch?v=05JCQswK3hE&t=1447s). Independent against dependent events. Chapter-timed.
- Professor Leonard, Statistics lecture 4.4, The Multiplication Rule for "And" Probabilities, 29:53 to 35:18: [watch](https://www.youtube.com/watch?v=05JCQswK3hE&t=1793s). The formulas for independent events. Chapter-timed.
- 3Blue1Brown, Why π is in the normal distribution, 13:15 to 15:18: [watch](https://www.youtube.com/watch?v=cy8r7WSuT1I&t=795s). Two demands on a density in the plane, that it depend only on distance from the centre and that x and y be independent, which make it the product g(x)·g(y). Caption-read, from the video lessons index.

**Our plans and chapters**

- [Check independence on a table](/home/molef/goal-setting/learning/deep-learning/generative-models/03-sampling-from-a-graph/plans/03-plain-independence.md), deep-learning/generative-models/03-sampling-from-a-graph, plan 03. Independence checked on the fuel gauge's table.
- [Chapter 1: Compute conditionals and independence from a joint table](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md), deep-learning/diffusion-models/01-poe-derivation-foundations, chapter 01. Section 1.3, independence checked cell by cell.
- [Chance agreement under independence: Cohen's p_e](/home/molef/goal-setting/learning/ai-engineering/agent-evaluation/validating-an-llm-judge/plans/06-chance-agreement-p-e.md), ai-engineering/agent-evaluation/validating-an-llm-judge, plan 06. The agreement two independent raters reach by luck, from each one's pass rate.
- [Where independence fails, and r_t defined](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/15-where-independence-fails.md), deep-learning/diffusion-models/01-poe-derivation-foundations, plan 15. Where the independence behind the product-of-experts rule fails, and the residual r_t defined.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook page range was read in the PDF with pdftotext; the probability for data science pages were first found through its back-of-book index. The two Professor Leonard chapter lists were read with `cache-video-chapters.py`, so those lines describe only the video's title and chapter titles. The 3Blue1Brown row is copied from the section "The Gaussian density and its formula" in `Mathematics/references/videos/Video Lessons.md`. Each plan and chapter was read at its title and opening lines. The bare word "independence" is an alias because nearly every sampled use in the learning tree is statistical; lines naming the paper "Parametrization Independence" keep it plain.
>
> Run on 2026-12-15 by `vault-writer` on the PC (WSL2, Linux): `independence_cards.py` with Python 3.12.9, and the two figures with Python 3.11.13 and matplotlib from `~/.vault-sandbox`, in a new folder `~/playground/sandbox/statistical-independence` that was removed afterwards. The learner ran no command. The output picture was rendered from the captured text by script. Chan's Definitions 2.23 and 2.24 were opened with pdftotext. The cards figure is the walk's own, changed to save as SVG, and the card and coin figure is new.
