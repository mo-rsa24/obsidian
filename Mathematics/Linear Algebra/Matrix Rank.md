---
aliases: [matrix rank, rank of a matrix, column rank, row rank, full rank]
standard: vault-note v2
---

# Matrix Rank

Up: [[Linear Algebra]]

Mathematics, Linear Algebra. Needs: [[Matrix]] and [[Vector]]. A square matrix has full rank exactly when its [[Determinant]] is not 0, and a rank below full means some direction is flattened away.

**The rank of a matrix is the number of independent columns it has, which equals the number of independent rows and is the dimension of the space its columns reach.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches matrix rank writes the rest around it.

## Where to learn this

**Matrix rank**, how many independent columns a matrix has. Also: rank of a matrix, column rank, row rank, full rank.

**Textbooks**

- Linear algebra textbook, section 4.8, Rank, Nullity and the Fundamental Matrix Spaces: [page 263](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=263). Theorem 4.8.1: the row space and the column space of a matrix have the same dimension, and that common dimension is the rank.
- Introduction to probability for data science, chapter 7, Regression: [page 426](http://127.0.0.1:8765/statistics/introduction-to-probability-for-data-science.pdf#page=426). Defines the rank of a matrix as the largest number of independent columns, for the tall and skinny data matrix of a regression.

**Videos**

- Zachary Huang, Give Me 1 Hour, I'll Make Linear Algebra Click Forever, Rank, 42:22 to 46:54: [watch](https://www.youtube.com/watch?v=ELhK4LxsOE4&t=2542s). Rank as the count of independent columns, five minutes. Chapter-timed.
- Zachary Huang, Give Me 1 Hour, I'll Make Linear Algebra Click Forever, Span and Linear Independence, 13:09 to 17:44: [watch](https://www.youtube.com/watch?v=ELhK4LxsOE4&t=789s). What independent means, the idea rank counts. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext after a page-text search for "rank of a matrix". Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
