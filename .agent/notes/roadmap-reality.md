# Roadmap: estimate vs. reality (2026-10-13, from `Aula/Lecture01.pdf`)

## What was estimated (2026-10-09)

From the 2024/34 syllabus record (`Captura de tela 2026-10-07 225909.png`): 30 h ≈ **16 sessions**
of 1 h 50, nine M&R topics in syllabus order (organization, bargaining ×2, efficiency + NEPKE,
market, management + Sears, contracts, adverse selection ×3, moral hazard ×2, managing moral
hazard ×2). Professor and assessment weights unknown. Main book: Milgrom & Roberts (1992).

## What Lecture 1 shows

Instructor **Isabela Brandão Furtado** (isabelabf@insper.edu.br), MPE 4th term 2026. A
**game-theory** course of **10 lectures** (8 content + presentations + final exam), Oct 13 – Dec 8:

| L | Date | Topic |
|---|---|---|
| 1 | Tue Oct 13 | Static games: dominance, iterated elimination |
| 2 | Tue Oct 20 | Static games: Nash equilibrium, mixed strategies |
| 3 | Tue Oct 27 | Dynamic games: backward induction, subgame perfection |
| 4 | Tue Nov 3 | Multistage games and bargaining |
| 5 | **Fri Nov 6** | Repeated games I: cooperation |
| 6 | Tue Nov 10 | Repeated games II: collusion, relational contracts |
| 7 | Tue Nov 17 | Bayesian games, adverse selection and auctions |
| 8 | Tue Nov 24 | Signaling and perfect Bayesian equilibrium |
| 9 | Tue Dec 1 | Short-paper presentations |
| 10 | Tue Dec 8 | Final exam |

Assessment: in-class exercises 10% (pairs, handed in the same day) · short paper in groups 35%
(content 15, presentation and Q&A 15, comments on another group's paper 5; motivation,
literature review, research question and an economic model; partial-submission dates to be
agreed) · final exam (individual) 55%. Slide notation and examples follow **Tadelis (2013)**.

## Where the estimate was wrong

| Estimate | Reality | Consequence |
|---|---|---|
| 16 sessions | 8 content lectures | about half the teaching time; one lecture per week |
| M&R organization topics | game-theory solution concepts | M&R becomes application background, not the spine |
| Bargaining = Coase + private information, alternating offers as a supplement | L4 = multistage games and bargaining | Rubinstein (Aula 2 notes §5.2, list 01–02 block 3) is now core |
| Adverse selection ×3 sessions | L7 (with Bayesian games and auctions) + L8 (signaling, PBE) | same content, as games of incomplete information |
| Moral hazard ×4 sessions | not on the schedule | M&R Ch. 6–7 only through relational contracts (L6) |
| Efficiency, coordination, NEPKE, Sears, S&L | not on the schedule | dropped from the core |
| — | static games, SPE, repeated games, auctions, PBE | new core material, no project coverage yet |
| no exam slot | final exam Dec 8 (55%) | the exam is the main target |
| — | short paper with a model (35%) | needs its own track: topic, model, presentation Dec 1 |

Timing: L4 (Tue Nov 3), L5 (Fri Nov 6) and L6 (Tue Nov 10) fall within eight days — the
heaviest stretch; prepare repeated games before Nov 3.

## Status of material already produced

Built on the old plan (keep as background, do not extend): `Aula/aula-01-notes.md`,
`Aula/aula-02-notes.md`, the six Aula 1–2 quizzes, `Listas/lista-aulas-01-02.*`,
`Listas/pratica-aula-01*.md`, the Aula 1–2 study pack, companions and video. Reusable as-is:
Aula 2 notes §5 (Nash bargaining, Rubinstein) and list 01–02 block 3 for L4.

## 2026-12-02: Lectures 8–9 from the slides

- Lecture 8 (`Aula/Lecture08.pdf`): adverse selection, PBE and Spence repeated from L7 (same numbers), then auctions (formats, IPV, second-price dominance, first-price theta/2 and (n-1)theta/n, revenue equivalence 1/3, failures, oil-field winner's curse -1.25). Auction case = HBS "Auction Vignettes" 9-902-070 + official answers 9-902-167 (`Cases/leilao/`).
- Lecture 9 (`Aula/Lecture09.pdf`): mechanism design (Tadelis Ch. 14) + monopolist screening; presentations. Mechanism design is now in scope for the exam (Dec 8, Lectures 1-9).
- Official Blackboard solutions `Cases/Aula0{1,2,4,5}_*_Solucao*.pdf` agree with the project's own (pharmacies (4,4); shirk 0.1/monitor 0.2; Brexit (-24.7,-14); collusion 9/17).
- Tooling trap: commands sent through the Bash tool can turn a literal backslash-n into a newline, which is how `lista-reais-lectures-01-07.tex` got "ewpage" lines (fixed 2026-12-02). Build backslashes with chr(92) in Python, or write files with the Write tool, and grep for "^ewpage" after edits.
