---
tags: [theory, concept]
date: 2026-12-05
---

# Infinitely repeated games and trigger strategies

When a stage game is repeated with no known last period (forever, or with a probability of
continuing after each round), the future can always reward good behavior today and punish bad
behavior, so outcomes that are not stage equilibria, such as cooperation in a prisoner's dilemma,
can be subgame perfect. This note builds the tools: valuing infinite payoff streams with the
geometric series and the $(1-\delta)$ average, writing strategies as functions of histories, the grim
trigger, the critical discount factor as an inequality in $\delta$, the one-shot deviation check after
both cooperative and punishment histories, tit-for-tat and limited punishments, the folk theorem, and
the reading of $\delta$ as a probability of continuation. Reach for it when a statement says the game
is "repeated infinitely", "indefinitely", "with probability $p$ of another round", or asks "for which
discount factors can cooperation be sustained?"

**Prerequisites:** [[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14 · one-stage deviation principle]] · [[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|C16 · unraveling]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · social dilemmas]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash equilibrium]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|M05 · present value]] · [[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05 · continuation probability]] · [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05 · alternating and delayed streams]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequality rules]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]

**Lecture notes:** [[Notas/L05/L05-03-discounting-histories-strategies|L05 · discounting, histories, strategies]] · [[Notas/L05/L05-04-grim-trigger-spe|L05 · grim trigger]] · [[Notas/L05/L05-05-critical-discount-factor|L05 · critical discount factor]] · [[Notas/L05/L05-06-folk-theorem|L05 · folk theorem]] · [[Notas/L06/L06-01-recap-grim-trigger|L06 · recap]] · [[Notas/L06/L06-04-punishments-price-wars|L06 · punishments and price wars]]

**Books:** Tadelis §10.2 Infinitely Repeated Games (p. 192; 10.2.1 Payoffs p. 193, 10.2.2 Strategies p. 195), §10.3 Subgame-Perfect Equilibria (p. 196), §10.6 The Folk Theorem: Almost Anything Goes (p. 209) · Gibbons §2.3.B Theory: Infinitely Repeated Games (p. 88) · MWG Ch. 12 Appendix A, Infinitely Repeated Games and the Folk Theorem (p. 417) · Cabral §7.3 Repeated games (p. 172).

Running example (all sections): the prisoner's dilemma

| | $C$ | $D$ |
|---|---|---|
| $C$ | $6,6$ | $0,9$ |
| $D$ | $9,0$ | $2,2$ |

with the standard labels $R=6$ (reward), $T=9$ (temptation), $P=2$ (punishment), $S=0$ (sucker), $T>R>P>S$.

---

## Discounted payoffs and averages

### Statement

A payoff stream $(u^1,u^2,\dots)$ has **present value** (Tadelis Def. 10.2, p. 193)

$$v=\sum_{t=1}^\infty\delta^{t-1}u^t,\qquad 0<\delta<1,$$

and **average (discounted) payoff** (Def. 10.3, p. 194) $\bar v=(1-\delta)\,v$. Standard values:

- constant $u$ forever: $v=\dfrac{u}{1-\delta}$, $\bar v=u$;
- $x$ today, then $y$ forever: $v=x+\dfrac{\delta y}{1-\delta}$;
- $y$ forever starting in period $k+1$: $\dfrac{\delta^ky}{1-\delta}$;
- alternating $a,b,a,b,\dots$: $v=\dfrac{a+\delta b}{1-\delta^2}$, $\bar v=\dfrac{a+\delta b}{1+\delta}$.

With an interest rate $r$, $\delta=\frac1{1+r}$.

### Intuition

A unit next period is worth $\delta$ today, so a stream is a weighted sum with geometrically shrinking weights. The
weights add up to $\frac1{1-\delta}$; multiplying by $1-\delta$ turns the sum into a weighted average of the stage payoffs,
on the same scale as one period's payoff.

### Derivation

1. **Finite sum** ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]): let $S_N=1+\delta+\dots+\delta^{N-1}$. Then
   $\delta S_N=\delta+\dots+\delta^N$. Subtract: $S_N-\delta S_N=1-\delta^N$ (all middle terms cancel). Factor: $S_N(1-\delta)=1-\delta^N$; divide by $1-\delta>0$: $S_N=\frac{1-\delta^N}{1-\delta}$.
2. **Infinite sum** ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05]]): for $0<\delta<1$, $\delta^N\to0$, so $S_N\to\frac1{1-\delta}$.
3. **Constant stream:** $\sum\delta^{t-1}u=u\sum\delta^{t-1}=\frac{u}{1-\delta}$; average $(1-\delta)\frac{u}{1-\delta}=u$.
4. **$x$ then $y$:** $x+\sum_{t\ge2}\delta^{t-1}y=x+\delta y\sum_{t\ge1}\delta^{t-1}=x+\frac{\delta y}{1-\delta}$ (factor out $\delta$).
5. **Delayed stream:** $\sum_{t\ge k+1}\delta^{t-1}y=\delta^k\sum_{t\ge1}\delta^{t-1}y=\frac{\delta^ky}{1-\delta}$ ([[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05]]).
6. **Alternating stream:** group periods in pairs: $(a+\delta b)+\delta^2(a+\delta b)+\delta^4(a+\delta b)+\dots=(a+\delta b)\sum_{j\ge0}(\delta^2)^j=\frac{a+\delta b}{1-\delta^2}$ (geometric sum with ratio $\delta^2$). Average: multiply by $1-\delta$ and use $1-\delta^2=(1-\delta)(1+\delta)$: $\frac{a+\delta b}{1+\delta}$.
7. **Weights sum to one:** $(1-\delta)\sum_{t\ge1}\delta^{t-1}=1$, so $\bar v$ is a weighted average and lies between the smallest and largest stage payoffs.

### Generic illustration

$\delta=0.8$.

- $6$ forever: $v=6/0.2=30$, $\bar v=6$.
- $9$ today, then $2$ forever: $v=9+0.8\cdot2/0.2=9+8=17$, $\bar v=0.2\cdot17=3.4$.
- $9,0,9,0,\dots$: $v=9/(1-0.64)=25$, $\bar v=9/1.8=5$.
- $2$ forever from period 4: $0.8^3\cdot2/0.2=0.512\cdot10=5.12$.

### Recognize it when

- "Payoffs are discounted by $\delta$ per period", "interest rate $r$", "average payoff".
- Any comparison of "cooperate forever" with "deviate once and be punished".

### Common mistakes

- Writing $\frac{\delta u}{1-\delta}$ for a stream that starts **today** (that is the value of a stream starting tomorrow).
- Comparing a present value with an average payoff.
- Using $\delta^t$ for period $t$ when the first period is $t=1$ (the exponent is $t-1$).

---

## Histories and strategies

### Statement

$G(\delta)$: stage game $G$ played in periods $t=1,2,\dots$ with observed outcomes. A **history** of length $t$ is
$h^t=(a^1,\dots,a^t)$; $H$ is the set of all finite histories including the empty one. A **pure strategy**
(Tadelis Def. 10.4, p. 196) is a function $s_i:H\to A_i$. Every history starts a subgame; an **SPE**
(Def. 10.5) is a profile whose restriction after every history is a Nash equilibrium of the continuation game.

**Prop. 10.2** (p. 196): if $a^N$ is a stage Nash equilibrium, "play $a^N$ after every history" is an SPE of $G(\delta)$ for every $\delta$.

In practice, strategies are written as **automata**: a few states, the action played in each state, and the transition
from state to state given the profile just played.

### Intuition

A history is everything that has happened; a strategy says what to do after every possible past. Since the number of
histories explodes, useful strategies depend on the past only through a summary (the state), such as "has anyone ever
defected?" or "what did the opponent do last period?".

### Derivation

1. **Counting.** With $\lvert A\rvert$ action profiles, there are $\lvert A\rvert^t$ histories of length $t$ (one profile per period,
   independent choices). In the PD, $4^t$.
2. **Prop. 10.2 by the one-shot deviation principle** ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14]]):
   at any history, the others play $a^N_{-i}$ today and forever, whatever $i$ does. A one-shot deviation changes only today's
   payoff, and $a_i^N$ is a best response to $a_{-i}^N$ in the stage game, so no gain. Payoffs are bounded and discounted,
   so the principle applies.
3. **States.** A strategy is history-dependent only through its state; checking an SPE requires one check per state, not
   per history.

### Generic illustration

Two automata for the PD:

- **Grim trigger.** States $\mathsf{Coop}$ (play $C$) and $\mathsf{Pun}$ (play $D$). Start in $\mathsf{Coop}$; move to $\mathsf{Pun}$ after any profile other than $(C,C)$; $\mathsf{Pun}$ is absorbing.
- **Tit-for-tat.** State = the opponent's action last period; play that action; start by playing $C$. For checking both players
  at once, track the last profile: four states $(C,C)$, $(C,D)$, $(D,C)$, $(D,D)$.

"Always $D$" is the Prop. 10.2 equilibrium.

### Recognize it when

- "Describe the strategies", "after any history in which …", "a deviation triggers …".
- You need to check behavior after histories that the equilibrium never produces.

### Common mistakes

- Defining a strategy only along the cooperative path (what happens after a deviation is part of the strategy).
- Forgetting that a player's own past deviation also changes the state.
- Counting histories as $\lvert A_i\rvert^t$ instead of $\lvert A\rvert^t$.

---

## Grim trigger

### Statement

**Grim trigger** (Tadelis p. 198) for a cooperative profile $a^c$ and a stage equilibrium $a^N$: play $a_i^c$ in period 1
and after every history in which $a^c$ was played in all past periods; otherwise play $a_i^N$ forever. In the PD:
$a^c=(C,C)$, $a^N=(D,D)$. On the path both cooperate forever, each getting $\frac{R}{1-\delta}$.

The profile is an SPE iff, for each $i$, $\dfrac{u_i(a^c)}{1-\delta}\ge\max_{a_i}u_i(a_i,a^c_{-i})+\dfrac{\delta\,u_i(a^N)}{1-\delta}$ ([[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|The critical discount factor]]).

### Intuition

The punishment is the harshest credible one available without more structure: reverting to the stage equilibrium
forever. It is credible because each player is best-responding to the other's stage-equilibrium play. The reward for
cooperating is the whole future of cooperation.

### Derivation

1. **Path.** Starting in $\mathsf{Coop}$, both play $C$, the profile is $(C,C)$, the state stays $\mathsf{Coop}$: $(C,C)$ forever.
   Value $\sum\delta^{t-1}R=\frac{R}{1-\delta}$ (constant stream, [[Listas/theory/concepts/C17-infinitely-repeated#Discounted payoffs and averages|Discounted payoffs and averages]]).
2. **Punishment phase.** $(D,D)$ forever, the Prop. 10.2 equilibrium: credible.
3. **Cooperative phase.** One check, done in the next two sections.

### Generic illustration

PD with $\delta=0.6$: path value $6/0.4=15$; punishment value $2/0.4=5$.

### Recognize it when

- "Cooperate as long as everyone has cooperated; otherwise defect forever", "Nash reversion", "trigger strategies".
- Collusion and relational-contract questions ([[Listas/theory/concepts/C18-collusion#The cartel as a repeated prisoners dilemma|C18]], [[Listas/theory/concepts/C19-relational-contracts#Relational contracts|C19]]).

### Common mistakes

- Punishing forever with a profile that is not a stage equilibrium (not credible).
- Letting only the **other** player's deviation trigger punishment while one's own deviation does not: under grim trigger any deviation does.

---

## The critical discount factor

### Statement

In the PD, grim trigger is an SPE iff

$$\delta\ge\delta^*=\frac{T-R}{T-P}.$$

General form (Tadelis (10.5), p. 202): with cooperative payoff $v_i^c$, best one-period deviation payoff $v_i^d$ and
stage-equilibrium payoff $v_i^*$ ($v_i^d>v_i^c>v_i^*$),

$$\delta\ge\frac{v_i^d-v_i^c}{v_i^d-v_i^*}\quad\text{for every }i,$$

so the binding threshold is the largest of the players' thresholds. In interest-rate terms ($\delta=\frac1{1+r}$):
$r\le\frac{R-P}{T-R}$.

### Intuition

Deviation gains $T-R$ once; it costs $R-P$ in every later period. The threshold balances a one-time gain against a
perpetual loss: the larger the temptation relative to the loss, the more patience is needed.

### Derivation

1. **Cooperate forever:** $\dfrac{R}{1-\delta}$.
2. **Deviate once, then punished forever:** $T$ today, then $P$ from period 2 on: $T+\dfrac{\delta P}{1-\delta}$.
3. **Condition:** $\dfrac{R}{1-\delta}\ge T+\dfrac{\delta P}{1-\delta}$.
4. Multiply both sides by $1-\delta>0$; the inequality keeps its direction ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]): $R\ge T(1-\delta)+\delta P$.
5. Expand: $R\ge T-\delta T+\delta P$.
6. Move the $\delta$ terms left and constants right: $\delta T-\delta P\ge T-R$.
7. Factor: $\delta(T-P)\ge T-R$.
8. Divide by $T-P>0$ (direction kept): $\delta\ge\dfrac{T-R}{T-P}$ ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04]]). Since $R>P$, the numerator is below the denominator: $\delta^*<1$.
9. **Comparative statics.** $\delta^*$ rises with $T$ (bigger temptation), falls with $R$ (more valuable cooperation), rises with $P$ (milder punishment); $S$ does not enter (on the grim path nobody is ever the sucker).
10. **Interest rate.** $\frac1{1+r}\ge\frac{T-R}{T-P}$; multiply by $(1+r)(T-P)>0$: $T-P\ge(T-R)(1+r)$; expand and subtract $T-R$: $R-P\ge(T-R)r$; divide by $T-R>0$: $r\le\frac{R-P}{T-R}$.
11. **General form.** Replace $R,T,P$ by $v_i^c,v_i^d,v_i^*$ in steps 1–8.

### Generic illustration

PD: $\delta^*=\frac{9-6}{9-2}=\frac37\approx0.429$; $r^*=\frac{6-2}{9-6}=\frac43$.

- $\delta=0.5$: cooperate $6/0.5=12$; deviate $9+0.5\cdot2/0.5=11$. $12\ge11$ ✓.
- $\delta=0.4$: cooperate $6/0.6=10$; deviate $9+0.4\cdot2/0.6\approx10.33$. Deviation pays ✗.

### Recognize it when

- "For which values of $\delta$ can cooperation be sustained?", "minimum discount factor", "maximum interest rate".
- Asymmetric players or payoffs: compute each threshold and take the largest.

### Common mistakes

- Dropping the deviation-period payoff $T$, or valuing the deviation as $T$ forever.
- Using $S$ instead of $P$ for the punishment payoff.
- Dividing by a negative quantity without flipping the inequality (always check the sign of what you divide by).
- Reporting the threshold of one player when another player's is higher.

---

## One-shot deviation check

### Statement

By the one-shot deviation principle ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14]];
Tadelis Prop. 10.3, p. 198), a profile is an SPE of $G(\delta)$ iff in **every state** no player gains by changing her
action in the current period only, with everyone following the strategies afterwards. For grim trigger there are two
kinds of histories: **cooperative** (no deviation yet) and **punishment** (some deviation occurred). Checking only the
cooperative path establishes a Nash equilibrium, not an SPE.

**$k$-period punishment.** "Cooperate; after a deviation play $(D,D)$ for $k$ periods, then return to cooperation" is an SPE iff

$$T-R\le(R-P)\,(\delta+\delta^2+\dots+\delta^k)=(R-P)\,\frac{\delta(1-\delta^k)}{1-\delta}.$$

### Intuition

A one-shot deviation does not require the deviator to keep deviating; the strategies themselves dictate what happens
next. Because punishment states are part of the strategy, they need their own check.

### Derivation

**Grim trigger, cooperative state.** Conform: $R+\delta\frac{R}{1-\delta}=\frac{R}{1-\delta}$. One-shot deviation: $T$ today; the
state becomes $\mathsf{Pun}$; the deviator then follows her strategy ($D$) and so does the other: $T+\frac{\delta P}{1-\delta}$.
This is exactly the comparison of [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|The critical discount factor]].

**Grim trigger, punishment state.** Conform: $P+\frac{\delta P}{1-\delta}$. One-shot deviation to $C$: $S$ today; the state stays
$\mathsf{Pun}$: $S+\frac{\delta P}{1-\delta}$. Since $S<P$, no gain, for every $\delta$.

**$k$-period punishment, cooperative state.**

1. Conform: $R$ in every period.
2. Deviate once: $T$ today, $P$ in periods $2,\dots,k+1$, $R$ from period $k+2$ on.
3. Difference period by period: today $R-T$; periods $2..k+1$: $R-P$ each, weighted $\delta,\dots,\delta^k$; afterwards 0.
4. Conform $\ge$ deviate iff $(R-T)+(R-P)(\delta+\dots+\delta^k)\ge0$, i.e. $T-R\le(R-P)\sum_{j=1}^k\delta^j$.
5. Finite geometric sum: $\sum_{j=1}^k\delta^j=\delta\frac{1-\delta^k}{1-\delta}$ ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]). As $k\to\infty$ this is the grim condition.

**$k$-period punishment, punishment states** (say $j$ punishment periods remain, and a deviation restarts the count).
Conform: $P$ today and the rest of the schedule. Deviate to $C$: $S<P$ today and the punishment restarts, which only
delays the return to $R>P$. No gain for any $\delta$.

### Generic illustration

PD: $T-R=3$, $R-P=4$.

- $k=1$: $3\le4\delta$, $\delta\ge\frac34$.
- $k=2$: $3\le4(\delta+\delta^2)$, i.e. $\delta^2+\delta-\frac34\ge0$. Factor: $(\delta-\frac12)(\delta+\frac32)\ge0$ (check: $\delta^2+\frac32\delta-\frac12\delta-\frac34$). The second factor is positive, so $\delta\ge\frac12$.
- $k=\infty$ (grim): $\delta\ge\frac37$.

Shorter punishments need more patience.

### Recognize it when

- "Verify that the strategy profile is a subgame-perfect equilibrium", "check all histories".
- Punishments of limited length, price wars that end, forgiveness.

### Common mistakes

- Stopping after the cooperative-state check.
- Letting the deviator "keep deviating" and calling that the one-shot deviation (harmless for grim, wrong for strategies whose continuation depends on the deviator's own actions, such as tit-for-tat).
- Forgetting that a deviation during punishment may restart the punishment.

---

## Tit-for-tat and other strategies

### Statement

**Tit-for-tat (TFT):** play $C$ in period 1; afterwards play what the opponent played last period. In the PD, with
both players using TFT:

- TFT is a **Nash equilibrium** iff $\delta\ge\max\Big\{\dfrac{T-R}{T-P},\ \dfrac{T-R}{R-S}\Big\}$.
- TFT is an **SPE** iff $\delta=\dfrac{T-R}{R-S}=\dfrac{P-S}{T-P}$, a knife-edge that generically fails.

Other strategies: grim trigger, $k$-period punishments ([[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|One-shot deviation check]]), forgiving variants
("contrite" TFT), and punishments harsher than Nash reversion (stick-and-carrot), used when Nash reversion is too weak.

### Intuition

TFT punishes a defection by defecting back, but then it **also** punishes the punisher: after a deviation the two
players alternate defections forever. Carrying out a punishment is costly for the punisher, and forgiving is costly
for the forgiver, so in some state someone always wants to depart from the script unless $\delta$ sits exactly at a
point of indifference.

### Derivation

Track the last profile, written (mine, the opponent's). Under TFT, next period I play the opponent's last action and
she plays mine, so the profile next period is the **swap** of this period's.

1. **State $(C,C)$.** Conform: $(C,C)$ forever, $\frac{R}{1-\delta}$. One-shot deviation to $D$: today $(D,C)$, payoff $T$; then the
   profile swaps each period: $(C,D),(D,C),\dots$; my stream $T,S,T,S,\dots$, value $\frac{T+\delta S}{1-\delta^2}$
   ([[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05]]). Condition $\frac{R}{1-\delta}\ge\frac{T+\delta S}{1-\delta^2}$; multiply by $1-\delta^2>0$:
   $R(1+\delta)\ge T+\delta S$; rearrange: $\delta(R-S)\ge T-R$; divide by $R-S>0$: $\delta\ge\frac{T-R}{R-S}$.
2. **State $(C,D)$** (I cooperated, she defected). TFT: I play $D$, she plays $C$: stream $T,S,T,\dots$, value $\frac{T+\delta S}{1-\delta^2}$.
   One-shot deviation: I play $C$ (forgive): today $(C,C)$, $R$, and $(C,C)$ forever: $\frac{R}{1-\delta}$. Condition: the reverse of
   step 1: $\delta\le\frac{T-R}{R-S}$.
3. **State $(D,D)$.** Conform: $(D,D)$ forever, $\frac{P}{1-\delta}$. One-shot deviation to $C$: today $(C,D)$, $S$; then swaps
   $(D,C),(C,D),\dots$: stream $S,T,S,\dots$, value $\frac{S+\delta T}{1-\delta^2}$. Condition: $P(1+\delta)\ge S+\delta T$, i.e.
   $P-S\ge\delta(T-P)$, i.e. $\delta\le\frac{P-S}{T-P}$.
4. **State $(D,C)$** (I defected, she cooperated). TFT: I play $C$, she plays $D$: stream $S,T,S,\dots$, value $\frac{S+\delta T}{1-\delta^2}$.
   One-shot deviation to $D$: today $(D,D)$, $P$, then $(D,D)$ forever: $\frac{P}{1-\delta}$. Condition: the reverse of step 3:
   $\delta\ge\frac{P-S}{T-P}$.
5. **SPE:** steps 1–2 force $\delta=\frac{T-R}{R-S}$; steps 3–4 force $\delta=\frac{P-S}{T-P}$. Both must hold.
6. **Nash equilibrium.** Only the path matters. Against TFT, what I face next period depends only on my own action
   today, so my best response is one of: always $C$ ($\frac{R}{1-\delta}$), always $D$ ($T+\frac{\delta P}{1-\delta}$), or alternate $D,C$
   ($\frac{T+\delta S}{1-\delta^2}$). TFT is a best response iff the first is the largest: $\delta\ge\frac{T-R}{T-P}$ (as for grim) and
   $\delta\ge\frac{T-R}{R-S}$ (step 1).

### Generic illustration

PD: $\frac{T-R}{R-S}=\frac36=\frac12$, $\frac{P-S}{T-P}=\frac27\approx0.286$, $\frac{T-R}{T-P}=\frac37$.

- Nash equilibrium iff $\delta\ge\max\{\frac37,\frac12\}=\frac12$.
- SPE would need $\delta=\frac12$ and $\delta=\frac27$ at once: impossible. TFT is never subgame perfect in this game.
- At $\delta=0.6$, state $(D,D)$: conform $2/0.4=5$; deviate to $C$: $(0+0.6\cdot9)/(1-0.36)=5.4/0.64\approx8.44>5$. Restarting cooperation pays, so the scripted mutual punishment is not credible.

### Recognize it when

- "Tit-for-tat", "reciprocity", "copy the opponent's last move", "forgiving strategies".
- "Is this strategy a Nash equilibrium? Is it subgame perfect?" for strategies other than grim trigger.

### Common mistakes

- Checking TFT only along the cooperative path and declaring it an SPE.
- Computing the deviation value as "defect forever" instead of following TFT after the one-shot deviation (the alternating stream).
- Forgetting that the opponent's TFT copies **my** previous action, so the next profile is the swap of today's.

---

## Folk theorem

### Statement

Let $V$ be the set of **feasible** average payoffs: the convex hull of the stage payoff vectors (Tadelis Defs.
10.6–10.7, pp. 209–210), i.e. all weighted averages $\sum_k\alpha_ku(a^k)$ with $\alpha_k\ge0$, $\sum_k\alpha_k=1$.

**Folk theorem with Nash reversion** (Tadelis Thm. 10.1, p. 211; Friedman; MWG Prop. 12.AA.3): let $v^*$ be the payoffs of a stage
Nash equilibrium. For every $v\in V$ with $v_i>v_i^*$ for all $i$, there is $\underline\delta<1$ such that for every
$\delta\in(\underline\delta,1)$ there is an SPE of $G(\delta)$ whose average payoffs are arbitrarily close to $v$ (exactly $v$ when $v$ is
a stage payoff vector).

**Minimax version** (Fudenberg–Maskin; MWG Prop. 12.AA.5): the same holds with $v_i^*$ replaced by player $i$'s minimax
payoff $\underline v_i=\min_{a_{-i}}\max_{a_i}u_i(a_i,a_{-i})$ (under a full-dimensionality condition with more than two players).

Also: if a path is sustainable at $\delta$, it is sustainable at every $\delta'\ge\delta$ (MWG Prop. 12.AA.2).

### Intuition

With enough patience, a one-time gain is always outweighed by a permanent loss, so any outcome that beats the punishment
for everyone can be enforced. The theorem is a statement of possibility, not prediction: repetition creates a huge set of
equilibria, including bad ones (the stage equilibrium forever is always one of them).

### Derivation

1. **A stage payoff vector $v=u(a)$ with $u_i(a)>v_i^*$.** Use grim trigger with $a$ on the path and $a^N$ as punishment. Player $i$'s
   condition is $\delta\ge\delta_i=\frac{d_i-u_i(a)}{d_i-v_i^*}$, where $d_i=\max_{a_i'}u_i(a_i',a_{-i})$ ([[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|The critical discount factor]]).
   If $d_i\le u_i(a)$ there is no temptation and $\delta_i\le0$; otherwise $d_i-u_i(a)<d_i-v_i^*$ because $u_i(a)>v_i^*$, so $\delta_i<1$.
   Take $\underline\delta=\max_i\delta_i<1$.
2. **A convex combination.** Cycle through stage profiles with frequencies close to the weights $\alpha_k$; as $\delta\to1$ the average
   payoff of the cycle tends to the simple average over the cycle (for a two-period cycle, $\frac{a+\delta b}{1+\delta}\to\frac{a+b}2$).
   Grim trigger enforces the cycle if, at **each** position in the cycle, the continuation value beats deviating then $v_i^*$ forever;
   as $\delta\to1$ the continuation averages approach $v_i>v_i^*$ while the one-time gain stays bounded.

### Generic illustration

PD: stage payoffs $(6,6)$, $(0,9)$, $(9,0)$, $(2,2)$; the stage equilibrium and the minimax payoff are both $2$. The folk region is
the part of the quadrilateral with corners $(6,6),(0,9),(9,0),(2,2)$ where both coordinates exceed 2.

Target near $(7.5,3)$: alternate $(C,C)$ and $(D,C)$ starting with $(C,C)$, grim trigger to $(D,D)$ after any departure.

- Averages: player 1 $\frac{6+9\delta}{1+\delta}$, player 2 $\frac{6+0\cdot\delta}{1+\delta}=\frac{6}{1+\delta}$; at $\delta=0.9$: $(7.42,\,3.16)$; limit $(7.5,3)$.
- Player 1 in a $(D,C)$ period: she plays her stage best reply: no gain.
- Player 2 in a $(D,C)$ period: conform $0,6,0,6,\dots$, value $\frac{6\delta}{1-\delta^2}$; deviate to $D$: $2$ today and $2$ forever, $\frac{2}{1-\delta}$.
  Multiply by $1-\delta^2$: $6\delta\ge2(1+\delta)$, so $\delta\ge\frac12$.
- Player 1 in a $(C,C)$ period: conform $\frac{6+9\delta}{1-\delta^2}$; deviate $9+\frac{2\delta}{1-\delta}$. Multiply by $1-\delta^2$:
  $6+9\delta\ge9(1-\delta^2)+2\delta(1+\delta)$, i.e. $7\delta^2+7\delta-3\ge0$; quadratic formula, positive root $\frac{-7+\sqrt{133}}{14}\approx0.324$.
- Player 2 in a $(C,C)$ period: conform $\frac{6}{1-\delta^2}$; deviate $9+\frac{2\delta}{1-\delta}$. Multiply by $1-\delta^2$: $6\ge9-9\delta^2+2\delta+2\delta^2$,
  i.e. $7\delta^2-2\delta-3\ge0$; positive root $\frac{2+\sqrt{88}}{14}\approx0.813$. The parabola opens upward, so the condition holds above the root.
- Punishment states: stage equilibrium, no check needed beyond Prop. 10.2.

The path is an SPE iff $\delta\ge0.813$ (the largest threshold): lopsided outcomes need more patience from the player who gets less.

### Recognize it when

- "Which payoffs can be supported in an SPE as $\delta\to1$?", "draw the set of feasible and individually rational payoffs".
- "Can the players sustain an asymmetric (or alternating) outcome?"

### Common mistakes

- Including points where some player gets less than her punishment (Nash or minimax) payoff.
- Forgetting that feasible payoffs are **convex combinations** of stage payoffs, not just the stage payoffs themselves.
- Checking an alternating path only in one of the two kinds of periods.
- Reading the theorem as a prediction of cooperation.

---

## Probability of continuation

### Statement

After each period the game continues with probability $p\in(0,1)$ and ends with probability $1-p$, independently across
periods; players discount time with $\rho\in(0,1]$. Then period $t$ is reached with probability $p^{t-1}$, and the expected
present value of a stream is

$$\mathbb E[v]=\sum_{t=1}^\infty(p\rho)^{t-1}u^t,$$

so the game is equivalent to an infinitely repeated game with **effective discount factor** $\delta=p\rho$ (Tadelis fn. 4,
p. 194; Gibbons p. 90 writes $\delta=\frac{1-q}{1+r}$ with $q$ the probability of ending). The expected number of periods is $\frac1{1-p}$.

### Intuition

A known last period triggers unraveling; an uncertain one does not, because every period looks the same: there is
always a chance of a future worth protecting. Payoffs that might never arrive count for less, exactly like payoffs that
arrive later.

### Derivation

1. **Reaching period $t$.** It requires $t-1$ independent continuations, each with probability $p$; multiply
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]): $\Pr(\text{reach }t)=p^{t-1}$.
2. **Expected value.** The payoff of period $t$ is $\rho^{t-1}u^t$ if reached and 0 otherwise; its expectation is
   $p^{t-1}\rho^{t-1}u^t$. By linearity of expectation ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]), sum over $t$:
   $\sum(p\rho)^{t-1}u^t$ ([[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05]]).
3. **Equivalence.** Every formula of this note holds with $\delta=p\rho$. For grim trigger in the PD, cooperation needs $p\rho\ge\frac{T-R}{T-P}$; with
   $\rho=1$, $p\ge\frac{T-R}{T-P}$.
4. **Expected length.** Let $N$ be the number of periods played. $N=\sum_{t\ge1}\mathbf 1\{N\ge t\}$ (count one for each period reached).
   Taking expectations, $\mathbb E[N]=\sum_{t\ge1}\Pr(N\ge t)=\sum_{t\ge1}p^{t-1}=\frac1{1-p}$ (infinite geometric sum).

### Generic illustration

PD with $\delta^*=\frac37$.

- $p=0.9$, $\rho=0.95$: $\delta=0.855\ge0.429$: cooperation sustainable; expected length 10 periods.
- $\rho=1$: the critical continuation probability is $p=\frac37$, an expected length of $\frac1{1-3/7}=\frac74$ periods: even fairly short
  expected relationships can sustain cooperation when the temptation is small.
- $p=0.5$, $\rho=0.8$: $\delta=0.4<0.429$: grim trigger fails.

### Recognize it when

- "After each round, the game continues with probability $p$", "the relationship ends with probability $q$ each period", "indefinitely repeated".
- A question that combines an interest rate with a probability of the relationship ending.

### Common mistakes

- Using $1-p$ (the probability of ending) as the discount factor.
- Using only $p$ when time discounting is also present (the effective factor is the product).
- Treating a game with a known last period as if it had random termination: a known end brings back unraveling ([[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|C16]]).

---

## Feasible and minmax payoffs

### Statement

- **Feasible payoffs** $V$: the convex hull of the stage payoff vectors $\{u(a):a\in A\}$, i.e. every vector
  $\sum_k\alpha_ku(a^k)$ with $\alpha_k\ge0$ and $\sum_k\alpha_k=1$ (Tadelis Defs. 10.6–10.7, pp. 209–210). They are the average payoffs
  reachable by cycling through profiles (or by public randomization).
- **Minmax payoff** of player $i$: $\underline v_i=\min_{\sigma_{-i}}\max_{a_i}u_i(a_i,\sigma_{-i})$: the lowest payoff the others can hold $i$
  to when $i$ best-responds. The **pure minmax** restricts the others to pure actions and is at least as large.
- **Individually rational** payoffs: $v_i\ge\underline v_i$ for every $i$. No equilibrium can give $i$ less than $\underline v_i$ on average, because
  $i$ can always best-respond period by period and earn at least $\underline v_i$ in every period.
- **Ranking:** $\underline v_i\le v_i^*$ for any stage Nash payoff $v_i^*$, so the minmax folk theorem
  ([[Listas/theory/concepts/C17-infinitely-repeated#Folk theorem|Folk theorem]]) covers at least as many payoffs as the Nash-reversion one.

### Intuition

Feasibility says what the players can produce together; individual rationality says what each can guarantee alone. The
folk theorem fills the region where both hold. The minmax is the harshest thing the others can do to you, which may be
harsher than any stage equilibrium.

### Derivation

1. **Why $\underline v_i\le v_i^*$.** In a stage equilibrium $\sigma^*$, $v_i^*=\max_{a_i}u_i(a_i,\sigma^*_{-i})$ ($i$ is best-responding). The minmax takes the
   minimum of $\max_{a_i}u_i(a_i,\sigma_{-i})$ over all $\sigma_{-i}$, and $\sigma^*_{-i}$ is one candidate, so the minimum is at most $v_i^*$.
2. **Why no equilibrium gives less than $\underline v_i$.** Whatever the others do in period $t$ (given the history), $i$ can play a best response
   and get at least $\max_{a_i}u_i(a_i,\sigma^t_{-i})\ge\underline v_i$. A strategy doing this in every period yields an average of at least $\underline v_i$;
   an equilibrium strategy must do at least as well.
3. **Computing the pure minmax** in a matrix: for each action (column) of the opponent, take the row player's best payoff; the
   pure minmax is the smallest of these maxima ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite set]]).
4. **Mixed minmax** when it differs: let the opponent mix with probability $q$; the row player's best payoff is the upper envelope
   of lines in $q$ ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]); minimize the envelope over $q$.
5. **Feasibility of a weighted average** $\alpha u(a)+(1-\alpha)u(a')$: alternating $a,a'$ gives average $\frac{u(a)+\delta u(a')}{1+\delta}\to\frac{u(a)+u(a')}2$
   as $\delta\to1$ ([[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05]]); other weights by longer cycles.

### Generic illustration

- **Running PD.** Pure minmax of player 1: against $C$ her best is $9$, against $D$ it is $2$; the minimum is $2$, equal to the Nash payoff.
  The folk region is the part of the quadrilateral $(6,6),(0,9),(9,0),(2,2)$ with both coordinates above 2.
- **Matching pennies** (winner gets $1$, loser $-1$): pure minmax $1$ (against any pure action the other can win); mixed minmax $0$
  (against a 50–50 mix, both actions give $0$). The mixed minmax can be strictly lower.
- **Cournot duopoly** with $P=a-bQ$ and cost $c$: if firm $j$ produces $q_j\ge(a-c)/b$, the price is at most $c$ for any $q_i>0$, so firm $i$'s best
  is $0$. Minmax $0<\frac{(a-c)^2}{9b}$, the Cournot payoff: punishments harsher than Nash reversion exist.

### Recognize it when

- "Draw the set of feasible and individually rational payoffs", "what is the lowest payoff player $i$ can be held to?"
- A question whether a given average payoff vector can arise in some SPE for $\delta$ close to 1.

### Common mistakes

- Taking the feasible set to be the stage payoff points only (it is their convex hull).
- Computing $\max\min$ (the payoff $i$ can guarantee by committing first) instead of $\min\max$ in a game where they differ in pure actions.
- Using the Nash payoff as the lower bound in a minmax folk theorem question (or the reverse).

---

## Penal codes harsher than Nash reversion

### Statement

Nash reversion is not the strongest credible punishment. A **stick-and-carrot** (Abreu) code: after any deviation, play a
punishment profile $a^p$ for one period (or $L$ periods), then return to the cooperative profile $a^c$; if anyone deviates during
the punishment, restart it. With cooperative payoff $u_i^c$, best deviation from cooperation $d_i^c$, punishment payoff $u_i^p$ and best
deviation during punishment $d_i^p$, the one-period code is an SPE iff for every $i$

$$\text{(cooperation)}\quad d_i^c-u_i^c\le\delta\,(u_i^c-u_i^p),\qquad\text{(punishment)}\quad d_i^p-u_i^p\le\delta\,(u_i^c-u_i^p).$$

Because $u_i^p$ can be below the stage Nash payoff (down toward the minmax), the cooperation condition can hold for lower
$\delta$ than under grim trigger. **Optimal penal codes** (Abreu 1988) use the harshest punishment that satisfies the punishment
constraint.

### Intuition

A harsh punishment that lasts a short time is credible if it is followed by a return to cooperation: each player accepts the
pain today because refusing restarts the pain and postpones the reward. The carrot after the stick is what enforces the stick.

### Derivation

Value of cooperation forever: $V^c=\frac{u^c}{1-\delta}$. Value at the start of a punishment period: $V^p=u^p+\delta V^c$ (drop $i$).

1. **Cooperation state.** Conform: $V^c$. One-shot deviation: $d^c+\delta V^p$. Condition $V^c\ge d^c+\delta V^p$.
   Write $V^c=u^c+\delta V^c$ and subtract: $u^c+\delta V^c-d^c-\delta(u^p+\delta V^c)\ge0$. Group: $(u^c-d^c)+\delta(V^c-u^p-\delta V^c)\ge0$; since
   $V^c-\delta V^c=u^c$, this is $(u^c-d^c)+\delta(u^c-u^p)\ge0$, i.e. $d^c-u^c\le\delta(u^c-u^p)$.
2. **Punishment state.** Conform: $V^p=u^p+\delta V^c$. One-shot deviation: $d^p$ today, then the punishment restarts: $d^p+\delta V^p$.
   Condition $u^p+\delta V^c\ge d^p+\delta(u^p+\delta V^c)$. Rearrange: $u^p-d^p+\delta(V^c-u^p-\delta V^c)\ge0$, i.e. $u^p-d^p+\delta(u^c-u^p)\ge0$, i.e. $d^p-u^p\le\delta(u^c-u^p)$.
3. Both conditions compare a one-period gain with a one-period loss of $u^c-u^p$ one period later: the deviation delays the return to cooperation by one period.
4. **Comparison with grim trigger**: the grim condition $d^c-u^c\le\frac{\delta}{1-\delta}(u^c-v^*)$ uses the Nash payoff $v^*$ forever; the stick uses
   a lower $u^p$ for one period. Which is stronger depends on the numbers; the illustration shows a case where the stick wins.

### Generic illustration

Stage game (symmetric; row player's payoff first):

| | $C$ | $D$ | $X$ |
|---|---|---|---|
| $C$ | $6,6$ | $2,9$ | $-2,0$ |
| $D$ | $9,2$ | $4,4$ | $0,1$ |
| $X$ | $0,-2$ | $1,0$ | $-1,-1$ |

$(D,D)$ is a stage equilibrium (against $D$: $C$ gives 2, $X$ gives 1, $D$ gives 4). Pure minmax: against $X$ the best reply is $D$ with $0$, so
$\underline v=0<4$.

- **Grim trigger (Nash reversion):** $\delta\ge\frac{9-6}{9-4}=\frac35$.
- **One-period stick $(X,X)$:** $u^c=6$, $d^c=9$, $u^p=-1$, $d^p=0$ (best reply to $X$ is $D$).
  Cooperation: $3\le7\delta$, $\delta\ge\frac37\approx0.43$. Punishment: $0-(-1)=1\le7\delta$, $\delta\ge\frac17$. Both: $\delta\ge\frac37<\frac35$.
- At $\delta=0.5$: grim fails ($6/0.5=12<9+0.5\cdot4/0.5=13$), while the stick works: cooperation $12\ge9+0.5(-1+0.5\cdot12)=9+2.5=11.5$; punishment $-1+0.5\cdot12=5\ge0+0.5\cdot5=2.5$.

### Recognize it when

- "Find a punishment that sustains cooperation for lower discount factors than Nash reversion", "price war followed by a return to collusion", "optimal punishment".
- Stage games with an action that hurts both players more than the stage equilibrium (flooding the market, a price below cost).

### Common mistakes

- Using a punishment profile without checking the punishment-state constraint (players must be willing to carry it out).
- Forgetting the restart: if a deviation during punishment is not punished, the stick is not credible.
- Assuming a punishment below the minmax payoff on average can be enforced: the deviator can always secure the minmax.

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Discounted payoffs and averages

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 5|Question 5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]]

### Histories and strategies

- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Grim trigger

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.1 Why the last period matters|C5.1 Why the last period matters]] · [[Listas/theory/maps/conceptual-lectures-01-09#C5.4 A cartel that cannot see its partner|C5.4 A cartel that cannot see its partner]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 6|Question 6]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### The critical discount factor

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.1 Why the last period matters|C5.1 Why the last period matters]] · [[Listas/theory/maps/conceptual-lectures-01-09#C5.2 The shadow of the future in the laboratory|C5.2 The shadow of the future in the laboratory]] · [[Listas/theory/maps/conceptual-lectures-01-09#C5.4 A cartel that cannot see its partner|C5.4 A cartel that cannot see its partner]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 9|Question 9]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### One-shot deviation check

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### Tit-for-tat and other strategies

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 6|Question 6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Folk theorem

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.1 What three results say, and what they do not|C6.1 What three results say, and what they do not]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]]

### Probability of continuation

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.2 The shadow of the future in the laboratory|C5.2 The shadow of the future in the laboratory]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]]

### Feasible and minmax payoffs

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]

### Penal codes harsher than Nash reversion

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
<!-- used-in:end -->
