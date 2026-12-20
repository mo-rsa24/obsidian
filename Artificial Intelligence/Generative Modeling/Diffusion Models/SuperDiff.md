---
aliases: [SuperDiff, superposition of diffusion models, Ito density estimator]
standard: vault-note v2
---

# SuperDiff

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Score Function]] and [[Product Of Experts]]. A sibling method is [[Feynman-Kac Correctors]].

**SuperDiff combines several pretrained diffusion models into one sampler, either a mixture (any of them) or an equal-density combination (all of them), by weighting their vector fields with weights found from an Itô estimate of how each model's density changes along the path.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches superdiff writes the rest around it.

## Where to learn this

**SuperDiff**, the superposition of diffusion models, with OR as a mixture and AND as equal density. Also: Itô density estimator.

**Papers**

- Skreta and others 2025, The superposition of diffusion models using the Itô density estimator, arXiv 2412.17762, section 3.2: [page 7](http://127.0.0.1:8766/papers/deep-learning/diffusion-models/compositional-diffusion-models/sampling-composed-models/superposition-of-diffusion-models-using-the-ito-density-estimator.pdf#page=7). Gives the vector field that samples the mixture of M models' densities and says the optimal weights come from the density update formula.

**Our plans and chapters**

- [SuperDiff, derived and placed against the other two](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/31-superdiff-derived-and-placed.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 31. Derives the mixing rule on two Gaussians and runs all three composers.

> [!note]- How this was checked
> The paper's page 7 was opened with pdftotext on 2026-12-11. The plan's title and description were read. No textbook teaches this and no video was read for it, so there are no textbooks or videos groups.
