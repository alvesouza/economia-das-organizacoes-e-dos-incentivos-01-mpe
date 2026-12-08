# Cheat sheets for the final exam (Lectures 1–9)

Requested 2026-12-08: an in-depth cheat sheet and a 2-page one, "include every term".

## Sources (no re-derivation)
- `Notas/L0N/*-formulas.md` (all nine): definitions, results, closed forms, numbers (each asserted
  in the unit's Python note).
- Slides `Aula/Lecture0N.pdf` for material the notes lack (notes L04–L08 predate the slides): Brexit
  case, tit-for-tat knife edge, Munich Agreement, outsourcing game, used-car lemons, slides' Spence
  (J/NJ, $c_H\le w\le c_L$), capacity-constrained Bertrand, monitoring mini case, auction formats,
  revenue-equivalence conditions and failures, winner's curse, auctions and organizations,
  screening vs signaling.
- `.agent/notes/errata-game-theory-books.md` for the misprints worth knowing.

## Output
- `Notas/cheat-sheets/cheat-sheet-full.tex` -> PDF: portrait, two columns; per topic block a term
  glossary (every term, one-line definition), results/formulas, method, classic numbers, traps;
  front page "which concept when" map; errata box.
- `Notas/cheat-sheets/cheat-sheet-2page.tex` -> PDF: landscape, 4 columns, exactly 2 pages; every
  term, compressed, key formulas.
- Organised by topic (the notes' unit numbers and the real lecture numbers differ for L4–L8).

## Verify
- pdflatex twice each, no errors; `pdffonts` all Type 1, uni yes; short sheet exactly 2 pages;
  render pages and look.
- Tit-for-tat conditions derived here (not in notes): TFT is an SPE iff
  $\delta=\frac{T-R}{R-S}=\frac{P-S}{T-P}$; Tadelis PD gives 1/5 vs 1/2 (never), slides' knife-edge
  game gives 1/3 = 1/3. Check numerically in a scratch script before printing.
