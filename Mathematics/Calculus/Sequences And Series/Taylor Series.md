---
aliases: [Taylor series, Taylor expansion, Taylor polynomial]
standard: vault-note v2
---

# Taylor Series

Up: [[Calculus]]

Mathematics, Calculus, Sequences and series. The case about 0 is worked in [[Maclaurin Series]]. It is why a small step in a function can be written as a first-order term plus a smaller second-order one, as in Euler's method and the extra term in Itô's lemma.

**A Taylor series writes a function near a point a as the sum over n of its n-th derivative at a, divided by n factorial and multiplied by (x − a) to the n, so a smooth function is matched by a polynomial that improves as more terms are kept.**

> [!warning]- Unfinished
> - The explanation is not written yet. This note holds only its card, under Where to learn this, and the next walk that teaches taylor series writes the rest around it.

## Where to learn this

**Taylor series**, a function as a sum of derivative terms around a point. Also: Taylor expansion, Taylor polynomial. The case a = 0 is the Maclaurin series.

**Textbooks**

- Second-semester calculus lecture manual, section 11.6, Taylor and Maclaurin series: [page 110](http://127.0.0.1:8765/calculus/integration-and-series-notes.pdf#page=110). States that a function with a power series expansion equals the sum of f⁽ⁿ⁾(a)/n! times (x − a)ⁿ, and writes the first terms as f(a) + f′(a)(x − a) + f″(a)(x − a)²/2! + ….

> [!note]- How this was checked
> The textbook page 110 was opened with pdftotext on 2026-12-11. It begins the section's general statement; the worked examples after it were not read. The claim that Euler's method and Itô's lemma use the first terms is the note's, not the page's, and is stated in the Needs line as a reason to learn it.
