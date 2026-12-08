---
tags: [theory, map]
date: 2026-12-05
---

# Theory map · exercises printed only in the real-exercise lists

Exercises of `lista-reais-lectures-01-04.pdf` (and later real lists) that no practice list prints,
so no practice map holds them. The generated real-list maps reuse these blocks by slug. Index:
[[Listas/theory/00-index|theory index]].

## Muñoz-Garcia Ch. 6 Ex. 8
<!-- ex: munoz-garcia-6-8 -->
- **Statement:** `Listas/lista-reais-lectures-01-04.pdf` item 24 ("Infinite-Horizon Bargaining Game Between Three Players") · **Solution:** `Listas/lista-reais-lectures-01-04-solutions/item24.tex`
- **Theory used:** [[Listas/theory/concepts/C15-bargaining#Infinite alternating offers|infinite alternating offers]] · [[Listas/theory/concepts/C15-bargaining#Multilateral bargaining|multilateral bargaining]] · [[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|subgame-perfect equilibrium]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|one-stage deviation principle]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|discounting one period]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric linear systems]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequalities]] · [[Listas/theory/math/M08-algebra-tools#Limits|limits]]
- **How the theory enters (method, no answers):**
  - (responders) A responder compares the offer with the discounted value of the game restarting one period later with the next proposer; that comparison is the acceptance rule of the Rubinstein argument, now with one continuation value per player (C15 · Infinite alternating offers; M05 · one-period discounting).
  - (proposers) The proposer offers each responder exactly that continuation value and checks, by an inequality using that all shares add to at most one and $\delta<1$, that immediate agreement beats delay (M04 · inequalities).
  - (stationarity) Stationary strategies turn the problem into a linear system in the continuation values, one equation per player and proposer; rotation symmetry reduces it to three unknowns tied by "responder's share = $\delta$ × the same player's share as next proposer" plus shares summing to one (M03 · symmetric systems).
  - (uniqueness) The linear system has a unique solution, which delivers uniqueness of the stationary outcome; with simultaneous unanimity votes, uniqueness also needs responders to vote as if pivotal, since "everyone rejects" survives when a single vote changes nothing (C02 · weak dominance).
  - (comparative statics) The shares' dependence on $\delta$ and the limit as $\delta\to1$ come from differentiating or taking limits of the solved shares (M08 · limits).
- **Trap:** a responder's outside value is what they get as a responder or proposer next period, discounted once; comparing with the share "two periods ahead" mixes up whose turn comes next.
