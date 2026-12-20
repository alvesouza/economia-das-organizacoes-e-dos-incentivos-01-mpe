# Advanced companion decks (2026-12-20)

User request: new slide decks, one per taught lecture, with more detail and advanced concepts.
Decisions (user, 2026-12-20): Beamer PDF · "detail + graduate extensions" · constructed worked
examples · real book exercises (verbatim, source line) · update `Map/study-guide.md` · commit (no push).
Sibling plan with the same spec: `finanças-ii-corporativas-01-mpe/.agent/plans/advanced-decks.md`.

## Files

`Aula/advanced/advdeck.sty` (shared style, identical copy in the finance repo) ·
`Aula/advanced/lecture-0N-advanced.tex` → `.pdf`, N = 1–9 · numeric checks
`Aula/advanced/checks/lecture-0N_check.py` (run with `python -I`).

| Deck | Professor's slides | Main sources |
|---|---|---|
| lecture-01 | `Aula/Lecture01.pdf` | Tadelis Ch. 3, §4.1–4.2; MWG §8.A–8.B; Gibbons §1.1.A–B |
| lecture-02 | `Aula/Lecture02.pdf` | Tadelis §4.3, Ch. 5–6; MWG §8.C–8.D, App. A; Gibbons §1.1.C–1.3 |
| lecture-03 | `Aula/Lecture03.pdf` | Tadelis Ch. 6–8; MWG §7.C, §9.A–9.B; Gibbons §2.1, §2.4 |
| lecture-04 | `Aula/Lecture04.pdf` | Tadelis Ch. 8, §10.1–10.2; MWG §9.B; Brexit case |
| lecture-05 | `Aula/Lecture05.pdf` | Tadelis Ch. 9–10; MWG §12.D, App. 12.A; Gibbons §2.3 |
| lecture-06 | `Aula/Lecture06.pdf` | Tadelis §10.6, Ch. 11, §12.1–12.2; Gibbons §2.1.D, §3.1; MWG §8.E, 9.AA |
| lecture-07 | `Aula/Lecture07.pdf` | Tadelis Ch. 12, 15, 16; Gibbons Ch. 4; MWG §9.C, §13.B–13.C |
| lecture-08 | `Aula/Lecture08.pdf` | Tadelis Ch. 13 (+15–16 recap); Gibbons §3.2; MWG §13.B–C; Cabral §6.4 |
| lecture-09 | `Aula/Lecture09.pdf` | Tadelis Ch. 14; MWG §14.C, §23.B–23.D; Cabral §6.3 |

## Deck spec (both repos)

1. **Structure, 30–45 frames:** title · roadmap · *Where this sits* (map to the professor's frames,
   readings with printed pages, prerequisites) · **Detailed layer**: every result of the lecture
   re-derived step by step, nothing skipped, each followed by intuition, why each assumption is
   needed, and a common confusion · **Graduate layer** (`\gradtag`): formal statements as the
   reference books give them ("σ* is an SPE if and only if…"), proofs or proof sketches,
   generalisations, and empirics where relevant (data, estimator, testable prediction, threats to
   identification); material beyond the course scope carries `\scopetag` · **Constructed worked
   examples** (`constructedbox`), solved step by step · **Real exercises** (3–5, `exercisebox` with
   the source line, statement verbatim, then `solutionbox`) · takeaways and further reading with pages.
2. **Real exercises:** source line `<Book short name> (year), Ch. c, Exercise id, p. printed (PDF n) ·
   Answer in book: yes, p. X | no`. Statement complete and verbatim (rules/00_estilo_avaliacao.md §5;
   allowed edits only: LaTeX math, rebuilt tables, undone hyphenation). Any referenced problem,
   table or figure is copied in. No invented exercise under a source line; if a topic has no book
   exercise, report it as a gap (do not write originals).
3. **Numbers:** every numeric claim is checked in the deck's `_check.py` (asserts); script passes.
4. **Build:** `latexmk -pdf` in `Aula/advanced/`; no `!` errors, no undefined references, no
   overfull box above 10pt; `pdffonts`: all Type 1, `uni` yes; `latexmk -c` afterwards.
5. **Language:** English. Quotes and titles verbatim.
6. Agents do not edit the study guide or commit; the main session does both.
