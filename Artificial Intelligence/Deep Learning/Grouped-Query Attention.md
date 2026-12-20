---
aliases: [grouped-query attention, grouped query attention, GQA, multi-query attention, MQA]
standard: vault-note v2
---

# Grouped-Query Attention

Up: [[Deep Learning]]

Artificial Intelligence, Deep Learning. It is a variant of [[Attention]] that shrinks the [[KV Cache]] by sharing keys and values between query heads, inside a [[Transformer]].

**Grouped-query attention lets several query heads share one set of keys and values, which shrinks the KV cache; one shared set for all heads is multi-query attention and one set per head is ordinary multi-head attention.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches grouped-query attention writes the rest around it.

## Where to learn this

**Grouped-query attention**, query heads in groups that each share one key and value set. Also: GQA, multi-query attention, MQA.

**Textbooks**

- Hands-on large language models, chapter 3, Optimizing attention: from multi-head to multi-query to grouped query: [page 147](http://127.0.0.1:8765/natural-language-processing/hands-on-large-language-models.pdf#page=147). Figure 3-25 sets multi-head, grouped-query and multi-query attention side by side, and says they improve inference scalability by reducing the size of the matrices involved.
- AI engineering, attention optimisation for inference: [page 825](http://127.0.0.1:8765/ai-engineering/ai-engineering.pdf#page=825). Grouped-query attention as a generalisation of multi-query attention: query heads in small groups share key-value pairs only within a group, because the KV cache is the bottleneck on long conversations.

**Videos**

- Zachary Huang, Give Me 2 Hours, I'll Make LLM Architectures Click Forever, Sharing Keys and Values: MHA, MQA and GQA, 40:57 to 47:00: [watch](https://www.youtube.com/watch?v=CRHeytFA65g&t=2457s). Multi-head, multi-query and grouped-query attention compared by how many key and value sets each keeps. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext after a back-of-book and page-text search for "grouped-query attention" and "multi-query attention". Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
