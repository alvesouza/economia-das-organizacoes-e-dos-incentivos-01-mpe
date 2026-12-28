---
tags: [theory, concept]
date: 2026-12-05
---

# Beliefs, best responses and rationalizability

Dominance asks what a rational player would **never** do. This note asks the mirror question: what
**might** she do? The answer is a best response to **some** belief about the others. The
best-response correspondence (the map from beliefs to best choices) is the workhorse of the rest of
the course: Nash equilibria are its fixed points, continuous games are solved by computing it from
a first-order condition, and mixed equilibria are read off its graph. Reach for this note when a
question asks for "the best response (correspondence / function) of player $i$", "what would $i$ do
if she believed …", "which strategies are rationalizable / never a best response", or when a
strategy is optimal only for some beliefs.

**Prerequisites:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · the normal form]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06 · distributions]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · linear functions of a probability]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise functions]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite and kinked maxima]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]].
**Lecture notes:** [[Notas/L02/L02-01-best-response-rationalizability|L02 · best responses and rationalizability]] · [[Notas/L02/L02-08-iesds-rationalizability-revisited|L02 · IESDS and rationalizability revisited]] · [[Notas/L01/L01-06-iesds|L01 · IESDS]].
**Books:** Tadelis §4.3 Beliefs, Best Response, and Rationalizability (p. 69; 4.3.1 The Best Response p. 69, 4.3.2 Beliefs and Best-Response Correspondences p. 71, 4.3.3 Rationalizability p. 73, 4.3.4 Cournot revisited p. 73, 4.3.6 evaluation p. 76), §6.1.3 Beliefs and Mixed Strategies (p. 105), §6.3 IESDS and Rationalizability Revisited (p. 114); Gibbons §1.2.A (pp. 18–21), §1.3.A (pp. 31–33); MWG §8.C Rationalizable Strategies (p. 242).

## Beliefs and best responses

### Statement

- **Belief** (Tadelis Def. 4.6, p. 72): a profile $s_{-i}\in S_{-i}$ that player $i$ expects the
  others to play. A **mixed belief** (Def. 6.4, p. 105) is a probability distribution $\mu$ over
  $S_{-i}$: $\mu(s_{-i})\ge0$ and $\sum_{s_{-i}}\mu(s_{-i})=1$.
- **Best response** (Def. 4.5, p. 70): $s_i$ is a best response to $s_{-i}$ if
  $$u_i(s_i,s_{-i})\ge u_i(s_i',s_{-i})\qquad\text{for all } s_i'\in S_i .$$
  Against a mixed belief $\mu$, replace payoffs by expected payoffs
  $U_i(s_i;\mu)=\sum_{s_{-i}}\mu(s_{-i})\,u_i(s_i,s_{-i})$.
- **Claim 4.2** (p. 70): a rational player who believes the others play $s_{-i}$ (or $\mu$) chooses a
  best response to that belief.

With two rival strategies $L,R$ and belief $q=\Pr(L)$, each own strategy's expected payoff is a
**straight line in $q$**, and the best response at $q$ is whichever line is highest there (the
**upper envelope**).

### Intuition

In a static game a player cannot see what the others do, so she must act on a forecast. A best
response is simply the right decision given the forecast. Asking "what were you thinking?"
(Tadelis p. 69) is asking for the belief that makes a choice a best response; a choice for which no
such belief exists is irrational.

### Derivation

**Expected payoff as a line in $q$.** For own strategy $s$ with payoffs $a=u_i(s,L)$ and
$b=u_i(s,R)$:

$$U_i(s;q)=q\,a+(1-q)\,b=b+q\,(a-b)$$

(expand $(1-q)b=b-qb$ and collect the terms in $q$;
[[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]). It is a
line with value $b$ at $q=0$, value $a$ at $q=1$, slope $a-b$.

**Comparing two strategies.** For $s$ with $(a,b)$ and $s'$ with $(a',b')$:

$$U_i(s;q)\ge U_i(s';q)\iff b+q(a-b)\ge b'+q(a'-b')\iff q\,\bigl[(a-b)-(a'-b')\bigr]\ge b'-b .$$

Divide by the bracket: if it is positive the direction is kept, if negative it flips, if zero the
comparison does not depend on $q$
([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]). The
result is a threshold $\hat q$ on one side of which $s$ is better.

**The best response to $q$.** Compute every pairwise threshold, order them on $[0,1]$, and on each
sub-interval keep the strategy on top. At a threshold where two lines cross, both are best
responses.

### Generic illustration

Player 1's payoffs (player 2 plays $L$ or $R$; $q=\Pr(L)$):

| | $L$ | $R$ | $U_1(\cdot\,;q)$ |
|---|---|---|---|
| $T$ | 6 | 0 | $6q$ |
| $M$ | 0 | 6 | $6-6q$ |
| $B$ | 4 | 4 | $4$ |

*Pure beliefs.* Against $L$: $6>4>0$, best response $T$. Against $R$: best response $M$.

*Mixed beliefs, threshold by threshold.*

- $T$ vs $B$: $6q\ge4\iff q\ge\tfrac23$ (divide by $6>0$).
- $M$ vs $B$: $6-6q\ge4\iff-6q\ge-2\iff q\le\tfrac13$ (divide by $-6$: the direction flips).
- $T$ vs $M$: $6q\ge6-6q\iff12q\ge6\iff q\ge\tfrac12$.

Ordering: below $\tfrac13$, $M$ is on top; between $\tfrac13$ and $\tfrac23$, $B$ (since there
$6q<4$ and $6-6q<4$); above $\tfrac23$, $T$. So

$$BR_1(q)=\begin{cases}\{M\}&0\le q<\tfrac13\\ \{M,B\}&q=\tfrac13\\ \{B\}&\tfrac13<q<\tfrac23\\ \{B,T\}&q=\tfrac23\\ \{T\}&\tfrac23<q\le1\end{cases}$$

$B$ is a best response **only to mixed beliefs**: if beliefs were restricted to pure profiles, $B$
would look like a strategy no rational player uses.

### Recognize it when

- "What is player $i$'s best response to …?", "what would $i$ do if she believed $j$ plays $L$ with
  probability $q$?".
- A matrix and a probability on the rival's strategies.
- "Rationalize this choice": find a belief under which it is optimal.

### Common mistakes

- Taking the maximum of a player's payoffs across the whole matrix instead of within the column
  (or row) fixed by the belief.
- Forgetting the tie points, where the best response is a set with two elements.
- Dividing an inequality by a negative coefficient of $q$ without flipping it.
- Restricting beliefs to pure profiles when the question allows probabilistic beliefs.

## Best-response correspondences

### Statement

**Definition 4.7** (Tadelis p. 72). Player $i$'s **best-response correspondence** maps each belief
$s_{-i}$ (or $\mu$) to the **set**

$$BR_i(s_{-i})=\Bigl\{s_i\in S_i:\ u_i(s_i,s_{-i})\ge u_i(s_i',s_{-i})\ \ \forall s_i'\in S_i\Bigr\}\subseteq S_i .$$

When the set has exactly one element for every belief, $BR_i$ is a **best-response function**.

Three shapes recur:

1. **Finite games:** a list of sets, one per column (or per belief interval), possibly with ties.
2. **Payoff strictly concave in own choice** (continuous games): a function, found from the
   first-order condition and truncated at the boundary of $S_i$ (a corner).
3. **Payoff linear in own choice** on an interval: "bang-bang": the upper end, the lower end, or
   the **whole interval** when the slope is zero.

### Intuition

A correspondence rather than a function is needed because a belief can leave a player indifferent
among several choices. Ties are not a nuisance: in mixed equilibria the indifference **is** the
equilibrium condition, and in continuous games with linear payoffs a flat stretch of the graph is
where equilibria hide.

### Derivation

**Shape 2: concave payoff, from the FOC.** Take $u_1(x,y)=(8-y)\,x-2x^2$, $x\ge0$, $y\ge0$.

1. Hold $y$ fixed ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]).
2. Differentiate with respect to $x$, term by term: $(8-y)x\mapsto8-y$ (constant times $x$);
   $2x^2\mapsto2\cdot2x=4x$ (power rule, [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]).
   So $\partial u_1/\partial x=8-y-4x$.
3. FOC: $8-y-4x=0$; add $4x$: $4x=8-y$; divide by 4: $x=\dfrac{8-y}{4}$.
4. SOC: $\partial^2u_1/\partial x^2=-4<0$, strictly concave: the FOC point is the unique maximum on
   $\mathbb R$.
5. Corner: the formula is negative when $8-y<0$, i.e. $y>8$. There, $\partial u_1/\partial x=8-y-4x<0$
   for every $x\ge0$: the payoff falls as $x$ rises, so the best feasible choice is $x=0$
   ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).

$$BR_1(y)=\max\Bigl\{0,\ \frac{8-y}{4}\Bigr\}=\begin{cases}\dfrac{8-y}{4}&0\le y\le8\\[4pt]0&y>8\end{cases}$$

a function with a kink at $y=8$ (at $y=8$ both lines give 0).

**Shape 3: linear payoff.** Take $u_1(x,y)=x\,(2y-1)$ with $x,y\in[0,1]$. For fixed $y$ the payoff
is a line in $x$ with slope $2y-1$ (the derivative of $x\cdot c$ is $c$):

- if $2y-1>0$, i.e. $y>\tfrac12$: increasing in $x$, best choice $x=1$;
- if $2y-1<0$, i.e. $y<\tfrac12$: decreasing, best choice $x=0$;
- if $y=\tfrac12$: the payoff is $0$ for every $x$, so **every** $x\in[0,1]$ is a best response.

$$BR_1(y)=\begin{cases}\{0\}&y<\tfrac12\\ [0,1]&y=\tfrac12\\ \{1\}&y>\tfrac12\end{cases}$$

Its graph is a step with a vertical segment at $y=\tfrac12$. This is exactly the shape of a best
response in mixed strategies of a 2×2 game
([[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]]).

**When no best response exists.** On $S_1=[0,1)$ with $u_1=x$, every $x$ is beaten by $(x+1)/2$,
which is still in $[0,1)$: the supremum 1 is not attained, so $BR_1$ is empty. Best responses are
guaranteed when $S_i$ is finite, or compact (closed and bounded) with $u_i$ continuous.

### Generic illustration

**A finite game with ties.** Player 1's payoffs:

| | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 3 | 2 | 0 |
| $M$ | 3 | 1 | 4 |
| $B$ | 1 | 2 | 4 |

Column by column (the maximum within the column):

- $L$: $\max\{3,3,1\}=3$, attained by $T$ and $M$: $BR_1(L)=\{T,M\}$.
- $C$: $\max\{2,1,2\}=2$: $BR_1(C)=\{T,B\}$.
- $R$: $\max\{0,4,4\}=4$: $BR_1(R)=\{M,B\}$.

Every strategy is a best response to some pure belief, so none is "never a best response", and none
is a best response to every belief.

**A continuous game with a kink** is the $\max\{0,(8-y)/4\}$ function derived above: for $y=4$ the
best response is $1$; for $y=12$ it is the corner $0$.

### Recognize it when

- "Find (or draw) the best-response correspondence / function / reaction function".
- A payoff that is a concave quadratic in own choice (FOC), or linear in own choice (bang-bang).
- A strategy set with bounds ($x\ge0$, $x\le\bar x$) that a best-response formula could violate.

### Common mistakes

- Reporting only the interior FOC formula and forgetting the corner where it turns negative.
- Writing a single value where the correspondence is a set (ties, flat payoffs).
- Using an FOC on a payoff that is linear in own choice (the FOC has no solution; the answer is at
  an end point or is the whole interval).
- Mixing up whose variable is the argument: $BR_1$ is a function of the **rival's** choice.

## Never-best responses and rationalizability

### Statement

- **Never a best response** (Tadelis Def. 4.8, p. 73, pure beliefs; Def. 6.8, p. 114, mixed beliefs):
  $s_i$ is never a best response if there is **no** belief for which $s_i\in BR_i$.
- **Proposition 4.3** (p. 70): a strictly dominated strategy is never a best response.
- **Rationalizability** (p. 73; MWG Defs. 8.C.1–8.C.2, p. 243): remove every strategy that is never a
  best response; in the reduced game, remove again; iterate. The survivors are the
  **rationalizable** strategies. They are what common knowledge of rationality allows.
- **Relation to IESDS.** Every strategy removed by IESDS is removed by rationalizability (by
  Prop. 4.3), so rationalizable strategies are a subset of the IESDS survivors (Tadelis p. 116). In
  **two-player** games, with mixed beliefs and mixed dominators, a strategy is strictly dominated if
  and only if it is never a best response (Prop. 6.2, p. 116), so the two procedures give the same
  survivors.
- **Evaluation** (§4.3.6, p. 76): always exists; often not unique ("anything can happen" in
  coordination games); survivors need not be Pareto optimal.

### Intuition

Rationalizability lets every player hold **some** belief, as long as it is consistent with the
others being rational, knowing that she is rational, and so on. It never asks the beliefs to be
**right**: two players can each be optimizing against a wrong forecast of the other. Removing that
possibility is the step to Nash equilibrium
([[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]]).

### Derivation

**Proposition 4.3.**

1. $s_i$ strictly dominated: some $s_i'$ has $u_i(s_i',s_{-i})>u_i(s_i,s_{-i})$ for **all** $s_{-i}$.
2. For $s_i$ to be a best response to a particular $s_{-i}$ we would need
   $u_i(s_i,s_{-i})\ge u_i(s_i',s_{-i})$ at that $s_{-i}$.
3. Steps 1 and 2 contradict each other at every $s_{-i}$ (proof by contradiction, [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10]]). With a mixed belief $\mu$, step 1 gives
   $U_i(s_i';\mu)>U_i(s_i;\mu)$ by linearity
   ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]), and the same
   contradiction follows. $\blacksquare$

**Testing "never a best response" with two rival strategies.** Write each own strategy's expected
payoff as a line in $q$ (previous sections). $s_i$ is never a best response iff its line lies
**strictly below the upper envelope** of the other lines at every $q\in[0,1]$. Equivalently: for every
$q$, some other strategy beats it. (Compare strict dominance, where **one** other strategy must beat
it at every $q$; Prop. 6.2 says that in two-player games the mixture of the right strategies plays
that role.)

**Why pure beliefs are not enough.** In the illustration of "Beliefs and best responses", $B$ is a
best response to no pure belief but to every $q\in[\tfrac13,\tfrac23]$. An elimination that allowed
only pure beliefs would remove $B$; with mixed beliefs it survives. Tadelis postpones the formal
definition of rationalizability until mixed beliefs are available (§6.3) for this reason.

### Generic illustration

**A strategy that is never a best response.** Player 1's payoffs, $q=\Pr(L)$:

| | $L$ | $R$ | $U_1(\cdot\,;q)$ |
|---|---|---|---|
| $T$ | 5 | 1 | $1+4q$ |
| $M$ | 2 | 4 | $4-2q$ |
| $B$ | 3 | 2 | $2+q$ |

(Each line: $U=b+q(a-b)$; for $T$: $1+q(5-1)$; for $M$: $4+q(2-4)$; for $B$: $2+q(3-2)$.)

- $T$ minus $B$: $(1+4q)-(2+q)=3q-1$, positive iff $q>\tfrac13$.
- $M$ minus $B$: $(4-2q)-(2+q)=2-3q$, positive iff $q<\tfrac23$.
- Every $q\in[0,1]$ satisfies $q>\tfrac13$ or $q<\tfrac23$ (both hold on $(\tfrac13,\tfrac23)$), so at
  every $q$ at least one line is **strictly** above $B$. At the ends of the middle band:
  $q=\tfrac13$ gives $T=B=\tfrac73$ but $M=\tfrac{10}3$; $q=\tfrac23$ gives $M=B=\tfrac83$ but
  $T=\tfrac{11}3$.

$B$ is never a best response. Consistently with Prop. 6.2, it is strictly dominated by a mixture
$pT+(1-p)M$: column $L$: $5p+2(1-p)=2+3p>3\iff p>\tfrac13$; column $R$: $p+4(1-p)=4-3p>2\iff p<\tfrac23$.
Any $p\in(\tfrac13,\tfrac23)$ works, for example $p=\tfrac12$: $3.5>3$ and $2.5>2$.

**Iterated rationalizability on the game of
[[Listas/theory/concepts/C03-iesds#The procedure|C03 · the procedure]]:**

| 1 \ 2 | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 4, 1 | 1, 2 | 1, 0 |
| $M$ | 1, 0 | 3, 3 | 0, 2 |
| $B$ | 3, 4 | 0, 1 | 5, 0 |

- *Round 1.* Player 2: $R$ pays less than $C$ in every row, so whatever her belief about rows,
  $C$'s expected payoff exceeds $R$'s: $R$ is never a best response. $L$ is a best response to $B$
  and $C$ to $T$ or $M$. Player 1: $T$ is a best response to $L$, $M$ to $C$, $B$ to $R$: all
  survive.
- *Round 2.* Player 1 now puts belief $q$ on $L$ and $1-q$ on $C$ only. $U_1(T)=4q+(1-q)=1+3q$,
  $U_1(B)=3q+0=3q$. Since $1+3q>3q$ for every $q$, $B$ is never a best response.
- *Round 3.* Player 2 puts belief $p$ on $T$ and $1-p$ on $M$. $U_2(L)=1\cdot p+0=p$,
  $U_2(C)=2p+3(1-p)=3-p$. $L\ge C$ would need $p\ge3-p$, i.e. $p\ge\tfrac32$: impossible for a
  probability. $L$ is never a best response.
- *Round 4.* Against $C$ only: $M$ (3) beats $T$ (1). Remove $T$.

The rationalizable profile is $(M,C)$: the same survivor as IESDS, as Prop. 6.2 predicts for two
players.

### Recognize it when

- "Which strategies are rationalizable?", "is this strategy ever a best response?", "what can a
  rational player justify?".
- A strategy that is not dominated by any pure strategy but looks dominated "on average".
- A coordination game where every strategy is a best response to something (rationalizability then
  says "anything can happen").

### Common mistakes

- Concluding "never a best response" after checking only pure beliefs.
- Confusing rationalizable with Nash: in a coordination game, a profile of mismatched strategies is
  rationalizable but not an equilibrium.
- Forgetting that each round restricts the **beliefs** to the opponents' surviving strategies.
- Applying the two-player equivalence (Prop. 6.2) to games with three or more players, where
  rationalizability can remove more unless beliefs may be correlated (Tadelis p. 117).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Beliefs and best responses

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.3 Do pharmacy choices reject IESDS?|C1.3 Do pharmacy choices reject IESDS?]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 8|Question 8]]

### Best-response correspondences

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#3. Tadelis 5.5|3. Tadelis 5.5]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]]

### Never-best responses and rationalizability

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.1 What a Nash equilibrium adds to rationality|C2.1 What a Nash equilibrium adds to rationality]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
<!-- used-in:end -->
