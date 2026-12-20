---
aliases: [classifier guidance, classifier-guided diffusion, guidance by a classifier, CG]
standard: vault-note v2
---

# Classifier Guidance

Up: [[Diffusion Models]]

Artificial Intelligence, Generative Modeling, Diffusion Models. Needs: [[Score Function]] and [[Classifier]]. Its classifier-free sibling is [[Classifier-Free Guidance]], and how a guidance scale differs from a temperature is in [[Three Things Called Annealing]].

**Classifier guidance steers a diffusion model toward a class by adding to its unconditional prediction the gradient of a separately trained classifier's log probability for that class, scaled by a strength γ, where the classifier has been trained on noisy images at every noise level.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches classifier guidance writes the rest around it.

## Where to learn this

**Classifier guidance**, the push ∇ log p(y | x_t) added to the denoiser's output. Also: classifier-guided diffusion, CG.

**Textbooks**

- Principles and practice of deep representation learning, section 7.4.1, Class-conditioned image generation: [page 312](http://127.0.0.1:8765/machine-learning/deep-representation-learning.pdf#page=312). Equation 7.4.9 adds a classifier gradient to an unconditional denoiser, 7.4.10 scales it by γ, and the text says why: a trained classifier's probability for the right class was often only about 0.5, too weak a signal until γ went above 1.

**Videos**

- DeepBean, Guidance in Diffusion Models: Classifier-Free & Beyond, Classifier Guidance, 6:59 to 13:46: [watch](https://www.youtube.com/watch?v=yjIEeiKeMbo&t=419s). Classifier guidance as the first guidance method, before the classifier-free one. Chapter-timed.
- Peter Holderrieth (MIT 6.S184), Lecture 03B, Classifier-free Guidance, Classifier guidance, 8:36 to 19:49: [watch](https://www.youtube.com/watch?v=8oWZ1bHwyRI&t=516s). Classifier guidance derived from the guided score. Chapter-timed.
- MIT 6.S183, A Practical Introduction to Diffusion Models, Lecture 3, Classifier guidance, 4:54 to 17:27: [watch](https://www.youtube.com/watch?v=EUNr6Z_xbCA&t=294s). Classifier guidance in a practical lecture, before classifier-free guidance. Chapter-timed.

**Our plans and chapters**

- [The line toy, and noise prediction as the score](/home/molef/goal-setting/learning/deep-learning/diffusion-models/13-classifier-guidance-by-hand/plans/00-the-line-toy-and-noise-as-the-score.md), deep-learning/diffusion-models/13-classifier-guidance-by-hand, plan 00. Builds the toy you keep using and ties drawn noise to the score.
- [The guided noise prediction, derived](/home/molef/goal-setting/learning/deep-learning/diffusion-models/13-classifier-guidance-by-hand/plans/01-the-guided-noise-prediction-derived.md), deep-learning/diffusion-models/13-classifier-guidance-by-hand, plan 01. Puts the middle of the toy through the guided prediction by hand and gets −0.48.
- [The guided step built](/home/molef/goal-setting/learning/deep-learning/diffusion-models/13-classifier-guidance-by-hand/plans/02-the-guided-step-built.md), deep-learning/diffusion-models/13-classifier-guidance-by-hand, plan 02. Codes the guided step at three positions and three strengths.

> [!note]- How this was checked
> The textbook page was opened with pdftotext on 2026-12-11 and holds equations 7.4.9 and 7.4.10 and the 0.5 remark. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. Each plan's title and description were read.
