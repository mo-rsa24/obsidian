# Joint Probability: illustrated map

The drawn pictures for the vault note [[Joint Probability]]. `3 prompts · 0 rendered · 3 waiting`

## Table of contents

- [Abstraction chain](#abstraction-chain)
- [Art direction](#art-direction)
- [Reference images](#reference-images)
- [Meaning palette](#meaning-palette)
- [Glyph vocabulary](#glyph-vocabulary)
- [Reading axes](#reading-axes)
- [Devices in play](#devices-in-play)
- [Subject lane](#subject-lane)
- [Prompt 1 (Subject): The form](#prompt-1-subject-the-form)
- [Prompt 2 (Subject): The mechanism](#prompt-2-subject-the-mechanism)
- [Prompt 3 (Subject capstone): The deep-dive sheet](#prompt-3-subject-capstone-the-deep-dive-sheet)
- [Process lane](#process-lane)

## Abstraction chain

Navigation: 📋 [TOC](#table-of-contents) | [Art direction](#art-direction) ➡️

1. [[Joint Probability]]: subject, one sheet. A vault note has no scope above it, so the chain is one link.

## Art direction

Navigation: ⬅️ [Abstraction chain](#abstraction-chain) | 📋 [TOC](#table-of-contents) | [Reference images](#reference-images) ➡️

Empty, the default. Zoom depth: one level, the form and the mechanism, composed by the deep-dive sheet. The style paragraph is embedded verbatim at the head of every prompt. Cell positions and numbers must be exact, so every picture is drawn by a deterministic figure script.

## Reference images

Navigation: ⬅️ [Art direction](#art-direction) | 📋 [TOC](#table-of-contents) | [Meaning palette](#meaning-palette) ➡️

Pass the note's code-drawn figure `joint-probability-the-table-from-the-grid.svg` and its output picture `joint-probability-counts-output.png` as references, so the cell positions, counts and colours are copied and not redrawn.

## Meaning palette

Navigation: ⬅️ [Reference images](#reference-images) | 📋 [TOC](#table-of-contents) | [Glyph vocabulary](#glyph-vocabulary) ➡️

Purple: A and B together. Blue: A without B. Orange: B without A. Grey: neither. Numbered markers on the deep-dive sheet are the round filled circles of the output picture and carry no other meaning.

## Glyph vocabulary

Navigation: ⬅️ [Meaning palette](#meaning-palette) | 📋 [TOC](#table-of-contents) | [Reading axes](#reading-axes) ➡️

A square cell holding a pair such as 4,6 is one outcome. A 6 by 6 grid is the sample space. A 2 by 2 box of counts with totals on its edges is the joint table. All primary tier.

## Reading axes

Navigation: ⬅️ [Glyph vocabulary](#glyph-vocabulary) | 📋 [TOC](#table-of-contents) | [Devices in play](#devices-in-play) ➡️

On every grid the first die runs down and the second across, both 1 to 6. On every table, rows ask A and columns ask B. Panels read left to right.

## Devices in play

Navigation: ⬅️ [Reading axes](#reading-axes) | 📋 [TOC](#table-of-contents) | [Subject lane](#subject-lane) ➡️

Numbered markers only on the deep-dive sheet's run pane, matching the rendered output picture. No step badges or phase containers.

## Subject lane

Navigation: ⬅️ [Devices in play](#devices-in-play) | 📋 [TOC](#table-of-contents) | [Prompt 1 (Subject): The form](#prompt-1-subject-the-form) ➡️

The form, the mechanism, then the deep-dive sheet that composes them with the run's output.

### Prompt 1 (Subject): The form

Navigation: ⬅️ [Subject lane](#subject-lane) | 📋 [TOC](#table-of-contents) | [Prompt 2 (Subject): The mechanism](#prompt-2-subject-the-mechanism) ➡️

[planned] ⏳ not rendered
Save as: `../Mathematics/Statistics/Probability/assets/joint-probability-the-form.webp`

Visual thesis: Two questions about one roll give four groups of outcomes, and the four counts fill a 2 by 2 table with totals on its edges.

```
Style: no named house style is imposed, but the result is a clean, welcoming UI-grade picture
and never a wireframe. Every component gets an icon, an emoji or a small illustration of what it
actually is; a real product carries its official logo only where the component is that product;
a physical thing (a RAM stick, a building, a server rack, a phone) is drawn as the real object,
not a labelled box. Cards and panels are rounded, with a thin coloured border, a soft drop shadow
and a lightly tinted background that tells groups apart; grey is kept for secondary text,
dividers and things that are off or inactive. Light background, generous spacing, a clear type
hierarchy. Any colour the prompt names a meaning for keeps that meaning alone. Beyond that, let
the composition and visual treatment that best communicate this subject emerge from the context
below, rather than from an imposed convention.

Production: deterministic figure script, one row read at 800 px wide, labels at least 18 px.

Scene: Left: the 6 by 6 grid of the 36 outcomes, first die down and second die across, titled "the 36 outcomes, one colour per group", each cell coloured by its two answers: purple for (4,6), (6,4), (6,5) and (6,6); blue for the other 14 cells with an even first die; orange for (5,5) and (5,6); grey for the remaining 16. Right: a 2 by 2 table with columns "B sum ≥ 10" and "not B" and rows "A first die even" and "not A", the cells 4 (purple), 14 (blue), 2 (orange), 16 (grey), a "row total" column reading 18 and 18, a "column total" row reading 6 and 30, and 36 in the corner.

Cast: one grid, one table.

Flows: each colour group of the grid to its cell of the table.

Text in the image, spelled exactly: "the 36 outcomes, one colour per group", "B sum ≥ 10", "not B", "A first die even", "not A", "row total", "column total", "4", "14", "2", "16", "18", "6", "30", "36", "Inside cells count both answers at once (joint). The totals in the margins count one answer (marginal)."

Exclusions: no extra colour group, no probability on a single grid cell, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: The purple cells are exactly (4,6), (6,4), (6,5), (6,6); orange are (5,5) and (5,6); blue are the other 14 cells in rows 2, 4 and 6; grey are the other 16. The table cells are 4, 14, 2, 16 with edges 18, 18, 6, 30 and 36 in the corner. Every label in the image, exactly: "the 36 outcomes, one colour per group", "B sum ≥ 10", "not B", "A first die even", "not A", "row total", "column total", "4", "14", "2", "16", "18", "6", "30", "36", "Inside cells count both answers at once (joint). The totals in the margins count one answer (marginal)."

### Prompt 2 (Subject): The mechanism

Navigation: ⬅️ [Prompt 1 (Subject): The form](#prompt-1-subject-the-form) | 📋 [TOC](#table-of-contents) | [Prompt 3 (Subject capstone): The deep-dive sheet](#prompt-3-subject-capstone-the-deep-dive-sheet) ➡️

[planned] ⏳ not rendered
Save as: `../Mathematics/Statistics/Probability/assets/joint-probability-the-mechanism.webp`

Visual thesis: An edge is its row or column of cells added up, and two tables can share every edge while differing inside.

```
Style: no named house style is imposed, but the result is a clean, welcoming UI-grade picture
and never a wireframe. Every component gets an icon, an emoji or a small illustration of what it
actually is; a real product carries its official logo only where the component is that product;
a physical thing (a RAM stick, a building, a server rack, a phone) is drawn as the real object,
not a labelled box. Cards and panels are rounded, with a thin coloured border, a soft drop shadow
and a lightly tinted background that tells groups apart; grey is kept for secondary text,
dividers and things that are off or inactive. Light background, generous spacing, a clear type
hierarchy. Any colour the prompt names a meaning for keeps that meaning alone. Beyond that, let
the composition and visual treatment that best communicate this subject emerge from the context
below, rather than from an imposed convention.

Production: deterministic figure script, two panels side by side, read at 800 px wide, labels at least 18 px.

Scene: Left panel, titled "an edge adds its cells": the A row of the table with cells 4 and 14, a plus sign between them and an equals sign leading to 18, labelled "4 + 14 = 18", and under it the B column with cells 4 and 2 leading to 6, labelled "4 + 2 = 6". Right panel, titled "same edges, different inside": two small 2 by 2 tables side by side, "A against B" with cells 4, 14, 2, 16 and "A against D (doubles)" with cells 3, 15, 3, 15, both with edges 18, 18, 6, 30.

Cast: one row sum, one column sum, two small tables.

Flows: the two cells of the row to the total, the two cells of the column to the total.

Text in the image, spelled exactly: "an edge adds its cells", "4 + 14 = 18", "4 + 2 = 6", "same edges, different inside", "A against B", "A against D (doubles)", "4", "14", "2", "16", "3", "15", "18", "6", "30"

Exclusions: no third table, no probability written on a single cell, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: The first small table has cells 4, 14, 2, 16 and the second has 3, 15, 3, 15; both show edges 18, 18, 6, 30. Every label in the image, exactly: "an edge adds its cells", "4 + 14 = 18", "4 + 2 = 6", "same edges, different inside", "A against B", "A against D (doubles)", "4", "14", "2", "16", "3", "15", "18", "6", "30".

### Prompt 3 (Subject capstone): The deep-dive sheet

Navigation: ⬅️ [Prompt 2 (Subject): The mechanism](#prompt-2-subject-the-mechanism) | 📋 [TOC](#table-of-contents) | [Process lane](#process-lane) ➡️

[planned] ⏳ not rendered
Save as: `../Mathematics/Statistics/Probability/assets/joint-probability-deep-dive-sheet.webp`

Visual thesis: The form and the mechanism above the numbered run, each output line tied to its reading.

```
Style: no named house style is imposed, but the result is a clean, welcoming UI-grade picture
and never a wireframe. Every component gets an icon, an emoji or a small illustration of what it
actually is; a real product carries its official logo only where the component is that product;
a physical thing (a RAM stick, a building, a server rack, a phone) is drawn as the real object,
not a labelled box. Cards and panels are rounded, with a thin coloured border, a soft drop shadow
and a lightly tinted background that tells groups apart; grey is kept for secondary text,
dividers and things that are off or inactive. Light background, generous spacing, a clear type
hierarchy. Any colour the prompt names a meaning for keeps that meaning alone. Beyond that, let
the composition and visual treatment that best communicate this subject emerge from the context
below, rather than from an imposed convention.

Production: deterministic figure script, four full-width panes stacked, read at 800 px wide, output text at least 20 px, no wrapped output lines, narrow monospace face sized so the longest line fits.

Scene: Pane 1, The form: compact copy of prompt 1. Pane 2, The mechanism: compact copy of prompt 2. Pane 3, The run: the captured run printed verbatim below the line "$ python3 joint_table.py", with round numbered markers 1 to 7 placed as in the output picture beside the note. Pane 4, Reading it: four cards: "name both questions", "cells count both", "edges count one", "same edges can hide different insides".

The captured run:
A (first die even) against B (sum at least 10), counts out of 36
          yes   no  total
A           4   14     18
not A       2   16     18
total       6   30     36
P(A,B) = 4/36 = 0.1111

A (first die even) against D (doubles), counts out of 36
          yes   no  total
A           3   15     18
not A       3   15     18
total       6   30     36
P(A,D) = 3/36 = 0.0833

same edges: True, same inside: False

Cast: two compact reminder drawings, the output block, four cards.

Flows: none between panes.

Text in the image, spelled exactly: "The form", "The mechanism", "The run", "Reading it", "$ python3 joint_table.py", the 15 run lines as captured, and the four card titles.

Exclusions: no fifth pane, no altered output text or spacing, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: The run lines match the captured run character for character, leading spaces included; markers 1 to 7 sit on the same lines as in the output picture. Every label in the image, exactly: "The form", "The mechanism", "The run", "Reading it", "$ python3 joint_table.py", the 15 run lines as captured, and the four card titles: "name both questions", "cells count both", "edges count one", "same edges can hide different insides".

## Process lane

Navigation: ⬅️ [Prompt 3 (Subject capstone): The deep-dive sheet](#prompt-3-subject-capstone-the-deep-dive-sheet) | 📋 [TOC](#table-of-contents)

None. A vault note's section has no plan tree to draw over it.
