---
aliases: [gradient descent, stochastic gradient descent, SGD, mini-batch gradient descent, minibatch gradient descent, batch gradient descent, steepest descent]
standard: vault-note v2
---

# Gradient Descent

Up: [[Machine Learning]]

Artificial Intelligence, Machine Learning. It minimises a [[Loss Function]], its step size is the [[Learning Rate]], one pass over the data is an [[Epoch]], and [[Backpropagation]] computes the gradient it needs.

**Gradient descent fits a model by repeatedly computing the gradient of the loss with respect to the parameters and moving the parameters a small step in the opposite, downhill direction; stochastic gradient descent estimates that gradient on a random batch of examples instead of the whole training set.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches gradient descent writes the rest around it.

## Where to learn this

**Gradient descent**, and its stochastic form (SGD). Also: stochastic gradient descent, SGD, mini-batch gradient descent, steepest descent.

**Textbooks**

- Understanding deep learning, section 6.1: [pages 91 to 93](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=91). Works gradient descent on the linear regression loss of twelve points: compute the derivatives, step downhill by α times them, and after four iterations the line is already close to the best fit (figure 6.1).
- Understanding deep learning, section 6.2: [pages 97 to 100](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=97). Stochastic gradient descent: the gradient of a random minibatch, the update rule with learning rate α, batches drawn without replacement until an epoch ends, and how the noise lets it leave a wrong valley.
- Mathematics for machine learning, section 7.1: [pages 233 to 237](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=233). Gradient descent on the polynomial x⁴ + 7x³ + 5x² − 17x + 3 from x₀ = −10, the update x₁ = x₀ − γ∇f(x₀), then choosing the step size, momentum, and stochastic gradient descent (section 7.1.3).
- Deep learning textbook, section 5.9: [pages 167 to 168](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=167). The insight behind SGD: the gradient of an average loss is an expectation, so a uniformly drawn minibatch gives an estimate of it.
- Probabilistic machine learning: an introduction, section 8.4: [pages 327 to 328](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-an-introduction.pdf#page=327). SGD for finite-sum losses: minibatches of B examples as an unbiased gradient estimate, and convergence when the step size decays at the right rate.

**Videos**

- StatQuest, Gradient Descent, Step-by-Step, Gradient Descent optimization of a single variable, part 1, 5:38 to 9:08: [watch](https://www.youtube.com/watch?v=sDv4f4s2SB8&t=338s). The first single-variable optimisation in StatQuest's step-by-step walk of gradient descent. Chapter-timed.
- CS229 lecture 2, 33:14 to 37:19: [watch](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=1994s). Builds gradient descent from the first-order Taylor approximation: step against the gradient with a step size α, and the risk of local minima without convexity. Caption-read.
- CS229 lecture 2, 43:51 to 49:22: [watch](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=2631s). Mini-batch stochastic gradient descent: a small random batch per step, why batches must be random (all cats then all dogs fails), and why shuffling once beats sampling with replacement. Caption-read.
- CS231n lecture 3, 33:56 to 36:29: [watch](https://www.youtube.com/watch?v=dyNGd06MWn4&t=2036s). Writes the vanilla gradient descent loop (weights minus step size times gradient), traces its path on a loss contour plot, and gives stopping rules. Caption-read.
- Codist, Machine Learning Explained in 27 Minutes., Gradient Descent & Learning Rate, 5:31 to 6:39: [watch](https://www.youtube.com/watch?v=w073xC1JBos&t=331s). Gradient descent and the learning rate, one minute. Chapter-timed.
- Zachary Huang, Give Me 6 Minutes, I'll Make Gradient Descent Click Forever, Gradient descent and the downhill intuition, 3:10 to 3:29: [watch](https://www.youtube.com/watch?v=DpGgfXteZSM&t=190s). Gradient descent as walking downhill, then the minus sign and the step size in the next two chapters. Chapter-timed.
- Zachary Huang, Give Me 6 Minutes, I'll Make Gradient Descent Click Forever, Three updates, step by step, 3:51 to 4:19: [watch](https://www.youtube.com/watch?v=DpGgfXteZSM&t=231s). Three gradient descent updates worked in numbers. Chapter-timed.

**Our plans and chapters**

- [Run a training loop and see what the learning rate does](/home/molef/goal-setting/learning/deep-learning/transformers/textbook/14-run-a-training-loop-and-see-what.md), deep-learning/transformers, chapter 14. Works the updates by hand on a parameter moved from 0 toward a target of 3: the loss falls from 9.0 to 5.76 to 3.6864 at learning rate 0.1, then the same loop in Python.
- [Take one gradient step on W_Q and watch the query move toward the right key](/home/molef/goal-setting/learning/deep-learning/transformers/plans/24-take-one-gradient-step-on-w-q.md), the same journey, plan 24. One gradient step on an attention projection, checked by where the query moves.
- [Choose the optimiser yourself: plain gradient descent or Adam](/home/molef/goal-setting/learning/deep-learning/transformers/plans/15-choose-the-optimiser-yourself-plain-gradient-descent.md), the same journey, plan 15. You choose between plain gradient descent and Adam before the journey's own answer opens.
- [Classical ML from Scratch](/home/molef/goal-setting/learning/machine-learning/classical-ml-from-scratch/MASTER_PLAN.md), machine-learning/classical-ml-from-scratch. Goal 1 fits linear and logistic regression with a hand-written gradient descent.
- [The Readout Guidance rebuild, rung 19: on a fresh Adam's first step every element moves by the learning rate, in the slope's sign](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/guided-sampling/rebuild-readout-guidance-from-fundamentals.md#rung-19-on-a-fresh-adams-first-step-every-element-moves-by-the-learning-rate-in-the-slopes-sign), papers/deep-learning/diffusion-models/compositional-diffusion-models/guided-sampling, beside the Readout Guidance paper. Plain gradient descent's step grows with the slope; one fresh Adam step moved every element of SDXL's latent by 0.020000 at gradient scales 1 and 1000.
- [Readout Guidance, read through a small network, section 7: the step whose size ignores the gradient's size](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/guided-sampling/readout-guidance-read-through-a-small-network.md#7-the-step-whose-size-ignores-the-gradients-size), papers/deep-learning/diffusion-models/compositional-diffusion-models/guided-sampling, beside the Readout Guidance paper. A fresh Adam optimizer's first step moves every cell with a nonzero gradient by the learning rate, in the gradient's sign, however small the gradient is.

**Scenes**

- [Readout Guidance loop walk, Training the head: 8-bit AdamW on the mixing weights, bottlenecks and output head](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#th_opt). Three parameter groups at learning rate 1e-3, weight decay 0.
- [Readout Guidance loop walk, The method: one fresh AdamW step on the latent itself](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#p_push). A new optimizer on every guided step with learning rate 0.02, one step moving the latent.
- [Digit-map checkers by hand, Training](https://claude.ai/artifact/MX2hKBUWBXSzPQSbaxysKC#training). The loss's gradient run back into the kernel by the chain rule, stopping at the maps, then one step.

**Figures**

- <a href="/home/molef/goal-setting/learning/deep-learning/reading-a-training-run/artifacts/figures/batch-size/ai-with-yoki-070-batch-size.jpg"><img src="/home/molef/goal-setting/learning/deep-learning/reading-a-training-run/artifacts/figures/batch-size/ai-with-yoki-070-batch-size.jpg" width="140" alt="Six neon panels on batch size: the definition, batch size 1 against the full dataset, common sizes 32, 64 and 256, 1,000 examples at three batch sizes, a table of effects, and the learning-rate interaction"></a> YOKESWARAN AS (AI with YOKI) on X, "AI Learning 070: Batch Size": [the post](https://x.com/Yokii_26/status/2098780974041735312), [what it shows](/home/molef/goal-setting/learning/deep-learning/reading-a-training-run/artifacts/figures/batch-size/README.md#ai-with-yoki-070-batch-sizejpg). Panel 2 sets batch size 1 (stochastic gradient descent: frequent, fast, noisy updates) against the full dataset (full-batch gradient descent: one stable, accurate, expensive update per epoch). Its claim that batch size 1 "can escape bad local minima" is stated with no evidence, the poster's strongest unbacked line ([the reading](/home/molef/goal-setting/learning/deep-learning/reading-a-training-run/sources/batch-size/SOURCES.md#ai-learning-070-batch-size)).

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook page range was read in the PDF with pdftotext, first found through the books' back-of-book indexes and the shelf index's chapter tables. Pattern recognition and machine learning covers sequential gradient descent briefly (PDF pages 163 and 258) and has no line. The three lecture rows were read in their caption-read lecture maps under `~/.claude/cache/captions/`. The StatQuest chapter list was read with `cache-video-chapters.py` and the line is described from its chapter and video titles only; the chapter lists of StatQuest's "Stochastic Gradient Descent, Clearly Explained!!!" (its SGD chapter runs 4:47 to 10:53) and 3Blue1Brown's "Gradient descent, how neural networks learn" (6:55 to 11:18) were read too and left out to keep four lines. Each plan and chapter was read at its title and opening lines. A script then opened every link and confirmed the file exists, the page is inside the PDF, and each video start matches a row's start in a lecture map or a cached chapter list.
