---
aliases: [Feynman-Kac corrector, Feynman-Kac correctors, FK corrector, FKC, Feynman-Kac correction]
standard: vault-note v2
---

# Feynman-Kac Correctors

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Annealed Langevin Dynamics]], [[Classifier-Free Guidance]] and [[Product Of Experts]]. A sibling method is [[SuperDiff]].

**A Feynman-Kac corrector gives each running sample a weight carried along its path and resamples by those weights, so the sampler reaches an annealed, guided or product-of-experts distribution that the plain reverse process alone does not follow.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches feynman-kac correctors writes the rest around it.

## Where to learn this

**Feynman-Kac correctors**, one particle-weight update for annealing, guidance and products of experts. Also: FK corrector, FKC.

**Papers**

- Skreta and others 2025, Feynman-Kac correctors in diffusion: annealing, guidance and product of experts, arXiv 2503.02819, the table of the original, annealed and corrected PDE and SDE: [page 5](http://127.0.0.1:8766/papers/deep-learning/diffusion-models/compositional-diffusion-models/sampling-composed-models/feynman-kac-correctors-in-diffusion.pdf#page=5). Sets the original Feynman-Kac equation beside the annealed one and the correction term that fixes it.

**Our plans and chapters**

- [Feynman-Kac correctors: annealing, guidance and products as one](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/26-feynman-kac-correctors.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 26. Derives the weights, then runs the reweighting on a toy.
- [A corrector on the cached trajectories, measured per step](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/27-a-corrector-on-the-cached-trajectories.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 27. Applies a corrector to saved sampling paths.

> [!note]- How this was checked
> The paper's first page and page 5 were opened with pdftotext on 2026-12-11. Each plan's title and description were read. No textbook teaches this, and no video was read for it, so there are no textbooks or videos groups. The paper arXiv 2509.25940, Steer Away From Mode Collisions, is a different method (a training-free corrector on Tweedie means) and sits in 12-scoring-and-rival-methods.
