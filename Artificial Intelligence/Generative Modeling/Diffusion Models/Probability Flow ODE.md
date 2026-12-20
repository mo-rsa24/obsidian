---
aliases: [probability flow ODE, probability-flow ODE, PF-ODE]
standard: vault-note v2
---

# Probability Flow ODE

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Stochastic Differential Equation]] and [[Score Function]]. Its discrete cousin is [[DDIM]].

**The probability flow ODE is an ordinary differential equation with no noise term whose trajectories have the same distribution at every time as the diffusion SDE's, so a sample can be generated deterministically from a starting point.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches probability flow ode writes the rest around it.

## Where to learn this

**Probability flow ODE**, the noise-free equation with the same marginals as the diffusion SDE. Also: PF-ODE.

**Textbooks**

- Probabilistic machine learning: advanced topics, section 25.4, Continuous time models using differential equations: [page 902](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-advanced-topics.pdf#page=902). Names the probability flow ODE, solves it with any ODE solver as x(t) = x(0) + ∫ h dτ, and says that starting from different random states gives the same marginals as the SDE.

**Videos**

- DeepBean, Continuous-Time Diffusion Models (Song et al., 2021), Probability-Flow ODE, 20:10 to 22:02: [watch](https://www.youtube.com/watch?v=O4iWuYxCVCo&t=1210s). The probability-flow ODE in two minutes, straight after predictor-corrector sampling. Chapter-timed.

**Our plans and chapters**

- [The probability flow ODE: the same density movie with the noise removed](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/30-the-probability-flow-ode.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 30. Runs the density through the SDE and the ODE and compares.
- [DDIM: the non-Markovian chain, and why determinism made the dial readable](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/32-ddim-non-markovian-and-deterministic-limit.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 32. The discrete sampler whose limit is this ODE.

> [!note]- How this was checked
> The textbook page was opened with pdftotext on 2026-12-11 and holds the sentence naming the probability flow ODE, equation 25.48 and the same-marginals remark. The video's chapter list was read with `cache-video-chapters.py`, and its line is described from the chapter title and the video title only. Each plan's title and description were read.
