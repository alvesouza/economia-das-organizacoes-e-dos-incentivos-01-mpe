# Plan: full kit for Lecture 9, mechanism design and screening (2026-12-02)

Already done (2026-12-02, plan `remap-lectures-08-09.md`): practice list `Listas/pratica-lecture-09.md` + solutions,
real list `Listas/lista-reais-lecture-09.pdf` + solutions, audio `lecture-09-audio-part{1,2}`,
exercise prompts `lecture-09-exercises-part{1,2,3}`, exam review, Map entries.

Missing, to build now (taught unit, from `Aula/Lecture09.pdf`, Tadelis Ch. 14, MWG 14.C/23.B, Cabral §6.3):
1. Notes unit `Notas/L09/` (subagent A, conventions `.claude/commands/notes.md`, model `Notas/L08/`): map, one
   note per section with U/C/G layers and every step worked, formulas, pitfalls, Python note, figures via
   `figures/make_figures.py` + `Notas/_figstyle.py`, one or two companions (screening menu; revelation /
   VCG) with `check_companions.py` (`.claude/commands/companion.md`), PDF via `notes_pdf.py`, row in
   `Notas/00-index.md`. Status: taught (not estimated).
2. Quizzes (subagent B, `.claude/commands/quiz-gen.md`, validator `.claude/quiz-validate.py`):
   `Simulados/quiz-lecture09-{1,2,3}-*-2026-12-02.md` (10 Qs each) + `quiz-topic-T20-mechanism-design-hard-2026-12-02.md`.
3. Narration `Leituras/lecture-09-notes-narrated.txt` (subagent C after A, `.claude/commands/speechify.md`,
   model `Leituras/lecture-08-notes-narrated.txt`).
4. Me: Map (study-guide L9 row/section, topics-index T20 steps 2–3, 5–6), README/NotebookLM sources
   (notes PDF as `Notas_` source if the pattern exists), verify (compile, validator, companion checks).
