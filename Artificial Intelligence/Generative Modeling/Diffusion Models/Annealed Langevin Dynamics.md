---
aliases: [annealed Langevin dynamics, annealed Langevin sampling, annealed Langevin, noise-conditional score sampling]
standard: vault-note v2
---

# Annealed Langevin Dynamics

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Langevin Dynamics]] and [[Score Function]]. The word annealing carries three meanings in this journey, set apart in [[Three Things Called Annealing]].

**Annealed Langevin dynamics runs Langevin updates with a score learned at each of a ladder of noise levels, starting at the largest and moving down, so the sample is first guided toward the broad data region and then toward fine detail.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches annealed langevin dynamics writes the rest around it.

## Where to learn this

**Annealed Langevin dynamics**, Langevin updates from large noise scales to small ones. Also: annealed Langevin sampling, annealed Langevin.

**Textbooks**

- The little book of generative AI foundations, section 6.4.2, Annealed Langevin dynamics: [page 130](http://127.0.0.1:8765/machine-learning/the-little-book-of-generative-ai-foundations.pdf#page=130). Learns the score at noise levels σ1 > σ2 > … > σK, starts from N(0, σ1² I), and at each scale applies x ← x + ε s(x, σk) + √(2ε) ξ before moving to the next scale; it says this is progressive refinement from random noise to fine detail.

**Videos**

- IFML course on diffusion models, Lecture 22: Annealed posterior sampling (guest lecture by Advait Parulekar), 3:20 to 11:30: [watch](https://www.youtube.com/watch?v=01UDE9q59ho&t=200s). What annealing means as a chosen path of distributions from a Gaussian to the target, and annealed Langevin dynamics as Langevin steps toward a target that moves with time. Caption-read.
- IFML course on diffusion models, Lecture 22: Annealed posterior sampling (guest lecture by Advait Parulekar), 41:30 to 44:30: [watch](https://www.youtube.com/watch?v=01UDE9q59ho&t=2490s). Sampling a posterior in two stages: Langevin to a Gaussian tilted by the likelihood, then annealed Langevin along tilted distributions to the posterior. Caption-read.
- DeepBean, Score Matching Explained - The Key Idea Behind Diffusion Models, Noise conditional score networks, 20:16 to 23:30: [watch](https://www.youtube.com/watch?v=0OsqNvrsAIY&t=1216s). The score network that takes the noise level as an input, which annealed Langevin needs. Chapter-timed.
- DeepBean, Score Matching Explained - The Key Idea Behind Diffusion Models, NCSN sampling algorithm, 23:30 to 24:37: [watch](https://www.youtube.com/watch?v=0OsqNvrsAIY&t=1410s). The sampling loop of that network: Langevin steps at each noise level in turn. Chapter-timed.

**Our plans and chapters**

- [What is annealed, and along which axis](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/24-what-is-annealed.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 24. Separates the three things the word annealing names.
- [Annealed importance sampling and its price](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/25-annealed-importance-sampling.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 25. The ladder of intermediate targets with a weight carried along it.
- [Explain annealed Langevin dynamics, the worked example](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/sources/annealed-langevin-worked-example/transcript.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, the conversation behind plan 24. Works a hidden-object problem from a probability to a score to annealed steps.

> [!note]- How this was checked
> The textbook page was opened with pdftotext on 2026-12-11 and holds section 6.4.2 and the update rule quoted. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. Each plan's title and description were read. The two IFML lecture 22 rows were read from the video's automatic captions on 2026-12-11 (3:00 to 11:30 and 40:00 to 46:00 whole), so their times are accurate to about 30 seconds; the lecture has no chapter list.
