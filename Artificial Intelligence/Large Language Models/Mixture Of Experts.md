---
aliases: [mixture of experts, mixture-of-experts, MoE, sparse mixture of experts, expert routing]
standard: vault-note v2
---

# Mixture Of Experts

Up: [[Large Language Models]]

Artificial Intelligence, Large Language Models. It replaces the feed-forward part of a [[Transformer]] layer, a router scores the experts with a [[Softmax]], and only the chosen experts run for each token.

**A mixture of experts splits a layer into several expert networks and a small router that picks which few experts handle each token, so the model holds many parameters but uses only some of them per token.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches mixture of experts writes the rest around it.

## Where to learn this

**Mixture of experts**, many expert networks with a router that sends each token to a few of them. Also: mixture-of-experts, MoE, sparse mixture of experts, expert routing.

**Textbooks**

- AI engineering, sparse models and mixture-of-experts: [page 152](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=152). Defines a sparse model, then an MoE as groups of parameters where each group is an expert and only a subset is active for each token.
- AI engineering, sparse upcycling: [page 676](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=676). Builds an MoE from a trained dense model by copying chosen layers, adding a router that sends each input to the most suitable copy, and training the merged model.
- Deep learning textbook, chapter 12, Applications: [page 466](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=466). The original idea: a gater network outputs one weight per expert through a softmax and selects which expert network computes the output (Nowlan, 1990; Jacobs et al., 1991).

**Videos**

- Zachary Huang, Give Me 2 Hours, I'll Make LLM Architectures Click Forever, Mixture of Experts: Router, Top-k, Total vs Active Parameters, 1:22:06 to 1:29:25: [watch](https://www.youtube.com/watch?v=CRHeytFA65g&t=4926s). The router, top-k choice, and the difference between total and active parameters. Chapter-timed.
- Zachary Huang, Give Me 2 Hours, I'll Make LLM Architectures Click Forever, Fine-Grained Experts, Shared Experts, Load Balancing and Zero Experts, 1:29:25 to 1:36:40: [watch](https://www.youtube.com/watch?v=CRHeytFA65g&t=5365s). How modern models cut experts finer, keep some shared, and keep the load even. Chapter-timed.
- Zachary Huang, Give Me 1 Hour, I'll Make Deep Learning Click Forever, Mixture of Experts and Mamba, 1:07:05 to 1:14:25: [watch](https://www.youtube.com/watch?v=wbc-oxFFV9c&t=4025s). Mixture of experts beside Mamba as the last two of sixteen architectures. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext after a back-of-book and page-text search for "mixture of experts" across the shelf; the other index hits (probabilistic machine learning, computer vision) were left out as not working the idea. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
