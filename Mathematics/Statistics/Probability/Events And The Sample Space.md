---
aliases: [events and the sample space, sample space, outcome space, events and probability, random event, event in probability]
sources:
  - "Chan, Introduction to Probability for Data Science, Michigan Publishing 2021, sections 2.2.1 to 2.2.3 (PDF pp. 75 to 88): the vault's shelf copy; https://probability4datascience.com/"
  - "Introduction to statistics (Wits lecture notes), section 3.7, the classical approach (PDF pp. 66 to 67): the vault's shelf copy"
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, piece: an event is a subset of the sample space"
standard: vault-note v2
---

# Events And The Sample Space

Up: [[Probability]] · [[More Events On Two Dice]] ➡️

Mathematics, Statistics, [[Probability#Where to learn this|Probability]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=31 "Pattern recognition and machine learning, section 1.2, Works with numbers: a red box picked 40% of the time and a blue box 60%, holding apples and oranges, f..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=74 "Introduction to probability for data science, sections 2.2 and 2.3, Probability as a measure of the size of a set, built from a sample space, an event space ..."), [3](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=64 "Introduction to statistics (Wits lecture notes), sections 3.5 to 3.7.2, The axioms, the subjective, relative-frequency and classical approaches, the addition..."), [▶1](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=360s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 6:00 to 9:00, The sample space, in the chapter of that name, before simple events. Ch..."), [▶2](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=2085s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 34:45 to 37:07, Observed against classical probability. Chapter-timed."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md "Probability as a thing you can compute, deep-learning/diffusion-models/01-poe-derivation-foundations, plan 01. Events and P(A), with a sample space built and...")</sub>. Needs: nothing.

**An event is a set of outcomes, and a probability belongs to that set.**

> [!warning]- Unfinished
> - No quiz page for this note yet.

Claims marked stated: 0.

## Table of contents

- [[#What an event is]]
- [[#Outcome, sample space and event]]
- [[#Counting events yourself]]
- [[#Reading the counting output]]
- [[#The probability of an event]]
- [[#Why events matter]]
- [[#Events taught in, applied in]]

## What an event is

Navigation: 📋 [[#Table of contents|TOC]] | [[#Outcome, sample space and event]] ➡️

Textbook: [Introduction to probability for data science, sample space, PDF p. 75](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=75) · [events, Definition 2.14, PDF p. 77](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=77) · [Introduction to statistics, the classical approach, PDF p. 66](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=66)

**An event is a [subset](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=63) of the sample space, and the probability belongs to that set.**

A subset is a selection of members from a set, anything from none of them to all of them.

**Event**, also random event: a set of outcomes. **Sample space** $\Omega$, also outcome space: the set of all outcomes the experiment can give. The learning plans call this pair "events and probability". *Cited:* [Chan, Definition 2.13](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=75) and [Definition 2.14](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=77).

**When to reach for it.** Any time a number is about to be called "the [[Probability#Where to learn this|probability]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=31 "Pattern recognition and machine learning, section 1.2, Works with numbers: a red box picked 40% of the time and a blue box 60%, holding apples and oranges, f..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=74 "Introduction to probability for data science, sections 2.2 and 2.3, Probability as a measure of the size of a set, built from a sample space, an event space ..."), [3](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=64 "Introduction to statistics (Wits lecture notes), sections 3.5 to 3.7.2, The axioms, the subjective, relative-frequency and classical approaches, the addition..."), [▶1](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=360s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 6:00 to 9:00, The sample space, in the chapter of that name, before simple events. Ch..."), [▶2](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=2085s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 34:45 to 37:07, Observed against classical probability. Chapter-timed."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md "Probability as a thing you can compute, deep-learning/diffusion-models/01-poe-derivation-foundations, plan 01. Events and P(A), with a sample space built and...")</sub> of" something, name the set first. Without the set, two different questions that share a number cannot be told apart, and a list of answers that are not equally likely gets counted as if it were.

### The form

```text
experiment   what is done once                     roll two fair dice, record them in order
omega        every outcome it can give             36 ordered pairs (i, j)
A            the outcomes where a yes/no
             question about the roll is "yes"      {(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)}
P(A)         one number attached to the set A      6/36, when all 36 are equally likely
```

![The form: two dice showing 3 and 4 land on the cell 3,4 of a 36-cell grid; the question "is the sum 7?" colours six cells of a second grid blue, and one tag on that set reads P(A) = 6/36|800](assets/events-and-sample-space-the-form.webp)

The script below draws three events on the same 36 outcomes.

```python
# Three events on the same 36 outcomes. Each event is the set of coloured cells.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

panels = [
    ("sum is 7", lambda i, j: i + j == 7, "#2563c9", "#dbe7fb", "P(A) = 6/36 = 0.1667"),
    ("sum is 12", lambda i, j: i + j == 12, "#c2620c", "#fde8d4", "P(A) = 1/36 = 0.0278"),
    ("first die even", lambda i, j: i % 2 == 0, "#15803d", "#dcf2e3", "P(A) = 18/36 = 0.5000"),
]
fig, axes = plt.subplots(1, 3, figsize=(12, 5), layout="constrained")
for ax, (title, inside, edge, fill, number) in zip(axes, panels):
    for i in range(1, 7):
        for j in range(1, 7):
            hit = inside(i, j)
            ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=fill if hit else "white",
                                   edgecolor=edge if hit else "#9aa0aa", linewidth=2.2 if hit else 0.7,
                                   zorder=2 if hit else 1))
            ax.text(j, i, f"{i},{j}", ha="center", va="center", zorder=3, fontsize=10,
                    color="#1b1d21" if hit else "#7a808a", fontweight="bold" if hit else "normal")
    ax.set(xlim=(0.45, 6.55), ylim=(6.55, 0.45), aspect="equal", xticks=range(1, 7), yticks=range(1, 7))
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel("second die")
    ax.set_ylabel("first die")
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_title(f"A = {title}", color=edge, fontsize=14, fontweight="bold", pad=10)
    ax.text(3.5, 7.0, number, ha="center", va="top", fontsize=13, color=edge, fontweight="bold")
fig.savefig("events-and-sample-space-three-sets.svg", metadata={"Date": None})
```

![Three 6 by 6 grids of the 36 ordered dice pairs: the six cells of sum is 7 coloured along a diagonal, P(A) = 6/36 = 0.1667; the single cell (6,6) of sum is 12, P(A) = 1/36 = 0.0278; the three whole rows of first die even, P(A) = 18/36 = 0.5000|900](assets/events-and-sample-space-three-sets.svg)

**How to read this.** Down is the first die, across is the second, and one cell is one outcome. All 36 cells are $\Omega$ and the coloured cells are $A$. The number under each grid is the count of coloured cells over 36.

## Outcome, sample space and event

Navigation: ⬅️ [[#What an event is]] | 📋 [[#Table of contents|TOC]] | [[#Counting events yourself]] ➡️

### Outcome

**What the word means.** An outcome is what comes out: one complete result of doing the experiment once.

**On the toy.** One cell, such as $(3,4)$: first die 3, second die 4. $(4,3)$ is another cell, because the pair is recorded in order.

**The move.** Forget the order and 36 cells collapse to 21 unordered pairs, which are no longer equally likely: a 3 with a 4 comes from two cells and a double 6 from one. The 6 doubles stay, and the other 30 cells pair off into 15, so $6 + 15 = 21$. *Derived* from the grid above.

### Space

**What the word means.** In this use, a space is the whole collection you are allowed to pick from.

**On the toy.** The whole grid.

**The move.** Leave one cell off and the list no longer covers every roll, so it is not a sample space. *Cited:* [Chan, the sample space must be exhaustive, PDF p. 77](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=77).

### Sample

**What the word means.** A [[Sampling From A Distribution#Where to learn this|sample]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=539 "Pattern recognition and machine learning, chapter 11, Why expectations need samples, ancestral sampling of a directed graph (page 541), standard distribution..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=245 "Introduction to probability for data science, section 4.8, Generates random numbers for any PDF by running a uniform through the inverse CDF, in Python, with..."), [3](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=606 "Deep learning textbook, section 17.1, Why machine learning samples at all (Monte Carlo estimates of sums and integrals, and sampling as the goal of a generat..."), [▶1](https://www.youtube.com/watch?v=9ixzzPQWuAY&t=474s "ritvikmath, Inverse Transform Sampling, 7:54 to 10:04, Inverts the exponential CDF and turns a uniform draw into an exponential one. Chapter-timed, from the ..."), [▶2](https://www.youtube.com/watch?v=OXDqjdVVePY&t=232s "ritvikmath, Accept-Reject Sampling, 3:52 to 7:45, An easy proposal g scaled by M into an envelope above f, then each draw accepted with probability f/(M g). ..."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/00-from-scratch-to-sdxl/textbook/l3-stochastic-processes/13-drawing-samples-by-hand.md "Drawing samples by hand: Monte Carlo, inverse transform and accept-reject, deep-learning/diffusion-models/00-from-scratch-to-sdxl, volume L3, section 13. Thr...")</sub> is one thing drawn from a larger lot.

**On the toy.** One roll draws one cell out of the grid.

**The move.** Roll again and a different cell may come out, while the grid it came from stays the same.

### Sample space

**All the words together.** The space that every [[Sampling From A Distribution#Where to learn this|sample]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=539 "Pattern recognition and machine learning, chapter 11, Why expectations need samples, ancestral sampling of a directed graph (page 541), standard distribution..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=245 "Introduction to probability for data science, section 4.8, Generates random numbers for any PDF by running a uniform through the inverse CDF, in Python, with..."), [3](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=606 "Deep learning textbook, section 17.1, Why machine learning samples at all (Monte Carlo estimates of sums and integrals, and sampling as the goal of a generat..."), [▶1](https://www.youtube.com/watch?v=9ixzzPQWuAY&t=474s "ritvikmath, Inverse Transform Sampling, 7:54 to 10:04, Inverts the exponential CDF and turns a uniform draw into an exponential one. Chapter-timed, from the ..."), [▶2](https://www.youtube.com/watch?v=OXDqjdVVePY&t=232s "ritvikmath, Accept-Reject Sampling, 3:52 to 7:45, An easy proposal g scaled by M into an envelope above f, then each draw accepted with probability f/(M g). ..."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/00-from-scratch-to-sdxl/textbook/l3-stochastic-processes/13-drawing-samples-by-hand.md "Drawing samples by hand: Monte Carlo, inverse transform and accept-reject, deep-learning/diffusion-models/00-from-scratch-to-sdxl, volume L3, section 13. Thr...")</sub> is drawn from: all the outcomes, each listed once.

$$\Omega = \{(i,j) : i, j \in \{1,\dots,6\}\}, \qquad |\Omega| = 6 \times 6 = 36$$

**Reading it aloud.** "$\Omega$ (capital omega) is the set of all pairs $(i, j)$ such that $i$ and $j$ are each one of 1 to 6." The braces $\{\;\}$ hold the members of a set, the colon reads "such that", $\in$ reads "is one of", and the bars $|\cdot|$ count the members of a set. *Shown:* output line 1 in [[#Counting events yourself]].

### The consequence: the list you choose sets the denominator

**Take the 36 cells** and sum 7 has chance $6/36 = 0.1667$. **Take the 11 possible sums** as the list, treat them as equally likely, and sum 7 drops to $1/11 = 0.0909$. So does sum 12, which really has $1/36 = 0.0278$.

The sums are a correct list of answers. They are wrong only as a list of equally likely ones, because sum 7 holds six cells and sum 12 holds one.

```python
# The 11 sums are not equally likely: each one holds a different number of the 36 outcomes.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sums = list(range(2, 13))
count = [sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s) for s in sums]
fig, (right, slip) = plt.subplots(1, 2, figsize=(12, 4.2), sharey=True, layout="constrained")
for ax, height, label, title, colour in (
    (right, [c / 36 for c in count], [f"{c}/36" for c in count], "count the outcomes in each sum", "#2563c9"),
    (slip, [1 / 11] * 11, ["1/11"] * 11, "slip: call the 11 sums equally likely", "#b91c1c"),
):
    bars = ax.bar(sums, height, color=["#e8a33d" if s in (7, 12) else colour for s in sums])
    ax.bar_label(bars, labels=label, padding=3, fontsize=9)
    ax.set(xticks=sums, xlabel="sum of the two dice", title=title, ylim=(0, 0.2))
    ax.spines[["top", "right"]].set_visible(False)
right.set_ylabel("probability")
fig.savefig("events-and-sample-space-outcomes-per-sum.svg", metadata={"Date": None})
```

![Two bar charts over the sums 2 to 12. Left, counting outcomes: a triangle peaking at sum 7 with 6/36 and falling to 1/36 at sums 2 and 12. Right, the slip: eleven equal bars of 1/11|900](assets/events-and-sample-space-outcomes-per-sum.svg)

**How to read this.** Across is the sum of the two dice, and the height of a bar is the [[Probability#Where to learn this|probability]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=31 "Pattern recognition and machine learning, section 1.2, Works with numbers: a red box picked 40% of the time and a blue box 60%, holding apples and oranges, f..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=74 "Introduction to probability for data science, sections 2.2 and 2.3, Probability as a measure of the size of a set, built from a sample space, an event space ..."), [3](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=64 "Introduction to statistics (Wits lecture notes), sections 3.5 to 3.7.2, The axioms, the subjective, relative-frequency and classical approaches, the addition..."), [▶1](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=360s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 6:00 to 9:00, The sample space, in the chapter of that name, before simple events. Ch..."), [▶2](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=2085s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 34:45 to 37:07, Observed against classical probability. Chapter-timed."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md "Probability as a thing you can compute, deep-learning/diffusion-models/01-poe-derivation-foundations, plan 01. Events and P(A), with a sample space built and...")</sub> given to that sum. The gold bars are sums 7 and 12. On the left they differ by a factor of six, and on the right the slip has made them equal.

### Event

**What the word means.** An event is something that happens. Here it is made exact as the set of every outcome that would make it happen.

**On the toy.** The coloured cells. "The sum is 7" happens when the roll lands on any one of six of them.

**The move.** Change the question and the colouring changes, while the grid stays. One outcome on its own, $\{(3,4)\}$, is also an event, a set with one member. *Cited:* [Chan, an outcome is a member and an event is a set, PDF p. 77](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=77).

**One roll gives a yes or a no, not a [[Probability#Where to learn this|probability]]<sub>[1](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=31 "Pattern recognition and machine learning, section 1.2, Works with numbers: a red box picked 40% of the time and a blue box 60%, holding apples and oranges, f..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=74 "Introduction to probability for data science, sections 2.2 and 2.3, Probability as a measure of the size of a set, built from a sample space, an event space ..."), [3](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=64 "Introduction to statistics (Wits lecture notes), sections 3.5 to 3.7.2, The axioms, the subjective, relative-frequency and classical approaches, the addition..."), [▶1](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=360s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 6:00 to 9:00, The sample space, in the chapter of that name, before simple events. Ch..."), [▶2](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=2085s "Professor Leonard, Statistics lecture 4.2, Introduction to Probability, 34:45 to 37:07, Observed against classical probability. Chapter-timed."), [◆](../../../../goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md "Probability as a thing you can compute, deep-learning/diffusion-models/01-poe-derivation-foundations, plan 01. Events and P(A), with a sample space built and...")</sub>.** It lands in $A$ or it does not, and $P(A)$ is said of the set before any die is thrown. The one outcome you saw, say $\{(3,4)\}$, is an event of its own with probability $1/36$. *Shown:* rolls 1 to 5 in [[#Counting events yourself]].

## Counting events yourself

Navigation: ⬅️ [[#Outcome, sample space and event]] | 📋 [[#Table of contents|TOC]] | [[#Reading the counting output]] ➡️

**Where you work.** Any terminal with Python 3.6 or later and a new empty folder. The counting scripts use the standard library only, and nothing is installed.

**1. What you need.** Python 3.6 or later:

```bash
python3 --version
```

You should see a version line. This run printed `Python 3.11.13`.

**2. When it is missing.** Install Python 3 from python.org, or run `uv python install 3.12`. Not run on this machine, which already has it.

**3. Make something to act on.** Make an empty folder and go into it:

```bash
mkdir -p ~/playground/sandbox/events-and-sample-space && cd ~/playground/sandbox/events-and-sample-space
```

Save this as `events.py`. The dice are made up, and the script uses the standard library only.

```python
# An event is a set of outcomes. With equally likely outcomes, P(A) is a count divided by a count.
from collections import Counter
from fractions import Fraction
from itertools import product

omega = set(product(range(1, 7), repeat=2))  # every ordered pair (first die, second die)

def P(A):
    return Fraction(len(A), len(omega))

def cells(A):
    return " ".join(f"({i},{j})" for i, j in sorted(A))

print(f"omega holds {len(omega)} outcomes, each with chance p0 = {Fraction(1, len(omega))} = {1 / len(omega):.4f}")
sums = Counter(i + j for i, j in omega)  # how many outcomes give each sum
print(f"slip: {len(sums)} sums taken as equally likely gives 1/{len(sums)} = {1 / len(sums):.4f} for each")
print("outcomes per sum:", " ".join(f"{s}:{n}" for s, n in sorted(sums.items())))

seven = {w for w in omega if sum(w) == 7}
print(f"sum is 7: {cells(seven)}")
print(f"  |A| = {len(seven)}, P(A) = {len(seven)}/{len(omega)} = {float(P(seven)):.4f}")
added = sum(Fraction(1, 36) for w in seven)
print(f"  p0 added once per member: {added} = {float(added):.4f}")

twelve = {w for w in omega if sum(w) == 12}
print(f"sum is 12: {cells(twelve)}")
print(f"  |A| = {len(twelve)}, P(A) = {len(twelve)}/{len(omega)} = {float(P(twelve)):.4f}")

even = {(i, j) for i, j in omega if i % 2 == 0}
print(f"first die even: |A| = {len(even)}, P(A) = {len(even)}/{len(omega)} = {float(P(even)):.4f}")
for face in (2, 4, 6):
    print(f"  row {face}: {cells({w for w in even if w[0] == face})}")

thirteen = {w for w in omega if sum(w) == 13}
print(f"sum is 13: A = {thirteen}, P(A) = {float(P(thirteen)):.4f}")
print(f"any outcome: A = omega, |A| = {len(omega)}, P(A) = {float(P(omega)):.4f}")
```

**4. A look before.** List the outcomes and count them:

```bash
python3 -c "from itertools import product; omega = list(product(range(1, 7), repeat=2)); print(len(omega), omega[:6])"
```

```text
36 [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]
```

Field one is $|\Omega| = 36$. The list shows the first six pairs, all with first die 1.

Now run the script:

```bash
python3 events.py
```

You should see:

![Fifteen output lines of events.py: omega holds 36 outcomes with p0 = 1/36; the slip of 11 equal sums giving 1/11; the outcomes per sum rising 1 to 6 and falling to 1; the six pairs of sum is 7 with P(A) = 6/36 by count and by adding p0; sum is 12 as (6,6) with 1/36; first die even with 18 members listed row by row; sum is 13 as the empty set with 0; and omega with 1|900](assets/events-and-sample-space-events-output.png)

**5. The failure without the technique.** Count the sums instead of the outcomes and every sum gets $1/11 = 0.0909$ (marker 2). Marker 3 shows why that is wrong: sum 7 holds 6 outcomes and sum 12 holds 1.

**6. The technique: name the set, then count it.** Sum is 7 is six outcomes (marker 4), so $P(A) = 6/36 = 0.1667$ (marker 5).

**7. Another way to get the same answer.** Adding $p_0$ once per member gives $1/6 = 0.1667$ (marker 6).

Rolling is a third way. Save this as `rolls.py`:

```python
# One roll lands in the event or it does not. The share of many rolls that land in it approaches P(A).
import random

random.seed(0)
seven = {(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == 7}

def roll():
    return (random.randint(1, 6), random.randint(1, 6))

for n in range(1, 6):
    w = roll()
    print(f"roll {n}: {w} {'in A' if w in seven else 'not in A'}")

done, hits = 0, 0
for n in (100, 10_000, 1_000_000):
    hits += sum(roll() in seven for _ in range(n - done))
    done = n
    print(f"{n} further rolls: {hits} in A, share {hits / n:.4f}, P(A) = {len(seven) / 36:.4f}")
```

```bash
python3 rolls.py
```

![Eight output lines of rolls.py: rolls 1 to 3 not in A, rolls 4 and 5 in A, then the share of rolls in A at 0.2000 after 100 further rolls, 0.1720 after 10000 and 0.1672 after a million, beside P(A) = 0.1667|900](assets/events-and-sample-space-rolls-output.png)

Each single roll is only in or not in (markers 1 and 2). The share over many rolls starts at $0.2000$ (marker 3) and reaches $0.1672$ (marker 4). `random.seed(0)` makes the run repeat itself.

**8. More events on the same setup.** Sum is 12 is the one outcome $(6,6)$, $1/36 = 0.0278$ (marker 7). First die even is the three rows $\{(2,\_), (4,\_), (6,\_)\}$, $18/36 = 0.5000$ (marker 8). Sum is 13 is the empty set, 0 (marker 9), and "any outcome" is $\Omega$, 1 (marker 10).

One more run, with its question to answer first, has its own note:

- [[More Events On Two Dice#Two events with the same number]]: two different sets that both get 0.1667.

**9. Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/events-and-sample-space
ls ~/playground/sandbox/events-and-sample-space; echo $?
```

You should see `No such file or directory`, then `2`.

## Reading the counting output

Navigation: ⬅️ [[#Counting events yourself]] | 📋 [[#Table of contents|TOC]] | [[#The probability of an event]] ➡️

| # | Field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | outcomes and $p_0$ | `36`, `1/36 = 0.0278` | every ordered pair, each with the same chance | shown |
| 2 | the slip | `1/11 = 0.0909` | what every sum gets if the 11 sums are wrongly taken as equally likely | shown |
| 3 | outcomes per sum | `2:1` up to `7:6` down to `12:1` | sum, then how many outcomes give it | shown |
| 4 | sum is 7 | six pairs | the event itself, written out | shown |
| 5 | its count and P(A) | `6`, `6/36 = 0.1667` | members over $\lvert\Omega\rvert$ | shown |
| 6 | $p_0$ added per member | `1/6 = 0.1667` | the same number by addition | shown |
| 7 | sum is 12 | `(6,6)`, `1/36 = 0.0278` | a set with one member | shown |
| 8 | first die even | `18`, `0.5000` | rows 2, 4 and 6, six outcomes each | shown |
| 9 | sum is 13 | `set()`, `0.0000` | Python's way of writing the empty set | shown |
| 10 | any outcome | `36`, `1.0000` | the whole sample space | shown |

| # | `rolls.py` field | This run | How to read it | Backing |
|---|---|---|---|---|
| 1 | a roll not in $A$ | `(4, 4) not in A` | one outcome, outside the set | shown |
| 2 | a roll in $A$ | `(4, 3) in A` | one outcome, inside the set | shown |
| 3 | share after 100 rolls | `0.2000` | 20 of 100 landed in $A$ | shown |
| 4 | share after a million | `0.1672` | 167199 of 1000000, close to 0.1667 | shown |

**Video.** [Professor Leonard, Introduction to Probability, the sample space, 6:00 to 9:00](https://www.youtube.com/watch?v=_EpXHuPnaK0&t=360s), timed from the video's chapter list.

**References.** [Python's `itertools.product`](https://docs.python.org/3/library/itertools.html#itertools.product) and [set types](https://docs.python.org/3/library/stdtypes.html#set) (PSF licence). [Amidi and Amidi's probability cheatsheet](https://stanford.edu/~shervine/teaching/cme-106/cheatsheet-probability): sample space, event, the axioms and [[Statistical Independence#Where to learn this|independence]]<sub>[1](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=70 "Introduction to statistics (Wits lecture notes), section 3.7.4, Works with numbers: the product rule for independent events, with a man promoted with probabi..."), [2](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=101 "Introduction to probability for data science, section 2.4.2, Independence of two events as P[A ∩ B] = P[A] P[B] (Definition 2.23) and as P[A ∣ B] = P[A] (Def..."), [3](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=267 "Introduction to probability for data science, section 5.1.6, Independent random variables, whose joint PDF is the product of the marginals, checked on two jo..."), [▶1](https://www.youtube.com/watch?v=05JCQswK3hE&t=1447s "Professor Leonard, Statistics lecture 4.4, The Multiplication Rule for 'And' Probabilities, 24:07 to 29:53, Independent against dependent events. Chapter-timed."), [▶2](https://www.youtube.com/watch?v=05JCQswK3hE&t=1793s "Professor Leonard, Statistics lecture 4.4, The Multiplication Rule for 'And' Probabilities, 29:53 to 35:18, The formulas for independent events. Chapter-timed."), [◆](../../../../goal-setting/learning/deep-learning/generative-models/03-sampling-from-a-graph/plans/03-plain-independence.md "Check independence on a table, deep-learning/generative-models/03-sampling-from-a-graph, plan 03. Independence checked on the fuel gauge's table.")</sub> on one page (linked, not copied).

## The probability of an event

Navigation: ⬅️ [[#Reading the counting output]] | 📋 [[#Table of contents|TOC]] | [[#Why events matter]] ➡️

Textbook: [Introduction to statistics, the classical approach, PDF p. 66](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=66) · [outcomes with different weights, PDF p. 85](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=85)

Colour key: $\color{#2563c9}{A}$ is the event, $\color{#c2620c}{p_0}$ is the chance of one outcome, $\Omega$ is left black.

$$P(A) = \frac{|A|}{|\Omega|}$$

$$\underbrace{P(\color{#2563c9}{A})}_{\text{number attached to the set}} = \frac{\overbrace{|\color{#2563c9}{A}|}^{\text{outcomes where the answer is yes}}}{\underbrace{|\Omega|}_{\text{all outcomes, equally likely}}}$$

**What the equation says.** Count the outcomes in the set and divide by the count of all outcomes. It holds only when every outcome has the same chance. *Cited:* [Introduction to statistics, equation 3.6, PDF p. 67](http://127.0.0.1:8765/statistics/introduction-to-statistics.pdf#page=67).

**Why the division is there.** Without it, sum 7 scores 6 and the whole grid scores 36, which are counts. Dividing by 36 makes the whole grid 1 and sum 7 $0.1667$.

**Why it is derived and not assumed.** Three steps take two fair dice, neither affecting the other, to the fraction.

1. Each die is fair, so each face has chance $1/6$, and neither die affects the other, so each ordered pair has chance $1/6 \times 1/6 = 1/36$. Over many rolls, about one sixth have first die 3, and since the second die is unaffected, one sixth of those have second die 4, which leaves one sixth of one sixth of all rolls on $(3,4)$. Every outcome has the same chance, written $p_0$. The lower-case $\omega$ (small omega) is one outcome, such as $(3,4)$, and $\{\omega\}$, with braces, is the event that holds only that outcome. In `events.py` the variable `omega` is the whole space $\Omega$.

$$P(\{\omega\}) = \color{#c2620c}{p_0} \quad \text{for every } \omega \in \Omega$$

2. Two rules of probability are taken as given: the whole of $\Omega$ has probability 1, and the chances of events that share no outcome add. So $\{(3,4)\}$ or $\{(4,3)\}$ has chance $1/36 + 1/36 = 2/36$. The 36 one-outcome sets are [disjoint](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=70) (no roll is two of them) and together they cover $\Omega$, so their chances add to 1. *Cited:* [Chan, the axioms of probability, PDF p. 90](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=90).

$$|\Omega| \, \color{#c2620c}{p_0} = 1 \quad \Longrightarrow \quad \color{#c2620c}{p_0} = \frac{1}{|\Omega|} = \frac{1}{36}$$

3. An event is made of the one-outcome sets inside it, so [the sum](http://127.0.0.1:8765/algebra/algebra-handbook.pdf#page=165) of their chances is its chance.

$$P(\color{#2563c9}{A}) = \sum_{\omega \in \color{#2563c9}{A}} \color{#c2620c}{p_0} = \frac{|\color{#2563c9}{A}|}{|\Omega|}$$

Read the middle part aloud: "for each outcome $\omega$ that is in $A$, take $p_0$, and add them all up". $\sum$ (capital sigma) is the sign for that adding.

*Derived.* **Why the sum is there.** Sum 12 has one member, so it gets one $p_0 = 0.0278$. Sum 7 has six, so it gets $p_0$ six times, $0.1667$.

![The mechanism: a coin of 1/36 in every one of the 36 cells, 36 × 1/36 = 1; six coins stacked for sum is 7, 6/36, and one coin for sum is 12, 1/36|800](assets/events-and-sample-space-the-mechanism.webp)

![The deep-dive sheet in four panes: the form, the mechanism, the output of events.py with markers 1 to 10, and four readings: name the set first, count it over 36, 11 sums are not equally likely, empty set 0 and whole space 1|800](assets/events-and-sample-space-deep-dive-sheet.webp)

### A toy table of events

<table>
<tr><th>Question about the roll</th><th>The event as a set</th><th>Members</th><th>P(A)</th></tr>
<tr style="background:#dbe7fb;color:#1b1d21"><td><b>is the sum 7?</b></td><td>{(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)}</td><td style="border:3px solid #2563c9"><b>6</b></td><td style="border:3px solid #2563c9"><b>6/36 = 0.1667</b></td></tr>
<tr><td>is the sum 12?</td><td>{(6,6)}</td><td>1</td><td>1/36 = 0.0278</td></tr>
<tr><td>is the first die even?</td><td>{(2,_), (4,_), (6,_)}</td><td>18</td><td>18/36 = 0.5000</td></tr>
<tr><td>is the sum 13?</td><td>∅, the empty set</td><td>0</td><td>0</td></tr>
<tr><td>did anything come up?</td><td>Ω</td><td>36</td><td>1</td></tr>
</table>

**How to read this table.** Each row is one yes/no question, the set of outcomes that answer yes, and that set's size over 36. A blank slot `_` stands for any face, so `(2,_)` is the six outcomes of row 2.

**What to look for.** The set is chosen first and the number follows from it. The [empty set](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=64) $\emptyset$, with no members, gets 0 and the whole of $\Omega$ gets 1.

### Other ways to get the number

**Add the outcomes' own chances.** This works when the outcomes can be listed one by one and are not equally likely, where counting fails: each member keeps its own weight and the weights are added. A number drawn from a continuous range cannot be handled this way, because its single points have chance 0, so its chance is read off stretches, as in [[#Why events matter]]. *Cited:* [Chan, Example 2.33, outcomes with different weights, PDF p. 85](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=85).

**Roll many times and take the share that lands in the set.** This gives an estimate that closes in on the number, $0.1672$ against $0.1667$ after a million rolls. Use it when the set is too hard to list. *Shown:* the output of `rolls.py` in [[#Counting events yourself]].

## Why events matter

Navigation: ⬅️ [[#The probability of an event]] | 📋 [[#Table of contents|TOC]] | [[#Events taught in, applied in]] ➡️

**Conditioning is a move on sets.** To condition on an event $B$ means to ask for a chance once you know $B$ happened. Take $B$ as "the sum is at least 10" and $A$ as "the first die is 6". In the figure, ① is $B$, six cells with $P(B) = 6/36$. ② marks the other 30 cells, which are deleted because they did not happen. ③ is the new share of each surviving cell: its old chance divided by $P(B)$, $1/36 \div 6/36 = 1/6$, so the six shares add to 1. The chance of $A$ moves from $6/36 = 0.1667$ to $3/6 = 0.5000$. The division needs $P(B) > 0$, and it keeps unequal chances in their proportions. This is [[Conditional Probability]].

```python
# Condition on B = "the sum is at least 10": delete what is outside B, divide the rest by P(B).
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig, axes = plt.subplots(1, 2, figsize=(10, 6.8), layout="constrained")
for ax, after in zip(axes, (False, True)):
    for i in range(1, 7):
        for j in range(1, 7):
            in_b = i + j >= 10
            gone = after and not in_b
            ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="#e5e7eb" if gone else "#dbe7fb" if in_b else "white",
                                   edgecolor="#2563c9" if in_b else "#9aa0aa", linewidth=2.2 if in_b else 0.7,
                                   zorder=2 if in_b else 1))
            share = "0" if gone else "1/6" if after else "1/36"
            ax.text(j, i, share, ha="center", va="center", zorder=3, fontsize=10, color="#7a808a" if gone else "#1b1d21",
                    fontweight="bold" if in_b and i == 6 else "normal")
    ax.add_patch(Rectangle((0.53, 5.53), 5.94, 0.94, fill=False, edgecolor="#15803d", linewidth=2.6, linestyle="--", zorder=4))
    ax.set(xlim=(0.45, 6.55), ylim=(8.4, 0.45), aspect="equal", xticks=range(1, 7), yticks=range(1, 7))
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel("second die")
    ax.set_ylabel("first die", loc="top")
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.text(3.5, 7.9, "A, first die 6 (dashed): " + ("3/6 = 0.5000" if after else "6/36 = 0.1667"),
            ha="center", va="top", fontsize=12, color="#15803d", fontweight="bold")
axes[0].set_title("before: every cell 1/36", fontsize=13, pad=10)
axes[1].set_title("after learning B happened", fontsize=13, pad=10)
note = dict(fontsize=15, fontweight="bold", zorder=5, arrowprops=dict(arrowstyle="->", color="#1b1d21"),
            bbox=dict(boxstyle="round", facecolor="white", edgecolor="#1b1d21"))
axes[0].annotate("① B", xy=(4.5, 6.35), xytext=(2.6, 7.2), ha="center", **note)
axes[1].annotate("② deleted", xy=(1.5, 6.35), xytext=(1.6, 7.2), ha="center", **note)
axes[1].annotate("③ new share", xy=(5.0, 6.35), xytext=(4.8, 7.2), ha="center", **note)
fig.savefig("events-and-sample-space-conditioning.svg", bbox_inches="tight", metadata={"Date": None})
```

![Two 6 by 6 grids. Before: all 36 cells carry 1/36 and the six cells with sum at least 10, marked B, are blue. After: the 30 cells outside B are grey and carry 0, and each of the six cells of B carries 1/6; the first die 6 moves from 6/36 to 3/6|900](assets/events-and-sample-space-conditioning.svg)

**How to read this.** Down is the first die, across is the second, and the number in a cell is its chance. Blue cells are $B$, the dashed green row is $A$, and grey cells are deleted. The number to look at is under each grid: the chance of $A$ before and after.

**It is also why one exact image can have probability 0.** Start with one number drawn uniformly from 0 to 1, which means any real value in between can come out and stretches of equal length have equal chances. The chance of landing in a stretch is then its length. In the figure, ④ is the stretch from 0.4 to 0.6, with chance $0.2$. ⑤ is the stretch from 0.49 to 0.51, with chance $0.02$. ⑥ is the single point 0.5, which sits inside every such stretch however short, so its chance is smaller than every positive number. A chance is never below 0, so it is 0. On a continuous range, chance 0 does not mean impossible: each draw lands on some single point, such as 0.5. Sum 13 also has chance 0, for the different reason that no roll gives it. *Cited:* [Chan, Example 2.37, PDF p. 88](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=88).

```python
# A number drawn uniformly from 0 to 1: the chance of a stretch is its length, and one point has length 0.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 4), layout="constrained")
for y, lo, hi, label in ((2, 0.4, 0.6, "④ 0.4 to 0.6: chance 0.2"), (1, 0.49, 0.51, "⑤ 0.49 to 0.51: chance 0.02"),
                         (0, 0.5, 0.5, "⑥ the point 0.5: chance 0")):
    ax.hlines(y, 0, 1, color="#9aa0aa", linewidth=1.5)
    if hi > lo:
        ax.hlines(y, lo, hi, color="#2563c9", linewidth=12)
    else:
        ax.plot([lo], [y], "o", color="#c2620c", markersize=8)
    ax.text(0.5, y + 0.22, label, ha="center", va="bottom", fontsize=13, fontweight="bold")
ax.set(xlim=(-0.03, 1.03), ylim=(-0.4, 2.75), xticks=[0, 0.2, 0.4, 0.5, 0.6, 0.8, 1], yticks=[], xlabel="the number drawn")
ax.spines[["left", "top", "right"]].set_visible(False)
fig.savefig("events-and-sample-space-one-point.svg", metadata={"Date": None})
```

![Three number lines from 0 to 1. A thick stretch from 0.4 to 0.6 with chance 0.2, a thin stretch from 0.49 to 0.51 with chance 0.02, and a single dot at 0.5 with chance 0|900](assets/events-and-sample-space-one-point.svg)

**How to read this.** Across is the number drawn, and each line is one question about it. The blue length is the chance, so it shrinks from line to line until only a point is left.

**The same for an image.** Take an image of only two pixels, each a brightness from 0 (black) to 1 (white), each drawn uniformly and neither affecting the other. One image is then one point in a square, and a set of images is a region whose chance is its area. In the figure, ⑦ is the region where both brightnesses lie from 0.4 to 0.6, with chance $0.2 \times 0.2 = 0.04$. ⑧ is one exact image, brightness 0.5 and 0.5: a point has no area, so its chance is 0. A model of real images does this with one direction for every pixel value, and it spreads its chance unevenly, still with no chance piled on any one exact image.

```python
# An image of two pixels is a point in a square. With uniform brightnesses, the chance of a set of images is its area.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig, (space, image) = plt.subplots(1, 2, figsize=(10, 5), width_ratios=(3, 1), layout="constrained")
space.add_patch(Rectangle((0.4, 0.4), 0.2, 0.2, facecolor="#dbe7fb", edgecolor="#2563c9", linewidth=2))
space.plot([0.5], [0.5], "o", color="#c2620c", markersize=8)
space.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xlabel="brightness of pixel 1", ylabel="brightness of pixel 2",
          xticks=[0, 0.4, 0.5, 0.6, 1], yticks=[0, 0.4, 0.5, 0.6, 1], title="every two-pixel image is a point")
note = dict(fontsize=13, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="->", color="#1b1d21"),
            bbox=dict(boxstyle="round", facecolor="white", edgecolor="#1b1d21"))
space.annotate("⑦ region of images: chance 0.04", xy=(0.43, 0.42), xytext=(0.5, 0.2), **note)
space.annotate("⑧ one exact image: chance 0", xy=(0.5, 0.51), xytext=(0.5, 0.82), **note)
for k, value in enumerate((0.5, 0.5)):
    image.add_patch(Rectangle((k, 0), 1, 1, facecolor=str(value), edgecolor="#c2620c", linewidth=3))
    image.text(k + 0.5, -0.12, f"pixel {k + 1}\n{value}", ha="center", va="top", fontsize=12)
image.set(xlim=(-0.1, 2.1), ylim=(-0.7, 1.2), aspect="equal", title="the image at the point")
image.axis("off")
fig.savefig("events-and-sample-space-two-pixels.svg", bbox_inches="tight", metadata={"Date": None})
```

![A unit square with the brightness of pixel 1 across and of pixel 2 up. A small blue square from 0.4 to 0.6 on both sides is a region of images with chance 0.04; a dot at 0.5, 0.5 is one exact image with chance 0, drawn beside it as two grey pixels|900](assets/events-and-sample-space-two-pixels.svg)

**How to read this.** Across is the first pixel's brightness and up is the second's, so one point is one whole image. The blue square is a set of images, and its area is its chance. The dot is one image, drawn on the right.

## Events taught in, applied in

Navigation: ⬅️ [[#Why events matter]] | 📋 [[#Table of contents|TOC]]

**Taught in.**

- [Plan 01, events and what the number is attached to](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#3--events-and-what-the-number-is-attached-to): the grid, the events "sum is 7" and "sum is 12", and naming the object 0.1667 belongs to.
- [Chapter 1, section 1.1, an event is a subset](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/01-joint-tables-and-independence.md#11-an-event-is-a-subset): the derivation of the count ratio and the worked sum-7 event.
- [The dice-grid walk, frame 1](https://claude.ai/code/artifact/8a033775-8495-44cf-8502-955310f7b6ae): click an event and its cells are circled beside its number.

**Applied in.** No project has used it yet.

**The learner's earlier note**, `LibreOffice/Learning/Mathematics/Statistics/Statistics.odt`, defines events as "Subset of The Sample Space Used To Represent A Scenario".

> [!note]- How this was checked
> Run on 2026-12-14 by `vault-writer` on the PC (WSL2, Linux), with Python 3.11.13 and matplotlib 3.11.2 from `~/.vault-sandbox`, in a new folder `~/playground/sandbox/events-and-sample-space` that was removed afterwards. The learner ran no command. The output pictures were rendered from the captured text by script. The textbook pages linked here were each opened with pdftotext.
<!-- newcomer-read: round=3 blocking=2 sha=09f99d65d7e2 -->
