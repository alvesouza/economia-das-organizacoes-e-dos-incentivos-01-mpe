# Review of Artigos/trabalho + NotebookLM prompts (2026-11-30)

User asked (explicitly in Portuguese): a review of the six papers in `Artigos/trabalho/` and
NotebookLM prompts for the main papers and the extras.

Reading of "main" vs "extras": main = the six papers in `Artigos/trabalho/`; extras = the group's
study guide (`Guia_de_estudo_jogo_Sabino_dois_delatores.pdf`) and the two other papers in `Artigos/`
(Fraga et al. 2023, CADE/DEE DT 003). `Artigos/7589-...pdf` is byte-identical to trabalho/1 (Sabino).

Steps
1. Extract text (pdftotext); paper 4 (Leslie) is a scan -> page images read by an agent.
2. Per-paper notes: papers 2, 3, 4, 6 by agents (scratchpad notes-*.md); 1 and 5 read directly.
3. `Artigos/trabalho/revisao-artigos-leniencia.tex` -> PDF (pdflatex, lmodern+cmap, check pdffonts).
   Per paper: referência, pergunta, modelo/método, resultados, avaliação crítica, uso no trabalho.
   Closing synthesis: how the six feed the two-whistleblower model; gaps.
4. Prompts (English per user correction, no language line, < 5,000 chars): `NotebookLM/audio/artigo-0N-*-audio.md`
   for N = 1..6, `extra-*` for the guide and the two extras. Sources copied to
   `NotebookLM/sources/` with `Artigo_`, `Guia_`, `Extra_` prefixes. README rows added.
5. Prompts are English; output language stays an app setting (Portuguese only if the user wants PT audio).
