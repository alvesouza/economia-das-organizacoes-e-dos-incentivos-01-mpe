---
tags: [theory, concept]
date: 2026-12-05
---

# Finitely repeated games

A finitely repeated game is a stage game played a known, fixed number of times with every outcome
observed. Whether repetition can support behavior that is not a stage equilibrium depends on what the
last period offers: with a single stage equilibrium nothing can be promised or threatened in the last
period, so the whole game unravels from the end; with several stage equilibria the last periods can
reward and punish; and with a small doubt about a player's type, reputation can sustain cooperation
for most of a long but finite game. Reach for this note when a statement says the game is repeated
"$T$ times", "twice", "for a known number of periods", or asks whether cooperation can occur in a
finitely repeated prisoner's dilemma, chain store or similar game.

**Prerequisites:** [[Listas/theory/concepts/C14-multistage-carrot-stick#Multistage games with observed actions|C14 · multistage games]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14 · one-stage deviation principle]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#Carrot and stick in two stages|C14 · carrot and stick]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#Payoffs summed across stages|C14 · payoffs summed across stages]] · [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12 · backward induction]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · social dilemmas]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · linear in a probability]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M06-probability#Bayes' rule|M06 · Bayes' rule]]

**Lecture notes:** [[Notas/L05/L05-01-finite-repetition-unraveling|L05 · finite repetition and unraveling]] · [[Notas/L05/L05-02-two-stage-carrot-stick|L05 · two-stage carrot and stick]] · [[Notas/L04/L04-02-carrot-and-stick|L04 · carrot and stick]] · [[Notas/L06/L06-05-reputation-trust|L06 · reputation and trust]]

**Books:** Tadelis §10.1 Finitely Repeated Games (p. 190); background §17.1 Cooperation in a Finitely Repeated Prisoner's Dilemma (p. 339) · Gibbons §2.3.A Theory: Two-Stage Repeated Games (p. 82), §4.3.C Reputation in the Finitely Repeated Prisoners' Dilemma (p. 224) · MWG §12.D Repeated Interaction (p. 400).

---

## Unraveling with a unique stage equilibrium

### Statement

$G(T,\delta)$ (Tadelis Def. 10.1, p. 190): the stage game $G$ played in periods $t=1,\dots,T$, outcomes observed,
payoff $v_i=\sum_{t=1}^T\delta^{t-1}u_i(a^t)$, $\delta\in(0,1]$.

**Prop. 10.1** (Tadelis p. 192): if $G$ has a **unique** Nash equilibrium $a^N$ (counting mixed equilibria), then
$G(T,\delta)$ has a unique SPE: every player plays $a_i^N$ in every period after every history, for every $\delta$.

### Intuition

In the last period nothing comes after, so the players play the stage game itself, whose only equilibrium is $a^N$.
In the period before, everyone knows that the last period will be $a^N$ whatever happens now, so today's choices
cannot be rewarded or punished: today is a stage game too. The argument climbs back to period 1.

### Derivation

Induction on the number $k$ of periods remaining.

**Claim $P(k)$:** in every subgame that starts with $k$ periods left, after any history, the unique SPE plays $a^N$
in each of those $k$ periods.

1. **Base, $k=1$.** At period $T$ after history $h$, player $i$'s total payoff is
   $\sum_{t<T}\delta^{t-1}u_i(a^t)+\delta^{T-1}u_i(a^T)$. The first sum is fixed by $h$ (a constant $K_i$). Maximizing
   $K_i+\delta^{T-1}u_i(a^T)$ over $a_i^T$ is the same as maximizing $u_i(a^T)$: adding a constant and multiplying by
   $\delta^{T-1}>0$ preserve the ranking of actions ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]). So the subgame is strategically $G$, whose only equilibrium is $a^N$.
2. **Step.** Assume $P(k)$. Take a subgame with $k+1$ periods left, starting at period $t=T-k$ after history $h$. Any SPE
   restricted to the following $k$ periods is an SPE of those subgames, so by $P(k)$ it plays $a^N$ there, **whatever
   happens at $t$**. Player $i$'s payoff is then
   $K_i+\delta^{t-1}u_i(a^t)+\sum_{s=t+1}^T\delta^{s-1}u_i(a^N)$; the last sum does not depend on $a^t$. As in the base,
   period $t$ is strategically $G$: play $a^N$. That proves $P(k+1)$.
3. At $k=T$ the claim covers the whole game.

Why uniqueness matters at each step: if $G$ had two equilibria, the continuation could depend on today's play, and the
last sum in step 2 would depend on $a^t$ (that is [[Listas/theory/concepts/C16-finitely-repeated#Multiple stage equilibria and rewards|Multiple stage equilibria and rewards]]).

The same argument gives Selten's **chain-store paradox**: an incumbent facing $T$ entrants in sequence, each stage an
entry game with a unique SPE "enter, accommodate", accommodates every one of them; fighting early "to build a
reputation" has no value when the last entrant will surely be accommodated.

### Generic illustration

Prisoner's dilemma stage game:

| | $C$ | $D$ |
|---|---|---|
| $C$ | $6,6$ | $0,9$ |
| $D$ | $9,0$ | $2,2$ |

$D$ strictly dominates $C$ ($9>6$, $2>0$), so $(D,D)$ is the unique stage equilibrium
([[Listas/theory/concepts/C02-dominance#Strict dominance|C02]]). With $T=3$, $\delta=0.9$:

1. Period 3: $(D,D)$ after every history.
2. Period 2: future fixed at $(D,D)$, so today is the PD: $(D,D)$.
3. Period 1: same: $(D,D)$.

SPE payoff $2(1+0.9+0.81)=2\cdot2.71=5.42$ each, against $6\cdot2.71=16.26$ from cooperating in all three periods.
No choice of $\delta$ or $T$ changes this.

### Recognize it when

- A known, finite number of repetitions of a stage game with a dominant strategy or a single equilibrium.
- "Can the players cooperate in the first period of the finitely repeated game?"
- An incumbent facing a known, finite sequence of entrants.

### Common mistakes

- Proposing "cooperate until the last period, then defect" as an SPE: the period-$T-1$ defection unravels it.
- Applying the result when the stage game has several equilibria (then cooperation can be possible).
- Thinking a large $T$ or $\delta$ close to 1 helps: neither matters here.
- Forgetting to check mixed equilibria when claiming the stage equilibrium is unique.

---

## Multiple stage equilibria and rewards

### Statement

Let $G$ have two Nash equilibria, a **carrot** $a^c$ and a **stick** $a^s$, with $c_i=u_i(a^c)>s_i=u_i(a^s)$ for every $i$,
and let $a^*$ be a profile with $u_i(a^*)\ge c_i$ that is not a stage equilibrium; write
$g_i=\max_{a_i}u_i(a_i,a_{-i}^*)-u_i(a^*)>0$. In $G(T,\delta)$ consider: play $a^*$ in periods $1,\dots,T-k$ and $a^c$ in
the last $k$ periods as long as no one has deviated; after any deviation play $a^s$ in every remaining period.
This is an SPE iff, for every $i$,

$$g_i\le(c_i-s_i)\,(\delta+\delta^2+\dots+\delta^k)=(c_i-s_i)\,\frac{\delta(1-\delta^k)}{1-\delta}.$$

With $k=1$ this is the two-stage condition $g_i\le\delta(c_i-s_i)$ of [[Listas/theory/concepts/C14-multistage-carrot-stick#Carrot and stick in two stages|C14]].

### Intuition

The final periods are the only lever, and each must be a stage equilibrium. Making the reward phase longer makes the
lever stronger but leaves fewer periods for cooperation. The hardest period to support is the last cooperative one,
because only the reward phase is left to lose.

### Derivation

1. **Reward and punishment phases.** Every prescribed profile there is a stage equilibrium and future play does not
   depend on deviations within them in a way that helps the deviator (punishment continues; in the reward phase a
   deviation switches to the stick, which only lowers future payoffs). No profitable one-stage deviation
   ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14]]).
2. **A cooperative period $t$ with $m\ge0$ cooperative periods after it.** Conforming, relative to period $t$:
   $u_i(a^*)+\sum_{j=1}^m\delta^ju_i(a^*)+\sum_{j=m+1}^{m+k}\delta^jc_i$.
3. Best one-stage deviation: $u_i(a^*)+g_i$ today, then the stick for all $m+k$ remaining periods: $\sum_{j=1}^{m+k}\delta^js_i$.
4. Conforming minus deviating:
   $D(m)=-g_i+\sum_{j=1}^m\delta^j\big(u_i(a^*)-s_i\big)+\sum_{j=m+1}^{m+k}\delta^j(c_i-s_i)$.
5. **The last cooperative period binds.** Compare $D(m)$ with $D(0)=-g_i+\sum_{j=1}^k\delta^j(c_i-s_i)$. Since
   $\sum_{j=m+1}^{m+k}-\sum_{j=1}^{k}=\sum_{j=k+1}^{k+m}-\sum_{j=1}^{m}$ (both sides drop the common terms),
   $D(m)-D(0)=\sum_{j=1}^m\delta^j\big(u_i(a^*)-c_i\big)+\sum_{j=k+1}^{k+m}\delta^j(c_i-s_i)\ge0$, because $u_i(a^*)\ge c_i$ and
   $c_i>s_i$. So if $D(0)\ge0$, every $D(m)\ge0$.
6. **Condition.** $D(0)\ge0$ iff $g_i\le(c_i-s_i)\sum_{j=1}^k\delta^j$. The sum is $\delta(1+\delta+\dots+\delta^{k-1})=\delta\frac{1-\delta^k}{1-\delta}$
   (finite geometric sum, [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]).
7. **Limits.** With $\delta=1$ the sum is $k$: any $k\ge g_i/(c_i-s_i)$ works, so with a long enough game cooperation holds
   in all but a few final periods. As $k\to\infty$ (and $T$ large) the bound tends to $(c_i-s_i)\frac{\delta}{1-\delta}$.

### Generic illustration

The $C/D/P$ stage game of [[Listas/theory/concepts/C14-multistage-carrot-stick#Multistage games with observed actions|C14]]:
$u(C,C)=5$, carrot $(D,D)$ with $c=3$, stick $(P,P)$ with $s=1$, $g=1$; $u_i(a^*)=5\ge3$.

- $k=1$: $1\le2\delta$, so $\delta\ge0.5$. With $T=10$, cooperation in periods 1–9.
- $k=2$: $1\le2(\delta+\delta^2)$, i.e. $\delta^2+\delta-\tfrac12\ge0$. At $\delta=0.4$: $2(0.4+0.16)=1.12\ge1$ ✓; at $\delta=0.35$:
  $2(0.35+0.1225)=0.945<1$ ✗. The quadratic formula gives the cutoff $\delta=\frac{-1+\sqrt3}{2}\approx0.366$. With $T=10$, cooperation in periods 1–8.

A longer reward phase supports cooperation for less patient players at the cost of one cooperative period.

### Recognize it when

- The stage game of a finitely repeated game has two or more pure equilibria with different payoffs.
- "In which periods can $(x,y)$ be played?", "how many final periods must be used as a reward?"

### Common mistakes

- Using a reward that is not a stage equilibrium in the final periods.
- Checking the first period instead of the last cooperative period (the binding one when cooperation pays at least the carrot).
- Forgetting that the stick must be played in **all** remaining periods after a deviation, including what would have been cooperative periods.

---

## Reputation and finite horizons

### Statement

With complete information, a finite horizon and a unique stage equilibrium, there is no cooperation and no reputation
building ([[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|Unraveling with a unique stage equilibrium]]). With **incomplete information**, a small prior
probability that a player is a "committed" type (one who plays tit-for-tat, or always fights entry) changes this:
the rational type may imitate the committed type to keep the other side's belief favorable, and the other side may
cooperate to take advantage of the committed type later.

- **Kreps–Milgrom–Roberts–Wilson (1982)**: in the finitely repeated prisoner's dilemma with any positive probability of a
  tit-for-tat type, there is a bound on the number of periods without cooperation that does not depend on $T$; for
  long horizons the players cooperate in all but a few final periods (Gibbons §4.3.C, p. 224).
- **Kreps–Wilson, Milgrom–Roberts (1982)**: in the chain store with a possibly "tough" incumbent, the rational incumbent
  fights early entrants to keep later ones out.

The solution concept is perfect Bayesian equilibrium, with beliefs updated by Bayes' rule
([[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|C23]]).

### Intuition

Backward induction unravels cooperation because the last period is common knowledge to be "pure stage game". If the
opponent might be a type who keeps cooperating, defection today reveals rationality and loses the gains from being
mistaken for that type. Near the end those gains are small, so cooperation stops; far from the end they are large.

### Derivation

**(a) Two periods, a possible tit-for-tat type.** PD with payoffs $R$ (both $C$), $T$ (defect on a cooperator), $S$
(cooperate against a defector), $P$ (both $D$), $T>R>P>S$ (here $T$ is the temptation payoff, not the
horizon, which is 2); no discounting. Player 1 is a tit-for-tat type (plays $C$ in
period 1, then copies player 2's period-1 action) with probability $p$, rational with probability $1-p$; player 2 is
rational and does not know 1's type.

1. Period 2 is last: rational players play $D$ (dominant). The tit-for-tat type plays player 2's period-1 action.
2. Rational player 1 in period 1: player 2's period-2 action is $D$ regardless, and nothing else follows, so her period-1
   action affects nothing later: play $D$.
3. Player 2 in period 1, playing $C$ (expected values by linearity, [[Listas/theory/math/M06-probability#Expected value and linearity|M06]]):
   period 1 gives $pR+(1-p)S$; in period 2 she plays $D$, the tit-for-tat type copies her $C$ (she gets $T$), the rational type plays $D$ (she gets $P$): $pT+(1-p)P$.
4. Playing $D$: period 1 gives $pT+(1-p)P$ (tit-for-tat starts with $C$); period 2 the tit-for-tat type copies $D$: $P$ from both types.
5. $C$ minus $D$: $\big[pR+(1-p)S+pT+(1-p)P\big]-\big[pT+(1-p)P+P\big]=pR+(1-p)S-P$.
6. Player 2 cooperates in period 1 iff $pR+(1-p)S\ge P$; expand $S+p(R-S)\ge P$; subtract $S$ and divide by $R-S>0$:
   $p\ge\dfrac{P-S}{R-S}$ ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]).

Cooperation appears in the first period even though both players are rational with probability $1-p$, purely because of
the type uncertainty. With three or more periods, the rational player 1 also cooperates early to be mistaken for the
tit-for-tat type, which is the reputation effect proper (Gibbons pp. 224–232).

**(b) Two markets, a possibly tough incumbent.** Per market: entrant out gives (entrant, incumbent) $(0,M)$; entry and
accommodation $(a,\bar A)$; entry and fight $(-f,W)$; $a>0$, $f>0$, $M>\bar A>W$. The incumbent is tough (always fights)
with probability $p$, rational otherwise. Entrant 2 observes what happened in market 1. No discounting.

1. Market 2 is last: the rational incumbent accommodates ($\bar A>W$). Entrant 2 with belief $\mu$ that the incumbent is tough
   enters iff $\mu(-f)+(1-\mu)a>0$, i.e. $a>\mu(a+f)$, i.e. $\mu<\bar\mu=\frac{a}{a+f}$.
2. Suppose $p\ge\bar\mu$. Candidate: the rational type fights in market 1 if entry occurs.
3. After a fight in market 1, both types fought, so by Bayes' rule ([[Listas/theory/math/M06-probability#Bayes' rule|M06]])
   $\Pr(\text{tough}\mid\text{fight})=\frac{p\cdot1}{p\cdot1+(1-p)\cdot1}=p\ge\bar\mu$: entrant 2 stays out. The rational incumbent gets $W+M$.
4. If instead the rational type accommodated in market 1, it would reveal itself (tough types never accommodate), the posterior would be 0, entrant 2 would enter and be accommodated: $\bar A+\bar A$.
5. Fighting is optimal iff $W+M\ge2\bar A$, i.e. $M-\bar A\ge\bar A-W$: the gain from keeping market 2 is at least the cost of fighting in market 1.
6. Entrant 1 expects to be fought by both types and stays out ($-f<0$); entrant 2, seeing no entry, keeps belief $p\ge\bar\mu$ and stays out.

Under complete information ($p=0$) both markets would see entry and accommodation (unraveling). Here no one enters.
When $p<\bar\mu$ the equilibrium involves mixing by the rational incumbent (Kreps–Wilson) and is beyond this note.

### Generic illustration

(a) With $R=6$, $T=9$, $P=2$, $S=0$: player 2 cooperates in period 1 iff $p\ge\frac{2-0}{6-0}=\frac13$. At $p=0.5$:
$C$ gives $0.5\cdot6+0+0.5\cdot9+0.5\cdot2=3+4.5+1=8.5$; $D$ gives $0.5\cdot9+0.5\cdot2+2=7.5$. Cooperation wins by $1=0.5\cdot6-2$.

(b) $M=8$, $\bar A=4$, $W=2$, $a=2$, $f=8$: $\bar\mu=\frac{2}{10}=0.2$; $W+M=10\ge8=2\bar A$. With $p=0.25$ nobody enters and the
rational incumbent earns $16$ instead of $8$.

### Recognize it when

- A finitely repeated game in which a player "might be" an honest, tit-for-tat, tough or crazy type with some probability.
- "Can reputation sustain cooperation in a game with a known end?", "why do incumbents fight early entrants?"
- Questions contrasting complete-information unraveling with behavior observed in long finite games.

### Common mistakes

- Claiming reputation works under complete information in a finite game: unraveling rules it out.
- Updating beliefs after an action that both types take with probability one (the posterior equals the prior).
- Forgetting that reputation effects fade near the end: the last periods still look like the stage game.
- Using subgame perfection alone: with types, beliefs are part of the equilibrium (PBE).

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Unraveling with a unique stage equilibrium

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.1 Why the last period matters|C5.1 Why the last period matters]] · [[Listas/theory/maps/conceptual-lectures-01-09#C5.2 The shadow of the future in the laboratory|C5.2 The shadow of the future in the laboratory]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 6|Question 6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]

### Multiple stage equilibria and rewards

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.3 When nobody wants to use the stick|C5.3 When nobody wants to use the stick]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 5|Question 5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]]

### Reputation and finite horizons

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.3 Incumbents who fight|C7.3 Incumbents who fight]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]]
<!-- used-in:end -->
