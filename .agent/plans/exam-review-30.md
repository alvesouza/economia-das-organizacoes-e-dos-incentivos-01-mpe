# Plan: exam-review list (30 hard items, Lectures 1-9) + TTS explainer

Request (2026-12-04): one large list built from the existing lists, exam-level and hard items
from the whole course, each tagged with the list it comes from, at most 30 items; a TTS explainer
for them; commit and push.

## Source and selection
Pool: the 90 rated items of `Listas/lista-reais-lectures-01-09.pdf` (blocks 1-9, statements
verbatim, solutions in `lista-reais-lectures-01-05-solutions/sol-<slug>.tex`, checks per block).
Take difficulty 3-5 only; prefer applied/computational items (exam style) over MWG proofs.
3 per lecture, 4 for Lectures 5, 6, 7 (most exam-dense blocks) = 30.

| L | combined items (All#) |
|---|---|
| 1 | 6, 7, 8 |
| 2 | 16, 17, 18 |
| 3 | 25, 27, 30 |
| 4 | 34, 37, 38 |
| 5 | 45, 46, 48, 49 |
| 6 | 56, 57, 58, 60 |
| 7 | 64, 67, 68, 70 |
| 8 | 77, 78, 80 |
| 9 | 85, 87, 88 |

## Build
1. `Listas/make_exam_review.py`: slices `blockN.tex` at the `% ---` separators, keeps the
   selected items verbatim, writes `Listas/lista-exam-review/items.tex` with an "Originally from"
   line before each (per-lecture list + item, combined list + item, practice list item if any).
   Reuse: block files and preambles unchanged; no statement is retyped.
2. `Listas/lista-exam-review.tex`: driver (list preambles 01-09 + `lista-exam-review/preamble.tex`
   for the origin line and front matter + selection table).
3. Solutions: `lista-reais-lectures-01-05-solutions/exam-review.tex` reusing `sol-<slug>.tex`
   with a renewed `exsol` heading (exam number + origin). Output copied to
   `Listas/lista-exam-review-solutions.pdf`.
4. Compile both twice with pdflatex; `pdffonts` all Type 1, uni yes.
5. TTS: `Leituras/exam-review-30-narrated.txt`, one section per item: origin, what is asked,
   method, worked answer with numbers, traps. Math in words, no tables/markdown. Written from the
   existing solutions (no re-derivation).
6. Update `Map/study-guide.md` row 10 and `Map/exercises-index.md` if it lists the lists.
7. Commit, push to origin/master.
