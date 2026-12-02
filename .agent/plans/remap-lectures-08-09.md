# Plan: remap the project after Lectures 8–9 slides (2026-12-02)

New inputs: `Aula/Lecture08.pdf` (adverse selection, PBE, signaling repeated from L7 + **auctions**),
`Aula/Lecture09.pdf` (**mechanism design + screening**, Tadelis Ch. 14; monopolist menu, IC/IR,
no distortion at the top), official case solutions `Cases/Aula0{1,2,4,5}_*_Solucao*.pdf`, auction case
PDFs in `Cases/leilao/`. Final exam Tue 2026-12-08 covers Lectures 1–9.

Gaps found: no real list for L8 (auctions) or L9 (mechanism design); no practice list for L9;
NotebookLM audio for L8 is "estimated" (PBE/signaling) and L9 has none; no exercise prompts for L8–9;
Map/ stops at L7 (L8 "no slides yet", L9 placeholder); case solutions not linked.

1. Block 8 (subagent A): 10 real auction exercises (Tadelis Ch. 13, Muñoz-Garcia Ch. 8, Gibbons §3.2,
   MWG if fitting), statements verbatim via practice lists + make_statements.py, solutions
   `lista-reais-lectures-01-05-solutions/lecture-08.tex` + check script, drivers
   `lista-reais-lecture-08.tex`. Own macro file `preamble-08.tex`, own order file `order-08.md`.
2. Block 9 (subagent B): new `pratica-lecture-09.md` (Tadelis 14.x, MWG 14.C.x, 23.B–D.x verbatim),
   10-item block 9, solutions `lecture-09.tex` + check, `preamble-09.tex`, `order-09.md`.
3. Me, in parallel: NotebookLM audio `lecture-08-audio-part{1,2}` rewritten to the real slides (auctions
   now; PBE/signaling part kept short), new `lecture-09-audio-part{1,2}`, a final-exam synthesis audio;
   README rows; copy new sources (slides, lists) into `NotebookLM/sources/`.
4. Me, after 1–2: `lecture-0{8,9}-exercises-part{1,2,3}.md`; combined driver
   `lista-reais-lectures-01-09.tex` + solutions; merge order files.
5. Map: `study-guide.md` (L8, L9, L10 rows and sections; case solutions; auction case), `topics-index.md`,
   `exercises-index.md`, `NotebookLM/README.md`; note in `.agent/notes/roadmap-reality.md`.
6. Verify: pdflatex twice, pdffonts Type 1, check scripts pass, quiz/prompt char counts ≤ 5,000.
