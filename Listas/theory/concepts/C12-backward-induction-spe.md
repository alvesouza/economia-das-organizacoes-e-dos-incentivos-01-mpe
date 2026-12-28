---
tags: [theory, concept]
date: 2026-12-05
---

# Backward induction and subgame perfection

When players move one after another and each later mover sees what was done before, a Nash
equilibrium can rest on promises or threats that the player making them would never carry out
if the moment came. Backward induction and subgame perfection remove those equilibria: they
require every player's plan to be optimal **at every point where the player might have to move**,
including points the equilibrium never reaches. Reach for this note whenever a statement says
"first … then, having observed …", asks for "the subgame-perfect equilibrium", asks whether a
threat or promise is credible, or asks you to compare the Nash equilibria of a tree with the ones
that survive sequential rationality.

**Prerequisites:** [[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|C11 · game trees and information sets]] · [[Listas/theory/concepts/C11-extensive-form#Perfect and imperfect information|C11 · perfect and imperfect information]] · [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as complete contingent plans]] · [[Listas/theory/concepts/C11-extensive-form#From tree to normal form|C11 · from tree to normal form]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash equilibrium]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · finding pure equilibria]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · maximizing over a finite set]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · first-order condition]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]]

**Lecture notes:** [[Notas/L03/L03-04-sequential-rationality-backward-induction|L03 · sequential rationality and backward induction]] · [[Notas/L03/L03-05-subgame-perfection|L03 · subgame perfection]] · [[Notas/L03/L03-06-credibility-entry-commitment|L03 · credibility, entry and commitment]] · [[Notas/L03/L03-07-stackelberg|L03 · Stackelberg]] (§3–4: equilibrium vs outcome, Nash equilibria that are not subgame perfect)

**Books:** Tadelis Ch. 8, §8.1 Sequential Rationality and Backward Induction (p. 152), §8.2 Subgame-Perfect Nash Equilibrium: Concept (p. 153), §8.3 Subgame-Perfect Nash Equilibrium: Examples (p. 159) · Gibbons §2.1.A Theory: Backwards Induction (p. 57), §2.4.B Subgame-Perfect Nash Equilibrium (p. 122) · MWG §9.B Sequential Rationality, Backward Induction, and Subgame Perfection (p. 268).

---

## Backward induction

### Statement

Take a **finite game of perfect information**: a finite tree in which every information set is a
single node and Nature does not move ([[Listas/theory/concepts/C11-extensive-form#Perfect and imperfect information|C11]]).
Write $Z$ for the set of terminal nodes and $v_i(z)$ for player $i$'s payoff at $z\in Z$.

**Backward induction** is the procedure:

1. Take a decision node $x$ all of whose immediate successors are terminal. The player who moves
   at $x$ picks an action that maximizes her own payoff among those successors.
2. Replace $x$ by a terminal node carrying the payoff vector of the chosen successor.
3. Repeat until the root has been replaced.

The actions chosen at **every** decision node, collected player by player, form a strategy profile
$s^{BI}$: a complete contingent plan for each player.

**Sequential rationality** (Tadelis Def. 8.1, p. 152): a profile is sequentially rational if each
player's strategy is a best response to the others' strategies **at each of her information sets**,
not only at those reached in play.

**Zermelo's theorem** (Tadelis Prop. 8.1 and Cor. 8.1, p. 153; MWG Prop. 9.B.1): every finite game of
perfect information has a backward-induction solution; it is sequentially rational and is a
pure-strategy Nash equilibrium. If no player has the same payoff at two different terminal nodes,
the solution is unique.

### Intuition

The last mover has no one left to anticipate, so her choice is a plain maximization. Once her choice
is known, the player before her faces a plain maximization too, and so on up the tree. Each player
is treated as rational at every node, whether or not play actually gets there, which is exactly
what rules out threats a player would not carry out.

### Derivation

Why the procedure gives a Nash equilibrium. Let $s^{BI}$ be the output and fix a player $i$ and any
alternative strategy $s_i'$.

1. Order the decision nodes of $i$ by their distance from the end of the tree. Call a node's
   **depth** the largest number of moves between it and a terminal node.
2. Claim: at every node $x$ of depth $k$, following $s^{BI}$ from $x$ on gives every mover at $x$ a
   payoff at least as high as any other continuation from $x$, holding the others' backward-induction
   choices fixed. Proof by induction on $k$.
3. Depth 1: the mover at $x$ chose the best terminal successor (step 1 of the procedure), which is a
   maximization over a finite set ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite set]]).
4. Depth $k+1$: each successor $y$ of $x$ has depth at most $k$, so by the induction hypothesis the
   value reached from $y$ under $s^{BI}$ is the payoff written on $y$ after its replacement. The mover
   at $x$ chose the successor with the highest such payoff (step 1 applied to the reduced tree).
   Any other continuation either picks a worse successor at $x$ or deviates later, and by the
   hypothesis a later deviation by the same player does not raise her payoff.
5. At the root (largest depth) the claim says no strategy $s_i'$ gives $i$ more than $s_i^{BI}$ against
   $s_{-i}^{BI}$. That is the definition of a Nash equilibrium ([[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]]).

Why uniqueness needs "no ties". The only freedom in the procedure is at step 1, when two successors
give the mover the same payoff. If no player is indifferent between two terminal nodes, every step-1
choice is forced, so the output is unique. With a tie, **each** way of breaking it is a separate
backward-induction solution: carry every branch forward.

### Generic illustration

Player 1 moves at the root, choosing $L$ or $R$.

- After $L$, player 2 chooses $\ell$ or $r$.
  - $\ell$ ends the game with payoffs $(2,1)$.
  - $r$ gives the move back to player 1, who chooses $u$, ending at $(4,0)$, or $d$, ending at $(1,3)$.
- After $R$, player 2 chooses $m$, ending at $(1,2)$, or $n$, ending at $(3,1)$.

Payoffs are listed (player 1, player 2).

1. Deepest node: player 1 after $(L,r)$. Compare $u\mapsto4$ with $d\mapsto1$: $4>1$, choose $u$.
   Replace the node by $(4,0)$.
2. Player 2 after $L$: compare $\ell\mapsto1$ with $r\mapsto0$ (the value just computed): $1>0$, choose
   $\ell$. Replace by $(2,1)$.
3. Player 2 after $R$: compare $m\mapsto2$ with $n\mapsto1$: choose $m$. Replace by $(1,2)$.
4. Root: player 1 compares $L\mapsto2$ with $R\mapsto1$: choose $L$.

Backward-induction profile: player 1 plays $(L,u)$ (root, node after $(L,r)$); player 2 plays
$(\ell,m)$ (node after $L$, node after $R$). Outcome: $L$ then $\ell$, payoffs $(2,1)$.

Notice two things. Player 1's plan includes $u$ at a node that is never reached, and player 2's plan
includes $m$ after $R$, which is never reached either; both are part of the equilibrium. And player 1
would love the payoff $4$, but player 2 sees that reaching it means $0$ for her and cuts it off with $\ell$.

### Recognize it when

- Moves are sequential, each mover observes all earlier moves, and the tree is finite.
- The statement asks for "the backward-induction solution", "the subgame-perfect equilibrium of
  this perfect-information game", or "what will happen" in a sequential story.
- A payoff table is given at terminal nodes and nobody moves simultaneously.

### Common mistakes

- Reporting only the path ($L$, $\ell$) instead of a full strategy for each player, including the
  actions at unreached nodes.
- Comparing the wrong player's payoffs at a node (always use the payoff of the player who moves there).
- Breaking a tie silently: a tie gives several solutions, each to be followed.
- Applying the procedure across an information set with more than one node: there the mover does not
  know which successor she is at, and the procedure is undefined (use the next two sections).

---

## Subgames

### Statement

**Proper subgame** (Tadelis Def. 8.2, pp. 154–155; MWG Def. 9.B.1): a node $x$ together with all its
successors forms a proper subgame if

1. $x$ is a singleton information set (the mover at $x$ knows she is at $x$), and
2. every information set that contains a successor of $x$ contains **only** successors of $x$ (no
   information set is cut in two by the boundary of the subgame).

The whole game, starting at the root, is always a proper subgame. In a game of perfect information
every decision node starts a proper subgame, because condition 2 holds trivially.

### Intuition

A subgame is a piece of the tree that can be played as a game on its own: everyone in it knows the
piece has been reached and nobody inside it confuses a node in the piece with a node outside it.
Pieces that fail the test cannot be "solved on their own" because a player's information there
depends on what happened outside.

### Derivation

A procedure to list all proper subgames.

1. List the decision nodes.
2. Drop every node that belongs to an information set with two or more nodes (condition 1 fails).
3. For each remaining node $x$, list the information sets that contain successors of $x$. If one of
   them also contains a node that is not a successor of $x$, drop $x$ (condition 2 fails).
4. The surviving nodes are exactly the roots of the proper subgames.

Two consequences used constantly:

- A simultaneous-move stage inside a tree (the second player in the stage does not see the first
  player's action) never starts a subgame at the second player's nodes, but the node where the
  stage begins does start one, if the stage's information sets are all contained below it.
- If an information set contains nodes on two different branches leaving a node $y$, then no node
  strictly between $y$ and that information set starts a subgame (the set would be cut in two). When
  $y$ is the root, the subgames on those branches can only start below the information set.

### Generic illustration

Player 1 first chooses $Out$ (payoffs $(2,2)$) or $In$. After $In$, player 1 chooses $U$ or $D$ and
player 2 chooses $l$ or $r$ **without seeing** player 1's choice:

| | $l$ | $r$ |
|---|---|---|
| $U$ | $4,1$ | $0,0$ |
| $D$ | $0,0$ | $1,3$ |

Decision nodes: the root (player 1), the node after $In$ (player 1), and player 2's two nodes after
$(In,U)$ and $(In,D)$, which form a single information set.

1. Player 2's nodes: both belong to a two-node information set, so neither starts a subgame.
2. Node after $In$: it is a singleton. Its successors are player 2's two nodes, and their information
   set contains nothing else. Both conditions hold: a proper subgame.
3. Root: always a proper subgame.

So the game has two proper subgames: the whole game and the simultaneous game after $In$.

### Recognize it when

- The statement asks "how many subgames" or "list the subgames".
- A tree mixes sequential moves with a stage where someone moves without observing (a dashed line
  or an oval around nodes).
- You need to know where subgame perfection can bite before solving.

### Common mistakes

- Starting a subgame at a node inside a multi-node information set.
- Forgetting to count the whole game.
- Calling the continuation after an information set a subgame when the set has several nodes; that
  continuation is not a game on its own (it needs beliefs: [[Listas/theory/concepts/C23-pbe#Why subgame perfection is not enough|C23]]).

---

## Subgame-perfect equilibrium

### Statement

**Subgame-perfect (Nash) equilibrium** (Tadelis Def. 8.3, p. 157; MWG Def. 9.B.2): a profile $\sigma^*$ of
(possibly behavioral) strategies is an SPE if, for **every** proper subgame, the restriction of
$\sigma^*$ to that subgame is a Nash equilibrium of the subgame.

Facts:

- Every SPE is a Nash equilibrium, since the whole game is a subgame.
- In finite games of perfect information, the SPE are exactly the backward-induction profiles
  (Tadelis p. 158).
- Every finite game has at least one SPE, possibly in mixed strategies, because every subgame is a
  finite game and has a Nash equilibrium ([[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10 · existence]]).

### Intuition

Subgame perfection is backward induction made to work when some moves are simultaneous: instead of
solving the last *node*, solve the last *subgame*, by Nash equilibrium. The equilibrium then
prescribes play that is self-enforcing in every part of the tree that is a game in its own right.

### Derivation

**Generalized backward induction** (Tadelis p. 158; MWG Prop. 9.B.3).

1. Find the proper subgames that contain no other proper subgame (the "smallest" ones).
2. Find **all** Nash equilibria of each, pure and mixed ([[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05]], [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10]]).
3. Pick one equilibrium per smallest subgame and replace the subgame by a terminal node carrying the
   equilibrium payoffs.
4. Repeat on the reduced tree until the root is replaced.
5. Every combination of choices in step 3 gives one SPE: branch over all of them.

Why the output is an SPE: by construction its restriction to each smallest subgame is a Nash
equilibrium of that subgame; at the next level up, the reduced subgame's equilibrium is a best
response given the continuation payoffs, and those payoffs are exactly what the continuation play
delivers, so the restriction to the larger subgame is a Nash equilibrium as well; induct up to the
root.

### Generic illustration

Continue the game of the previous section.

1. Smallest subgame: the simultaneous game after $In$. Its Nash equilibria:
   - $(U,l)$: player 1 gets $4\ge0$ from switching to $D$; player 2 gets $1\ge0$ from switching to $r$.
     Payoffs $(4,1)$.
   - $(D,r)$: player 1 gets $1\ge0$; player 2 gets $3\ge0$. Payoffs $(1,3)$.
   - A mixed equilibrium. Let player 1 play $U$ with probability $p$ and player 2 play $l$ with
     probability $q$. Player 2 indifferent ([[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10]]):
     payoff of $l$ is $1\cdot p+0\cdot(1-p)=p$, payoff of $r$ is $0\cdot p+3(1-p)=3-3p$. Set equal:
     $p=3-3p$; add $3p$ to both sides: $4p=3$; divide by $4$: $p=\tfrac34$
     ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
     Player 1 indifferent: $U$ pays $4q$, $D$ pays $1-q$; $4q=1-q$, so $5q=1$, $q=\tfrac15$.
     Player 1's payoff is $4q=\tfrac45$; player 2's is $p=\tfrac34$.
2. Replace and solve the root, one branch per subgame equilibrium:
   - With $(U,l)$: $In\mapsto4>2\mapsto Out$. Choose $In$. SPE: $\big((In,U),\,l\big)$.
   - With $(D,r)$: $In\mapsto1<2$. Choose $Out$. SPE: $\big((Out,D),\,r\big)$.
   - With the mixed one: $In\mapsto\tfrac45<2$. Choose $Out$. SPE: $\big((Out,\ U\text{ w.p. }\tfrac34),\ l\text{ w.p. }\tfrac15\big)$.

Three SPE. Contrast: $\big((Out,U),\,r\big)$ is a Nash equilibrium of the whole game (player 1 gets 2;
$(In,U)$ against $r$ gives 0 and $(In,D)$ gives 1, both below 2; player 2's choice is never reached),
but it is **not** an SPE: in the subgame, $(U,r)$ is not a Nash equilibrium because player 1 would
switch to $D$ ($1>0$).

### Recognize it when

- The tree has a simultaneous stage after a sequential move (or the reverse).
- The question asks for "all SPE" and the subgame has several equilibria.
- "Is this Nash equilibrium subgame perfect?": check the restriction to each proper subgame.

### Common mistakes

- Dropping the mixed equilibrium of a subgame (it often yields its own SPE).
- Writing an SPE as an outcome ("$In$, then $(U,l)$") rather than full strategies with the actions
  at every node, including after $Out$-type branches that are not taken.
- Checking only the subgames on the equilibrium path.
- Treating a two-node information set as if it began a subgame.

---

## Nash equilibria with non-credible threats

### Statement

A Nash equilibrium only requires each player's strategy to be a best response **along the path of
play**: at information sets reached with probability zero, any action is a best response, since it
never affects the payoff (Tadelis Def. 7.8, p. 146). A **threat** is an action prescribed off the
path that deters another player from going there. A threat is **credible** if carrying it out would
be optimal for the threatener once the off-path point is reached, i.e. if it is part of a Nash
equilibrium of the subgame it starts. SPE keeps only equilibria whose threats are credible.

### Intuition

"If you enter, I will start a price war" is free to say and costs nothing as long as nobody enters.
If, after entry, the price war would hurt the incumbent more than accommodating, a rational entrant
does not believe the statement. Nash equilibrium cannot see this because it never evaluates the
threat at the point where it must be carried out; subgame perfection does.

### Derivation

The entry game. An entrant ($E$) chooses $Out$ or $In$. After $In$, the incumbent ($I$) chooses $F$
(fight) or $A$ (accommodate). Payoffs (entrant, incumbent):

- $Out$: $(0,M)$;
- $(In,F)$: $(-f,W)$;
- $(In,A)$: $(a,\bar A)$;

with $a>0>-f$ (entry pays only if accommodated) and $M>\bar A>W$ (monopoly beats sharing, sharing beats
fighting).

**Normal form** ([[Listas/theory/concepts/C11-extensive-form#From tree to normal form|C11]]): each player has two strategies.

| | $F$ | $A$ |
|---|---|---|
| $Out$ | $0,M$ | $0,M$ |
| $In$ | $-f,W$ | $a,\bar A$ |

**Nash equilibria**, cell by cell:

1. $(Out,F)$: entrant compares $0$ with $-f$: $0>-f$, no gain. Incumbent compares $M$ with $M$: no
   gain. **Nash equilibrium.**
2. $(Out,A)$: entrant compares $0$ with $a$: $a>0$, deviates. Not an equilibrium.
3. $(In,F)$: incumbent compares $W$ with $\bar A$: $\bar A>W$, deviates. Not an equilibrium.
4. $(In,A)$: entrant $a>0$, incumbent $\bar A>W$. **Nash equilibrium.**

**Backward induction**: at the incumbent's node, $\bar A>W$, so $A$. At the root, $In\mapsto a>0$, so
$In$. Unique SPE: $(In,A)$.

$(Out,F)$ survives Nash only because $F$ sits off the path: the incumbent is indifferent at the
root's outcome, so "fight" costs nothing there. In the subgame after $In$, $F$ is not a best
response. The threat is not credible.

### Generic illustration

Take $M=8$, $\bar A=4$, $W=2$, $a=3$, $f=1$. Normal-form cells: $Out$ row $(0,8),(0,8)$; $In$ row
$(-1,2),(3,4)$. Nash equilibria $(Out,F)$ and $(In,A)$. SPE: $(In,A)$, payoffs $(3,4)$. The incumbent
would prefer $(Out,F)$ with $8$, but cannot get there by announcement. How it can get there by
**changing its own payoffs** first is the subject of
[[Listas/theory/concepts/C13-commitment-stackelberg#Entry deterrence and credible commitment|C13 · entry deterrence and credible commitment]].

Continuous version: in a leader-follower quantity game, "follower floods the market unless the
leader produces little" supports a Nash equilibrium with any leader quantity, but flooding is not a
best response after the leader produces more ([[Notas/L03/L03-07-stackelberg|L03 Stackelberg]] §4).

### Recognize it when

- The statement asks for "all Nash equilibria" and then "which are subgame perfect".
- A strategy contains a punishment, war, rejection or refusal that would hurt the player who carries
  it out.
- Words such as "threatens", "promises", "announces", "credible".

### Common mistakes

- Ruling out $(Out,F)$ as a Nash equilibrium because "fighting is irrational": in the normal form the
  incumbent's $F$ is a best response to $Out$.
- Thinking non-credibility means elimination of weakly dominated strategies. Here $F$ is weakly
  dominated and deleting it gives the SPE, but in longer trees the two procedures differ.
- Forgetting that a threat can be made credible by a prior move that changes the threatener's
  payoffs (commitment), not by words.

---

## Continuous actions in sequential games

### Statement

Two players, two stages (Gibbons §2.1.A, p. 57). Player 1 chooses $a_1\in A_1\subseteq\mathbb R$; player 2
observes $a_1$ and chooses $a_2\in A_2\subseteq\mathbb R$; payoffs $u_1(a_1,a_2)$, $u_2(a_1,a_2)$.

1. For each $a_1$, player 2's best response is $R_2(a_1)=\arg\max_{a_2\in A_2}u_2(a_1,a_2)$, assumed unique.
2. Player 1 solves $\max_{a_1\in A_1}u_1\big(a_1,R_2(a_1)\big)$, with solution $a_1^*$.
3. The SPE is $\big(a_1^*,\,R_2(\cdot)\big)$: player 2's strategy is the **whole function** $R_2$, one action
   for every $a_1$ she might observe. The **outcome** is $\big(a_1^*,R_2(a_1^*)\big)$ (Gibbons pp. 125–126).

When $u_1(\cdot,R_2(\cdot))$ is differentiable and $a_1^*$ is interior, it satisfies

$$\frac{d}{da_1}u_1\big(a_1,R_2(a_1)\big)=\underbrace{\frac{\partial u_1}{\partial a_1}}_{\text{direct effect}}+\underbrace{\frac{\partial u_1}{\partial a_2}\,R_2'(a_1)}_{\text{strategic effect}}=0 .$$

### Intuition

With a continuum of actions you cannot draw the last mover's node for every $a_1$, so you solve it
once as a function. The first mover then optimizes knowing that moving $a_1$ moves the follower too;
the strategic effect is exactly what a simultaneous mover ignores.

### Derivation

1. **Follower.** Fix $a_1$. Maximize $u_2(a_1,a_2)$ over $a_2$ holding $a_1$ fixed
   ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · holding others fixed]]):
   set $\partial u_2/\partial a_2=0$ ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]], [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]),
   check $\partial^2u_2/\partial a_2^2<0$ ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]),
   and check corners if $A_2$ is bounded ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).
   Solving the FOC for $a_2$ gives $R_2(a_1)$.
2. **Substitute.** Define the leader's reduced payoff $U_1(a_1)=u_1(a_1,R_2(a_1))$.
3. **Leader.** Differentiate $U_1$: by the chain rule for a function of two arguments, each of which
   depends on $a_1$, $U_1'(a_1)=\partial u_1/\partial a_1\cdot1+\partial u_1/\partial a_2\cdot R_2'(a_1)$
   ([[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]]). Set $U_1'=0$, check $U_1''<0$ and corners.
4. **Write the SPE** as $(a_1^*,R_2(\cdot))$ and the outcome as $(a_1^*,R_2(a_1^*))$.

### Generic illustration

A principal (player 1) posts a piece rate $w\in[0,8]$; an agent (player 2) observes $w$ and chooses
effort $e\ge0$. Each unit of effort produces one unit of output worth $8$ to the principal.
Payoffs: $u_1=(8-w)e$, $u_2=we-\tfrac12e^2$.

1. Agent. $\partial u_2/\partial e=w-e$ (power rule on $\tfrac12e^2$: derivative $e$; derivative of $we$
   in $e$ is $w$; [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]). Set $w-e=0$: $e=w$.
   Second derivative $-1<0$: a maximum. Since $w\ge0$, $e=w\ge0$ respects the constraint. So $R_2(w)=w$.
2. Substitute: $U_1(w)=(8-w)w$. Expand: $U_1(w)=8w-w^2$.
3. Leader. $U_1'(w)=8-2w$ (power rule). Set $8-2w=0$: add $2w$, $8=2w$; divide by 2, $w^*=4$.
   $U_1''=-2<0$: a maximum; $4\in[0,8]$, interior.
4. SPE: $\big(w^*=4,\ e(w)=w\text{ for every }w\big)$. Outcome $w=4$, $e=4$; payoffs
   $u_1=(8-4)\cdot4=16$, $u_2=4\cdot4-\tfrac12\cdot16=8$.

Decomposition at $w=4$: direct effect $\partial u_1/\partial w=-e=-4$ (a higher rate costs the principal
on every unit), strategic effect $\partial u_1/\partial e\cdot R_2'=(8-w)\cdot1=4$ (a higher rate buys more
effort). They cancel at the optimum.

Contrast with **simultaneous** moves: if the agent cannot see $w$, the principal's payoff $(8-w)e$ falls
in $w$ for any fixed $e>0$, so its best response is $w=0$; the agent's best response to $w=0$ is $e=0$.
The only equilibrium is $(0,0)$ with payoffs $(0,0)$. Observability is what lets the principal use
the strategic effect.

### Recognize it when

- A first mover chooses a number (price, quantity, wage, investment, tax) and a second mover sees it
  before choosing a number.
- "Leader and follower", "anticipating the response", "the first mover takes into account".
- The answer must give the follower's strategy as a function.

### Common mistakes

- Maximizing the leader's payoff holding $a_2$ fixed: that gives the simultaneous-move (Nash) answer,
  not the SPE.
- Reporting $a_2^*=R_2(a_1^*)$ as player 2's strategy: her strategy is $R_2(\cdot)$, defined for every $a_1$.
- Forgetting a corner in the follower's problem (for example, a negative quantity when the leader's
  choice is large): the best response is then $0$, and $R_2$ is kinked.
- Skipping the second-order condition after substitution: $U_1$ can fail to be concave even when $u_1$ is.

---

## Existence of an optimum and tie-breaking

### Statement

Backward induction needs every mover's problem to **have** a maximum and needs a rule for what the mover does when
several actions are equally good.

1. **Finite action sets:** a maximum always exists; ties are possible, and each way of breaking a tie gives a separate
   backward-induction solution (Zermelo, [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|Backward induction]]).
2. **Continuous action sets:** a continuous payoff on a closed and bounded set of actions attains a maximum (Weierstrass).
   If the set is open (e.g. $[0,1)$) or the payoff jumps, the maximum may fail to exist.
3. **Indifference and existence interact.** When a later mover is indifferent at a boundary point, only the tie-break that
   lets the earlier mover's problem have a solution can be part of an SPE. In the ultimatum game, the responder must
   **accept** the offer that leaves her exactly her rejection payoff; otherwise the proposer has no best offer
   ([[Listas/theory/concepts/C15-bargaining#Ultimatum game|C15 · ultimatum game]]).
4. **Conventions in statements** ("a firm indifferent between entering and staying out stays out", "an indifferent
   responder accepts") pick one branch in advance; with a discrete grid of size $\varepsilon$, the other branch gives an SPE
   that differs by at most $\varepsilon$.

### Intuition

"Offer as little as possible above her fallback" has no answer on a continuum: there is always a smaller amount above it.
The equilibrium resolves this by making the responder accept at the fallback itself; that tie-break is not an extra
assumption about preferences but what any SPE must contain.

### Derivation

A seller (player 1) posts a price $p\in[0,\infty)$; a buyer (player 2) with value $V>0$ observes $p$ and buys (payoffs $(p,\,V-p)$)
or not ($(0,0)$).

1. Buyer at $p<V$: buying gives $V-p>0$: buy. At $p>V$: buying gives $V-p<0$: do not buy. At $p=V$: indifferent, two cases
   ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]).
2. Case A (buy at $p=V$): the seller's payoff is $p$ for $p\le V$ and $0$ above. On the closed set $[0,V]$ the increasing
   function $p$ is maximized at $p=V$ ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · kinked function]]). An SPE: $p^*=V$, buy iff $p\le V$.
3. Case B (do not buy at $p=V$): the seller's payoff is $p$ on $[0,V)$ and $0$ elsewhere. The set $[0,V)$ has no largest
   element (for any $p<V$, $\frac{p+V}{2}$ is larger and still below $V$), so no best price exists. No SPE in this branch.
4. Hence the unique SPE is Case A. With prices on a grid of step $\varepsilon$ (and $V$ on the grid), Case B has a best price
   $V-\varepsilon$, giving a second SPE.

### Generic illustration

$V=10$, prices in whole units: two SPE, $p=10$ (buyer buys at indifference) and $p=9$ (buyer refuses at 10). With
continuous prices only $p=10$ survives. In a tree with finitely many actions where player 2 gets $3$ from both $\ell$ and $r$
and player 1's payoff differs across them, carry both branches: each tie-break is its own SPE, and player 1's
choice above may differ between them.

### Recognize it when

- A later mover is exactly indifferent at the candidate equilibrium (offers equal to the outside option, prices equal to the value, entry with zero profit).
- A continuous choice with a strict inequality in the constraint ("strictly more than").
- A statement that announces a tie-breaking rule.

### Common mistakes

- Concluding that the responder rejects at indifference, then reporting "offer slightly more" as the equilibrium: "slightly more" has no smallest value.
- Dropping a tie in a finite tree and reporting a single SPE when there are several.
- Ignoring a tie-breaking convention stated in the problem.

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Backward induction

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.1 Plans, actions and sequential rationality|C3.1 Plans, actions and sequential rationality]] · [[Listas/theory/maps/conceptual-lectures-01-09#C3.3 Chris refuses to follow|C3.3 Chris refuses to follow]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.3 Neutral offers to an unprepared UK|C4.3 Neutral offers to an unprepared UK]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.4 Talk, refunds and credibility|C4.4 Talk, refunds and credibility]] · [[Listas/theory/maps/conceptual-lectures-01-09#C6.2 Why do proposers share?|C6.2 Why do proposers share?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C6.3 Rejecting 35 to ask for 30|C6.3 Rejecting 35 to ask for 30]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 9|Question 9]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 11|Question 11]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]] · [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]] · [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 1|Question 1]] · [[Listas/theory/maps/ps-2#Question 2|Question 2]]

### Subgames

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.4 The 4:45 call that cannot be verified|C3.4 The 4:45 call that cannot be verified]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.1 What subgame perfection checks and Nash equilibrium does not|C4.1 What subgame perfection checks and Nash equilibrium does not]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 9|Question 9]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 2|Question 2]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Subgame-perfect equilibrium

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C4.1 What subgame perfection checks and Nash equilibrium does not|C4.1 What subgame perfection checks and Nash equilibrium does not]]
- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 9|Question 9]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]] · [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 2|Question 2]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]

### Nash equilibria with non-credible threats

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.1 Plans, actions and sequential rationality|C3.1 Plans, actions and sequential rationality]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.1 What subgame perfection checks and Nash equilibrium does not|C4.1 What subgame perfection checks and Nash equilibrium does not]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 9|Question 9]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 10|Question 10]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Continuous actions in sequential games

- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]]

### Existence of an optimum and tie-breaking

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.1 Plans, actions and sequential rationality|C3.1 Plans, actions and sequential rationality]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
<!-- used-in:end -->
