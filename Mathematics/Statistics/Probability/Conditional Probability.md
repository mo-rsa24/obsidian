---
aliases: [conditional probability, conditional distribution, conditional density, conditional PMF, conditional PDF, chain rule of probability, chain rule of conditional probabilities]
sources:
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, piece: conditioning is deleting what B rules out, then rescaling"
  - "Chan, Introduction to Probability for Data Science, section 2.4.1, Definition 2.22 (PDF p. 97): the vault's shelf copy"
standard: vault-note v2
---

# Conditional Probability

Up: [[Probability]] · ⬅️ [[Joint Probability]] · [[Statistical Independence]] ➡️

Mathematics, Statistics, Probability. [[Bayes Theorem]] turns it around, [[Statistical Independence]] is the case where conditioning changes nothing, and [[Marginal Distribution]] is the other half of a joint table.

**A conditional probability is the probability of A once B is known to have happened: P(A | B) = P(A and B) / P(B), the share of B's probability that also lies in A.**

> [!warning]- Unfinished
> - No quiz page for this note yet.
> - Drawn pictures waiting: the form, the mechanism and the deep-dive sheet, prompts in `.prompts/Conditional Probability.md`.

Claims marked stated: 0.

**Colour key.** In the pictures and the equations, A is blue, B is orange, and A with B together is purple. The grey cells are outcomes B has ruled out.

## Table of contents

- [[#Deleting what B rules out, then rescaling]]
- [[#Counting the conditional yourself]]
- [[#Reading the conditioning output]]
- [[#How the conditional is derived]]
- [[#Where to learn this]]

## Deleting what B rules out, then rescaling

Navigation: 📋 [[#Table of contents|TOC]] | [[#Counting the conditional yourself]] ➡️

Textbook: [Introduction to probability for data science, Definition 2.22, the conditional probability, PDF p. 97](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=97)

**A conditional probability asks for the chance of A after you are told B happened: delete the outcomes B rules out, then rescale what is left.**

**Conditioning**, also conditional probability, "A given B", $P(A \mid B)$. *Cited:* [Chan, Definition 2.22, which assumes $P[B] \neq 0$](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=97).

**When to reach for it.** Reach for it when you are told something about the outcome and asked about something else: the sum is at least 10, how likely is it that the first die is even? Without it you go on counting out of 36 outcomes when only six are still possible. It reads its numbers from a [[Joint Probability#Reading two questions off one table|joint table]].

### Conditional

**What the word means.** Conditional means depending on a condition. The condition is the thing you have been told.

**On the toy.** The condition is B, the sum is at least 10. Six of the 36 outcomes satisfy it: (4,6), (5,5), (5,6), (6,4), (6,5) and (6,6).

**The move.** Change the condition and the list of survivors changes. Make it "the sum is 13" and no outcome survives.

### All the words together: the formula

Read the bar as "given". The top counts the outcomes that are in A and in B, and the bottom counts the outcomes that are still possible.

$$P(A \mid B) = \frac{P(A, B)}{P(B)} = \frac{4/36}{6/36} = \frac{4}{6}$$

$$\underbrace{P(\textcolor{#2563c9}{A} \mid \textcolor{#c2620c}{B})}_{\text{A, once B is known}} = \frac{\underbrace{P(\textcolor{#2563c9}{A}, \textcolor{#c2620c}{B})}_{\text{outcomes in both}}}{\underbrace{P(\textcolor{#c2620c}{B})}_{\text{outcomes still possible}}}$$

**What the equation says.** Of the chance that B holds, the equation asks what share also has A. Here B holds with chance $6/36$ and four of its six outcomes are in A.

**What happens to each outcome.** Each of the six survivors was $1/36$. Each is multiplied by $1/P(B) = 6$, so each becomes $1/6$, and the six new shares add to 1. *Shown:* markers 2 to 4 in [[#Reading the conditioning output]]. Of the six, four are in A (the purple cells), so $P(A \mid B) = 4/6 = 0.6667$, against $P(A) = 0.5$ before B was known.

**Why $P(B)$ must be above 0.** With B as "the sum is 13", no outcome survives, so $P(B) = 0$ and there is nothing to rescale. The rescale divides by $P(B)$, dividing by 0 has no answer, and the program refuses. *Shown:* marker 6.

### The consequence: six outcomes carry the whole chance

Before B, every outcome carried $1/36$ and the 36 outcomes added to 1. After B, 30 outcomes carry 0 and six carry $1/6$.

<table>
<tr><th>outcomes</th><th>how many</th><th>each, before B</th><th>each, after B</th><th>together, after B</th></tr>
<tr style="background:#e8d9f2"><td style="border:2px solid #7b3fa0"><b>in A and in B</b></td><td style="border:2px solid #7b3fa0;text-align:center">4</td><td style="border:2px solid #7b3fa0;text-align:center">1/36</td><td style="border:2px solid #7b3fa0;text-align:center">1/6</td><td style="border:2px solid #7b3fa0;text-align:center"><b>4/6</b></td></tr>
<tr><td style="border:1px solid #888">in B, not in A</td><td style="border:1px solid #888;text-align:center">2</td><td style="border:1px solid #888;text-align:center">1/36</td><td style="border:1px solid #888;text-align:center">1/6</td><td style="border:1px solid #888;text-align:center">2/6</td></tr>
<tr><td style="border:1px solid #888">outside B</td><td style="border:1px solid #888;text-align:center">30</td><td style="border:1px solid #888;text-align:center">1/36</td><td style="border:1px solid #888;text-align:center">0</td><td style="border:1px solid #888;text-align:center">0</td></tr>
<tr><td style="border:1px solid #888"><b>all</b></td><td style="border:1px solid #888;text-align:center">36</td><td style="border:1px solid #888;text-align:center">36/36</td><td style="border:1px solid #888;text-align:center">n/a</td><td style="border:1px solid #888;text-align:center"><b>1</b></td></tr>
</table>

**How to read this table.** Each row is a group of outcomes, with how many are in it and the chance each carries before and after B is known. The highlighted row is the group A and B together.

**What to look for.** The two groups inside B carry $4/6$ and $2/6$, which add to 1. The 30 outcomes outside B carry nothing.

**The figure is drawn by code.** Left, every outcome with its chance before. Right, the 30 deleted outcomes crossed out and the six survivors at $1/6$. The script below draws it.

> [!example]- The script that draws the figure (conditioning_figure.py)
> ```python
> # Learn that B happened: delete the cells outside B, rescale the survivors. A = first die even, B = sum at least 10.
> from fractions import Fraction
> from pathlib import Path
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> A = lambda i, j: i % 2 == 0
> B = lambda i, j: i + j >= 10
> INK, GREY, GREY_SOFT = "#1b1d21", "#9aa0aa", "#f1f2f4"
> PURPLE, PURPLE_SOFT, ORANGE, ORANGE_SOFT = "#7b3fa0", "#e8d9f2", "#c2620c", "#fde8d4"
> cells = [(i, j) for i in range(1, 7) for j in range(1, 7)]
> inB = [c for c in cells if B(*c)]
> inAB = [c for c in inB if A(*c)]
> k = Fraction(len(cells), len(inB))
> assert (len(inB), len(inAB), k) == (6, 4, 6)
>
> fig, axes = plt.subplots(1, 2, figsize=(12, 6.6), dpi=130)
> for ax, after in zip(axes, (False, True)):
>     for i, j in cells:
>         survive = B(i, j)
>         edge, fill = (PURPLE, PURPLE_SOFT) if survive and A(i, j) else (ORANGE, ORANGE_SOFT) if survive else (GREY, GREY_SOFT)
>         if after and not survive:
>             fill = "white"
>         ax.add_patch(Rectangle((j - 1, 6 - i), 1, 1, facecolor=fill, edgecolor="white" if not (after and survive) else edge,
>                                linewidth=2 if not (after and survive) else 3))
>         if after:
>             label = "1/6" if survive else "0"
>         else:
>             label = "1/36"
>         ax.text(j - 0.5, 6 - i + 0.5, label, ha="center", va="center", family="monospace",
>                 fontsize=13 if survive else 10, fontweight="bold" if survive else "normal",
>                 color=edge if survive else (GREY if not after else "#c9ccd3"))
>         if after and not survive:
>             ax.plot([j - 0.8, j - 0.2], [6 - i + 0.8, 6 - i + 0.2], color="#d6d9de", linewidth=1)
>     ax.set_xlim(0, 6); ax.set_ylim(0, 6); ax.set_aspect("equal"); ax.axis("off")
> axes[0].text(3, 6.25, "before: every outcome carries 1/36", ha="center", fontsize=14, color=INK)
> axes[1].text(3, 6.25, "after learning B: delete 30, rescale 6", ha="center", fontsize=14, color=INK)
> fig.text(0.27, 0.075, "B has 6 cells, so P(B) = 6/36 = 0.1667", ha="center", fontsize=13.5, color=ORANGE, fontweight="bold")
> fig.text(0.73, 0.075, "A and B: 4 of the 6 survivors, P(A|B) = 4/6 = 0.6667", ha="center", fontsize=13.5, color=PURPLE, fontweight="bold")
> fig.text(0.5, 0.02, "Each survivor's share grows by the same factor: 1/36 × 6 = 1/6. The six shares now add to 1.", ha="center", fontsize=12.5, color=INK)
> fig.subplots_adjust(left=0.02, right=0.98, bottom=0.13, top=0.9, wspace=0.08)
> fig.savefig("conditional-probability-delete-then-rescale.svg")
> ```

Save it in the sandbox folder as `conditioning_figure.py` and run `python3 conditioning_figure.py` before the clean-up in [[#Counting the conditional yourself]]. It needs matplotlib and writes the picture beside it.

![Two 6 by 6 grids: before, every outcome carries 1/36; after learning that the sum is at least 10, 30 outcomes are crossed out and the six survivors carry 1/6 each, four of them in A so the conditional probability is 4/6 = 0.6667|800](assets/conditional-probability-delete-then-rescale.svg)

**How to read this.** Down is the first die and across is the second, and the text in a cell is its chance. The six bordered cells on the right are B, and the four purple ones are A as well. The number to look at is under the right grid: $4/6 = 0.6667$.

## Counting the conditional yourself

Navigation: ⬅️ [[#Deleting what B rules out, then rescaling]] | 📋 [[#Table of contents|TOC]] | [[#Reading the conditioning output]] ➡️

**Where you work.** A terminal with Python 3.6 or later and a new empty folder. The counting script uses the standard library only, and the figure script needs matplotlib, as in [[Joint Probability#Counting it yourself]].

**1. What you need.** Python 3.6 or later, checked with `python3 --version`. When it is missing, install Python 3 from python.org. Not run here, since this machine has Python 3.12.9.

**2. Make something to act on.** Make an empty folder and go into it:

```bash
mkdir -p ~/playground/sandbox/conditional-probability && cd ~/playground/sandbox/conditional-probability
```

**3. The technique: delete, then rescale.** Save this as `conditioning_check.py`. The function `given` deletes every outcome outside the condition, then multiplies each survivor's $1/36$ by $1/P(B)$.

```python
# Condition on B by deleting what B rules out, then rescaling what is left.
from fractions import Fraction
from itertools import product

omega = list(product(range(1, 7), repeat=2))
A = lambda w: w[0] % 2 == 0
B = lambda w: sum(w) >= 10

def given(event, condition):
    pB = Fraction(sum(1 for w in omega if condition(w)), len(omega))
    if pB == 0:
        raise ZeroDivisionError("P(B) = 0, so there is nothing left to rescale")
    kept = [w for w in omega if condition(w)]                     # delete what B rules out
    share = {w: Fraction(1, len(omega)) / pB for w in kept}       # rescale: each 1/36 times 1/P(B)
    return pB, share, sum(s for w, s in share.items() if event(w))

pB, share, pAgB = given(A, B)
print(f"survivors: {len(share)} of {len(omega)}, P(B) = {pB} = {float(pB):.4f}")
print(f"factor 1/P(B) = {1 / pB}, each survivor: 1/36 -> {next(iter(share.values()))}")
print(f"shares add to {sum(share.values())}")
print(f"P(A|B) = {pAgB} = {float(pAgB):.4f}, against P(A) = 1/2")
try:
    given(A, lambda w: sum(w) == 13)
except ZeroDivisionError as err:
    print(f"B = sum is 13: {err}")
```

```bash
python3 conditioning_check.py
```

![The run of conditioning_check.py: survivors 6 of 36 with P(B) = 1/6, factor 6 so each survivor goes from 1/36 to 1/6, shares add to 1, P(A|B) = 2/3 = 0.6667 against P(A) = 1/2, and B = sum is 13 refused because P(B) = 0|800](assets/conditional-probability-delete-rescale-output.png)

**4. Another way to get the same answer.** Count the purple cells on the right of the figure. Four of the six survivors are in A, so $4/6$.

**5. Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/conditional-probability
ls ~/playground/sandbox/conditional-probability; echo $?
```

You should see `No such file or directory`, then `2`.

## Reading the conditioning output

Navigation: ⬅️ [[#Counting the conditional yourself]] | 📋 [[#Table of contents|TOC]] | [[#How the conditional is derived]] ➡️

| # | Field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | `survivors` | `6 of 36, P(B) = 1/6 = 0.1667` | the outcomes the condition keeps, and their combined chance before rescaling | shown |
| 2 | `factor` | `1/P(B) = 6` | the one number every survivor is multiplied by | shown |
| 3 | `each survivor` | `1/36 -> 1/6` | a survivor's chance before and after | shown |
| 4 | `shares add to` | `1` | the six new chances make a whole sample space again | shown |
| 5 | `P(A\|B)` | `2/3 = 0.6667` | four of the six survivors are in A, so $4/6$, which the program prints reduced | shown |
| 6 | last line | `B = sum is 13: P(B) = 0, ...` | no outcome is left, so the rescale is refused | shown |

## How the conditional is derived

Navigation: ⬅️ [[#Reading the conditioning output]] | 📋 [[#Table of contents|TOC]] | [[#Where to learn this]] ➡️

**The delete-then-rescale recipe and the ratio formula give the same number.** Take a survivor's new chance as its old chance over $P(B)$, and add up the four survivors that are in A.

$$\underbrace{4}_{\text{survivors in A}} \times \frac{1/36}{6/36} = 4 \times \frac{1}{6} = \frac{4}{6}, \qquad \frac{P(A, B)}{P(B)} = \frac{4/36}{6/36} = \frac{4}{6}$$

*Derived:* adding four equal shares of $\frac{1/36}{P(B)}$ gives $\frac{4/36}{P(B)}$, which is the numerator over the denominator. *Shown:* marker 5. *Cited:* [Chan, Definition 2.22](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=97).

**Other ways.** Read the chance straight off the joint table: the A and B cell over the B column total, $4/6$. The figure's right grid does the same by counting cells.

**Why this matters.** Being told B moved the guess about A from 0.5 to 0.6667, so B carries news about A. When it does not move, the two are [[Statistical Independence#Does being told one thing change my guess|independent]], and that comparison is what the next note makes. [[Bayes Theorem#Where to learn this|Bayes' theorem]] turns the same ratio around.

**Taught in.**

- [Plan 01, task 4, conditioning as deletion and rescaling](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#4--conditioning-as-deletion-and-rescaling): the survivors, the common factor $1/P(B)$ and the answer $4/6$.
- [Chapter 1, section 1.2, conditioning is deletion then rescaling](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md#12-conditioning-is-deletion-then-rescaling): the same derivation worked in the chapter's notation.
- [The dice-grid walk, frame 2](https://claude.ai/code/artifact/8a033775-8495-44cf-8502-955310f7b6ae): step through the whole grid, delete what is not B, and rescale by P(B).

**Applied in.** No project has used it yet.

## Where to learn this

**Conditional probability**, P(A | B) = P(A ∩ B) / P(B). Also: conditional distribution, conditional density, chain rule of probability.

**Textbooks**

- Introduction to probability for data science, section 2.4.1: [pages 97 to 100](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=97). Works with numbers: the definition as the share of B that also lies in A, then a die's chance of a 3 given an odd number and 12 equally likely points counted inside and outside two sets (pages 98 to 99), and why a conditional probability obeys the axioms.
- Introduction to statistics (Wits lecture notes), section 3.7.6: [pages 71 to 73](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=71). The definition read as "the probability of A, given B has occurred", both ways round, before probability trees.
- Introduction to probability for data science, section 5.3: [pages 282 to 290](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=282). The conditional PMF p(x | y) = p(x, y) / p(y) for two random variables (page 283), then the conditional PDF.
- Deep learning textbook, sections 3.5 and 3.6: [page 75](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=75). The formula for P(y | x), defined only when P(x) > 0, and the chain rule that writes a joint as a product of conditionals.
- Mathematics for machine learning, section 6.3, Sum rule, product rule, and Bayes' theorem: [page 191](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=191). The product rule p(x, y) = p(y | x) p(x), which defines the conditional distribution from the joint and the marginal.

**Videos**

- StatQuest, Conditional Probabilities, Clearly Explained, 4:45 to 8:00: [watch](https://www.youtube.com/watch?v=_IgyaD7vOOA&t=285s). Calculating conditional probabilities from the counts in a contingency table filled in the chapter before. Chapter-timed.
- StatQuest, Conditional Probabilities, Clearly Explained, 8:00 to 10:56: [watch](https://www.youtube.com/watch?v=_IgyaD7vOOA&t=480s). Calculating conditional probabilities from unconditional probabilities instead of counts. Chapter-timed.
- Professor Leonard, Statistics lecture 4.4, The Multiplication Rule for "And" Probabilities, 20:39 to 24:07: [watch](https://www.youtube.com/watch?v=05JCQswK3hE&t=1239s). Conditional probability explained, inside a lecture on the multiplication rule. Chapter-timed.

**Our plans and chapters**

- [Conditional probability from a table of counts](/home/molef/goal-setting/learning/ai-engineering/agent-evaluation/selective-evaluation/plans/01-conditional-probability-from-a-table-of-counts.md), ai-engineering/agent-evaluation/selective-evaluation, plan 01. A risk stated as a conditional probability, computed as a ratio of two counts.
- [Read a joint, a marginal and a conditional off one table](/home/molef/goal-setting/learning/deep-learning/generative-models/03-sampling-from-a-graph/plans/01-joint-marginal-conditional.md), deep-learning/generative-models/03-sampling-from-a-graph, plan 01. The fuel gauge's eight rows, with battery and fuel each 0.9 and the gauge's chance of reading full set by both.
- [Chapter 1: Compute conditionals and independence from a joint table](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md), deep-learning/diffusion-models/01-poe-derivation-foundations, chapter 01. Section 1.2, conditioning as deleting what lies outside B and rescaling what is left.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook page range was read in the PDF with pdftotext; the probability for data science and Deep learning textbook pages were first found through their back-of-book indexes. The three video chapter lists were read with `cache-video-chapters.py`, so each line describes only the video's title and chapter titles. Each plan and chapter was read at its title and opening lines.
>
> Run on 2026-12-15 by `vault-writer` on the PC (WSL2, Linux): `conditioning_check.py` with Python 3.12.9, and the figure with Python 3.11.13 and matplotlib from `~/.vault-sandbox`, in a new folder `~/playground/sandbox/conditional-probability` that was removed afterwards. The learner ran no command. The output picture was rendered from the captured text by script. Chan's Definition 2.22 and the page after it were opened with pdftotext. The figure script is the walk's own, changed to save as SVG.
