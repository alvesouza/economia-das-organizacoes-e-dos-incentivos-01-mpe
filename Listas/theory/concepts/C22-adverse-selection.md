---
tags: [theory, concept]
date: 2026-12-05
---

# Adverse selection and market unraveling

Adverse selection arises when one side of a trade knows something payoff-relevant (the quality of a
car, the riskiness of a client, the productivity of a worker) that the other side cannot observe, and
the informed side's decision to trade depends on it. The uninformed side then faces a **selected**
pool: at any price, those who choose to trade are the ones for whom the deal is good, which is
usually bad news for the counterparty. Prices adjust to the average of the pool, the best types
leave, the average falls, and the market can shrink or vanish even though every trade would create
value. This note gives the general logic, Akerlof's two-quality lemons market, the unraveling
argument with a continuum of qualities, the remedies with their own derivations, and the
competitive-equilibrium version of the labour market (MWG §13.B). Reach for it when
a statement says the seller "knows the quality", the buyer "only knows the distribution", the price
"must equal the average", or asks whether a market "breaks down".

**Prerequisites:** [[Listas/theory/concepts/C20-bayesian-games#Types priors and the Harsanyi transformation|C20 · types and priors]] · [[Listas/theory/concepts/C20-bayesian-games#Continuous types and threshold strategies|C20 · threshold strategies]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M06-probability#Conditional probability|M06 · conditional probability]] · [[Listas/theory/math/M06-probability#Expected utility and risk attitudes|M06 · expected utility]] · [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07 · uniform]] · [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07 · conditional expectations]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]].
**Lecture notes:** [[Notas/L07/L07-05-adverse-selection-lemons|L07 · adverse selection and lemons]] · [[Notas/L07/L07-09-common-values-curses|L07 · common values and curses]] · rules [[rules/07_selecao_adversa|Topic 7, adverse selection and its control]].
**Books:** Tadelis §12.3 Inefficient Trade and Adverse Selection (p. 258); MWG §13.B Informational Asymmetries and Adverse Selection (pp. 437–449); Milgrom & Roberts Ch. 5, Adverse Selection (p. 149: the closing of markets p. 150, rationing p. 153) and Signalling, Screening and Self-Selection (p. 154); Varian §38.1 The market for lemons (p. 741), §38.3 Adverse selection (p. 744); Cabral §5.2 Imperfect information (p. 99), §7.4 Information (p. 174); Gibbons §3.2.C A Double Auction (p. 158).

## Hidden information

### Statement

**Hidden information** (adverse selection): before contracting, one party privately knows a
characteristic $\theta$ (its type) that affects the other party's payoff. It differs from **hidden
action** (moral hazard), where what is hidden is a choice made after contracting (Varian §38.5,
p. 747; moral hazard is outside this course's scope).

Let the informed side's types have distribution $F$ and let a type $\theta$ accept a deal at terms
$p$ iff its reservation value $r(\theta)$ is met. The **accepting set** is
$A(p)=\{\theta: \text{type }\theta\text{ accepts at }p\}$. The uninformed side's expected value of
trading at $p$ is the expected value **conditional on acceptance**:
$$E\big[v(\theta)\mid\theta\in A(p)\big]=\frac{\int_{A(p)}v(\theta)\,dF(\theta)}{\Pr(\theta\in A(p))}.$$
**Adverse selection** means the accepting set is tilted toward the types worse for the counterparty,
so this conditional value lies below the unconditional one. With competitive uninformed traders
(zero expected profit) an equilibrium price satisfies
$$p^*=E\big[v(\theta)\mid\theta\in A(p^*)\big].$$
In the labour market version (MWG (13.B.6), p. 441): $w^*=E[\theta\mid r(\theta)\le w^*]$.

### Intuition

A price is not just a price: it decides who shows up. Raising an insurance premium drives out the
safest clients first; lowering a used-car price drives out the best cars first. The uninformed side
must price the pool it will actually get, and that pool depends on the price, which is why the
equilibrium is a fixed point.

### Derivation

1. **Conditional expectation over the accepting set.** By definition of conditional probability, the
   distribution of $\theta$ given $\theta\in A$ is the original one restricted to $A$ and rescaled by
   $\Pr(A)$ so that it sums (integrates) to one
   ([[Listas/theory/math/M06-probability#Conditional probability|M06]],
   [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07]]).
   The expected value of $v(\theta)$ under it is the displayed ratio.
2. **Why the pool is tilted.** Suppose the types that are better for the counterparty also have higher
   reservation values (good cars are worth more to their owners; low-risk clients value insurance
   less). Then at a given price the types that accept are those with low $r(\theta)$, the worse ones:
   $A(p)$ is a lower set, and conditioning on a lower set lowers the mean of an increasing $v$.
3. **Competitive price.** If uninformed traders compete (Bertrand-style), any price below the
   conditional value would be bid up and any price above it makes losses, so $p^*$ equals the
   conditional value at $p^*$ itself.

### Generic illustration

**Insurance with two risk types.** A loss of 100 occurs with probability 0.5 for high-risk clients
(30% of the population) and 0.1 for low-risk clients (70%). Each client will pay up to its expected
loss plus a risk premium of 6 (a stand-in for risk aversion,
[[Listas/theory/math/M06-probability#Expected utility and risk attitudes|M06]]): 56 for high risk, 16
for low risk. Insurers break even on average and cannot tell the types apart.

- If everyone buys, the break-even premium is the average expected loss:
  $0.3\cdot50+0.7\cdot10=15+7=22$.
- At 22 low-risk clients refuse ($22>16$). The accepting set is only the high-risk clients, whose
  expected cost is 50, so 22 loses money.
- The only break-even premium for the selected pool is 50, at which high-risk clients buy
  ($50\le56$) and low-risk clients do not. Equilibrium: premium 50, only high risks insured.
- Lost gains: each low-risk client values coverage at 16 and costs 10, so 6 of surplus per low-risk
  client is never realized.

### Recognize it when

- One side "knows" its type, quality or risk; the other knows only proportions or a distribution.
- The price or premium is "the average", "breaks even on the pool", "competitive".
- A question asks who accepts at a given price, or why a market is thin or missing.

### Common mistakes

- Pricing at the **population** average instead of the average of those who accept.
- Treating adverse selection as a hidden action (shirking, carelessness): that is moral hazard.
- Forgetting the reservation values: who accepts depends on what each type gives up by trading.

## The lemons market

### Statement

(Akerlof; Milgrom & Roberts pp. 149–151; Varian §38.1.) Used cars are good with probability $\lambda$
and lemons with probability $1-\lambda$. A seller knows its car's quality and values it at $g_S$ (good)
or $\ell_S$ (lemon), with $\ell_S<g_S$. Buyers value a good car at $g_B>g_S$ and a lemon at
$\ell_B>\ell_S$, cannot observe quality, are risk-neutral and competitive, so the price equals the
expected buyer value of the cars offered.

- **Pooling equilibrium** (both qualities traded) at
  $p=\lambda g_B+(1-\lambda)\ell_B$ exists iff $\lambda g_B+(1-\lambda)\ell_B\ge g_S$, i.e.
  $$\lambda\ \ge\ \lambda^*\equiv\frac{g_S-\ell_B}{g_B-\ell_B}\qquad(\text{when }\ell_B<g_S).$$
- **Lemons-only equilibrium** at $p=\ell_B$ exists iff $\ell_B<g_S$: good cars are withheld, and the
  market for them closes although every good car is worth more to a buyer than to its owner.
- When $\lambda\ge\lambda^*$ and $\ell_B<g_S$ both equilibria exist (Tadelis Prop. 12.1, p. 260, shows
  the analogous multiplicity of prices).

### Intuition

Buyers pay for the average car on offer. If lemons are common enough, that average is below what
owners of good cars want, so good cars stay home, the average drops to a lemon, and only lemons trade.
Bad quality drives good quality out of the market.

### Derivation

1. **Who sells at price $p$** (case analysis,
   [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]): a good-car owner
   sells iff $p\ge g_S$; a lemon owner sells iff $p\ge\ell_S$. Since $\ell_S<g_S$ there are three
   ranges.
2. **$p<\ell_S$:** no car is offered; no trade.
3. **$\ell_S\le p<g_S$:** only lemons are offered; buyers know it (they know the sellers' incentives),
   so the expected value of a car on offer is $\ell_B$. Competition sets $p=\ell_B$. This is
   consistent with the range iff $\ell_S\le\ell_B<g_S$; the first part holds by assumption.
4. **$p\ge g_S$:** both qualities are offered in population proportions; expected value
   $\lambda g_B+(1-\lambda)\ell_B$ (expected value of a two-point distribution,
   [[Listas/theory/math/M06-probability#Expected value and linearity|M06]]). Competition sets $p$ equal to
   it, consistent iff it is at least $g_S$.
5. **Threshold on $\lambda$.** $\lambda g_B+(1-\lambda)\ell_B\ge g_S\iff\ell_B+\lambda(g_B-\ell_B)\ge g_S$
   (expand, collect $\lambda$) $\iff\lambda\ge\frac{g_S-\ell_B}{g_B-\ell_B}$, dividing by
   $g_B-\ell_B>0$ ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04]]). If
   $\ell_B\ge g_S$ the numerator is non-positive and pooling always works (even a lemon is worth more
   to a buyer than a good car to its owner).
6. **Inefficiency.** In the lemons-only equilibrium each good car forgoes the gain $g_B-g_S>0$; the
   expected loss per car in the population is $\lambda(g_B-g_S)$.

### Generic illustration

$g_S=8$, $g_B=10$, $\ell_S=3$, $\ell_B=5$. Threshold $\lambda^*=\frac{8-5}{10-5}=0.6$.

- $\lambda=0.5$: pooled value $0.5\cdot10+0.5\cdot5=7.5<8$: good cars withheld; only lemons trade at
  price 5. Lost surplus $0.5\cdot(10-8)=1$ per car in the population.
- $\lambda=0.7$: pooled value $8.5\ge8$: a pooling equilibrium at 8.5 exists. Because $\ell_B=5<8$, the
  lemons-only equilibrium at 5 also exists: the market can be stuck in the bad one.

### Recognize it when

- Two (or a few) quality levels, a fraction of each, sellers who know and buyers who do not.
- "Lemons", "used cars", "only the worst types trade", "the market for good quality disappears".

### Common mistakes

- Letting buyers pay the pooled value when good sellers are not in the pool.
- Comparing the pooled **buyer** value with the good car's **buyer** value instead of the good
  seller's reservation value $g_S$.
- Missing the multiplicity: the existence of a pooling equilibrium does not rule out the lemons-only
  one.

## Unraveling with continuous quality

### Statement

Quality $\theta$ is uniform on $[\theta_L,\theta_H]$, known to the seller, who values the good at
$\theta$; buyers value it at $v_B(\theta)>\theta$ and are competitive. At price $p$ the sellers who
offer are $\theta\le p$, and for $\theta_L\le p\le\theta_H$ the **average quality offered** is
$$E[\theta\mid\theta\le p]=\frac{\theta_L+p}{2}.$$
An equilibrium price solves $p^*=E[v_B(\theta)\mid\theta\le p^*]$; the traded types are
$[\theta_L,\min(p^*,\theta_H)]$.

- **Proportional gains**, $v_B(\theta)=b\theta$ with $1<b<2$: the equilibrium price is
  $p^*=\dfrac{b\,\theta_L}{2-b}$ if this is below $\theta_H$; with $\theta_L=0$, $p^*=0$ and the market
  **unravels completely** (only the worst type, if any, trades). All types trade iff
  $b\frac{\theta_L+\theta_H}{2}\ge\theta_H$.
- **Additive gains**, $v_B(\theta)=\theta+\Delta$ with $\Delta>0$: $p^*=\theta_L+2\Delta$ if this is below
  $\theta_H$; all types trade iff $\Delta\ge\frac{\theta_H-\theta_L}{2}$.

Unraveling: starting from any price, the best remaining sellers drop out, the average falls, the price
falls, and the process converges to $p^*$.

### Intuition

Raising the price by one unit brings in sellers who are better than the current marginal seller, but
raises the average quality only by half a unit, because the new sellers are averaged with everyone
already in. If buyers' extra value does not make up for that half, every price is too high for the
pool it attracts, and the market slides down.

### Derivation

1. **Truncated uniform mean.** For $\theta_L\le t\le\theta_H$, conditioning the uniform on
   $\theta\le t$ gives the uniform on $[\theta_L,t]$, density $\frac{1}{t-\theta_L}$
   ([[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07]]).
   Its mean is
   $\int_{\theta_L}^t\frac{\theta}{t-\theta_L}\,d\theta=\frac{1}{t-\theta_L}\cdot\frac{t^2-\theta_L^2}{2}$
   (antiderivative $\theta^2/2$, [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]).
   Factor the difference of squares, $t^2-\theta_L^2=(t-\theta_L)(t+\theta_L)$, and cancel:
   $E[\theta\mid\theta\le t]=\frac{\theta_L+t}{2}$.
2. **Buyers' value of the pool.** Linearity of expectation: with $v_B=b\theta$,
   $E[v_B\mid\theta\le p]=b\frac{\theta_L+p}{2}$; with $v_B=\theta+\Delta$, it is $\frac{\theta_L+p}{2}+\Delta$.
3. **Fixed point, proportional case.** $p=b\frac{\theta_L+p}{2}\iff2p=b\theta_L+bp\iff p(2-b)=b\theta_L$.
   For $b<2$ divide by $2-b>0$: $p^*=\frac{b\theta_L}{2-b}$
   ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]). With $\theta_L=0$, $p^*=0$.
4. **Fixed point, additive case.** $p=\frac{\theta_L+p}{2}+\Delta\iff2p=\theta_L+p+2\Delta\iff p^*=\theta_L+2\Delta$.
5. **Corner: everyone trades.** If $p\ge\theta_H$ all types offer and the pool is the whole population,
   mean $\frac{\theta_L+\theta_H}{2}$. Buyers pay at least $\theta_H$ (so that the best type sells) iff
   $b\frac{\theta_L+\theta_H}{2}\ge\theta_H$ (proportional) or $\frac{\theta_L+\theta_H}{2}+\Delta\ge\theta_H\iff\Delta\ge\frac{\theta_H-\theta_L}{2}$
   (additive).
6. **Why it unravels.** Let buyers set this period's price at the value of last period's pool:
   $p_{k+1}=b\frac{\theta_L+p_k}{2}$ (proportional case). Subtract the fixed point
   $p^*=b\frac{\theta_L+p^*}{2}$: $p_{k+1}-p^*=\frac b2(p_k-p^*)$. Since $0<\frac b2<1$, the gap shrinks by
   the factor $\frac b2$ each round and $p_k\to p^*$ (a linear recursion converging to its fixed point,
   [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|M08]]). The additive case has slope
   $\frac12$ and the same conclusion.
7. **The half-unit argument.** The pool's average rises by $\frac12$ per unit of price (step 1), so the
   buyers' value of the pool rises by $\frac b2$ (proportional) or $\frac12$ (additive) per unit. When
   that slope is below 1, the value of the pool rises more slowly than the price, which is why prices
   above $p^*$ cannot be sustained.
8. **General $r(\theta)$ (MWG §13.B).** With reservation $r(\theta)$ increasing, sellers with
   $r(\theta)\le p$ offer, and the condition is $p^*=E[v_B(\theta)\mid r(\theta)\le p^*]$; the uniform
   computations above are the case $r(\theta)=\theta$.

### Generic illustration

**Additive.** $\theta\sim U[0,20]$, $v_B=\theta+4$.

- Full trade would need $\Delta\ge10$; here $\Delta=4$, so $p^*=0+2\cdot4=8$: types $\theta\le8$ trade.
  Check: pool $[0,8]$, average 4, buyers' value $4+4=8=p^*$.
- Unraveling path from the full-pool price $10+4=14$: offered $[0,14]$, average 7, value 11; then
  $[0,11]$, average 5.5, value 9.5; then 8.75, 8.375, ... $\to8$ (gap halves each round).
- Lost gains: the types in $(8,20]$, 60% of sellers, each forgo $\Delta=4$.

**Proportional.** $\theta\sim U[2,12]$, $v_B=1.5\,\theta$.

- $p^*=\frac{1.5\cdot2}{2-1.5}=6$: pool $[2,6]$, average 4, buyers' value $6$. ✓
- Full trade would need $1.5\cdot7=10.5\ge12$, which fails.

### Recognize it when

- Quality, productivity, risk or a reserve is "uniformly distributed" and privately known.
- "The buyer offers a price equal to the expected value", "which types sell", "show that only the
  lowest type trades".
- A labour-market version: wage equals the average productivity of those who accept it.

### Common mistakes

- Using $\frac{\theta_H+\theta_L}{2}$ (population mean) instead of the mean of the types who accept.
- Forgetting that the lower end of the support appears in the truncated mean, $\frac{\theta_L+p}{2}$,
  not $\frac p2$.
- Comparing buyers' value with the price only for the marginal type: buyers care about the average of
  the pool, sellers about their own type.
- Calling the outcome efficient because "trades that happen are mutually beneficial": the loss is in
  the trades that never happen.

## Remedies for adverse selection

### Statement

Each remedy attacks either the information gap or the selection:

| Remedy | Mechanism | Where developed |
|---|---|---|
| Certification, inspection, disclosure | makes quality verifiable at a cost; high types reveal, the uninformed pool shrinks to low types | below |
| Warranties, guarantees | a promise cheap for a good seller and costly for a bad one: a **signal** | [[Listas/theory/concepts/C24-signaling#Separating equilibria|C24]] |
| Education and other costly signals | the informed side moves first | [[Listas/theory/concepts/C24-signaling#Education signaling|C24]] |
| Menus (deductibles, versions) | the uninformed side offers choices that make types **self-select** | [[Listas/theory/concepts/C25-screening#Screening versus signaling|C25]] |
| Reputation, brands | a long-lived seller's future sales bond its quality | [[Listas/theory/concepts/C19-relational-contracts#Trust games and reputation|C19]] |
| Mandatory participation, pooling by law | removes the selection decision (compulsory insurance) | below |

**Voluntary certification** with quality $\theta\sim U[0,1]$, seller value $\theta$, buyer value
$\theta+\Delta$, competitive buyers, and a certificate that reveals $\theta$ at cost $k$ to the seller
($0<k\le\Delta$, $k<\frac12$): sellers with $\theta\ge2k$ certify and sell at $\theta+\Delta$; sellers
with $\theta<2k$ sell uncertified at $k+\Delta$; every type trades. With $k=0$ every type certifies
(disclosure unravels).

### Intuition

If high-quality sellers can prove their quality, they will, so silence becomes a bad signal and the
uncertified pool is made of the low types only. The cost of proof decides how far the separation goes.
Mandatory pooling does the opposite: it keeps the good types in by forbidding exit, raising total
surplus but transferring from low-risk to high-risk participants.

### Derivation

**Voluntary certification.**

1. Guess a cutoff $t$: sellers with $\theta\ge t$ certify, the rest do not.
2. A certified seller's quality is known, so competitive buyers pay $\theta+\Delta$; the seller nets
   $\theta+\Delta-k$.
3. The uncertified pool is $[0,t)$ with mean $\frac t2$ (truncated uniform mean, previous section,
   step 1), so buyers pay $\frac t2+\Delta$ for an uncertified good.
4. **Marginal seller indifferent:** $t+\Delta-k=\frac t2+\Delta\iff\frac t2=k\iff t=2k$. With $t=2k$ the
   uncertified price is $k+\Delta$, so type $\theta$ certifies iff $\theta+\Delta-k\ge k+\Delta\iff\theta\ge2k$:
   exactly the guessed cutoff. The guess is consistent when $2k\le1$.
5. **Uncertified sellers sell:** each $\theta<2k$ gets the price $k+\Delta\ge\theta$, true because
   $\theta<2k\le k+\Delta$ when $k\le\Delta$.
6. **Zero cost.** With $k=0$, step 4 gives $t=0$: any uncertified pool $[0,t)$ with $t>0$ would be
   abandoned by its top types (they gain $t-\frac t2>0$ by certifying), so it unravels to nothing.
7. **Welfare.** Without certificates the market trades only $\theta\le\min(2\Delta,1)$ (previous
   section, additive case with $\theta_L=0$, $\theta_H=1$), surplus $\Delta\cdot\min(2\Delta,1)$. With
   them, all types trade and surplus is $\Delta-k(1-2k)$ (gains $\Delta$ for everyone, certification
   costs $k$ paid by the mass $1-2k$ of certifiers).

**Mandatory participation (insurance).**

8. If everyone must buy at the pooled break-even premium, the accepting set is the whole population and
   the premium is the population average cost: no selection, so no unraveling.
9. Total surplus is the sum of every client's willingness to pay minus expected cost; each type's
   coverage creates its own surplus, so mandatory coverage realizes all of it. Individual low-risk
   clients may pay more than their willingness to pay; the gain is in the total, financed by a transfer
   from low to high risks.

### Generic illustration

**Certification.** $\Delta=0.3$, $k=0.1$.

- Cutoff $t=0.2$: sellers above 0.2 certify and net $\theta+0.2$; below, they sell uncertified at
  $0.1+0.3=0.4$. Check the marginal type: certified $0.2+0.3-0.1=0.4$, uncertified $0.4$. Indifferent.
- Without certificates: $p^*=2\Delta=0.6$, only $\theta\le0.6$ trade, surplus $0.3\cdot0.6=0.18$.
- With certificates: all trade; surplus $0.3-0.1\cdot0.8=0.22$. Certification pays for itself here.

**Mandatory insurance** (the two-risk example of the first section).

- Voluntary market: only high risks insured at 50; surplus per capita $0.3\cdot(56-50)=1.8$.
- Mandatory at the pooled premium 22: surplus per capita $0.3\cdot(56-50)+0.7\cdot(16-10)=1.8+4.2=6$.
  Each low-risk client pays 22 for coverage it values at 16: total surplus rises, but low risks are
  worse off than when uninsured, and high risks gain $50-22=28$ each.

### Recognize it when

- "Inspection", "certification", "warranty", "mandatory insurance", "disclosure law", "brand".
- A question asks how to restore trade, who gains from a regulation, or whether a costly test is worth it.

### Common mistakes

- Assuming certification helps every type: low types end up in a worse-perceived pool.
- Forgetting the cost of the remedy in the welfare comparison.
- Confusing signaling (the informed side acts first) with screening (the uninformed side offers a menu).
- Judging mandatory pooling by individual gains only: it raises total surplus while making some types
  worse off.

## Competitive equilibrium with adverse selection

### Statement

(MWG §13.B, pp. 437–449.) Many identical firms hire workers of productivity $\theta\in[\underline\theta,\bar\theta]$,
distributed with density $f>0$. A worker of type $\theta$ can earn $r(\theta)$ at home (its
reservation wage). Firms observe neither $\theta$ nor anything correlated with it, so they offer one
wage $w$. A **competitive equilibrium** is a wage $w^*$ and a set of employed types $\Theta^*$ such that

1. workers optimize: $\Theta^*=\{\theta: r(\theta)\le w^*\}$;
2. firms earn zero expected profit: $w^*=E[\theta\mid\theta\in\Theta^*]$ (MWG (13.B.6), p. 441), if
   $\Theta^*$ is non-empty.

Results:

- **Inefficiency.** With complete information the efficient allocation employs exactly the types with
  $\theta\ge r(\theta)$. Under adverse selection, when $r$ is increasing, an equilibrium can leave
  unemployed types whose productivity exceeds their reservation wage.
- **Multiplicity and Pareto ranking** (MWG Prop. 13.B.1): several wages can satisfy the fixed-point
  condition; firms earn zero in all of them and every worker weakly prefers a higher equilibrium wage,
  so the equilibria are **Pareto-ranked** and the highest-wage equilibrium dominates.
- **Existence** follows from the intermediate value theorem applied to the fixed-point condition.

### Intuition

The wage must equal the average productivity of the workers it attracts, and a higher wage attracts
better workers. So the average productivity of the pool is an increasing function of the wage, and an
equilibrium is a wage that this function maps to itself. If the function is steep in places it can
cross the 45-degree line several times, giving several equilibria; since firms earn zero in all of
them, the one with the highest wage is better for everyone.

### Derivation

1. **The pool at wage $w$.** With $r$ increasing, the types who accept are
   $\{\theta: r(\theta)\le w\}=[\underline\theta,\hat\theta(w)]$ with $\hat\theta(w)=r^{-1}(w)$ (capped at
   $\bar\theta$). Define $\mu(w)=E[\theta\mid\theta\le\hat\theta(w)]$
   ([[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07]]).
2. **Zero profit.** Firms are risk-neutral and compete for workers (Bertrand on wages): a wage below
   $\mu(w)$ would be outbid by a rival offering slightly more and still profiting; a wage above it loses
   money. So $w^*=\mu(w^*)$.
3. **Existence.** Let $\phi(w)=\mu(w)-w$ on $[r(\underline\theta),r(\bar\theta)]$. At the lowest wage only
   the lowest types accept and $\mu\approx\underline\theta$; if $\underline\theta\ge r(\underline\theta)$, then
   $\phi(r(\underline\theta))\ge0$. At the top wage the pool is everyone, $\mu=E[\theta]$. If
   $E[\theta]\ge r(\bar\theta)$, full employment at $w^*=E[\theta]$ is an equilibrium; if not,
   $\phi(r(\bar\theta))<0$, and since $\phi$ is continuous (when $r$ and the conditional mean are),
   the intermediate value theorem gives $w^*$ with $\phi(w^*)=0$
   ([[Listas/theory/math/M08-algebra-tools#Continuity and the intermediate value theorem|M08]]).
4. **Inefficiency.** Suppose $r(\theta)<\theta$ for every type (everyone is more productive in the firm)
   and $E[\theta]<r(\bar\theta)$. Then full employment is not an equilibrium, so $w^*<r(\bar\theta)$ and
   the types with $r(\theta)>w^*$ stay home although $\theta>r(\theta)$: a Pareto-improving reallocation
   exists under complete information.
5. **Pareto ranking.** Take two equilibria $w_1^*<w_2^*$. Firms earn zero in both. A worker of type
   $\theta$ gets $\max\{w^*,r(\theta)\}$, which is weakly increasing in $w^*$ for every $\theta$. So every
   agent weakly prefers $w_2^*$, and the workers employed at $w_2^*$ but not at $w_1^*$, or employed at
   both, strictly gain: the higher-wage equilibrium Pareto-dominates.
6. **The diagram.** Plot $\mu(w)$ (or, in MWG's version, $E[\theta\mid\theta\le\hat\theta]$ and
   $r(\hat\theta)$ against the cutoff type $\hat\theta$) together with the 45-degree line: equilibria are
   the crossings; full employment is the right end when $E[\theta]\ge r(\bar\theta)$.

### Generic illustration

Productivity uniform on $[1,5]$, reservation wage $r(\theta)=0.8\,\theta$ (every type is 25% more
productive in the firm than at home).

- At wage $w$ the accepting types are $\theta\le\frac{w}{0.8}=1.25w$; for $1.25w\in[1,5]$,
  $\mu(w)=\frac{1+1.25w}{2}$ (truncated uniform mean, previous sections).
- Fixed point: $w=0.5+0.625w\Rightarrow0.375w=0.5\Rightarrow w^*=\frac43$; employed types
  $\theta\le\frac53$. Check: average of $U[1,\frac53]$ is $\frac{1+5/3}{2}=\frac43$. ✓
- Full employment would need $E[\theta]=3\ge r(5)=4$: false. So the types in $(\frac53,5]$, five-sixths
  of the workforce, stay home although each is more productive in the firm.
- The slope of $\mu$ is $0.625<1$, so the crossing is unique here. A two-type version (the lemons
  section with workers in place of cars) shows how a pooling and a low-type equilibrium can coexist; by
  step 5 the pooling one, with the higher wage, Pareto-dominates.

### Recognize it when

- A labour (or credit, or insurance) market with a single price, unobservable types and reservation
  values that rise with the type.
- "Competitive equilibrium", "zero profit", "wage equals expected productivity of those who accept",
  "Pareto optimal allocation".
- A question asks for a diagram with the conditional mean and the reservation-wage function.

### Common mistakes

- Setting the wage equal to the unconditional mean $E[\theta]$.
- Comparing $\theta$ and $r(\theta)$ to decide employment in equilibrium: workers compare $w^*$ and
  $r(\theta)$; productivity matters only for efficiency.
- Claiming the equilibrium is unique without checking the slope of the conditional mean.
- Forgetting that firms earn zero in every equilibrium, which is what makes the Pareto ranking a
  statement about workers alone.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Hidden information

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.1 Conditional values and beliefs|C7.1 Conditional values and beliefs]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.2 A used-car market in the classroom|C7.2 A used-car market in the classroom]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.4 When a warranty convinces, and when nothing is hidden|C7.4 When a warranty convinces, and when nothing is hidden]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### The lemons market

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.1 Conditional values and beliefs|C7.1 Conditional values and beliefs]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.2 A used-car market in the classroom|C7.2 A used-car market in the classroom]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 4|Question 4]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Unraveling with continuous quality

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 1|Question 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Remedies for adverse selection

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.4 When a warranty convinces, and when nothing is hidden|C7.4 When a warranty convinces, and when nothing is hidden]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Competitive equilibrium with adverse selection

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
<!-- used-in:end -->
