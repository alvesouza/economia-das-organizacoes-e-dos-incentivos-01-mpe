---
tags: [theory, concept]
date: 2026-12-05
---

# Bargaining

Two parties who can split a surplus only by agreeing must decide how to split it. The strategic
approach writes down a protocol (who proposes, who responds, what happens after a rejection, how
costly delay is) and solves it by subgame perfection; the axiomatic approach (Nash) picks the split
that maximizes the product of the gains over the disagreement point. This note derives the ultimatum
game, finite alternating offers by backward induction from the last round, Rubinstein's infinite
game from its stationarity equations, the effect of outside options, and the Nash bargaining
solution from its first-order condition. Reach for it when a statement has players "making offers",
"accepting or rejecting", "splitting a surplus", "discounting each round of delay", or asks for
"bargaining power" or "the Nash bargaining solution".

**Prerequisites:** [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12 · backward induction]] · [[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|C12 · subgame-perfect equilibrium]] · [[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|C12 · non-credible threats]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14 · one-stage deviation principle]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05 · discount factor]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01 · product rule]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]

**Lecture notes:** [[Notas/L04/L04-05-ultimatum-game|L04 · ultimatum game]] · [[Notas/L04/L04-06-finite-alternating-offers|L04 · finite alternating offers]] · [[Notas/L04/L04-07-rubinstein-infinite-horizon|L04 · Rubinstein]] (§5: frequent offers and the Nash bargaining solution) · [[Notas/L04/L04-08-legislative-bargaining|L04 · legislative bargaining]]

**Books:** Tadelis Ch. 11: §11.1 One Round of Bargaining: The Ultimatum Game (p. 222), §11.2 Finitely Many Rounds of Bargaining (p. 224), §11.3 The Infinite-Horizon Game (p. 228; Remark on Nash's axiomatic approach, p. 229) · Gibbons §2.1.D Sequential Bargaining (p. 68) · MWG Ch. 9 Appendix A, Finite and Infinite Horizon Bilateral Bargaining (p. 296).

---

## Ultimatum game

### Statement

A surplus of size 1 (normalize any size $v$ to 1 and multiply back). Player 1 proposes a split
$(x,1-x)$, $x\in[0,1]$, where $x$ is player 1's share. Player 2 observes it and accepts (payoffs $(x,1-x)$)
or rejects (payoffs $(0,0)$).

- **Prop. 11.1** (Tadelis p. 223): for every $x^*\in[0,1]$ there is a Nash equilibrium with outcome $(x^*,1-x^*)$.
- **Prop. 11.2** (p. 223): the unique SPE is: player 1 offers $x=1$; player 2 accepts every offer.
- With a **discrete** grid of offers (smallest unit $\varepsilon>0$), there are two SPE: $x=1$ with "accept
  everything", and $x=1-\varepsilon$ with "accept iff $1-x\ge\varepsilon$".

### Intuition

Once an offer is on the table, rejecting it gives the responder nothing, so any positive share beats
rejecting. The proposer knows this and offers the least the responder will take. Threats to reject low
offers support any split as a Nash equilibrium, but they are not credible.

### Derivation

**Nash equilibria (Prop. 11.1).** Fix $x^*$. Player 2's strategy: accept iff $1-x\ge1-x^*$. Player 1's: offer $x^*$.

1. Player 2: on the path the offer is $x^*$; accepting gives $1-x^*\ge0$ = rejecting's payoff, so accepting is a best response. Her responses to other offers never matter for her payoff.
2. Player 1: any $x>x^*$ is rejected (payoff 0); any $x<x^*$ is accepted but gives $x<x^*$. So $x^*$ is a best response.

**SPE (Prop. 11.2).** Each offer $x$ starts a subgame in which player 2 alone moves.

1. Subgame after $x<1$: accept gives $1-x>0$, reject gives $0$: accept (strict).
2. Subgame after $x=1$: accept and reject both give 0: player 2 is indifferent. Two cases ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]).
3. Case A, accept at $x=1$: every offer is accepted; player 1 maximizes $x$ over $[0,1]$: $x=1$. An SPE.
4. Case B, reject at $x=1$: offers $x<1$ are accepted, $x=1$ gives 0. Player 1 wants the largest $x<1$, but
   $[0,1)$ has no largest element: for any $x<1$, the offer $\frac{1+x}{2}$ is also below 1 and larger. No best
   response exists, so Case B yields no SPE.
5. Hence the SPE is unique: Case A.

**Discrete grid.** Offers $x\in\{0,\varepsilon,2\varepsilon,\dots,1\}$. Case A as before. Case B now has a largest
accepted offer, $x=1-\varepsilon$, which gives player 1 $1-\varepsilon>0$: a second SPE.

**Disagreement payoffs.** If rejection gives $(d_1,d_2)$ with $d_1+d_2\le1$, step 1 becomes "accept iff
$1-x\ge d_2$" (with acceptance at equality), and player 1 offers $x=1-d_2$, keeping all of the surplus above
the responder's disagreement payoff.

### Generic illustration

A surplus of 10 indivisible units, offers in whole units. SPE: player 1 keeps 10 (responder accepts 0) or keeps
9 (responder rejects 0, accepts 1). If the responder can walk away to a payoff of 3, the proposer offers exactly 3
and keeps 7. Any split is a Nash outcome; for instance "player 2 accepts only $\ge5$" with player 1 offering 5 is
a Nash equilibrium whose threat (reject 4) is not credible.

### Recognize it when

- One offer, take-it-or-leave-it, rejection ends the game.
- "Find all Nash equilibria" versus "find the SPE" of a one-shot offer game.
- Experiments: proposers offering 25–50% (Tadelis pp. 223–224) are a departure from the money-maximizing SPE, not a different equilibrium of the same game.

### Common mistakes

- Saying the responder "rejects low offers" in the SPE: she accepts every positive offer.
- Writing the responder's strategy as "accept" instead of an acceptance rule for every possible offer.
- Forgetting the existence problem when the responder rejects at indifference with continuous offers.

---

## Finite alternating offers

### Statement

Rounds $t=1,\dots,T$. Player 1 proposes in odd rounds, player 2 in even rounds; the responder accepts
(game ends) or rejects (next round). If the round-$T$ offer is rejected, both get 0. An agreement giving
player $i$ share $z_i$ in round $t$ is worth $\delta_i^{t-1}z_i$ to $i$, with $\delta_i\in(0,1)$.

SPE (Tadelis §11.2, (11.1), Prop. 11.3, pp. 225–226): agreement in round 1. With a common $\delta$, player 1's share is

$$x_T=\frac{1-(-\delta)^T}{1+\delta},\qquad\text{so } x_1=1,\ x_2=1-\delta,\ x_3=1-\delta+\delta^2,\dots$$

With different factors: $x_2=1-\delta_2$, $x_3=1-\delta_2(1-\delta_1)$, $x_4=1-\delta_2\big(1-\delta_1(1-\delta_2)\big)$.

### Intuition

The last round is an ultimatum game, so the last proposer takes everything. One round earlier, the
responder will accept anything worth at least what she can get by waiting, which is the whole surplus
discounted once; the proposer offers exactly that. Each step back, the proposer keeps the surplus minus
the discounted value of the responder's next turn. Delay only shrinks the pie, so agreement is immediate.

### Derivation

**Asymmetric factors, line by line from the last round** ($T=3$, player 1 proposes in rounds 1 and 3).

1. Round 3 (ultimatum, [[Listas/theory/concepts/C15-bargaining#Ultimatum game|Ultimatum game]]): player 1 offers $(1,0)$; player 2 accepts. Player 1 gets 1 in round-3 units.
2. Round 2: player 1, if she rejects, gets 1 in round 3, worth $\delta_1\cdot1$ in round-2 units. She accepts any round-2
   offer giving her at least $\delta_1$. Player 2 offers exactly $\delta_1$ and keeps $1-\delta_1$.
3. Round 1: player 2, if she rejects, gets $1-\delta_1$ in round 2, worth $\delta_2(1-\delta_1)$ in round-1 units. Player 1
   offers exactly that and keeps $x_3=1-\delta_2(1-\delta_1)=1-\delta_2+\delta_1\delta_2$.
4. Adding a fourth round in front with player 1 proposing first means player 2 has the last word: repeat the steps
   with roles swapped to get $x_4=1-\delta_2\big(1-\delta_1(1-\delta_2)\big)$.

**Common $\delta$, the recursion.** Let $x_n$ be the share of the first proposer in an $n$-round game.

1. $x_1=1$ (ultimatum).
2. In an $n$-round game, if the responder rejects she becomes the first proposer of an $(n-1)$-round game,
   getting $x_{n-1}$ one round later, worth $\delta x_{n-1}$ now. The proposer offers exactly that:
   $x_n=1-\delta x_{n-1}$.
3. Unroll: $x_2=1-\delta$, $x_3=1-\delta(1-\delta)=1-\delta+\delta^2$, and in general
   $x_n=1-\delta+\delta^2-\dots+(-\delta)^{n-1}=\sum_{k=0}^{n-1}(-\delta)^k$ (each step multiplies the previous sum by
   $-\delta$ and adds 1).
4. This is a finite geometric sum with ratio $r=-\delta$: $\sum_{k=0}^{n-1}r^k=\frac{1-r^n}{1-r}$
   ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]). Substitute $r=-\delta$: $x_n=\dfrac{1-(-\delta)^n}{1+\delta}$.
5. Check $n=2$: $\frac{1-\delta^2}{1+\delta}=\frac{(1-\delta)(1+\delta)}{1+\delta}=1-\delta$ (difference of squares).

**Immediate agreement (Prop. 11.3).** In every round the proposer's offer makes the responder exactly indifferent and
she accepts; any delay would only discount the surplus both share.

**Limits and their order.**

1. $T\to\infty$ for fixed $\delta<1$: $\lvert(-\delta)^T\rvert=\delta^T\to0$, so $x_T\to\frac1{1+\delta}$ (Tadelis (11.2), p. 227).
2. Then $\delta\to1$: $\frac1{1+\delta}\to\frac12$ (equal split).
3. Reverse order, $\delta\to1$ first for fixed $T$: $x_T\to\frac{1-(-1)^T}{2}$, which is 1 if $T$ is odd and 0 if $T$ is even:
   with no cost of delay, whoever makes the **last** offer gets everything.

### Generic illustration

Common $\delta=0.8$:

| $T$ | 1 | 2 | 3 | 4 | 5 | $\infty$ |
|---|---|---|---|---|---|---|
| $x_T$ (recursion $1-0.8\,x_{T-1}$) | 1 | 0.2 | 0.84 | 0.328 | 0.7376 | $1/1.8\approx0.556$ |

Check $T=4$ by the formula: $(1-0.8^4)/1.8=(1-0.4096)/1.8=0.328$. Shares oscillate around the limit,
higher when player 1 has the last word ($T$ odd).

Asymmetric $\delta_1=0.9$, $\delta_2=0.8$, $T=3$: $x_3=1-0.8(1-0.9)=1-0.08=0.92$.

### Recognize it when

- A fixed number of rounds, offers alternating, a discount (or shrinking pie) per round.
- "Who has the last word?", "what is the share in round 1?", "what happens as the number of rounds grows?"

### Common mistakes

- Discounting with the proposer's factor instead of the **responder's** (the offer must match what the responder loses by waiting).
- Starting the induction from the first round.
- Forgetting the order of limits: $T\to\infty$ then $\delta\to1$ gives $\tfrac12$; $\delta\to1$ first gives the last mover everything.
- Writing shares as round-$t$ values without discounting back to round 1 when asked for present values.

---

## Infinite alternating offers

### Statement

Same protocol with no last round (Rubinstein 1982; Tadelis §11.3, p. 228; MWG Example 9.AA.2). There is a
**unique** SPE. In it each player, when proposing, offers the other exactly the discounted value of the other's
next proposal; agreement is immediate. Player 1, proposing first, gets

$$x^*=\frac{1-\delta_2}{1-\delta_1\delta_2},\qquad\text{player 2 gets }1-x^*=\frac{\delta_2(1-\delta_1)}{1-\delta_1\delta_2}.$$

Strategies: player 1 always proposes $x^*$ for herself and accepts a proposal from 2 iff it gives her at least $\delta_1x^*$;
player 2 always proposes $y^*=\frac{1-\delta_1}{1-\delta_1\delta_2}$ for herself and accepts iff offered at least $\delta_2y^*$.
With a common $\delta$: $x^*=y^*=\frac1{1+\delta}$.

### Intuition

No last round exists to start from, but every round in which player 1 proposes looks exactly like round 1: the
continuation game is the same game. So a stationary equilibrium share $x$ must satisfy "what I keep equals the pie
minus what the other gets by waiting one round to be proposer in an identical game".

### Derivation

**Stationarity equations.** Let $x$ be player 1's share when 1 proposes and $y$ player 2's share when 2 proposes.

1. When 1 proposes, 2 accepts iff her share is at least what rejecting gives: $y$ one round later, worth $\delta_2y$.
   Player 1 offers exactly that: $1-x=\delta_2y$, i.e. $x=1-\delta_2y$.
2. When 2 proposes, by the same reasoning: $1-y=\delta_1x$, i.e. $y=1-\delta_1x$.
3. Substitute equation 2 into equation 1 ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]]):
   $x=1-\delta_2(1-\delta_1x)$.
4. Expand the product: $x=1-\delta_2+\delta_1\delta_2x$.
5. Subtract $\delta_1\delta_2x$ from both sides: $x-\delta_1\delta_2x=1-\delta_2$.
6. Factor $x$: $x(1-\delta_1\delta_2)=1-\delta_2$.
7. Divide by $1-\delta_1\delta_2>0$ (both factors are below 1): $x^*=\dfrac{1-\delta_2}{1-\delta_1\delta_2}$.
8. Back into equation 2: $y^*=1-\delta_1\dfrac{1-\delta_2}{1-\delta_1\delta_2}=\dfrac{1-\delta_1\delta_2-\delta_1+\delta_1\delta_2}{1-\delta_1\delta_2}=\dfrac{1-\delta_1}{1-\delta_1\delta_2}$.
9. Player 2's share when 1 proposes: $1-x^*=\dfrac{1-\delta_1\delta_2-1+\delta_2}{1-\delta_1\delta_2}=\dfrac{\delta_2(1-\delta_1)}{1-\delta_1\delta_2}$.

Notice equation 3 is the finite three-round formula $1-\delta_2(1-\delta_1\cdot\text{share})$ with the round-3 share replaced by $x$ itself.

**Verification by one-stage deviations** ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14]]); payoffs are bounded and discounted, so the principle applies.

1. Player 2 responding to an offer giving her $z$: accepting gives $z$; rejecting (then following the strategies)
   gives $\delta_2y^*$. Her rule "accept iff $z\ge\delta_2y^*$" is optimal at every such history.
2. Player 1 proposing: any offer giving 2 at least $\delta_2y^*$ is accepted, so the best accepted offer gives 2
   exactly $\delta_2y^*=1-x^*$ and 1 keeps $x^*$; a rejected offer gives 1 at most $\delta_1(1-y^*)=\delta_1\cdot\delta_1x^*<x^*$. So proposing $x^*$ is optimal.
3. The same two checks hold for player 2 by symmetry of the argument.

**Uniqueness (sketch, common $\delta$; MWG pp. 297–298).** Let $\bar v$ and $\underline v$ be the highest and lowest
SPE payoffs of the first proposer. The responder can always secure, by rejecting, at most $\delta\bar v$ and at
least $\delta\underline v$. Hence $\underline v\ge1-\delta\bar v$ and $\bar v\le1-\delta\underline v$. Combine:
$\bar v\le1-\delta(1-\delta\bar v)$, so $\bar v(1-\delta^2)\le1-\delta$ and $\bar v\le\frac1{1+\delta}$; then
$\underline v\ge1-\frac{\delta}{1+\delta}=\frac1{1+\delta}$. Squeezed: $\underline v=\bar v=\frac1{1+\delta}$.

**Limits.**

1. Common $\delta$: $x^*=\frac{1-\delta}{1-\delta^2}=\frac{1-\delta}{(1-\delta)(1+\delta)}=\frac1{1+\delta}$, which matches the limit of the finite game, and $\to\tfrac12$ as $\delta\to1$.
2. $\delta_1\to1$ with $\delta_2<1$ fixed: $x^*\to\frac{1-\delta_2}{1-\delta_2}=1$. The perfectly patient player gets everything.
3. $\delta_2\to1$ with $\delta_1<1$ fixed: numerator $\to0$, denominator $\to1-\delta_1>0$: $x^*\to0$.
4. **Frequent offers.** Let $\delta_i=e^{-r_i\Delta}$ with discount rates $r_i>0$ and time $\Delta$ between offers. The
   function $z\mapsto e^{-z}$ has value 1 and slope $-1$ at $z=0$, so for small $z$, $1-e^{-z}\approx z$
   ([[Listas/theory/math/M01-derivatives#The derivative as a slope|M01 · derivative as slope]]). Then
   $1-\delta_2\approx r_2\Delta$ and $1-\delta_1\delta_2=1-e^{-(r_1+r_2)\Delta}\approx(r_1+r_2)\Delta$, so
   $x^*\approx\frac{r_2\Delta}{(r_1+r_2)\Delta}=\frac{r_2}{r_1+r_2}$ as $\Delta\to0$. The first-mover advantage disappears and the
   less impatient player (smaller $r_i$) gets more.

### Generic illustration

$\delta_1=0.9$, $\delta_2=0.8$.

- $x^*=\frac{1-0.8}{1-0.72}=\frac{0.2}{0.28}=\frac57\approx0.714$; player 2 gets $\frac27\approx0.286$.
- $y^*=\frac{1-0.9}{0.28}=\frac{0.1}{0.28}=\frac5{14}\approx0.357$: if player 2 proposed first she would get only $0.357$.
- Check equation 1: $1-\delta_2y^*=1-0.8\cdot\frac5{14}=1-\frac4{14}=\frac{10}{14}=\frac57$. ✓
- Common $\delta=0.8$: $x^*=1/1.8\approx0.556$, the $T\to\infty$ limit of the finite table above.
- Rates $r_1=0.05$, $r_2=0.15$: frequent-offer limit $x^*\to0.15/0.20=0.75$.

### Recognize it when

- "Offers alternate indefinitely", "no deadline", "the game continues until agreement".
- Discount factors differ across players and the question asks who gets more.
- "What happens when the time between offers shrinks?"

### Common mistakes

- Swapping $\delta_1$ and $\delta_2$ in $x^*$: the proposer's share falls with the **responder's** patience $\delta_2$.
- Writing $x=1-\delta_1y$ (the responder's own factor belongs in front of her own future share).
- Claiming delay happens in equilibrium: with complete information agreement is immediate.
- Concluding "the first mover always gets more": with $\delta_2$ close to 1 the second mover can get more.

---

## Outside options and bargaining power

### Statement

In the strategic models, a player's share rises with:

1. **Patience**: higher own $\delta_i$, or lower discount rate $r_i$ ([[Listas/theory/concepts/C15-bargaining#Infinite alternating offers|Infinite alternating offers]]).
2. **Proposing**: the first proposer's share exceeds the responder's when discount factors are equal; in finite games, having the last word.
3. **Outside options**, under the **outside option principle**: suppose that after rejecting player 1's offer, player 2
   may quit and get $w\in[0,1)$ immediately (player 1 then gets 0). In the stationary SPE player 2's share when 1 proposes is

$$1-x=\max\Big\{\frac{\delta}{1+\delta},\ w\Big\}\qquad(\text{common }\delta).$$

   An outside option matters only if it beats what the player gets inside the bargaining; when it does, she gets
   **exactly** $w$, not more.
4. **Disagreement (inside) payoffs** that accrue while bargaining continues shift the threat point of the Nash
   bargaining solution ([[Listas/theory/concepts/C15-bargaining#Nash bargaining solution|Nash bargaining solution]]).

### Intuition

An outside option is a threat to leave. It is credible only if leaving beats continuing to bargain. If it is
credible, the proposer simply matches it; giving more would be a gift. If it is not credible, it changes nothing,
because the responder would never use it.

### Derivation

Common $\delta$; $x$ = player 1's share when 1 proposes, $y$ = player 2's share when 2 proposes.

1. Responding to 1's offer, player 2 compares accepting $1-x$ with the better of waiting ($\delta y$) and quitting ($w$).
   Player 1 offers the least that is accepted: $1-x=\max\{\delta y,\,w\}$.
2. Responding to 2's offer, player 1 (no outside option) accepts iff she gets at least $\delta x$: $1-y=\delta x$, so $y=1-\delta x$.
3. **Case 1: $w\le\delta y$.** Then $1-x=\delta y$ and the system is the Rubinstein one: $x=y=\frac1{1+\delta}$. The case
   holds iff $w\le\delta\cdot\frac1{1+\delta}=\frac{\delta}{1+\delta}$ ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]).
4. **Case 2: $w>\delta y$.** Then $1-x=w$, so $x=1-w$, and $y=1-\delta(1-w)$. Check the case condition:
   $w>\delta\big(1-\delta+\delta w\big)=\delta-\delta^2+\delta^2w$. Subtract $\delta^2w$: $w(1-\delta^2)>\delta(1-\delta)$. Divide by
   $1-\delta^2=(1-\delta)(1+\delta)>0$: $w>\frac{\delta}{1+\delta}$. So Case 2 holds exactly when Case 1 fails.
5. Combine: player 2's share when 1 proposes is $\frac{\delta}{1+\delta}$ if $w\le\frac{\delta}{1+\delta}$ and $w$ otherwise, i.e. the maximum of the two.

Outside options in the ultimatum game: the same logic in one line, the proposer offers $\max\{0,d_2\}$
([[Listas/theory/concepts/C15-bargaining#Ultimatum game|Ultimatum game]]).

### Generic illustration

$\delta=0.8$: inside share of the responder $0.8/1.8\approx0.444$.

- $w=0.3$: $0.3<0.444$, the option is irrelevant; player 2 gets $0.444$, player 1 $0.556$.
- $w=0.6$: $0.6>0.444$, player 2 gets exactly $0.6$, player 1 gets $0.4$. Check Case 2: $y=1-0.8\cdot0.4=0.68$,
  $\delta y=0.544<0.6$. ✓
- Raising $w$ from 0.3 to 0.4 changes nothing; raising it from 0.6 to 0.7 transfers 0.1 one for one.

### Recognize it when

- "Player 2 can walk away and take a job / sell to another buyer worth $w$."
- "Which factors give a player bargaining power?"
- A question contrasting threats to leave with costs of delay.

### Common mistakes

- Adding the outside option to the Rubinstein share, or splitting the surplus above it, in a model where quitting ends the game (that is the Nash threat-point reading, a different model).
- Ignoring the credibility test: an outside option below the inside share has no effect.
- Treating patience and proposing order as the same source of power: proposing order vanishes with frequent offers, patience does not.

---

## Nash bargaining solution

### Statement

Two players choose a utility pair $(u_1,u_2)$ from a feasible set $U$ (convex, closed, bounded). If they fail to agree
they get the **disagreement (threat) point** $d=(d_1,d_2)$. The **Nash bargaining solution** is

$$\max_{(u_1,u_2)\in U,\ u_i\ge d_i}\ (u_1-d_1)(u_2-d_2).$$

It is the unique rule satisfying Pareto efficiency, symmetry, invariance to positive affine rescaling of each
player's utility, and independence of irrelevant alternatives. The **generalized** solution with bargaining power
$\beta\in(0,1)$ maximizes $(u_1-d_1)^\beta(u_2-d_2)^{1-\beta}$. For a surplus of size $S$ with linear utilities
($u_1+u_2=S$) and $d_1+d_2\le S$:

$$u_1=d_1+\beta\,(S-d_1-d_2),\qquad u_2=d_2+(1-\beta)(S-d_1-d_2).$$

Each player gets her disagreement payoff plus her power share of the **net** surplus. Symmetric case: $\beta=\tfrac12$.
Strategic foundation: Rubinstein with frequent offers gives the generalized solution with $d=(0,0)$ and
$\beta=\frac{r_2}{r_1+r_2}$ ([[Listas/theory/concepts/C15-bargaining#Infinite alternating offers|Infinite alternating offers]]; Tadelis Remark, p. 229).

### Intuition

The product of gains is large only when both gains are large, so it pushes toward splitting the net surplus. A player
with a better fallback has more to lose from agreeing to little, and the solution rewards her one for one in the
fallback. The exponent $\beta$ tilts the split toward the stronger bargainer.

### Derivation

**Symmetric, linear frontier.** Substitute $u_2=S-u_1$; maximize $f(u_1)=(u_1-d_1)(S-u_1-d_2)$.

1. Product rule ([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]): $f'(u_1)=1\cdot(S-u_1-d_2)+(u_1-d_1)\cdot(-1)$.
2. FOC ([[Listas/theory/math/M02-optimization#First-order condition|M02]]): $S-u_1-d_2-u_1+d_1=0$, so $2u_1=S+d_1-d_2$.
3. Divide by 2: $u_1=\frac{S+d_1-d_2}{2}=d_1+\frac{S-d_1-d_2}{2}$ (add and subtract $d_1$).
4. SOC: $f''=-2<0$, a maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).

**Generalized.** $f(u_1)=A^\beta B^{1-\beta}$ with $A=u_1-d_1>0$, $B=S-d_2-u_1>0$; note $A'=1$, $B'=-1$.

1. Product rule with the power and chain rules (the power rule holds for real exponents; [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]]):
   $f'=\beta A^{\beta-1}B^{1-\beta}-(1-\beta)A^\beta B^{-\beta}$.
2. Factor the positive quantity $A^{\beta-1}B^{-\beta}$: $f'=A^{\beta-1}B^{-\beta}\big[\beta B-(1-\beta)A\big]$.
3. FOC: the bracket is zero: $\beta(S-d_2-u_1)=(1-\beta)(u_1-d_1)$.
4. Expand: $\beta S-\beta d_2-\beta u_1=u_1-d_1-\beta u_1+\beta d_1$.
5. Add $\beta u_1$ to both sides: $\beta S-\beta d_2=u_1-d_1+\beta d_1$.
6. Solve: $u_1=d_1+\beta S-\beta d_1-\beta d_2=d_1+\beta(S-d_1-d_2)$.
7. Sign check: the bracket $\beta B-(1-\beta)A$ falls as $u_1$ rises ($A$ up, $B$ down), so $f'>0$ to the left and
   $f'<0$ to the right of the solution: a maximum.

**Non-linear frontier.** If player 2 is risk averse with $u_2=\sqrt{y}$ over money $y$, the surplus is 1 split as
$(x,1-x)$ in money, $d=(0,0)$: maximize $g(x)=x(1-x)^{1/2}$.

1. Product and chain rules: $g'(x)=(1-x)^{1/2}+x\cdot\tfrac12(1-x)^{-1/2}\cdot(-1)$.
2. Multiply by $2(1-x)^{1/2}>0$ (keeps the sign): $2(1-x)-x=0$.
3. Solve: $2-3x=0$, $x=\tfrac23$. The risk-averse player receives $\tfrac13$ of the money: risk aversion is a source of weakness.

### Generic illustration

Surplus $S=10$, $d_1=2$, $d_2=1$, net surplus $7$.

- Symmetric: $u_1=2+3.5=5.5$, $u_2=1+3.5=4.5$. Product of gains $3.5\cdot3.5=12.25$; a neighbor such as $(6,4)$ gives $4\cdot3=12<12.25$.
- $\beta=0.3$: $u_1=2+2.1=4.1$, $u_2=1+4.9=5.9$.
- Raising $d_1$ by 1 (to 3) with $\beta=\tfrac12$: $u_1=3+3=6$: player 1 gains only half of the improvement in her fallback, because the net surplus shrinks by 1.

### Recognize it when

- "Nash bargaining", "threat point", "disagreement payoffs", "split the surplus according to bargaining power $\beta$".
- A cooperative, axiomatic question with no protocol of offers.
- A strategic model with frequent offers whose answer is to be compared with an axiomatic split.

### Common mistakes

- Maximizing $u_1u_2$ instead of the product of **gains** $(u_1-d_1)(u_2-d_2)$.
- Splitting the whole surplus $S$ instead of the net surplus $S-d_1-d_2$.
- Putting an outside option that ends the game into $d$ when the strategic model treats it as a constraint ([[Listas/theory/concepts/C15-bargaining#Outside options and bargaining power|Outside options and bargaining power]]).
- Forgetting the constraint $u_i\ge d_i$: if $d_1+d_2>S$ there is no agreement.

---

## Multilateral bargaining

### Statement

**Closed-rule legislative bargaining** (Baron–Ferejohn; Tadelis §11.4.1, p. 230). $N$ members ($N$ odd) divide a budget of 1.
Each round a proposer is drawn at random, each member with probability $\frac1N$. She proposes a division; it is voted
up or down with no amendments; it passes with a simple majority of $\frac{N+1}{2}$ votes (the proposer included). If it fails,
a new round starts and payoffs are discounted by $\delta\in(0,1)$. In the stationary symmetric SPE:

- each member's expected value at the start of a round is $\frac1N$;
- the proposer offers $\frac{\delta}{N}$ to $\frac{N-1}{2}$ other members, chosen at random, and $0$ to the rest; they accept;
- the proposer keeps $k=1-\delta\,\dfrac{N-1}{2N}$, and the proposal passes in the first round.

**Open rule** (§11.4.2, p. 232): proposals can be amended before the vote, which weakens the proposer; the derivation is in
[[Notas/L04/L04-08-legislative-bargaining|L04 · legislative bargaining]] §3–4.

**Unanimity with three or more players**: the Rubinstein uniqueness result does not extend; with patient enough players
many divisions can be SPE outcomes (Shaked's example), unless strategies are required to be stationary.

### Intuition

A majority rule lets the proposer ignore almost half the members; votes are bought at the cheapest price, which is a
member's discounted value of starting over. Since starting over gives each member only an equal chance of proposing next
time, that value is small, and the proposer keeps most of the budget.

### Derivation

Stationarity: let $v$ be each member's expected payoff at the start of any round (before the proposer is drawn), the
same for all members by symmetry.

1. **Acceptance.** A member offered $z$ votes yes iff $z\ge\delta v$ (rejecting leads to a new round, worth $v$ one round later).
2. **Proposer's offer.** She needs $\frac{N-1}{2}$ yes votes besides her own; each costs at least $\delta v$; offering more, or to more
   members, wastes budget. She offers exactly $\delta v$ to $\frac{N-1}{2}$ members and keeps $k=1-\frac{N-1}{2}\,\delta v$.
3. **The value $v$.** Agreement is immediate and the budget is fully allocated, so the members' expected payoffs add up to 1;
   by symmetry each is $v=\frac1N$.
4. **Check by direct computation.** A member is the proposer with probability $\frac1N$ (gets $k$); otherwise, with probability
   $\frac{N-1}{N}$, she is included with probability $\frac{(N-1)/2}{N-1}=\frac12$ (gets $\frac{\delta}{N}$). So
   $v=\frac1Nk+\frac{N-1}{N}\cdot\frac12\cdot\frac{\delta}{N}=\frac1N\Big[k+\frac{\delta(N-1)}{2N}\Big]=\frac1N\cdot1$, using $k=1-\frac{\delta(N-1)}{2N}$ ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
5. **Proposer's share.** Substitute $v=\frac1N$ into step 2: $k=1-\delta\frac{N-1}{2N}$.
6. **Limits.** As $N\to\infty$, $\frac{N-1}{2N}\to\frac12$, so $k\to1-\frac{\delta}{2}$; as $\delta\to1$ with $N$ fixed, $k\to\frac{N+1}{2N}$, still above
   $\frac1N$: proposal power persists even with full patience.

### Generic illustration

$N=5$, $\delta=0.8$: each coalition partner receives $\frac{0.8}{5}=0.16$; the proposer keeps $1-2\cdot0.16=0.68$; the two
excluded members get $0$. Check: $v=\frac15\cdot0.68+\frac45\cdot\frac12\cdot0.16=0.136+0.064=0.2=\frac15$. ✓

### Recognize it when

- More than two parties dividing a budget by majority vote, a committee or legislature, "closed rule", "agenda setter".
- "How much does the proposer keep?", "how many members are included in the coalition?"

### Common mistakes

- Paying coalition partners $\frac1N$ instead of the **discounted** continuation value $\frac{\delta}{N}$.
- Including more members than the $\frac{N-1}{2}$ needed (the proposer's own vote counts).
- Applying the two-player Rubinstein formula to unanimity bargaining with three or more players.

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Ultimatum game

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.2 Why do proposers share?|C6.2 Why do proposers share?]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 2|Question 2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]

### Finite alternating offers

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.3 Rejecting 35 to ask for 30|C6.3 Rejecting 35 to ask for 30]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 4|Question 4]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]

### Infinite alternating offers

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.1 What three results say, and what they do not|C6.1 What three results say, and what they do not]]
- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 12|Question 12]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]

### Outside options and bargaining power

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.3 Rejecting 35 to ask for 30|C6.3 Rejecting 35 to ask for 30]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]]

### Nash bargaining solution

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]

### Multilateral bargaining

- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]
<!-- used-in:end -->
