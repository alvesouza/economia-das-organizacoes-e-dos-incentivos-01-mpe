---
tags: [theory, concept]
date: 2026-12-05
---

# Strict and weak dominance

Dominance compares two of a player's strategies **against every possible choice of the others**.
If one strategy always pays more, a rational player never uses the other, whatever she believes;
if one strategy beats all the others in this way, it is what she plays. This is the weakest
assumption that still predicts something (rationality only), so it is the first tool to try on any
game. Reach for it when a question asks "is there a dominant strategy?", "which strategies are
dominated?", "is the outcome efficient?", or describes a situation where each player's best choice
looks the same no matter what the others do.

**Prerequisites:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · the normal form]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules for inequalities]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]].
**Lecture notes:** [[Notas/L01/L01-04-dominance|L01 · dominance and dominant-strategy equilibrium]] · [[Notas/L01/L01-05-pareto-social-dilemmas|L01 · Pareto and social dilemmas]] · [[Notas/L01/L01-03-solution-concepts|L01 · solution concepts (invariance)]].
**Books:** Tadelis §4.1 Dominance in Pure Strategies (p. 59; Def. 4.1 and Claim 4.1 p. 60, Defs. 4.2–4.3 and Prop. 4.1 p. 61, §4.1.3 evaluation pp. 62–63, weak-dominance remark p. 63), §3.3.3 Evaluating Outcomes (p. 56; Def. 3.5 p. 57); Gibbons §1.1.B (p. 4); MWG §8.B (p. 236; Defs. 8.B.1–8.B.3); Cabral §7.1 (pp. 161–163); Muñoz-Garcia & Toro-Gonzalez Ch. 1 (Ex. 5 Prisoners' Dilemma, p. 8).

## Strict dominance

### Statement

Let $s_i,s_i'\in S_i$ be two strategies of player $i$.

- $s_i'$ **strictly dominates** $s_i$ (Tadelis Def. 4.1, p. 60; written $s_i'\succ_i s_i$) if
  $$u_i(s_i',s_{-i})>u_i(s_i,s_{-i})\qquad\text{for all } s_{-i}\in S_{-i}.$$
  Then $s_i$ is **strictly dominated**.
- $s_i^*$ is **strictly dominant** (Def. 4.2, p. 61) if it strictly dominates **every** other
  $s_i\in S_i$.
- **Claim 4.1** (p. 60): a rational player never plays a strictly dominated strategy.

The quantifiers are the definition: **one fixed** alternative $s_i'$ beats $s_i$ against **all**
$s_{-i}$. "For each $s_{-i}$ some alternative beats $s_i$" is a different, weaker statement (it
leads to "never a best response", [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]).

### Intuition

If $s_i'$ is better than $s_i$ in every possible state of the world, no forecast of the others can
make $s_i$ the right choice. Rationality alone removes $s_i$; nothing about the others' rationality
or beliefs is needed. A strictly dominant strategy is the extreme case: the player's decision does
not depend on what the others do at all.

### Derivation

**Claim 4.1.**

1. Suppose $s_i'$ strictly dominates $s_i$, and player $i$ holds any belief about the others: a
   probability $\mu(s_{-i})$ on each $s_{-i}$, with $\mu\ge0$ and $\sum\mu=1$.
2. Her expected payoff from $s_i'$ minus that from $s_i$ is
   $\sum_{s_{-i}}\mu(s_{-i})\,[u_i(s_i',s_{-i})-u_i(s_i,s_{-i})]$
   ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · linearity of expectation]]).
3. Every bracket is $>0$ by dominance, every weight is $\ge0$ and at least one is $>0$, so the sum is
   $>0$.
4. Hence $s_i'$ does strictly better than $s_i$ under every belief; a payoff maximizer never picks
   $s_i$. $\blacksquare$

**Counting the inequalities.** To show $s_i'$ strictly dominates $s_i$: $|S_{-i}|$ strict
inequalities, one per profile of the others. To show $s_i^*$ is strictly dominant:
$(|S_i|-1)\cdot|S_{-i}|$ of them. To show $s_i$ is **not** dominated by $s_i'$: one single $s_{-i}$
where $u_i(s_i',s_{-i})\le u_i(s_i,s_{-i})$ suffices.

**Invariance (Tadelis p. 62).** Let $g>0$ be the smallest margin,
$g=\min_{s_{-i}}[u_i(s_i',s_{-i})-u_i(s_i,s_{-i})]$, and let every payoff move by at most
$\varepsilon$: $|\tilde u_i(s)-u_i(s)|\le\varepsilon$ for all $s$. Then for every $s_{-i}$:

$$\tilde u_i(s_i',s_{-i})-\tilde u_i(s_i,s_{-i})\ \ge\ \bigl[u_i(s_i',s_{-i})-\varepsilon\bigr]-\bigl[u_i(s_i,s_{-i})+\varepsilon\bigr]$$

(the first payoff fell by at most $\varepsilon$, the second rose by at most $\varepsilon$), so

$$\tilde u_i(s_i',s_{-i})-\tilde u_i(s_i,s_{-i})\ \ge\ g-2\varepsilon\ >\ 0\quad\text{whenever}\quad\varepsilon<\tfrac g2 .$$

Strict dominance survives every small enough perturbation; this is what "invariance" means.

**Dominance in a continuous game: a separable payoff.** Suppose
$u_i(x_i,x_{-i})=h(x_i)+k(x_{-i})$: own choice and others' choices enter in separate terms. Then for
any $x,z$ and any $x_{-i}$,

$$u_i(x,x_{-i})-u_i(z,x_{-i})=h(x)+k(x_{-i})-h(z)-k(x_{-i})=h(x)-h(z),$$

which does **not** depend on $x_{-i}$. So the maximizer of $h$, if unique, strictly dominates every
other choice. Finding it is a one-variable maximization
([[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]).

### Generic illustration

**A 3×3 check (player 1's payoffs only).**

| | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 5 | 2 | 4 |
| $M$ | 3 | 1 | 3 |
| $B$ | 6 | 0 | 3 |

| Pair | $L$ | $C$ | $R$ | Verdict |
|---|---|---|---|---|
| $T$ vs $M$ | $5>3$ | $2>1$ | $4>3$ | $T$ strictly dominates $M$ |
| $T$ vs $B$ | $5<6$ | $2>0$ | $4>3$ | no dominance (fails at $L$) |
| $B$ vs $M$ | $6>3$ | $0<1$ | $3=3$ | no dominance (fails at $C$) |

$M$ is strictly dominated (by $T$); nothing is strictly dominant ($T$ loses to $B$ at $L$; $B$ loses
to $T$ at $C$). The smallest margin of $T$ over $M$ is $g=\min\{2,1,1\}=1$, so any perturbation with
$\varepsilon<\tfrac12$ keeps $M$ dominated.

**A continuous one.** Two players choose $x_i\ge0$ with

$$u_i(x_i,x_j)=6x_i-x_i^2-x_j .$$

Here $h(x_i)=6x_i-x_i^2$ and $k(x_j)=-x_j$: separable. Maximize $h$:

1. Differentiate term by term (power rule: $\frac{d}{dx}x^n=nx^{n-1}$;
   [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]):
   $h'(x)=6\cdot1-2x=6-2x$.
2. FOC: $6-2x=0$; add $2x$ to both sides: $6=2x$; divide by 2: $x=3$.
3. SOC: $h''(x)=-2<0$, so $h$ is strictly concave and $x=3$ is its unique maximum
   ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).

The same conclusion without calculus, by completing the square:
$h(x)=-(x^2-6x)=-(x^2-6x+9)+9=9-(x-3)^2$. So

$$u_i(3,x_j)-u_i(z,x_j)=h(3)-h(z)=9-\bigl[9-(z-3)^2\bigr]=(z-3)^2>0\quad\text{for every } z\ne3,$$

whatever $x_j$ is: $x_i=3$ is strictly dominant.

### Recognize it when

- "Does any player have a dominant strategy?", "is any strategy dominated?", "what would a rational
  player never do?".
- The payoff splits into a part that depends on own choice only and a part that depends on others
  only.
- A difference $u_i(x,\cdot)-u_i(z,\cdot)$ turns out not to depend on the others' choices.

### Common mistakes

- Reversing the quantifiers: showing that against each column *some* row beats $s_i$, and calling
  $s_i$ dominated.
- Comparing a row with a row of **player 2's** payoffs, or reading along the wrong direction.
- Concluding "dominant" from a first-order condition when the payoff is **not** separable: an FOC
  that involves $x_j$ gives a best response, not a dominant strategy.
- Forgetting one column: dominance needs all $|S_{-i}|$ inequalities.

## Weak dominance

### Statement

$s_i'$ **weakly dominates** $s_i$ (slides; MWG Def. 8.B.3, p. 238) if

$$u_i(s_i',s_{-i})\ge u_i(s_i,s_{-i})\ \ \text{for all } s_{-i}\in S_{-i},\quad\text{with}\quad u_i(s_i',s_{-i})>u_i(s_i,s_{-i})\ \ \text{for at least one } s_{-i}.$$

$s_i^*$ is **weakly dominant** if it weakly dominates every other strategy of player $i$.

**A definitional variant.** Tadelis's remark (p. 63) uses "$\ge$ for all $s_{-i}$" with **no**
strictness requirement; under that variant a weakly dominant strategy "need not be unique". State
which definition you use.

### Intuition

Weak dominance says "never worse, sometimes better". It is a good reason to prefer $s_i'$ if the
player puts some probability on every situation, but a player who is **sure** the others play an
$s_{-i}$ where the two strategies tie loses nothing by using $s_i$. So rationality alone does not
remove weakly dominated strategies, and a tie is fragile: an arbitrarily small change in one payoff
can break it.

### Derivation

**At most one weakly dominant strategy (slides' definition).**

1. Suppose $a$ and $b$, with $a\ne b$, were both weakly dominant for player $i$.
2. $a$ weakly dominates $b$: $u_i(a,s_{-i})\ge u_i(b,s_{-i})$ for all $s_{-i}$.
3. $b$ weakly dominates $a$: $u_i(b,s_{-i})\ge u_i(a,s_{-i})$ for all $s_{-i}$.
4. Two opposite weak inequalities give equality: $u_i(a,s_{-i})=u_i(b,s_{-i})$ for all $s_{-i}$.
5. Then $a$ is strictly better than $b$ **nowhere**, contradicting the "at least one" clause of
   step 2. So $a=b$. $\blacksquare$

**Not robust.** Suppose $s_i'$ weakly dominates $s_i$ with a tie at $\hat s_{-i}$:
$u_i(s_i',\hat s_{-i})=u_i(s_i,\hat s_{-i})$. Raise $u_i(s_i,\hat s_{-i})$ by any $\delta>0$. Now
$u_i(s_i,\hat s_{-i})>u_i(s_i',\hat s_{-i})$, so the "$\ge$ for all" clause fails and $s_i'$ no
longer weakly dominates $s_i$, **however small** $\delta$ is. Compare with the $\varepsilon<g/2$
margin of strict dominance: here $g=0$.

**Not implied by rationality.** If player $i$ is certain the others play $\hat s_{-i}$ (the tie),
both strategies maximize her expected payoff, so a rational player may pick the weakly dominated
one (MWG p. 238).

**Strict implies weak.** If $u_i(s_i',\cdot)>u_i(s_i,\cdot)$ everywhere, then $\ge$ holds everywhere
and $>$ holds somewhere (indeed everywhere). The converse fails.

### Generic illustration

Change one entry of the previous 3×3 table: $u_1(M,R)=4$ instead of 3.

| | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 5 | 2 | 4 |
| $M$ | 3 | 1 | 4 |
| $B$ | 6 | 0 | 3 |

$T$ vs $M$: $5>3$, $2>1$, $4=4$. So $T$ **weakly** but not strictly dominates $M$ (tie at $R$). If
player 1 is certain that player 2 plays $R$, $T$ and $M$ both give 4 and both are optimal; $M$ is
not irrational. Raise $u_1(M,R)$ to $4.001$: now $M$ beats $T$ at $R$ and the weak dominance is gone.

**A weakly dominant strategy.** Player 1 reports $r\in\{\text{low},\text{true},\text{high}\}$; her
payoffs against three states of the others:

| | $s^1$ | $s^2$ | $s^3$ |
|---|---|---|---|
| true | 2 | 1 | 0 |
| low | 0 | 1 | 0 |
| high | 2 | 1 | −1 |

true vs low: $2>0$, $1=1$, $0=0$ (weakly dominates); true vs high: $2=2$, $1=1$, $0>-1$ (weakly
dominates). So "true" is weakly dominant, and by the derivation above it is the only weakly dominant
strategy. No strategy is strictly dominant (every pair ties at $s^2$). The second-price auction is
the standard instance of this pattern: [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|C21 · second-price auction]].

### Recognize it when

- Payoff tables with ties (equal entries in the same column for two rows).
- "Weakly dominant", "never worse and sometimes better", "it does not hurt to tell the truth".
- Truth-telling and bidding questions (auctions, mechanisms).

### Common mistakes

- Calling a strategy "strictly dominant" when it only ties in some column.
- Calling two strategies that pay the same everywhere "weakly dominated by each other" (the slides'
  definition needs one strict inequality).
- Treating elimination of weakly dominated strategies as order-free: it is not
  ([[Listas/theory/concepts/C03-iesds#Order independence and weak elimination|C03 · weak elimination]]).
- Assuming a Nash equilibrium cannot use a weakly dominated strategy: it can
  ([[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05]]).

## Dominant-strategy equilibrium

### Statement

**Definition 4.3** (Tadelis p. 61). $s^D\in S$ is a **strict dominant-strategy equilibrium** if
$s_i^D$ is a strictly dominant strategy for every $i\in I$. (A **weak** dominant-strategy
equilibrium replaces "strictly" by "weakly".)

**Proposition 4.1** (p. 61). If $G$ has a strict dominant-strategy equilibrium, it is unique.

Its properties (Tadelis §4.1.3, pp. 62–63): it needs only rationality; it is invariant to small
payoff changes; it often fails to **exist**; it need not be Pareto optimal.

### Intuition

When every player has a strategy that is best whatever the others do, there is nothing to forecast:
each player's choice is settled without thinking about the others. That is why the prediction is so
robust, and also why it is rare: most interesting games are interesting precisely because the best
choice depends on the others.

### Derivation

**Proposition 4.1.** Its proof is Tadelis Exercise 4.1, which is a list item, so it is not
written out here. The only tool it needs is the definition of a strictly dominant strategy (Strict
dominance, above), read for one player at a time.

**How to find it.** For each player separately: find a strategy that strictly beats each of her
other strategies against every $s_{-i}$. If any player has none, there is no strict
dominant-strategy equilibrium. If every player has one, the profile of those strategies is it.

**It is also a Nash equilibrium and the IESDS outcome.** A strictly dominant strategy is a best
response to every $s_{-i}$, in particular to $s_{-i}^D$, so the profile is a Nash equilibrium; and
round 1 of IESDS removes every other strategy of every player (Tadelis Prop. 4.2, in
[[Listas/theory/concepts/C03-iesds#The procedure|C03 · the procedure]]). Tadelis Prop. 5.1 adds
that it is then the **unique** Nash equilibrium
([[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · relation to dominance]]).

### Generic illustration

**The three stadium vendors** of
[[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]]
(120 fans, prices 4 or 6, unit cost 1). Vendor $i$'s payoffs against each of the
$|S_{-i}|=4$ profiles of the other two:

| Others play | $u_i(L,\cdot)$ | $u_i(H,\cdot)$ | $L$ better? |
|---|---|---|---|
| $(L,L)$ | $40\cdot3=120$ | 0 | $120>0$ ✓ |
| $(L,H)$ | $60\cdot3=180$ | 0 | $180>0$ ✓ |
| $(H,L)$ | $60\cdot3=180$ | 0 | $180>0$ ✓ |
| $(H,H)$ | $120\cdot3=360$ | $40\cdot5=200$ | $360>200$ ✓ |

$L$ is strictly dominant for every vendor (the game is symmetric), so $(L,L,L)$ is the unique
strict dominant-strategy equilibrium, with payoffs $(120,120,120)$.

**A game with none.** In the 3×3 table of the strict-dominance section, player 1 has no strictly
dominant strategy, so whatever player 2's payoffs are, that game has no dominant-strategy
equilibrium.

**The continuous example.** With $u_i=6x_i-x_i^2-x_j$ for both players, $x_i=3$ is strictly
dominant for each, so $(3,3)$ is the unique strict dominant-strategy equilibrium.

### Recognize it when

- "Find the dominant-strategy equilibrium", "does each player have a dominant strategy?".
- Every player's comparison of her strategies comes out the same against every profile of the
  others.
- A prisoner's-dilemma-shaped story (temptation to defect whatever the other does).

### Common mistakes

- Declaring a dominant-strategy equilibrium when only **one** player has a dominant strategy.
- Reporting the equilibrium as the payoff vector ("$(120,120,120)$") instead of the profile
  ("$(L,L,L)$"); Tadelis p. 61.
- Concluding that because it exists, it must be efficient.

## Pareto efficiency and social dilemmas

### Statement

**Definition 3.5** (Tadelis p. 57). Profile $s$ **Pareto dominates** $s'$ if
$u_i(s)\ge u_i(s')$ for every $i\in I$ and $u_i(s)>u_i(s')$ for at least one $i$. A profile is
**Pareto optimal** if no profile Pareto dominates it.

A **social dilemma** is a game whose prediction (here: the dominant-strategy equilibrium) is
**Pareto dominated**. The canonical case is the prisoner's dilemma. For a symmetric 2×2 game with
strategies $C$ ("cooperate") and $D$ ("defect"), write player 1's payoffs as

| 1 \ 2 | $C$ | $D$ |
|---|---|---|
| $C$ | $R,\ R$ | $S,\ T$ |
| $D$ | $T,\ S$ | $P,\ P$ |

($R$ reward, $S$ sucker, $T$ temptation, $P$ punishment; Gibbons pp. 4–5). It is a prisoner's
dilemma iff $T>R>P>S$.

**Lesson 2** (slides): individually rational choices can lead to socially undesirable outcomes.

### Intuition

Pareto optimality judges **outcomes**; dominance predicts **behaviour**. The two disagree when each
player's choice imposes a cost on the others that she does not count: each defects because
defecting is privately better against anything, and the sum of these private gains is a collective
loss. Reasoning inside the game cannot fix this; changing the game (a contract, a sanction,
preferences that weigh the others) can.

### Derivation

**When is a symmetric 2×2 game a prisoner's dilemma?**

1. $D$ strictly dominates $C$ for player 1 iff it is better against both columns: against $C$,
   $T>R$; against $D$, $P>S$.
2. By symmetry the same two inequalities make $D$ strictly dominant for player 2.
3. So $(D,D)$ is the strict dominant-strategy equilibrium iff $T>R$ and $P>S$.
4. $(C,C)$ Pareto dominates $(D,D)$ iff $R>P$ (both players' payoffs rise from $P$ to $R$).
5. Combining: dominant-strategy equilibrium **and** Pareto dominated iff $T>R$, $R>P$, $P>S$, i.e.
   $T>R>P>S$.
6. The other three profiles are Pareto optimal. $(C,D)$ gives player 2 the payoff $T$, her
   largest, and no other profile gives her $T$ (her payoffs elsewhere are $R$, $S$, $P$, all
   $<T$); so any other profile lowers player 2, and none Pareto dominates $(C,D)$. By symmetry the
   same holds for $(D,C)$. $(C,C)$ gives $(R,R)$; to dominate it a profile must give both players at
   least $R$, but $(C,D)$ gives player 1 $S<R$, $(D,C)$ gives player 2 $S<R$, and $(D,D)$ gives both
   $P<R$. So $(D,D)$ is the only Pareto-dominated profile.

**Why the dominant choice is inefficient: private vs social margins.** In a separable continuous
game $u_i=h(x_i)-e\cdot x_j$ with $e>0$ (each unit of $j$'s action costs $i$ an amount $e$):

1. Private problem: player $i$ maximizes $h(x_i)$; FOC $h'(x_i)=0$.
2. Joint problem: maximize $W=u_1+u_2=h(x_1)+h(x_2)-e\,x_1-e\,x_2$.
3. Differentiate $W$ with respect to $x_1$ (sum rule: differentiate term by term;
   [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]): the
   terms $h(x_2)$ and $-e\,x_2$ do not contain $x_1$ and vanish, so
   $\partial W/\partial x_1=h'(x_1)-e$.
4. Joint FOC: $h'(x_1)=e>0$. With $h$ strictly concave ($h'$ decreasing), $h'(x)=e$ holds at a
   **smaller** $x$ than $h'(x)=0$: the joint optimum uses less of the harmful action.

The private FOC omits the term $-e$ because the cost lands on the other player.

### Generic illustration

**The two vendors** ([[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01]]): $C=H$ (price 6), $D=L$ (price 4).

| 1 \ 2 | $H$ | $L$ |
|---|---|---|
| $H$ | 300, 300 | 0, 360 |
| $L$ | 360, 0 | 180, 180 |

$T=360$, $R=300$, $P=180$, $S=0$: $360>300>180>0$, a prisoner's dilemma. $L$ is strictly dominant
($360>300$, $180>0$), $(L,L)$ is the dominant-strategy equilibrium, and it is the **only** profile
that is not Pareto optimal (it is Pareto dominated by $(H,H)$). With three vendors, $(L,L,L)$ gives
120 each and $(H,H,H)$ gives 200 each: the dilemma survives with more players.

**Changing the game.** With the partnership weight $\lambda$ of C01, $H$ beats $L$ against $H$ iff
$\lambda>\tfrac15$ and against $L$ iff $\lambda>1$. So for $\lambda>1$, $H$ is strictly dominant and
the dilemma disappears; for $\tfrac15<\lambda<1$ neither strategy dominates (and dominance alone no
longer predicts).

**The continuous dilemma.** With $u_i=6x_i-x_i^2-x_j$: $h(x)=6x-x^2$, $e=1$.

- Dominant strategy: $h'(x)=6-2x=0\Rightarrow x=3$. Payoff at $(3,3)$:
  $6\cdot3-9-3=18-9-3=6$.
- Joint optimum: $h'(x)=1$: $6-2x=1$; subtract 6: $-2x=-5$; divide by $-2$: $x=\tfrac52$. Payoff at
  $(\tfrac52,\tfrac52)$: $6\cdot\tfrac52-\tfrac{25}4-\tfrac52=15-6.25-2.5=6.25$.
- $6.25>6$ for both players: $(\tfrac52,\tfrac52)$ Pareto dominates the dominant-strategy
  equilibrium. Neither player moves there alone, because $3$ is better for her whatever the other
  does.

### Recognize it when

- "Is the equilibrium Pareto optimal / efficient?", "could both be better off?", "is this a
  prisoner's dilemma?".
- A story where each player's action benefits herself and hurts others (or costs herself and helps
  others): pricing, effort in teams, pollution, arms races.
- A question asks what contract, sanction or preference change would restore efficiency.

### Common mistakes

- Calling a profile "Pareto optimal" because it maximizes the **sum** of payoffs (that is
  efficiency in the utilitarian sense; Pareto is weaker and allows many optima).
- Calling $(C,D)$ "Pareto dominated" because it is unequal: it is Pareto optimal in the prisoner's
  dilemma.
- Comparing profiles with a single player's payoff ("player 1 is better off, so it Pareto
  dominates") without checking every player.
- Thinking the inefficiency is a failure of the solution concept: it is the prediction that the
  players, unable to commit, waste value (Tadelis p. 62).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Strict dominance

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.1 Strict dominance, weak dominance and what IESDS promises|C1.1 Strict dominance, weak dominance and what IESDS promises]] · [[Listas/theory/maps/conceptual-lectures-01-09#C1.2 Turning the grade game into an experiment|C1.2 Turning the grade game into an experiment]] · [[Listas/theory/maps/conceptual-lectures-01-09#C1.4 Two arguments with a missing ingredient|C1.4 Two arguments with a missing ingredient]] · [[Listas/theory/maps/conceptual-lectures-01-09#C6.4 Who needs to know the prior?|C6.4 Who needs to know the prior?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.3 Incumbents who fight|C7.3 Incumbents who fight]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]] · [[Listas/theory/maps/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|5. Muñoz-Garcia Ex. 13]] · [[Listas/theory/maps/pratica-lecture-01#6. Tadelis 4.5|6. Tadelis 4.5]] · [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]] · [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]] · [[Listas/theory/maps/pratica-lecture-01#11. Tadelis 4.1|11. Tadelis 4.1]] · [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#14. Muñoz-Garcia Ex. 12|14. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]] · [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]] · [[Listas/theory/maps/pratica-lecture-01#19. Muñoz-Garcia Ex. 16|19. Muñoz-Garcia Ex. 16]] · [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]] · [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 1|Question 1]] · [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]

### Weak dominance

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.1 Strict dominance, weak dominance and what IESDS promises|C1.1 Strict dominance, weak dominance and what IESDS promises]]
- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|3. Muñoz-Garcia Ex. 2]] · [[Listas/theory/maps/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|5. Muñoz-Garcia Ex. 13]] · [[Listas/theory/maps/pratica-lecture-01#6. Tadelis 4.5|6. Tadelis 4.5]] · [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#11. Tadelis 4.1|11. Tadelis 4.1]] · [[Listas/theory/maps/pratica-lecture-01#12. Tadelis 4.2|12. Tadelis 4.2]] · [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]] · [[Listas/theory/maps/pratica-lecture-01#19. Muñoz-Garcia Ex. 16|19. Muñoz-Garcia Ex. 16]] · [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]] · [[Listas/theory/maps/pratica-lecture-01#24. Tadelis 4.4|24. Tadelis 4.4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#5. Tadelis 13.1|5. Tadelis 13.1]] · [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#8. Tadelis 13.2|8. Tadelis 13.2]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]] · [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 10|Question 10]]

### Dominant-strategy equilibrium

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.1 Strict dominance, weak dominance and what IESDS promises|C1.1 Strict dominance, weak dominance and what IESDS promises]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 2|Question 2]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]] · [[Listas/theory/maps/pratica-lecture-01#11. Tadelis 4.1|11. Tadelis 4.1]] · [[Listas/theory/maps/pratica-lecture-01#12. Tadelis 4.2|12. Tadelis 4.2]] · [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]]

### Pareto efficiency and social dilemmas

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.1 Strict dominance, weak dominance and what IESDS promises|C1.1 Strict dominance, weak dominance and what IESDS promises]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 4|Question 4]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#3. Tadelis 5.5|3. Tadelis 5.5]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 2|Question 2]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 8|Question 8]]
<!-- used-in:end -->
