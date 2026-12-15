---
tags: [theory, concept]
date: 2026-12-05
---

# Value maximization, efficiency and the Coase theorem

When several parties decide something together (an investment, a technology, who holds a right,
how an organization is designed) and can pay each other in money, the question "what is the
efficient decision?" can be separated from the question "who gets what?". The separation holds
exactly when preferences show **no wealth effects** (quasi-linear utility): then efficiency means
maximizing the **total value** of the parties, transfers only move value around, and efficient
bargaining reaches the same decision whatever the initial assignment of rights (the Coase
theorem). Reach for this note when a statement says "quasi-linear", "transferable utility",
"side payments", "property rights", "who should hold the right", "willingness to pay versus
willingness to accept", or asks which organizational choices go together and why a firm can be
stuck with a coherent but inferior design.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC and concavity]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite choice sets]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]] · [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08 · exponentials and logarithms]] · [[Listas/theory/math/M09-multivariable-optimization#Several first-order conditions at once|M09 · several FOCs]] · [[Listas/theory/math/M09-multivariable-optimization#Lagrange multipliers|M09 · Lagrange multipliers]] · [[Listas/theory/math/M09-multivariable-optimization#Implicit differentiation and comparative statics|M09 · comparative statics]] · [[Listas/theory/math/M09-multivariable-optimization#Monotone transformations and increasing differences|M09 · increasing differences]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto efficiency]].
**Lecture notes:** [[Notas/L09/L09-02-setup|L09 quasilinear payoffs]] · [[Notas/L09/L09-06-dominant-strategies-vcg|L09 efficiency with quasilinear payoffs (Prop. 14.2)]] · [[Notas/L07/L07-05-adverse-selection-lemons|L07 lemons (where Coase fails)]] · [[Notas/L04/L04-07-rubinstein-infinite-horizon|L04 Rubinstein (dividing the surplus)]] · course notes [[Aula/aula-02-notes|Aula 2 · value maximization and Coase]] and [[Aula/aula-01-notes|Aula 1 · complementarities (§6–§8)]].
**Books:** Milgrom & Roberts Ch. 2 "Wealth Effects, Value Maximization and the Coase Theorem" (p. 35; value maximization principle p. 36, its logic and Figure 2.1 p. 37, the Coase theorem p. 38, limits p. 39), Ch. 4 "Complementarities and Design Decisions" (p. 108, n. 8) and "Complementarities, Innovation Attributes, and Coordination Failure" (pp. 111–113, Figure 4.3), Ch. 9 "the Coase theorem reconsidered" (p. 293); Tadelis §14.3 (p. 295; Prop. 14.2 p. 296); Varian §35.2 Quasilinear preferences and the Coase theorem (p. 670); Cabral §5.1 The Coase Theorem (p. 96).

Notation: parties $i=1,\dots,N$; $y\in Y$ the **real decision** (anything that is not money); $x_i$
party $i$'s money; $v_i(y)$ the cash-equivalent value of $y$ to party $i$ (negative for a cost);
$X(y)$ the total cash available when $y$ is chosen (revenue plus initial wealth).

## Value maximization and quasi-linear preferences

### Statement

Party $i$ has **quasi-linear** utility (M&R's "value index", p. 36)

$$U_i(x_i,y)=x_i+v_i(y),$$

linear in money, so a unit of money is worth one unit of utility to everyone. An allocation is
$(x_1,\dots,x_N,y)$ with $\sum_i x_i\le X(y)$. The **total value** of decision $y$ is

$$W(y)=X(y)+\sum_{i=1}^N v_i(y).$$

> **The Value Maximization Principle** (M&R p. 36): "An allocation among a group of people whose
> preferences display no wealth effects is efficient only if it maximizes the total value of the
> affected parties. Moreover, for any inefficient allocation, there exists another (total value
> maximizing) allocation that all of the parties strictly prefer."

Formally: $(x,y)$ is Pareto efficient **if and only if** $y\in\arg\max_{y'}W(y')$ and
$\sum_ix_i=X(y)$ (no money thrown away). In particular the efficient decision $y^*$ does **not**
depend on the transfers $x_i$, nor on how utility is divided. Tadelis Prop. 14.2 (p. 296) is the
same result for the quasilinear environment of mechanism design. Total value is "also sometimes
called the total (consumer and/or producer) surplus" (M&R p. 36, n. 8; see
[[Listas/theory/concepts/C28-monopoly-and-surplus#Consumer producer and total surplus|C28 · surplus]]).

### Intuition

Money enters every utility with the same weight 1, so moving one unit of money from one party to
another lowers one utility by 1 and raises another by 1: the sum is unchanged. The real decision
$y$ is the only thing that can change the sum. If $y$ does not make the sum as large as possible,
switch to the $y$ that does and use money to hand every party a piece of the gain: everyone is
strictly better off. Efficiency therefore pins down **what** is done, and money settles **who gets
what**.

### Derivation

**Step 1: transfers cancel in the sum of utilities.**

1. Add the utilities: $\sum_iU_i=\sum_i[x_i+v_i(y)]=\sum_ix_i+\sum_iv_i(y)$ (a sum of sums is the
   sum of the parts).
2. With no money wasted, $\sum_ix_i=X(y)$, so $\sum_iU_i=X(y)+\sum_iv_i(y)=W(y)$.
3. The individual $x_i$ have disappeared: every split of the money gives the same sum. In the plane
   of $(U_1,U_2)$, each $y$ gives the straight line $U_1+U_2=W(y)$, slope $-1$ (M&R Figure 2.1,
   p. 37).

**Step 2: the efficient decision, by differentiating the sum.** Let $y$ be a real number and the
functions differentiable. Differentiate $\sum_iU_i=W(y)$ with respect to $y$, term by term (sum
rule; [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]):

$$\frac{d}{dy}\sum_iU_i=X'(y)+\sum_iv_i'(y).$$

No $x_i$ appears, so the first-order condition
([[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]])

$$X'(y^*)+\sum_{i=1}^Nv_i'(y^*)=0$$

defines $y^*$ without reference to transfers: **marginal total value is zero**. If $W''<0$, the
solution is the unique maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).

**Step 3: the same result from the Pareto problem (why distribution cannot matter).** Trace the
Pareto frontier with two parties: maximize $U_1$ subject to $U_2\ge\bar u$ and
$x_1+x_2=X(y)$.

1. The constraint on $U_2$ binds at an optimum (otherwise take money from 2 and give it to 1), so
   $x_2+v_2(y)=\bar u$; solve for $x_2$: $x_2=\bar u-v_2(y)$.
2. Budget: $x_1=X(y)-x_2=X(y)-\bar u+v_2(y)$.
3. Substitute into $U_1$: $U_1=x_1+v_1(y)=X(y)+v_1(y)+v_2(y)-\bar u=W(y)-\bar u$.
4. Maximize over $y$: $\bar u$ is a constant, so it drops out of the derivative, and the FOC is
   $W'(y)=0$, the same as Step 2, **for every** $\bar u$. Every point on the frontier uses the same
   $y^*$; the frontier is the line $U_1+U_2=W(y^*)$.

**Step 4: "only if" (an allocation with $W(y)<W(y^*)$ is not efficient).** Let $(x,y)$ have
$\sum_ix_i=X(y)$ and $g\equiv W(y^*)-W(y)>0$. Build a new allocation at $y^*$:

$$x_i'=x_i+v_i(y)-v_i(y^*)+\tfrac gN .$$

- Feasibility: sum over $i$:
  $\sum_ix_i'=X(y)+\sum_iv_i(y)-\sum_iv_i(y^*)+g$. Substitute
  $g=X(y^*)+\sum_iv_i(y^*)-X(y)-\sum_iv_i(y)$: everything cancels except $X(y^*)$. So
  $\sum_ix_i'=X(y^*)$. ✓
- Utilities: $U_i'=x_i'+v_i(y^*)=x_i+v_i(y)+\tfrac gN=U_i+\tfrac gN>U_i$ for every $i$.

Everyone is strictly better off, which is the "Moreover" clause of the principle.

**Step 5: "if" (an allocation at $y^*$ with no waste is efficient).** By contradiction
([[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10]]): suppose $(x',y')$
Pareto dominates $(x,y^*)$, i.e. $U_i'\ge U_i$ for all $i$ with one strict. Adding these
inequalities ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · adding inequalities]]):
$\sum_iU_i'>\sum_iU_i=W(y^*)$. But $\sum_iU_i'=\sum_ix_i'+\sum_iv_i(y')\le X(y')+\sum_iv_i(y')=W(y')\le W(y^*)$.
So $W(y^*)<W(y^*)$, a contradiction. $\blacksquare$

**Step 6: what goes wrong without transfers.** Suppose the money can only be split in fixed
shares, $x_i=s_iX(y)$ with $\sum_is_i=1$, and each party controls $y$ (or vetoes it) on its own
interest. Party $i$'s FOC is $s_iX'(y)+v_i'(y)=0$, which depends on $s_i$. The parties agree on
$y^*$ only if each share happens to satisfy $s_iX'(y^*)=-v_i'(y^*)$. Value maximization relies on
money moving freely; when it cannot, the split shapes how much value is created.

### Generic illustration

Two parties, A and B, choose a project size $y\ge0$. Cash $X(y)=10y$; private costs
$v_A(y)=-y^2$, $v_B(y)=-\tfrac14y^2$.

1. Total value: $W(y)=10y-y^2-\tfrac14y^2=10y-\tfrac54y^2$.
2. Differentiate (power rule; [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]):
   $W'(y)=10-\tfrac52y$.
3. FOC: $10-\tfrac52y=0$; add $\tfrac52y$: $10=\tfrac52y$; multiply by $\tfrac25$: $y^*=4$.
   SOC: $W''=-\tfrac52<0$.
4. $W(4)=40-16-4=20$.

**Any split of the 40 of cash is efficient at $y=4$.** $(x_A,x_B)=(16,24)$ gives utilities
$(16-16,\ 24-4)=(0,20)$; $(36,4)$ gives $(20,0)$; both sum to 20.

**An inefficient start and the Pareto improvement.** At $y=2$ with $(x_A,x_B)=(10,10)$:
$U_A=10-4=6$, $U_B=10-1=9$, total $15=W(2)=20-5$. Gain $g=20-15=5$. Move to $y=4$ and give each
$\tfrac g2=2.5$: target utilities $(8.5,\ 11.5)$, so $x_A=8.5+16=24.5$ and $x_B=11.5+4=15.5$
(sum 40 ✓). Both strictly better off.

**Fixed shares, no side payments.** A receives share $s$ of the cash. A maximizes $10sy-y^2$:
FOC $10s=2y$, so A wants $y=5s$. B maximizes $10(1-s)y-\tfrac14y^2$: FOC $10(1-s)=\tfrac12y$, so
B wants $y=20(1-s)$. At $s=\tfrac12$ they want $2.5$ and $10$: they disagree, and neither wants 4.
Both want 4 only at $s=\tfrac45$, the share that equals A's part of the marginal cost
($2y=8$ out of $2y+\tfrac12y=10$ at $y=4$).

### Recognize it when

- "Quasi-linear", "transferable utility", "side payments are allowed", "no wealth effects", "utility
  is money plus...".
- "Is the allocation efficient?", "can both parties be made better off?", "does the agreed decision
  depend on bargaining power / the split / who owns the asset?".
- A joint decision whose benefit and costs fall on different parties, with a contract that can
  move money.

### Common mistakes

- Maximizing one party's utility, or the **product** of utilities, and calling it efficient: with
  quasi-linear utility, efficient means maximizing the **sum**.
- Letting the transfers enter the efficiency condition: they cancel in the sum (Step 1).
- Claiming value maximization when transfers are restricted (fixed shares, no cash): Step 6.
- Forgetting the "no money wasted" condition: burning money keeps $y^*$ and is still inefficient.
- Applying the principle when utilities are not quasi-linear: then it holds only in one direction
  (a sum-maximizing allocation is efficient, but efficient allocations need not share one $y$; M&R
  n. 10, p. 37; see [[#Wealth effects and willingness to pay versus accept]]).

## The Coase theorem

### Statement

> **The Coase Theorem** (M&R p. 38): "If the parties bargain to an efficient agreement (for
> themselves) and if their preferences display no wealth effects, then the value-creating
> activities ($y$) that they will agree upon do not depend on the bargaining power of the parties
> or on what assets each owned when the bargaining began. Rather, efficiency alone determines the
> activity choice. The other factors can affect only decisions about how the costs and benefits
> are to be shared ($x$)."

Cabral's property-rights reading: "if property rights are properly assigned and negotiations are
costless, then all externalities will be 'internalized'" (Cabral p. 97). Varian §35.2 (p. 670):
with quasilinear preferences the efficient amount of an externality does not depend on who holds
the right.

**Formal version.** A rights assignment $r$ fixes the **disagreement point**
$d^r=(d^r_1,\dots,d^r_N)$: each party's utility if no agreement is signed (the default decision
$y^r$ and the initial money). Efficient bargaining means the agreement is Pareto efficient and
individually rational ($U_i\ge d^r_i$). Then, under quasi-linearity, the agreed decision is $y^*$
for every $r$; $r$ affects only the transfers.

**Hypotheses, each a way it can fail.**

| Hypothesis | Fails when | What happens |
|---|---|---|
| No wealth effects | the parties are individuals and the sums are large relative to wealth (M&R p. 36) | the efficient $y$ depends on who holds the right ([[#Wealth effects and willingness to pay versus accept]]) |
| Unlimited transfers / ability to pay | the side that should pay is cash-constrained: land tenure in poor countries, slavery (M&R p. 39) | the efficient deal cannot be financed |
| Costless bargaining | haggling, delay, many parties, hold-outs (M&R pp. 147–149) | gains smaller than the cost are not realized |
| Complete information | values are private (M&R pp. 140–147) | efficient trade can fail ([[Listas/theory/concepts/C21-auctions#Double auctions and bilateral trade|C21 · bilateral trade]], [[Listas/theory/concepts/C22-adverse-selection#Hidden information|C22]]) |
| Enforceable agreements | promises cannot be contracted on | hold-up ([[Listas/theory/concepts/C13-commitment-stackelberg#Hold-up and specific investment|C13]]) |

### Intuition

The right is an asset that can be sold. If the party who values the activity more does not hold
the right, it buys it; if it already holds it, nobody can pay it enough to give it up. Either way
the activity ends up where it creates the most value, and the assignment only decides who pays
whom. That is why, under these conditions, organization and property rights are chosen to
minimize transaction costs, not to favour the powerful (M&R pp. 38–39). The theorem is most useful
read backwards: when the outcome **does** depend on who owns what, one of the hypotheses has
failed, and the failure tells you where to look.

### Derivation

**Step 1: the agreed decision.**

1. Efficient bargaining puts the agreement on the Pareto frontier.
2. By the value maximization principle ([[#Value maximization and quasi-linear preferences]],
   Step 3), every point of the frontier uses $y^*=\arg\max W$, whatever its utility split.
3. The assignment $r$ enters only through $d^r$, which selects a point on the frontier, not the
   frontier itself. So $y=y^*$ for every $r$. $\blacksquare$

**Step 2: the split, with the Nash bargaining solution.** Two parties, frontier
$U_1+U_2=W^*\equiv W(y^*)$, threat points $d_1,d_2$ with $W^*\ge d_1+d_2$
([[Listas/theory/concepts/C15-bargaining#Nash bargaining solution|C15 · Nash bargaining]]).
Maximize $(U_1-d_1)(U_2-d_2)$ on the frontier.

1. Substitute $U_2=W^*-U_1$: $f(U_1)=(U_1-d_1)(W^*-U_1-d_2)$.
2. Differentiate (product rule; [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]):
   $f'(U_1)=1\cdot(W^*-U_1-d_2)+(U_1-d_1)\cdot(-1)=W^*-d_2+d_1-2U_1$.
3. FOC: $2U_1=W^*+d_1-d_2$, so $U_1=\tfrac{W^*+d_1-d_2}{2}$. Subtract $d_1$:
   $U_1-d_1=\tfrac{W^*-d_1-d_2}{2}$. Each party gets its threat point plus half the **surplus**
   $W^*-d_1-d_2$. SOC: $f''=-2<0$.
4. The assignment $r$ moves $d$, and therefore the split; $y^*$ never moves.

**Step 3: a binary externality.** A factory gains $G>0$ from polluting ($z=1$); residents lose
$H>0$. Utilities $U_F=x_F+Gz$, $U_R=x_R-Hz$. Total value $W(z)=(G-H)z$, so $z^*=1$ iff $G>H$.

- Residents hold the right (default $z=0$). The factory offers $T$ for permission; the factory
  gains iff $G-T>0$, residents accept iff $T-H\ge0$. A $T$ satisfying both exists iff
  $H\le T<G$, i.e. iff $G>H$. Pollution iff $G>H$.
- The factory holds the right (default $z=1$). Residents offer $T$ to stop; they gain iff
  $H-T>0$, the factory accepts iff $T\ge G$. Possible iff $G\le T<H$, i.e. iff $H>G$. Pollution iff
  $G>H$.

Same decision under both assignments; only the direction of the payment changes.

**Step 4: a bargaining cost breaks it.** Suppose reaching any agreement costs $k>0$ in total
(lawyers, delay). An agreement that changes the default is signed only if its gain covers the
cost: $|G-H|>k$. If $|G-H|\le k$, the default stays, so with residents holding the right $z=0$
and with the factory holding it $z=1$: the assignment now decides the activity. M&R's reading
(p. 38): for a given plan, the efficient organization is the one that **minimizes transaction
costs**, and rights should be given to whoever would end up with them anyway, to save the cost of
trading them.

### Generic illustration

**$G=30$, $H=20$** (pollution efficient, $W(1)=10>W(0)=0$).

- Residents' right: $d=(0,0)$; Nash split of the surplus $10-0-0$: each gets 5, so the factory
  pays $T$ with $30-T=5$, $T=25\in[20,30)$ ✓. Outcome: pollution, residents paid 25.
- Factory's right: $d=(30,-20)$, $W^*=10=d_F+d_R$: no surplus left to share; nothing changes.
  Outcome: pollution, no payment.

**$G=30$, $H=40$** (clean water efficient, $W(0)=0>W(1)=-10$).

- Residents' right: no trade, $z=0$.
- Factory's right: $d=(30,-40)$, sum $-10$; agreement on $z=0$ gives $W^*=0$, surplus $10$. Nash:
  $U_F=30+5=35$, $U_R=-40+5=-35$, so residents pay $T=35\in[30,40)$ ✓. Outcome: clean water.

**Add a bargaining cost $k=12$.** With $G=30$, $H=20$: $|G-H|=10<12$, so residents' right gives
clean water, the factory's right gives pollution. The decision now follows the right.

### Recognize it when

- "Who should hold the property right?", "does it matter who owns X?", "will bargaining reach the
  efficient outcome?", "would the outcome change if the right were assigned to the other party?".
- Externality stories (pollution, noise, a shared resource) with two identifiable sides that can
  contract.
- A question listing frictions (cash constraints, private information, many parties, costly
  negotiation) and asking which one breaks the result.

### Common mistakes

- Saying "the assignment of rights does not matter" without qualification: it does not matter for
  **efficiency** under the hypotheses; it always matters for **distribution**.
- Saying Coase implies "no regulation needed": the theorem's message is the opposite reading, that
  real frictions (transaction costs, information, liquidity) explain why rights and organizations
  matter.
- Forgetting the ability-to-pay condition (M&R p. 39): quasi-linear utility on paper, but the
  payer has no cash.
- Treating "efficient bargaining" as a conclusion: it is a **hypothesis** of the theorem. With
  private information it can fail even with quasi-linear utility.
- Mixing up the threat points: the party holding the right gets the default outcome as its
  disagreement payoff.

## Wealth effects and willingness to pay versus accept

### Statement

A decision maker has **no wealth effects** over a set of decisions if (M&R p. 35):

1. **Compensability:** for any $y_1,y_2$ some amount of money compensates exactly for switching
   from one to the other;
2. **Independence from wealth:** that amount does not change if the person is first given more
   wealth;
3. **Ability to pay:** the person has enough money to make any payment needed to buy the
   preferred option.

Let $u(x,y)$ be utility over money $x$ and decision $y$, wealth $M$, and a change from $y_0$ to
$y_1$ that the person likes ($u(M,y_1)>u(M,y_0)$).

- **Willingness to pay** (WTP) for the change, held at $y_0$: $p$ solves $u(M-p,y_1)=u(M,y_0)$.
- **Willingness to accept** (WTA) to give it up, held at $y_1$: $a$ solves $u(M+a,y_0)=u(M,y_1)$.

**Results.**

- With quasi-linear utility $u=x+v(y)$: $p=a=v(y_1)-v(y_0)$, independent of $M$ (conditions 1–2
  hold; condition 3 holds when $M\ge p$).
- With $u=h(x)+v(y)$, $h$ strictly increasing and strictly concave (money worth less the more one
  has): $a>p$, and both depend on $M$.
- The gap between WTP and WTA is the signature of a wealth effect. Whenever the other party's
  stake lies between them, **the assignment of the right decides the activity** and the Coase
  theorem fails.
- Whether utility "has wealth effects" is a property of **preferences**: test it with the
  compensation equation, which is unchanged by any strictly increasing transformation of $u$
  ([[Listas/theory/math/M09-multivariable-optimization#Monotone transformations and increasing differences|M09 · monotone transformations]]).

### Intuition

Paying for something out of your own pocket is limited by what you have, and every unit paid hurts
more as you get poorer; being paid to give something up has no such limit, and every unit received
helps less as you get richer. So a person demands more to give up a good than she would pay to get
it. With quasi-linear utility a unit of money is worth the same at every wealth level, the two
amounts coincide, and the starting position stops mattering.

### Derivation

**Quasi-linear case.**

1. WTP: $M-p+v(y_1)=M+v(y_0)$. Subtract $M$ from both sides: $-p+v(y_1)=v(y_0)$; so
   $p=v(y_1)-v(y_0)$.
2. WTA: $M+a+v(y_0)=M+v(y_1)$. Subtract $M$: $a=v(y_1)-v(y_0)$.
3. $p=a$, and $M$ has cancelled in both: the amounts do not depend on wealth.

**Concave case: $a>p$.** Take $u=h(x)+\theta c$ with $c\in\{0,1\}$ the good, $\theta>0$, $h'>0$,
$h''<0$.

1. WTP: $h(M-p)+\theta=h(M)$, so $h(M)-h(M-p)=\theta$.
2. WTA: $h(M+a)=h(M)+\theta$, so $h(M+a)-h(M)=\theta$.
3. Write each difference as an integral of the slope (fundamental theorem of calculus;
   [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]):
   $h(M)-h(M-p)=\int_{M-p}^{M}h'(s)\,ds$ and $h(M+p)-h(M)=\int_M^{M+p}h'(s)\,ds$.
4. Shift the second integral by $p$ (substitute $s=t+p$): $\int_{M-p}^{M}h'(t+p)\,dt$. Because
   $h''<0$, $h'$ is decreasing, so $h'(t+p)<h'(t)$ for every $t$, and the integral of a smaller
   function is smaller: $h(M+p)-h(M)<h(M)-h(M-p)=\theta$.
5. From step 2, $h(M+a)-h(M)=\theta$. So $h(M+p)<h(M)+\theta=h(M+a)$; $h$ is increasing, so
   $M+p<M+a$, i.e. $p<a$. $\blacksquare$

**The log case in closed form** ([[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08]]).
$h(x)=\ln x$:

1. WTP: $\ln(M-p)=\ln M-\theta$. Exponentiate both sides ($e^{\ln z}=z$, $e^{A-B}=e^A/e^B$):
   $M-p=Me^{-\theta}$, so $p=M(1-e^{-\theta})$.
2. WTA: $\ln(M+a)=\ln M+\theta$. Exponentiate: $M+a=Me^{\theta}$, so $a=M(e^{\theta}-1)$.
3. Both are proportional to $M$ (condition 2 fails). And $a-p=M(e^\theta+e^{-\theta}-2)
   =M(e^{\theta/2}-e^{-\theta/2})^2>0$ (expand the square:
   $e^{\theta}-2+e^{-\theta}$).

**What it does to Coase.** A factory gains $G$ from polluting a river the residents own or not.

- Residents hold the right: the factory must pay at least $a$; pollution iff $G>a$.
- The factory holds the right: residents pay at most $p$ to stop it; pollution iff $G>p$.
- For $p<G<a$: pollution under the factory's right, clean water under the residents'. Both
  outcomes are Pareto efficient; there is no single efficient decision to converge to.

**Why: the frontier is curved.** Let party 1 have $U_1=h(x_1)+v_1(y)$ and party 2 be quasi-linear,
$U_2=x_2+v_2(y)$, with $x_1+x_2=X(y)$. Trace the frontier: maximize $U_2$ subject to
$h(x_1)+v_1(y)=\bar u$ ([[Listas/theory/math/M09-multivariable-optimization#Lagrange multipliers|M09 · Lagrange]]).

1. $\mathcal L=X(y)-x_1+v_2(y)+\lambda[h(x_1)+v_1(y)-\bar u]$.
2. $\partial\mathcal L/\partial x_1=-1+\lambda h'(x_1)=0$, so $\lambda=1/h'(x_1)$.
3. $\partial\mathcal L/\partial y=X'(y)+v_2'(y)+\lambda v_1'(y)=0$, i.e.
   $$X'(y)+v_2'(y)+\frac{v_1'(y)}{h'(x_1)}=0 .$$
4. Party 1's marginal value of $y$ is converted to money at the rate $1/h'(x_1)$, which depends on
   how much money party 1 has, i.e. on $\bar u$. So the efficient $y$ changes as one moves along
   the frontier. If $h'$ is constant (=1, quasi-linear) the condition collapses to $W'(y)=0$.

### Generic illustration

$h(x)=\ln x$, $M=200$, $\theta=\ln\tfrac54$ (so $e^{\theta}=\tfrac54$, $e^{-\theta}=\tfrac45$).

- WTP: $p=200(1-\tfrac45)=40$. WTA: $a=200(\tfrac54-1)=50$.
- Check WTP: $\ln(200-40)+\ln\tfrac54=\ln(160\cdot\tfrac54)=\ln200$ ✓. Check WTA:
  $\ln(250)=\ln200+\ln\tfrac54$ ✓.
- Quasi-linear benchmark $u=x+\theta c$: $p=a=\theta\approx0.223$, at any $M$.
- A factory with $G=45\in(40,50)$: if residents own the river the factory would need to pay 50
  and gains only 45: **clean**. If the factory owns it, residents can pay only 40 and the factory
  needs 45: **polluted**. With $G=60$ the river is polluted under either assignment; with $G=30$
  it is clean under either.

### Recognize it when

- Logarithmic, square-root or other concave utility of money; "the residents are poor", "large
  payments relative to income", "liquidity constraints".
- "Willingness to pay", "willingness to accept", "endowment", "compensation for giving up".
- "For which values does the assignment of the right change the outcome?": an interval between WTP
  and WTA.

### Common mistakes

- Computing WTA with the wrong reference point: WTA starts from **owning** the good, WTP from
  **not** owning it.
- Deciding "no wealth effects" from how the formula looks rather than by solving the compensation
  equation and checking whether $M$ cancels.
- Thinking wealth effects make one outcome inefficient: both outcomes in the interval $(p,a)$ are
  Pareto efficient; what fails is the **uniqueness** of the efficient decision.
- Forgetting condition 3: even quasi-linear utility fails Coase if $p>M$.

## Complementarities in organizational design

### Statement

> "Several activities are mutually complementary if doing more of any one activity increases (or
> at least does not decrease) the marginal profitability of each other activity in the group"
> (M&R p. 108).

- **Smooth form** (M&R n. 8, p. 108): with design variables $x=(x_1,\dots,x_n)$ and profit $\pi(x)$,
  $$\frac{\partial^2\pi}{\partial x_i\,\partial x_j}\ge0\qquad\text{for all }i\ne j .$$
- **Increasing differences** (any variables, discrete included): for $x_i'>x_i$ and $x_j'>x_j$,
  $$\pi(x_i',x_j')-\pi(x_i,x_j')\ \ge\ \pi(x_i',x_j)-\pi(x_i,x_j),$$
  the gain from raising $x_i$ is larger when $x_j$ is high. For two binary choices this is
  equivalent to **supermodularity** $\pi(1,1)+\pi(0,0)\ge\pi(1,0)+\pi(0,1)$.
- **Complements move together** (Topkis, stated): if $\pi(x,t)$ has increasing differences in
  $(x,t)$, the optimal $x$ is non-decreasing in the parameter $t$; with several mutually
  complementary choices, a parameter that raises the return to one raises the optimal level of
  all.
- **Coherent cluster** (M&R p. 112, "a coherent strategy"): a design $\hat x$ where no single
  variable can be changed profitably on its own, $\hat x_i\in\arg\max_{x_i}\pi(x_i,\hat x_{-i})$ for
  every $i$. The global optimum is coherent; with complementarities **several** coherent clusters
  can coexist, and only one is best (Figure 4.3, pp. 111–112). Local, one-variable-at-a-time
  adjustment cannot find the jump between them (p. 113), so the choice among systems is a job for
  central management (p. 115).

Value maximization is what licenses treating the design as **one** objective $\pi$: with
quasi-linear managers and free transfers, an efficient organization maximizes total value
([[#Value maximization and quasi-linear preferences]]).

### Intuition

If flexible equipment makes short runs cheaper and short runs make flexible equipment more
valuable, each choice raises the return to the other: they should go up or down together, and a
mixed design (one without the other) wastes the interaction. Complementarity says nothing about
whether each practice pays **on its own**; a practice can lose money alone and win in the bundle.
That is why copying "best practices" one at a time can fail, and why a firm can sit at a design
where every single change hurts although a different, coordinated design is better.

### Derivation

**Three equivalent forms of increasing differences (binary).** Start from
$\pi(1,1)-\pi(0,1)\ge\pi(1,0)-\pi(0,0)$.

1. Add $\pi(0,1)+\pi(0,0)$ to both sides (an inequality keeps its direction when the same number is
   added; [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]):
   $\pi(1,1)+\pi(0,0)\ge\pi(1,0)+\pi(0,1)$ (supermodularity).
2. Subtract $\pi(1,0)+\pi(0,0)$ from both sides of step 1:
   $\pi(1,1)-\pi(1,0)\ge\pi(0,1)-\pi(0,0)$: the gain from the **second** choice is larger when the
   first is on. The relation is symmetric.

**Smooth form implies increasing differences.** For $x'>x$, $y'>y$, apply the fundamental theorem
of calculus twice ([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]):

$$[\pi(x',y')-\pi(x,y')]-[\pi(x',y)-\pi(x,y)]=\int_x^{x'}[\pi_x(s,y')-\pi_x(s,y)]\,ds=\int_x^{x'}\!\!\int_y^{y'}\pi_{xy}(s,r)\,dr\,ds\ \ge0$$

because the integrand $\pi_{xy}\ge0$ and the intervals run upward.

**Complements move together: one choice, one parameter.**

*With calculus.* Let $x^*(t)$ solve the FOC $\pi_x(x^*(t),t)=0$ with $\pi_{xx}<0$. Differentiate the
identity with respect to $t$ (chain rule;
[[Listas/theory/math/M09-multivariable-optimization#Implicit differentiation and comparative statics|M09 · implicit differentiation]]):

$$\pi_{xx}\,x^{*\prime}(t)+\pi_{xt}=0\quad\Longrightarrow\quad x^{*\prime}(t)=-\frac{\pi_{xt}}{\pi_{xx}} .$$

The denominator is negative, so $x^{*\prime}(t)$ has the sign of $\pi_{xt}$: $\ge0$ for complements.

*Without calculus* (strict increasing differences). Let $t'>t$, $x=x^*(t)$, $x'=x^*(t')$.

1. Optimality at $t$: $\pi(x,t)\ge\pi(x',t)$. Optimality at $t'$: $\pi(x',t')\ge\pi(x,t')$.
2. Add the two inequalities and rearrange: $\pi(x',t')-\pi(x,t')\ge\pi(x',t)-\pi(x,t)$.
3. Suppose, for contradiction, $x'<x$. Strict increasing differences with $x>x'$ and $t'>t$ give
   $\pi(x,t')-\pi(x',t')>\pi(x,t)-\pi(x',t)$; multiply by $-1$ (the inequality flips):
   $\pi(x',t')-\pi(x,t')<\pi(x',t)-\pi(x,t)$, contradicting step 2. So $x'\ge x$. $\blacksquare$

**Two choices: the systems effect.** Choices $x,y$, parameter $t$ that enters only $x$'s return
($\pi_{yt}=0$). FOCs $\pi_x=0$, $\pi_y=0$
([[Listas/theory/math/M09-multivariable-optimization#Several first-order conditions at once|M09]]);
SOC $\pi_{xx}<0$, $\pi_{yy}<0$, $\pi_{xx}\pi_{yy}-\pi_{xy}^2>0$
([[Listas/theory/math/M09-multivariable-optimization#Second-order conditions with the Hessian|M09 · Hessian]]).

1. Totally differentiate both FOCs:
   $\pi_{xx}\,dx+\pi_{xy}\,dy+\pi_{xt}\,dt=0$ and $\pi_{xy}\,dx+\pi_{yy}\,dy=0$.
2. Solve the second for $dy$: $dy=-\dfrac{\pi_{xy}}{\pi_{yy}}\,dx$.
3. Substitute into the first: $\Bigl(\pi_{xx}-\dfrac{\pi_{xy}^2}{\pi_{yy}}\Bigr)dx=-\pi_{xt}\,dt$.
4. Factor $\pi_{xx}$ and divide:
   $$\frac{dx}{dt}=\underbrace{\Bigl(-\frac{\pi_{xt}}{\pi_{xx}}\Bigr)}_{\text{response with }y\text{ fixed}}\cdot\frac{1}{1-\rho},\qquad \rho\equiv\frac{\pi_{xy}^2}{\pi_{xx}\pi_{yy}},\qquad \frac{dy}{dt}=-\frac{\pi_{xy}}{\pi_{yy}}\cdot\frac{dx}{dt}.$$
5. The SOC gives $0\le\rho<1$. Expanding
   $\tfrac1{1-\rho}=1+\rho+\rho^2+\cdots$
   ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05]]) reads as rounds of
   feedback: $x$ rises, which raises the return to $y$, which raises the return to $x$, "possibly
   leading to another round of increases" (M&R n. 8, p. 108).
6. With complements ($\pi_{xy}>0$) and $\pi_{xt}>0$: $-\pi_{xy}/\pi_{yy}>0$, so $y$ rises with $x$
   although $t$ never enters $y$'s condition.

**Coherent clusters are mutual best responses.** Give each variable to a different manager whose
payoff is $\pi$: a coherent cluster is exactly a Nash equilibrium of this common-payoff game
([[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity and Pareto ranking]]).
The global maximum is one of them (no deviation can beat the maximum); a coherent cluster need not
be the maximum, as the illustration shows. Comparing clusters is a finite comparison
([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02]]),
which requires knowing $\pi$ at points nobody is currently at.

### Generic illustration

**Two binary practices.** $A$ = flexible equipment, $B$ = multi-skilled teams.

| | $B=0$ | $B=1$ |
|---|---|---|
| $A=0$ | 8 | 6 |
| $A=1$ | 5 | 12 |

- Gain from $A$: $5-8=-3$ when $B=0$; $12-6=6$ when $B=1$. Increasing differences ($6\ge-3$);
  supermodular: $12+8=20\ge5+6=11$.
- Each practice **alone loses** (5 and 6 are below 8); the pair gains 4.
- Coherent clusters: at $(0,0)$ switching $A$ alone gives 5, switching $B$ alone gives 6, both
  below 8: coherent. At $(1,1)$ dropping $A$ gives 6, dropping $B$ gives 5, both below 12:
  coherent. $(1,0)$ and $(0,1)$ are not (switching the other practice on raises profit).
- Two coherent designs, one best. A firm at $(0,0)$ that pilots one practice at a time sees a
  loss each time; reaching 12 needs the coordinated jump.

**A continuous system.** $\pi(x,y;t)=tx+xy-\tfrac13x^3-y^2$ on $x,y\ge0$, at $t=\tfrac32$.

1. Partial derivatives (power rule): $\pi_x=t+y-x^2$, $\pi_y=x-2y$.
2. FOC for $y$: $x-2y=0$, so $y=\tfrac x2$.
3. Substitute in $\pi_x=0$: $\tfrac32+\tfrac x2-x^2=0$; multiply by $-2$: $2x^2-x-3=0$; factor
   $(2x-3)(x+1)=0$ ([[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|M08]]);
   the non-negative root is $x^*=\tfrac32$, so $y^*=\tfrac34$.
4. Second derivatives: $\pi_{xx}=-2x=-3$, $\pi_{yy}=-2$, $\pi_{xy}=1$, $\pi_{xt}=1$, $\pi_{yt}=0$.
   Hessian check: $\pi_{xx}\pi_{yy}-\pi_{xy}^2=6-1=5>0$, a local maximum. It is also the global
   maximum on $x,y\ge0$: for each $x$ the best $y$ is $\tfrac x2$ ($\pi$ is concave in $y$), and the
   reduced derivative $\tfrac32+\tfrac x2-x^2$ is positive below $x=\tfrac32$ and negative above it.
   Value: $\pi(\tfrac32,\tfrac34)=\tfrac94+\tfrac98-\tfrac98-\tfrac9{16}=\tfrac{27}{16}$.
5. Response with $y$ fixed: $-\pi_{xt}/\pi_{xx}=\tfrac13$. Feedback: $\rho=\tfrac{1}{6}$, multiplier
   $\tfrac{1}{1-1/6}=\tfrac65$. So $\tfrac{dx}{dt}=\tfrac13\cdot\tfrac65=\tfrac25$, and
   $\tfrac{dy}{dt}=\tfrac12\cdot\tfrac25=\tfrac15$.
6. Check by differentiating the reduced condition $x^2-\tfrac x2-t=0$:
   $(2x-\tfrac12)\,dx=dt$, so $\tfrac{dx}{dt}=\tfrac1{3-1/2}=\tfrac25$ ✓.

### Recognize it when

- "Practices that work together", "fit", "coherent system", "bundle", "why do firms adopt X and Y
  together?", "why did adopting X alone fail?".
- A profit function with a cross term ($bxy$, $x^ay^b$) or a table of payoffs for combinations of
  binary choices.
- "How does $y$ respond to a parameter that only affects $x$?", "which choice is a complement of
  which?".
- Two managers each controlling one variable, and a question about whether they reach the best
  design.

### Common mistakes

- Reading "complements" as "each is good": complements means each is **better with** the other;
  both can lose alone.
- Using the market definition (cross-price effects) for internal design choices: M&R's definition
  is about marginal profitability, $\pi_{xy}\ge0$.
- Calling a coherent cluster optimal: coherence is a local, one-variable-at-a-time property.
- Assuming managers who adjust their own variable will drift to the best system: they stop at the
  first coherent cluster.
- Forgetting the indirect effect: the response of $x$ to $t$ with $y$ held fixed is not the total
  response when $y$ re-optimizes.
- Reading footnote 9 literally ("a mountain with three peaks", p. 112): with smooth decreasing best
  replies crossing three times, the middle crossing is a saddle; the point (several coherent
  systems, one best) stands.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Value maximization and quasi-linear preferences

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]]

### The Coase theorem

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]

### Wealth effects and willingness to pay versus accept

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]

### Complementarities in organizational design

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
<!-- used-in:end -->
