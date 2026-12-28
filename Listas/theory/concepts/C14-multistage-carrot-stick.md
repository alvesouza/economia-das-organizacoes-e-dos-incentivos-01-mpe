---
tags: [theory, concept]
date: 2026-12-05
---

# Multistage games and the one-stage deviation principle

Many dynamic games are a sequence of simultaneous-move games ("stages") in which everyone sees what
happened in each stage before the next one starts. This note gives the vocabulary (histories,
history-contingent strategies, discounted sums of stage payoffs), the tool that makes checking
subgame perfection practical (the one-stage deviation principle: it is enough to rule out profitable
deviations at a single history at a time), and the main application: using a choice among later-stage
equilibria as a reward ("carrot") or punishment ("stick") to support play in an earlier stage that
is not itself an equilibrium. Reach for it when a statement describes "two periods", "stage 1 …
stage 2", "after observing the first-period outcome", or asks whether a non-Nash profile can be
played in the first stage of a subgame-perfect equilibrium.

**Prerequisites:** [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as complete contingent plans]] · [[Listas/theory/concepts/C12-backward-induction-spe#Subgames|C12 · subgames]] · [[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|C12 · subgame-perfect equilibrium]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · finding pure equilibria]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|M05 · present value]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite set]]

**Lecture notes:** [[Notas/L04/L04-01-multistage-games|L04 · multistage games]] · [[Notas/L04/L04-02-carrot-and-stick|L04 · carrot and stick]] · [[Notas/L04/L04-03-one-stage-deviation|L04 · one-stage deviation]] · [[Notas/L04/L04-04-two-stage-applications|L04 · two-stage applications]] · [[Notas/L05/L05-02-two-stage-carrot-stick|L05 · two-stage carrot and stick]]

**Books:** Tadelis Ch. 9: §9.1 Preliminaries (p. 176), §9.2 Payoffs (p. 177), §9.3 Strategies and Conditional Play (p. 178), §9.4 Subgame-Perfect Equilibria (p. 180), §9.5 The One-Stage Deviation Principle (p. 184) · Gibbons §2.2.A Theory: Subgame Perfection (p. 71), §2.3.A Theory: Two-Stage Repeated Games (p. 82).

---

## Multistage games with observed actions

### Statement

A **multistage game with observed actions** (Tadelis §9.1, p. 176) is a finite sequence of stages
$t=1,\dots,T$. In stage $t$ the players $i=1,\dots,n$ choose actions $a_i^t\in A_i^t$ simultaneously; the
profile $a^t=(a_1^t,\dots,a_n^t)$ is then observed by everyone before stage $t+1$.

- A **history** at the start of stage $t$ is $h^{t-1}=(a^1,\dots,a^{t-1})$; $h^0=\varnothing$. $H^{t-1}$ is the set of such histories. If the stage game is the same every stage with action-profile set $A=A_1\times\dots\times A_n$, then $\lvert H^{t-1}\rvert=\lvert A\rvert^{t-1}$.
- A **pure strategy** for $i$ (Tadelis p. 179) assigns an action to every history:
  $s_i=\big(s_i^1,\ s_i^2(h^1),\dots,s_i^T(h^{T-1})\big)$ with $s_i^t(h^{t-1})\in A_i^t$.
- **Each history starts a proper subgame**: after $h^{t-1}$ everyone knows the past exactly, and stage $t$'s
  information sets all lie below it ([[Listas/theory/concepts/C12-backward-induction-spe#Subgames|C12 · subgames]]).
- Payoffs are a (discounted) sum of stage payoffs: see [[Listas/theory/concepts/C14-multistage-carrot-stick#Payoffs summed across stages|Payoffs summed across stages]].

### Intuition

Inside a stage, moves are simultaneous, so nothing can be solved node by node. Between stages, the
past is common knowledge, so every stage boundary is a fresh subgame. Strategies are plans that say
what to do after **every** possible past, including pasts that the plan itself never produces.

### Derivation

Counting strategies when the same stage game is played $T$ times and $i$ has $m_i=\lvert A_i\rvert$ actions.

1. Number of histories at which $i$ moves: $\sum_{t=1}^T\lvert A\rvert^{t-1}=1+\lvert A\rvert+\dots+\lvert A\rvert^{T-1}$.
2. By the finite geometric sum ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]), this is $\dfrac{\lvert A\rvert^T-1}{\lvert A\rvert-1}$.
3. A strategy picks one of $m_i$ actions at each history, independently, so $\lvert S_i\rvert=m_i^{(\lvert A\rvert^T-1)/(\lvert A\rvert-1)}$ (multiply the number of choices at each history: [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11]]).

Why each history starts a subgame: pick the node after $h^{t-1}$ where the first player of stage $t$ moves
(any order of the simultaneous moves can be drawn). It is a singleton because the history is observed.
The later players' information sets in stage $t$ group nodes that differ only in stage-$t$ actions, so
they lie below it, and so do all later information sets. Both conditions of the subgame definition hold.

### Generic illustration

Stage game used throughout this note (each player chooses $C$, $D$ or $P$):

| | $C$ | $D$ | $P$ |
|---|---|---|---|
| $C$ | $5,5$ | $0,6$ | $0,0$ |
| $D$ | $6,0$ | $3,3$ | $0,0$ |
| $P$ | $0,0$ | $0,0$ | $1,1$ |

Pure Nash equilibria of the stage game, checked cell by cell ([[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05]]):

- $(D,D)$: against $D$, $C$ pays 0, $P$ pays 0, $D$ pays 3. Equilibrium, payoff 3 each.
- $(P,P)$: against $P$, $C$ and $D$ pay 0, $P$ pays 1. Equilibrium, payoff 1 each.
- $(C,C)$ is not one: $D$ against $C$ pays $6>5$. Every other cell has someone with a profitable switch.

Played twice ($T=2$): $\lvert A\rvert=9$, so each player moves at $1+9=10$ histories with 3 actions each:
$3^{10}=59{,}049$ strategies per player. One of them: "play $C$ in stage 1; in stage 2 play $D$ if stage 1
was $(C,C)$ and $P$ after any of the other 8 histories".

### Recognize it when

- "The game is played in two (or $T$) periods; the first-period actions are observed before the second."
- A different game in each stage (investment then competition, tariffs then trade) with observed stage outcomes.
- "How many strategies does each player have?" in a repeated or staged setting.

### Common mistakes

- Writing a stage-2 action only for the history that occurs on the path: a strategy needs one for every history.
- Counting strategies as $m_i^T$ (one action per stage) instead of one action per history.
- Thinking the simultaneous moves inside a stage prevent subgames between stages.

---

## The one-stage deviation principle

### Statement

Fix a profile $s$ in a multistage game. A **one-stage deviation** for player $i$ from $s_i$ is a strategy
$\hat s_i$ that differs from $s_i$ at exactly one history $h$ (Tadelis Def. 9.1, p. 185). It is
**profitable** if, in the subgame starting at $h$, $\hat s_i$ gives $i$ a strictly higher payoff than $s_i$
against $s_{-i}$.

**One-stage deviation principle** (Tadelis Thm. 9.1, p. 185, for finite multistage games; Prop. 10.3,
p. 198, for infinitely repeated games with discounting): $s$ is a subgame-perfect equilibrium **if and only
if** no player has a profitable one-stage deviation at any history, on or off the path of play.

### Intuition

To show a strategy is optimal in every subgame you would in principle compare it with every other
strategy, including ones that deviate at many histories. The principle says that if no single change at
a single history helps, then no combination of changes helps either: any profitable multi-step
deviation would contain a last step that is itself profitable on its own.

### Derivation

**"Only if."** A one-stage deviation is a particular deviation. If $s$ is an SPE, no deviation is profitable
in any subgame, so in particular no one-stage deviation is.

**"If", finite horizon.** Suppose no profitable one-stage deviation exists, but in some subgame $G(h)$
player $i$ has a profitable deviation $s_i'$.

1. The game is finite, so $s_i'$ differs from $s_i$ at finitely many histories in $G(h)$. Among all profitable
   deviations in $G(h)$, take one with the **fewest** differences.
2. Let $h'$ be a **latest** history at which $s_i'$ differs from $s_i$ (no difference after it).
3. In the subgame $G(h')$, $s_i'$ agrees with $s_i$ everywhere except at $h'$: it is a one-stage deviation there.
   By hypothesis it is not profitable: $u_i(s_i'\mid h')\le u_i(s_i\mid h')$.
4. Build $s_i''$: equal to $s_i'$ except that from $h'$ on it follows $s_i$. By step 3, at $h'$ it does at least
   as well as $s_i'$; elsewhere it is identical. So $s_i''$ is still profitable in $G(h)$ and has one
   difference fewer than $s_i'$: contradiction with step 1. Hence no profitable deviation exists: $s$ is an SPE.

**"If", infinite horizon with discounting.** Stage payoffs bounded by $\bar u$, discount $\delta<1$.

1. Two strategies that agree in the first $N$ periods of a subgame can differ in payoff by at most
   $\sum_{t>N}\delta^{t-1}\cdot2\bar u=2\bar u\,\delta^N/(1-\delta)$ (infinite geometric sum, [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05]]).
2. If $s_i'$ gains $\varepsilon>0$ in some subgame, choose $N$ with $2\bar u\,\delta^N/(1-\delta)<\varepsilon/2$
   (possible since $\delta^N\to0$).
3. The truncated deviation "follow $s_i'$ for $N$ periods, then $s_i$" gains more than $\varepsilon/2>0$ and differs at
   finitely many histories; the finite argument applies to it: contradiction.

**Why discounting matters.** Without it, the principle can fail. A player chooses $stop$ or $wait$ each
period; she gets 1 if she waits forever and 0 if she ever stops. "Stop at every history" passes the one-stage
test (waiting once and stopping next period still gives 0), yet "wait forever" gives 1. Payoffs that depend
only on the infinite tail are not approximated by finite truncations.

**How to apply it.**

1. Group histories into a few **states** that the strategies treat alike (e.g. "no deviation yet" / "someone deviated").
2. For each state, compute the continuation value $V$ of conforming.
3. For each player and state, compute the best one-stage deviation: change today's action only, take today's
   stage payoff, then let **everyone, including the deviator**, follow $s$ from the resulting history.
4. Compare. The profile is an SPE iff conforming is at least as good in every state.

### Generic illustration

The stage game above, played twice, $\delta\in(0,1]$. Profile $s$ (both players): stage 1 play $C$; stage 2
play $D$ if stage 1 was $(C,C)$, otherwise $P$.

States: stage 1 (one history); stage 2 after $(C,C)$; stage 2 after anything else.

1. Stage 2 after $(C,C)$: prescribed $(D,D)$, a stage equilibrium. A one-stage deviation changes only today's
   action, there is no future, and $D$ is a best response to $D$: no gain.
2. Stage 2 after any other history: prescribed $(P,P)$, a stage equilibrium: no gain.
3. Stage 1: conforming gives $5+\delta\cdot3$. One-stage deviations (stage-2 play then follows $s$, which
   punishes): $D$ gives $6+\delta\cdot1$; $P$ gives $0+\delta\cdot1$. The best deviation is $D$.
4. No profitable deviation iff $5+3\delta\ge6+\delta$: subtract $5+\delta$ from both sides, $2\delta\ge1$; divide by
   $2>0$: $\delta\ge\tfrac12$ ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04]]).

So $s$ is an SPE iff $\delta\ge\tfrac12$, and with no discounting ($\delta=1$) it always is.

### Recognize it when

- "Show that this profile is a subgame-perfect equilibrium" for any staged or repeated game.
- Strategies described by states ("cooperate until someone deviates", "punish for $k$ periods").
- You need to check behavior after histories that never occur on the path.

### Common mistakes

- Checking only on the path: that tests Nash equilibrium, not subgame perfection.
- Letting the deviator also change her later behavior when computing a **one-stage** deviation (allowed, but
  then you are checking a bigger deviation; the principle says the one-stage check suffices).
- Forgetting that after the deviation the **others** follow $s$ from the new history (often a punishment).
- Using the principle in an undiscounted infinite game without checking that payoffs are continuous at infinity.

---

## Carrot and stick in two stages

### Statement

A stage game $G$ is played twice with discount $\delta$ (or two different stage games $G^1$, $G^2$).

- **Prop. 9.1** (Tadelis p. 180): any sequence of stage Nash equilibria, played regardless of history, is an SPE.
- **Prop. 9.2–9.3** (p. 181): in any SPE, last-stage play is a stage Nash equilibrium after every history; if
  every stage game has a **unique** Nash equilibrium, the SPE is unique and plays it in every stage.
- **Carrot and stick** (p. 183): suppose $G^2$ has two Nash equilibria $a^c$ (carrot) and $a^s$ (stick) with
  $u_i(a^c)>u_i(a^s)$ for every player $i$. Let $a^*$ be any stage-1 profile. The profile "play $a^*$ in stage 1;
  in stage 2 play $a^c$ if $a^*$ was played and $a^s$ otherwise" is an SPE iff, for every $i$,

$$g_i\le\delta\,\big(c_i-s_i\big),\qquad g_i=\max_{a_i}u_i(a_i,a_{-i}^*)-u_i(a^*),\quad c_i=u_i(a^c),\ s_i=u_i(a^s).$$

Equivalently $\delta\ge g_i/(c_i-s_i)$ for every $i$. Two requirements: two stage-2 equilibria that some player ranks differently, and enough patience.

### Intuition

Stage 2 must be a stage equilibrium, but which one is played can depend on stage 1. If the players
condition the "good" equilibrium on everyone behaving in stage 1, a deviator trades a one-time gain $g_i$ today
for the loss $c_i-s_i$ tomorrow. Both threats and promises are credible, because each is a Nash equilibrium of
the stage where it is carried out.

### Derivation

1. **Stage 2.** After every history the prescribed profile is a stage Nash equilibrium, so no one-stage
   deviation at a stage-2 history is profitable ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|The one-stage deviation principle]]).
2. **Stage 1, conforming.** $u_i(a^*)+\delta c_i$.
3. **Stage 1, deviating to $a_i\ne a_i^*$.** The history is no longer $a^*$, so stage 2 plays $a^s$:
   $u_i(a_i,a_{-i}^*)+\delta s_i$. The best such deviation gives $\max_{a_i}u_i(a_i,a_{-i}^*)+\delta s_i$ ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02]]).
4. **Condition.** $u_i(a^*)+\delta c_i\ge\max_{a_i}u_i(a_i,a_{-i}^*)+\delta s_i$.
5. Subtract $u_i(a^*)+\delta s_i$ from both sides: $\delta(c_i-s_i)\ge\max_{a_i}u_i(a_i,a_{-i}^*)-u_i(a^*)=g_i$.
6. Divide by $c_i-s_i>0$; the inequality keeps its direction ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]): $\delta\ge g_i/(c_i-s_i)$.
7. If $a^*$ is itself a stage equilibrium, $g_i=0$ and the condition always holds (Prop. 9.1). If $G^2$ has a
   unique equilibrium, $c_i=s_i$ and the condition needs $g_i\le0$, i.e. $a^*$ a stage equilibrium (Prop. 9.3).

Variants:

- **Player-specific sticks.** If different stage-2 equilibria hurt different players most, after a deviation by $i$
  play the one worst for $i$; then $s_i$ is $i$'s lowest stage-2 equilibrium payoff.
- **Renegotiation.** If the stick is Pareto-dominated by the carrot, after a deviation both players would like to
  switch back to the carrot; if they can, the stick is not believed (Gibbons pp. 86–88).

### Generic illustration

Stage game of this note, $a^*=(C,C)$, carrot $(D,D)$ with $c_i=3$, stick $(P,P)$ with $s_i=1$.

- $g_i=6-5=1$ (best deviation $D$).
- Condition: $1\le\delta(3-1)=2\delta$, i.e. $\delta\ge\tfrac12$, as found in the previous section.
- At $\delta=0.6$: conform $5+1.8=6.8$; deviate $6+0.6=6.6$: conforming wins by 0.2.
- At $\delta=0.4$: conform $5+1.2=6.2$; deviate $6+0.4=6.4$: the deviation pays; $(C,C)$ cannot be supported.

Note that the stick $(P,P)$ is worse than the carrot for **both** players, so this equilibrium is vulnerable to
renegotiation.

### Recognize it when

- A stage game with **two or more** pure equilibria is played twice (or followed by a different game with
  several equilibria).
- "Can $(x,y)$ be played in the first period of an SPE?", "for which $\delta$?"
- A stage game with a single equilibrium: then the answer is the unraveling result
  ([[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|C16]]).

### Common mistakes

- Using a non-equilibrium profile as the stage-2 reward or punishment: stage 2 must be a stage equilibrium after every history.
- Using the punishment payoff of the deviator's opponent instead of the deviator's own $s_i$.
- Forgetting to check every player (the threshold is the maximum of the individual thresholds).
- Forgetting the discount factor on stage 2.

---

## Payoffs summed across stages

### Statement

Player $i$'s payoff in a multistage game is the discounted sum of stage payoffs (Tadelis §9.2, p. 177):

$$v_i=\sum_{t=1}^T\delta^{t-1}u_i^t(a^t),\qquad 0<\delta\le1,$$

with $\delta=1$ meaning a plain sum. **Folding** (backward reduction): given a rule $a^2(\cdot)$ that assigns a
stage-2 equilibrium to each stage-1 outcome, the stage-1 game with payoffs
$U_i(a^1)=u_i^1(a^1)+\delta\,u_i^2\big(a^2(a^1)\big)$ is the **reduced game**; the SPE built on that rule play a
Nash equilibrium of the reduced game in stage 1.

### Intuition

Once stage 2 is fixed as a function of stage 1, its payoff is just a number attached to each stage-1 cell,
discounted once. Adding it to the cell turns a two-stage problem into a one-stage matrix.

### Derivation

1. Write $v_i=u_i^1(a^1)+\delta u_i^2(a^2)$ for $T=2$.
2. Substitute the rule $a^2=a^2(a^1)$: $v_i=U_i(a^1)$, a function of stage-1 actions only.
3. A stage-1 profile together with the rule is an SPE iff (stage 2 being a stage equilibrium after every
   history) no one gains by changing her stage-1 action, i.e. iff the stage-1 profile is a Nash equilibrium of $U$.
   This is the one-stage deviation principle applied at the empty history.
4. For constant streams over $T$ periods, the finite geometric sum gives $\sum_{t=1}^T\delta^{t-1}u=u\,\dfrac{1-\delta^T}{1-\delta}$ ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]).
5. A stream that changes at period $k+1$ is valued by splitting it: $\sum_{t=1}^{k}\delta^{t-1}x+\sum_{t=k+1}^{T}\delta^{t-1}y$, the second sum being $\delta^k$ times a sum starting at $t=1$ ([[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05 · delayed streams]]).

### Generic illustration

Stage game of this note, rule: carrot $(D,D)$ after $(C,C)$, stick $(P,P)$ otherwise, $\delta=1$. Add $3$ to the
$(C,C)$ cell and $1$ to every other cell:

| | $C$ | $D$ | $P$ |
|---|---|---|---|
| $C$ | $8,8$ | $1,7$ | $1,1$ |
| $D$ | $7,1$ | $4,4$ | $1,1$ |
| $P$ | $1,1$ | $1,1$ | $2,2$ |

Nash equilibria of the reduced game: $(C,C)$ ($8>7$ and $8>1$), $(D,D)$ ($4>1$), $(P,P)$ ($2>1$). Each gives an SPE
with that stage-1 play and the given stage-2 rule. With $\delta=\tfrac12$ the $(C,C)$ cell becomes $6.5$ and the
$(D,C)$ cell $6.5$: exactly the threshold found above.

A three-stage constant stream of $3$ at $\delta=0.5$: $3(1-0.125)/0.5=5.25$, equal to $3+1.5+0.75$.

### Recognize it when

- "Total payoff is the sum of the payoffs in each period", "future payoffs are discounted by $\delta$".
- Questions that ask you to "write the reduced first-stage game" or "fold back the second stage".

### Common mistakes

- Adding stage-2 payoffs that ignore the rule: each selection rule gives its own reduced game.
- Forgetting $\delta$ on stage-2 payoffs, or applying $\delta^t$ instead of $\delta^{t-1}$.
- Treating the reduced game's equilibria as the only SPE: other rules give other reduced games and other SPE.

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Multistage games with observed actions

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 2|Question 2]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]

### The one-stage deviation principle

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.1 Why the last period matters|C5.1 Why the last period matters]]
- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 2|Question 2]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]

### Carrot and stick in two stages

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.3 When nobody wants to use the stick|C5.3 When nobody wants to use the stick]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 1|Question 1]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]

### Payoffs summed across stages

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 4|Question 4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]]
<!-- used-in:end -->
