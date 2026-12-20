---
aliases: [more events on two dice, two events with the same probability]
sources:
  - "A drip --math walk over plan 01 of the PoE derivation foundations journey, the question about the event sum is at least 10"
standard: vault-note v2
---

# More Events On Two Dice

Up: [[Events And The Sample Space]] · [[Joint Probability]] ➡️

Mathematics, Statistics, Probability. Needs: [[Events And The Sample Space]].

**Two different events can carry the same probability.**

> [!warning]- Unfinished
> - No quiz page for this note yet.

Claims marked stated: 0.

## Two events with the same number

**Where you work.** A terminal with Python 3.6 or later. Make the sandbox folder and go into it:

```bash
mkdir -p ~/playground/sandbox/events-and-sample-space && cd ~/playground/sandbox/events-and-sample-space
```

> [!question]- Answer first: write "sum is at least 10" as a set, give P(A), and compare it with "sum is 7". What does P(A) not tell you?
> Save this as `same_number.py` in the sandbox folder.
>
> ```python
> # Two different events can carry the same probability.
> from itertools import product
>
> omega = set(product(range(1, 7), repeat=2))
> ten_up = {w for w in omega if sum(w) >= 10}
> seven = {w for w in omega if sum(w) == 7}
>
> for name, A in (("sum at least 10", ten_up), ("sum is 7", seven)):
>     print(f"{name}: {' '.join(f'({i},{j})' for i, j in sorted(A))}")
>     print(f"  P(A) = {len(A)}/36 = {len(A) / 36:.4f}")
> print(f"same number: {len(ten_up) == len(seven)}, same set: {ten_up == seven}, outcomes in both: {len(ten_up & seven)}")
> ```
>
> ```bash
> python3 same_number.py
> ```
>
> ![Five output lines: sum at least 10 is (4,6) (5,5) (5,6) (6,4) (6,5) (6,6) with P(A) = 6/36 = 0.1667; sum is 7 is six other pairs with the same 0.1667; same number True, same set False, outcomes in both 0|800](assets/events-and-sample-space-same-number-output.png)
>
> | # | Field | This run | How to read it | Backing |
> |---|---|---|---|---|
> | 1 | sum at least 10 | six pairs from (4,6) to (6,6) | the set: sums 10, 11 and 12 hold 3, 2 and 1 outcomes | shown |
> | 2 | its P(A) | `6/36 = 0.1667` | six members over 36 | shown |
> | 3 | sum is 7 | six pairs on the diagonal | a different set | shown |
> | 4 | its P(A) | `6/36 = 0.1667` | the same number | shown |
> | 5 | comparison | `True`, `False`, `0` | same number, different sets, no outcome in common | shown |
>
> **The number does not say which event is meant.** Two sets with no outcome in common both get 0.1667, so the set has to be stated beside the number.

**Seeing the two sets.** Save the script below in the same folder as `two_sets_figure.py` and run `python3 two_sets_figure.py`, which needs matplotlib. It draws the two events on the same 36 cells, so the six coloured cells of each can be compared by eye.

> [!example]- The script that draws the figure (two_sets_figure.py)
> ```python
> # Two different events on the 36-cell grid with the same probability.
> from pathlib import Path
> import matplotlib
> matplotlib.use("Agg")
> import matplotlib.pyplot as plt
> from matplotlib.patches import Rectangle
>
> BLUE, BLUE_SOFT, ORANGE, ORANGE_SOFT, INK, GREY = "#2563c9", "#dbe7fb", "#c2620c", "#fde8d4", "#1b1d21", "#9aa0aa"
> panels = [
>     ('A = "sum is 7"', lambda i, j: i + j == 7, BLUE, BLUE_SOFT, "P(A) = 6 / 36 = 0.1667"),
>     ('B = "sum is at least 10"', lambda i, j: i + j >= 10, ORANGE, ORANGE_SOFT, "P(B) = 6 / 36 = 0.1667"),
> ]
> fig, axes = plt.subplots(1, 2, figsize=(11, 7), dpi=130)
> for ax, (title, inside, edge, fill, number) in zip(axes, panels):
>     for i in range(1, 7):
>         for j in range(1, 7):
>             hit = inside(i, j)
>             ax.add_patch(Rectangle((j - 1, 6 - i), 1, 1, facecolor=fill if hit else "white",
>                                    edgecolor=edge if hit else GREY, linewidth=2.6 if hit else 0.8,
>                                    zorder=2 if hit else 1))
>             ax.text(j - 0.5, 6 - i + 0.5, f"{i},{j}", ha="center", va="center", zorder=3,
>                     fontsize=11, color=INK if hit else GREY, fontweight="bold" if hit else "normal",
>                     family="monospace")
>     ax.set_xlim(-0.05, 6.05); ax.set_ylim(-0.05, 6.05); ax.set_aspect("equal")
>     ax.set_xticks([x + 0.5 for x in range(6)], range(1, 7)); ax.xaxis.tick_top(); ax.xaxis.set_label_position("top")
>     ax.set_yticks([x + 0.5 for x in range(6)], range(6, 0, -1))
>     ax.set_xlabel("second die", color=INK); ax.set_ylabel("first die", color=INK)
>     ax.tick_params(length=0)
>     for s in ax.spines.values():
>         s.set_visible(False)
>     ax.text(3, 6.85, title, ha="center", va="bottom", fontsize=16, color=edge, fontweight="bold")
>     ax.text(3, -0.3, number, ha="center", va="top", fontsize=15, color=edge, fontweight="bold")
> fig.text(0.5, 0.035, "Same Ω, same number. Compare which cells are coloured.",
>          ha="center", fontsize=12.5, color=INK)
> fig.subplots_adjust(left=0.06, right=0.98, bottom=0.17, top=0.83, wspace=0.18)
> fig.savefig("more-events-on-two-dice-two-sets-one-number.svg")
> ```

![Two 6 by 6 grids of the 36 outcomes, first die down and second die across. Left, sum is 7: the six cells (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) coloured blue, P(A) = 6/36 = 0.1667. Right, sum is at least 10: the six cells (4,6), (5,5), (5,6), (6,4), (6,5), (6,6) coloured orange, P(B) = 6/36 = 0.1667|800](assets/more-events-on-two-dice-two-sets-one-number.svg)

**How to read this.** Down is the first die and across is the second, and one cell is one outcome. The blue diagonal and the orange corner share no cell, and both hold six of the 36. The number under each grid is the same, so the set has to be named beside it.

**Clean up, and prove it.**

```bash
cd ~ && rm -r ~/playground/sandbox/events-and-sample-space
ls ~/playground/sandbox/events-and-sample-space; echo $?
```

You should see `No such file or directory`, then `2`.

**Why this matters.** A probability quoted without its set cannot be checked or conditioned on, because [[Conditional Probability]] needs to know which outcomes to delete.

**Taught in.** [Plan 01, events and what the number is attached to](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#3--events-and-what-the-number-is-attached-to): naming the object a number belongs to.

> [!note]- How this was checked
> Run on 2026-12-14 by `vault-writer` on the PC (WSL2, Linux), with Python 3.11.13 from `~/.vault-sandbox`, in a new folder that was removed afterwards. The learner ran no command. The output picture was rendered from the captured text by script.
>
> The figure was added on 2026-12-15 by `vault-writer`: the script, adapted from the walk's own to save as SVG with the label "(yours)" removed, was run with Python 3.11.13 and matplotlib from `~/.vault-sandbox` in a new folder that was removed afterwards, and the SVG was copied to `assets/`.
