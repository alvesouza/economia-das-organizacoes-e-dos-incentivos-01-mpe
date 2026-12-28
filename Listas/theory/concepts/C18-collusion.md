---
tags: [theory, concept]
date: 2026-12-05
---

# Collusion and cartel stability

A cartel is a promise between competitors to restrain output or keep prices high. No court will
enforce it, and in a single meeting every member gains by breaking it, so the one-shot game
predicts competition. When the firms meet again and again, a member who cheats today can be
punished tomorrow, and the cartel holds if the discounted loss from the punishment exceeds the
one-period gain from cheating. This note turns that comparison into a cutoff for the discount factor:
first for any stage game, then for Bertrand and Cournot competition, with harsher and shorter
punishments, and finally with the market features (number of firms, frequency, growth, detection,
multimarket contact) that move the cutoff, and the price wars that noisy monitoring makes unavoidable. Reach for it when a question describes firms that "meet
repeatedly", "agree to split the monopoly profit", "revert to competition after a deviation", or
asks for "the lowest discount factor that sustains collusion".

**Prerequisites:** [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|C17 · grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|C17 · the critical discount factor]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|C17 · one-shot deviation check]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · Cournot duopoly]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07 · Cournot against monopoly]] · [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · Bertrand undercutting]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|M05 · present value]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]].
**Lecture notes:** [[Notas/L06/L06-01-recap-grim-trigger|L06 · recap: grim trigger and the cutoff]] · [[Notas/L06/L06-02-cournot-collusion|L06 · Cournot collusion]] · [[Notas/L06/L06-03-bertrand-market-structure|L06 · Bertrand collusion and market structure]] · [[Notas/L06/L06-04-punishments-price-wars|L06 · punishments and price wars]] · [[Notas/L06/L06-08-relational-contracts|L06 · the unifying inequality]].
**Books:** Tadelis §10.4 Application: Tacit Collusion (p. 201); Gibbons §2.3.C Collusion between Cournot Duopolists (p. 102); Cabral Ch. 9, §9.1 Stability of collusive agreements (p. 218), §9.2 Price wars (p. 222), §9.3 Factors that facilitate collusion (p. 227); MWG §12.D Repeated Interaction (p. 400); Muñoz-Garcia & Toro-Gonzalez Ch. 6 (collusion, pp. 278–290).

## The cartel as a repeated prisoners dilemma

### Statement

Take a stage game played by $n$ firms in periods $t=1,2,\dots$, each firm discounting the next period
by $\delta\in(0,1)$. Define, for firm $i$:

- $\pi_i^c$: its per-period profit when every firm follows the **collusive profile** $a^c$ (the
  cartel agreement);
- $\pi_i^d=\max_{a_i}\pi_i(a_i,a_{-i}^c)$: its **best one-period deviation profit** when the others
  stick to the agreement;
- $\pi_i^N$: its profit in a **static Nash equilibrium** $a^N$ of the stage game (the punishment).

The collusive profile is a **cartel problem** when $\pi_i^d>\pi_i^c>\pi_i^N$: the agreement beats
competition, but it is not itself a Nash equilibrium of the stage game, because each firm gains by
deviating. This is the prisoners' dilemma structure
([[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02]]).

**Grim trigger (Nash reversion).** Play $a^c$ in period 1 and in every period in which every firm
has always played $a^c$; after any deviation, play $a^N$ forever.

**Result.** The grim-trigger profile is a subgame-perfect equilibrium if and only if, for every firm
$i$,
$$\frac{\pi_i^c}{1-\delta}\ \ge\ \pi_i^d+\frac{\delta\,\pi_i^N}{1-\delta}
\quad\Longleftrightarrow\quad
\delta\ \ge\ \delta_i^*\equiv\frac{\pi_i^d-\pi_i^c}{\pi_i^d-\pi_i^N}.$$
Two equivalent forms are useful:
$$\underbrace{\pi_i^d-\pi_i^c}_{\text{gain from cheating today}}\ \le\ \frac{\delta}{1-\delta}\,\underbrace{(\pi_i^c-\pi_i^N)}_{\text{loss per punished period}}
\qquad\text{and}\qquad
\pi_i^c\ \ge\ (1-\delta)\,\pi_i^d+\delta\,\pi_i^N .$$
The cartel is stable when $\delta\ge\max_i\delta_i^*$: the firm with the highest cutoff is the weak
link.

### Intuition

Each period a member weighs a one-time gain (the deviation profit minus its cartel share) against a
permanent loss (its cartel share minus the competitive profit, every period from tomorrow on). The
gain is immediate; the loss is in the future and is worth less the more the firm discounts. So the
cartel survives only among firms patient enough, and the cutoff is "temptation over temptation plus
stake" measured in profits.

### Derivation

1. **The punishment phase is an equilibrium of its own subgame.** After a deviation, every firm plays
   the static Nash profile $a^N$ forever, whatever happens. Each period's choice then has no effect
   on the future, so the best a firm can do in each period is a static best response to $a^N_{-i}$,
   which is $a^N_i$ by definition of Nash equilibrium. Repeating a stage Nash equilibrium after every
   history is subgame perfect ([[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|C17 · grim trigger]]).
2. **On the path, use the one-shot deviation principle.** A profile is subgame perfect if no player
   gains from deviating in a single period and then returning to the strategy
   ([[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|C14]],
   [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|C17]]). In the cooperative
   phase, the best single-period deviation earns $\pi_i^d$ today; it triggers $a^N$ forever, and
   "returning to the strategy" now means playing $a^N_i$, which earns $\pi_i^N$ in each later period.
3. **Value of conforming.** The stream $\pi_i^c,\pi_i^c,\dots$ is worth
   $$\pi_i^c+\delta\pi_i^c+\delta^2\pi_i^c+\cdots=\pi_i^c\,(1+\delta+\delta^2+\cdots)=\frac{\pi_i^c}{1-\delta},$$
   factoring out $\pi_i^c$ and using the infinite geometric sum $\sum_{k\ge0}\delta^k=1/(1-\delta)$ for
   $0<\delta<1$ ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · infinite geometric sum]]).
4. **Value of deviating.** $\pi_i^d$ today plus $\pi_i^N$ from period 2 on:
   $$\pi_i^d+\delta\pi_i^N+\delta^2\pi_i^N+\cdots=\pi_i^d+\delta\pi_i^N(1+\delta+\cdots)=\pi_i^d+\frac{\delta\pi_i^N}{1-\delta}$$
   (factor $\delta\pi_i^N$ out of the tail, then the same geometric sum;
   [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|M05 · present value]]).
5. **Compare.** Conforming is optimal iff
   $\dfrac{\pi_i^c}{1-\delta}\ge\pi_i^d+\dfrac{\delta\pi_i^N}{1-\delta}$.
6. **Clear the denominator.** Multiply both sides by $1-\delta>0$; the inequality keeps its direction
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]):
   $\pi_i^c\ge(1-\delta)\pi_i^d+\delta\pi_i^N$. This is the **average-payoff form**.
7. **Expand and collect the $\delta$ terms.** $\pi_i^c\ge\pi_i^d-\delta\pi_i^d+\delta\pi_i^N$, so
   adding $\delta\pi_i^d-\delta\pi_i^N-\pi_i^c$ to both sides gives
   $\delta(\pi_i^d-\pi_i^N)\ge\pi_i^d-\pi_i^c$.
8. **Divide by $\pi_i^d-\pi_i^N>0$** (positive because $\pi_i^d>\pi_i^c>\pi_i^N$), direction kept:
   $$\delta\ \ge\ \frac{\pi_i^d-\pi_i^c}{\pi_i^d-\pi_i^N}=\delta_i^*.$$
   ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · solving for a threshold]].)
9. **The temptation-versus-stake form.** Start again from step 5 and subtract
   $\pi_i^c+\delta\pi_i^N/(1-\delta)$ from both sides: the left side becomes
   $\frac{\pi_i^c}{1-\delta}-\pi_i^c-\frac{\delta\pi_i^N}{1-\delta}=\frac{\pi_i^c-(1-\delta)\pi_i^c-\delta\pi_i^N}{1-\delta}=\frac{\delta(\pi_i^c-\pi_i^N)}{1-\delta}$,
   and the right side becomes $\pi_i^d-\pi_i^c$. Hence
   $\pi_i^d-\pi_i^c\le\frac{\delta}{1-\delta}(\pi_i^c-\pi_i^N)$.
10. **Why $\delta_i^*\in(0,1)$.** The numerator $\pi_i^d-\pi_i^c$ is positive and smaller than the
    denominator $\pi_i^d-\pi_i^N$ because $\pi_i^c>\pi_i^N$. So a cutoff strictly between 0 and 1
    always exists: patient enough firms can always collude (a special case of the
    [[Listas/theory/concepts/C17-infinitely-repeated#Folk theorem|folk theorem]]).

### Generic illustration

Two firms each choose a High or Low price. Stage payoffs (firm 1, firm 2):

| | High | Low |
|---|---|---|
| **High** | $10,\ 10$ | $2,\ 14$ |
| **Low** | $14,\ 2$ | $5,\ 5$ |

- Low strictly dominates High ($14>10$, $5>2$), so the unique stage equilibrium is (Low, Low) with
  $\pi^N=5$; the cartel (High, High) gives $\pi^c=10$; the best deviation from it gives $\pi^d=14$.
- Cutoff: $\delta^*=\dfrac{14-10}{14-5}=\dfrac49\approx0.444$.
- Check at $\delta=0.5$: conforming $10/0.5=20$; deviating $14+0.5\cdot5/0.5=14+5=19$. Conform.
- Check at $\delta=0.4$: conforming $10/0.6=16.67$; deviating $14+0.4\cdot5/0.6=14+3.33=17.33$.
  Deviate. Both checks agree with $0.4<4/9<0.5$.

### Recognize it when

- Firms "meet every period", "play the game indefinitely", "a deviation is followed by competition
  forever / by the static equilibrium".
- The question asks for "the minimum $\delta$", "for which discount factors" a split, a price or an
  output can be sustained.
- The stage game has a profile both players prefer to the Nash equilibrium but which each would
  break if he could.

### Common mistakes

- Forgetting that the deviator also collects $\pi^N$ (not zero) in the punishment periods: zero is
  right only when the stage equilibrium gives zero profit (Bertrand).
- Using the deviator's profit when the rivals **also** deviate, instead of the best response to the
  rivals' cartel action.
- Writing the deviation stream as $\pi^d/(1-\delta)$: the deviator earns $\pi^d$ only once; after
  that the rivals punish.
- Checking only the cooperative phase. The punishment must also be a best response; Nash reversion
  passes automatically, harsher punishments do not.
- Dividing by $\pi^d-\pi^N$ without checking its sign.

## Bertrand collusion

### Statement

$n\ge2$ identical firms sell a homogeneous good at constant marginal cost $c$ to market demand
$D(p)$, continuous and decreasing. Let $\pi(p)=(p-c)D(p)$ be industry profit at a common price $p$,
maximized at the monopoly price $p^m$ with $\pi^m=\pi(p^m)>0$. In the stage game the lowest price
takes the whole market and ties split it equally; its unique Nash equilibrium is $p=c$ with zero
profit ([[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08]]).

**Result.** All firms pricing at $p^m$ forever, with reversion to $p=c$ after any deviation, is a
subgame-perfect equilibrium iff
$$\frac{\pi^m/n}{1-\delta}\ \ge\ \pi^m\quad\Longleftrightarrow\quad\delta\ \ge\ 1-\frac1n .$$
More generally, with collusive market shares $s_i$ ($\sum_is_i=1$), firm $i$ conforms iff
$\delta\ge1-s_i$, so the firm with the **smallest** share sets the cutoff. Every collusive price
$p\in(c,p^m]$ has the same cutoff (the condition does not depend on $p$): Bertrand collusion is
"all or nothing" (MWG Prop. 12.D.2, p. 403).

### Intuition

A Bertrand cheater shaves the price by a hair and takes the whole market, so the temptation is the
entire cartel profit, while the punishment is the harshest possible (zero forever). With $n$ firms
the cartel share shrinks to $1/n$ but the cheater's prize does not, so more firms need more
patience.

### Derivation

1. **Cartel share.** At the common price $p^m$ the firms split demand equally, each earning
   $\pi^m/n$ per period; the stream is worth $\dfrac{\pi^m/n}{1-\delta}$ (step 3 of the previous
   section).
2. **Best deviation, from above.** A deviation price $p>p^m$ sells nothing (someone else is cheaper):
   profit 0. A deviation price $p<p^m$ takes the whole market and earns $\pi(p)\le\pi^m$, because
   $p^m$ maximizes $\pi$. So no deviation earns more than $\pi^m$.
3. **Best deviation, approached.** Undercut to $p^m-\varepsilon$ with $\varepsilon>0$ small: profit
   $\pi(p^m-\varepsilon)=(p^m-\varepsilon-c)D(p^m-\varepsilon)$. As $\varepsilon\to0$ this tends to
   $\pi(p^m)=\pi^m$ because $\pi$ is continuous (a product of continuous functions). So the deviation
   profit can be made as close to $\pi^m$ as one likes: its supremum is $\pi^m$.
4. **Punishment.** After a deviation every firm prices at $c$ forever and earns 0, so the deviator
   collects at most $\pi^m$ today and 0 after.
5. **Compare.** Conforming beats every deviation iff $\dfrac{\pi^m/n}{1-\delta}\ge\pi^m$ (if it holds
   with equality, every actual deviation earns strictly less than $\pi^m$ and still does not pay).
6. **Divide by $\pi^m>0$:** $\dfrac{1}{n(1-\delta)}\ge1$.
7. **Multiply by $n(1-\delta)>0$:** $1\ge n(1-\delta)$, i.e. $1-\delta\le\frac1n$.
8. **Rearrange:** $\delta\ge1-\frac1n$. The same line in the template of the previous section:
   $\pi^c=\pi^m/n$, $\pi^d=\pi^m$, $\pi^N=0$, so
   $\delta^*=\dfrac{\pi^m-\pi^m/n}{\pi^m-0}=1-\frac1n$.
9. **Any collusive price.** Replace $p^m$ by any $p\in(c,p^m]$: share $\pi(p)/n$, deviation
   supremum $\pi(p)$ (undercutting $p$ slightly; undercutting further only lowers profit because
   $\pi$ is increasing below $p^m$ when it is single-peaked). Dividing by $\pi(p)>0$ gives the same
   $\delta\ge1-1/n$: if collusion at any price above cost is sustainable, so is the monopoly price.
10. **Unequal shares.** If firm $i$'s collusive share is $s_i$: $\dfrac{s_i\pi^m}{1-\delta}\ge\pi^m\iff s_i\ge1-\delta\iff\delta\ge1-s_i$.
    The binding constraint is $\delta\ge1-\min_is_i$.

### Generic illustration

Demand $D(p)=40-p$, marginal cost $c=10$, $n=6$ firms.

- Industry profit $\pi(p)=(p-10)(40-p)$. FOC: $\frac{d}{dp}\big[(p-10)(40-p)\big]=(40-p)-(p-10)=50-2p=0$
  (product rule, [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]), so $p^m=25$
  and $\pi^m=15\cdot15=225$. SOC: second derivative $-2<0$.
- Cartel share $225/6=37.5$ per period; deviation supremum 225; punishment 0.
- Cutoff $1-1/6=5/6\approx0.833$. Check at $\delta=5/6$: $37.5/(1/6)=225$, exactly the deviation
  supremum.
- Unequal shares $(0.5,0.3,0.2)$ among three firms: cutoffs $0.5,0.7,0.8$; the cartel needs
  $\delta\ge0.8$, set by the smallest firm.

### Recognize it when

- Firms set **prices** for a homogeneous good and "the lowest price gets the whole market".
- The punishment is "the static Bertrand equilibrium" or "marginal-cost pricing forever".
- The question varies $n$, or asks which member of an unequal cartel is the first to break it.

### Common mistakes

- Giving the deviator $\pi^m/n$ or a Cournot-style best response: in Bertrand the undercutter takes
  (almost) all of $\pi^m$.
- Treating the deviation price as exactly $p^m$: at $p^m$ the deviator ties and shares; it must go
  slightly below, and the supremum argument handles the "slightly".
- Concluding that a lower collusive price is easier to sustain: in homogeneous Bertrand the cutoff
  does not depend on the price.
- Forgetting the punishment profit is zero only because Bertrand equilibrium prices at cost; with
  capacity limits or differentiated goods it is positive.

## Cournot collusion and punishments

### Statement

Linear Cournot duopoly: inverse demand $P(Q)=a-Q$ for $Q<a$, constant marginal cost $c<a$, no fixed
cost. From [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07]] and
[[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07 · against monopoly]]
(re-derived below):

| Profile | Output per firm | Profit per firm |
|---|---|---|
| Cournot–Nash | $q^C=\frac{a-c}{3}$ | $\pi^C=\frac{(a-c)^2}{9}$ |
| Cartel: half the monopoly output | $\frac{q^m}{2}=\frac{a-c}{4}$ | $\frac{\pi^m}{2}=\frac{(a-c)^2}{8}$ |
| Best deviation against $\frac{a-c}{4}$ | $q^d=\frac{3(a-c)}{8}$ | $\pi^d=\frac{9(a-c)^2}{64}$ |

**Nash reversion** (Gibbons (2.3.2), p. 103): the cartel is a subgame-perfect equilibrium iff
$$\delta\ \ge\ \frac{\pi^d-\pi^m/2}{\pi^d-\pi^C}=\frac{9}{17}\approx0.529,$$
whatever $a$ and $c$.

**Finite punishment of $T$ periods.** If a deviation is punished by $T$ periods of Cournot play
followed by a return to the cartel, the condition is
$$\pi^d-\frac{\pi^m}{2}\ \le\ \Big(\frac{\pi^m}{2}-\pi^C\Big)\big(\delta+\delta^2+\cdots+\delta^T\big)=\Big(\frac{\pi^m}{2}-\pi^C\Big)\frac{\delta(1-\delta^T)}{1-\delta}.$$

**Carrot and stick** (Abreu; Gibbons (2.3.3)–(2.3.4), pp. 105–106): after a deviation each firm
produces a large output $x$ for one period (the stick), then returns to the cartel if both did so;
any deviation from the stick restarts it. Writing $\pi(x)$ for each firm's profit when both produce
$x$ and $\pi^{d}(x)$ for the best one-period deviation against $x$, it is subgame perfect iff
$$\text{(cartel phase)}\quad \pi^d-\frac{\pi^m}{2}\ \le\ \delta\Big(\frac{\pi^m}{2}-\pi(x)\Big),
\qquad
\text{(stick phase)}\quad \pi^{d}(x)-\pi(x)\ \le\ \delta\Big(\frac{\pi^m}{2}-\pi(x)\Big).$$

### Intuition

Cournot competition is gentler than Bertrand: the punishment leaves each firm a positive profit,
and a cheater who expands output depresses the price on its own sales, so its gain is smaller. The
two effects work in opposite directions on the cutoff. A shorter punishment is a weaker threat and
needs more patience; a harsher one-period stick can be stronger than Nash reversion, but the
punishers must be willing to carry it out, which is the second inequality.

### Derivation

**Cournot profits** ([[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07]]).

1. Firm $i$'s profit is $\pi_i=(a-q_i-q_j-c)\,q_i=(a-c-q_j)q_i-q_i^2$ (expand the product).
2. Hold $q_j$ fixed ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]])
   and differentiate in $q_i$ (power and sum rules,
   [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]):
   $\partial\pi_i/\partial q_i=a-c-q_j-2q_i$. Second derivative $-2<0$: concave, so the FOC gives the
   maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).
3. FOC $=0$: best response $q_i=\dfrac{a-c-q_j}{2}$.
4. Symmetric guess $q_i=q_j=q$ ([[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03]]):
   $q=\frac{a-c-q}{2}\Rightarrow2q=a-c-q\Rightarrow3q=a-c\Rightarrow q^C=\frac{a-c}{3}$.
5. Price $a-2\cdot\frac{a-c}{3}=\frac{a+2c}{3}$, margin $\frac{a+2c}{3}-c=\frac{a-c}{3}$, profit
   $\pi^C=\frac{a-c}{3}\cdot\frac{a-c}{3}=\frac{(a-c)^2}{9}$.

**Monopoly and the cartel split.**

6. A monopolist maximizes $(a-Q-c)Q$: derivative $a-c-2Q=0\Rightarrow Q^m=\frac{a-c}{2}$; price
   $\frac{a+c}{2}$; margin $\frac{a-c}{2}$; $\pi^m=\frac{(a-c)^2}{4}$.
7. Splitting equally: each produces $\frac{a-c}{4}$ and earns $\frac{\pi^m}{2}=\frac{(a-c)^2}{8}$.
   Check $\frac{(a-c)^2}{8}>\frac{(a-c)^2}{9}$: the cartel beats Cournot.

**Best deviation against the cartel.**

8. With $q_j=\frac{a-c}{4}$, the best response of step 3 is
   $q^d=\frac{a-c-\frac{a-c}{4}}{2}=\frac{\frac34(a-c)}{2}=\frac{3(a-c)}{8}$.
9. Total output $\frac{3(a-c)}{8}+\frac{2(a-c)}{8}=\frac{5(a-c)}{8}$, price
   $a-\frac{5(a-c)}{8}$, margin $a-c-\frac{5(a-c)}{8}=\frac{3(a-c)}{8}$, profit
   $\pi^d=\frac{3(a-c)}{8}\cdot\frac{3(a-c)}{8}=\frac{9(a-c)^2}{64}$.

**The Nash-reversion cutoff.**

10. Plug into $\delta^*=\frac{\pi^d-\pi^c}{\pi^d-\pi^N}$ (first section) with $\pi^c=\pi^m/2$ and
    $\pi^N=\pi^C$. Write $K=(a-c)^2>0$:
    numerator $\frac{9K}{64}-\frac{K}{8}=\frac{9K-8K}{64}=\frac{K}{64}$;
    denominator $\frac{9K}{64}-\frac{K}{9}=\frac{81K-64K}{576}=\frac{17K}{576}$ (common denominator
    $576=64\cdot9$).
11. Divide: $\delta^*=\frac{K/64}{17K/576}=\frac{576}{64\cdot17}=\frac{9}{17}$. $K$ cancels, so the
    cutoff is the same for every linear demand and cost.

**Finite punishment of $T$ periods.**

12. Compare the two streams only where they differ. Conforming: $\frac{\pi^m}{2}$ in periods
    $0,1,\dots,T$ (today and the $T$ periods that would have been punished). Deviating: $\pi^d$
    today and $\pi^C$ in periods $1,\dots,T$. From period $T+1$ on both paths are back in the cartel
    and identical, so they cancel.
13. Conform iff $\frac{\pi^m}{2}(1+\delta+\cdots+\delta^T)\ge\pi^d+\pi^C(\delta+\cdots+\delta^T)$.
    Move terms: $\pi^d-\frac{\pi^m}{2}\le\big(\frac{\pi^m}{2}-\pi^C\big)(\delta+\cdots+\delta^T)$.
14. The finite geometric sum: $\delta+\cdots+\delta^T=\delta\frac{1-\delta^T}{1-\delta}$
    ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]]).
15. Since $\delta^T\to0$ as $T\to\infty$, the right side rises to $\frac{\delta}{1-\delta}(\frac{\pi^m}2-\pi^C)$,
    the grim-trigger condition. For finite $T$ the right side is smaller, so the cutoff is higher.
    During the punishment, playing Cournot is a best response because each punishment period is a
    stage Nash equilibrium and nothing a firm does then changes the date of return
    (if the strategy restarts the punishment after a deviation during it, deviating only lowers the
    payoff further).

**Carrot and stick.**

16. Profits at the stick: both produce $x$, price $a-2x$ (assume $2x<a$), so
    $\pi(x)=(a-2x-c)x$. The best deviation against $x$: maximize $(a-q-x-c)q$, FOC $a-c-x-2q=0$,
    $q=\frac{a-c-x}{2}$ (for $x<a-c$), profit
    $\pi^{d}(x)=\frac{a-c-x}{2}\cdot\frac{a-c-x}{2}=\frac{(a-c-x)^2}{4}$ (price $a-q-x$, margin
    $a-c-x-q=\frac{a-c-x}{2}$).
17. **Cartel phase.** Conform: $\frac{\pi^m}2$ today, $\frac{\pi^m}2$ tomorrow, cartel after.
    Deviate: $\pi^d$ today, $\pi(x)$ tomorrow (the stick), cartel after. Cancel the common tail:
    $\frac{\pi^m}2+\delta\frac{\pi^m}2\ge\pi^d+\delta\pi(x)\iff\pi^d-\frac{\pi^m}2\le\delta\big(\frac{\pi^m}2-\pi(x)\big)$.
18. **Stick phase.** Conform: $\pi(x)$ today, cartel from tomorrow. Deviate: $\pi^{d}(x)$ today,
    the stick again tomorrow, cartel after. Cancel the common tail from the day after tomorrow:
    $\pi(x)+\delta\frac{\pi^m}2\ge\pi^{d}(x)+\delta\pi(x)\iff\pi^{d}(x)-\pi(x)\le\delta\big(\frac{\pi^m}2-\pi(x)\big)$.
19. A harsher stick (larger $x$, lower $\pi(x)$) relaxes step 17 but tightens step 18: the firms
    must find it worth enduring one bad period to get back to the cartel.

**The most profitable cartel below the cutoff (method).** If $\delta<9/17$, the firms can still
sustain a symmetric output $q$ between $\frac{a-c}4$ and $q^C$: replace $\frac{\pi^m}{2}$ by
$\pi(q)=(a-c-2q)q$ and $\pi^d$ by the best deviation against $q$, $\frac{(a-c-q)^2}{4}$ (step 16 with
$x=q$), in the grim-trigger condition, and pick the lowest $q$ that satisfies it (Gibbons p. 104).
The condition binds at the optimum, so this is solving one equation in $q$.

### Generic illustration

$P=50-Q$, $c=14$, so $a-c=36$.

- Cournot: $q^C=12$, price $26$, profit $(26-14)\cdot12=144=36^2/9$.
- Cartel: $Q^m=18$, price $32$, each firm $9$ units and profit $162=36^2/8$.
- Deviation against 9: $q^d=(36-9)/2=13.5$, total $22.5$, price $27.5$, profit
  $13.5\cdot13.5=182.25=9\cdot36^2/64$.
- Cutoff $\frac{182.25-162}{182.25-144}=\frac{20.25}{38.25}=0.5294=\frac9{17}$, as the general formula
  says.

### Recognize it when

- Firms choose **quantities** and "agree to produce half the monopoly output".
- A punishment is "Cournot forever", "Cournot for $T$ periods", or "a price war of one period
  followed by a return to collusion".
- The question asks whether a harsher or shorter punishment changes the patience required.

### Common mistakes

- Using the monopoly output as the deviation: the deviator best-responds to the rival's cartel
  output ($\frac38(a-c)$, not $\frac12(a-c)$ or $\frac14(a-c)$).
- Mixing per-firm and industry profits (using $\pi^m$ instead of $\pi^m/2$ for the cartel share).
- For a $T$-period punishment, comparing infinite streams without cancelling the identical tail, or
  counting the punishment periods as $1,\dots,T+1$.
- Checking only the cartel phase of carrot and stick: the stick phase must also be self-enforcing.
- Leaving a price negative at a large stick output: $P(Q)=a-Q$ holds only for $Q<a$.

## Number of firms demand and monitoring

### Statement

The cutoff is a function of the market's features. With the template
$\pi^d-\pi^c\le\frac{\delta}{1-\delta}(\pi^c-\pi^N)$:

1. **Number of firms.** In Bertrand, $\delta^*=1-\frac1n$ rises with $n$; read backwards, a given
   $\delta$ sustains collusion among at most $n\le\frac{1}{1-\delta}$ firms.
2. **What $\delta$ is made of** (Cabral (9.5), p. 220): with annual interest rate $r$, $f$ price
   changes per year, per-period demand growth $g$ and per-period probability $h$ that the market
   disappears,
   $$\delta=\frac{(1+g)(1-h)}{1+r/f}.$$
   Collusion is easier with frequent interaction, growing demand and a stable industry.
3. **Detection lag.** If a deviation is seen by the rivals only after $k$ periods, in Bertrand the
   deviator earns $\pi^m$ for $k+1$ periods and collusion holds iff
   $$\delta^{k+1}\ \ge\ 1-\frac1n .$$
   Monitoring that is not only slow but **noisy** is the next section.

### Intuition

Anything that makes the future weigh more (frequent meetings, growth, survival) or the cheat pay
less (fewer rivals to steal from, fast detection) helps the cartel. More firms shrink each member's
share without shrinking the prize from undercutting. Slow detection lets a cheater collect for
longer before the punishment starts.

### Derivation

**Monotonicity in $n$.**

1. $\delta^*(n+1)-\delta^*(n)=\big(1-\frac1{n+1}\big)-\big(1-\frac1n\big)=\frac1n-\frac1{n+1}=\frac{(n+1)-n}{n(n+1)}=\frac{1}{n(n+1)}>0$.
2. Inverting $\delta\ge1-\frac1n$: $\frac1n\ge1-\delta$; both sides positive, so taking reciprocals
   reverses the inequality ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]):
   $n\le\frac1{1-\delta}$.

**Cabral's discount factor** ([[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05 · discount factor as patience or continuation]]).

3. One period lasts $1/f$ years, so the per-period interest rate is $r/f$ and one unit of money next
   period is worth $\frac{1}{1+r/f}$ today.
4. Next period's profit is $(1+g)$ times this period's (growth).
5. It arrives only if the market survives, which happens with probability $1-h$; the expected value
   multiplies by $1-h$ ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
6. Multiply the three factors: next period's expected profit is worth
   $\frac{(1+g)(1-h)}{1+r/f}$ times this period's, which is the effective $\delta$.
7. Signs: the numerator rises with $g$ and falls with $h$; the denominator falls as $f$ rises and
   rises with $r$. So $\delta$ increases in $f,g$ and decreases in $h,r$.
8. With $g=h=0$: $\frac{1}{1-\delta}=\frac{1}{1-\frac{1}{1+r/f}}=\frac{1+r/f}{r/f}=1+\frac{f}{r}$, so the
   largest Bertrand cartel is $n\le1+f/r$.

**Detection lag.**

9. Conform: $\frac{\pi^m}{n}$ forever, worth $\frac{\pi^m/n}{1-\delta}$.
10. Deviate: $\pi^m$ in periods $0,1,\dots,k$ (undetected), then 0 forever:
    $\pi^m(1+\delta+\cdots+\delta^k)=\pi^m\frac{1-\delta^{k+1}}{1-\delta}$
    ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite sum]]).
11. Compare, multiply by $\frac{1-\delta}{\pi^m}>0$: $\frac1n\ge1-\delta^{k+1}\iff\delta^{k+1}\ge1-\frac1n$.
    With $k=0$ this is the earlier cutoff; since $\delta^{k+1}<\delta$, any lag tightens it.

### Generic illustration

Interest $r=8\%$ a year, prices reset weekly ($f=52$), no growth, no exit.

- $\delta=\frac{1}{1+0.08/52}=0.99846$, so $n\le1+52/0.08=651$ firms could sustain the monopoly price
  with immediate detection.
- With a detection lag of $k=4$ weeks: $\delta^5=0.99234$, and the condition $\delta^5\ge1-\frac1n$
  becomes $n\le\frac{1}{1-\delta^5}=130.6$, so at most 130 firms. A one-month lag cuts the
  sustainable cartel by a factor of five.

### Recognize it when

- A question compares industries by number of firms, frequency of price changes, growth, risk of
  obsolescence, transparency of prices or detection delays.
- "Observed with a lag", "prices are revised every week / once a year".
- The discount factor must be built from an interest rate and a frequency.

### Common mistakes

- Using the annual $\delta=1/(1+r)$ when prices change $f$ times a year.
- Thinking more firms make collusion harder in every model by the same formula: $1-\frac1n$ is the
  Bertrand cutoff; in Cournot the profits in all three places change with $n$ (compute them with
  [[Listas/theory/concepts/C07-cournot#n firms and the competitive limit|C07 · n firms]]).
- With a detection lag, still giving the deviator only one period of $\pi^d$.

## Imperfect monitoring and price wars

### Statement

(Green–Porter; Cabral §9.2 Price wars, p. 222; Tadelis p. 203.) Firms cannot see each other's prices or
outputs, only a noisy public signal (their own sales, the market price). A bad signal can come from a
demand shock or from a secret price cut. Consider the **trigger strategy**: collude; whenever the
signal is bad, play a **price war** (the static Nash profile, profit $\pi^N$) for $T$ periods, then
return to collusion. Let $\rho$ be the probability of a bad signal in a collusive period when nobody
cheats, and $\rho'>\rho$ the probability when a firm cheats. Write
$W_T=\pi^N(1+\delta+\cdots+\delta^{T-1})+\delta^TV$ for the value at the start of a war. Then the
value of the collusive phase solves
$$V=\pi^c+\delta\big[(1-\rho)V+\rho\,W_T\big],$$
and the trigger strategy is an equilibrium iff
$$\pi^d-\pi^c\ \le\ \delta\,(\rho'-\rho)\,(V-W_T).$$
Three consequences: **price wars happen on the equilibrium path** even though nobody cheats; the war
length $T$ trades deterrence (longer wars raise $V-W_T$) against waste (longer wars lower $V$), so the
best equilibrium uses the **shortest war that still deters**; and collusion needs $\rho'>\rho$, i.e.
cheating must make a bad signal more likely.

A different source of price wars on the path is demand fluctuation with perfect monitoring
(Rotemberg–Saloner, discussed in Cabral §9.2): the temptation is largest when current demand is high
relative to expected future demand.

### Intuition

If cheating cannot be seen, it can only be deterred by punishing whatever cheating would make likely,
and some of the time that is plain bad luck. The cartel accepts occasional wars as the price of
discipline. Wars are not evidence that someone cheated; they are what keeps everyone from cheating.

### Derivation

1. **Value at the start of a war.** $T$ periods of $\pi^N$, then the collusive value $V$ discounted
   $T$ periods: $W_T=\pi^N\frac{1-\delta^T}{1-\delta}+\delta^TV$
   ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite sum]],
   [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|M05 · delayed streams]]).
2. **Collusive value.** Today $\pi^c$. Tomorrow, with probability $1-\rho$ the signal is good and the
   cartel continues ($V$); with probability $\rho$ a war starts ($W_T$). Expected continuation, discounted:
   $\delta[(1-\rho)V+\rho W_T]$ ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
3. **Solve for $V$.** Substitute step 1 into step 2:
   $V=\pi^c+\delta(1-\rho)V+\delta\rho\pi^N\frac{1-\delta^T}{1-\delta}+\delta^{T+1}\rho V$. Collect the
   $V$ terms on the left: $V\big[1-\delta(1-\rho)-\rho\delta^{T+1}\big]=\pi^c+\delta\rho\pi^N\frac{1-\delta^T}{1-\delta}$,
   and divide by the bracket, which is positive because $\delta(1-\rho)+\rho\delta^{T+1}<\delta<1$
   ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
4. **Deviation.** A cheater earns $\pi^d$ today and raises the probability of a war tomorrow to $\rho'$:
   $\pi^d+\delta[(1-\rho')V+\rho'W_T]$ (one-shot deviation: after today it follows the strategy again).
5. **Compare** with $\pi^c+\delta[(1-\rho)V+\rho W_T]$. Subtract the common terms: conform iff
   $\pi^d-\pi^c\le\delta\big[(1-\rho)-(1-\rho')\big]V+\delta(\rho-\rho')W_T=\delta(\rho'-\rho)(V-W_T)$.
6. **During a war** each period is a stage Nash equilibrium and the return date is fixed, so playing
   $\pi^N$ is a best response (as in the $T$-period punishment of the Cournot section).
7. **Wars on the path.** In every collusive period a war starts with probability $\rho>0$ even when all
   firms conform, so the equilibrium value $V$ lies below the perfect-monitoring value
   $\frac{\pi^c}{1-\delta}$.
8. **Choosing $T$.** Raising $T$ lowers $W_T$ relative to $V$ (the war lasts longer), relaxing step 5,
   but it also lowers $V$ itself (step 3: more periods at $\pi^N<\pi^c$). If the constraint holds for
   some $T$, the firms prefer the smallest such $T$.
9. **Detection must be informative.** If $\rho'=\rho$ the right side of step 5 is zero and no trigger
   strategy deters cheating.

### Generic illustration

Stage payoffs of the first section ($\pi^c=10$, $\pi^d=14$, $\pi^N=5$), $\delta=0.9$, a bad signal with
probability $\rho=0.1$ under collusion and $\rho'=0.5$ after a secret cut. The constraint needs
$\delta(\rho'-\rho)(V-W_T)=0.36\,(V-W_T)\ge4$.

| War length $T$ | $V$ | $W_T$ | $0.36(V-W_T)$ | Deters? |
|---|---|---|---|---|
| 1 | 95.87 | 91.28 | 1.65 | no |
| 3 | 90.20 | 79.30 | 3.92 | no |
| 4 | 88.18 | 75.05 | 4.73 | yes |
| 10 | 81.52 | 60.99 | 7.39 | yes |
| $\infty$ | 76.32 | 50.00 | 9.47 | yes |

The best equilibrium uses four-period wars: value 88.18 against 100 under perfect monitoring
($10/0.1$). The gap of about 12 is the cost of the wars that happen with nobody cheating.

### Recognize it when

- "Secret price cuts", "firms observe only their own sales", "demand is random", "price wars occur from
  time to time".
- A trigger strategy fires on an observed outcome (low sales, low price) rather than on an observed
  action.
- The question asks for the optimal length of a punishment phase.

### Common mistakes

- Treating every war as a punishment of a real deviation: in equilibrium nobody deviates.
- Using the perfect-monitoring value $\pi^c/(1-\delta)$ for $V$.
- Forgetting that a deviation raises the probability of a war but does not make it certain (unless the
  signal is perfect).
- Choosing the longest possible war "to be safe": it lowers the cartel's own value.

## Multimarket contact

### Statement

(Bernheim–Whinston; Cabral §9.3, pp. 228–229.) The same firms meet in markets $m=1,\dots,M$ and a
deviation in any market is punished in **all** of them. A firm then chooses the most profitable
**set** of markets in which to deviate, and the incentive constraints are pooled: with immediate
detection everywhere, collusion holds iff
$$\sum_m(\pi_m^d-\pi_m^c)\ \le\ \frac{\delta}{1-\delta}\sum_m(\pi_m^c-\pi_m^N).$$
The pooled constraint is implied by the market-by-market ones but can hold when one of them fails.
With identical markets multimarket contact changes nothing; it helps when the markets differ
(in costs, sizes, number of rivals, detection speed, growth), because the slack of the easy markets
supports collusion in the hard ones.

### Intuition

Contact in several markets lets a firm's good behaviour in one market be secured by the threat of
losing its profits in another. If every market is equally easy to collude in, linking them multiplies
the gain from cheating and the loss from punishment by the same factor. If one market is hard, the
spare punishment power of the easy markets can be lent to it.

### Derivation

1. **Global punishment.** After any detected deviation all markets revert to $\pi_m^N$ forever, so a
   deviator loses $\sum_m(\pi_m^c-\pi_m^N)$ per punished period, whatever the set of markets in which it
   deviated.
2. **The deviator's choice.** With immediate detection in every market the punishment starts tomorrow
   in any case, so it pays to deviate in every market where $\pi_m^d>\pi_m^c$; the gain today is
   $\sum_m(\pi_m^d-\pi_m^c)$. The first section's steps applied to the sums give the pooled constraint.
3. **Pooled versus separate.** If each market satisfies
   $\pi_m^d-\pi_m^c\le\frac{\delta}{1-\delta}(\pi_m^c-\pi_m^N)$, adding the $M$ inequalities (same
   direction) gives the pooled one. The converse fails: a market with slack can cover one without.
4. **Identical markets.** Every sum is $M$ times one market's term; divide by $M>0$ and the single-market
   constraint returns.
5. **Different detection speeds.** If deviations in market $m$ are detected after $k_m$ periods, the
   deviator compares all subsets of markets: deviating in a slowly monitored market alone may beat
   deviating everywhere, because a deviation in a fast market brings the global punishment forward.
   The constraint must hold against the best subset.

### Generic illustration

Two Bertrand duopoly markets of equal size, monopoly profit 1 in each (cartel share $\frac12$ per
market), punishment profit 0. Market 1 detects a price cut at once; market 2 one period late.

- **Separately.** Market 1: $\delta\ge\frac12$. Market 2: the cheater collects 1 for two periods,
  $\frac{1/2}{1-\delta}\ge1+\delta\iff\frac12\ge1-\delta^2\iff\delta\ge\frac{1}{\sqrt2}=0.707$
  (the detection-lag formula with $k=1$, $n=2$).
- **Linked, conforming:** $\frac12+\frac12=1$ per period, worth $\frac{1}{1-\delta}$.
- **Deviate in both:** market 1's cut is seen tomorrow, so the global war starts tomorrow: $1+1=2$, then 0.
- **Deviate in market 2 only:** undetected for two periods, collusion continues in market 1 meanwhile:
  $(\frac12+1)(1+\delta)=1.5(1+\delta)$, then 0. This beats deviating in both iff $1.5(1+\delta)\ge2\iff\delta\ge\frac13$.
- **Constraints:** against deviating in both, $\frac1{1-\delta}\ge2\iff\delta\ge\frac12$; against
  deviating in market 2 only, $\frac{1}{1-\delta}\ge1.5(1+\delta)\iff1\ge1.5(1-\delta^2)\iff\delta^2\ge\frac13\iff\delta\ge0.577$.
- **Result:** linked, both markets collude for $\delta\ge0.577$; separately market 2 needed $0.707$.
  For $\delta\in[0.577,0.707)$ contact in market 1 is what sustains collusion in market 2.

### Recognize it when

- "The same firms compete in several markets / routes / regions / product lines."
- "Retaliation in another market", "spheres of influence", markets that differ in cost advantages,
  size or transparency.

### Common mistakes

- Assuming contact always helps: with identical markets it changes nothing.
- Assuming the deviator always cheats everywhere: with uneven detection the best deviation can be
  partial.
- Adding the constraints of markets that are punished separately: pooling requires the punishment to
  be global.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### The cartel as a repeated prisoners dilemma

- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]]

### Bertrand collusion

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 10|Question 10]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 12|Question 12]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Cournot collusion and punishments

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 9|Question 9]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]]

### Number of firms demand and monitoring

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.4 Results used outside their conditions|C8.4 Results used outside their conditions]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]]

### Imperfect monitoring and price wars

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.4 A cartel that cannot see its partner|C5.4 A cartel that cannot see its partner]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 10|Question 10]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]

### Multimarket contact

- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]]
<!-- used-in:end -->
