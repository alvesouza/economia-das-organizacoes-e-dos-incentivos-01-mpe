---
tags: [theory, concept]
date: 2026-12-05
---

# Screening and price discrimination

Screening is what the **uninformed** side does about private information: it moves first and
offers a menu of options, each designed for one type, so that each type picks "its" option and
reveals itself by the choice. A monopolist selling quantities, qualities or calling plans to buyers
whose willingness to pay it cannot see is the leading case (second-degree price discrimination).
The tool turns a game into a constrained maximization: by the
[[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|revelation principle]]
the seller can restrict attention to menus satisfying participation (IR) and incentive-compatibility
(IC) constraints. Reach for it when a statement has a seller (insurer, employer, regulator) who
"offers a menu", "cannot distinguish" customers, sells "versions", "packages" or "plans", or asks
whether to "serve both types".

**Prerequisites:** [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] ·
[[Listas/theory/math/M02-optimization#Second-order condition and concavity|second-order condition]] ·
[[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner solutions]] ·
[[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|optimizing with other choices fixed]] ·
[[Listas/theory/math/M03-linear-systems#Two equations by substitution|substitution]] ·
[[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequalities]] ·
[[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] ·
[[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|differentiating an integral]] ·
[[Listas/theory/concepts/C22-adverse-selection#Hidden information|hidden information]] ·
[[Listas/theory/concepts/C24-signaling#Education signaling|C24 · education signaling]].

**Lecture notes:** [[Notas/L09/L09-04-direct-mechanisms-ic-ir|L09 · direct mechanisms, IC and IR]] ·
[[Notas/L09/L09-07-screening-benchmark|L09 · screening benchmark]] ·
[[Notas/L09/L09-08-screening-private-info|L09 · screening with private information]] ·
[[Notas/L09/L09-09-applications|L09 · applications]] ·
[[Notas/L09/L09-10-screening-vs-signaling|L09 · screening vs signaling]] ·
[[Notas/L09/L09-11-formulas|L09 · formulas]].

**Books:** slides `Aula/Lecture09.pdf` (screening frames 25–32, comparison frame 34) · Cabral (2017)
Ch. 6 "Price Discrimination", pp. 121–155: §6.2 "Self selection" (p. 130), §6.3 "Non-linear
pricing" (p. 135) · MWG §13.D "Screening", pp. 460–466, and §14.C "Hidden Information (and
Monopolistic Screening)", pp. 488–500 · Milgrom & Roberts (1992) "Signalling, Screening and
Self-Selection", p. 154 (screening, p. 156).

**Notation** (as in [[Notas/L09/L09-08-screening-private-info|L09 · screening II]]). A buyer of type
$\theta\in\{\theta_L,\theta_H\}$, $0<\theta_L<\theta_H$, values $q$ units at $\theta q$ and pays a **total** price $p$: payoff
$\theta q-p$; outside option $0$. Shares $\alpha_L,\alpha_H\in(0,1)$, $\alpha_L+\alpha_H=1$. The monopolist's cost $c(q)$
has $c'\ge0$, $c''\ge0$, $c'(0)=0$, $c'(q)\to\infty$. A menu is $\{(q_L,p_L),(q_H,p_H)\}$. $\Delta\equiv\theta_H-\theta_L>0$.
Stars mark the optimum.

**Generic running example** (constructed for this note): $c(q)=q^2/2$ (so $c'(q)=q$), $\theta_L=2$,
$\theta_H=3$, $\Delta=1$, and $\alpha_H=\tfrac13$, $\alpha_L=\tfrac23$ unless stated.

## Screening versus signaling

### Statement

|  | Signaling (C24) | Screening |
|---|---|---|
| Who moves first | the **informed** party (chooses a costly action) | the **uninformed** party (offers a menu) |
| What sorts the types | an action cheaper for the good type | items valued differently at the margin by the types |
| Solution concept | perfect Bayesian equilibrium; beliefs matter | maximization subject to IR and IC |
| Typical outcome | many equilibria; wasteful signal | one optimal menu; low type distorted, high type earns a rent |
| Binding mimicking constraint | the **low** type must not copy the high | the **high** type must not take the low item |

(Signaling: [[Listas/theory/concepts/C24-signaling#Senders receivers and messages|C24 · senders, receivers and messages]].)
Both rest on **single crossing**: one type values the sorting variable more at the margin (education
costs $1/\theta$ per unit; a unit of quantity is worth $\theta$).

### Intuition

In signaling the informed party has to persuade, so equilibrium depends on what the receiver would
believe after unexpected moves. In screening the uninformed party writes the rules: it only needs
each type to prefer its own item, so the problem has no beliefs to choose and usually a unique
answer. The same inequalities appear in both, with the roles of "who is tempted to lie" reversed.

### Derivation

**Why a menu is enough.** Whatever selling scheme the monopolist uses (linear prices, block tariffs,
coupons), each type ends up buying some bundle $(q_\theta,p_\theta)$. Offering just those two bundles, each type
can still pick the one it picked before, and has fewer alternatives to deviate to; so the menu
achieves the same outcome. This is the revelation principle applied to one buyer
([[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|C26 · revelation principle]]).
The menu is a direct mechanism: "announce $\hat\theta$, receive $(q(\hat\theta),p(\hat\theta))$".

**Same primitives, two timings (education with $c(e,\theta)=e/\theta$, productivity $\theta$).** In the signaling
game the worker chooses $e$ first. In the screening version (MWG §13.D, pp. 460–466) competing firms
post contracts $(e,w)$. Competition drives each contract to zero profit, so a contract taken only by
type $\theta$ pays $w=\theta$. A low contract $(0,\theta_L)$ and a high contract $(e,\theta_H)$ separate iff the low
type does not take the high one:

$$\theta_L\ \ge\ \theta_H-\frac{e}{\theta_L}\iff e\ \ge\ \theta_L\Delta,$$

the same inequality as signaling's IC of the low type
([[Listas/theory/concepts/C24-signaling#Education signaling|C24 · education]], Step 5). Firms compete for
high types by making the high contract as attractive as possible, i.e. by lowering $e$ to the smallest
value the constraint allows: $e=\theta_L\Delta$, the least-cost separating level. Screening selects
without any refinement what signaling selects only with the intuitive criterion. (MWG add a caveat:
when high types are numerous, a pooling contract can attract both types profitably and no
equilibrium exists.)

### Generic illustration

Education with $\theta_L=2$, $\theta_H=4$, $p=\tfrac14$ (the numbers of C24): competitive screening yields contracts
$(0,2)$ and $(4,4)$. The low type gets $2$ either way ($4-4/2=2$); the high type gets $4-4/4=3$. A pooling
contract would pay at most $\bar w=2+\tfrac14(2)=2.5<3$, so the high type stays with its contract and the
separating outcome stands. In signaling, the same pair is one PBE among a continuum
($e_H\in[4,8]$ and every pooling $e_p\in[0,1]$).

### Recognize it when

- "The firm offers a menu", "designs two contracts", "cannot observe the type but can let buyers
  choose".
- The informed side only accepts or chooses among offers.
- The question contrasts the outcome with a signaling model, or asks "who moves first".

### Common mistakes

- Solving a screening problem as a PBE and hunting for beliefs. With the seller moving first, beliefs
  play no role: write IR and IC and maximize.
- Writing the binding mimicking constraint for the low type out of signaling habit; in monopoly
  screening it is the high type who wants to pretend.
- Calling third-degree discrimination (the seller sees the group) "screening". Screening requires
  self-selection.

## Participation constraints

### Statement

The participation (individual-rationality) constraint of type $\theta$: buying its item is at least as
good as walking away,

$$\text{IR}_L:\ \theta_Lq_L-p_L\ \ge\ 0,\qquad \text{IR}_H:\ \theta_Hq_H-p_H\ \ge\ 0 .$$

**Complete-information benchmark** (type observed): the seller solves, for each $\theta$,
$\max_{q,p}\ p-c(q)$ s.t. $\theta q-p\ge0$. Solution: IR binds, $p(\theta)=\theta q(\theta)$, and $q(\theta)$ is efficient,
$c'(q(\theta))=\theta$.

### Intuition

If the seller could see the type, it would make a take-it-or-leave-it offer per type: raise the price
until the buyer is just willing, then choose the quantity that makes the pie largest, since it keeps
the whole pie. Participation constraints are the only limit on extraction when types are known.

### Derivation

**Step 1 (IR binds).** For fixed $q$, profit $p-c(q)$ increases in $p$. If $\theta q-p>0$, raising $p$ a little keeps
IR and raises profit. So at the optimum $\theta q-p=0$, i.e. $p=\theta q$.

**Step 2 (substitute).** The problem becomes $\max_q\ \theta q-c(q)$: the total surplus of the trade.

**Step 3 (FOC).** Differentiate term by term
([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · sum rule]]) and set to zero
([[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]):

$$\theta-c'(q)=0\iff c'(q(\theta))=\theta .$$

**Step 4 (SOC).** The second derivative is $-c''(q)\le0$: the objective is concave, so the FOC gives a
maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).

**Step 5 (two-part tariff form).** The same outcome is a tariff "pay $c(q)$ for $q$ units plus a personal
fee $F(\theta)=\theta q(\theta)-c(q(\theta))$": the buyer maximizes $\theta q-c(q)-F$, whose FOC is again $c'(q)=\theta$, and pays
$c(q(\theta))+F(\theta)=\theta q(\theta)$.

### Generic illustration

Running example, $c'(q)=q$, so $q(\theta)=\theta$ and $p(\theta)=\theta^2$:

| | Low ($\theta_L=2$) | High ($\theta_H=3$) |
|---|---|---|
| $q$ from $c'(q)=\theta$ | $2$ | $3$ |
| $p=\theta q$ | $4$ | $9$ |
| Cost $q^2/2$ | $2$ | $4.5$ |
| Profit | $2$ | $4.5$ |
| Buyer's payoff | $0$ | $0$ |

Expected profit with $\alpha_H=\tfrac13$: $\tfrac23(2)+\tfrac13(4.5)=\tfrac43+\tfrac32=\tfrac{17}6\approx2.83$.

### Recognize it when

- "Buyers can refuse to buy", "consumers' reservation utility is zero", "the agent accepts only if…".
- The question asks for first-degree (perfect) price discrimination or the "full-information"
  benchmark.

### Common mistakes

- Leaving IR slack at the complete-information optimum; the seller always raises the price until it
  binds.
- Confusing total price $p$ with a per-unit price.
- Forgetting the SOC when the cost is not convex (or the value not concave).

## Incentive-compatibility constraints

### Statement

With the type private, each type must prefer its own item to the other type's:

$$\text{IC}_H:\ \theta_Hq_H-p_H\ \ge\ \theta_Hq_L-p_L,\qquad \text{IC}_L:\ \theta_Lq_L-p_L\ \ge\ \theta_Lq_H-p_H .$$

Two consequences: (i) **information rent**: under IR$_L$ the high type can secure
$\theta_Hq_L-p_L\ge\Delta q_L\ge0$ by mimicking; (ii) **monotonicity**: IC$_H$ and IC$_L$ together imply $q_H\ge q_L$.

### Intuition

The high type can always pretend to be low, and the low item is worth more to her than to the low
type. So whatever the low type is offered, the high type must be paid at least the difference in
how the two value that item. That rent is the price of information.

### Derivation

**Rent.** Start from the high type's payoff from mimicking and add and subtract $\theta_Lq_L$:

$$\theta_Hq_L-p_L=(\theta_Lq_L-p_L)+(\theta_H-\theta_L)q_L .$$

The first bracket is $\ge0$ by IR$_L$; the second is $\Delta q_L\ge0$. So $\theta_Hq_L-p_L\ge\Delta q_L$.

**Monotonicity.** Move prices to one side in IC$_H$ (add $p_H$ and subtract $\theta_Hq_L$ on both sides):

$$\theta_H(q_H-q_L)\ \ge\ p_H-p_L .$$

In IC$_L$ add $p_H$, subtract $\theta_Lq_L$:

$$p_H-p_L\ \ge\ \theta_L(q_H-q_L).$$

Chain the two: $\theta_H(q_H-q_L)\ge\theta_L(q_H-q_L)$. Subtract the right side: $(\theta_H-\theta_L)(q_H-q_L)\ge0$.
Divide by $\Delta>0$ (direction kept, [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]):
$q_H\ge q_L$. In words, the price of the extra units must lie between their value to the low type and
their value to the high type.

### Generic illustration

The complete-information menu $\{(2,4),(3,9)\}$ of the previous section. IC$_H$: own item $3(3)-9=0$;
mimicking $3(2)-4=2$. $0\ge2$ is **false**: the high type would take the low bundle. IC$_L$: own $2(2)-4=0$;
mimicking $2(3)-9=-3$; holds. To restore IC$_H$ the seller can cut $p_H$ (pay a rent) or make the low
bundle less attractive by cutting $q_L$: the two levers of the next section.

### Recognize it when

- "Self-selection constraints", "each type must prefer the bundle designed for it", "truth-telling".
- A proposed menu should be checked "for incentive compatibility".
- A question asks why the high type pays "less than her valuation".

### Common mistakes

- Writing IC$_H$ with the low type's valuation on the right side; the mimicker evaluates the other item
  at **her own** $\theta$.
- Checking IC only against the other item and forgetting IR (the option of buying nothing).
- Concluding that the high type must get the **efficient** quantity from IC alone; that comes from the
  optimization, not from the constraints.

## Which constraints bind

### Statement

The monopolist solves

$$\max_{q_L,p_L,q_H,p_H}\ \alpha_H\bigl(p_H-c(q_H)\bigr)+\alpha_L\bigl(p_L-c(q_L)\bigr)\quad\text{s.t. IR}_L,\ \text{IR}_H,\ \text{IC}_L,\ \text{IC}_H .$$

**Proposition** (slides frame 30). IR$_H$ is redundant; IR$_L$ and IC$_H$ bind; then IC$_L$ holds iff $q_H\ge q_L$. The
solution:

$$c'(q_H^*)=\theta_H,\qquad c'(q_L^*)=\theta_L-\frac{\alpha_H}{\alpha_L}\Delta,\qquad p_L^*=\theta_Lq_L^*,\qquad p_H^*=\theta_Hq_H^*-\Delta q_L^* .$$

Properties: the low type gets zero surplus; **downward distortion at the bottom**
($c'(q_L^*)<\theta_L$); the high type earns the **information rent** $\Delta q_L^*$; **no distortion at the top**
($c'(q_H^*)=\theta_H$).

### Intuition

The low type is held to her participation constraint and the high type to her incentive constraint:
the binding constraints point "downward", toward the type someone wants to imitate. Every unit sold
to the low type raises the rent the high type can claim, so the seller sells the low type less than
the efficient amount. Nobody wants to imitate the high type, so her quantity carries no rent cost and
is left efficient.

### Derivation

**Step 1 (IR$_H$ is redundant).** Chain IC$_H$, the rent inequality, and IR$_L$:

$$\theta_Hq_H-p_H\ \ge\ \theta_Hq_L-p_L\ \ge\ \theta_Lq_L-p_L\ \ge\ 0 .$$

Any menu satisfying IC$_H$ and IR$_L$ satisfies IR$_H$; drop it.

**Step 2 (IR$_L$ binds).** If $\theta_Lq_L-p_L>0$, raise **both** prices by a small $\varepsilon>0$. Both sides of each IC
fall by $\varepsilon$, so the ICs still hold; IR$_L$ still holds for $\varepsilon$ small; IR$_H$ follows from Step 1.
Profit rises by $(\alpha_L+\alpha_H)\varepsilon=\varepsilon>0$: the original menu was not optimal.

**Step 3 (IC$_H$ binds).** If IC$_H$ is slack, raise $p_H$ alone by a small $\varepsilon$. IC$_H$ still holds; IC$_L$'s
right side $\theta_Lq_H-p_H$ falls, so IC$_L$ is easier; IR$_L$ is untouched. Profit rises by $\alpha_H\varepsilon$.

**Step 4 (eliminate prices by substitution,**
[[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]]**).** From IR$_L$
binding: $p_L=\theta_Lq_L$. From IC$_H$ binding: $p_H=\theta_Hq_H-(\theta_Hq_L-p_L)$; substitute $p_L$:

$$p_H=\theta_Hq_H-(\theta_Hq_L-\theta_Lq_L)=\theta_Hq_H-\Delta q_L .$$

**Step 5 (IC$_L$ reduces to monotonicity).** Substitute both prices into IC$_L$:

$$\theta_Lq_L-\theta_Lq_L\ \ge\ \theta_Lq_H-\theta_Hq_H+\Delta q_L\iff0\ge-\Delta q_H+\Delta q_L\iff q_H\ge q_L .$$

**Step 6 (the reduced objective).** Substitute the prices into the profit:

$$\alpha_H\bigl(\theta_Hq_H-\Delta q_L-c(q_H)\bigr)+\alpha_L\bigl(\theta_Lq_L-c(q_L)\bigr).$$

Collect the $q_L$ terms, writing $\alpha_H\Delta q_L=\alpha_L\cdot\frac{\alpha_H}{\alpha_L}\Delta q_L$:

$$\Pi(q_L,q_H)=\alpha_H\bigl(\theta_Hq_H-c(q_H)\bigr)+\alpha_L\Bigl(\bigl(\underbrace{\theta_L-\tfrac{\alpha_H}{\alpha_L}\Delta}_{\text{virtual value }v_L}\bigr)q_L-c(q_L)\Bigr).$$

**Step 7 (FOCs).** The objective is a sum of a function of $q_H$ and a function of $q_L$, so each is
maximized holding the other fixed
([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]];
[[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]):

$$\frac{\partial\Pi}{\partial q_H}=\alpha_H\bigl(\theta_H-c'(q_H)\bigr)=0\iff c'(q_H^*)=\theta_H ;$$
$$\frac{\partial\Pi}{\partial q_L}=\alpha_L\bigl(v_L-c'(q_L)\bigr)=0\iff c'(q_L^*)=v_L=\theta_L-\frac{\alpha_H}{\alpha_L}\Delta .$$

(Divide each by its positive weight.) SOC: second derivatives $-\alpha_Hc''\le0$ and $-\alpha_Lc''\le0$.

**Step 8 (monotonicity is satisfied).** $v_L<\theta_L<\theta_H$ and $c'$ is non-decreasing, so $q_L^*\le q_H^*$:
ignoring IC$_L$ was harmless.

**Step 9 (the marginal trade-off).** One more unit to the low type earns $\alpha_L(\theta_L-c'(q_L))$ (extra surplus
the seller charges for through $p_L$) and costs $\alpha_H\Delta$ (the rent increase on $p_H$). The FOC equates
them: $\alpha_L(\theta_L-c'(q_L^*))=\alpha_H\Delta$.

**Step 10 (the four properties).** (1) IR$_L$ binds: $\theta_Lq_L^*-p_L^*=0$. (2) $c'(q_L^*)=\theta_L-\frac{\alpha_H}{\alpha_L}\Delta<\theta_L$: below
efficiency. (3) $\theta_Hq_H^*-p_H^*=\theta_Hq_H^*-(\theta_Hq_H^*-\Delta q_L^*)=\Delta q_L^*$. (4) $c'(q_H^*)=\theta_H$: efficient.

### Generic illustration

Running example ($\alpha_H/\alpha_L=\tfrac{1/3}{2/3}=\tfrac12$):

| Step | Computation | Result |
|---|---|---|
| $q_H^*$ | $q_H=3$ | $3$ |
| $q_L^*$ | $q_L=2-\tfrac12(1)$ | $1.5$ (efficient: 2) |
| $p_L^*$ | $2(1.5)$ | $3$ |
| $p_H^*$ | $3(3)-1(1.5)$ | $7.5$ |
| Rent | $1(1.5)$ | $1.5$ |
| Profit from H | $7.5-4.5$ | $3$ |
| Profit from L | $3-1.5^2/2=3-1.125$ | $1.875$ |
| Expected profit | $\tfrac13(3)+\tfrac23(1.875)$ | $2.25$ |

Constraint check: IR$_L$: $3-3=0$ (binds). IC$_H$: $9-7.5=1.5$ and $3(1.5)-3=1.5$ (binds). IR$_H$: $1.5>0$ (slack).
IC$_L$: $0\ge2(3)-7.5=-1.5$ (slack).

**Where the profit went.** Complete information gave $\tfrac{17}6$; screening gives $\tfrac94$; the gap is
$\tfrac{34}{12}-\tfrac{27}{12}=\tfrac7{12}$. Expected rent $\tfrac13(1.5)=\tfrac12=\tfrac6{12}$ (a transfer to the buyer). Deadweight loss on
the low type: efficient surplus $2(2)-2=2$, actual $2(1.5)-1.125=1.875$, loss $0.125$, weighted
$\tfrac23(0.125)=\tfrac1{12}$. Check: $\tfrac6{12}+\tfrac1{12}=\tfrac7{12}$.

### Recognize it when

- "Find the optimal menu", "second-degree price discrimination with two types".
- "Which constraints bind?", "no distortion at the top", "information rent".
- A cost or value function with two types and probabilities, and a request for quantities and
  prices.

### Common mistakes

- Making IR$_H$ and IC$_L$ bind (the "upward" pair): it gives the high type nothing and violates IC$_H$.
- Forgetting to substitute the binding constraints before differentiating, and taking FOCs with
  respect to prices.
- Dropping the weight ratio $\alpha_H/\alpha_L$ (it is not $\alpha_H$).
- Distorting $q_H$: the high type's quantity is efficient.
- Ignoring the corner $q_L^*=0$ when $v_L\le0$ (next sections).

## Versioning quality and two-part tariffs

### Statement

**Versioning.** The screening variable can be quality instead of quantity: $q$ is a version's quality,
$\theta q$ its value to type $\theta$, $c(q)$ its cost. The solution above applies word for word: the top
version has efficient quality, the bottom version is degraded (sometimes deliberately damaged), the
high type keeps a rent. With two discrete versions (full $f$, basic $b$), values $v_k^f$, $v_k^b$ and unit
cost $c$: $p_b=v_L^b$ (IR$_L$) and $p_f=v_H^f-(v_H^b-v_L^b)$ (IC$_H$).

**Two-part tariffs.** A tariff $(p,F)$ charges a marginal price $p$ per unit plus a fixed fee $F$. With
demand $D(p)$ and consumer surplus $CS(p)=\int_p^{\infty}D(s)\,ds$:

- one type: $p=c$ (marginal cost), $F=CS(c)$;
- two types $D_H(p)>D_L(p)$, menu $(p_L,F_L)$, $(p_H,F_H)$:
$$p_H=c,\qquad p_L-c=\frac{\alpha_H\bigl[D_H(p_L)-D_L(p_L)\bigr]}{\alpha_L\,|D_L'(p_L)|}>0,\qquad F_L=CS_L(p_L),\qquad F_H=CS_H(c)-CS_H(p_L)+CS_L(p_L).$$

### Intuition

A two-part tariff separates two jobs: the marginal price controls how much is bought, the fee
collects the surplus. With one type, set the marginal price at cost (biggest pie) and take the pie
with the fee. With two types, the low-demand plan carries a marginal price above cost, which shrinks
what a high-demand buyer could get by choosing it; that is the same downward distortion at the
bottom, now written in prices.

### Derivation

**One type.** Profit per buyer $\Pi(p,F)=F+(p-c)D(p)$. IR: $CS(p)-F\ge0$; it binds (as in
[[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]]), so
$F=CS(p)$ and $\Pi(p)=CS(p)+(p-c)D(p)$. The derivative of $CS$: by the rule for differentiating an integral
with respect to its lower limit ([[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]),
$CS'(p)=-D(p)$. The product rule ([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]) on
$(p-c)D(p)$ gives $D(p)+(p-c)D'(p)$. So

$$\Pi'(p)=-D(p)+D(p)+(p-c)D'(p)=(p-c)D'(p)=0\iff p=c\quad(D'<0).$$

**Two types.** IR$_L$ binds: $F_L=CS_L(p_L)$. IC$_H$ binds: $CS_H(p_H)-F_H=CS_H(p_L)-F_L$, so
$F_H=CS_H(p_H)-CS_H(p_L)+CS_L(p_L)$. Expected profit:

$$\Pi=\alpha_L\bigl[(p_L-c)D_L(p_L)+CS_L(p_L)\bigr]+\alpha_H\bigl[(p_H-c)D_H(p_H)+CS_H(p_H)-CS_H(p_L)+CS_L(p_L)\bigr].$$

Derivative in $p_H$ (only the second bracket's first two terms involve it):
$\alpha_H[D_H+(p_H-c)D_H'-D_H]=\alpha_H(p_H-c)D_H'(p_H)=0\Rightarrow p_H=c$: no distortion at the top.

Derivative in $p_L$, using $CS_k'=-D_k$:

$$\alpha_L\bigl[D_L+(p_L-c)D_L'-D_L\bigr]+\alpha_H\bigl[D_H(p_L)-D_L(p_L)\bigr]=\alpha_L(p_L-c)D_L'(p_L)+\alpha_H\bigl[D_H(p_L)-D_L(p_L)\bigr]=0 .$$

Move the first term and divide by $\alpha_L|D_L'|>0$ (with $D_L'=-|D_L'|$): the formula in the statement. The
right side is positive because $D_H>D_L$, so $p_L>c$.

**Discrete versions.** IR$_L$ binds: $p_b=v_L^b$. IC$_H$ binds: $v_H^f-p_f=v_H^b-p_b$, so $p_f=v_H^f-(v_H^b-v_L^b)$: the
rent is $v_H^b-v_L^b$, how much more the high type values the **basic** version. Degrading the basic
version lowers $v_H^b$ (and usually $v_L^b$ by less), which shrinks the rent: damaged goods.

### Generic illustration

**Two-part tariffs.** $D_L(p)=8-p$, $D_H(p)=10-p$, $c=2$, $\alpha_L=\alpha_H=\tfrac12$; $CS_k(p)=(a_k-p)^2/2$ with $a_L=8$, $a_H=10$.

- One type (low only): $p=2$, $F=CS_L(2)=36/2=18$. Compare linear pricing: $\max_p(p-2)(8-p)$, FOC
  $10-2p=0$, $p=5$, profit $3\cdot3=9$.
- Menu: $p_H=2$; $p_L-2=\dfrac{\tfrac12[(10-p_L)-(8-p_L)]}{\tfrac12\cdot1}=2$, so $p_L=4$ (SOC: $-\alpha_L<0$).
  $F_L=CS_L(4)=16/2=8$; $F_H=CS_H(2)-CS_H(4)+CS_L(4)=32-18+8=22$; rent $CS_H(4)-F_L=18-8=10$.
- Profit: low $(4-2)(4)+8=16$; high $0+22=22$; expected $19$.
- Benchmarks: complete information $\tfrac12(18)+\tfrac12(32)=25$; one tariff for both, $F=CS_L(p)$, maximizes
  $(8-p)^2/2+(p-2)(9-p)$, derivative $-(8-p)+(9-p)-(p-2)=3-p$, so $p=3$ and profit $12.5+6=18.5$; high type only
  $\tfrac12(32)=16$. Ranking: $25>19>18.5>16$.

**Versioning.** One pro buyer values full/basic at $200/90$, two casual buyers at $100/80$, cost $0$.
$p_b=80$; $p_f=200-(90-80)=190$; profit $2(80)+190=350$; rent $10$. Alternatives: full only at $200$ to the pro
($200$); full at $100$ to all ($300$); basic at $80$ to all ($240$). The menu wins. If the basic version were
less damaged, worth $95$ to the pro, then $p_f=185$ and profit $345$: damaging the basic version pays.

### Recognize it when

- "Student and professional versions", "premium and basic", "economy and business", a version that
  is "deliberately slowed".
- "Fixed fee plus per-unit price", "calling plans", "membership plus usage fee", "a menu of
  tariffs".
- Two demand curves, one above the other, and a question on marginal prices.

### Common mistakes

- Setting both marginal prices at cost in the two-type menu: both types then pick the lower fee.
- Forgetting $CS'(p)=-D(p)$, or its sign.
- Computing the versioning rent with the full version's values; the rent is the high type's surplus
  from the **basic** version.
- Comparing only the menu with complete information; the profit comparison must include the other
  feasible strategies (one price for all, high type only).

## Excluding the low type

### Statement

The low type is served iff its virtual value is positive at zero quantity. With $c'(0)=0$:

$$q_L^*=0\iff\theta_L-\frac{\alpha_H}{\alpha_L}\Delta\le0\iff\alpha_H\ \ge\ \frac{\theta_L}{\theta_H}.$$

Profit comparison: serving both minus serving only the high type equals
$\alpha_L\max_{q\ge0}[v_Lq-c(q)]\ge0$, which is $\alpha_L v_L^2/2$ under $c=q^2/2$ when $v_L>0$. Discrete versions: serve both iff
$N_L(v_L^b-c)\ge N_H(v_H^b-v_L^b)$, where $N_k$ is the number of type-$k$ buyers.

### Intuition

Serving the low type earns its surplus, but every unit sold to it raises the rent paid to every
high type. When high types are numerous, or the low type's value small, the rent cost exceeds the
gain at every quantity, and the seller drops the low segment: it then sells only to high types and
extracts all their surplus.

### Derivation

**Step 1 (corner).** The $q_L$ part of the reduced objective, $\alpha_L(v_Lq_L-c(q_L))$, is concave; its derivative
at $q_L=0$ is $\alpha_L(v_L-c'(0))=\alpha_Lv_L$. If $v_L\le0$ the derivative is non-positive at $0$ and, by concavity,
non-increasing after: the maximum on $q_L\ge0$ is the corner $q_L^*=0$
([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).

**Step 2 (threshold).** $v_L\le0\iff\theta_L\le\frac{\alpha_H}{\alpha_L}\Delta$. Multiply by $\alpha_L>0$: $\alpha_L\theta_L\le\alpha_H(\theta_H-\theta_L)$. Substitute
$\alpha_L=1-\alpha_H$ and expand: $\theta_L-\alpha_H\theta_L\le\alpha_H\theta_H-\alpha_H\theta_L$. Add $\alpha_H\theta_L$: $\theta_L\le\alpha_H\theta_H$. Divide by
$\theta_H>0$: $\alpha_H\ge\theta_L/\theta_H$ ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · threshold]]).

**Step 3 (compare profits).** With $q_L=0$: $p_L=0$, rent $\Delta\cdot0=0$, $p_H=\theta_Hq_H$; profit
$\Pi^{ex}=\alpha_H(\theta_Hq_H^*-c(q_H^*))$, which is the first term of the reduced objective. So

$$\Pi^{both}-\Pi^{ex}=\alpha_L\max_{q_L\ge0}\bigl[v_Lq_L-c(q_L)\bigr].$$

Under $c=q^2/2$ and $v_L>0$: $q_L^*=v_L$, and $v_Lq_L^*-(q_L^*)^2/2=v_L^2-v_L^2/2=v_L^2/2$.

**Step 4 (discrete versions).** Serving both earns $N_Lp_b+N_Hp_f-(\text{costs})$ with $p_b=v_L^b$,
$p_f=v_H^f-(v_H^b-v_L^b)$; serving only the high type with the full version earns $N_H(v_H^f-c)$. Subtract:

$$\Pi^{both}-\Pi^{H\ only}=N_L(v_L^b-c)-N_H(v_H^b-v_L^b).$$

The first term is what the low segment adds; the second is the rent paid to all high buyers. Also
compare with a single price to everyone, which this formula does not cover.

### Generic illustration

Running example: threshold $\theta_L/\theta_H=\tfrac23$.

- $\alpha_H=\tfrac13<\tfrac23$: serve both. $v_L=1.5$, $\Pi^{ex}=\tfrac13(4.5)=1.5$, $\Pi^{both}-\Pi^{ex}=\tfrac23\cdot\tfrac{1.5^2}2=0.75$, so
  $\Pi^{both}=2.25$, as computed in [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]].
- $\alpha_H=\tfrac34\ge\tfrac23$: $v_L=2-\tfrac{3/4}{1/4}(1)=2-3=-1<0$, so $q_L^*=0$. Menu: $(q_H,p_H)=(3,9)$ only; profit
  $\tfrac34(9-4.5)=3.375$. No rent is paid; the loss against complete information,
  $\tfrac14(2)+\tfrac34(4.5)-3.375=0.5$, is exactly the low type's lost trade.

Versioning example: $N_L(v_L^b-c)=2(80)=160\ge N_H(v_H^b-v_L^b)=1(10)=10$: serve both; indeed $350-200=150=160-10$.

### Recognize it when

- "Would the firm rather serve only the high-valuation customers?", "under what conditions does the
  firm stop offering the cheap version?".
- A share or number of high types rises, or the low type's value falls, in a comparative-statics part.
- The FOC for $q_L$ gives a negative number.

### Common mistakes

- Reporting a negative $q_L^*$ from the FOC instead of the corner $q_L^*=0$.
- Comparing the screening menu with complete-information profit instead of with the exclusion
  profit.
- Forgetting that after exclusion the high type's price rises to her full value (no rent).
- Using $\alpha_H\ge\tfrac12$ (or any fixed number) as the exclusion rule; the threshold is $\theta_L/\theta_H$, and with
  other cost or value functions it must be derived again from the virtual value.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Screening versus signaling

- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]]

### Participation constraints

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.2 Do buyers sort themselves?|C9.2 Do buyers sort themselves?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.3 Heavy users who buy the small plan|C9.3 Heavy users who buy the small plan]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#7. Milgrom & Roberts Food for Thought 4|7. Milgrom & Roberts Food for Thought 4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]

### Incentive-compatibility constraints

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.1 What the revelation principle says|C9.1 What the revelation principle says]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.2 Do buyers sort themselves?|C9.2 Do buyers sort themselves?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.3 Heavy users who buy the small plan|C9.3 Heavy users who buy the small plan]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.4 Two silent assumptions of a menu|C9.4 Two silent assumptions of a menu]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]

### Which constraints bind

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.1 What the revelation principle says|C9.1 What the revelation principle says]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.2 Do buyers sort themselves?|C9.2 Do buyers sort themselves?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.3 Heavy users who buy the small plan|C9.3 Heavy users who buy the small plan]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]

### Versioning quality and two-part tariffs

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.4 Two silent assumptions of a menu|C9.4 Two silent assumptions of a menu]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]

### Excluding the low type

- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
<!-- used-in:end -->
