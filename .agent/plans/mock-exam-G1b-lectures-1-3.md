# Plan: mock exam G1b, Lectures 1-3 (second version, standard exam level)

`Prova/mock-exam-G1-lectures-1-3` exists (hard, symbolic, 120 pts). G1b: 100 pts, 3 h, 4 blocks x 25
(objective 10 + discursive 15, `rules/00` §1), clean numbers, no question shared with G1.

| Block | Objective | Discursive |
|---|---|---|
| 1 (L1) | location with uneven customers (IESDS); Pareto set of a dilemma; 2 T/F | advertising contest: weak vs strict, IESDS, Pareto, tax |
| 2 (L2) | Cournot merger; mixed entry; 2 T/F | inspection game: mixed NE, fine vs inspection cost |
| 3 (L3) | counting strategies; NE vs SPE; 2 T/F | union-firm: credibility of a strike |
| 4 (L1xL2xL3) | dominated action played when moving first; innovation + Bertrand; 2 T/F | technology adoption, then Cournot |

1. `Prova/mock-exam-G1b-lectures-1-3-check.py` asserts every answer by enumeration.
2. `.tex` with the G1 preamble; `\parte` stores each item once, prints it in the full statement and again before its solution.
3. Blank + `-key.pdf`; pdffonts; page images read.
4. Theory map `Listas/theory/maps/mock-exam-G1b-lectures-1-3.md`; run `build_theory_links.py`.
