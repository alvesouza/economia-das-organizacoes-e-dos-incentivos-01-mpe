---
tags: [theory, concept]
date: 2026-12-05
---

# Monopoly pricing, price discrimination and surplus

A monopolist faces the whole market demand, so selling one more unit means lowering the price on
every unit already sold. This note derives what that does to the price (marginal revenue equals
marginal cost, the Lerner index), measures who gains and who loses (consumer, producer and total
surplus as areas, computed as integrals), and shows what changes when the seller can charge
different prices to separate groups (third-degree price discrimination). It is the benchmark the
oligopoly and collusion notes compare against, and the welfare yardstick for every efficiency
question about markets. Reach for it when a statement gives a demand curve and a cost and asks
for the profit-maximizing price, the deadweight loss, the surplus of consumers, or the prices in
two markets the firm can tell apart.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01 · product and quotient rules]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner solutions]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise functions]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]] · [[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07 · differentiating an integral]] · [[Listas/theory/math/M09-multivariable-optimization#Several first-order conditions at once|M09 · several FOCs]] · [[Listas/theory/concepts/C27-value-maximization#Value maximization and quasi-linear preferences|C27 · value maximization]].
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 Cournot (the monopoly benchmark, same notation)]] · [[Notas/L06/L06-02-cournot-collusion|L06 collusion at the monopoly output]] · [[Notas/L09/L09-07-screening-benchmark|L09 first-degree discrimination as the benchmark]] · [[Notas/L09/L09-08-screening-private-info|L09 screening and its deadweight loss]] · [[Notas/L07/L07-06-second-price-english|L07 an auction as price discrimination]].
**Books:** MWG §12.B Monopoly Pricing (p. 384); Cabral §4.4 Efficiency (p. 81; total surplus), Ch. 6 Price Discrimination (pp. 121–155; §6.2 Self selection p. 130, §6.3 Non-linear pricing p. 135); Milgrom & Roberts Ch. 2 n. 8 (p. 36: total value as total surplus).

Notation (as in [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07]]):
inverse demand $P(q)$, linear case $P(q)=a-bq$ for $q\le a/b$ with $a>c\ge0$, $b>0$; direct
demand $q(p)$; cost $C(q)$, marginal cost $MC(q)=C'(q)$, constant case $C(q)=cq+F$. Price
elasticity of demand $\varepsilon(p)=\dfrac{dq}{dp}\cdot\dfrac{p}{q}<0$, and $|\varepsilon|$ its
absolute value.

## Monopoly pricing

### Statement

The monopolist chooses $q\ge0$ to maximize $\pi(q)=P(q)\,q-C(q)$.

- **Marginal revenue:** $MR(q)=\dfrac{d}{dq}[P(q)q]=P(q)+P'(q)\,q$.
- **FOC:** $MR(q^m)=MC(q^m)$; **SOC:** $MR'(q^m)<MC'(q^m)$.
- **Linear demand, constant cost:** $MR(q)=a-2bq$, and
  $$q^m=\frac{a-c}{2b},\qquad p^m=\frac{a+c}{2},\qquad \pi^m=\frac{(a-c)^2}{4b}-F .$$
  Produce only if $\pi^m\ge0$ (otherwise the corner $q=0$).
- **Lerner index (inverse-elasticity rule):**
  $$L\equiv\frac{p^m-MC}{p^m}=\frac{1}{|\varepsilon(p^m)|}.$$
  With $MC>0$ the monopolist always prices where demand is **elastic**, $|\varepsilon|>1$.
  Equivalently $p^m=\dfrac{MC}{1-1/|\varepsilon|}$; with constant elasticity $\eta>1$ this is the
  fixed markup $p^m=\dfrac{\eta}{\eta-1}\,MC$.

### Intuition

Selling one more unit brings its price $P(q)$ but forces the price down by $|P'(q)|$ on all $q$
units already sold; marginal revenue is the price minus that loss, so it lies below demand. The
monopolist stops where this net gain equals the cost of the unit, which is before the point where
price equals cost: it restricts output to keep the price up. The markup is large when buyers have
few alternatives (inelastic demand) and small when a small price rise drives many away.

### Derivation

**Marginal revenue.** Revenue $R(q)=P(q)\cdot q$ is a product; product rule
([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]):
$R'(q)=P'(q)\cdot q+P(q)\cdot1$. Since $P'<0$, $MR(q)<P(q)$ for every $q>0$.

**Linear demand.**

1. $R(q)=(a-bq)q=aq-bq^2$ (expand the product).
2. Differentiate term by term (power rule;
   [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]): $MR(q)=a-2bq$. Same
   intercept as demand, twice the slope.
3. $MC=c$. FOC ([[Listas/theory/math/M02-optimization#First-order condition|M02]]):
   $a-2bq=c$; subtract $a$: $-2bq=c-a$; divide by $-2b<0$: $q^m=\dfrac{a-c}{2b}$
   ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
4. SOC: $\pi''(q)=-2b<0$, a maximum
   ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]). The fixed
   cost $F$ has derivative 0, so it does not enter the FOC.
5. Price: $p^m=a-b\cdot\dfrac{a-c}{2b}=a-\dfrac{a-c}{2}=\dfrac{2a-a+c}{2}=\dfrac{a+c}{2}$.
6. Profit: $(p^m-c)\,q^m-F=\dfrac{a+c-2c}{2}\cdot\dfrac{a-c}{2b}-F=\dfrac{(a-c)^2}{4b}-F$.
7. Corner: if $\dfrac{(a-c)^2}{4b}<F$ the best choice is $q=0$
   ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]); if
   $a\le c$, no unit is worth its cost and $q^m=0$.

**The Lerner index.**

1. Factor $p=P(q)$ out of marginal revenue: $MR=P+P'q=p\Bigl(1+\dfrac{q}{p}\cdot\dfrac{dp}{dq}\Bigr)$.
2. $\dfrac{dp}{dq}$ is the reciprocal of $\dfrac{dq}{dp}$ (derivative of an inverse function), so
   $\dfrac{q}{p}\dfrac{dp}{dq}=\dfrac{1}{\varepsilon}$, and $MR=p\Bigl(1+\dfrac1\varepsilon\Bigr)=p\Bigl(1-\dfrac1{|\varepsilon|}\Bigr)$
   because $\varepsilon<0$.
3. FOC $MR=MC$: $p-\dfrac{p}{|\varepsilon|}=MC$; subtract $MC$ and add $\dfrac p{|\varepsilon|}$:
   $p-MC=\dfrac{p}{|\varepsilon|}$; divide by $p>0$: $\dfrac{p-MC}{p}=\dfrac1{|\varepsilon|}$.
4. If $MC>0$, the left side is $<1$, so $\dfrac1{|\varepsilon|}<1$, i.e. $|\varepsilon|>1$.
5. Solving step 3 for $p$: $p\bigl(1-\tfrac1{|\varepsilon|}\bigr)=MC$, so
   $p=\dfrac{MC}{1-1/|\varepsilon|}=\dfrac{|\varepsilon|}{|\varepsilon|-1}MC$.

**Choosing the price instead of the quantity gives the same answer.** Maximize $(p-c)\,q(p)$:
FOC (product rule) $q(p)+(p-c)\,q'(p)=0$. Subtract $q(p)$: $(p-c)\,q'(p)=-q(p)$. Divide by
$p\,q'(p)$ (nonzero): $\dfrac{p-c}{p}=-\dfrac{q}{p\,q'(p)}=-\dfrac1\varepsilon=\dfrac1{|\varepsilon|}$: the
Lerner rule again.

**Elasticity along a linear demand.** $q(p)=\dfrac{a-p}{b}$, $q'(p)=-\dfrac1b$, so
$\varepsilon(p)=-\dfrac1b\cdot\dfrac{p}{(a-p)/b}=-\dfrac{p}{a-p}$. It is elastic ($|\varepsilon|>1$)
iff $p>a-p$, i.e. $p>\tfrac a2$. At $p^m=\tfrac{a+c}2$: $|\varepsilon|=\dfrac{(a+c)/2}{(a-c)/2}=\dfrac{a+c}{a-c}$,
and indeed $\dfrac{p^m-c}{p^m}=\dfrac{(a-c)/2}{(a+c)/2}=\dfrac{a-c}{a+c}=\dfrac1{|\varepsilon|}$ ✓.

### Generic illustration

$P(q)=20-2q$, $c=4$, $F=10$.

1. $MR=20-4q$. FOC $20-4q=4$: $q^m=4$. Price $p^m=20-8=12$ (formula: $\tfrac{20+4}2=12$ ✓).
2. Profit $(12-4)\cdot4-10=22$ (formula: $\tfrac{16^2}{8}-10=32-10$ ✓); positive, so the firm
   produces.
3. Elasticity at $p=12$: $q=4$, $q'(p)=-\tfrac12$, $\varepsilon=-\tfrac12\cdot\tfrac{12}{4}=-1.5$.
   Lerner $\tfrac{12-4}{12}=\tfrac23=\tfrac1{1.5}$ ✓.
4. If $F$ were 40 instead, profit $32-40<0$: shut down.

**Constant elasticity.** $q(p)=Ap^{-3}$: $\varepsilon=q'(p)\tfrac pq=-3Ap^{-4}\cdot\tfrac{p}{Ap^{-3}}=-3$
at every price. With $MC=4$: $p^m=\tfrac{3}{2}\cdot4=6$, whatever $A$ is.

### Recognize it when

- "A monopolist faces demand ... and cost ...; find price, quantity, profit."
- "Markup", "Lerner index", "elasticity at the optimum", "would the firm ever price on the
  inelastic part of demand?".
- Collusion and cartel questions: the cartel's joint output is the monopoly output
  ([[Listas/theory/concepts/C18-collusion#The cartel as a repeated prisoners dilemma|C18]]);
  Cournot and Stackelberg questions that ask for comparison with monopoly
  ([[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07]]).

### Common mistakes

- Setting **price** equal to marginal cost: that is the competitive outcome, not the monopoly one.
- Forgetting that $MR$ has twice the slope of a linear inverse demand (writing $MR=a-bq$).
- Plugging $q^m$ into $MR$ instead of into demand to get the price ($MR(q^m)=c$, not $p^m$).
- Letting the fixed cost change the optimal quantity: it only decides whether to produce at all.
- Signs in the elasticity: $\varepsilon<0$; the Lerner rule uses $|\varepsilon|$.

## Consumer producer and total surplus

### Statement

At price $p$ with quantity traded $q$ (on the demand curve, $P(q)=p$):

$$CS=\int_0^{q}\bigl[P(s)-p\bigr]\,ds,\qquad PS=p\,q-\int_0^{q}MC(s)\,ds,\qquad TS=CS+PS=\int_0^{q}\bigl[P(s)-MC(s)\bigr]\,ds.$$

- $CS$ is the area **under demand and above the price**; $PS$ the area **above marginal cost and
  below the price** (revenue minus variable cost, i.e. profit plus fixed cost); $TS$ the area
  between demand and marginal cost up to $q$.
- $TS$ is maximized where $P(q)=MC(q)$ (the competitive quantity $q^c$).
- **Deadweight loss** of any $q<q^c$: $DWL=TS(q^c)-TS(q)=\displaystyle\int_q^{q^c}\bigl[P(s)-MC(s)\bigr]\,ds$.
- **Linear demand, constant $c$:** a triangle has area $\tfrac12\cdot\text{base}\cdot\text{height}$, and
  $$CS^m=\frac{(a-c)^2}{8b},\quad PS^m=\frac{(a-c)^2}{4b},\quad DWL^m=\frac{(a-c)^2}{8b},\quad TS^c=\frac{(a-c)^2}{2b},$$
  in the ratio $1:2:1$ of the competitive total.

With quasi-linear consumers, total surplus is M&R's **total value** (n. 8, p. 36), so maximizing
it is efficiency ([[Listas/theory/concepts/C27-value-maximization#Value maximization and quasi-linear preferences|C27]]).

### Intuition

Each point on the demand curve is the value some buyer puts on that unit. A buyer who values a unit
at 15 and pays 12 keeps 3; adding these gains over all units bought gives the consumer surplus.
The same reasoning on the cost side gives the producer surplus. The price only moves value between
buyers and seller; what determines the total is **which units are traded**. A monopolist stops
selling units that buyers value above their cost, and the value of those units is simply lost:
that is the deadweight loss.

### Derivation

**Demand as marginal value.** A consumer with quasi-linear utility $v(q)+m$ ($v$ the money value of
$q$ units, $m$ the money left) maximizes $v(q)-pq$. FOC: $v'(q)=p$. So the inverse demand is the
marginal value: $P(q)=v'(q)$. By the fundamental theorem of calculus
([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]),
$v(q)-v(0)=\int_0^qv'(s)\,ds=\int_0^qP(s)\,ds$: the area under demand is the gross value of the $q$
units. Subtract what is paid, $pq=\int_0^qp\,ds$:

$$CS=\int_0^qP(s)\,ds-pq=\int_0^q\bigl[P(s)-p\bigr]\,ds .$$

**Producer surplus.** Variable cost is $C(q)-C(0)=\int_0^qMC(s)\,ds$ (fundamental theorem again),
so $PS=pq-\int_0^qMC(s)\,ds=\pi+F$.

**Where total surplus peaks.** $TS(q)=\int_0^q[P(s)-MC(s)]\,ds$. Differentiate with respect to the
upper limit ([[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]):
$TS'(q)=P(q)-MC(q)$. FOC: $P(q)=MC(q)$. SOC: $TS''=P'(q)-MC'(q)<0$ when demand slopes down and
$MC$ does not fall faster. So $q^c$ maximizes $TS$, and every unit short of it costs $P-MC>0$.

**The triangle formula from the integral (linear demand).**

1. $CS(p)=\int_0^{Q}(a-bs-p)\,ds$ with $Q=\dfrac{a-p}{b}$.
2. Antiderivative, term by term (power rule backwards: $\int s\,ds=\tfrac{s^2}{2}$):
   $(a-p)s-\tfrac b2s^2$.
3. Evaluate from 0 to $Q$: $(a-p)Q-\tfrac b2Q^2$.
4. Substitute $Q$: $(a-p)\cdot\dfrac{a-p}{b}-\dfrac b2\cdot\dfrac{(a-p)^2}{b^2}=\dfrac{(a-p)^2}{b}-\dfrac{(a-p)^2}{2b}=\dfrac{(a-p)^2}{2b}$.
5. Read it as $\tfrac12\cdot Q\cdot(a-p)$: half the base $Q$ times the height $a-p$ (the gap between
   the demand intercept and the price). The triangle formula is this integral; it holds **only**
   because $P$ is linear.

**Monopoly against competition (linear, constant $c$).**

1. Monopoly: $q^m=\dfrac{a-c}{2b}$, $a-p^m=\dfrac{a-c}{2}$. $CS^m=\dfrac{((a-c)/2)^2}{2b}=\dfrac{(a-c)^2}{8b}$.
2. $PS^m=(p^m-c)\,q^m=\dfrac{a-c}{2}\cdot\dfrac{a-c}{2b}=\dfrac{(a-c)^2}{4b}$ (a rectangle: with
   constant $MC$, $\int_0^q c\,ds=cq$).
3. Competition: $P(q)=c$ gives $q^c=\dfrac{a-c}{b}$, $p=c$, $PS^c=0$,
   $CS^c=TS^c=\dfrac{(a-c)^2}{2b}$.
4. Deadweight loss by the integral:
   $\int_{q^m}^{q^c}(a-c-bs)\,ds=\Bigl[(a-c)s-\tfrac b2s^2\Bigr]_{q^m}^{q^c}$. At $q^c$:
   $\dfrac{(a-c)^2}{b}-\dfrac{(a-c)^2}{2b}=\dfrac{(a-c)^2}{2b}$. At $q^m$:
   $\dfrac{(a-c)^2}{2b}-\dfrac b2\cdot\dfrac{(a-c)^2}{4b^2}=\dfrac{(a-c)^2}{2b}-\dfrac{(a-c)^2}{8b}=\dfrac{3(a-c)^2}{8b}$.
   Difference: $\dfrac{4(a-c)^2-3(a-c)^2}{8b}=\dfrac{(a-c)^2}{8b}$.
5. Same by the triangle: base $q^c-q^m=\dfrac{a-c}{2b}$, height $p^m-c=\dfrac{a-c}{2}$, area
   $\tfrac12\cdot\dfrac{a-c}{2b}\cdot\dfrac{a-c}{2}=\dfrac{(a-c)^2}{8b}$ ✓.
6. Accounting: $CS^m+PS^m+DWL^m=\dfrac{(1+2+1)(a-c)^2}{8b}=\dfrac{(a-c)^2}{2b}=TS^c$ ✓. Going from
   competition to monopoly, the rectangle $(p^m-c)q^m$ is a **transfer** from consumers to the firm;
   only the triangle is a loss.

### Generic illustration

$P(q)=20-2q$, $c=4$ (the monopoly of the previous section: $q^m=4$, $p^m=12$).

- $CS^m=\int_0^4(20-2s-12)\,ds=\bigl[8s-s^2\bigr]_0^4=32-16=16$; triangle: $\tfrac12\cdot4\cdot8=16$ ✓.
- $PS^m=(12-4)\cdot4=32$ (profit before the fixed cost).
- Competition: $20-2q=4$, $q^c=8$; $TS^c=\tfrac12\cdot8\cdot16=64$.
- $DWL=\tfrac12\cdot(8-4)\cdot(12-4)=16$, and $16+32+16=64$ ✓ (ratio $1:2:1$).

**Non-linear demand: the triangle fails.** $P(q)=16-q^2$, $c=4$. $MR=16-3q^2=4$ gives $q^m=2$,
$p^m=12$. Then $CS^m=\int_0^2(16-s^2-12)\,ds=\bigl[4s-\tfrac{s^3}3\bigr]_0^2=8-\tfrac83=\tfrac{16}3$,
not the "triangle" $\tfrac12\cdot2\cdot(16-12)=4$: demand is concave, so the area exceeds the
triangle.

### Recognize it when

- "Consumer surplus", "producer surplus", "welfare", "deadweight loss", "efficiency loss of
  monopoly", "who gains and who loses".
- "Is the outcome efficient?" in a market setting: compare the quantity with $P=MC$.
- Screening and mechanism questions that compare a menu's surplus with the efficient one
  ([[Listas/theory/concepts/C25-screening#Excluding the low type|C25]]).

### Common mistakes

- Integrating up to the competitive quantity when computing the **monopoly** consumer surplus.
- Using the triangle formula with non-linear demand or rising marginal cost.
- Counting the monopoly profit rectangle as part of the deadweight loss: it is a transfer.
- Computing consumer surplus as the area under demand without subtracting what is paid.
- Mixing $CS$ in terms of price, $\int_p^{a}q(s)\,ds$, with the quantity form and the wrong limits;
  for linear demand both give $\tfrac{(a-p)^2}{2b}$.

## Third-degree price discrimination

### Statement

The seller can tell two groups apart (by age, location, time of purchase...) and resale between
them is impossible. Segment $i\in\{1,2\}$ has inverse demand $P_i(q_i)$; total cost $C(q_1+q_2)$.
Profit:

$$\pi(q_1,q_2)=P_1(q_1)q_1+P_2(q_2)q_2-C(q_1+q_2).$$

- **FOCs:** $MR_1(q_1)=MR_2(q_2)=MC(q_1+q_2)$: marginal revenue is equalized across segments and
  equal to the common marginal cost.
- **Inverse-elasticity rule, segment by segment:** $\dfrac{p_i-MC}{p_i}=\dfrac1{|\varepsilon_i(p_i)|}$.
  The **less elastic** segment pays the **higher** price:
  $\dfrac{p_1}{p_2}=\dfrac{1-1/|\varepsilon_2|}{1-1/|\varepsilon_1|}$.
- **Linear demands $P_i=a_i-b_iq_i$, constant $c$:** each segment is a separate monopoly,
  $q_i=\dfrac{a_i-c}{2b_i}$, $p_i=\dfrac{a_i+c}{2}$ (if $a_i>c$).
- **Against a uniform price** (linear demands, **both segments served** under the uniform price):
  the uniform price is the average of the $p_i$ weighted by $1/b_i$, total output is the **same**,
  and total surplus is **lower** under discrimination. If the uniform price would shut a segment
  out, discrimination can **raise** output and total surplus by opening it.

Third degree is one of three kinds: first degree (each unit at the buyer's value; efficient, the
seller takes all the surplus: [[Notas/L09/L09-07-screening-benchmark|L09]]); second degree (a menu
the buyers self-select from, when groups cannot be told apart:
[[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|C25]]); third
degree (a separate price per observable group).

### Intuition

If one market's marginal revenue were higher than the other's, moving a unit of output there would
raise revenue at the same cost; so at the optimum the last unit earns the same everywhere. A group
with few alternatives (inelastic demand) loses few sales when its price goes up, so it gets the
higher markup. Discrimination is good for the seller by construction (it can always charge the same
price twice); for total surplus it cuts both ways: it misallocates a fixed output when both groups
are served anyway, and it creates trade when a single price would have abandoned the small or
price-sensitive group.

### Derivation

**FOCs.** Partial derivative with respect to $q_1$
([[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]): $P_2(q_2)q_2$ does not contain
$q_1$; the cost depends on $q_1$ through $Q=q_1+q_2$ with $\partial Q/\partial q_1=1$ (chain rule).
So

$$\frac{\partial\pi}{\partial q_1}=\underbrace{P_1(q_1)+P_1'(q_1)q_1}_{MR_1(q_1)}-C'(q_1+q_2)=0,$$

and symmetrically for $q_2$. Both equal $MC$, hence $MR_1=MR_2=MC$
([[Listas/theory/math/M09-multivariable-optimization#Several first-order conditions at once|M09]]).
With constant $MC=c$ the two conditions do not interact: each is a one-market monopoly problem.

**Inverse elasticity per segment.** As in [[#Monopoly pricing]], $MR_i=p_i(1-1/|\varepsilon_i|)$. Set
both equal to $MC$: $p_1(1-1/|\varepsilon_1|)=p_2(1-1/|\varepsilon_2|)$; divide by
$p_2(1-1/|\varepsilon_1|)>0$: the price ratio above. If $|\varepsilon_1|<|\varepsilon_2|$, then
$1-1/|\varepsilon_1|<1-1/|\varepsilon_2|$, so $p_1>p_2$.

**Linear segments.** $MR_i=a_i-2b_iq_i=c$, so $q_i=\dfrac{a_i-c}{2b_i}$, $p_i=a_i-b_iq_i=\dfrac{a_i+c}{2}$.
The price does not depend on $b_i$: two linear demands with the same intercept get the same price.

**The uniform price (linear, both served).**

1. Total demand at a common price $p<\min(a_1,a_2)$:
   $Q(p)=\dfrac{a_1-p}{b_1}+\dfrac{a_2-p}{b_2}$. Write $w_i=\dfrac1{b_i}$:
   $Q(p)=w_1a_1+w_2a_2-(w_1+w_2)p$.
2. Profit $(p-c)Q(p)$. Product rule: FOC $Q(p)+(p-c)Q'(p)=0$ with $Q'(p)=-(w_1+w_2)$:
   $w_1a_1+w_2a_2-(w_1+w_2)p-(w_1+w_2)(p-c)=0$.
3. Collect the $p$ terms: $2(w_1+w_2)p=w_1a_1+w_2a_2+(w_1+w_2)c=w_1(a_1+c)+w_2(a_2+c)$.
4. Divide by $2(w_1+w_2)$:
   $$p^u=\frac{w_1\frac{a_1+c}{2}+w_2\frac{a_2+c}{2}}{w_1+w_2}=\frac{w_1p_1+w_2p_2}{w_1+w_2},$$
   a weighted average of the discriminatory prices, so it lies between them.
5. Output: $Q(p^u)=w_1a_1+w_2a_2-(w_1+w_2)p^u=w_1a_1+w_2a_2-w_1\tfrac{a_1+c}2-w_2\tfrac{a_2+c}2=w_1\tfrac{a_1-c}2+w_2\tfrac{a_2-c}2=q_1+q_2$:
   the same total output as under discrimination.
6. Welfare: fix the total output $Q$ (the same in both regimes, step 5) and ask which split
   $q_1+q_2=Q$ maximizes total surplus. $TS(q_1)=\int_0^{q_1}[P_1(s)-c]\,ds+\int_0^{Q-q_1}[P_2(s)-c]\,ds$.
   Differentiate each integral with respect to its upper limit (chain rule on $Q-q_1$, derivative
   $-1$): $TS'(q_1)=P_1(q_1)-P_2(Q-q_1)$. FOC: $P_1(q_1)=P_2(q_2)$, equal marginal values; SOC:
   $TS''=P_1'+P_2'<0$, so this split is the unique best one. The uniform price produces exactly
   this split (both groups pay, and value the last unit at, $p^u$); discrimination splits $Q$ with
   $P_1(q_1)=p_1\ne p_2=P_2(q_2)$. So $TS^{\text{discrimination}}<TS^{\text{uniform}}$ whenever
   $p_1\ne p_2$.
7. **The case split** ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]):
   total demand is piecewise linear (for $p$ above the smaller intercept only one group buys), so
   the uniform optimum must also be compared with the best price that serves one group only.
   Steps 1–6 hold only if the both-served candidate wins **and** $p^u<\min(a_1,a_2)$.

### Generic illustration

$P_1=30-q_1$, $P_2=20-\tfrac12q_2$, $c=6$.

**Discrimination.**

- Segment 1: $30-2q_1=6\Rightarrow q_1=12$, $p_1=18$, profit $12\cdot12=144$.
- Segment 2: $20-q_2=6\Rightarrow q_2=14$, $p_2=13$, profit $7\cdot14=98$.
- Total profit 242, output 26.
- Elasticities: $|\varepsilon_1|=\tfrac{18}{30-18}=1.5$, Lerner $\tfrac{12}{18}=\tfrac23$ ✓;
  $|\varepsilon_2|=\tfrac{13}{20-13}=\tfrac{13}7$, Lerner $\tfrac7{13}$ ✓. The less elastic segment 1
  pays more.

**Uniform price.** $w_1=1$, $w_2=2$. For $p\le20$: $Q(p)=(30-p)+2(20-p)=70-3p$.

- FOC: $70-3p-3(p-6)=0\Rightarrow88=6p\Rightarrow p^u=\tfrac{44}3\approx14.67<20$. Weighted average
  check: $\tfrac{1\cdot18+2\cdot13}{3}=\tfrac{44}3$ ✓.
- Output $70-44=26$ (same as discrimination ✓); profit $(\tfrac{44}3-6)\cdot26=\tfrac{26}3\cdot26=\tfrac{676}3\approx225.3$.
- Serving segment 1 alone (price 18) earns 144 < 225.3, so the both-served price is the uniform
  optimum.

**Welfare.** Discrimination:
$TS_1=\int_0^{12}(24-s)\,ds=288-72=216$,
$TS_2=\int_0^{14}(14-\tfrac s2)\,ds=196-49=147$, total 363. Uniform: $q_1=\tfrac{46}3$,
$q_2=\tfrac{32}3$, $TS_1=24\cdot\tfrac{46}3-\tfrac12(\tfrac{46}3)^2=\tfrac{2254}9$,
$TS_2=14\cdot\tfrac{32}3-\tfrac14(\tfrac{32}3)^2=\tfrac{1088}9$, total $\tfrac{3342}9=\tfrac{1114}3\approx371.3$.
Discrimination loses $\tfrac{25}3\approx8.3$ of total surplus: the firm gains
$242-\tfrac{676}3=\tfrac{50}3$, consumers lose 25.

**When discrimination opens a market.** Change segment 2 to $P_2=14-\tfrac12q_2$. Discrimination:
$q_2=8$, $p_2=10$, profit 32 (segment 1 unchanged). Uniform: the both-served candidate
($Q=58-3p$) gives $p=\tfrac{38}3$ and profit $\tfrac{400}3\approx133.3$, below the 144 of serving
segment 1 alone at 18; so the uniform seller abandons segment 2. Total surplus: uniform 216;
discrimination $216+\int_0^8(8-\tfrac s2)\,ds=216+48=264$. Here discrimination raises output and
welfare.

### Recognize it when

- "Students and adults", "domestic and export markets", "peak and off-peak", "two cities": groups
  the seller can identify, with no resale.
- "Find the prices in each market", "which group pays more?", "compare with a single price",
  "is discrimination good for welfare?".
- Demands given separately per group, and a common cost.

### Common mistakes

- Equalizing **prices** (or demands) across segments instead of marginal revenues.
- Summing the inverse demands $P_1+P_2$ to get market demand: aggregate **quantities** at a common
  price, $q_1(p)+q_2(p)$.
- Computing the uniform price from the both-served formula without checking that both segments
  buy at that price, and without comparing with serving one segment only.
- Concluding "discrimination always lowers welfare" or "always raises it": it depends on whether a
  single price would serve both groups.
- Confusing third degree (observable groups, separate prices) with second degree (unobservable
  types, a menu with incentive constraints, [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|C25]]).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Monopoly pricing

- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]

### Consumer producer and total surplus

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.2 Do buyers sort themselves?|C9.2 Do buyers sort themselves?]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]]

### Third-degree price discrimination

- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
<!-- used-in:end -->
