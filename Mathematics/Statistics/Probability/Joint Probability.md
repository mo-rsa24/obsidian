---
aliases: [joint probability, joint table, joint probability table, joint distribution, two-way table, contingency table, table of counts]
sources:
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, piece: a joint table counts two yes-or-no questions at once"
  - "Bishop, Pattern Recognition and Machine Learning, section 1.2, equations 1.5 and 1.6 (PDF p. 32): the vault's shelf copy, http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32"
standard: vault-note v2
---

# Joint Probability

Up: [[Probability]] · ⬅️ [[More Events On Two Dice]] · [[Conditional Probability]] ➡️

Mathematics, Statistics, Probability. Needs: [[Events And The Sample Space]]. The edges of this table are the [[Marginal Distribution#Where to learn this|marginal]] chances, written up in [[Marginal Distribution#Marginals of a table of counts]].

**A joint table counts two yes-or-no questions about one outcome at once, and the totals on its edges count each question alone.**

> [!warning]- Unfinished
> - No quiz page for this note yet.
> - Drawn pictures waiting: the form, the mechanism and the deep-dive sheet, prompts in `.prompts/Joint Probability.md`.

Claims marked stated: 1.

**Colour key.** In the pictures and the equations, A is blue, B is orange, and A with B together is purple. The grey cells are the outcomes where both answers are no.

## Table of contents

- [[#Reading two questions off one table]]
- [[#Counting it yourself]]
- [[#Reading the counting output]]
- [[#How the table is built]]
- [[#Joint probability taught in, applied in]]

## Reading two questions off one table

Navigation: 📋 [[#Table of contents|TOC]] | [[#Counting it yourself]] ➡️

Textbook: [Pattern recognition and machine learning, section 1.2, joint and marginal probability, PDF p. 32](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32)

**A joint table counts two yes-or-no questions about one outcome at once, and the totals on its edges count each question alone.**

**Joint table**, also joint probability table, joint distribution of two events, two-way table, table of counts. Statistics books call a table of counts a contingency table. *Stated.* *Cited:* [Bishop, equation 1.5, PDF p. 32](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32), the joint probability is "the number of points falling in the cell i,j as a fraction of the total number of points".

**When to reach for it.** Reach for it when two questions are asked about the same outcome and the answer is about both together, such as "is the first die even and is the sum at least 10?". Without the table, the chance of both gets confused with the chance of each. [[Conditional Probability#Deleting what B rules out, then rescaling|Conditional probability]] and [[Statistical Independence#Does being told one thing change my guess|independence]] both read their answers off this table.

### The form

**The slots.** Two questions A and B, each answered yes or no, make four cells. Every outcome falls in exactly one.

| Slot | What it holds | On the toy |
|---|---|---|
| A and B | outcomes where both answers are yes | 4 of 36 |
| A and not B | A yes, B no | 14 of 36 |
| not A and B | A no, B yes | 2 of 36 |
| not A and not B | both no | 16 of 36 |
| a row or column total | one answer alone, the other left open | 18, 18, 6 and 30 |

### Joint

**What the word means.** Joint is the word in "a joint account": two things held together as one.

**On the toy.** One cell holds both answers at once: the first die is even and the sum is at least 10, which is 4 of the 36 outcomes.

**The move.** Ask about one answer only and you have left the cell for a total on the edge. The total counts the cells in a whole row or column.

### Marginal

**What the word means.** A margin is the edge of a page. A marginal is a total written on the edge of the table.

**On the toy.** The 18 at the right end of row A, and the 6 at the foot of column B.

**The move.** Add across a row and the column question drops out: $4 + 14 = 18$ is the first die even, whatever the sum is.

### All the words together: the formula

A cell is a count over all the outcomes, and an edge is the cells of its row or column added together.

$$P(A) = P(A, B) + P(A, \text{not } B) = \frac{4}{36} + \frac{14}{36} = \frac{18}{36}$$

$$\underbrace{P(\textcolor{#2563c9}{A})}_{\text{edge: A alone}} = \underbrace{P(\textcolor{#2563c9}{A}, \textcolor{#c2620c}{B})}_{\text{cell: A and B}} + \underbrace{P(\textcolor{#2563c9}{A}, \text{not } \textcolor{#c2620c}{B})}_{\text{cell: A and not B}}$$

**What the equation says.** The chance of A on its own is the chance of A with B plus the chance of A without B. The comma reads "and".

**Why the sum is there.** An outcome is in the B column or in the not B column, never both, so the two cells share no outcomes and their chances add. With the sum the edge is $18/36 = 0.5$; keep only the first cell and it is $4/36 = 0.1111$, which misses the 14 outcomes where B is no.

**Why the comma is not a times sign.** $P(A, B)$ is one number read straight off one cell, $4/36 = 0.1111$. $P(A)\,P(B)$ is two edges multiplied, $0.5 \times 0.1667 = 0.0833$. The two agree only when the pair is [[Statistical Independence#Does being told one thing change my guess|independent]], and that is the whole question of the next note.

**Why every cell is over 36.** All four cells count outcomes out of the same 36, so they add to 1: $\frac{4 + 14 + 2 + 16}{36} = 1$.

### The consequence: the edges cannot decide the inside

The toy table for A against B (first die even, sum at least 10) and the toy table for A against D (first die even, the roll is doubles) have the same edges and different insides.

<table>
<tr><th></th><th>B: sum ≥ 10</th><th>not B</th><th>row total</th></tr>
<tr><th>A: first die even</th><td style="border:2px solid #7b3fa0;background:#e8d9f2;text-align:center"><b>4</b></td><td style="border:1px solid #888;text-align:center">14</td><td style="border:1px solid #888;text-align:center"><b>18</b></td></tr>
<tr><th>not A</th><td style="border:1px solid #888;text-align:center">2</td><td style="border:1px solid #888;text-align:center">16</td><td style="border:1px solid #888;text-align:center"><b>18</b></td></tr>
<tr><th>column total</th><td style="border:1px solid #888;text-align:center"><b>6</b></td><td style="border:1px solid #888;text-align:center"><b>30</b></td><td style="border:1px solid #888;text-align:center"><b>36</b></td></tr>
</table>

<table>
<tr><th></th><th>D: doubles</th><th>not D</th><th>row total</th></tr>
<tr><th>A: first die even</th><td style="border:2px solid #7b3fa0;background:#e8d9f2;text-align:center"><b>3</b></td><td style="border:1px solid #888;text-align:center">15</td><td style="border:1px solid #888;text-align:center"><b>18</b></td></tr>
<tr><th>not A</th><td style="border:1px solid #888;text-align:center">3</td><td style="border:1px solid #888;text-align:center">15</td><td style="border:1px solid #888;text-align:center"><b>18</b></td></tr>
<tr><th>column total</th><td style="border:1px solid #888;text-align:center"><b>6</b></td><td style="border:1px solid #888;text-align:center"><b>30</b></td><td style="border:1px solid #888;text-align:center"><b>36</b></td></tr>
</table>

**How to read this table.** Each cell counts outcomes out of 36. The boxed purple cell is A and the second question both yes, and the bold numbers are the edges.

**What to look for.** The bold edges are the same in both tables: 18, 18, 6 and 30. The boxed cell is 4 in one and 3 in the other, so knowing the edges does not tell you the inside. *Shown:* markers 4 to 7 in [[#Reading the counting output]].

**The figure is drawn by code.** Left, the 36 outcomes in four colours by their two answers. Right, the same four groups counted into the table. The script below draws it, and was run before the picture was filed.

> [!example]- The script that draws the figure (joint_table_figure.py)
> ```python
> # Two questions about one roll: the 36 cells in four colours, beside the 2x2 table of counts.
> from pathlib import Path
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> A = lambda i, j: i % 2 == 0          # first die even
> B = lambda i, j: i + j >= 10         # sum is at least 10
> INK = "#1b1d21"
> STYLE = {(True, True): ("#7b3fa0", "#e8d9f2"), (True, False): ("#2563c9", "#dbe7fb"),
>          (False, True): ("#c2620c", "#fde8d4"), (False, False): ("#8a909a", "#f1f2f4")}
> cells = [(i, j) for i in range(1, 7) for j in range(1, 7)]
> n = {k: sum((A(i, j), B(i, j)) == k for i, j in cells) for k in STYLE}
> assert sum(n.values()) == 36
>
> fig, (g, t) = plt.subplots(1, 2, figsize=(12, 6.4), dpi=130, gridspec_kw={"width_ratios": [1, 1.15]})
> for i, j in cells:
>     edge, fill = STYLE[(A(i, j), B(i, j))]
>     g.add_patch(Rectangle((j - 1, 6 - i), 1, 1, facecolor=fill, edgecolor="white", linewidth=2))
>     g.text(j - 0.5, 6 - i + 0.5, f"{i},{j}", ha="center", va="center", fontsize=11, color=edge,
>            family="monospace", fontweight="bold")
> g.set_xlim(0, 6); g.set_ylim(0, 6); g.set_aspect("equal"); g.axis("off")
> g.text(3, 6.2, "the 36 outcomes, one colour per group", ha="center", va="bottom", fontsize=13, color=INK)
>
> t.set_xlim(0, 4); t.set_ylim(0, 4); t.axis("off")
> def box(x, y, text, edge="#c9ccd3", fill="white", size=19, color=INK, weight="bold"):
>     t.add_patch(Rectangle((x, y), 1, 0.85, facecolor=fill, edgecolor=edge, linewidth=2))
>     t.text(x + 0.5, y + 0.425, text, ha="center", va="center", fontsize=size, color=color, fontweight=weight)
> for x, label in zip((1, 2, 3), ("B\nsum ≥ 10", "not B", "row total")):
>     t.text(x + 0.5, 3.05, label, ha="center", va="bottom", fontsize=13, color=INK)
> for y, label in zip((2.1, 1.2, 0.3), ("A\nfirst die even", "not A", "column total")):
>     t.text(0.9, y + 0.425, label, ha="right", va="center", fontsize=13, color=INK)
> for (a, b), (edge, fill) in STYLE.items():
>     box(1 if b else 2, 2.1 if a else 1.2, str(n[(a, b)]), edge, fill, color=edge)
> box(3, 2.1, str(n[(True, True)] + n[(True, False)]))
> box(3, 1.2, str(n[(False, True)] + n[(False, False)]))
> box(1, 0.3, str(n[(True, True)] + n[(False, True)]))
> box(2, 0.3, str(n[(True, False)] + n[(False, False)]))
> box(3, 0.3, "36", edge=INK)
> fig.text(0.5, 0.03, "Inside cells count both answers at once (joint). The totals in the margins count one answer (marginal).",
>          ha="center", fontsize=12.5, color=INK)
> fig.subplots_adjust(left=0.02, right=0.98, bottom=0.11, top=0.9, wspace=0.28)
> fig.savefig("joint-probability-the-table-from-the-grid.svg")
> ```

Save it in the sandbox folder as `joint_table_figure.py` and run `python3 joint_table_figure.py` before the clean-up in [[#Counting it yourself]]. It needs matplotlib and writes the picture beside it.

![The 36 outcomes coloured by the answers to A, first die even, and B, sum at least 10, beside the 2 by 2 table of counts 4, 14, 2 and 16 with edges 18, 18, 6, 30 and 36|800](assets/joint-probability-the-table-from-the-grid.svg)

**How to read this.** On the left, down is the first die and across is the second, and one cell is one outcome. On the right, rows ask A and columns ask B. The number to look at is the purple 4: its four outcomes on the left are the purple cells (4,6), (6,4), (6,5) and (6,6).

### The textbook's symbols on this table

The book draws the same idea as a larger array of dots, Figure 1.10, and names its counts. Read on this table, with the book's X across the columns as B and its Y down the rows as A:

| The book | What it counts | On this table |
|---|---|---|
| $N$ | all the points | 36 |
| $n_{ij}$ | points in one cell | 4, the cell for A and B |
| $c_i$ | points in one column | 6, the B column |
| $r_j$ | points in one row | 18, the A row |
| $p(X = x_i, Y = y_j) = n_{ij}/N$ | the joint probability, equation 1.5 | 4/36 = 0.1111 |
| $p(X = x_i) = c_i/N$ | the marginal probability, equation 1.6 | 6/36 = 0.1667 |

*Cited:* [Bishop, equations 1.5 and 1.6 and Figure 1.10, PDF p. 32](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32). The book's array has 5 columns and 3 rows, and this table has 2 and 2.

## Counting it yourself

Navigation: ⬅️ [[#Reading two questions off one table]] | 📋 [[#Table of contents|TOC]] | [[#Reading the counting output]] ➡️

**Where you work.** A terminal with Python 3.6 or later and a new empty folder. The counting script uses the standard library only, and the figure script needs matplotlib.

**1. What you need.** Python 3.6 or later:

```bash
python3 --version
```

You should see a version number such as `Python 3.12.9`.

**2. When it is missing.** Install Python 3 from python.org, or run `uv python install 3.12`. Not run on this machine, which already has it. For the figure, `python3 -m pip install matplotlib` installs matplotlib. Not run here either, since the figure was drawn with the vault's prepared environment.

**3. Make something to act on.** Make an empty folder and go into it:

```bash
mkdir -p ~/playground/sandbox/joint-probability && cd ~/playground/sandbox/joint-probability
```

**4. The technique: count the cells.** Save this as `joint_table.py`. It lists the 36 outcomes, answers two questions for each, and counts the four pairs of answers.

```python
# Count two yes-or-no questions about one roll of two dice, all at once.
from itertools import product

omega = list(product(range(1, 7), repeat=2))          # the 36 ordered outcomes
A = lambda w: w[0] % 2 == 0                           # first die even
B = lambda w: sum(w) >= 10                            # sum is at least 10
D = lambda w: w[0] == w[1]                            # doubles

def show(name, Y):
    n = {(a, y): sum(1 for w in omega if A(w) == a and Y(w) == y) for a in (True, False) for y in (True, False)}
    print(f"A (first die even) against {name}, counts out of {len(omega)}")
    print(f"{'':8}{'yes':>5}{'no':>5}{'total':>7}")
    for a, label in ((True, "A"), (False, "not A")):
        print(f"{label:8}{n[(a, True)]:>5}{n[(a, False)]:>5}{n[(a, True)] + n[(a, False)]:>7}")
    print(f"{'total':8}{n[(True, True)] + n[(False, True)]:>5}{n[(True, False)] + n[(False, False)]:>5}{len(omega):>7}")
    print(f"P(A,{name[0]}) = {n[(True, True)]}/{len(omega)} = {n[(True, True)] / len(omega):.4f}")
    return n

nB = show("B (sum at least 10)", B)
print()
nD = show("D (doubles)", D)
edgesB = (nB[(True, True)] + nB[(True, False)], nB[(True, True)] + nB[(False, True)])
edgesD = (nD[(True, True)] + nD[(True, False)], nD[(True, True)] + nD[(False, True)])
print()
print(f"same edges: {edgesB == edgesD}, same inside: {nB == nD}")
```

```bash
python3 joint_table.py
```

![The run of joint_table.py: two tables of counts, A against B with cells 4, 14, 2, 16 and edges 18, 18, 6, 30, and A against D with cells 3, 15, 3, 15 and the same edges, then same edges True, same inside False|800](assets/joint-probability-counts-output.png)

**5. Another way to get the same answer.** Count the coloured cells on the left of the figure above. Purple is 4, blue is 14, orange is 2 and grey is 16.

**6. More examples on the same setup.** The second table in the output is A against D, the roll being doubles. It keeps the same edges and changes the inside to 3, 15, 3 and 15 (markers 6 and 7).

**7. Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/joint-probability
ls ~/playground/sandbox/joint-probability; echo $?
```

You should see `No such file or directory`, then `2`.

## Reading the counting output

Navigation: ⬅️ [[#Counting it yourself]] | 📋 [[#Table of contents|TOC]] | [[#How the table is built]] ➡️

| # | Field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | header line | `A (first die even) against B (sum at least 10), counts out of 36` | the two questions, and the total every count is out of | shown |
| 2 | the A row | `4` then `14` | the cell for A and B, then the cell for A and not B | shown |
| 3 | the A row total | `18` | the edge: first die even, whatever the sum, $4 + 14$ | shown |
| 4 | the total row | `6` then `30` | the edges for B and not B, with the 36 at the corner | shown |
| 5 | `P(A,B)` | `4/36 = 0.1111` | the purple cell over 36 | shown |
| 6 | `P(A,D)` | `3/36 = 0.0833` | the same cell in the second table | shown |
| 7 | last line | `same edges: True, same inside: False` | the two tables agree on every edge and disagree on the cells | shown |

## How the table is built

Navigation: ⬅️ [[#Reading the counting output]] | 📋 [[#Table of contents|TOC]] | [[#Joint probability taught in, applied in]] ➡️

**Each cell is a count over all the outcomes, and each edge adds the cells of its row or column.** Take $N = 36$ outcomes, and let $n_{AB}$ be the number where both answers are yes.

$$P(A, B) = \frac{n_{AB}}{N} = \frac{4}{36}, \qquad P(A) = \frac{n_{AB} + n_{A\bar B}}{N} = \frac{4 + 14}{36}, \qquad P(B) = \frac{n_{AB} + n_{\bar A B}}{N} = \frac{4 + 2}{36}$$

The bar over a letter, $\bar B$, reads "not B". *Derived* from the count definition above, and *cited* as [Bishop, equations 1.5 and 1.6](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32). *Shown:* markers 2 to 5.

**Other ways.** The 36 cells can be coloured and counted by eye, as the left of the figure does, and nothing is derived there. A table of counts collected from data has the same shape: divide each cell by the total, and the chances are estimates and not exact.

**Why this matters.** The next two notes ask the same table two different questions. [[Conditional Probability#Deleting what B rules out, then rescaling|Conditioning]] keeps one column and rescales it, and [[Statistical Independence#Does being told one thing change my guess|independence]] compares each cell with the product of its two edges. The edges cannot answer either, because two tables can share them and differ inside.

## Joint probability taught in, applied in

Navigation: ⬅️ [[#How the table is built]] | 📋 [[#Table of contents|TOC]]

**Taught in.**

- [Plan 01, task 2, build the two joint tables](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#2--build-the-two-joint-tables-that-decide-independence): the 2 by 2 table of counts and its edges.
- [Chapter 1, section 1.2, conditioning is deletion then rescaling](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md#12-conditioning-is-deletion-then-rescaling): the table the conditional is read from.

**Applied in.** No project has used it yet.

**The learner's earlier note**, `LibreOffice/Learning/Mathematics/Statistics/Statistics.odt`, has headings for independence and dependence and a line on an unnormalised joint distribution inside its Bayesian inference notes, and no definition of a joint table.

> [!note]- How this was checked
> Run on 2026-12-15 by `vault-writer` on the PC (WSL2, Linux), with Python 3.12.9 for `joint_table.py` and Python 3.11.13 with matplotlib from `~/.vault-sandbox` for the figure, in a new folder `~/playground/sandbox/joint-probability` that was removed afterwards. The learner ran no command. The output picture was rendered from the captured text by script. The textbook page was opened with pdftotext. The figure script is the walk's own, changed to save as SVG.
