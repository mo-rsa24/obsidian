---
aliases: [loss function, loss, cost function, objective function, error function, training objective]
link-skip-in: [finance/, system-design/]
link-skip: [job loss, your loss is capped, behavioral loss, profit and loss, information loss, earlier losses]
standard: vault-note v2
---

# Loss Function

Up: [[Machine Learning]]

Artificial Intelligence, Machine Learning. Three losses have their own notes: [[Mean Squared Error]], [[Mean Absolute Error]] and [[Cross-Entropy]]. [[Gradient Descent]] is how a loss gets minimised.

**A loss function turns a model's predictions on the training data into one number that says how badly the model fits, and training means changing the parameters to make that number small.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches loss functions writes the rest around it.

## Where to learn this

**Loss function**, the number training minimises. Also: loss, cost function, objective function, training objective.

**Textbooks**

- Understanding deep learning, section 2.2.2: [pages 33 to 35](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=33). Works the idea with numbers: each choice of intercept and slope for a line through twelve points gets one loss (7.07, 10.28 and 0.20), lower meaning a better fit, and the loss over all parameters is drawn as a surface whose lowest point is the best line.
- Pattern recognition and machine learning, section 1.5.2: [page 60](http://127.0.0.1:8765/machine-learning/pattern-recognition-and-machine-learning.pdf#page=60). A loss matrix for cancer diagnosis that charges 1000 for missing a cancer and 1 for a false alarm, and the decision rule that minimises the expected loss.
- Understanding deep learning, sections 5.1 to 5.2: [pages 70 to 74](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=70). A recipe that builds a loss for any kind of output from maximum likelihood: choose a distribution over the output, have the network predict its parameters, and minimise the negative log-likelihood.
- Probabilistic machine learning: an introduction, section 1.2.1: [page 34](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-an-introduction.pdf#page=34). An asymmetric loss for iris flowers where one species is poisonous, the empirical risk as the average loss over the training set, and the zero-one loss that turns it into the misclassification rate.
- Mathematics for machine learning, section 8.2.2: [page 266](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=266). Defines the loss ℓ(yₙ, ŷₙ) as a non-negative number for one prediction and training as minimising its average over independent and identically distributed examples.

**Videos**

- CS231n lecture 2, 53:50 to 57:30: [watch](https://www.youtube.com/watch?v=pdqofxJeBN8&t=3230s). Defines the loss as the average of per-example losses that optimisation will minimise, after showing data a line cannot separate. Caption-read.
- CS229 lecture 2, 14:39 to 17:41: [watch](https://www.youtube.com/watch?v=cmNIMjPYdgM&t=879s). Chooses the line that minimises prediction errors on the training data, empirical risk minimisation, and contrasts it with a nearest-neighbour average. Caption-read.
- CS229 lecture 7, 7:38 to 15:43: [watch](https://www.youtube.com/watch?v=fRM41w9jzQo&t=458s). The loss for a nonlinear model: squared error for regression, and the negative log-likelihood of the softmax for k classes. Caption-read.
- 3Blue1Brown, Gradient descent, how neural networks learn, Cost functions, 3:01 to 6:55: [watch](https://www.youtube.com/watch?v=IHZwWFHWa-w&t=181s). The cost function of a digit-recognising network, the segment that sets up what gradient descent will minimise. Chapter-timed.
- Codist, Machine Learning Explained in 27 Minutes., Loss Functions, 3:33 to 4:17: [watch](https://www.youtube.com/watch?v=w073xC1JBos&t=213s). Loss functions in under a minute. Chapter-timed.

**Our plans and chapters**

- [Classical ML from Scratch](/home/molef/goal-setting/learning/machine-learning/classical-ml-from-scratch/MASTER_PLAN.md), machine-learning/classical-ml-from-scratch. Goal 1 derives linear and logistic regression from a loss function and gradient descent, with no library `.fit()`.
- [Choose the training objective yourself: hide a word or predict neighbours](/home/molef/goal-setting/learning/deep-learning/transformers/plans/35-choose-the-training-objective-yourself-hide.md), deep-learning/transformers, plan 35. You decide what a small network is asked to predict so that words from one topic end up close, before seeing the journey's answer.
- [Derive the training loss two ways: score matching and the ELBO](/home/molef/goal-setting/learning/deep-learning/diffusion-models/01-poe-derivation-foundations/textbook/13-the-training-loss-two-ways.md), deep-learning/diffusion-models/01-poe-derivation-foundations, chapter 13. A diffusion model's training loss reached by two routes that meet.

**Scenes**

- [Kinds of composition notebook, Same points, two labellings](https://claude.ai/artifact/DBmJtn6xy75sPtQwPEvQZU#nb-sec2). The denoising loss and one gradient step, showing the gradient is identical under two labellings because no label enters the loss.
- [CLIP code walk, Contrastive: the symmetric cross-entropy](https://claude.ai/artifact/4yYMLJMJZUdLM2vKzrjMn6#loss). Open_clip's ClipLoss: cross-entropy over captions and over pictures, averaged, 0.1698 on the rig.
- [SDXL pipeline map, Training](https://claude.ai/artifact/96WQEXeRKy357BEFe8iYEf#training). X_t = √ᾱ x₀ + √(1 − ᾱ) ε and the loss ‖ε − ε_θ‖².
- [Readout Guidance loop walk, Training the head: MSE with null and drawn pixels weighted equally](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#ts_loss). Squared errors averaged separately over background and drawn pixels, then the two averages averaged.
- [Readout Guidance loop walk, The push: the loss on one half of the batch](https://claude.ai/artifact/SHnMMo46yDvhj2GaXuEs7H#o_guidance). 0.3551 on the unconditional half and 0.3830 on the conditional half; the gradient reaches rows 1 and 3 only.
- [Count head walk, Ours: the loss, the map term and the count term](https://claude.ai/artifact/2VgqMaBHqrXNoHdTWjxro1#c_loss). The map's MSE times 1000 plus 0.1 times the squared error of the total, one AdamW step.
- [Composing by Regions, Reconcile: the value closest to both](https://claude.ai/artifact/6qY8W3eiRtmoL48yNxUVpx#f3). A weighted squared miss solved at zero slope into a weighted average, with Equations 4 and 5 compared at unequal weights.
- [Digit-map checkers by hand, Labels and loss](https://claude.ai/artifact/MX2hKBUWBXSzPQSbaxysKC#labels). Binary cross-entropy on the logit, and its slope sigma minus label.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-24. Each textbook page range was read in the PDF with pdftotext, first found through the books' back-of-book indexes ("loss function", "cost function", "objective function"). Understanding deep learning's notes to chapter 2 (PDF page 37) separate the words: a loss is one data point's term, the cost is the total minimised, and an objective is anything maximised or minimised; the Deep learning textbook names all of them as one on PDF page 98. Neither has its own line. The three lecture rows were read in their caption-read lecture maps under `~/.claude/cache/captions/`. The 3Blue1Brown chapter list was read with `cache-video-chapters.py` and the line is described from its chapter and video titles only; ritvikmath's "Loss Functions : Data Science Basics" was also read and left out, since its chapter titles ("Introduction", "Classification", "Zero Loss") do not say which losses it teaches. Each plan and chapter was read at its title and opening lines. Bare "loss" is an alias because 958 of the learning tree's uses sit under deep-learning against 21 under finance, and the link-skip phrases cover the money sense. A script then opened every link and confirmed the file exists, the page is inside the PDF, and each video start matches a row's start in a lecture map or a cached chapter list.
