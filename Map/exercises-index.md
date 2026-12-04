---
tags: [map, cross-reference]
date: 2026-12-02
---

# Source exercises index

#map/exercises

Read first by `/exercise-plan`. One row per exercise; within a book, rows run by chapter, then
exercise number. **Verified = yes** means the number and the page were checked: for the
game-theory books, against the rendered PDF page when the practice lists were built (2026-10-13
for L01, 2026-10-25 for L02–L08); for the other books, read from the converted MD. MWG is a 2-up
scan, so pages not checked by a list come from two-page spreads (e.g. "474–475"): the exercise is on
one of the two pages. Difficulty letters (A/B/C) are MWG's own where the OCR kept them.

**Topics.** The game-theory tables (and the Ch. 7, 9 and 8 rows added to Cabral and Milgrom &
Roberts) use the T1–T20 names of [[Map/topics-index|topics-index]]. The other rows keep the topic
names of the superseded M&R plan (Moral hazard, Coordination through the market, ...), which
`topics-index` keeps under "Background and applications".

**Level and Used in.** Level comes from the list's tier (Foundations → foundational, Exam → exam,
Advanced → advanced); `extra` marks an exercise named only in a list's "Optional extras" paragraph
(no statement reproduced). "Used in" gives the list and item number: `pratica-lecture-03 #14` is
item 14 of `Listas/pratica-lecture-03.md`, `lista-reais #13` is item 13 of
`Listas/lista-reais-lectures-01-04.tex`, and `(sol.)` means a worked solution exists. "—" means no
list uses the exercise yet.

**The 90-exercise real list, Lectures 1–9 (2026-11-06; Lectures 6–7 added 2026-11-20, 8–9 on 2026-12-02)** is not repeated row by row here (rows below carry `lista-reais L8 #k` / `L9 #k` for blocks 8–9): its
items (exercise ID, combined and per-lecture number, difficulty 1–5, and for items 51–70 the practice-list item
whose statement it prints) are in `Listas/lista-reais-lectures-01-05/order.md` (blocks 8–9: `order-08.md`, `order-09.md`), and every one of the 90 has a detailed
solution in `Listas/lista-reais-lectures-01-09-solutions.pdf` (per lecture: `lista-reais-lecture-0N-solutions.pdf`).

**Exam review (2026-12-04):** `Listas/lista-exam-review.pdf` takes 30 of those 90 items (difficulty 3–5: combined items 6–8, 16–18, 25, 27, 30, 34, 37, 38, 45, 46, 48, 49, 56–58, 60, 64, 67, 68, 70, 77, 78, 80, 85, 87, 88), statements unchanged, each headed by the list and item it comes from; solutions in the same order `Listas/lista-exam-review-solutions.pdf`; TTS `Leituras/exam-review-30-narrated.txt`. Selection: `Listas/make_exam_review.py`.

## Game-theory books (Tadelis, Gibbons, Muñoz-Garcia & Toro-Gonzalez, MWG Ch. 7–9, 12–13)

Rows parsed from the tier tables and "Optional extras" paragraphs of
`Listas/pratica-lecture-01.md` … `pratica-lecture-08.md`; each list item has its statement
reproduced verbatim in that list. Per lecture:

| L | List | Items | Sources |
|---|---|---|---|
| 1 | `Listas/pratica-lecture-01.md` | 24 | Tadelis 3–4, Gibbons 1, MWG 8.B, Muñoz-Garcia 1 |
| 2 | `Listas/pratica-lecture-02.md` | 25 | Tadelis 5–6 (12), Gibbons 1 (6), MWG 8.C–8.D (4), Muñoz-Garcia 2–3 (3) |
| 3 | `Listas/pratica-lecture-03.md` | 25 | Tadelis 7–8 (16), Muñoz-Garcia 4 (5), MWG 9.B.4–5, Gibbons 2.1 |
| 4 | `Listas/pratica-lecture-04.md` | 25 | Tadelis 9, 11 (13), Gibbons 2 (5), Muñoz-Garcia 4, 6 (5), MWG 9.B.12–13 |
| 5 | `Listas/pratica-lecture-05.md` | 17 | Tadelis 10 (5), Gibbons 2 (4), Cabral 7 (3), Muñoz-Garcia 6 (3), MWG 12.AA.1–2 |
| 6 | `Listas/pratica-lecture-06.md` | 25 | Muñoz-Garcia 5–6 (9), Gibbons 2 (4), Tadelis 10 (4), M&R Ch. 8 (6), Cabral 9 (3) |
| 7 | `Listas/pratica-lecture-07.md` | 24 | Tadelis 12–13 (14), Gibbons 3 (5), Muñoz-Garcia 7–8 (3), MWG 13.B.1–2 |
| 8 | `Listas/pratica-lecture-08.md` | 25 | Tadelis 15–16 (10), Gibbons 4 (6), Muñoz-Garcia 9, 11 (5), MWG 13.C (4) |

Worked solutions: `Listas/pratica-lecture-01-solutions.pdf` (all 24 items of L01) and
`Listas/lista-reais-lectures-01-04-solutions.pdf` (the 24 items of `lista-reais`, drawn from
L01–L04). The other lists have none yet. Cabral Ch. 7 and 9 rows are in the
[[#Cabral (2017, 2nd ed.)|Cabral table]], Milgrom & Roberts Ch. 8 rows in the
[[#Milgrom & Roberts (1992)|Milgrom & Roberts table]].

### Tadelis (2013)

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| 3.1 | Ch. 3 | 58 | Normal-form games and solution concepts | extra | yes | pratica-lecture-01 (extra) |
| 3.2 | Ch. 3 | 58 | Normal-form games and solution concepts | foundational | yes | pratica-lecture-01 #1 (sol.) |
| 3.3 | Ch. 3 | 58 | Normal-form games and solution concepts | extra | yes | pratica-lecture-01 (extra) |
| 3.4 | Ch. 3 | 58 | Normal-form games and solution concepts | foundational | yes | pratica-lecture-01 #2 (sol.) |
| 3.5 | Ch. 3 | 58 | Normal-form games and solution concepts | extra | yes | pratica-lecture-01 (extra) |
| 3.6 | Ch. 3 | 58 | Normal-form games and solution concepts | exam | yes | pratica-lecture-01 #9 (sol.) |
| 3.7 | Ch. 3 | 58 | Normal-form games and solution concepts | exam | yes | pratica-lecture-01 #10 (sol.) |
| 4.1 | Ch. 4 | 76 | Dominance and IESDS | exam | yes | pratica-lecture-01 #11 (sol.) |
| 4.2 | Ch. 4 | 76 | Dominance and IESDS | exam | yes | pratica-lecture-01 #12 (sol.) |
| 4.3 | Ch. 4 | 76 | Dominance and IESDS; Auctions | exam | yes | pratica-lecture-01 #17 (sol.) |
| 4.4 | Ch. 4 | 76–77 | Dominance and IESDS; Auctions | advanced | yes | pratica-lecture-01 #24 (sol.) |
| 4.5 | Ch. 4 | 77 | Dominance and IESDS | foundational | yes | pratica-lecture-01 #6 (sol.); lista-reais #1 (sol.) |
| 4.6 | Ch. 4 | 77 | Dominance and IESDS | exam | yes | pratica-lecture-01 #15 (sol.); lista-reais #3 (sol.) |
| 4.7 | Ch. 4 | 77–78 | Dominance and IESDS | exam | yes | pratica-lecture-01 #16 (sol.); lista-reais #4 (sol.) |
| 4.8 | Ch. 4 | 78 | Best responses and rationalizability | extra | yes | pratica-lecture-02 (extra) |
| 4.9 | Ch. 4 | 78 | Best responses and rationalizability | extra | yes | pratica-lecture-02 (extra) |
| 4.10 | Ch. 4 | 78 | Dominance and IESDS; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-01 #18 (sol.) |
| 5.1 | Ch. 5 | 95 | Best responses and rationalizability; Nash equilibrium | exam | yes | pratica-lecture-02 #9 |
| 5.2 | Ch. 5 | 95 | Best responses and rationalizability; Nash equilibrium | exam | yes | pratica-lecture-02 #10 |
| 5.3 | Ch. 5 | 95–96 | Best responses and rationalizability; Nash equilibrium | exam | yes | pratica-lecture-02 #11 |
| 5.4 | Ch. 5 | 96 | Nash equilibrium | extra | yes | pratica-lecture-02 (extra) |
| 5.5 | Ch. 5 | 96 | Best responses and rationalizability; Nash equilibrium | foundational | yes | pratica-lecture-02 #3 |
| 5.6 | Ch. 5 | 96 | Nash equilibrium | foundational | yes | pratica-lecture-02 #2; lista-reais #7 (sol.) |
| 5.7 | Ch. 5 | 96 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-02 (extra) |
| 5.8 | Ch. 5 | 96–97 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-02 #12; lista-reais #9 (sol.) |
| 5.12 | Ch. 5 | 98 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | advanced | yes | pratica-lecture-02 #22 |
| 5.15 | Ch. 5 | 99 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | advanced | yes | pratica-lecture-02 #25 |
| 6.1 | Ch. 6 | 123 | Mixed strategies and existence | foundational | yes | pratica-lecture-02 #7 |
| 6.2 | Ch. 6 | 123 | Mixed strategies and existence; Dominance and IESDS | extra | yes | pratica-lecture-02 (extra) |
| 6.3 | Ch. 6 | 123 | Mixed strategies and existence; Dominance and IESDS | advanced | yes | pratica-lecture-02 #24 |
| 6.5 | Ch. 6 | 124 | Mixed strategies and existence | exam | yes | pratica-lecture-02 #16 |
| 6.6 | Ch. 6 | 124 | Mixed strategies and existence; Dominance and IESDS | extra | yes | pratica-lecture-02 (extra) |
| 6.8 | Ch. 6 | 125 | Mixed strategies and existence | exam | yes | pratica-lecture-02 #17; lista-reais #10 (sol.) |
| 7.1 | Ch. 7 | 147 | Extensive form, strategies and information | foundational | yes | pratica-lecture-03 #1 |
| 7.2 | Ch. 7 | 147 | Extensive form, strategies and information | foundational | yes | pratica-lecture-03 #2 |
| 7.3 | Ch. 7 | 147–148 | Extensive form, strategies and information | extra | yes | pratica-lecture-03 (extra) |
| 7.4 | Ch. 7 | 148 | Extensive form, strategies and information | exam | yes | pratica-lecture-03 #9 |
| 7.5 | Ch. 7 | 148 | Extensive form, strategies and information | extra | yes | pratica-lecture-03 (extra) |
| 7.6 | Ch. 7 | 148–149 | Extensive form, strategies and information | foundational | yes | pratica-lecture-03 #5 |
| 7.7 | Ch. 7 | 149 | Extensive form, strategies and information | extra | yes | pratica-lecture-03 (extra) |
| 7.8 | Ch. 7 | 149 | Extensive form, strategies and information; Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| 7.9 | Ch. 7 | 149–150 | Extensive form, strategies and information | exam | yes | pratica-lecture-03 #10 |
| 7.10 | Ch. 7 | 150 | Extensive form, strategies and information | exam | yes | pratica-lecture-03 #11 |
| 8.1 | Ch. 8 | 170 | Backward induction and subgame perfection; Mixed strategies and existence | extra | yes | pratica-lecture-03 (extra) |
| 8.2 | Ch. 8 | 170 | Backward induction and subgame perfection; Mixed strategies and existence | extra | yes | pratica-lecture-03 (extra) |
| 8.3 | Ch. 8 | 170 | Backward induction and subgame perfection; Multistage games (carrot and stick, one-stage deviation) | extra | yes | pratica-lecture-03 (extra) |
| 8.4 | Ch. 8 | 170 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | advanced | yes | pratica-lecture-03 #23 |
| 8.5 | Ch. 8 | 170 | Backward induction and subgame perfection | exam | yes | pratica-lecture-03 #12 |
| 8.6 | Ch. 8 | 170–171 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-03 #16 |
| 8.7 | Ch. 8 | 171 | Commitment and credibility (Stackelberg, entry, time inconsistency); Backward induction and subgame perfection | advanced | yes | pratica-lecture-03 #21 |
| 8.8 | Ch. 8 | 171–172 | Commitment and credibility (Stackelberg, entry, time inconsistency); Backward induction and subgame perfection | foundational | yes | pratica-lecture-03 #6; lista-reais #13 (sol.) |
| 8.9 | Ch. 8 | 172 | Commitment and credibility (Stackelberg, entry, time inconsistency) | extra | yes | pratica-lecture-03 (extra) |
| 8.10 | Ch. 8 | 172 | Backward induction and subgame perfection | exam | yes | pratica-lecture-03 #13; lista-reais #15 (sol.) |
| 8.11 | Ch. 8 | 172–173 | Backward induction and subgame perfection | exam | yes | pratica-lecture-03 #14 |
| 8.12 | Ch. 8 | 173 | Commitment and credibility (Stackelberg, entry, time inconsistency); Backward induction and subgame perfection | advanced | yes | pratica-lecture-03 #22 |
| 8.13 | Ch. 8 | 173–174 | Commitment and credibility (Stackelberg, entry, time inconsistency); Backward induction and subgame perfection | exam | yes | pratica-lecture-03 #15; lista-reais #16 (sol.) |
| 8.14 | Ch. 8 | 174 | Commitment and credibility (Stackelberg, entry, time inconsistency) | extra | yes | pratica-lecture-03 (extra) |
| 8.15 | Ch. 8 | 174 | Commitment and credibility (Stackelberg, entry, time inconsistency) | exam | yes | pratica-lecture-03 #18 |
| 8.16 | Ch. 8 | 174 | Commitment and credibility (Stackelberg, entry, time inconsistency) | advanced | yes | pratica-lecture-03 #25 |
| 9.1 | Ch. 9 | 186–187 | Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-04 #1; lista-reais #19 (sol.) |
| 9.2 | Ch. 9 | 187 | Multistage games (carrot and stick, one-stage deviation) | exam | yes | pratica-lecture-04 #10 |
| 9.3 | Ch. 9 | 187–188 | Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-04 #2 |
| 9.4 | Ch. 9 | 188 | Multistage games (carrot and stick, one-stage deviation) | exam | yes | pratica-lecture-04 #11; lista-reais #21 (sol.) |
| 9.5 | Ch. 9 | 188–189 | Multistage games (carrot and stick, one-stage deviation) | advanced | yes | pratica-lecture-04 #19 |
| 9.6 | Ch. 9 | 189 | Multistage games (carrot and stick, one-stage deviation) | exam | yes | pratica-lecture-04 #12 |
| 10.1 | Ch. 10 | 215 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 10.2 | Ch. 10 | 215 | Repeated games and the folk theorem | foundational | yes | pratica-lecture-05 #4 |
| 10.3 | Ch. 10 | 215–216 | Repeated games and the folk theorem | exam | yes | pratica-lecture-05 #9 |
| 10.4 | Ch. 10 | 216 | Reputation and relational contracts | exam | yes | pratica-lecture-06 #14 |
| 10.5 | Ch. 10 | 216–217 | Repeated games and the folk theorem | exam | yes | pratica-lecture-05 #12 |
| 10.6 | Ch. 10 | 217 | Reputation and relational contracts | exam | yes | pratica-lecture-06 #15 |
| 10.7 | Ch. 10 | 217–218 | Repeated games and the folk theorem; Reputation and relational contracts | advanced | yes | pratica-lecture-05 #14; pratica-lecture-06 (extra) |
| 10.8 | Ch. 10 | 218 | Collusion and price wars | exam | yes | pratica-lecture-06 #10 |
| 10.9 | Ch. 10 | 218–219 | Repeated games and the folk theorem | foundational | yes | pratica-lecture-05 #5 |
| 10.10 | Ch. 10 | 219 | Reputation and relational contracts | advanced | yes | pratica-lecture-06 #23 |
| 10.11 | Ch. 10 | 219 | Reputation and relational contracts | extra | yes | pratica-lecture-06 (extra) |
| 10.12 | Ch. 10 | 219 | Repeated games and the folk theorem; Reputation and relational contracts | extra | yes | pratica-lecture-05 (extra) |
| 11.1 | Ch. 11 | 236 | Strategic bargaining | foundational | yes | pratica-lecture-04 #6 |
| 11.2 | Ch. 11 | 236 | Strategic bargaining; Commitment and credibility (Stackelberg, entry, time inconsistency) | exam | yes | pratica-lecture-04 #13; lista-reais #22 (sol.) |
| 11.3 | Ch. 11 | 236 | Strategic bargaining | exam | yes | pratica-lecture-04 #14 |
| 11.4 | Ch. 11 | 236 | Strategic bargaining | exam | yes | pratica-lecture-04 #15 |
| 11.5 | Ch. 11 | 236–237 | Strategic bargaining | exam | yes | pratica-lecture-04 #16; lista-reais #23 (sol.) |
| 11.6 | Ch. 11 | 237 | Strategic bargaining | exam | yes | pratica-lecture-04 #18 |
| 11.7 | Ch. 11 | 237 | Strategic bargaining | advanced | yes | pratica-lecture-04 #25 |
| 12.1 | Ch. 12 | 266 | Bayesian games and Bayesian Nash equilibrium | foundational | yes | pratica-lecture-07 #4 |
| 12.2 | Ch. 12 | 266 | Bayesian games and Bayesian Nash equilibrium; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-07 #9 |
| 12.3 | Ch. 12 | 266–267 | Bayesian games and Bayesian Nash equilibrium | exam | yes | pratica-lecture-07 #11 |
| 12.4 | Ch. 12 | 267 | Bayesian games and Bayesian Nash equilibrium | extra | yes | pratica-lecture-07 (extra) |
| 12.5 | Ch. 12 | 267–268 | Adverse selection | exam | yes | pratica-lecture-07 #13 |
| 12.6 | Ch. 12 | 268 | Adverse selection | exam | yes | pratica-lecture-07 #14 |
| 12.7 | Ch. 12 | 268 | Adverse selection; Bayesian games and Bayesian Nash equilibrium | advanced | yes | pratica-lecture-07 #21 |
| 12.8 | Ch. 12 | 268–269 | Bayesian games and Bayesian Nash equilibrium; Auctions | exam | yes | pratica-lecture-07 #18 |
| 12.9 | Ch. 12 | 269 | Bayesian games and Bayesian Nash equilibrium; Mixed strategies and existence | exam | yes | pratica-lecture-07 #12 |
| 12.10 | Ch. 12 | 269 | Bayesian games and Bayesian Nash equilibrium; Mixed strategies and existence | extra | yes | pratica-lecture-07 (extra) |
| 13.1 | Ch. 13 | 285 | Auctions | foundational | yes | pratica-lecture-07 #5; lista-reais L8 #1 (sol.) |
| 13.2 | Ch. 13 | 285 | Auctions | foundational | yes | pratica-lecture-07 #8; lista-reais L8 #3 (sol.) |
| 13.3 | Ch. 13 | 285–286 | Auctions | exam | yes | pratica-lecture-07 #17; lista-reais L8 #7 (sol.) |
| 13.4 | Ch. 13 | 286 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| 13.5 | Ch. 13 | 286 | Auctions | advanced | yes | pratica-lecture-07 #23 |
| 13.6 | Ch. 13 | 286–287 | Auctions | advanced | yes | pratica-lecture-07 #26; lista-reais L8 #9 (sol.) |
| 13.7 | Ch. 13 | 287 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| 13.8 | Ch. 13 | 287 | Auctions | exam | yes | pratica-lecture-07 #25; lista-reais L8 #8 (sol.) |
| 13.9 | Ch. 13 | 287 | Auctions | exam | yes | pratica-lecture-07 #16; lista-reais L8 #6 (sol.) |
| 13.10 | Ch. 13 | 287 | Auctions; Bayesian games and Bayesian Nash equilibrium | advanced | yes | pratica-lecture-07 #24; lista-reais L8 #10 (sol.) |
| 14.1 | Ch. 14 | 299 | Mechanism design and screening | foundational | yes | pratica-lecture-09 #1; lista-reais L9 #1 (sol.) |
| 15.1 | Ch. 15 | 314 | Perfect Bayesian equilibrium | foundational | yes | pratica-lecture-08 #1 |
| 15.3 | Ch. 15 | 315–316 | Perfect Bayesian equilibrium | foundational | yes | pratica-lecture-08 #3 |
| 15.4 | Ch. 15 | 316 | Signaling and refinements | extra | yes | pratica-lecture-08 (extra) |
| 15.5 | Ch. 15 | 316–317 | Perfect Bayesian equilibrium | exam | yes | pratica-lecture-08 #10 |
| 15.6 | Ch. 15 | 317 | Perfect Bayesian equilibrium | advanced | yes | pratica-lecture-08 #18 |
| 16.1 | Ch. 16 | 335 | Signaling and refinements | extra | yes | pratica-lecture-08 (extra) |
| 16.2 | Ch. 16 | 335 | Signaling and refinements; Commitment and credibility (Stackelberg, entry, time inconsistency) | extra | yes | pratica-lecture-08 (extra) |
| 16.3 | Ch. 16 | 335–336 | Signaling and refinements; Commitment and credibility (Stackelberg, entry, time inconsistency) | exam | yes | pratica-lecture-08 #13 |
| 16.4 | Ch. 16 | 336–337 | Signaling and refinements | exam | yes | pratica-lecture-08 #12 |
| 16.5 | Ch. 16 | 337 | Signaling and refinements | foundational | yes | pratica-lecture-08 #7 |
| 16.6 | Ch. 16 | 337–338 | Signaling and refinements | exam | yes | pratica-lecture-08 #15 |
| 16.7 | Ch. 16 | 338 | Signaling and refinements | advanced | yes | pratica-lecture-08 #19 |
| 16.8 | Ch. 16 | 338 | Signaling and refinements | exam | yes | pratica-lecture-08 #16 |

### Gibbons (1992)

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| 1.2 | §1.1 | 48 | Dominance and IESDS | foundational | yes | pratica-lecture-01 #7 (sol.); lista-reais #2 (sol.) |
| 1.3 | §1.1 | 49 | Nash equilibrium | foundational | yes | pratica-lecture-02 #4 |
| 1.5 | §1.2 | 49 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-02 #13 |
| 1.6 | §1.2 | 49 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-02 #14; lista-reais #11 (sol.) |
| 1.7 | §1.2 | 49–50 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-02 #15 |
| 1.8 | §1.1 | 50 | Nash equilibrium | extra | yes | pratica-lecture-02 (extra) |
| 1.12 | §1.3 | 51 | Mixed strategies and existence | foundational | yes | pratica-lecture-02 #8 |
| 1.13 | §1.3 | 51 | Nash equilibrium; Mixed strategies and existence | extra | yes | pratica-lecture-02 (extra) |
| 1.14 | §1.3 | 51 | Nash equilibrium; Mixed strategies and existence | advanced | yes | pratica-lecture-02 #20 |
| 2.1 | §2.1 | 130 | Backward induction and subgame perfection | advanced | yes | pratica-lecture-03 #24; lista-reais #18 (sol.) |
| 2.2 | §2.1 | 130–131 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| 2.3 | §2.1 | 131 | Strategic bargaining | extra | yes | pratica-lecture-04 (extra) |
| 2.4 | §2.1 | 131–132 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| 2.6 (= Tadelis 8.4) | §2.2 | 133 | Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-04 #4; lista-reais #20 (sol.) |
| 2.7 | §2.2 | 133 | Multistage games (carrot and stick, one-stage deviation) | extra | yes | pratica-lecture-04 (extra) |
| 2.8 | §2.2 | 133 | Multistage games (carrot and stick, one-stage deviation) | advanced | yes | pratica-lecture-04 #20 |
| 2.9 | §2.2 | 133–134 | Multistage games (carrot and stick, one-stage deviation) | extra | yes | pratica-lecture-04 (extra) |
| 2.10 | §2.3 | 134 | Repeated games and the folk theorem; Multistage games (carrot and stick, one-stage deviation) | exam | yes | pratica-lecture-05 #7 |
| 2.11 | §2.3 | 135 | Repeated games and the folk theorem; Multistage games (carrot and stick, one-stage deviation) | exam | yes | pratica-lecture-05 #8 |
| 2.12 | §2.3 | 135 | Repeated games and the folk theorem | foundational | yes | pratica-lecture-05 #1 |
| 2.13 | §2.3 | 135 | Collusion and price wars | foundational | yes | pratica-lecture-06 #4 |
| 2.14 | §2.3 | 135–136 | Collusion and price wars | advanced | yes | pratica-lecture-06 #21 |
| 2.15 | §2.3 | 136 | Collusion and price wars | exam | yes | pratica-lecture-06 #13 |
| 2.16 | §2.3 | 136 | Repeated games and the folk theorem; Reputation and relational contracts | advanced | yes | pratica-lecture-05 #15; pratica-lecture-06 (extra) |
| 2.17 | §2.3 | 136–137 | Reputation and relational contracts | advanced | yes | pratica-lecture-06 #24 |
| 2.19 | §2.4 | 137 | Strategic bargaining | exam | yes | pratica-lecture-04 #17 |
| 2.20 | §2.4 | 137–138 | Strategic bargaining | advanced | yes | pratica-lecture-04 #21 |
| 2.22 | §2.4 | 138 | Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-04 #3 |
| 2.23 | §2.4 | 138 | Multistage games (carrot and stick, one-stage deviation); Mixed strategies and existence | extra | yes | pratica-lecture-04 (extra) |
| 3.1 | §3.5 | 169 | Bayesian games and Bayesian Nash equilibrium | foundational | yes | pratica-lecture-07 #1 |
| 3.2 | §3.5 | 169 | Bayesian games and Bayesian Nash equilibrium; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-07 (extra) |
| 3.3 | §3.5 | 169 | Bayesian games and Bayesian Nash equilibrium; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-07 #10 |
| 3.4 | §3.5 | 169–170 | Bayesian games and Bayesian Nash equilibrium | foundational | yes | pratica-lecture-07 #3 |
| 3.5 | §3.5 | 170 | Bayesian games and Bayesian Nash equilibrium; Mixed strategies and existence | extra | yes | pratica-lecture-07 (extra) |
| 3.6 | §3.5 | 170 | Auctions | exam | yes | pratica-lecture-07 #15; lista-reais L8 #5 (sol.) |
| 3.7 | §3.5 | 170–171 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| 3.8 | §3.5 | 171–172 | Adverse selection; Auctions | advanced | yes | pratica-lecture-07 #22 |
| 4.1 | §4.1 | 245 | Perfect Bayesian equilibrium | foundational | yes | pratica-lecture-08 #2 |
| 4.2 | §4.1 | 245–246 | Perfect Bayesian equilibrium | exam | yes | pratica-lecture-08 #9 |
| 4.3 | §4.2 | 246–247 | Signaling and refinements | foundational | yes | pratica-lecture-08 #5 |
| 4.4 | §4.2 | 248 | Signaling and refinements | foundational | yes | pratica-lecture-08 #6 |
| 4.5 | §4.2 | 249 | Perfect Bayesian equilibrium; Signaling and refinements | extra | yes | pratica-lecture-08 (extra) |
| 4.6 | §4.2 | 249 | Signaling and refinements | extra | yes | pratica-lecture-08 (extra) |
| 4.7 | §4.2 | 249 | Signaling and refinements | advanced | yes | pratica-lecture-08 #20 |
| 4.16 | §4.4 | 253 | Signaling and refinements | exam | yes | pratica-lecture-08 #17 |

### Muñoz-Garcia & Toro-Gonzalez (2019)

Exercises are numbered within each chapter; every one has a worked answer in the book. The eight
Ch. 9 and 11 extras of Lecture 8 have pages taken from the PDF bookmarks with the registry offsets,
not read off the page, so they are not verified.

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| Ex. 2 | Ch. 1 | 4 | Normal-form games and solution concepts | foundational | yes | pratica-lecture-01 #3 (sol.) |
| Ex. 5 | Ch. 1 | 8 | Normal-form games and solution concepts | foundational | yes | pratica-lecture-01 #4 (sol.) |
| Ex. 6–8 | Ch. 1 | 11–14 | Dominance and IESDS | extra | yes | pratica-lecture-01 (extra) |
| Ex. 9 | Ch. 1 | 17 | Dominance and IESDS | foundational | yes | pratica-lecture-01 #8 (sol.) |
| Ex. 11 | Ch. 1 | 20 | Dominance and IESDS | extra | yes | pratica-lecture-01 (extra) |
| Ex. 12 | Ch. 1 | 23 | Dominance and IESDS | exam | yes | pratica-lecture-01 #14 (sol.); lista-reais #5 (sol.) |
| Ex. 13 | Ch. 1 | 26 | Dominance and IESDS | foundational | yes | pratica-lecture-01 #5 (sol.) |
| Ex. 16 | Ch. 1 | 31 | Dominance and IESDS | advanced | yes | pratica-lecture-01 #19 (sol.) |
| Ex. 17 | Ch. 1 | 33 | Dominance and IESDS | extra | yes | pratica-lecture-01 (extra) |
| Ex. 2 | Ch. 2 | 41 | Nash equilibrium | foundational | yes | pratica-lecture-02 #1 |
| Ex. 7 | Ch. 2 | 48 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | foundational | yes | pratica-lecture-02 #5 |
| Ex. 16 | Ch. 2 | 76 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-02 (extra) |
| Ex. 1 | Ch. 3 | 86–87 | Mixed strategies and existence | foundational | yes | pratica-lecture-02 #6; lista-reais #8 (sol.) |
| Ex. 10 | Ch. 3 | 114 | Mixed strategies and existence | extra | yes | pratica-lecture-02 (extra) |
| Ex. 1 | Ch. 4 | 154 | Strategic bargaining | foundational | yes | pratica-lecture-04 #7 |
| Ex. 2 | Ch. 4 | 156 | Commitment and credibility (Stackelberg, entry, time inconsistency) | extra | yes | pratica-lecture-03 (extra) |
| Ex. 3 | Ch. 4 | 160 | Backward induction and subgame perfection | foundational | yes | pratica-lecture-03 #3; lista-reais #14 (sol.) |
| Ex. 4 | Ch. 4 | 163 | Backward induction and subgame perfection | foundational | yes | pratica-lecture-03 #4 |
| Ex. 5 | Ch. 4 | 166 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| Ex. 6 | Ch. 4 | 169 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| Ex. 9 | Ch. 4 | 176–177 | Backward induction and subgame perfection | foundational | yes | pratica-lecture-03 #7 |
| Ex. 10 | Ch. 4 | 177 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| Ex. 11 | Ch. 4 | 180 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | foundational | yes | pratica-lecture-03 #8 |
| Ex. 12 | Ch. 4 | 185–186 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | exam | yes | pratica-lecture-03 #17; lista-reais #17 (sol.) |
| Ex. 13 | Ch. 4 | 189 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-03 (extra) |
| Ex. 14 | Ch. 4 | 192 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-03 (extra) |
| Ex. 15 | Ch. 4 | 195 | Commitment and credibility (Stackelberg, entry, time inconsistency); Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-03 (extra) |
| Ex. 16 | Ch. 4 | 198–199 | Strategic bargaining | foundational | yes | pratica-lecture-04 #8 |
| Ex. 17 | Ch. 4 | 199–200 | Strategic bargaining | foundational | yes | pratica-lecture-04 #9 |
| Ex. 18 | Ch. 4 | 200–201 | Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-04 #5 |
| Ex. 19 | Ch. 4 | 202 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| Ex. 20 | Ch. 4 | 204 | Backward induction and subgame perfection | extra | yes | pratica-lecture-03 (extra) |
| Ex. 4 | Ch. 5 | 228 | Collusion and price wars | foundational | yes | pratica-lecture-06 #1 |
| Ex. 5 | Ch. 5 | 231 | Collusion and price wars | foundational | yes | pratica-lecture-06 #2 |
| Ex. 8 | Ch. 5 | 239 | Collusion and price wars | exam | yes | pratica-lecture-06 #9 |
| Ex. 1 | Ch. 6 | 274 | Repeated games and the folk theorem | foundational | yes | pratica-lecture-05 #6 |
| Ex. 2 | Ch. 6 | 278 | Collusion and price wars | foundational | yes | pratica-lecture-06 #3 |
| Ex. 3 | Ch. 6 | 282–283 | Collusion and price wars | exam | yes | pratica-lecture-06 #11 |
| Ex. 4 | Ch. 6 | 287 | Collusion and price wars | exam | yes | pratica-lecture-06 #12 |
| Ex. 5 | Ch. 6 | 290–291 | Collusion and price wars | advanced | yes | pratica-lecture-06 #18 |
| Ex. 6 | Ch. 6 | 292–293 | Repeated games and the folk theorem | exam | yes | pratica-lecture-05 #11 |
| Ex. 7 | Ch. 6 | 299 | Repeated games and the folk theorem | extra | yes | pratica-lecture-05 (extra) |
| Ex. 8 | Ch. 6 | 303 | Strategic bargaining | advanced | yes | pratica-lecture-04 #24; lista-reais #24 (sol.) |
| Ex. 9 | Ch. 6 | 305 | Repeated games and the folk theorem | exam | yes | pratica-lecture-05 #13 |
| Ex. 10 | Ch. 6 | 310 | Collusion and price wars | advanced | yes | pratica-lecture-06 #20 |
| Ex. 1 | Ch. 7 | 318–319 | Bayesian games and Bayesian Nash equilibrium | foundational | yes | pratica-lecture-07 #2 |
| Ex. 4 | Ch. 7 | 331 | Bayesian games and Bayesian Nash equilibrium | extra | yes | pratica-lecture-07 (extra) |
| Ex. 5 | Ch. 7 | 336 | Bayesian games and Bayesian Nash equilibrium; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-07 (extra) |
| Ex. 6 | Ch. 7 | 339 | Bayesian games and Bayesian Nash equilibrium | extra | yes | pratica-lecture-07 (extra) |
| Ex. 7 | Ch. 7 | 343 | Bayesian games and Bayesian Nash equilibrium | extra | yes | pratica-lecture-07 (extra) |
| Ex. 1 | Ch. 8 | 350 | Auctions | foundational | yes | pratica-lecture-07 #7; lista-reais L8 #4 (sol.) |
| Ex. 2 | Ch. 8 | 352 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 3 | Ch. 8 | 355 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 4 | Ch. 8 | 362 | Auctions | foundational | yes | pratica-lecture-07 #6; lista-reais L8 #2 (sol.) |
| Ex. 5 | Ch. 8 | 364–365 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 6 | Ch. 8 | 364–365 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 7 | Ch. 8 | 371 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 8 | Ch. 8 | 371 | Auctions | extra | yes | pratica-lecture-07 (extra) |
| Ex. 1 | Ch. 9 | 376–377 | Signaling and refinements | foundational | yes | pratica-lecture-08 #4 |
| Ex. 2 | Ch. 9 | 385–386 | Signaling and refinements | foundational | yes | pratica-lecture-08 #8 |
| Ex. 3 | Ch. 9 | 394 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 4 | Ch. 9 | 406 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 5 | Ch. 9 | 422–423 | Signaling and refinements | exam | yes | pratica-lecture-08 #11 |
| Ex. 6 | Ch. 9 | 432 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 7 | Ch. 9 | 437 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 8 | Ch. 9 | 442–443 | Mechanism design and screening (second-degree price discrimination) | exam | yes | pratica-lecture-09 #7; lista-reais L9 #7 (sol.); book answer has two errors (errata) |
| Ex. 1 | Ch. 11 | 482 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 2 | Ch. 11 | 487 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 3 | Ch. 11 | 497 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |
| Ex. 4 | Ch. 11 | 500 | Signaling and refinements | advanced | yes | pratica-lecture-08 #21 |
| Ex. 5 | Ch. 11 | 505 | Signaling and refinements; Commitment and credibility (Stackelberg, entry, time inconsistency) | exam | yes | pratica-lecture-08 #14 |
| Ex. 6 | Ch. 11 | 510 | Signaling and refinements | extra | no (PDF bookmark; not opened) | pratica-lecture-08 (extra) |

### MWG (1995), Ch. 7–9 and 12–13

PDF page = (printed + 20) // 2 (see `Livros/book-registry.json`). No list uses a Ch. 7 exercise
yet. All Ch. 9 and 13 rows of the former MWG table now live here, re-tagged with T-topic names; rows
no list uses keep their 2-up page spreads and levels. Where a list read a single page (9.B.12,
13.C.1–13.C.5), its page replaces the spread, and the list's tier replaces the old level.

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| 8.B.1 | §8.B | 262 | Dominance and IESDS | exam | yes | pratica-lecture-01 #13 (sol.) |
| 8.B.3 | §8.B | 262 | Dominance and IESDS; Auctions | advanced | yes | pratica-lecture-01 #23 (sol.) |
| 8.B.4 | §8.B | 262 | Dominance and IESDS | advanced | yes | pratica-lecture-01 #20 (sol.) |
| 8.B.5 | §8.B | 262 | Dominance and IESDS; Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | advanced | yes | pratica-lecture-01 #21 (sol.); lista-reais #6 (sol.) |
| 8.B.7 | §8.B | 262 | Dominance and IESDS | advanced | yes | pratica-lecture-01 #22 (sol.) |
| 8.C.1 | §8.C | 262 | Best responses and rationalizability | advanced | yes | pratica-lecture-02 #19 |
| 8.D.2 | §8.D | 263 | Best responses and rationalizability; Nash equilibrium | exam | yes | pratica-lecture-02 #18 |
| 8.D.3 | §8.D | 263 | Nash equilibrium; Auctions | advanced | yes | pratica-lecture-02 #21 |
| 8.D.4 | §8.D | 263 | Nash equilibrium; Dominance and IESDS | extra | yes | pratica-lecture-02 (extra) |
| 8.D.5 | §8.D | 263–264 | Oligopoly and continuous games (Cournot, Bertrand, commons, Hotelling) | extra | yes | pratica-lecture-02 (extra) |
| 8.D.6 | §8.D | 264 | Mixed strategies and existence | advanced | yes | pratica-lecture-02 #23; lista-reais #12 (sol.) |
| 9.B.4 | §9.B | 302 | Backward induction and subgame perfection | advanced | yes | pratica-lecture-03 #19 |
| 9.B.5 | §9.B | 302 | Backward induction and subgame perfection | advanced | yes | pratica-lecture-03 #20 |
| 9.B.12 | Ch. 9, Appendix A (Example 9.AA.2, infinite horizon) | 303 | Strategic bargaining | advanced | yes | pratica-lecture-04 #22 |
| 9.B.13 (with 9.B.7) | Ch. 9, Appendix A (Example 9.AA.1: a cost $c$ per offer instead of discounting; many SPNE) | 302–303 | Strategic bargaining | advanced | yes (OCR reads "9.B.78"; sits between 9.B.12 and 9.B.14, and the Appendix A text cites "Exercises 9.B.7 and 9.B.13" for this game) | pratica-lecture-04 #23 |
| 12.AA.1 | App. A to Ch. 12 | 420 | Repeated games and the folk theorem | advanced | yes | pratica-lecture-05 #16 |
| 12.AA.2 | Ch. 12, Exercises | 435 | Repeated games and the folk theorem | advanced | yes | pratica-lecture-05 #17 |
| 13.B.1 (A) | §13.B Adverse selection | 473 | Adverse selection | advanced | yes | pratica-lecture-07 #19 |
| 13.B.2 | §13.B (competitive eq. is Pareto inefficient) | 473 | Adverse selection | advanced | yes | pratica-lecture-07 #20 |
| 13.B.3 | §13.B (positive selection) | 473 | Adverse selection | exam | yes | — |
| 13.B.4 | §13.B (no-trade with private signals) | 473 | Adverse selection | advanced | yes | — |
| 13.B.5 | §13.B (multiple equilibria; wage-offer SPNE; constrained optimum) | 473 | Adverse selection | advanced | yes | — |
| 13.B.6 (C) | §13.B (Wilson 1980, heterogeneous firms) | 474–475 | Adverse selection | advanced | yes | — |
| 13.B.7 | §13.B (Pareto-improving intervention) | 474–475 | Adverse selection | advanced | yes | — |
| 13.B.8 | §13.B (intervention via an observable good) | 474–475 | Adverse selection | advanced | yes | — |
| 13.B.9 | §13.B (positive selection, two types) | 474–475 | Adverse selection | advanced | yes | — |
| 13.B.10 | §13.B (Prop. 13.B.2 generalized) | 474–475 | Adverse selection | advanced | yes | — |
| 13.C.1 | §13.C (costless test: unraveling) | 474 | Signaling and refinements | advanced | yes | pratica-lecture-08 #22 |
| 13.C.2 (C) | §13.C (productive education) | 475 | Signaling and refinements | advanced | yes | pratica-lecture-08 #24 |
| 13.C.4 | §13.C (continuum of types, $c(e,\theta)=e^2/\theta$) | 475 | Signaling and refinements | advanced | yes | pratica-lecture-08 #25 |
| 13.C.5 | §13.C (advertising as a quality signal) | 475 | Signaling and refinements | advanced | yes | pratica-lecture-08 #23 |
| 13.C.6 | §13.C (loan market, equity contribution as a signal) | 474–476 | Signaling and refinements | advanced | yes | — |
| 13.D.1 | §13.D Screening (productive tasks) | 476 | Adverse selection | advanced | yes | — |
| 13.D.2 | §13.D (insurance market, high/low risk) | 476 | Adverse selection | exam | yes | — |
| 13.D.3 (C) | §13.D (observable output) | 476 | Adverse selection | advanced | yes | — |
| 13.AA.1 (C) | §13.AA (refinements, three types) | 476 | Signaling and refinements | advanced | yes | — |

## MWG — Mas-Colell, Whinston & Green (1995), Ch. 14 and 16

PDF page = (printed + 20) // 2 (see `Livros/book-registry.json`). Contract theory and welfare
rows of the superseded M&R plan; the Ch. 9 and 13 rows are in the game-theory MWG table above.
Moral hazard (Ch. 14.B) is out of the course's scope (`CLAUDE.md`).

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| 16.C.2 | 16.C First Welfare Theorem | 574–575 | Efficiency and economic organization; Coordination through the market | exam | yes | — |
| 16.C.3 | 16.C (FWT compatible with satiation) | 574–575 | Coordination through the market | advanced | yes | — |
| 16.C.4 | 16.C (preferences over others' consumption) | 574–575 | Efficiency and economic organization | exam | yes | — |
| 14.B.1 | 14.B Hidden actions (two effort levels) | 507 | Moral hazard | exam | yes | — |
| 14.B.2 | 14.B (FOC of the optimal compensation scheme) | 507 | Moral hazard; Managing moral hazard | exam | yes | — |
| 14.B.3–14.B.4 | 14.B | 507 | Moral hazard | — | no (OCR unreadable) | — |
| 14.B.5 | 14.B (hidden profit reduction → nondecreasing scheme) | 508–509 | Managing moral hazard | advanced | yes | — |
| 14.B.6 | 14.B (separate signals R and C) | 508–509 | Managing moral hazard | advanced | yes | — |
| 14.B.7 (C) | 14.B (two-period repetition) | 508–509 | Managing moral hazard | advanced | yes | — |
| 14.B.8 (C) | 14.B (profit + extra signal $y$) | 508–509 | Managing moral hazard | advanced | yes | — |
| 14.C.1 (C) | 14.C Hidden information (extension) | 508–509 | Bounded rationality, information and contracts | advanced | yes | — |
| 14.C.2 | 14.C (risk-neutral manager: no loss from hidden info) | 508–509 | Bounded rationality, information and contracts; Managing moral hazard | exam | yes | — |
| 14.C.3 (B) | 14.C (two states; full observability vs. not) | 508–509 | Bounded rationality, information and contracts | exam | yes | — |
| 14.C.4 (C) | 14.C (two states, risk-averse manager) | 508–509 | Managing moral hazard | advanced | yes | — |
| 14.C.5 | 14.C (unobservable state-dependent profits) | 508–509 | Bounded rationality, information and contracts | exam | yes | — |
| 14.C.6 (C) | 14.C (labour-market screening, from 13.D.1) | 508–509 | Adverse selection (screening) | advanced | yes | — |
| 14.C.7 | 14.C (Tirole: two consumer types) | 508–509 | Adverse selection (screening) | exam | yes | pratica-lecture-09 #9; lista-reais L9 #9 (sol.) |
| 14.C.8 | 14.C (Air Shangri-la, business vs. tourist) | 508–510 | Adverse selection (screening) | exam | yes | — |
| 23.B.2 | 23.B (bilateral trade, buyer misreports) | 918 | Mechanism design and screening | exam | yes | pratica-lecture-09 #6; lista-reais L9 #6 (sol.) |
| 23.B.3 | 23.B (second-price auction, truthful bidding weakly dominant) | 918 | Mechanism design and screening; Auctions | foundational | yes | pratica-lecture-09 #2; lista-reais L9 #2 (sol.) |
| 23.B.4 | 23.B (double auction, linear BNE, IC) | 918 | Mechanism design and screening | advanced | yes | pratica-lecture-09 #10; lista-reais L9 #10 (sol.) |

## Milgrom & Roberts (1992)

PDF page = printed + 17 (Ch. 1–2), + 16 (Ch. 3–6), + 15 (Ch. 7). Two sets per chapter:
*Food for Thought* (FFT, discursive: the exam's discursive style) and a mathematical set (Q, from
Ch. 2; headed "Mathematical Exercises" in Ch. 4 and 8, "Quantitative Problems" in Ch. 6). Numbers and pages read from the PDF text layer; the topic tag is a one-line
reading of the item, not its statement. No answers in the book. The Ch. 8 rows come from
`Listas/pratica-lecture-06.md` (pages checked against the rendered PDF on 2026-10-25) and carry
T-topic names; Q 8.6 (reputation as a belief about a type) and Q 8.7 on (moral hazard) are left
out there on purpose.

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| FFT 1.1–1.3 | Ch. 1 (centralised vs. local decisions; Salomon 1991 scandal) | 18 | Does organization matter? | foundational | yes | — |
| FFT 2.1–2.5 | Ch. 2 | 52 | Efficiency and economic organization; Bargaining | foundational | yes | — |
| Q 2.1–2.2 | Ch. 2 (shared beach: Coase/value maximization) | 53 | Bargaining | exam | yes | — |
| Q 2.3 | Ch. 2 (proof of the value maximization principle) | 53 | Bargaining; Efficiency and economic organization | advanced | yes | — |
| Q 2.4 | Ch. 2 (utility with no wealth effects) | 53 | Bargaining | advanced | yes | — |
| FFT 3.1–3.4 | Ch. 3 | 86–87 | Coordination through the market | foundational | yes | — |
| Q 3.1 | Ch. 3 transfer pricing (Figure 3.3) | 87 | Coordination through the market; Coordination through management (Sears) | exam | yes | — |
| Q 3.2–3.3 | Ch. 3 two-good economies | 87 | Coordination through the market | exam | yes | — |
| FFT 4.1–4.3 | Ch. 4 | 119 | Coordination through management | foundational | yes | — |
| Q 4.1–4.3 | Ch. 4 (prices vs. quantities; planning) | 120 | Coordination through management | exam | yes | — |
| FFT 5.1–5.3 | Ch. 5 | 163–164 | Bounded rationality, information and contracts; Adverse selection | foundational | yes | — |
| Q 5.2 | Ch. 5 Spence example in the text | 164 | Adverse selection (signaling) | exam | yes | — |
| Q 5.3–5.5 | Ch. 5 bargaining with private information; lemons | 164–165 | Bargaining; Adverse selection | exam | yes | — |
| Q 5.6 | Ch. 5 intermediate-good supply relation | 165 | Bounded rationality, information and contracts | exam | yes | — |
| FFT 6.1–6.2 | Ch. 6 S&L case | 197 | Moral hazard (S&L) | foundational | yes | — |
| FFT 6.3–6.7 | Ch. 6 | 197–198 | Moral hazard | foundational | yes | — |
| Q 6.1–6.5 | Ch. 6 (contracts between firms; forcing contracts; selling the firm to the agent) | 198–199 | Moral hazard; Managing moral hazard | exam | yes | — |
| FFT 7.1–7.6 | Ch. 7 | 243–244 | Managing moral hazard | foundational | yes | — |
| Q 7.1–7.3 | Ch. 7 risk sharing; relative performance evaluation | 244 | Managing moral hazard | exam | yes | — |
| Q 7.4–7.5 | Ch. 7 entrepreneur's investment and stock sale | 245 | Managing moral hazard | advanced | yes | — |
| FFT 8.1 | Ch. 8 (wage surveys) | 284 | Reputation and relational contracts | extra | yes | pratica-lecture-06 (extra) |
| FFT 8.3 | Ch. 8 (reputation as an asset: auditors) | 284 | Reputation and relational contracts | foundational | yes | pratica-lecture-06 #7 |
| FFT 8.4 | Ch. 8 (pay of public officials as an efficiency wage) | 284–285 | Reputation and relational contracts | foundational | yes | pratica-lecture-06 #8 |
| Q 8.1 | Ch. 8 (optimal monitoring and wage) | 285 | Reputation and relational contracts | advanced | yes | pratica-lecture-06 #25 |
| Q 8.2 | Ch. 8 (voluntary quits in the efficiency-wage model) | 285–286 | Reputation and relational contracts | extra | yes | pratica-lecture-06 (extra) |
| Q 8.3 | Ch. 8 (efficiency wage with wrongly fired honest workers) | 286 | Reputation and relational contracts | exam | yes | pratica-lecture-06 #17 |
| Q 8.4 | Ch. 8 (trust game repeated a known, finite number of times) | 286 | Reputation and relational contracts | foundational | yes | pratica-lecture-06 #6 |
| Q 8.5 | Ch. 8 (trust game with a probability of continuation) | 286 | Reputation and relational contracts | exam | yes | pratica-lecture-06 #16 |

## Cabral (2017, 2nd ed.)

Only exercises that serve a course topic are listed; the rest of Ch. 3–7, 9 and 13 is pricing,
costs and oligopoly. Cabral's sections: *Review and practice* (rp), *Challenging* (ch), *Applied*
(ap, open-ended data work); rows from the lists without a marker did not record the section.
Answers are not in the book. The Ch. 7 rows from `Listas/pratica-lecture-05.md` and the Ch. 9 rows
from `Listas/pratica-lecture-06.md` (pages checked against the rendered PDF on 2026-10-25) carry
T-topic names.

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified | Used in |
|---|---|---|---|---|---|---|
| 1.1 Competition and performance (rp) | Ch. 1 | 11 | Does organization matter?; Coordination through the market | foundational | yes | — |
| 3.8 Profit maximization (rp) | §3.3 | 62 | Moral hazard (owner–manager) | foundational | yes | — |
| 3.9 Car parts (rp) | §3.4 | 62 | Coordination through management (make or buy) | foundational | yes | — |
| 3.10 Jet engines (rp) | §3.4 | 62 | Coordination through management (boundaries) | exam | yes | — |
| 3.11 Smart car (rp) | §3.4 | 62 | Coordination through management; Bounded rationality, information and contracts (joint-venture strain) | exam | yes | — |
| 3.12 Franchise retailing (rp) | §3.4 | 62 | Managing moral hazard (franchised vs. company-owned) | exam | yes | — |
| 3.13 Body Shop (rp) | §3.4 | 63 | Managing moral hazard (franchised / owned / partnership stores) | exam | yes | — |
| 3.14 Intel (rp) | §3.5 | 63 | Does organization matter? (sustained advantage) | foundational | yes | — |
| 3.19 Competitive pressure (ch) | §3.3 | 64 | Moral hazard; Managing moral hazard (managerial effort × competition) | advanced | yes | — |
| 3.20 Productivity (ap) | §3.5 | 64 | Does organization matter? (TFP dispersion, data) | applied | yes | — |
| 4.4 Kidney transplants (rp) | §4.1 | 88 | Efficiency and economic organization (kidney-market context for NEPKE; supply-and-demand exercise) | foundational | yes | — |
| 5.1 Front yards (rp) | §5.1 | 117 | Efficiency and economic organization; Bargaining (externality, is the market inefficient?) | foundational | yes | — |
| 5.6 Common facility (ch) | §5.1 | 118 | Coordination through management (divisions sharing a resource) | advanced | yes | — |
| 6.10 SpokenWord | §6.3 | 151 | Mechanism design and screening (versioning) | foundational | yes | pratica-lecture-09 #3; lista-reais L9 #3 (sol.) |
| 6.11 SoS | §6.3 | 151–152 | Mechanism design and screening (versioning, exclusion) | exam | yes | pratica-lecture-09 #4; lista-reais L9 #4 (sol.) |
| 6.14 BlackInk | §6.3 | 153 | Mechanism design and screening (quality degradation) | exam | yes | pratica-lecture-09 #5; lista-reais L9 #5 (sol.) |
| 6.15 Multiple two-part tariffs (ch) | §6.3 (book says 6.2) | 153 | Adverse selection (screening by self-selection) | exam | yes | pratica-lecture-09 #8; lista-reais L9 #8 (sol.); part (d) false (errata) |
| 7.6 Hernan Cortez (rp) | §7.2 | 180 | Bargaining (commitment) | foundational | yes | — |
| 7.8 Finitely repeated game | Ch. 7 | 180 | Repeated games and the folk theorem; Multistage games (carrot and stick, one-stage deviation) | foundational | yes | pratica-lecture-05 #2 |
| 7.9 American Express's spinoff of Shearson (rp) | §7.4 | 180 | Adverse selection (sale under asymmetric information) | exam | yes | — |
| 7.10 Sale of business (rp) | §7.4 | 181 | Adverse selection (lemons with synergies) | exam | yes | — |
| 7.12 Ad games (ch) | Ch. 7 | 181 | Repeated games and the folk theorem | exam | yes | pratica-lecture-05 #10 |
| 7.13 Finitely repeated game | Ch. 7 | 182 | Repeated games and the folk theorem | foundational | yes | pratica-lecture-05 #3 |
| 7.14 Centipede (ch) | §7.2 | 182 | Bargaining (backward induction) | exam | yes | — |
| 7.15 | Ch. 7 (grim strategies on an advertising agreement) | 182 | Repeated games and the folk theorem; Collusion and price wars | extra | yes | pratica-lecture-05 (extra) |
| 9.1 Tacit collusion (rp) | Ch. 9 | 242 | Collusion and price wars | foundational | yes | pratica-lecture-06 #5 |
| 9.2 | Ch. 9 (largest Bertrand cartel at $\delta = .8$) | 242 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 9.5 | Ch. 9 (are price wars irrational?) | 242 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 9.15 Multimarket contact (rp) | Ch. 9 | 244 | Collusion and price wars | advanced | yes | pratica-lecture-06 #19 |
| 9.17 | Ch. 9 (minimum $\bar\delta$ and $n$; the book's "decreasing" contradicts $\bar\delta = 1 - 1/n$, see the list) | 245 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 9.18 | Ch. 9 (multimarket contact again) | 245 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 9.19 Secret price cuts (ch) | Ch. 9 | 245 | Collusion and price wars | advanced | yes | pratica-lecture-06 #22 |
| 9.20 | Ch. 9 (observed demand fluctuations) | 246 | Collusion and price wars | extra | yes | pratica-lecture-06 (extra) |
| 13.1 McDonald's (rp) | §13.1 | 344 | Coordination through management; Managing moral hazard (owned vs. franchised pricing) | exam | yes | — |
| 13.3 Vermont Castings (rp) | §13.2 | 344 | Coordination through management (dealer free-riding, vertical restraints) | exam | yes | — |
| 13.6 Cable TV (ch) | §13.1 | 345 | Coordination through management (vertical integration) | advanced | yes | — |
| 13.10 Asset specificity and vertical integration (ch) | §13.1 | 346 | Coordination through management; Bounded rationality, information and contracts (hold-up) | advanced | yes | — |

## Varian (2014), *Intermediate Microeconomics with Calculus*

End-of-chapter **Review Questions** (RQ); answers in the book's "Answers" appendix (p. A11 on).
Edition divergence: the syllabus cites the 8th edition of the non-calculus book, whose RQ numbering may differ.

| Exercise | Ch./Section | Page | Topic(s) | Level | Verified |
|---|---|---|---|---|---|
| 12 RQ 1 | Ch. 12 contingent consumption | 237 | Managing moral hazard (risk and insurance) | foundational | yes |
| 12 RQ 2–6 | Ch. 12 expected utility, risk aversion, self-insurance | 238 | Managing moral hazard (risk aversion) | foundational | yes |
| 30 RQ 5 | Ch. 30 Hold Up | 585 | Bounded rationality, information and contracts (hold-up: "low-ball the bid") | exam | yes |
| 32 RQ 1–2 | Ch. 32 Pareto efficiency | 627 | Efficiency and economic organization | foundational | yes |
| 32 RQ 3–5 | Ch. 32 contract curve, Walras' law | 628 | Efficiency and economic organization; Coordination through the market | foundational | yes |
| 33 RQ 1–3 | Ch. 33 production, competitive equilibrium | 650 | Coordination through the market | foundational | yes |
| 33 RQ 4–5 | Ch. 33 MRS vs. MRT | 651 | Coordination through the market | foundational | yes |
| 35 RQ 1–2 | Ch. 35 property rights (Coase) | 687 | Bargaining; Efficiency and economic organization | foundational | yes |
| 35 RQ 3–4 | Ch. 35 externalities, commons | 688 | Efficiency and economic organization | foundational | yes |
| 38 RQ 1–2 | §38.1 lemons | 761 | Adverse selection | exam | yes |
| 38 RQ 3–5 | §38.7 incentive scheme, renting the technology | 761 | Managing moral hazard | exam | yes |

## Giambiagi & Garcia (2010)

Edited volume of essays: no exercises. Use it for question context (see §3 of
`rules/00_estilo_avaliacao.md`), never as a source of exercise numbers.
