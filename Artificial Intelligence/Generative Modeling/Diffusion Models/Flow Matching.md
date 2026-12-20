---
aliases: [flow matching, conditional flow matching, CFM]
standard: vault-note v2
---

# Flow Matching

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Stochastic Differential Equation]] and [[Probability Flow ODE]].

**Flow matching trains a network to output the velocity of a chosen probability path that carries noise to data, by regressing on a per-example conditional velocity, and then generates by running that velocity field as an ordinary differential equation.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches flow matching writes the rest around it.

## Where to learn this

**Flow matching**, regressing on a velocity along a chosen path from noise to data. Also: conditional flow matching, CFM.

**Videos**

- Peter Holderrieth (MIT 6.S184), MIT 6.S184: Flow Matching and Diffusion Models - Lecture 02: Flow Matching (2026), Probability paths, 3:25 to 5:19: [watch](https://www.youtube.com/watch?v=PNkMKWW8Khw&t=205s). The path of densities from noise to data that flow matching is built on. Chapter-timed.
- Peter Holderrieth (MIT 6.S184), MIT 6.S184: Flow Matching and Diffusion Models - Lecture 02: Flow Matching (2026), Conditional vector fields, 17:26 to 20:39: [watch](https://www.youtube.com/watch?v=PNkMKWW8Khw&t=1046s). The velocity field for one data point, the thing the network regresses on. Chapter-timed.
- Peter Holderrieth (MIT 6.S184), MIT 6.S184: Flow Matching and Diffusion Models - Lecture 02: Flow Matching (2026), Regression based training, 52:35 to 56:41: [watch](https://www.youtube.com/watch?v=PNkMKWW8Khw&t=3155s). Why training becomes a plain regression. Chapter-timed.
- Peter Holderrieth (MIT 6.S184), MIT 6.S184: Flow Matching and Diffusion Models - Lecture 02: Flow Matching (2026), The training algorithm, 1:03:24 to 1:07:40: [watch](https://www.youtube.com/watch?v=PNkMKWW8Khw&t=3804s). The training loop written out. Chapter-timed.

**Our plans and chapters**

- [Flow matching on two moons](/home/molef/goal-setting/learning/deep-learning/diffusion-models/04-schrodinger-bridges/plans/06-flow-matching-on-two-moons.md), deep-learning/diffusion-models/04-schrodinger-bridges, plan 06. Types flow matching from straight interpolants on a two-moons dataset.
- [Diffusion as a one-sided bridge](/home/molef/goal-setting/learning/deep-learning/diffusion-models/04-schrodinger-bridges/plans/05-diffusion-as-a-one-sided-bridge.md), deep-learning/diffusion-models/04-schrodinger-bridges, plan 05. Places diffusion and flow matching under one bridge framework.

> [!note]- How this was checked
> Each video's chapter list was read with `cache-video-chapters.py` on 2026-12-11, and each video line is described from its chapter title and the video title only. Each plan's title and description were read. No textbook page was found that teaches flow matching (the only hit in the shelf is one loss formula in a chapter on image generation), so there is no textbooks group.
