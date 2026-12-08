# Exam-review solutions: statement before each solution, item statement before each item

Rule: `rules/00_estilo_avaliacao.md` §4 "Statement before solution" (added 2026-12-08).
Target: `Listas/lista-exam-review-solutions.pdf` (driver
`Listas/lista-reais-lectures-01-05-solutions/exam-review.tex`), which today says "statement ... not
repeated here".

## Approach

- Single source stays the block files (`lista-reais-lectures-01-05/block*.tex`) and, for blocks 6-9,
  the practice-list fragments they `\stmtfrag`. Shared `sol-<slug>.tex` files stay untouched (other
  drivers use them).
- `Listas/make_exam_review.py` gains a step that writes
  `Listas/lista-exam-review/solutions/<slug>.tex` per item: a copy of `sol-<slug>.tex` with
  1. the full item (verbatim, as the list prints it) in an `examstmt` box right after
     `\begin{exsol}{..}{..}{..}{..}`;
  2. before the first `\textbf{(x)` of each part inside the `\solution` section, a `partstmt` box
     with that part's statement text (part k of the `partes`/pandoc `enumerate` list -> letter k).
- Fails loudly when a solution marks a part the statement lacks, or a statement part has no mark in
  the solution (those get handled by hand, listed in the report).
- `exam-review.tex`: inputs the generated copies; defines the list macros the statement needs
  (`\exercicio`, `\exercicioreal` reduced to the source/origin line, `\rot`, `\jogo`, `\hd`, `partes`,
  `referencia`, `\stmtfrag`, pandoc support), the two boxes, and drops "not repeated here".

## Verify

- `python Listas/make_exam_review.py` runs clean; 30 generated files.
- pdflatex twice, no errors; `pdffonts` all Type 1, uni yes; spot-check pages visually.
- Copy PDF to `Listas/lista-exam-review-solutions.pdf`.
