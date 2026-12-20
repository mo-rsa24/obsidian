# Conditional Probability: illustrated map

The drawn pictures for the vault note [[Conditional Probability]]. `3 prompts · 0 rendered · 3 waiting`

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

1. [[Conditional Probability]]: subject, one sheet. A vault note has no scope above it, so the chain is one link.

## Art direction

Navigation: ⬅️ [Abstraction chain](#abstraction-chain) | 📋 [TOC](#table-of-contents) | [Reference images](#reference-images) ➡️

Empty, the default. Zoom depth: one level, the form and the mechanism, composed by the deep-dive sheet. The style paragraph is embedded verbatim at the head of every prompt. Cell positions and numbers must be exact, so every picture is drawn by a deterministic figure script.

## Reference images

Navigation: ⬅️ [Art direction](#art-direction) | 📋 [TOC](#table-of-contents) | [Meaning palette](#meaning-palette) ➡️

Pass the note's code-drawn figure `conditional-probability-delete-then-rescale.svg` and its output picture `conditional-probability-delete-rescale-output.png` as references, so the cell positions, counts and colours are copied and not redrawn.

## Meaning palette

Navigation: ⬅️ [Reference images](#reference-images) | 📋 [TOC](#table-of-contents) | [Glyph vocabulary](#glyph-vocabulary) ➡️

Purple: A and B together. Orange: B without A. Grey: outcomes B has ruled out. Numbered markers on the deep-dive sheet are the round filled circles of the output picture and carry no other meaning.

## Glyph vocabulary

Navigation: ⬅️ [Meaning palette](#meaning-palette) | 📋 [TOC](#table-of-contents) | [Reading axes](#reading-axes) ➡️

A square cell holding a chance such as 1/6 is one outcome. A 6 by 6 grid is the sample space. A crossed-out cell reading 0 is a deleted outcome. All primary tier.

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
Save as: `../Mathematics/Statistics/Probability/assets/conditional-probability-the-form.webp`

Visual thesis: Learning B deletes the outcomes B rules out and leaves six survivors that carry the whole chance.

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

Scene: Left: the 6 by 6 grid titled "before: every outcome carries 1/36", every cell reading 1/36, the six cells (4,6), (5,5), (5,6), (6,4), (6,5), (6,6) tinted. Right: the same grid titled "after learning B: delete 30, rescale 6", the 30 other cells crossed out and reading 0, and the six survivors bordered and reading 1/6, with (4,6), (6,4), (6,5) and (6,6) purple and (5,5) and (5,6) orange. Under the left grid: "B has 6 cells, so P(B) = 6/36 = 0.1667". Under the right grid: "A and B: 4 of the 6 survivors, P(A|B) = 4/6 = 0.6667".

Cast: two grids.

Flows: one arrow from the left grid to the right grid labelled "B happened".

Text in the image, spelled exactly: "before: every outcome carries 1/36", "after learning B: delete 30, rescale 6", "B happened", "1/36", "1/6", "0", "B has 6 cells, so P(B) = 6/36 = 0.1667", "A and B: 4 of the 6 survivors, P(A|B) = 4/6 = 0.6667"

Exclusions: no third grid, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: The survivors are exactly (4,6), (5,5), (5,6), (6,4), (6,5), (6,6); the purple ones are (4,6), (6,4), (6,5), (6,6) and the orange ones are (5,5) and (5,6); 30 cells are crossed out. Every label in the image, exactly: "before: every outcome carries 1/36", "after learning B: delete 30, rescale 6", "B happened", "1/36", "1/6", "0", "B has 6 cells, so P(B) = 6/36 = 0.1667", "A and B: 4 of the 6 survivors, P(A|B) = 4/6 = 0.6667".

### Prompt 2 (Subject): The mechanism

Navigation: ⬅️ [Prompt 1 (Subject): The form](#prompt-1-subject-the-form) | 📋 [TOC](#table-of-contents) | [Prompt 3 (Subject capstone): The deep-dive sheet](#prompt-3-subject-capstone-the-deep-dive-sheet) ➡️

[planned] ⏳ not rendered
Save as: `../Mathematics/Statistics/Probability/assets/conditional-probability-the-mechanism.webp`

Visual thesis: Every survivor is multiplied by the same factor, 1/P(B) = 6, and the six new shares add to 1.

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

Scene: Left panel, titled "one survivor": a cell reading 1/36, an arrow labelled "× 6" to a cell reading 1/6. Right panel, titled "the six survivors": a row of six cells each reading 1/6, four purple and two orange, with a bracket under them reading "6 × 1/6 = 1" and a second bracket under the four purple ones reading "4 × 1/6 = 4/6".

Cast: two cells, one arrow, six cells, two brackets.

Flows: the 1/36 cell to the 1/6 cell.

Text in the image, spelled exactly: "one survivor", "1/36", "× 6", "1/6", "the six survivors", "6 × 1/6 = 1", "4 × 1/6 = 4/6"

Exclusions: no seventh cell, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: Six cells in the row, four purple and two orange, each 1/6; the arrow carries "× 6". Every label in the image, exactly: "one survivor", "1/36", "× 6", "1/6", "the six survivors", "6 × 1/6 = 1", "4 × 1/6 = 4/6".

### Prompt 3 (Subject capstone): The deep-dive sheet

Navigation: ⬅️ [Prompt 2 (Subject): The mechanism](#prompt-2-subject-the-mechanism) | 📋 [TOC](#table-of-contents) | [Process lane](#process-lane) ➡️

[planned] ⏳ not rendered
Save as: `../Mathematics/Statistics/Probability/assets/conditional-probability-deep-dive-sheet.webp`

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

Scene: Pane 1, The form: compact copy of prompt 1. Pane 2, The mechanism: compact copy of prompt 2. Pane 3, The run: the captured run printed verbatim below the line "$ python3 conditioning_check.py", with round numbered markers 1 to 6 placed as in the output picture beside the note. Pane 4, Reading it: four cards: "delete what B rules out", "multiply by 1/P(B)", "the shares add to 1", "no survivors, no answer".

The captured run:
survivors: 6 of 36, P(B) = 1/6 = 0.1667
factor 1/P(B) = 6, each survivor: 1/36 -> 1/6
shares add to 1
P(A|B) = 2/3 = 0.6667, against P(A) = 1/2
B = sum is 13: P(B) = 0, so there is nothing left to rescale

Cast: two compact reminder drawings, the output block, four cards.

Flows: none between panes.

Text in the image, spelled exactly: "The form", "The mechanism", "The run", "Reading it", "$ python3 conditioning_check.py", the 5 run lines as captured, and the four card titles.

Exclusions: no fifth pane, no altered output text or spacing, no paragraphs of text, no legend, no decorative icons, no watermark, no crossing arrows, no arrow terminating in whitespace.
```

Faithfulness note: The run lines match the captured run character for character, leading spaces included; markers 1 to 6 sit on the same lines as in the output picture. Every label in the image, exactly: "The form", "The mechanism", "The run", "Reading it", "$ python3 conditioning_check.py", the 5 run lines as captured, and the four card titles: "delete what B rules out", "multiply by 1/P(B)", "the shares add to 1", "no survivors, no answer".

## Process lane

Navigation: ⬅️ [Prompt 3 (Subject capstone): The deep-dive sheet](#prompt-3-subject-capstone-the-deep-dive-sheet) | 📋 [TOC](#table-of-contents)

None. A vault note's section has no plan tree to draw over it.
