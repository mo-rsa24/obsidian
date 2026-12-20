---
aliases: [where independence breaks, where independence fails, dependent events, shared cause, hidden cause, a shared hidden cause]
sources:
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, piece: where independence breaks, a hidden cause shared by two things that look separate"
  - "Chan, Introduction to Probability for Data Science, section 2.4.2, Definitions 2.23 and 2.24 (PDF pp. 101 to 102): the vault's shelf copy, http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101"
standard: vault-note v2
---

# Where Independence Breaks

Up: [[Probability]] · ⬅️ [[Statistical Independence]] · [[Conditional Independence]] ➡️

Mathematics, Statistics, Probability. Needs: [[Statistical Independence]] and [[Conditional Probability]].

**Two things that look separate stop being independent when they share a hidden cause, or when the first result changes what is left for the second.**

> [!warning]- Unfinished
> - No quiz page for this note yet.
> - Drawn pictures waiting: the form, the mechanism and the deep-dive sheet, prompts in `.prompts/Where Independence Breaks.md`.

Claims marked stated: 0.

**Colour key.** In the pictures, the fair coin is blue, the two-headed coin is orange, and not knowing which coin it is is purple.

## Table of contents

- [[#Two ways independence breaks]]
- [[#Counting the bag of coins yourself]]
- [[#Reading the bag of coins output]]
- [[#Where Independence Breaks taught in, applied in]]

## Two ways independence breaks

Navigation: 📋 [[#Table of contents|TOC]] | [[#Counting the bag of coins yourself]] ➡️

Textbook: [Introduction to probability for data science, Definition 2.23, PDF p. 101](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101)

**Independence breaks when the first answer is evidence about something the second answer depends on.** The first answer can tell you which hidden thing is behind both, or what is left to draw from.

**Where independence breaks**, also where independence fails, dependent events. The check is the product check of [[Statistical Independence#Does being told one thing change my guess|independence]]: a pair is dependent when its joint cell is not the product of its two edges.

**When to reach for it.** Reach for it when two things look separate and a calculation is about to multiply their chances. Ask first what sits behind both, and whether the first result uses something up.

| What breaks it | What the first result tells you | Toy |
|---|---|---|
| a shared hidden cause | which hidden thing is behind both results | the coin picked from a bag |
| a deck that changes | what is left for the second result | the card kept out |

### A shared hidden cause

**Shared.** One thing sits behind both results: the same coin makes both flips. **Hidden.** You are not told which coin it is. **Cause.** The coin decides how each flip lands.

**On the toy.** A bag holds two coins, a fair one and a two-headed one, and one is picked blindly, half each. It is flipped twice. The first flip is not about the second flip. It is about which coin was picked.

**The move.** Each coin on its own passes the check. Mixed without knowing which, the pair fails it.

<table>
<tr><th>which coin</th><th>chance of two heads</th><th>chance of heads times chance of heads</th><th>independent?</th></tr>
<tr><td style="border:1px solid #888">the fair coin</td><td style="border:1px solid #888;text-align:center">0.25</td><td style="border:1px solid #888;text-align:center">0.5 × 0.5 = 0.25</td><td style="border:1px solid #888;text-align:center">yes</td></tr>
<tr><td style="border:1px solid #888">the two-headed coin</td><td style="border:1px solid #888;text-align:center">1.00</td><td style="border:1px solid #888;text-align:center">1 × 1 = 1.00</td><td style="border:1px solid #888;text-align:center">yes</td></tr>
<tr style="background:#e8d9f2"><td style="border:2px solid #7b3fa0"><b>not knowing which</b></td><td style="border:2px solid #7b3fa0;text-align:center"><b>0.625</b></td><td style="border:2px solid #7b3fa0;text-align:center"><b>0.75 × 0.75 = 0.5625</b></td><td style="border:2px solid #7b3fa0;text-align:center"><b>no</b></td></tr>
</table>

**How to read this table.** Each row asks the product check of two flips under one assumption about the coin. The highlighted row is the real situation, where the coin is picked blindly.

**What to look for.** The first two rows match and the third does not: $0.625$ against $0.5625$, off by $0.0625$. *Shown:* markers 1 to 3 and 5 to 6 in [[#Reading the bag of coins output]].

### All the words together: the formula

Without knowing the coin, a cell is each coin's chance for it, weighted by how often that coin is picked.

$$P(HH) = \tfrac12 \times 0.25 + \tfrac12 \times 1 = 0.625$$

$$P(\text{HH}) = \underbrace{\tfrac12}_{\text{fair picked}} \underbrace{\times\, 0.25}_{\text{HH if fair}} \;+\; \underbrace{\tfrac12}_{\text{two-headed picked}} \underbrace{\times\, 1}_{\text{HH if two-headed}}$$

**What the equation says.** The chance of two heads is a weighted average over the coins. Half the time the coin is fair and gives 0.25, and half the time it is two-headed and gives 1.

**Why the sum is there.** The coin is one or the other, never both, so the two cases share no outcomes and their chances add. Keep only the fair coin's term and the cell is $0.125$, and the four cells add to $0.5$ and not 1.

**Why each term is a product.** Within one coin, the two flips are independent, so the chance of two heads is the chance of heads times itself: $0.5 \times 0.5$ for the fair coin, $1 \times 1$ for the two-headed.

### The consequence: the first flip is evidence about the coin

After a first head, the two-headed coin is more likely than it was. Its share of the heads is $0.5 \times 1$ out of the $0.75$ that heads has in all:

$$P(\text{two-headed} \mid H_1) = \frac{0.5 \times 1}{0.75} = \frac{2}{3} = 0.6667, \qquad P(H_2 \mid H_1) = \tfrac23 \times 1 + \tfrac13 \times \tfrac12 = \tfrac56 = 0.8333$$

The chance of a second head moved from $0.75$ to $0.8333$ because of a flip that never touched the second flip's coin. *Derived*, and *shown:* marker 4.

**Given the coin, independence comes back.** Fix which coin was picked and each pair of flips passes the check again: $0.25 = 0.5 \times 0.5$ for the fair coin and $1 = 1 \times 1$ for the two-headed. *Shown:* markers 5 and 6. That is [[Conditional Independence#Given the coin, the two flips are independent again|conditional independence]]: independence inside each slice of the hidden thing.

> [!example]- The script that draws the figure (bag_figure.py)
> ```python
> # Two flips of a coin picked blindly from a bag: independent given the coin, dependent without knowing it.
> from pathlib import Path
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> INK, OK, BAD, BLUE, ORANGE, PURPLE = "#1b1d21", "#2e7d52", "#c0392b", "#2563c9", "#c2620c", "#7b3fa0"
> fair = {("H", "H"): 0.25, ("H", "T"): 0.25, ("T", "H"): 0.25, ("T", "T"): 0.25}
> two = {("H", "H"): 1.0, ("H", "T"): 0.0, ("T", "H"): 0.0, ("T", "T"): 0.0}
> mix = {k: 0.5 * fair[k] + 0.5 * two[k] for k in fair}
> assert abs(sum(mix.values()) - 1) < 1e-12 and abs(mix[("H", "H")] - 0.625) < 1e-12
>
> def edges(t):
>     return ({f: sum(v for (a, _), v in t.items() if a == f) for f in "HT"},
>             {s: sum(v for (_, b), v in t.items() if b == s) for s in "HT"})
>
> fig, ax = plt.subplots(figsize=(14, 6.4), dpi=130)
> ax.set_xlim(0, 14); ax.set_ylim(0, 6.4); ax.axis("off")
> ax.text(0.2, 6.05, "A coin is picked blindly from a bag (a fair one or a two-headed one, half each), then flipped twice",
>         fontsize=15, fontweight="bold", color=INK)
>
> def draw(x0, t, title, col, verdict, vcol):
>     rows, cols = edges(t)
>     ax.text(x0 + 1.3, 5.2, title, ha="center", fontsize=13.5, fontweight="bold", color=col)
>     ax.text(x0 + 0.35, 4.95, "second flip", fontsize=11, color=INK)
>     for k, s in enumerate("HT"):
>         ax.text(x0 + 0.8 + k * 1.1, 4.55, s, ha="center", fontsize=12.5, color=INK)
>         ax.text(x0 + 0.1, 3.5 - k * 0.9 + 0.35, s, ha="center", va="center", fontsize=12.5, color=INK)
>     ax.text(x0 - 0.35, 3.1, "first\nflip", ha="center", va="center", fontsize=11, color=INK)
>     for i, f in enumerate("HT"):
>         for j, s in enumerate("HT"):
>             ax.add_patch(Rectangle((x0 + 0.25 + j * 1.1, 3.5 - i * 0.9), 1.1, 0.9, facecolor="white", edgecolor=col, linewidth=2.5))
>             ax.text(x0 + 0.8 + j * 1.1, 3.95 - i * 0.9, f"{t[(f, s)]:.4f}", ha="center", va="center", fontsize=13, color=INK, fontweight="bold")
>     ax.text(x0 + 1.35, 1.85, f"edges: {rows['H']:.2f} and {cols['H']:.2f} for heads", ha="center", fontsize=11.5, color=INK)
>     prod = rows["H"] * cols["H"]
>     ax.text(x0 + 1.35, 1.45, f"HH: edges say {prod:.4f}, table says {t[('H', 'H')]:.4f}", ha="center", fontsize=11.5, color=INK)
>     ax.text(x0 + 1.35, 0.9, verdict, ha="center", fontsize=14, fontweight="bold", color=vcol)
>
> draw(0.7, fair, "if it is the fair coin", BLUE, "independent", OK)
> ax.text(3.95, 3.6, "× ½  +", fontsize=18, color=INK, ha="center")
> draw(4.7, two, "if it is the two-headed coin", ORANGE, "independent", OK)
> ax.text(8.0, 3.6, "× ½  =", fontsize=18, color=INK, ha="center")
> draw(9.2, mix, "not knowing which coin", PURPLE, "not independent", BAD)
> ax.text(0.2, 0.15, "Each coin alone passes the check. Mixed, the first flip is evidence about which coin it is, so it tells you about the second.",
>         fontsize=12.5, color=INK)
> fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.99)
> fig.savefig("where-independence-breaks-the-bag-of-coins.svg")
> ```

Save it in the sandbox folder as `bag_figure.py` and run `python3 bag_figure.py` before the clean-up in [[#Counting the bag of coins yourself]]. It needs matplotlib.

![A coin picked blindly from a bag, half fair and half two-headed, flipped twice: the fair coin's table of 0.25 each, times one half, plus the two-headed coin's table with 1.0 at heads and heads, times one half, equals the mixed table 0.625, 0.125, 0.125, 0.125 whose edges 0.75 times 0.75 give 0.5625 and so fail the check|800](assets/where-independence-breaks-the-bag-of-coins.svg)

**How to read this.** Each grid has the first flip down and the second flip across, and a cell is the chance of that pair. Read left to right: the fair coin's grid halved, plus the two-headed coin's grid halved, gives the mixed grid on the right. The number to look at is under the right grid: edges say $0.5625$, the table says $0.6250$.

### A deck that changes

**The card kept out.** The first card drawn is not returned, so the second draw is from 51 cards and one of them is gone. The first result tells you what is left.

$$P(\text{two clubs}) = \frac{13}{52} \times \frac{12}{51} = \frac{156}{2652} = 0.0588, \qquad P(\text{club}) \times P(\text{club}) = 0.25 \times 0.25 = 0.0625$$

After one club is kept out, 12 clubs remain among 51 cards, so the second chance is $12/51$ and not $13/52$. *Derived.* The cell is below the product, the opposite direction from the coins. *Shown:* markers 7 and 8 of [[Statistical Independence#Reading the independence output]]. In the same output the 8 of clubs falls from $1/52$ to $0/51$ (marker 9), drawn in the card figure of [[Statistical Independence#A card drawn twice, put back or kept out]].

**The two mechanisms side by side.** In both, the first result changes the guess about the second without touching it. With the bag, it changes your belief about which coin is hidden. With the deck, it changes what is physically left.

## Counting the bag of coins yourself

Navigation: ⬅️ [[#Two ways independence breaks]] | 📋 [[#Table of contents|TOC]] | [[#Reading the bag of coins output]] ➡️

**Where you work.** A terminal with Python 3.6 or later and a new empty folder. The counting script uses the standard library only, and the figure script needs matplotlib, as in [[Joint Probability#Counting it yourself]].

**1. What you need.** Python 3.6 or later, checked with `python3 --version`. When it is missing, install Python 3 from python.org. Not run here, since this machine has Python 3.12.9.

**2. Make something to act on.** Make an empty folder and go into it:

```bash
mkdir -p ~/playground/sandbox/where-independence-breaks && cd ~/playground/sandbox/where-independence-breaks
```

**3. The technique: add over the coins.** Save this as `shared_cause_check.py`. It works with exact fractions, builds the mixed table from the two coins, and checks the product, the update after a first head, and each coin alone.

```python
# A coin picked blindly from a bag (fair or two-headed, half each), flipped twice.
from fractions import Fraction as F
from itertools import product

heads = {"fair": F(1, 2), "two-headed": F(1)}
prior = {"fair": F(1, 2), "two-headed": F(1, 2)}

def flip(coin, a, b):
    pa = heads[coin] if a == "H" else 1 - heads[coin]
    pb = heads[coin] if b == "H" else 1 - heads[coin]
    return pa * pb

joint = {(a, b): sum(prior[c] * flip(c, a, b) for c in prior) for a, b in product("HT", repeat=2)}
row_h = joint[("H", "H")] + joint[("H", "T")]
col_h = joint[("H", "H")] + joint[("T", "H")]
print("mixed table:", {a + b: float(v) for (a, b), v in joint.items()})
print(f"edges for heads: first {float(row_h)}, second {float(col_h)}")
print(f"product {float(row_h * col_h):.4f} against HH {float(joint[('H', 'H')]):.4f}")
two_given_h = prior["two-headed"] * heads["two-headed"] / row_h
second_h = sum(prior[c] * heads[c] * heads[c] for c in prior) / row_h
print(f"after a first head: P(two-headed) = {float(two_given_h):.4f}, P(second head) = {float(second_h):.4f}, before: {float(col_h)}")
for c in prior:
    ch = heads[c]
    print(f"given the {c} coin: P(HH) = {float(flip(c, 'H', 'H'))}, P(H) x P(H) = {float(ch * ch)}")
```

```bash
python3 shared_cause_check.py
```

![The run of shared_cause_check.py: the mixed table HH 0.625 and the other three cells 0.125, edges for heads 0.75 and 0.75, product 0.5625 against HH 0.6250, after a first head the two-headed coin has chance 0.6667 and a second head 0.8333 against 0.75 before, and given each coin P(HH) equals P(H) times P(H)|800](assets/where-independence-breaks-the-bag-of-coins-output.png)

**4. Another way to get the same answer.** Add the two coins' cells by hand, as in the formula above: $0.5 \times 0.25 + 0.5 \times 1 = 0.625$ for two heads, and $0.5 \times 0.25 + 0.5 \times 0 = 0.125$ for each other cell.

**5. Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/where-independence-breaks
ls ~/playground/sandbox/where-independence-breaks; echo $?
```

You should see `No such file or directory`, then `2`.

## Reading the bag of coins output

Navigation: ⬅️ [[#Counting the bag of coins yourself]] | 📋 [[#Table of contents|TOC]] | [[#Where Independence Breaks taught in, applied in]] ➡️

| # | Field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | `mixed table` | `HH 0.625, HT 0.125, TH 0.125, TT 0.125` | the four cells for a coin picked blindly, adding to 1 | shown |
| 2 | `edges for heads` | `first 0.75, second 0.75` | the chance of heads on each flip alone | shown |
| 3 | `product` | `0.5625 against HH 0.6250` | the cell is above the product, so the check fails | shown |
| 4 | `after a first head` | `P(two-headed) = 0.6667, P(second head) = 0.8333, before: 0.75` | the first flip raised the two-headed coin from one half to two thirds, and the second head from 0.75 to 0.8333 | shown |
| 5 | `given the fair coin` | `P(HH) = 0.25, P(H) x P(H) = 0.25` | with the coin known, the check passes | shown |
| 6 | `given the two-headed coin` | `P(HH) = 1.0, P(H) x P(H) = 1.0` | the check passes here too | shown |

## Where Independence Breaks taught in, applied in

Navigation: ⬅️ [[#Reading the bag of coins output]] | 📋 [[#Table of contents|TOC]]

**Why this matters.** A model that multiplies the chances of two things treats them as independent. If both depend on one hidden thing, the product is wrong in a known direction: here it is too low, because the cell is above the product.

**Taught in.**

- [Plan 01, task 5, independence, checked and then broken](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#5--independence-checked-and-then-broken): the shared hidden cause and the card kept out.
- [Chapter 1, section 1.3, independence checked cell by cell](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md#13-independence-checked-cell-by-cell): the check this note breaks.

**Applied in.** No project has used it yet.

> [!note]- How this was checked
> Run on 2026-12-15 by `vault-writer` on the PC (WSL2, Linux): `shared_cause_check.py` with Python 3.12.9, and the figure with Python 3.11.13 and matplotlib from `~/.vault-sandbox`, in a new folder `~/playground/sandbox/where-independence-breaks` that was removed afterwards. The learner ran no command. The output picture was rendered from the captured text by script. Chan's Definitions 2.23 and 2.24 were opened with pdftotext. The figure script is the walk's own, changed to save as SVG.
