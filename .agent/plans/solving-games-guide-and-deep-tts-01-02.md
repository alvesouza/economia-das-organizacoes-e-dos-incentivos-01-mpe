# Plan — per-lecture solving guide + deep TTS for Lectures 1–2 (2026-12-16)

Request: "for each lecture write the process to solve their games, how to find the equilibrium,
and how each game/solution is called/described. And write a TTS in detail for the first 2
lectures (don't restrain to just the slides)."

## Deliverable A — `Notas/guides/solving-games-by-lecture.tex` -> `.pdf`
One section per taught lecture, 1–9 (real schedule, `Map/study-guide.md`). For each lecture:
1. The games of that lecture (slides `Aula/LectureNN.pdf`, cases, homework), each with its
   name, what kind of game it is (static/dynamic, complete/incomplete, perfect/imperfect info)
   and the one-line story.
2. The solution concepts used, with the formal name and Tadelis definition number/page.
3. The step-by-step recipe to find the equilibrium (numbered steps), with the traps.
4. A worked example from the lecture's own numbers (verified numbers from
   `Notas/L0N/*-formulas.md`, the slides and the solved cases), and the answer written in the
   exact format an exam expects (profiles, strategies as complete plans, beliefs for PBE).
Closing: one decision table "which concept for which game", and a pointer to the existing
concept-organised guide `Notas/guides/equilibrium-types-pareto.pdf` and strategies guide
(reuse, not duplicate: this one is organised by lecture and by procedure).
pdflatex + lmodern + cmap; pdffonts check; index line in `Notas/00-index.md`.

## Deliverable B — deep narrations (speechify Step 4b; L01, L02 are foundational)
`Leituras/lecture-01-deep-narrated.txt`, `Leituras/lecture-02-deep-narrated.txt`, plus
`--split` part files in `Leituras/lecture-0N-deep/`. Sources read in full: slides, notes
units `Notas/L0N/`, Tadelis chapters. Adds prerequisites part, extra worked examples
(labelled when constructed), discussion after each result, the five foundations, think-aloud
checks. The existing `lecture-0N-notes-narrated.txt` (notes rendition) stays untouched.
Step 6 symbol check must pass.

## Execution
Three forks in parallel (guide, L01 TTS, L02 TTS); main loop reviews, runs checks, updates
`Map/study-guide.md` rows and `Notas/00-index.md`, commits (no push unless asked).
