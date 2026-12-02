# Plan: block 9 (Lecture 9, mechanism design and screening) — 2026-12-02

Sub-plan of `remap-lectures-08-09.md`, step 2.

Sources checked in the PDFs: Tadelis §14.5 has a single exercise (14.1, p. 299). MWG 14.C.7
(p. 509), MWG 23.B.2–23.B.4 (p. 918, with Examples 23.B.4/23.B.6 copied, pp. 862–866), Cabral
6.10, 6.11, 6.14, 6.15 (pp. 151–153, Section 6.2 "Self selection" excerpt copied for 6.15),
Muñoz-Garcia Ch. 9 Ex. 8 (pp. 442–443, worked answer in the book).

Order (difficulty): Tadelis 14.1 (1), MWG 23.B.3 (2), Cabral 6.10 (2), Cabral 6.11 (3),
Cabral 6.14 (3), MWG 23.B.2 (3), Muñoz-Garcia 9.8 (4), Cabral 6.15 (4), MWG 14.C.7 (4),
MWG 23.B.4 (5). Combined items 81–90.

Steps
1. `Listas/pratica-lecture-09.md` (10 items, verbatim), then `python Listas/make_statements.py 9`.
2. Solutions `Listas/lista-reais-lectures-01-05-solutions/sol-<slug>.tex` (one source, reused by
   the practice PDF), append `\lectureixtitle`/`\itemsix` to `sol-items.tex`, driver `lecture-09.tex`,
   check `check_I_L09.py`.
3. `pratica-lecture-09-solutions/main.tex` (statement hook; inputs the shared sol files).
4. `preamble-09.tex`, `block9.tex`, `order-09.md`, driver `Listas/lista-reais-lecture-09.tex`.
5. pdflatex twice each, pdffonts, run check; copy PDFs to `Listas/`.
