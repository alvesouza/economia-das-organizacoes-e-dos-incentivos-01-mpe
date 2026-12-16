---
tags: [notes, index, map]
date: 2026-10-16
---

# Study notes · index

One folder per lecture, built with `/notes` (spec: `.claude/commands/notes.md`). Each unit
opens at its map, then reads in order: one note per section (layers **U** intuition, **C**
examinable, **G** formal/MWG), then `-formulas`, `-pitfalls` (with an original True/False
self-test) and `-python`. Figures: `python Notas/LNN/figures/make_figures.py`. Companions are
local HTML pages, opened by double-click; each unit's `companions/check_companions.py`
verifies them against Python.

**Units vs. real lectures (2026-11-06).** The units keep the estimated numbering, but the
lectures run about half a lecture behind it: Lecture 3 = L02 §07–09 + L03; Lecture 4 = L03
§05–06 + L05 §01, §03 (slides `Aula/Lecture04.pdf`, the Brexit case); Lecture 5 = L05 + L04
§03, §05–07. See [[../Map/study-guide|study guide]].

**Estimated** units were written from `Map/study-guide.md` and the books before the lecture.
When the slides arrive, run `/notes NN --reconcile`.

| L | Date | Unit | Status | Companions |
|---|---|---|---|---|
| 1 | Oct 13 | [[L01/L01-00-map\|Static games I: dominance, IESDS]] | taught | [Shirk or Work](L01/companions/companion-partnership-dominance.html) · [The Cournot Squeeze](L01/companions/companion-cournot-iesds.html) |
| 2 | Oct 20 | [[L02/L02-00-map\|Static games II: Nash equilibrium, mixed strategies]] | taught (reconciled with `Aula/Lecture02.pdf`, 2026-10-25) | [The Mixing Square](L02/companions/companion-mixed-2x2.html) · [The Cournot Crossing](L02/companions/companion-cournot-best-responses.html) |
| 3 | Oct 27 | [[L03/L03-00-map\|Dynamic games: backward induction, SPE]] | estimated | [The First-Mover Desk](L03/companions/companion-stackelberg-vs-cournot.html) · [The Credible Threat Desk](L03/companions/companion-entry-commitment.html) |
| 4 | Nov 3 | [[L04/L04-00-map\|Multistage games and bargaining]] | estimated | [The Patience Ledger](L04/companions/companion-rubinstein-bargaining.html) · [The Carrot and the Stick](L04/companions/companion-carrot-and-stick.html) |
| 5 | Nov 6 (Fri) | [[L05/L05-00-map\|Repeated games I: cooperation]] | estimated | [The Patience Threshold](L05/companions/companion-grim-trigger.html) · [The Endgame Reward](L05/companions/companion-finite-carrot-stick.html) |
| 6 | Nov 10 | [[L06/L06-00-map\|Repeated games II: collusion, relational contracts]] | estimated | [The Cartel Patience Dial](L06/companions/companion-collusion-threshold.html) · [The No-Shirking Wage](L06/companions/companion-efficiency-wage.html) |
| 7 | Nov 17 | [[L07/L07-00-map\|Bayesian games, adverse selection, auctions]] | estimated | [The Bid Shading Desk](L07/companions/companion-auction-bidding.html) · [The Lemons Ladder](L07/companions/companion-lemons.html) |
| 8 | Nov 24 | [[L08/L08-00-map\|Signaling and PBE]] | estimated | [The Education Signal](L08/companions/companion-spence-signaling.html) · [The MBA Game](L08/companions/companion-mba-game.html) |
| 9 | Dec 1 | [[L09/L09-00-map\|Mechanism design and screening]] | taught (slides `Aula/Lecture09.pdf`; notes built 2026-12-02) | [The Screening Menu](L09/companions/companion-screening-menu.html) · [The Pivotal Tax](L09/companions/companion-pivot-mechanism.html) |

**PDFs** ([L01](L01/L01-notes.pdf) [L02](L02/L02-notes.pdf) [L03](L03/L03-notes.pdf) [L04](L04/L04-notes.pdf) [L05](L05/L05-notes.pdf) [L06](L06/L06-notes.pdf) [L07](L07/L07-notes.pdf) [L08](L08/L08-notes.pdf) [L09](L09/L09-notes.pdf)). Each unit compiles to `Notas/LNN/LNN-notes.pdf` (`python -I ~/.claude/commands/templates/notes_pdf.py Notas/LNN`; rerun after any note edit). **Narrations** (TTS): `Leituras/lecture-NN-notes-narrated.txt`; deep narrations (foundational classes, beyond the slides) `Leituras/lecture-0{1,2}-deep-narrated.txt`, one track per part in `Leituras/lecture-0{1,2}-deep/`.

**Solving guide by lecture:** [How to solve the games, Lectures 1–9](guides/solving-games-by-lecture.pdf) (per lecture: the games by name and class, the solution concepts with Tadelis references, step-by-step recipes to find the equilibrium, worked examples in exam format, traps; closing table "which concept for which game").

**Cross-lecture guide:** [How to write strategies](strategies-guide/how-to-write-strategies.pdf) (complete contingent plans in trees, repeated, Bayesian and signaling games; templates, mistakes, self-check). NotebookLM audio prompt: `NotebookLM/audio/strategies-guide-audio.md`.

**Theory behind the lists:** [[../Listas/theory/00-index|Listas/theory]], technique-order notes (math M01–M10, concepts C01–C28, every step down to basic calculus) and one theory map per list linking each question to the sections its solution uses.

Book misprints found while writing these notes: `.agent/notes/errata-game-theory-books.md`.
Schedule and readings: [[../Map/study-guide|study guide]].
