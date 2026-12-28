# lista-reais solutions: full statement before each solution, part statement before each part

Request (2026-12-26). Rule: `rules/00_estilo_avaliacao.md` §4 "Statement before solution"; also made global.
Extends `exam-review-statements-in-solutions.md` from 30 items to every `lista-reais-*-solutions.pdf`.

- Reuse `Listas/make_exam_review.py`: `parts()` learns three more part-label layouts; `weave()` split
  out of `solution()` so other lists can call it. Shared statement macros move from `exam-review.tex` to
  `sol-statements.tex`.
- `Listas/make_reais_solutions.py` writes `with-statements/` copies (90 items of L1-9, 24 of the old
  01-04 list). `sol-*.tex` / `itemNN.tex` stay the source and are not edited, except
  `sol-munoz-garcia-9-1.tex`, which had no (a)/(b) marks.
- Drivers: input `sol-statements`; compile all; pdffonts; count statements in each PDF; copy to `Listas/`.
- Rule: `~/.claude/CLAUDE.md`, the global template §4, and the project `CLAUDE.md`.
