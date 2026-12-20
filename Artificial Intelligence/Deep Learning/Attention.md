---
aliases: [attention, attention mechanism, self-attention, scaled dot-product attention, dot-product attention, dot-product self-attention, multi-head attention, softmax(QK^T/sqrt(d))V, query key value]
link-skip: [pay attention, needs attention, need attention, more attention, attention to detail, draw attention, your attention, centre of attention, restricting attention]
link-skip-in: [system-design/]
standard: vault-note v2
---

# Attention

Up: [[Deep Learning]]

Artificial Intelligence, Deep Learning.

**Attention scores a query against every key, turns the scores into softmax weights, and returns the weighted sum of the values.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches attention writes the rest around it.

## Where to learn this

**Attention**, the scaled dot-product attention of transformers. Also: attention mechanism, self-attention, dot-product self-attention, multi-head attention.

**Textbooks**

- Understanding deep learning, sections 12.2 and 12.3: [pages 222 to 229](http://127.0.0.1:8765/machine-learning/understanding-deep-learning.pdf#page=222). Builds dot-product self-attention as routing: values, weights from query-key [dot products](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=161) and a softmax, the matrix form, then positional encoding, scaling and multiple heads.
- Probabilistic machine learning: an introduction, section 15.4: [pages 566 to 574](http://127.0.0.1:8765/machine-learning/probabilistic-machine-learning-an-introduction.pdf#page=566). Attention as a weighted average<sub>[1](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=712 "linear algebra textbook p. 712"), [2](http://127.0.0.1:8765/algebra/algebra-handbook.pdf#page=165 "algebra handbook p. 165")</sub> of values with weights from comparing a query to keys, with several score functions and its use in sequence-to-sequence models.
- Hands-on large language models, chapter 3, the attention layer: [pages 137 to 142](http://127.0.0.1:8765/natural-language-processing/hands-on-large-language-models.pdf#page=137). Attention in two drawn steps, scoring each earlier token's relevance and combining the values, with heads in parallel and the query, key and value projections.
- AI engineering, chapter 2, Attention mechanism: [pages 139 to 143](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=139). Query, key and value vectors explained as looking up pages of a book, then multi-head attention inside the transformer block.

**Videos**

- CS231n lecture 8, 26:01 to 31:35: [watch](https://www.youtube.com/watch?v=RQowiOF_FvQ&t=1561s). Pulls attention out of the recurrent network as an operator: data vectors, a query, similarity scores, softmax weights and a weighted sum. Caption-read.
- CME295 lecture 1, 1:08:56 to 1:13:43: [watch](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=4136s). Defines query, key and value: the query for "teddy bear" against every key, softmax weights, then the weighted sum of values from learned projections. Caption-read.
- CME295 lecture 1, 1:31:35 to 1:35:12: [watch](https://www.youtube.com/watch?v=Ub3GoFaUcds&t=5495s). Computes softmax(QKᵀ/√d_k)V [matrix by matrix](http://127.0.0.1:8765/algebra/algebra-handbook.pdf#page=91), Kᵀ being the [transpose](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=49) of K, and shows why [dividing by √d_k](http://127.0.0.1:8765/algebra/algebra-handbook.pdf#page=86) stops dot products growing with dimension. Caption-read.
- CS229 lecture 14 (transformers and in-context learning), 57:44 to 1:05:26: [watch](https://www.youtube.com/watch?v=pwQ0l4hFCVI&t=3464s). Writes attention in matrix form and adds the causal mask, −∞ above the diagonal so position t never sees later tokens. Caption-read.
- Zachary Huang, Give Me 1 Hour, I'll Make Deep Learning Click Forever, Seq2Seq and Attention, 39:30 to 47:30: [watch](https://www.youtube.com/watch?v=wbc-oxFFV9c&t=2370s). Attention as the fix for the sequence-to-sequence bottleneck. Chapter-timed.
- Codist, Machine Learning Explained in 27 Minutes., Attention & Transformers, 18:54 to 20:43: [watch](https://www.youtube.com/watch?v=w073xC1JBos&t=1134s). Attention and transformers in under two minutes. Chapter-timed.
- Zachary Huang, Give Me 21 Min, I Will Make Attention Click Forever, Query, Key, Value, and the five pieces, 4:05 to 7:15: [watch](https://www.youtube.com/watch?v=eo1BZCcFYvI&t=245s). Query, key and value, and the five pieces of the attention formula. Chapter-timed.

**Our plans and chapters**

- [Work self-attention as a 3 by 3 matrix](/home/molef/goal-setting/learning/deep-learning/transformers/textbook/30-work-self-attention-as-a-3.md), deep-learning/transformers, chapter 30. The 3 by 3 weights and the three outputs for a 3-word sentence, by hand.
- [Build the self-attention weights and outputs from scratch](/home/molef/goal-setting/learning/deep-learning/transformers/plans/31-build-the-self-attention-weights-and-outputs.md), deep-learning/transformers, plan 31. The same weights built in code from an empty file and checked against the hand numbers.
- [Show why attention scores are divided by the square root of d](/home/molef/goal-setting/learning/deep-learning/transformers/plans/25-show-why-attention-scores-are-divided.md), deep-learning/transformers, plan 25. The [variance of a dot product](http://127.0.0.1:8765/machine-learning/mathematics-for-machine-learning.pdf#page=199) of random vectors grows with their length d.
- [Say how cross-attention differs from self-attention](/home/molef/goal-setting/learning/deep-learning/transformers/textbook/45-say-how-cross-attention-differs-from-self.md), deep-learning/transformers, chapter 45. A 2-word decoder reads a 3-word encoder, so the queries come from one sequence and the keys and values from the other.
- [Self-attention, attn1](/home/molef/goal-setting/learning/deep-learning/diffusion-models/latent-diffusion-architecture-rebuilt/plans/06-self-attention.md), deep-learning/diffusion-models/latent-diffusion-architecture-rebuilt, plan 06. Scaled dot-product attention derived by hand, then scoped to the UNet's image tokens.
- [The CLIP rebuild, rung 9: several heads run side by side and are joined](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/scorers/rebuild-clip-from-fundamentals.md#rung-9-several-heads-run-side-by-side-and-are-joined), papers/deep-learning/diffusion-models/compositional-diffusion-models/scorers, beside the CLIP paper. CLIP's 512 numbers split into 8 heads of 64, and the last block's attention repeated by hand matches the module's output to 2.4 × 10⁻⁷.
- [CLIP, read through a small network, section 1: a caption becomes a vector, each word reading only backward](/home/molef/goal-setting/learning/papers/deep-learning/diffusion-models/compositional-diffusion-models/scorers/clip-read-through-a-small-network.md#1-a-caption-becomes-a-vector-each-word-reading-only-backward), papers/deep-learning/diffusion-models/compositional-diffusion-models/scorers, beside the CLIP paper. Each word's vector takes a mean of itself and the words before it, never the words after, and keeps its own vector on top.

**Scenes**

- [The SDXL notebook in ten parts, Self-attention](https://claude.ai/artifact/1GayZthQkRL4FmukdCV9WW#nb-attn). Self-attention among image tokens, a 4096 by 4096 map at full size.
- [SDXL as a latent diffusion model, The cross-attention lane](https://claude.ai/artifact/KPpMEVBfkJnq3mwgGSbyPs#cross-attention). Two text encoders concatenated per token into 77 by 2048, entering the UNet at every resolution.
- [Inside the SDXL VAE, The encoder mid block](https://claude.ai/artifact/PWPgjgzaRtjZnBMnVXx3BU#encoder-mid_block). The narrowest point, where a self-attention block lets every position see every other before the code is formed.
- [CLIP module tree, Text encoder](https://claude.ai/artifact/4mePVaMV9NuxENRkJphieQ#text-encoder). Twelve pre-norm transformer blocks under the causal mask, 8 heads × 64 = 512.
- [CLIP module tree, Image encoder](https://claude.ai/artifact/4mePVaMV9NuxENRkJphieQ#image-encoder). Twelve pre-norm transformer blocks with no mask, 12 heads × 64 = 768.
- [CLIP code walk, Hidden: one block, masked attention then an MLP](https://claude.ai/artifact/4yYMLJMJZUdLM2vKzrjMn6#block). One residual attention block: layer norm, attention with the mask added to the scores, add back, then the MLP.
- [SDXL pipeline map, Down block 1](https://claude.ai/artifact/96WQEXeRKy357BEFe8iYEf#down-1). ResBlocks paired with transformer blocks whose cross-attention reads C, softmax(QKᵀ/√64)V, at 64 × 64.
- [SDXL code walk, Hidden: one transformer block, self-attention, cross-attention, feed-forward](https://claude.ai/artifact/HAq4Qwm2HwHcF3E8Ad325i#transformer_block). 4096 positions of 640, each part reading a layer-normed copy and adding its answer back.
- [SDXL code walk, The caption acts: one patch's weights over the 77 words](https://claude.ai/artifact/HAq4Qwm2HwHcF3E8Ad325i#scores). Q times Kᵀ times 1/√64, softmax per row; at the cat's head "cat" 0.1614 and "dog" 0.1586.
- [SDXL code walk, The caption acts: queries from the picture, keys and values from the words](https://claude.ai/artifact/HAq4Qwm2HwHcF3E8Ad325i#attn_processor). Keys and values with 77 rows from C in cross-attention, 20 heads of 64.

**Figures**

- <a href="/home/molef/goal-setting/learning/deep-learning/transformers/artifacts/figures/llm-concepts-cheatsheet/jaydeepkarale-ai-llm-concepts-part1.jpg"><img src="/home/molef/goal-setting/learning/deep-learning/transformers/artifacts/figures/llm-concepts-cheatsheet/jaydeepkarale-ai-llm-concepts-part1.jpg" width="140" alt="A ten-panel cheat sheet whose panel 4 draws weights 0.1, 0.4, 0.1, 0.1, 0.1 and 0.2 from The cat sat on the mat into cat"></a> Jaydeep Karale on X, "AI / LLM Concepts Cheat Sheet (Part 1)": [the post](https://x.com/_jaydeepkarale/status/2095815664187609355), [what it shows](/home/molef/goal-setting/learning/deep-learning/transformers/artifacts/figures/llm-concepts-cheatsheet/README.md#jaydeepkarale-ai-llm-concepts-part1jpg). Panel 4 draws one attention row over "The cat sat on the mat", weights 0.1, 0.4, 0.1, 0.1, 0.1 and 0.2 summing to 1 and converging on "cat". It never names queries, keys or values or the division by the square root of d, so it shows what attention outputs and nothing of how the weights are computed ([the reading](/home/molef/goal-setting/learning/deep-learning/transformers/sources/llm-concepts-cheatsheet/SOURCES.md#ai--llm-concepts-cheat-sheet-part-1-attention-transformer-positional-encoding)).

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-10-22. Each textbook page range was read in the PDF with pdftotext; the Hands-on large language models and AI engineering pages were first found through the links in their back-of-book indexes. Probabilistic machine learning: advanced topics also teaches attention, at PDF pages 661 to 663 (printed 628 to 630), as a soft dictionary lookup; the introduction's section 15.4 covers the same ground at greater length, so only that one has a line. Each video row was read in its course's caption-read lecture map under `~/.claude/cache/captions/`, and its description paraphrases the map, never the machine-translated captions. Each plan and chapter was read at its title and description. A script then opened every link and confirmed the file exists, the page is inside the PDF, and each video start matches a row's start.
