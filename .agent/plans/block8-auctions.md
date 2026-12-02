# Plan: block 8 (Lecture 8, auctions) of the real-exercise list (2026-12-02)

Scope: auctions only (Lecture 8 slides, second half). Items 71-80, `\blockoffset` 70.

Items (practice list `pratica-lecture-07.md`; two new items 25-26 appended at the end of the file):

| L# | Exercise | pratica-07 # | Diff. |
|---|---|---|---|
| 1 | Tadelis 13.1 | 5 | 1 |
| 2 | Muñoz-Garcia Ch. 8 Ex. 4 | 6 | 1 |
| 3 | Tadelis 13.2 | 8 | 2 |
| 4 | Muñoz-Garcia Ch. 8 Ex. 1 | 7 | 2 |
| 5 | Gibbons 3.6 | 15 | 3 |
| 6 | Tadelis 13.9 | 16 | 3 |
| 7 | Tadelis 13.3 | 17 | 3 |
| 8 | Tadelis 13.8 (new; oil field of §13.2 copied in) | 25 | 4 |
| 9 | Tadelis 13.6 (new; third-price, revenue equivalence) | 26 | 4 |
| 10 | Tadelis 13.10 | 24 | 5 |

Dropped from the auction items of pratica-07: Tadelis 13.5 (printed part (c) is wrong; mixed bids
with discrete types are not on the slides).

Steps
1. Append items 25-26 to `pratica-lecture-07.md` (verbatim, checked against Tadelis PDF pp. 302-306);
   `python Listas/make_statements.py 7`.
2. `lista-reais-lectures-01-05/{block8.tex,preamble-08.tex,order-08.md}`; driver
   `lista-reais-lecture-08.tex`; compile twice; pdffonts.
3. Solutions `lista-reais-lectures-01-05-solutions/sol-<slug>.tex` (new slugs; none exist), append
   `\lectureviiititle` and `\itemsviii` to `sol-items.tex`, driver `lecture-08.tex`; compile twice;
   copy `lecture-08.pdf` to `Listas/lista-reais-lecture-08-solutions.pdf` (same as lecture 07).
4. `check_H_L08.py` (fractions + sympy), run.
