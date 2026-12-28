---
tags: [theory, concept]
date: 2026-12-05
---

# Commitment, Stackelberg and entry deterrence

Moving first is valuable only if the move is observed and cannot be undone: then the others treat
it as a fact and best-respond to it. This note collects the tools for that idea: the
Stackelberg leader-follower model (substitute the follower's best response into the leader's
problem, then optimize), the comparison between moving first and moving second, the use of a costly
irreversible move to make a threat credible and keep an entrant out, and the game a decision maker
plays against her own future self when her preferences change over time. Reach for it when a
statement has a player who "commits", "moves first", "invests before", "builds capacity",
"posts a bond", "burns bridges", or plans today for choices she will make tomorrow.

**Prerequisites:** [[Listas/theory/concepts/C12-backward-induction-spe#Continuous actions in sequential games|C12 · continuous actions in sequential games]] · [[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|C12 · non-credible threats]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · the Cournot duopoly]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOCs]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06 · strategic complements and substitutes]] · [[Listas/theory/concepts/C08-bertrand#Differentiated products|C08 · differentiated products]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]]

**Lecture notes:** [[Notas/L03/L03-06-credibility-entry-commitment|L03 · credibility, entry and commitment]] · [[Notas/L03/L03-07-stackelberg|L03 · Stackelberg]] · [[Notas/L03/L03-08-time-inconsistency|L03 · time inconsistency]]

**Books:** Tadelis §8.3 Subgame-Perfect Nash Equilibrium: Examples (p. 159): 8.3.2 Stackelberg Competition (p. 160), 8.3.4 Time-Inconsistent Preferences (p. 166) · Gibbons §2.1.B Stackelberg Model of Duopoly (p. 61) · Cabral §7.2 Sequential games (p. 167; value of credible commitment pp. 169–170) · MWG §12.G Strategic Precommitments to Affect Future Competition (p. 414), Ch. 12 Appendix B Strategic Entry Deterrence and Accommodation (p. 423) · Cabral §3.4 What determines a firm's boundaries? (pp. 54–56: specific assets and the hold-up problem, p. 55) · Tadelis §16.2 Limit Pricing and Entry Deterrence (p. 323) for the incomplete-information version.

---

## Stackelberg leadership

### Statement

Two firms produce a homogeneous good. Inverse demand $P(Q)=a-bQ$ with $Q=q_1+q_2$, $a>0$, $b>0$;
constant marginal costs $c_1,c_2<a$; no fixed costs. Firm 1 (the **leader**) chooses $q_1\ge0$; firm 2
(the **follower**) observes $q_1$ and chooses $q_2\ge0$. Profits $\pi_i=(P(Q)-c_i)q_i$.

The SPE ([[Listas/theory/concepts/C12-backward-induction-spe#Continuous actions in sequential games|C12]]):

$$R_2(q_1)=\max\Big\{\frac{a-c_2-bq_1}{2b},\,0\Big\},\qquad q_1^S=\frac{a-2c_1+c_2}{2b},$$

and the outcome $q_2^S=R_2(q_1^S)=\dfrac{a+2c_1-3c_2}{4b}$ (when positive). With equal costs $c_1=c_2=c$:

$$q_1^S=\frac{a-c}{2b},\quad q_2^S=\frac{a-c}{4b},\quad P^S=\frac{a+3c}{4},\quad \pi_1^S=\frac{(a-c)^2}{8b},\quad \pi_2^S=\frac{(a-c)^2}{16b}.$$

Compare Cournot ([[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07]]): $q_i^C=\frac{a-c}{3b}$, $\pi_i^C=\frac{(a-c)^2}{9b}$.
So $\pi_1^S>\pi_i^C>\pi_2^S$ and $Q^S=\frac34\frac{a-c}{b}>Q^C=\frac23\frac{a-c}{b}$.

### Intuition

The leader knows the follower will cut back one-half unit for every extra unit the leader produces
(the follower's best response slopes down with slope $-\tfrac12$). So each extra unit of $q_1$ lowers
the price by less than under Cournot, and the leader expands. The follower, facing a large
committed $q_1$, makes the best of it with a small quantity.

### Derivation

**Step 1: the follower's best response.** Fix $q_1$.

1. Write the profit: $\pi_2=(a-bq_1-bq_2-c_2)\,q_2$.
2. Expand the product: $\pi_2=(a-c_2-bq_1)\,q_2-b\,q_2^2$.
3. Differentiate in $q_2$ holding $q_1$ fixed ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]): the first term is a constant times $q_2$, derivative $(a-c_2-bq_1)$; the second by the power rule, derivative $-2bq_2$ ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]).
4. FOC ([[Listas/theory/math/M02-optimization#First-order condition|M02]]): $(a-c_2-bq_1)-2bq_2=0$.
5. Add $2bq_2$ to both sides and divide by $2b>0$: $q_2=\dfrac{a-c_2-bq_1}{2b}$.
6. SOC: $\partial^2\pi_2/\partial q_2^2=-2b<0$, a maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
7. Corner: the formula is negative when $q_1>(a-c_2)/b$; then the best feasible choice is $q_2=0$
   ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]). Hence the $\max\{\cdot,0\}$.

**Step 2: substitute into the price.** For $q_1$ in the interior range,

1. $bq_2=b\cdot\dfrac{a-c_2-bq_1}{2b}=\dfrac{a-c_2-bq_1}{2}$ (cancel $b$).
2. $P=a-bq_1-bq_2=a-bq_1-\dfrac{a-c_2-bq_1}{2}$.
3. Common denominator: $P=\dfrac{2a-2bq_1-a+c_2+bq_1}{2}=\dfrac{a+c_2-bq_1}{2}$.

**Step 3: the leader's reduced profit.**

1. Margin: $P-c_1=\dfrac{a+c_2-bq_1}{2}-c_1=\dfrac{a-2c_1+c_2-bq_1}{2}$.
2. $\Pi_1(q_1)=\dfrac{(a-2c_1+c_2)\,q_1-b\,q_1^2}{2}$ (multiply out).
3. Differentiate term by term (power rule): $\Pi_1'(q_1)=\dfrac{(a-2c_1+c_2)-2bq_1}{2}$.
4. FOC: $(a-2c_1+c_2)-2bq_1=0$, so $q_1^S=\dfrac{a-2c_1+c_2}{2b}$ (one linear equation, [[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
5. SOC: $\Pi_1''=-b<0$.

**Step 4: the follower's quantity on the path.** Substitute $q_1^S$ in Step 1:

$$q_2^S=\frac{a-c_2-\frac{a-2c_1+c_2}{2}}{2b}=\frac{2a-2c_2-a+2c_1-c_2}{4b}=\frac{a+2c_1-3c_2}{4b}.$$

It is positive iff $c_2<\frac{a+2c_1}{3}$; otherwise the follower produces zero at $q_1^S$.

**Step 5: equal costs.** Put $c_1=c_2=c$: $q_1^S=\frac{a-c}{2b}$, $q_2^S=\frac{a-c}{4b}$, $Q^S=\frac{3(a-c)}{4b}$,
$P^S=a-\frac34(a-c)=\frac{a+3c}{4}$, margin $P^S-c=\frac{a-c}{4}$. Profits: $\pi_1^S=\frac{a-c}{4}\cdot\frac{a-c}{2b}=\frac{(a-c)^2}{8b}$,
$\pi_2^S=\frac{a-c}{4}\cdot\frac{a-c}{4b}=\frac{(a-c)^2}{16b}$. Ranking: $\frac18>\frac19>\frac1{16}$.

**Step 6: write the SPE.** Leader: $q_1^S$ (a number). Follower: $R_2(\cdot)$ (a function).

### Generic illustration

$a=50$, $b=1$, $c_1=c_2=14$, so $a-c=36$.

- Follower: $R_2(q_1)=\max\{(36-q_1)/2,\,0\}$.
- Price after substitution: $P=(50+14-q_1)/2=32-q_1/2$; margin $18-q_1/2$.
- Leader: $\Pi_1=(18-q_1/2)q_1=18q_1-\tfrac12q_1^2$; $\Pi_1'=18-q_1=0$, so $q_1=18$.
- Outcome: $q_2=9$, $Q=27$, $P=23$, $\pi_1=(23-14)\cdot18=162$, $\pi_2=9\cdot9=81$.
- Cournot benchmark: $q_i=12$, $P=26$, $\pi_i=144$. Leader $+18$, follower $-63$, total output up by 3.

### Recognize it when

- "Firm 1 chooses its output first; firm 2 observes it", "market leader", "the incumbent commits to capacity".
- A two-stage quantity (or price) game with observed first-stage choice.
- The question compares outputs, prices or profits with the simultaneous game.

### Common mistakes

- Using the leader's own Cournot best response (holding $q_2$ fixed): that gives Cournot again.
- Writing the follower's strategy as $q_2=\frac{a-c}{4b}$: that is the outcome; the strategy is $R_2(\cdot)$.
- Forgetting the follower's corner when costs are asymmetric or $q_1$ is large.
- Assuming the leader moves first in a meaningful sense when $q_1$ is **not observed**: then the game is
  simultaneous and the equilibrium is Cournot (Gibbons pp. 63–64).

---

## First-mover advantage and disadvantage

### Statement

Two-stage game: player 1 chooses $a_1$, player 2 observes and plays $R_2(a_1)$ (unique). Let
$(a_1^N,a_2^N)$ be a pure Nash equilibrium of the simultaneous version.

1. **The leader never does worse than in that Nash equilibrium**: $u_1\big(a_1^S,R_2(a_1^S)\big)\ge u_1(a_1^N,a_2^N)$.
2. **Whether the leader beats the follower** depends on the slope of $R_2$:
   - strategic substitutes ($R_2'<0$, e.g. quantities): the leader is aggressive, the follower retreats,
     leader's payoff $>$ follower's (first-mover advantage);
   - strategic complements ($R_2'>0$, e.g. prices of differentiated goods): the leader softens, the
     follower undercuts the leader slightly and can earn **more** than the leader (second-mover advantage),
     though both earn more than in the simultaneous game.
3. In games where being predictable is costly (matching pennies and other games whose only equilibrium is
   mixed), moving first observably is a disadvantage.

### Intuition

Commitment lets the leader pick any point on the follower's best-response curve, and the Nash point
is one of them, so the leader can only gain relative to Nash. But the follower also gains an
advantage: information. When the follower's best reply to a soft leader is to be slightly
aggressive, the information advantage dominates.

### Derivation

**Claim 1.** The leader's feasible set includes $a_1=a_1^N$. Since $(a_1^N,a_2^N)$ is a Nash
equilibrium, $a_2^N$ is a best response to $a_1^N$; with a unique best response, $R_2(a_1^N)=a_2^N$.
So choosing $a_1^N$ yields $u_1(a_1^N,a_2^N)$. The leader's optimum $a_1^S$ does at least as well:
$u_1(a_1^S,R_2(a_1^S))\ge u_1(a_1^N,R_2(a_1^N))=u_1(a_1^N,a_2^N)$.

**Claim 2, prices.** Demand for firm $i$: $q_i=12-2p_i+p_j$, zero costs (an illustrative linear
differentiated-products demand, [[Listas/theory/concepts/C08-bertrand#Differentiated products|C08]]).

1. Follower's profit $\pi_2=p_2(12-2p_2+p_1)=12p_2-2p_2^2+p_1p_2$.
2. Differentiate in $p_2$: $12-4p_2+p_1=0$ (power rule), so $R_2(p_1)=\dfrac{12+p_1}{4}$, slope $+\tfrac14$: complements.
3. Simultaneous benchmark: by symmetry $p=\frac{12+p}{4}$ ([[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03 · symmetric guess]]); multiply by 4: $4p=12+p$; $3p=12$; $p^N=4$. Quantity $12-8+4=8$, profit $32$ each.
4. Leader: substitute $R_2$: $q_1=12-2p_1+\frac{12+p_1}{4}=15-\frac74p_1$ (since $12+3=15$ and $-2p_1+\frac14p_1=-\frac74p_1$).
5. $\Pi_1=p_1\big(15-\tfrac74p_1\big)=15p_1-\tfrac74p_1^2$; $\Pi_1'=15-\tfrac72p_1=0$; multiply by $\tfrac27$: $p_1^S=\tfrac{30}{7}\approx4.286$. SOC $-\tfrac72<0$.
6. Leader's quantity $15-\frac74\cdot\frac{30}7=15-7.5=7.5$; profit $\frac{30}{7}\cdot7.5=\frac{225}{7}\approx32.14$.
7. Follower: $p_2=\frac{12+30/7}{4}=\frac{114/7}{4}=\frac{57}{14}\approx4.071$; quantity $12-2\cdot\frac{57}{14}+\frac{30}{7}=12-\frac{57}7+\frac{30}7=\frac{57}{7}\approx8.143$; profit $\frac{57}{14}\cdot\frac{57}{7}=\frac{3249}{98}\approx33.15$.

Ranking: follower $33.15>$ leader $32.14>$ simultaneous $32$. Claim 1 holds (leader above Nash), and the
follower wins.

**Claim 2, quantities.** From the previous section, $R_2'=-\tfrac12<0$ and $\pi_1^S=\frac{(a-c)^2}{8b}>\pi_2^S=\frac{(a-c)^2}{16b}$.

**Claim 3.** Matching pennies played sequentially: the second mover matches (or mismatches) the
observed coin and wins with certainty; the first mover gets the losing payoff, below her mixed-equilibrium
value of zero ([[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10]]).

### Generic illustration

Summary of the two computations above:

| Game | Leader | Follower | Simultaneous (each) |
|---|---|---|---|
| Quantities, $a-c=36$, $b=1$ | 162 | 81 | 144 |
| Prices, $q_i=12-2p_i+p_j$ | 32.14 | 33.15 | 32 |

### Recognize it when

- "Would firm 1 prefer to move first or second?", "value of being the leader", "who gains from the timing".
- The strategic variable is a price with differentiated goods (expect second-mover advantage) or a quantity/capacity (expect first-mover advantage).

### Common mistakes

- Claiming "moving first is always an advantage": it is never worse than the Nash payoff (with a unique
  best response), but it can be worse than the follower's payoff.
- Forgetting that the follower's information has value only if the leader's choice is observed.
- Comparing the leader with the follower's Stackelberg payoff when the question asks for the comparison with the simultaneous game (or the reverse).

---

## Entry deterrence and credible commitment

### Statement

An incumbent facing a potential entrant can deter entry only with a threat that is credible after entry
([[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|C12]]). A **commitment**
is a prior move that is observable and irreversible and that changes the committing player's own payoffs
in the later subgame. It is worth making when:

1. **(credibility)** after the commitment, fighting is optimal in the post-entry subgame, and
2. **(profitability)** the payoff from deterred entry net of the commitment's cost exceeds the payoff from
   accommodation without it.

The standard discrete form is a sunk investment of cost $k$ that raises the incumbent's payoff from
fighting by $g$ (capacity that makes a price war cheap, a bond forfeited on accommodation). The continuous
form, a committed quantity large enough to make entry unprofitable, is in
[[Listas/theory/concepts/C13-commitment-stackelberg#Limit pricing|Limit pricing]].

### Intuition

Words do not change the incumbent's incentives after entry; a sunk investment does. The cost of the
investment is the same whether or not it fights, so it does not affect the post-entry choice; what
matters is how the investment changes the **difference** between fighting and accommodating.

### Derivation

**Discrete form.** Payoffs as in [[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|C12]]:
incumbent gets $M$ if the entrant stays out, $\bar A$ if it accommodates, $W$ if it fights, with
$M>\bar A>W$; the entrant gets $a>0$ if accommodated, $-f<0$ if fought, $0$ out. Stage 0: the incumbent
chooses to invest (cost $k>0$, fighting payoff becomes $W+g$) or not; the entrant observes.

1. **No investment.** Post-entry: $\bar A>W$, accommodate. Entrant: $a>0$, enter. Incumbent gets $\bar A$.
2. **Investment, post-entry subgame.** Fight gives $W+g-k$, accommodate gives $\bar A-k$. Fight iff
   $W+g-k>\bar A-k$; add $k$ to both sides ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]): $W+g>\bar A$, i.e. $g>\bar A-W$. The cost $k$ cancels: sunk costs do not change the comparison.
3. **Investment, entrant.** If $g>\bar A-W$, entry is fought, $-f<0$, stay out: incumbent gets $M-k$. If
   $g\le\bar A-W$, entry is accommodated: incumbent gets $\bar A-k<\bar A$.
4. **Stage 0.** If $g\le\bar A-W$, investing only costs $k$: do not invest. If $g>\bar A-W$, invest iff
   $M-k>\bar A$, i.e. $k<M-\bar A$ (subtract $\bar A$ and add $k$).
5. **SPE** by cases ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]):
   invest and deter iff $g>\bar A-W$ **and** $k<M-\bar A$; otherwise no investment and accommodated entry.
   The **value of commitment** is $(M-k)-\bar A$ when positive.

Observability matters: if the entrant cannot see the investment, stage 0 and the entry decision are
effectively simultaneous; the entrant cannot condition on the investment, and the deterrent effect is lost.

### Generic illustration

$M=8$, $\bar A=4$, $W=2$, $a=3$, $f=1$. Credibility needs $g>2$; profitability needs $k<4$.
With $g=3$, $k=1$: after investing, fight $2+3-1=4$ versus accommodate $4-1=3$, so fight; the entrant
stays out; the incumbent gets $8-1=7>4$. Value of commitment $3$. With $g=2$ the threat is still not
credible and the investment would be wasted. With $g=3$, $k=5$ the threat would be credible but the
incumbent prefers to accommodate ($8-5=3<4$).

### Recognize it when

- An incumbent "can invest in capacity / sign a contract / post a bond before the entrant decides".
- "Is the threat credible? How large must the bond be? Is it worth it?"
- A discrete choice (invest or not, sign or not) observed by the entrant before it decides.

### Common mistakes

- Letting the sunk cost $k$ enter the post-entry comparison.
- Checking credibility but not profitability, or the reverse.
- Forgetting the blockaded case, where the leader deters without distorting anything.
- Treating an unobservable investment as a commitment.

---

## Time inconsistency and tying hands

### Statement

A plan made at date 0 for actions at later dates is **time consistent** if, when each date arrives, the
decision maker still wants to carry it out. Model the decision maker at each date as a separate player
("self $t$"); the consistent plan is the SPE of the game among selves ([[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|C12]]).

- **Exponential discounting**, $U_t=\sum_{k\ge0}\delta^ku_{t+k}$: plans are time consistent.
- **Quasi-hyperbolic (present-biased) discounting**, $U_t=u_t+\beta\sum_{k\ge1}\delta^ku_{t+k}$ with $0<\beta<1$ (Tadelis (8.9), p. 168): plans can be time inconsistent.
- **Tying hands**: a commitment device that removes options or penalizes some of them for a future self
  (or, in strategic settings, for oneself in front of an opponent). It is valuable precisely when the
  future self (or oneself after the opponent moves) would otherwise choose differently from the plan.

### Intuition

With exponential discounting, the relative weight of two future dates depends only on how far apart they
are, so it is the same from today and from tomorrow. Present bias gives a special discount to "now"
versus everything later: from today, both tomorrow and the day after are "later"; from tomorrow,
tomorrow is "now". The ranking flips, and a sophisticated planner who foresees the flip values
having her hands tied.

### Derivation

**Exponential plans are consistent.** Compare two streams $x=(x_1,x_2,\dots)$ and $y$ that differ only from
date 1 on.

1. Self 0 values the date-1-onward part as $\sum_{k\ge1}\delta^ku(x_k)=\delta\sum_{k\ge1}\delta^{k-1}u(x_k)$.
2. Self 1 values it as $\sum_{k\ge1}\delta^{k-1}u(x_k)$.
3. Self 0's value is self 1's value times $\delta>0$. Multiplying by a positive constant does not change
   which stream is larger ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]), so both selves rank $x$ and $y$ the same way.

**Present bias breaks it.** An action at date 1 costs $c>0$ at date 1 and pays $b>0$ at date 2.

1. Self 0 (both dates in the future): value $\beta\delta(-c)+\beta\delta^2b=\beta\delta(\delta b-c)$. Since
   $\beta\delta>0$, self 0 wants the action iff $\delta b\ge c$.
2. Self 1 (cost now, benefit later): value $-c+\beta\delta b$. Self 1 acts iff $\beta\delta b\ge c$.
3. Inconsistency iff $\beta\delta b<c\le\delta b$: self 0 plans to act, self 1 does not. With $\beta=1$ the two
   conditions coincide, matching the exponential case.
4. The SPE of the game between selves: self 1 does what condition 2 says; self 0, if it has any earlier
   choice, anticipates it.

**Tying hands.** Self 0 can arrange a penalty $p\ge0$ that self 1 pays if she does not act (a deposit
forfeited, a public promise).

1. Self 1 acts iff $-c+\beta\delta b\ge-p$, i.e. $p\ge c-\beta\delta b$ (add $p+c-\beta\delta b$ to both sides).
2. If $p$ meets this bound, self 1 acts and the penalty is never paid on the path: the device costs
   nothing in equilibrium, yet changes behavior.
3. If the device has an upfront cost $m$ to self 0, self 0 buys it iff $-m+\beta\delta(\delta b-c)\ge0$ (without
   it, self 1 does not act and the stream is zero).

The same logic in strategic settings: a firm that cannot resist accommodating an entrant, or a policy maker
who would renege on an announced policy once the public has acted, gains by removing its own options in
advance (Stackelberg quantity, capacity, delegation to an agent with different incentives).

### Generic illustration

$\delta=1$, $\beta=\tfrac12$, $c=6$, $b=8$.

- Self 0: $\delta b=8\ge6$: plans to act (value $\tfrac12(8-6)=1$).
- Self 1: $\beta\delta b=4<6$: does not act. The plan is time inconsistent.
- Penalty needed: $p\ge6-4=2$. With $p=2$ self 1 acts ($-6+4=-2\ge-2$, tie broken toward acting).
- Self 0 pays up to $m<1$ for such a device.
- Exponential check ($\beta=1$): self 1's value $-6+8=2\ge0$; the plan is carried out without any device.

### Recognize it when

- "Present bias", "$\beta$-$\delta$", "procrastination", "the plan made today is not followed tomorrow".
- "Would she pay to restrict her future choices?", "commitment device", "burn the bridges", "delegate".
- A policy maker or firm whose promise is believed only if it cannot be reversed.

### Common mistakes

- Solving the date-0 plan and reporting it as the outcome: the outcome is what the later selves actually do (backward induction over selves).
- Applying $\beta$ to the current period ($\beta$ multiplies only future periods).
- Thinking more options are always better: for a time-inconsistent planner, fewer options can raise date-0 welfare.
- Forgetting that a device must be binding (irreversible or costly to undo) to work.

---

## Hold-up and specific investment

### Statement

Player $A$ makes an investment $k\ge0$ at private cost $k$ (in money units). The investment is **specific**: it raises the
value of trading with player $B$ to $v(k)$, with $v$ increasing and strictly concave ($v'>0$, $v''<0$), but is worth
nothing outside the relationship. The terms of trade are **not** fixed by an enforceable contract before investing; they
are bargained over after $k$ is sunk, and $A$ obtains a share $\beta\in[0,1)$ of the surplus $v(k)$ (from Nash bargaining
with power $\beta$, [[Listas/theory/concepts/C15-bargaining#Nash bargaining solution|C15]], or from an alternating-offers protocol).

- Efficient investment $k^e$: $\max_k\,v(k)-k$, so $v'(k^e)=1$.
- SPE investment $k^h$: $\max_k\,\beta v(k)-k$, so $\beta v'(k^h)=1$; since $\beta<1$, $k^h<k^e$ (**underinvestment**).
- Extreme case: if $B$ makes a take-it-or-leave-it offer after investment ($\beta=0$), $A$ invests nothing.

### Intuition

Once the investment is sunk, it no longer affects $A$'s fallback, so $B$ can bargain away part of its return. $A$ pays
the whole cost but collects only a share of the benefit, and anticipating this, invests too little. The problem is a
failure of commitment: $B$ would like to promise not to expropriate, but after the investment the promise is not
credible.

### Derivation

1. **Last stage (bargaining).** With $k$ sunk, the surplus to split is $v(k)$; $A$ gets $\beta v(k)$, $B$ gets $(1-\beta)v(k)$.
   The cost $k$ does not enter: it is paid whatever the split.
2. **First stage (investment).** $A$ maximizes $\beta v(k)-k$. FOC ([[Listas/theory/math/M02-optimization#First-order condition|M02]]):
   $\beta v'(k)-1=0$. SOC: $\beta v''(k)<0$ ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
3. **Efficient benchmark.** Maximize $v(k)-k$: $v'(k^e)=1$.
4. **Comparison.** At the SPE, $v'(k^h)=1/\beta>1=v'(k^e)$. Since $v'$ is decreasing ($v''<0$), a larger $v'$ means a
   smaller $k$: $k^h<k^e$.
5. **$\beta=0$.** $A$'s payoff is $-k$, maximized at the corner $k=0$ ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).
6. **Remedies** (each restores commitment or moves the return to the investor): a long-term contract fixing the price
   before investment; vertical integration or ownership of the asset by the investor (raises $\beta$); a reputation for
   fair dealing in a repeated relationship ([[Listas/theory/concepts/C19-relational-contracts#Relational contracts|C19]]); making
   the asset less specific.

### Generic illustration

$v(k)=4\sqrt k$, so $v'(k)=\frac{2}{\sqrt k}$ (power rule with exponent $\tfrac12$, [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]).

- Efficient: $\frac2{\sqrt k}=1$, $\sqrt k=2$, $k^e=4$; total surplus $v-k=8-4=4$.
- Equal bargaining power $\beta=\tfrac12$: $\tfrac12\cdot\frac2{\sqrt k}=1$, $\sqrt k=1$, $k^h=1$; total surplus $4-1=3$; $A$ gets $2-1=1$, $B$ gets $2$.
- $\beta=0$: $k=0$, surplus $0$.
- A contract fixing $A$'s payment at $v(k)-T$ for a lump sum $T$ (so $A$ is the residual claimant) restores $k=4$, and $T$ divides the larger surplus.

### Recognize it when

- "Relationship-specific investment", "made before the price is negotiated", "the other party can renegotiate".
- Make-or-buy, supplier-buyer, worker training, or any story where one side sinks a cost the other can exploit.

### Common mistakes

- Letting the sunk investment cost enter the bargaining split.
- Concluding the investor invests efficiently because the trade itself is efficient ex post: the inefficiency is in the investment, ex ante.
- Assuming a simple promise solves the problem: the promise must be enforceable or self-enforcing.

---

## Limit pricing

### Statement

**Limit pricing** is setting a low price (high output) before or at entry to make entry unprofitable.

1. **With commitment (limit quantity).** In the Stackelberg timing with an entry cost $F>0$ paid by the follower only if it
   produces, the leader deters entry by committing to $q_1\ge\bar q=\dfrac{a-c-2\sqrt{bF}}{b}$; the corresponding **limit price**
   is $P_L=a-b\bar q=c+2\sqrt{bF}$. The leader deters iff its profit at $\bar q$ beats the Stackelberg accommodation profit;
   if the monopoly output already exceeds $\bar q$, entry is **blockaded**.
2. **Without commitment, under complete information.** If the pre-entry price can be changed after entry and the entrant
   knows the incumbent's cost, the pre-entry price carries no commitment and no information: the entrant's decision
   depends only on the post-entry game, so in the SPE the incumbent charges the monopoly price before entry. Limit pricing
   in the Bain–Sylos-Labini sense (the entrant assumes pre-entry output persists) is not an equilibrium.
3. **Without commitment, under incomplete information** (Milgrom–Roberts), a low pre-entry price can signal a low cost:
   a signaling game ([[Listas/theory/concepts/C24-signaling#Separating equilibria|C24]]; Tadelis §16.2, p. 323).

### Intuition

A low price deters only if it tells the entrant something about the post-entry market: either because it is locked in
(capacity, output already produced) or because it reveals the incumbent's type. A price that can be changed tomorrow
and reveals nothing is ignored by a rational entrant.

### Derivation

**Limit quantity.** Equal costs $c$; inverse demand $P=a-bQ$.

1. Follower's profit at its best response, for $q_1<(a-c)/b$: the FOC $(a-c-bq_1)-2bq_2=0$
   ([[Listas/theory/concepts/C13-commitment-stackelberg#Stackelberg leadership|Stackelberg leadership]]) rearranges to
   $a-c-bq_1-bq_2=bq_2$, so the margin is $P-c=bq_2$ and the operating profit is $bq_2^2$. Substitute
   $q_2=\frac{a-c-bq_1}{2b}$: $\pi_2^*(q_1)=b\cdot\dfrac{(a-c-bq_1)^2}{4b^2}=\dfrac{(a-c-bq_1)^2}{4b}$.
2. The follower stays out iff $\pi_2^*(q_1)\le F$ (tie broken toward staying out): $(a-c-bq_1)^2\le4bF$.
3. Both sides are non-negative and $a-c-bq_1\ge0$ in this range, so take square roots (the square root keeps the direction
   of an inequality between non-negative numbers, [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]): $a-c-bq_1\le2\sqrt{bF}$.
4. Rearrange: $bq_1\ge a-c-2\sqrt{bF}$; divide by $b>0$: $q_1\ge\bar q=\dfrac{a-c-2\sqrt{bF}}{b}$.
5. Limit price: with only the leader producing $\bar q$, $P_L=a-b\bar q=a-(a-c-2\sqrt{bF})=c+2\sqrt{bF}$.
6. Deterrence payoff: $\pi_1^D=(P_L-c)\,\bar q=2\sqrt{bF}\,\bar q$. If the monopoly output $\frac{a-c}{2b}\ge\bar q$, entry is blockaded and
   the leader plays monopoly.
7. Accommodation payoff: $\pi_1^S=\frac{(a-c)^2}{8b}$ (relevant when the follower's Stackelberg profit $\frac{(a-c)^2}{16b}$ exceeds $F$).
8. Deter iff $\pi_1^D>\pi_1^S$ ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]).

**No commitment, complete information.** Two periods: in period 1 the incumbent is a monopolist and picks $p_1$; the entrant
observes $p_1$ and decides on entry; period 2 is a duopoly (or monopoly) game whose payoffs do not depend on $p_1$.

1. Period 2 and the entry decision: by backward induction, the entrant enters iff its period-2 profit exceeds $F$, a number
   that does not involve $p_1$.
2. Period 1: since $p_1$ does not affect entry or period-2 payoffs, the incumbent maximizes period-1 profit alone: the
   monopoly price. Any lower $p_1$ only loses period-1 profit.

### Generic illustration

$a=50$, $b=1$, $c=14$ (Stackelberg accommodation: leader 162, follower 81 before $F$).

- $F=16$: $\bar q=36-2\cdot4=28$, $P_L=14+8=22$. Monopoly output $18<28$: not blockaded. Deterrence profit $8\cdot28=224>162$: deter.
  (Accommodation was a real alternative: the follower would earn $81-16=65>0$.)
- $F=4$: $\bar q=36-2\cdot2=32$, $P_L=18$. Deterrence profit $4\cdot32=128<162$: accommodate.
- Without commitment and with complete information, the incumbent charges the monopoly price $(50+14)/2=32$ before entry in both cases, and entry happens iff $81>F$.

### Recognize it when

- "The incumbent sets a low price to keep the entrant out", "limit price", "entry-deterring output".
- A follower with a fixed entry cost and a leader whose quantity or capacity is committed.
- A question on whether a pre-entry price can deter when costs are common knowledge (no) or private (signaling).

### Common mistakes

- Comparing deterrence with the **Cournot** profit when the leader's quantity is a commitment (the alternative is the Stackelberg profit).
- Forgetting the blockaded case.
- Assuming the entrant takes the pre-entry price as given after entry (the Bain–Sylos postulate) in an SPE question.
- Mixing the complete-information commitment story with the incomplete-information signaling story.

---

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Stackelberg leadership

- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]]

### First-mover advantage and disadvantage

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.4 The 4:45 call that cannot be verified|C3.4 The 4:45 call that cannot be verified]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]]

### Entry deterrence and credible commitment

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C4.2 What if preparation were secret?|C4.2 What if preparation were secret?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.4 Talk, refunds and credibility|C4.4 Talk, refunds and credibility]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]]

### Time inconsistency and tying hands

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.4 Two silent assumptions of a menu|C9.4 Two silent assumptions of a menu]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 1|Question 1]]

### Hold-up and specific investment

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#6. Milgrom & Roberts Food for Thought 3|6. Milgrom & Roberts Food for Thought 3]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]]

### Limit pricing

- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]]
<!-- used-in:end -->
