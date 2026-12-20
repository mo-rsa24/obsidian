---
aliases: [matrix inverse, inverse matrix, invertible matrix, inverse of a matrix, singular matrix, nonsingular matrix, matrix inversion]
standard: vault-note v2
---

# Matrix Inverse

Up: [[Linear Algebra]]

Mathematics, Linear Algebra. Needs: [[Matrix]]. A square matrix has an inverse exactly when its [[Determinant]] is not 0, and solving a linear system by an inverse is the use the textbooks start with.

**The inverse of a square matrix A is the matrix B with AB = BA = I that undoes what A does; a square matrix with no such B is called singular.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches matrix inverse writes the rest around it.

## Where to learn this

**Matrix inverse**, the matrix that undoes another. Also: inverse matrix, invertible matrix, singular matrix, matrix inversion.

**Textbooks**

- Linear algebra textbook, section 1.4, Definition 1: [page 57](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=57). Defines an invertible (nonsingular) matrix A as one with a B of the same size such that AB = BA = I, and a singular matrix as one with none.
- Linear algebra textbook, section 1.6, More on linear systems and invertible matrices: [page 75](http://127.0.0.1:8765/linear-algebra/linear-algebra-textbook.pdf#page=75). Shows how the inverse of a matrix solves a linear system.
- Deep learning textbook, section 2.3, Identity and inverse matrices: [page 52](http://127.0.0.1:8765/machine-learning/deep-learning-textbook.pdf#page=52). Introduces matrix inversion as a tool for solving the system Ax = b, after the identity matrix.
- Algebra handbook, chapter 14, Matrices: [page 98](http://127.0.0.1:8765/algebra/algebra-handbook.pdf#page=98). A worked 3 by 3 inverse by cofactors and the adjoint matrix, with the numbers.

**Videos**

- Zachary Huang, Give Me 1 Hour, I'll Make Linear Algebra Click Forever, The Inverse, 38:02 to 42:22: [watch](https://www.youtube.com/watch?v=ELhK4LxsOE4&t=2282s). The inverse as the matrix that undoes a transformation, four minutes. Chapter-timed.
- Zachary Huang, Give Me 1 Hour, I'll Make Linear Algebra Click Forever, Systems of Equations and Elimination, 33:06 to 38:02: [watch](https://www.youtube.com/watch?v=ELhK4LxsOE4&t=1986s). Elimination, the way an inverse is found by hand, in the chapter before. Chapter-timed.

> [!note]- How this was checked
> Every line under Where to learn this was opened before it was written, on 2026-12-10. Each textbook page was read with pdftotext. Page 53 of the linear algebra textbook, where the shelf register places section 1.4, holds exercises, so the page with the definition (57) was used. Each video's chapter list was read with `cache-video-chapters.py`, and each video line is described from its chapter title and the video title only. No plan or chapter of ours teaches this yet, so there is no plans group.
