# Leniency papers in `Artigos/trabalho/` (2026-11-30)

Review (Portuguese, user request): `Artigos/trabalho/revisao-artigos-leniencia.{tex,pdf}`.
Detailed page-cited notes: `.agent/notes/leniency/notes-{2-motta-polo,3-blatter,4-leslie,6-marvao-spagnolo}.md`.
Papers 1 (Sabino) and 5 (Nunes) were read directly; Sabino's findings are also in `short-paper-articles.md`.
NotebookLM prompts (English; rewritten from Portuguese on user correction): `NotebookLM/audio/artigo-0{1..6}-*.md`, `extra-*.md`.
Quizzes (English, 10 hard Qs each, validator PASS): `Simulados/quiz-paper-0{1..6}-*-2026-11-30.md`, `Simulados/quiz-extra-*-2026-11-30.md`.
Word-for-word TTS scripts (original language; footnotes with text read inline, citation-only footnotes and reference lists skipped): `Leituras/artigo-0{1..6}-*-verbatim-narrated.txt`, `Leituras/extra-*-verbatim-narrated.txt` (~116k words, ~13 h at 150 wpm).
Notation: the guide uses θ (reporter share of RC), σ* (confidence index), p̄ (detection threshold); review, prompts and quizzes follow it.

Facts worth not re-deriving:
- `Artigos/7589-...pdf` is byte-identical to `trabalho/1` (Sabino).
- trabalho/2 is the Motta–Polo working paper of 10 May 1999, not IJIO 21(3) 347–379; its pages differ.
- trabalho/3 is the SSRN accepted manuscript; published RIO 52(3) 403–427 (2018), doi 10.1007/s11151-017-9586-8.
- trabalho/4 (Leslie, J. Corp. L. 31, 453–488) is a scan with no text layer.
- trabalho/6: SITE WP 39 (2016); published Handbook of Game Theory and IO vol. II, ch. 4, pp. 57–90 (Elgar 2018).
- Leslie's Table 3 is a stag hunt (R > T > P > S); he says distrust "cannot create a true prisoner's dilemma" (p. 471).
  His costs of confessing do not include criminal exposure (securities law instead).
- Blatter et al. and Motta–Polo select the silent equilibrium by Pareto dominance; the group uses risk dominance.
- Marvão–Spagnolo support "first only" (with limited reductions for later reporters allowed, p. 27) but do not
  state "a generous second place slows the race".
- Guide's two-reporter model drops L from F and T but keeps it in O; with L in all branches, at the paper's numbers
  S − F = −13 < 0 and proposing is dominant under current law (σ* ≈ 0.54 result no longer holds).

Guide v2.0 (2026-12-01, pt-br on user request): concept TTS `Leituras/guia-dois-delatores-v2-conceitos-narrated.txt`,
20-min talk script `Leituras/apresentacao-dois-delatores-20min-narrated.txt`, quiz linking guide to the six papers
`Simulados/quiz-extra-guia-v2-dois-delatores-vinculos-2026-12-01.md` (13 Qs, validator PASS).
- Guide v2.0 §1.9 still lists "exposição penal" among Leslie's costs (inherited from Sabino p. 343); Leslie has securities liability.
- With theta = 1, p-bar falls in RC only if A + M + C < 2L (change log); race is risk dominant iff s < 0.3, i.e. never in CADE's 30-50% band.
Articles-behind-the-talk TTS (pt-br): `Leituras/artigos-apresentacao-dois-delatores-narrated.txt` (6 papers + cement DT 003, per-slide use and cautions).

Final deck (2026-12-01): `Artigos/trabalho/Apresentacao_10min_Dois_Delatores_1592.pptx` — slide 1 is Lava Jato (Setal/SOG leniency 19/03/2015; Camargo Correa TCC R$104 mi; UTC TCC ~R$129 mi), slide 6 uses H1/H2 (H1 says "pedidos demorem mais"). Scripts on it: `Leituras/apresentacao-dois-delatores-20min-narrated.txt`, `Leituras/apresentacao-dois-delatores-slides1-3-10min-narrated.txt`, `Leituras/uso-dos-artigos-na-apresentacao-narrated.txt`. `artigos-apresentacao-dois-delatores-narrated.txt` still follows the earlier deck (cement slide 1).
- Nunes cites Lava Jato only as motivation (abstract); his Bayesian game is generic. Hinloopen-Soetevent exploitable treatment (90%/70% joint) is 2008a; 50%-second design is 2008b.
