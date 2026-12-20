---
aliases: [DDIM, denoising diffusion implicit model, DDIM sampler]
standard: vault-note v2
---

# DDIM

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. It samples a network trained exactly as in [[Diffusion Models]], on the noising of [[The Forward Process]].

**DDIM samples a trained diffusion model through a family of non-Markovian reverse steps that keep DDPM's marginals, and with its noise set to zero the sampler is deterministic and can skip most of the steps.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches DDIM writes the rest around it.

## Where to learn this

**DDIM**, the denoising diffusion implicit model. Also: denoising diffusion implicit model, DDIM sampler.

**Textbooks**

- Understanding deep learning, section 18.6: [pages 378 to 379](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=378). Shows on one-dimensional data that the same trained model serves a family of processes: five DDPM trajectories, five deterministic DDIM trajectories and an accelerated sampler that skips steps, each with its histogram against the true density (Figure 18.10).
- Probabilistic machine learning: advanced topics, section 25.5.1: [page 905](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-advanced-topics.pdf#page=905). The non-Markovian forward step q(x_{t−1} ∣ x_t, x_0) and its reverse with the predicted x̂_0, which becomes fully deterministic when σ̃_t² = 0.
- Principles and practice of deep representation learning, section 3.2.2, Sampling a distribution via iterative denoising: [pages 137 to 138](../../../Mathematics/references/textbooks/machine-learning/deep-representation-learning.pdf#page=137). Writes the step x̂_{t_{ℓ−1}} = (σ_{t_{ℓ−1}}/σ_{t_ℓ})x̂_{t_ℓ} + (α_{t_{ℓ−1}} − (σ_{t_{ℓ−1}}/σ_{t_ℓ})α_{t_ℓ})x̄(t_ℓ, x̂_{t_ℓ}) in denoiser form (eq. 3.2.87), names it the DDIM sampler and sets it out as Algorithm 3.1.

**Videos**

- CME296 lecture 1, 1:34:43 to 1:41:26: [watch](https://www.youtube.com/watch?v=tr-CUpw--ck&t=5683s). Builds DDIM as a family q_σ with the same marginals q(x_t ∣ x_0) as DDPM, where σ = 0 gives a deterministic sampler that predicts x_0 at each step. Caption-read.
- CME296 lecture 1, 1:41:26 to 1:46:02: [watch](https://www.youtube.com/watch?v=tr-CUpw--ck&t=6086s). Skips steps along a subsequence τ for a speed-up T/S of about 10 to 50 times, with FID plotted against the number of steps. Caption-read.
- CME296 lecture 1, 1:29:34 to 1:34:43: [watch](https://www.youtube.com/watch?v=tr-CUpw--ck&t=5374s). The problem DDIM solves: about 1,000 sampling steps, and why skipping steps with the stochastic DDPM update degrades quality. Caption-read.
- MIT 6.S183, MIT 6.S183 A Practical Introduction to Diffusion Models, Lecture 1, Deterministic sampling, 36:43 to 40:38: [watch](https://www.youtube.com/watch?v=bBA0Ueb80hg&t=2203s). Deterministic sampling, the DDIM idea, in four minutes. Chapter-timed.
- DeepBean, Continuous-Time Diffusion Models (Song et al., 2021), Probability-Flow ODE, 20:10 to 22:02: [watch](https://www.youtube.com/watch?v=O4iWuYxCVCo&t=1210s). The deterministic ODE that shares its marginals with the diffusion SDE, two minutes. Chapter-timed.

**Papers**

- Chan 2024, Tutorial on diffusion models for imaging and vision, section 2.6: [pages 39 to 43](http://127.0.0.1:8766/papers/deep-learning/diffusion-models/tutorial-on-diffusion-models-for-imaging-and-vision.pdf#page=39). Why DDPM is slow, the noise in the x_{t−1} marginal replaced by an estimate, the DDIM transition distribution (Theorem 2.9), and the sampling step set beside DDPM's.

**Our plans and chapters**

- [DDIM as a discretised probability flow ODE](/home/molef/goal-setting/learning/deep-learning/diffusion-models/00-from-scratch-to-sdxl/textbook/l4-continuous-time/07-ddim-as-a-discretised-ode.md), deep-learning/diffusion-models/00-from-scratch-to-sdxl, volume L4, section 7. Derives the DDIM update as one Euler step in rescaled coordinates and proves that for data at a single point it is exact at any step count.
- [DDIM as a discretised probability flow ODE](/home/molef/goal-setting/learning/deep-learning/diffusion-models/03-score-sde/plans/03-ddim-as-a-discretised-ode.md), deep-learning/diffusion-models/03-score-sde, plan 03. Works the same derivation as a 60-minute sitting, then samples the toy in 10, 50 and 1000 steps with DDIM, the ancestral sampler and plain Euler, and compares all three.
- [DDIM: the non-Markovian chain, and why determinism made the dial readable](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/32-ddim-non-markovian-and-deterministic-limit.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 32. Derives DDIM's family of reverse steps, picks the member the project's scheduler uses, and checks that a fixed start retraces its path.
- [The Stable Diffusion rebuild, rung 24: in x_t's scale the Euler step is the DDIM step](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/rebuild-stable-diffusion-from-fundamentals.md#rung-24-in-x_ts-scale-the-euler-step-is-the-ddim-step), papers/deep-learning/diffusion-models/compositional-diffusion-models, on the paper shelf. Multiplying SDXL's Euler result by √ᾱ gives the DDIM step's latent, 225.4 long, equal entrywise to within 4.3 × 10⁻⁷.
- [Stable Diffusion, read through a small network, section 9: one Euler step in the noise level is the DDIM step](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/stable-diffusion-read-through-a-small-network.md#9-one-euler-step-in-the-noise-level-is-the-ddim-step), papers/deep-learning/diffusion-models/compositional-diffusion-models, on the paper shelf. Dividing by √ᾱ, stepping σ from 4/3 to 3/4 along the guided prediction and multiplying by the new √ᾱ gives the DDIM step's next latent.

**Scenes**

- [The SDXL notebook in ten parts, The DDIM step](https://claude.ai/artifact/1GayZthQkRL4FmukdCV9WW#nb-infer). The clean latent predicted from the noise, then re-noised to the earlier step.
- [SDXL pipeline map, Scheduler](https://claude.ai/artifact/96WQEXeRKy357BEFe8iYEf#scheduler). The clean guess x̂₀ = x̃ − σε̂, then one Euler step toward it.
- [SDXL code walk, Sampler: the clean guess, then one Euler step along the line to it](https://claude.ai/artifact/HAq4Qwm2HwHcF3E8Ad325i#euler_step). No noise added, the clean guess, the slope of the line to it and the step σ′ − σ = −0.0971.
- [Readout Guidance loop walk, Ordinary sampler: the DDIM step, stochastic at η = 1](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#h_ddim). The clean guess, then the step to the next timestep with fresh noise at η = 1.
- [Readout Guidance loop walk, Ordinary sampler: the normal step after the push](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#p_step). The U-Net run again on the moved latent and the DDIM step taken, two forwards and one backward per guided step.
- [CO3 Corrector Round, Three estimates](https://claude.ai/artifact/9hHS8hf9vtTWHikPVcm52x#estimates). Guidance moving each noise prediction along a line, and the Tweedie estimate as √ᾱ times the clean-latent guess.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook and paper page range was read in the PDF with pdftotext; the textbook pages were found through the books' back-of-book indexes ("DDIM" and "denoising diffusion implicit model"). Understanding deep learning's other index page, PDF page 384, is a notes paragraph and has no line. The three CME296 rows were read in its caption-read lecture map under `~/.claude/cache/captions/` and paraphrase the map. The video lessons index sections "DDIM" and "DDIM as an ODE solver" cite the same lecture from 1:29:49, a start time read separately from the captions; the map rows are used here. Each plan and chapter was read at its title and description.
