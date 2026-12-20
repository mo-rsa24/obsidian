---
aliases: [marginal distribution, marginal, marginal density, marginal probability, marginal PMF, marginal PDF, marginalise, marginalize, marginalising, marginalizing, marginalised, marginalized, marginalisation, marginalization, summing out, integrating out]
link-skip-in: [finance/, system-design/]
link-skip: [marginal rate, marginal tax, marginal tax rate, marginal cost, marginal revenue]
standard: vault-note v2
---

# Marginal Distribution

Up: [[Distributions]]

Mathematics, Statistics, Distributions. [[Probability Density Function]] holds the card for the densities a marginal is taken from, and [[Phi And Q]] uses the marginal pass rates of a 2 by 2 table.

**A marginal distribution is the distribution of one variable on its own, found from a joint distribution by summing (or, for densities, integrating) over every value of the other variables.**

> [!warning]- Unfinished
> - The general explanation, for random variables and densities, is not written yet. Only the edges of a table of counts are written here, and the card holds the rest, under Where to learn this.
> - No quiz page for this note yet.

Claims marked stated: 0.

## Marginals of a table of counts

Textbook: [Introduction to probability for data science, Definition 5.3, the marginal PMF, PDF p. 266](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=266)

**The marginal chance of one answer is the total on the edge of a joint table: add the cells of its row or column, and the other question drops out.**

On the table of two dice questions, A is "the first die is even" and B is "the sum is at least 10". The cells for A are 4 (with B) and 14 (without B), out of 36.

$$P(A) = P(A, B) + P(A, \text{not } B) = \frac{4}{36} + \frac{14}{36} = \frac{18}{36} = 0.5, \qquad P(B) = \frac{4}{36} + \frac{2}{36} = \frac{6}{36} = 0.1667$$

This is summing out: the answer to the other question is added away. *Cited:* [Chan, Definition 5.3](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=266) for the sum over the other variable. *Shown:* markers 3 and 4 in [[Joint Probability#Reading the counting output]], where the table, its picture and the run are.

**Why this matters.** The edges alone cannot tell two tables apart: A against doubles has the same edges 18, 18, 6 and 30 and a different inside, as [[Joint Probability#The consequence: the edges cannot decide the inside]] shows.

**Taught in.** [Plan 01, task 2, build the two joint tables](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/01-probability-you-can-compute.md#2--build-the-two-joint-tables-that-decide-independence): the edges read off a 2 by 2 table of counts.

## Where to learn this

**Marginal distribution**, one variable's distribution with the others summed or integrated out. Also: marginal, marginalise, marginal density, marginal probability, summing out, integrating out.

**Textbooks**

- Introduction to probability for data science, section 5.1.5: [page 266](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=266). Defines the marginal PMF and the marginal PDF (Definition 5.3) and works the marginals of a uniform joint density (Example 5.7).
- Pattern recognition and machine learning, section 1.2: [pages 32 to 33](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=32). The sum rule derived from counts in a grid of cells (Figure 1.10), with p(X) named the marginal probability because it is found by summing out Y (equation 1.10).
- Deep learning textbook, section 3.4: [pages 74 to 75](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=74). The marginal probability by the sum rule for discrete variables and by an integral for continuous ones, and where the name comes from.
- Mathematics for machine learning, section 6.3: [pages 189 to 190](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=189). The sum rule, also called the marginalization property, beside the product rule and Bayes' theorem.
- Understanding deep learning, appendix C.1.2: [page 463](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=463). Marginalization drawn on a joint distribution and its two marginals (Figure C.1).

**Videos**

- CS229 lecture 3, 23:01 to 26:37: [watch](https://www.youtube.com/watch?v=Mi8wnYc1m04&t=1381s). Joint and marginal densities, integrating one variable out. Chapter-timed, from the video lessons index.
- CME296 lecture 1, 46:33 to 56:16: [watch](https://www.youtube.com/watch?v=tr-CUpw--ck&t=2793s). Reviews marginalisation over T variables while setting up diffusion training, and shows that summing over every noise trajectory is intractable. Caption-read.
- CME296 lecture 3, 1:01:02 to 1:11:18: [watch](https://www.youtube.com/watch?v=agN3AlfGFrk&t=3662s). Builds the marginal probability path of flow matching as a mixture of conditional paths over the training points. Caption-read.

**Our plans and chapters**

- [Read a joint, a marginal and a conditional off one table](/home/molef/goal-setting/learning/deep-learning/generative-models/03-sampling-from-a-graph/plans/01-joint-marginal-conditional.md), deep-learning/generative-models/03-sampling-from-a-graph, plan 01. Works marginals on the fuel gauge's eight-row table.
- [2. Joint and marginal: summing out and integrating out](/home/molef/goal-setting/learning/mathematics/statistics/conditional-expectation/textbook/02-joint-and-marginal-summing-out.md), mathematics/statistics/conditional-expectation, chapter 02. Gets each variable's own distribution from a joint table, then from a joint density.
- [Sum a latent out to get a mixture](/home/molef/goal-setting/learning/deep-learning/generative-models/03-sampling-from-a-graph/plans/28-mixture-as-a-marginal.md), deep-learning/generative-models/03-sampling-from-a-graph, plan 28. A Gaussian mixture read as the marginal of x once the cluster label z is summed out.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook range was read with pdftotext, after finding it through the books' back-of-book indexes and the shelf index's chapter tables. The CS229 row is copied from the video lessons index, section "Expectation and marginals". The two CME296 rows were read in their caption-read lecture map. Each plan and chapter was read at its title and description. [[Phi And Q]] owns "marginal normalization", which is a different phrase, so no alias clashes. The bare word "marginal" is an alias: in a sample of 25 learning-tree lines, 21 meant a probability marginal and 4 were finance (a marginal rate, a marginal tax rate), which the link-skip phrases exclude.
