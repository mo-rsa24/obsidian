---
aliases: [B-tree, B-trees, B tree, B+ tree, B+ trees, B-tree index]
standard: vault-note v2
---

# B-Tree

Up: [[Database Systems]]

Information Technology, Database Systems. It is the structure behind most indexes: the thing a [[Database Index]] builds in a [[Relational Database]] so a lookup does not read the whole table.

**A B-tree is a balanced tree of sorted keys used as a database index, so a lookup or a range scan reads a few nodes instead of the whole table.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches b-tree writes the rest around it.

## Where to learn this

**B-tree**, a balanced tree of sorted keys that a database index is built on. Also: B+ tree, B-tree index.

**Textbooks**

- System design big archive, 5 data structures that make database queries fast: [page 240](http://127.0.0.1:8765/system-design/system-design-big-archive.pdf#page=240). The B-tree index keeps keys and data pointers in internal and leaf nodes for point and range queries; the B+ tree keeps all pointers in the leaves and links the leaves for sequential range reads.
- Database systems textbook, chapter 11, Figure 11.4: [page 554](http://127.0.0.1:8765/database-systems/database-systems-textbook.pdf#page=554). Figure 11.4 draws a B-tree index beside a bitmap index for a customer table, and says a bitmap suits a column with few repeating values.

**Videos**

- Raymond Jones, Give Me 54 Minutes, I'll Give You 200+ Hours of System Design Knowledge, B-Trees, 36:24 to 39:35: [watch](https://www.youtube.com/watch?v=ViFC4lhO55c&t=2184s). The B-tree structure and why databases use it, after hash tables and before database indexes. Chapter-timed.
- Raymond Jones, Give Me 54 Minutes, I'll Give You 200+ Hours of System Design Knowledge, SSTables & LSM Trees, 31:22 to 36:24: [watch](https://www.youtube.com/watch?v=ViFC4lhO55c&t=1882s). The log-structured alternative to a B-tree, the chapter before it. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext. The back-of-book entry at page 553 of the database systems textbook is about indexes in general, so the page that draws the B-tree (554) was used. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
