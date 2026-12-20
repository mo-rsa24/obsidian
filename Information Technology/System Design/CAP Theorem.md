---
aliases: [CAP theorem, CAP trade-off, consistency availability partition tolerance]
standard: vault-note v2
---

# CAP Theorem

Up: [[System Design]]

Information Technology, System Design. It is the reason a store must choose between answering with possibly stale data and not answering during a network split, as in [[Eventual Consistency]], and it frames how [[Database Replication]] and [[Sharding]] behave when nodes cannot reach each other.

**The CAP theorem says a distributed system cannot guarantee all three of consistency (every client sees the same data), availability (every request gets an answer) and partition tolerance (it keeps working when the network splits).**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches cap theorem writes the rest around it.

## Where to learn this

**CAP theorem**, the three guarantees a distributed system cannot all have at once. Also: CAP trade-off.

**Textbooks**

- Grokking the system design interview, section 17, CAP theorem: [page 22](http://127.0.0.1:8765/system-design/grokking-the-system-design-interview.pdf#page=22). States the theorem and defines consistency, availability and partition tolerance, with the advice to settle the trade-off first when designing a distributed system.
- System design interview, Design a distributed key-value store, CAP theorem: [page 90](http://127.0.0.1:8765/system-design/system-design-interview.pdf#page=90). The same three definitions at the start of a distributed key-value store design, where the choice decides how the store behaves during a partition.

**Videos**

- Codist, 100+ System Design Concepts Explained: Part 1, 15. CAP Theorem & Consistency, 18:30 to 19:58: [watch](https://www.youtube.com/watch?v=4RJ_GtoHhrs&t=1110s). The theorem and consistency in one minute. Chapter-timed.
- Zachary Huang, Give Me 40 Minutes, I'll Make Distributed Systems Click Forever, Network Partitions, CAP and PACELC, 24:30 to 29:13: [watch](https://www.youtube.com/watch?v=twJbNWJLEMg&t=1470s). CAP worked through a network partition, then PACELC for the case with no partition. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext. The database systems textbook lists a section called The CAP Theorem at page 607, but that page's text covers data allocation, so it was left out. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
