---
tags: [theory, concept]
date: 2026-12-05
---

# Nash equilibrium in finite games

A Nash equilibrium is a profile in which **every player's strategy is a best response to what the
others actually play**: rationality plus correct beliefs. It is the central solution concept of
the course: sharper than IESDS and rationalizability, it exists in many games where they say
"anything can happen", and every later concept (subgame perfection, Bayesian Nash, perfect Bayesian
equilibrium) refines it. In a finite game, pure equilibria are found by marking best responses in
the matrix. Reach for this note when a question asks for "the (pure-strategy) Nash equilibria",
"is this profile an equilibrium?", "which equilibrium would be played?", or compares Nash
equilibrium with dominance or IESDS.

**Prerequisites:** [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|C04 · best responses]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · correspondences]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · maximizing over a finite set]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · linear functions of a probability]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]].
**Lecture notes:** [[Notas/L02/L02-02-nash-equilibrium|L02 · Nash equilibrium]] · [[Notas/L02/L02-01-best-response-rationalizability|L02 · best responses and rationalizability]] · [[Notas/L02/L02-09-existence|L02 · existence]].
**Books:** Tadelis Ch. 5 §5.1 Nash Equilibrium in Pure Strategies (p. 80; Def. 5.1 and Prop. 5.1 pp. 80–81, 5.1.1 Pure-Strategy Nash Equilibrium in a Matrix p. 81, 5.1.2 Evaluating the Nash Equilibria Solution p. 83), §5.2.1 Two Kinds of Societies (p. 83); Gibbons §1.1.C Motivation and Definition of Nash Equilibrium (p. 8; Appendix 1.1.C pp. 12–14); MWG §8.D Nash Equilibrium (p. 246); Cabral §7.1 (pp. 164–167; focal points p. 167); Muñoz-Garcia & Toro-Gonzalez Ch. 2 (pp. 37–84).

## Definition as mutual best responses

### Statement

**Definition 5.1** (Tadelis p. 80; slides). The pure-strategy profile
$s^*=(s_1^*,\dots,s_n^*)\in S$ is a **Nash equilibrium** if, for every player $i\in I$,

$$u_i(s_i^*,s_{-i}^*)\ \ge\ u_i(s_i,s_{-i}^*)\qquad\text{for all } s_i\in S_i .$$

Equivalently $s_i^*\in BR_i(s_{-i}^*)$ for every $i$: the profile is a **fixed point** of the
best-response correspondences. In words: **no player gains from a unilateral deviation**.

- It is **strict** if every inequality is strict for $s_i\ne s_i^*$ (each player's equilibrium
  strategy is her unique best response).
- An equilibrium is a **profile of strategies**, never a profile of payoffs (Tadelis p. 61).
- Interpretations (slides, Lecture 2): self-fulfilling expectations; self-enforcing agreements; social
  norms or conventions. The two requirements (Tadelis p. 81): each player best-responds to her
  belief, and the beliefs are correct.

### Intuition

Suppose a theory predicted a profile in which some player was not best-responding. A player who
believes the prediction would deviate, so the prediction would refute itself. A Nash equilibrium is
a prediction that survives being announced: if everyone expects it, no one wants to do anything
else. It says nothing about **how** players come to expect it, which is why multiplicity is a
question about beliefs, not about payoffs.

### Derivation

**Checking a candidate profile, step by step.**

1. Fix the candidate $s^*$.
2. For player 1, hold $s_{-1}^*$ fixed and compute $u_1(s_1,s_{-1}^*)$ for every $s_1\in S_1$.
3. Check that $s_1^*$ attains the maximum of these numbers
   ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite max]]).
4. Repeat for every player. If any player has a strictly better alternative, $s^*$ is **not** an
   equilibrium (one counterexample suffices); if none does, it is.

**How many inequalities.** Player $i$ has $|S_i|-1$ deviations, so a candidate needs
$\sum_i(|S_i|-1)$ comparisons. Compare with dominance (C02), which needs $|S_{-i}|$ comparisons per
pair of strategies: Nash only looks at **one** column (the equilibrium one), which is why it exists
in many more games.

**Only unilateral deviations count.** The definition holds the others at $s_{-i}^*$. A joint
deviation by several players (both cooperating in a prisoner's dilemma) is not a violation; that is
how a Nash equilibrium can be Pareto dominated.

**Continuous strategies.** The same definition, with the maximization done by calculus: each
$s_i^*$ maximizes $u_i(\cdot,s_{-i}^*)$, which for smooth concave payoffs means each player's
first-order condition holds at $s^*$
([[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|C06 · solving for the equilibrium]]).

### Generic illustration

**The lunch game** of [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01]]:
three coworkers pick spot $A$ or $B$; $u_i=m_i+\mathbb 1[s_i=f_i]$ ($m_i$ = number of others at
the same spot; favourites $f_1=f_2=A$, $f_3=B$). Each player has one deviation, so each candidate
needs $3\times1=3$ checks.

*Candidate $(A,A,A)$.*

- Player 1: stay, $m_1=2$, favourite, $u_1=3$; deviate to $B$, alone, not favourite, $u_1=0$.
  $3\ge0$ ✓.
- Player 2: identical, $3\ge0$ ✓.
- Player 3: stay, $m_3=2$, not favourite, $u_3=2$; deviate to $B$, alone but favourite, $u_3=1$.
  $2\ge1$ ✓.

All three checks pass: $(A,A,A)$ is a Nash equilibrium (strict, since every inequality is strict).

*Candidate $(B,B,B)$.* Player 1: stay gives $2+0=2$; deviate to $A$ gives $0+1=1$ ✓. Player 2: same
✓. Player 3: stay gives $2+1=3$; deviate gives $0$ ✓. Also a Nash equilibrium.

*Candidate $(A,A,B)$* (everyone at her favourite). Player 3: stay gives $0+1=1$; deviate to $A$
gives $2+0=2>1$. One profitable deviation: **not** an equilibrium, although each player is at her
favourite spot.

### Recognize it when

- "Find the (pure-strategy) Nash equilibria", "is $(x,y)$ an equilibrium?", "show that no player wants
  to deviate".
- "Self-enforcing", "stable agreement", "convention", "no one has an incentive to change".
- A question about a profile, not about a single player's choice.

### Common mistakes

- Reporting equilibrium payoffs as "the equilibrium".
- Checking only one player, or checking deviations against the wrong opponent strategy (the
  deviation must hold the others at their **equilibrium** strategies).
- Rejecting a profile because a **joint** deviation would help everyone.
- Requiring a strict improvement for the candidate ("$>$") instead of "$\ge$": ties do not break an
  equilibrium.

## Finding pure equilibria in a matrix

### Statement

**The underline method** (Tadelis §5.1.1, pp. 81–82). In a two-player matrix:

1. For each **column**, mark player 1's largest payoff(s) in that column: these cells are player
   1's best responses to that column.
2. For each **row**, mark player 2's largest payoff(s) in that row.
3. The pure-strategy Nash equilibria are exactly the cells marked **twice**.

With three players (player 3 chooses the matrix): player 1 compares cells **down a column within a
matrix**, player 2 **along a row within a matrix**, player 3 compares **the same cell across
matrices**; the equilibria are the cells marked three times.

A finite game may have **no** pure equilibrium (no cell marked twice); it always has one in mixed
strategies ([[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10 · existence]]).

### Intuition

Marking a column's maximum answers "what would player 1 do if she knew player 2's choice?". A cell
marked for both players is one where each is doing the best she can given the other's actual
choice: the definition of Nash equilibrium, read off the table.

### Derivation

**Why the doubly-marked cells are exactly the equilibria.**

1. Cell $(r,c)$ carries player 1's mark iff $u_1(r,c)=\max_{r'}u_1(r',c)$, i.e. iff
   $r\in BR_1(c)$.
2. It carries player 2's mark iff $u_2(r,c)=\max_{c'}u_2(r,c')$, i.e. iff $c\in BR_2(r)$.
3. Both marks iff $r\in BR_1(c)$ and $c\in BR_2(r)$, which is Definition 5.1 for two players.

The same reasoning, one direction per player, gives the three-player rule.

**Ties.** If two cells tie for the maximum in a column, mark both; each may belong to an equilibrium.

**Cost.** Player 1's marks need $k$ column maxima of $m$ entries each, player 2's need $m$ row maxima
of $k$ entries each: every cell is read twice, once per player.

### Generic illustration

**A 3×3 game.**

| 1 \ 2 | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 3, 2 | 0, 1 | 1, 0 |
| $M$ | 1, 0 | 2, 3 | 0, 1 |
| $B$ | 0, 1 | 1, 0 | 4, 2 |

- *Player 1, column by column.* $L$: $\max\{3,1,0\}=3$ at $T$. $C$: $\max\{0,2,1\}=2$ at $M$.
  $R$: $\max\{1,0,4\}=4$ at $B$. Marks at $(T,L)$, $(M,C)$, $(B,R)$.
- *Player 2, row by row.* $T$: $\max\{2,1,0\}=2$ at $L$. $M$: $\max\{0,3,1\}=3$ at $C$. $B$:
  $\max\{1,0,2\}=2$ at $R$. Marks at $(T,L)$, $(M,C)$, $(B,R)$.
- *Doubly marked:* $(T,L)$, $(M,C)$, $(B,R)$: three pure Nash equilibria, with payoffs $(3,2)$,
  $(2,3)$, $(4,2)$.

No strategy here is strictly dominated (each is a best response to something), so IESDS removes
nothing; Nash equilibrium selects three of the nine cells.

**A three-player game: the lunch game as matrices.** Player 3 picks the matrix; entries
$(u_1,u_2,u_3)$ computed from $u_i=m_i+\mathbb 1[s_i=f_i]$.

*Player 3 at $A$:*

| 1 \ 2 | $A$ | $B$ |
|---|---|---|
| $A$ | 3, 3, 2 | 2, 0, 1 |
| $B$ | 0, 2, 1 | 1, 1, 0 |

*Player 3 at $B$:*

| 1 \ 2 | $A$ | $B$ |
|---|---|---|
| $A$ | 2, 2, 1 | 1, 1, 2 |
| $B$ | 1, 1, 2 | 2, 2, 3 |

- Player 1 (down each column, within a matrix): matrix $A$: column $A$ $3>0$ → row $A$; column $B$
  $2>1$ → row $A$. Matrix $B$: column $A$ $2>1$ → row $A$; column $B$ $2>1$ → row $B$.
- Player 2 (along each row, within a matrix): matrix $A$: row $A$ $3>0$ → column $A$; row $B$ $2>1$
  → column $A$. Matrix $B$: row $A$ $2>1$ → column $A$; row $B$ $2>1$ → column $B$.
- Player 3 (same cell across matrices): cell $(A,A)$: $2$ vs $1$ → $A$; $(A,B)$: $1$ vs $2$ → $B$;
  $(B,A)$: $1$ vs $2$ → $B$; $(B,B)$: $0$ vs $3$ → $B$.
- Marked three times: $(A,A,A)$ and $(B,B,B)$, as found by the deviation checks of the previous
  section.

**A game with no pure equilibrium.**

| 1 \ 2 | $L$ | $R$ |
|---|---|---|
| $U$ | 3, 0 | 0, 2 |
| $D$ | 1, 3 | 2, 1 |

Player 1: column $L$ → $U$ ($3>1$); column $R$ → $D$ ($2>0$). Player 2: row $U$ → $R$ ($2>0$); row
$D$ → $L$ ($3>1$). Marks: player 1 at $(U,L)$, $(D,R)$; player 2 at $(U,R)$, $(D,L)$. No cell is marked
twice. Following best responses cycles: $(U,L)\to(U,R)\to(D,R)\to(D,L)\to(U,L)$. The equilibrium is
in mixed strategies ([[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10 · solving 2×2 games]]).

### Recognize it when

- A payoff matrix and "find all pure-strategy Nash equilibria".
- Three players with two strategies each, presented as two matrices.
- "Does this game have a pure-strategy equilibrium?"

### Common mistakes

- Marking player 1's maximum along a **row** (that compares her payoff across player 2's choices,
  which she does not control).
- Stopping at the first doubly-marked cell: list **all** of them.
- For three players, letting player 3 compare cells within one matrix.
- Concluding "no equilibrium" when there is no pure one: the mixed one always exists in finite
  games.

## Multiplicity coordination and Pareto ranking

### Statement

Many games have several Nash equilibria. Three common shapes:

- **Pure coordination:** players want to match, and are indifferent about where (which side of the
  road). Equilibria are not ranked by anyone.
- **Coordination with conflict** (battle-of-the-sexes type): players want to match but disagree
  about where. Equilibria are Pareto **unranked**: each player prefers a different one.
- **Pareto-ranked coordination** (stag hunt, Tadelis §5.2.1, pp. 83–84): one equilibrium gives
  every player more than another, yet the worse one is still an equilibrium, often because its
  strategy is **safe** (it pays the same whatever the other does).

Equilibrium $s^*$ **Pareto dominates** equilibrium $s^{**}$ if every player weakly prefers $s^*$ and
one strictly (Def. 3.5, [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02]]).
Selection among equilibria comes from outside the payoff matrix: history, conventions, communication,
**focal points** (Cabral p. 167), or the strength of beliefs needed to sustain each.

### Intuition

Nash equilibrium is a consistency condition: it tells us which forecasts would confirm themselves,
not which forecast people will hold. When several are consistent, the theory narrows the prediction
to that set. A Pareto-better equilibrium is not automatically chosen, because playing its strategy
is a bet that the others will too; if the bet goes wrong the loss can be large, while the safe
strategy cannot be hurt.

### Derivation

**Ranking equilibria.** List the equilibria and their payoff vectors; for each pair, compare
player by player: dominance requires "$\ge$ for all players and $>$ for one".

**How much confidence the better equilibrium requires.** In a symmetric stag hunt with payoffs

| 1 \ 2 | $S$ | $H$ |
|---|---|---|
| $S$ | $a,\ a$ | $0,\ b$ |
| $H$ | $b,\ 0$ | $b,\ b$ |

with $a>b>0$, let $q$ be player 1's probability that player 2 plays $S$.

1. Expected payoff of $S$: $q\cdot a+(1-q)\cdot0=aq$.
2. Expected payoff of $H$: $q\cdot b+(1-q)\cdot b=b$ (safe: it does not depend on $q$).
3. $S$ is a best response iff $aq\ge b$; divide by $a>0$: $q\ge\dfrac ba$
   ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]).

The closer the safe payoff $b$ is to the cooperative payoff $a$, the more confident player 1 must
be that the other plays $S$ before $S$ is worth it. Both $(S,S)$ and $(H,H)$ are equilibria for any
$a>b>0$ ($a>b$ makes $S$ the best response to $S$; $b>0$ makes $H$ the best response to $H$).

### Generic illustration

**A stag hunt** with $a=9$, $b=7$:

| 1 \ 2 | $S$ | $H$ |
|---|---|---|
| $S$ | 9, 9 | 0, 7 |
| $H$ | 7, 0 | 7, 7 |

- Best responses: to $S$, $S$ ($9>7$); to $H$, $H$ ($7>0$). Equilibria $(S,S)$ and $(H,H)$.
- Pareto: $(9,9)$ vs $(7,7)$: both players strictly better at $(S,S)$, so $(S,S)$ Pareto dominates
  $(H,H)$.
- Confidence needed: $S$ is a best response iff $q\ge\tfrac79\approx0.78$. A player who thinks the
  other is only 70% likely to go for the stag hunts hare, and the Pareto-worse equilibrium is self-
  confirming.

**The 3×3 game of the previous section** has equilibria $(T,L)$ with $(3,2)$, $(M,C)$ with
$(2,3)$, $(B,R)$ with $(4,2)$. Pairwise: $(B,R)$ vs $(T,L)$: $4>3$ and $2=2$, so $(B,R)$ Pareto
dominates $(T,L)$. $(B,R)$ vs $(M,C)$: player 1 prefers $(B,R)$, player 2 prefers $(M,C)$: unranked.
$(M,C)$ vs $(T,L)$: unranked for the same reason. The Pareto-undominated equilibria are $(B,R)$ and
$(M,C)$.

**The lunch game**: $(A,A,A)$ gives $(3,3,2)$ and $(B,B,B)$ gives $(2,2,3)$: coordination with
conflict, unranked. A focal point (the spot they went to last week) could select one.

### Recognize it when

- "Which equilibrium is more plausible / would be played?", "are the equilibria Pareto ranked?".
- Coordination stories: standards, technologies, meeting places, conventions, bank runs, "big push".
- A strategy that pays the same whatever the other does (a safe option) next to a risky one that
  pays more if matched.

### Common mistakes

- Claiming the Pareto-dominant equilibrium is "the" Nash equilibrium: both are.
- Ranking equilibria by the **sum** of payoffs and calling it Pareto ranking.
- Treating multiplicity as a failure of the concept rather than a statement that beliefs, not
  payoffs, select.
- Forgetting the mixed equilibrium that coordination games with two pure equilibria also have
  ([[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10]]).

## Relation to dominance and IESDS

### Statement

Notation: $S^\infty$ is the set of profiles that survive IESDS
([[Listas/theory/concepts/C03-iesds#The procedure|C03]]).

- **Proposition 1** (slides, Lecture 2; Gibbons Appendix 1.1.C, Prop. B): every Nash equilibrium
  survives IESDS.
- **Proposition 2** (slides; Gibbons Prop. A): in a finite game, if IESDS leaves a single profile,
  that profile is a Nash equilibrium.
- **Proposition 5.1** (Tadelis pp. 80–81): if $s^*$ is a strict dominant-strategy equilibrium, or
  the unique IESDS survivor, or the unique rationalizable profile, then $s^*$ is the **unique** Nash
  equilibrium.
- **A Nash equilibrium may use weakly dominated strategies** (slides, Lecture 2: such equilibria are
  often considered less plausible). Propositions 1–2 concern **strict** dominance only.

| If the profile is … | then it is … | the converse |
|---|---|---|
| a strict dominant-strategy equilibrium | the unique IESDS survivor and the unique NE | fails: many games have a unique NE and no dominant strategy |
| a Nash equilibrium | an IESDS survivor and rationalizable | fails: in a coordination game a mismatched profile survives both and is not a NE |

### Intuition

IESDS and rationalizability ask what rational players who reason about each other **could** do;
Nash equilibrium adds that their forecasts are **right**. Adding a requirement can only shrink the
prediction, so every equilibrium sits inside the IESDS survivors. When IESDS already pins down a
single profile, there is nothing left to shrink, and that profile must be the equilibrium.

### Derivation

**The idea behind Proposition 1.** An equilibrium strategy $s_i^*$ is a best response to $s_{-i}^*$,
and a strategy that is a best response to some surviving profile is never strictly dominated
against the survivors (Prop. 4.3,
[[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]).
The formal proofs of Propositions 1 and 2 are on slides 16–17 (written out in
[[Notas/L02/L02-02-nash-equilibrium|L02 · Nash equilibrium]] §2c); Proposition 2 is MWG Exercise
8.D.2 and assembling Proposition 5.1 is Tadelis Exercise 5.1, both list items, so the proofs are not
repeated here.

**Why weak dominance does not interact the same way.** A weakly dominated strategy can be a best
response, namely to a profile where it ties with its dominator. If that profile is itself a best
response to it, the pair is an equilibrium. Removing weakly dominated strategies can therefore
remove equilibria ([[Listas/theory/concepts/C03-iesds#Order independence and weak elimination|C03 · weak elimination]]).

### Generic illustration

**A survivor of IESDS that is not an equilibrium.** In the stag hunt of the previous section,
nothing is strictly dominated ($S$ is better against $S$, $H$ against $H$), so all four profiles
survive IESDS and are rationalizable. Only $(S,S)$ and $(H,H)$ are equilibria: at $(S,H)$, player 1
would switch to $H$ ($7>0$).

**An equilibrium in a weakly dominated strategy.**

| 1 \ 2 | $L$ | $R$ |
|---|---|---|
| $U$ | 1, 1 | 0, 0 |
| $D$ | 0, 0 | 0, 2 |

- Player 1: $U$ vs $D$: $1>0$ at $L$, $0=0$ at $R$: $U$ weakly dominates $D$.
- Player 2: against $U$, $L$ ($1>0$); against $D$, $R$ ($2>0$): no dominance for player 2.
- Underline method: player 1 marks $(U,L)$ (column $L$: $1>0$) and both $(U,R)$, $(D,R)$ (column $R$:
  tie $0=0$); player 2 marks $(U,L)$ and $(D,R)$. Doubly marked: $(U,L)$ and $(D,R)$.
- $(D,R)$ is a Nash equilibrium in which player 1 uses a weakly dominated strategy: given $R$, $D$
  costs her nothing. Removing $D$ as weakly dominated would delete this equilibrium.

**The Lecture-1 matrix revisited.** In the game of
[[Listas/theory/concepts/C03-iesds#The procedure|C03 · the procedure]], IESDS leaves only $(M,C)$.
Check that it is an equilibrium: column $C$: $\max\{1,3,0\}=3$ at $M$ ✓; row $M$:
$\max\{0,3,2\}=3$ at $C$ ✓. As Proposition 2 asserts.

### Recognize it when

- "Show that every Nash equilibrium survives IESDS", "is the IESDS outcome an equilibrium?",
  "compare the predictions of dominance, IESDS and Nash".
- A game solved by IESDS and then asked for its equilibria (use IESDS first to shrink the matrix:
  no equilibrium is lost).
- An equilibrium that involves a strategy which is never better and sometimes worse.

### Common mistakes

- Using weak elimination to shrink a matrix before looking for equilibria (equilibria can be lost).
- Claiming that a profile surviving IESDS must be an equilibrium when several profiles survive.
- Reading Proposition 5.1 backwards: it runs from "unique survivor" to "unique equilibrium", and
  says nothing about what IESDS does when the equilibrium happens to be unique.
- Treating "uses a weakly dominated strategy" as proof that a profile is not an equilibrium.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Definition as mutual best responses

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.1 What a Nash equilibrium adds to rationality|C2.1 What a Nash equilibrium adds to rationality]] · [[Listas/theory/maps/conceptual-lectures-01-09#C2.3 Prices above cost in a pricing experiment|C2.3 Prices above cost in a pricing experiment]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#3. Tadelis 5.5|3. Tadelis 5.5]] · [[Listas/theory/maps/pratica-lecture-02#4. Gibbons 1.3|4. Gibbons 1.3]] · [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#15. Gibbons 1.7|15. Gibbons 1.7]] · [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]] · [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#8. Tadelis 13.2|8. Tadelis 13.2]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Finding pure equilibria in a matrix

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Multiplicity coordination and Pareto ranking

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.2 Does a message help Alex and Chris meet?|C2.2 Does a message help Alex and Chris meet?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C2.4 Three student claims, three missing pieces|C2.4 Three student claims, three missing pieces]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#4. Gibbons 1.3|4. Gibbons 1.3]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Relation to dominance and IESDS

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.1 What a Nash equilibrium adds to rationality|C2.1 What a Nash equilibrium adds to rationality]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]]
<!-- used-in:end -->
