# Guide: types of equilibrium and Pareto efficiency (PDF)

Requested 2026-12-08: "write a pdf explaining the types of equilibrium, pareto".

## Output
`Notas/guides/equilibrium-types-pareto.tex` -> `.pdf` (pdflatex, lmodern + cmap).

## Content
1. Solution concept vs equilibrium; criteria (existence, uniqueness, invariance).
2. Pareto: dominance, optimality, Pareto set, improvement; quasilinear case (Pareto <=> max total
   surplus); Pareto is about the players only (Cournot firms vs consumers); no logical link with
   equilibrium.
3. Each concept with: definition, game type, how to find it, existence/uniqueness, example, Pareto
   status. Static: strict/weak DSE, IESDS, rationalizability, pure NE, mixed NE. Dynamic: backward
   induction, SPE (NE vs SPE). Repeated: SPE with trigger strategies, folk theorem. Incomplete: BNE,
   PBE, sequential equilibrium, pooling/separating/semi-separating, intuitive criterion. Design:
   dominant-strategy / Bayesian implementation; screening distortion.
4. Nesting diagram (TikZ) and a summary table; traps.

## Sources (numbers already verified in Notas/*python and this session's checks)
Formula sheets `Notas/L0N/*-formulas.md`; Spence pooling-vs-separating Pareto comparison derived here:
separating H nets 50 - 1.5*10 = 35, L 20; pooling at e = 0 pays the prior mean; with share high 0.3:
29 (H prefers separating); with 0.7: 41 (pooling Pareto-dominates separating). Check in a script.

## Verify
pdflatex twice, no errors; pdffonts Type 1 + uni; render pages and look.
