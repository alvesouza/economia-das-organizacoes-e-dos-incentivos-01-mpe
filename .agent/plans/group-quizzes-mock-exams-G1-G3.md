# Plan: group foundations quizzes + mock exams (G1 L1-3, G2 L4-6, G3 L7-8)

Per group, in order:
1. `Simulados/quiz-group-G<k>-lectures-<a>-<b>-foundations-2026-12-14.md`: 4 Qs per lecture,
   >=70% foundations (medium, five items), rest hard; sections `## foundations`, `## hard`;
   symbolic; validate with `.claude/quiz-validate.py` (must PASS); no stems duplicated from
   existing `Simulados/quiz-*`.
2. `Prova/mock-exam-G<k>-lectures-<a>-<b>.tex` (+ blank PDF, `-key.pdf`): one block per lecture,
   4 questions per block (Q1 MC a-b, Q2 T/F a-b, Q3-Q4 discursive a-d, graduate/hard, numerical
   parts where natural), preamble from `Listas/lista-exam.tex` / `Listas/lista-lecture-01.tex`
   (lmodern+cmap), toggle \solucoesfalse/true; every question labelled original + lecture + Tadelis §.
3. `Prova/mock-exam-G<k>-...-check.py`: sympy/numeric checks of every answer, prints "all checks passed".
4. pdflatex x2 each mode, pdffonts all Type 1 / uni yes, delete aux.
