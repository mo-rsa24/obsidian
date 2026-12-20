---
aliases: [predictor-corrector sampling, predictor corrector sampling, predictor-corrector sampler, corrector step]
standard: vault-note v2
---

# Predictor-Corrector Sampling

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Langevin Dynamics]] and [[Stochastic Differential Equation]]. The same word, corrector, returns in [[Feynman-Kac Correctors]].

**Predictor-corrector sampling alternates a predictor step, which moves the sample to the next lower noise level, with corrector steps, which run Langevin updates at that same noise level to pull the sample back toward that level's density.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches predictor-corrector sampling writes the rest around it.

## Where to learn this

**Predictor-corrector sampling**, a reverse step followed by Langevin steps at the same noise level. Also: predictor corrector sampler, corrector step.

**Videos**

- DeepBean, Continuous-Time Diffusion Models (Song et al., 2021), Predictor-Corrector Sampling, 17:54 to 20:10: [watch](https://www.youtube.com/watch?v=O4iWuYxCVCo&t=1074s). The predictor-corrector sampler of the continuous-time paper, after the reverse process and before the probability-flow ODE. Chapter-timed.

**Our plans and chapters**

- [Predictor-corrector sampling](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/22-predictor-corrector-sampling.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 22. The sampler built on top of Langevin dynamics.
- [The Hamiltonian corrector, and what momentum buys](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/23-the-hamiltonian-corrector.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 23. The corrector step replaced by a Hamiltonian one.

> [!note]- How this was checked
> The video's chapter list was read with `cache-video-chapters.py` on 2026-12-11, and its line is described from the chapter title and the video title only. Each plan's title and description were read. No textbook page was found that teaches predictor-corrector sampling in the sense of diffusion (the hits were an interior-point optimisation algorithm of the same name), so there is no textbooks group.
