---
aliases: [score function, score, Stein score, Stein score function, Hyvärinen score, grad log p, gradient of the log density, gradient of the log-density, s(x)]
link-skip: [relevance score, retrieval score, reward score, BM25 score, similarity score, CLIP score, attention score, visual-quality score, pair scores, dot product scores, scores the product column, softmax weights from scores]
link-only-in: [deep-learning/diffusion-models, deep-learning/generative-models]
link-skip-in: [diffusion-models/12-scoring-and-rival-methods, generative-models/02-stable-diffusion-and-clip]
standard: vault-note v2
---

# Score Function

Up: [[Generative Modeling]]

Artificial Intelligence, Generative Modeling. The composition notes use the word in [[The Order Of Multiplying And Noising#Words the two orders use]].

**The score of a density p is the gradient of its log, s(x) = ∇ₓ log p(x), an arrow at every point aimed where the density rises fastest.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches the score writes the rest around it.

## Where to learn this

**Score function**, the Stein score ∇ₓ log p(x), taken with respect to the point and not the parameters. Also: score, Stein score, Hyvärinen score, gradient of the log density.

**Textbooks**

- The little book of generative AI foundations, section 6.1.1: [pages 114 to 115](http://127.0.0.1:8765/machine-learning/the-little-book-of-generative-ai-foundations.pdf#page=114). Defines s(x) = ∇ₓ log p(x) as a drift field, works the Gaussian's −(x − µ)/σ² and −Σ⁻¹(x − µ), and draws the field of a two-component mixture (Figure 6.1).
- Deep learning textbook, section 18.4: [pages 633 to 635](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=633). Names the score and the score-matching loss that compares model and data scores without ever estimating the normalising constant Z.
- Probabilistic machine learning: advanced topics, section 24.3: [pages 879 to 882](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-advanced-topics.pdf#page=879). Separates the Stein score ∇ₓ log p from the Fisher score ∇_θ log p, shows an energy model's score is −∇ₓE_θ(x), and builds score matching on it.
- The little book of generative AI foundations, section 8.4: [pages 177 to 180](http://127.0.0.1:8765/machine-learning/the-little-book-of-generative-ai-foundations.pdf#page=177). Why the score ignores the partition function, since ∇ₓ log Z_θ = 0, and score matching as learning an energy's gradient.
- Principles and practice of deep representation learning, section 3.2.1, Tweedie's formula: [pages 126 to 127](../../Mathematics/references/textbooks/machine-learning/deep-representation-learning.pdf#page=126). Proves E[x | x_t] = x_t + t²∇log p_t(x_t) by differentiating the noised density under the integral, so the score is the denoiser's residual divided by t², and figure 3.4 draws that residual pointing at the modes of a Gaussian mixture.

**Videos**

- CME296 lecture 2, 4:44 to 14:26: [watch](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=284s). Defines the score ∇ₓ log p(x) and why it replaces ∇p(x): the normaliser drops out, the direction is unchanged, and it is numerically stable. Caption-read.
- CME296 lecture 2, 21:08 to 24:12: [watch](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=1268s). Computes the score of a 1D Gaussian, −(x − μ)/σ², and draws why it points toward the mean. Caption-read.
- CME296 lecture 2, 58:25 to 1:04:17: [watch](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=3505s). Derives that the score of q(x_t | x_0) in DDPM is −ε/√(1 − ᾱ_t), tying noise prediction to score prediction. Caption-read.
- Stanford CS236 lecture 13, 3:52 to 11:51: [watch](https://www.youtube.com/watch?v=8G-OsDs1RLI&t=232s). The score function defined as a vector field over data space. Chapter-timed, from the video lessons index.
- Depth First, More Than Image Generators: A Science of Problem-Solving using Probability | Diffusion Models, The score function = gradient of the (log) probability density function, 15:59 to 18:09: [watch](https://www.youtube.com/watch?v=Fk2I6pa6UeA&t=959s). The score as the gradient of the log density, drawn on a toy distribution. Chapter-timed.
- Depth First, More Than Image Generators: A Science of Problem-Solving using Probability | Diffusion Models, Visualizing score functions in increasingly high dimensions, 23:48 to 27:15: [watch](https://www.youtube.com/watch?v=Fk2I6pa6UeA&t=1428s). The same arrows drawn in one, two and then higher dimensions. Chapter-timed.
- MIT 6.S184 (Peter Holderrieth), MIT 6.S184: Flow Matching and Diffusion Models - Lecture 03A - Score Functions (2026), Understanding score functions, 2:28 to 11:34: [watch](https://www.youtube.com/watch?v=ngC3QnYSVNM&t=148s). The score function from first principles, nine minutes. Chapter-timed.

**Papers**

- Chan 2024, Tutorial on diffusion models for imaging and vision: [pages 48 to 49](http://127.0.0.1:8766/papers/deep-learning/diffusion-models/tutorial-on-diffusion-models-for-imaging-and-vision.pdf#page=48). Defines the Stein score, separates it from the score in θ, works Gaussian and mixture examples, and reads the arrows on a contour plot as the drift.
- Chan 2024, the same tutorial: [page 51](http://127.0.0.1:8766/papers/deep-learning/diffusion-models/tutorial-on-diffusion-models-for-imaging-and-vision.pdf#page=51). Denoising score matching: s_θ(x + σz) is trained to equal −z/σ, so estimating the score is denoising (Theorem 3.3).

**Our plans and chapters**

- [The score function, defined and seen](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/07-the-score-function.md), deep-learning/diffusion-models/01-poe-derivation-foundations, plan 07. The definition s(x) = ∇ log p(x) and its field drawn.
- [Differentiate a quadratic form and read the Gaussian score](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/06-the-gaussian-score.md), deep-learning/diffusion-models/01-poe-derivation-foundations, chapter 6. The Gaussian's score derived, and how an anisotropic covariance bends it.
- [Predict a gradient or score field before it is plotted](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/05-predicting-a-score-field.md), deep-learning/diffusion-models/01-poe-derivation-foundations, chapter 5. A mixture's score as a weighted pull, and what the score cannot tell you.
- [Noise prediction is the score](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/plans/11-noise-prediction-is-the-score.md), deep-learning/diffusion-models/01-poe-derivation-foundations, plan 11. The identity between the predicted noise and the score, derived twice in two notations.
- [Energy: p proportional to exp(−E)/Z, and why the score never sees Z](/home/molef/goal-setting/learning/deep-learning/diffusion-models/02-sampler-correctors-for-composition/plans/04-energy-and-the-missing-normaliser.md), deep-learning/diffusion-models/02-sampler-correctors-for-composition, plan 04. Why the normaliser vanishes from the score.
- [The Stable Diffusion rebuild, rung 7: noise prediction is minus the noise level times the score](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/rebuild-stable-diffusion-from-fundamentals.md#rung-7-noise-prediction-is-minus-the-noise-level-times-the-score), papers/deep-learning/diffusion-models/compositional-diffusion-models, on the paper shelf. On a two-pile toy the score (−0.196, −0.8) times −0.6 is the noise prediction (0.1176, 0.48); on SDXL at t = 481 the score is 294.69 long.
- [Stable Diffusion, read through a small network, section 8: the noise prediction is a score](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/stable-diffusion-read-through-a-small-network.md#8-the-noise-prediction-is-a-score), papers/deep-learning/diffusion-models/compositional-diffusion-models, on the paper shelf. Dividing the noise prediction by minus √(1 − ᾱ) gives the score, the direction in which noisy latents get more likely.

**Scenes**

- [The SDXL notebook in ten parts, PoE fails on cat and dog](https://claude.ai/artifact/1GayZthQkRL4FmukdCV9WW#nb-poe). Adding a cat expert's score to a dog expert's lands at the origin, distance 2 from both modes, while the two-mode mixture's score keeps both.
- [The Line Toy, Noise the line toy](https://claude.ai/artifact/MsbtS4cNQaMSSyEQs3X7mv#noising). The centres move inward, the signal narrows, and independent noise restores variance 1.
- [The Line Toy, Change guidance](https://claude.ai/artifact/MsbtS4cNQaMSSyEQs3X7mv#guidance). The guided noise prediction at strengths 0, 1 and 3 on the unconditional base, against the cat-only line.
- [The Line Toy, Leave out the noise level](https://claude.ai/artifact/MsbtS4cNQaMSSyEQs3X7mv#no-sigma). The correction keeps its direction but is too long when the noise-level factor is missing.
- [Sampler or Score, Error two: the score](https://claude.ai/artifact/GRMF1EVkXeB82XNP5CFK8Q#f3). A heat map of the trained composed score's error, 2.8 times larger outside the data than inside at noise 0.1.
- [Sampler or Score, The local model reaches furthest](https://claude.ai/artifact/GRMF1EVkXeB82XNP5CFK8Q#f5). Which pixels and labels one pixel's score reads, beside the most objects reached by three models trained on 1 to 3 objects.
- [Digit-map checkers by hand, The push](https://claude.ai/artifact/MX2hKBUWBXSzPQSbaxysKC#push). The logit's gradient into the pixels read as classifier guidance: the (1 − p) factor drops out of a normalised push, and subtracting along g adds to the score.

**Figures**

- <a href="/home/molef/goal-setting/learning/deep-learning/diffusion-models/04-schrodinger-bridges/artifacts/figures/foundations-of-schrodinger-bridges/ch4-time-reversal.jpg"><img src="/home/molef/goal-setting/learning/deep-learning/diffusion-models/04-schrodinger-bridges/artifacts/figures/foundations-of-schrodinger-bridges/ch4-time-reversal.jpg" width="200" alt="Forward SDE paths fanning out from one start point beside reverse-time paths running back from the end point, each with its Fokker-Planck equation"></a> Sophia Tang, "Foundations of Schrödinger Bridges for Generative Modeling", chapter 4 figure: [the paper](https://arxiv.org/abs/2603.18992), [what it shows](/home/molef/goal-setting/learning/deep-learning/diffusion-models/04-schrodinger-bridges/artifacts/figures/foundations-of-schrodinger-bridges/README.md#ch4-time-reversaljpg). The reverse-time SDE in the bottom-right box needs the forward drift f and one more term, σ² ∇ log p_{T−s}, so the score is the only thing a sampler must know to run the forward paths backwards.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-22. Each textbook and paper page range was read in the PDF with pdftotext; the Probabilistic machine learning: advanced topics pages were first found through its back-of-book index (PDF pages 1256 to 1273, PDF page = printed page + 33), whose "score function, 75, 77" entry is the Fisher score and was left out. The three CME296 rows were read in its caption-read lecture map under `~/.claude/cache/captions/`, and their descriptions paraphrase the map, never the machine-translated captions. The CS236 row is copied from the video lessons index, `Mathematics/references/videos/Video Lessons.md`, section "The score function", whose times are chapter boundaries. Each plan and chapter was read at its title and description. A script then opened every link and confirmed the file exists, the page is inside the PDF, and each video start matches a row's start in a lecture map or the video lessons index.
