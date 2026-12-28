---
tags: [theory, concept]
date: 2026-12-05
---

# Cournot quantity competition

Cournot is the workhorse model of firms that choose **how much to produce** (capacity, output,
catch, extraction) and let the market price clear whatever total quantity arrives. It is the first
continuous game in which a Nash equilibrium is found by writing each player's first-order condition,
reading it as a best-response function, and intersecting the best responses. Reach for it when a
statement says firms choose quantities simultaneously, the good is homogeneous, and the price is
given by an inverse demand $P(Q)$; and when a question asks how the outcome compares with monopoly,
with perfect competition, with more firms, or with firms of different efficiency.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|power, constant and sum rules]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|second-order condition]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner solutions]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|optimizing with the others held fixed]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|two equations by substitution]] · [[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|the sum trick]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|thresholds]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|best responses from FOCs]] · [[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|solving for the equilibrium]] · [[Listas/theory/concepts/C06-continuous-games#Symmetric equilibria and n players|symmetric equilibria and n players]]
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 Cournot]] (same notation: $P=a-bQ$, $q^m$, $q^{cp}$) · [[Notas/L01/L01-07-cournot-iesds|L01 Cournot by IESDS]] · [[Notas/L02/L02-01-best-response-rationalizability|L02 best responses and rationalizability]] · [[Notas/L06/L06-02-cournot-collusion|L06 Cournot collusion]]
**Books:** Tadelis §5.2.3 Cournot Duopoly (p. 87), §4.2.2 Example: Cournot Duopoly (p. 65), §4.3.4 The Cournot Duopoly Revisited (p. 73) · Gibbons §1.2.A Cournot Model of Duopoly (p. 14) · MWG §12.C Static Models of Oligopoly (p. 387) · Muñoz-Garcia & Toro-Gonzalez Ch. 2 (pp. 37–84) and Ch. 5 (pp. 215–271).

Notation used throughout: inverse demand $P(Q)=a-bQ$ for $Q\le a/b$ (and $0$ above), with $a>0$
the choke price and $b>0$ the slope; $q_i\ge0$ firm $i$'s output; $Q=\sum_iq_i$ total output;
$Q_{-i}=\sum_{j\ne i}q_j$ the rivals' total; constant marginal cost $c_i$ (or $c$ when common), no
fixed cost, $0\le c<a$; profit $\pi_i$.

## The Cournot duopoly

### Statement

Two firms choose $q_1,q_2\ge0$ simultaneously. Firm $i$'s payoff is

$$\pi_i(q_i,q_j)=P(q_i+q_j)\,q_i-c\,q_i=\bigl(a-b(q_i+q_j)-c\bigr)q_i .$$

**Result.** Firm $i$'s best response is

$$BR_i(q_j)=\max\Bigl\{0,\ \frac{a-c-bq_j}{2b}\Bigr\},$$

and the unique Nash equilibrium is

$$q_1^*=q_2^*=\frac{a-c}{3b},\qquad Q^*=\frac{2(a-c)}{3b},\qquad P^*=\frac{a+2c}{3},\qquad
\pi_i^*=\frac{(a-c)^2}{9b}.$$

A useful identity, valid at any interior best response: $P-c=b\,q_i$, so $\pi_i=b\,q_i^2$.

### Intuition

Each firm treats the rival's output as given and acts as a monopolist on the **residual demand**
$P=(a-bq_j)-bq_i$: the rival's output shifts the intercept down by $bq_j$. A monopolist on a demand
with intercept $A$ produces $(A-c)/(2b)$, so each extra unit from the rival lowers the best reply by
half a unit (slope $-\tfrac12$): outputs are **strategic substitutes**. The equilibrium is the one
point where each firm's output is the best reply to the other's.

### Derivation

1. **Write the profit as a function of the firm's own choice, the rival's held fixed**
   ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]).
   Expand the product, collecting what does not depend on $q_i$:
   $$\pi_i=(a-c-bq_j)\,q_i-b\,q_i^2 .$$
   The bracket $(a-c-bq_j)$ is a constant from firm $i$'s point of view.
2. **Differentiate with respect to $q_i$ term by term**
   ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01, power and constant rules]]).
   The first term is a constant times $q_i^1$, whose derivative is the constant: $a-c-bq_j$. The
   second is $b$ times $q_i^2$, whose derivative is $b\cdot2q_i$. Hence
   $$\frac{\partial\pi_i}{\partial q_i}=a-c-bq_j-2bq_i .$$
3. **Second-order condition** ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
   Differentiate once more: $\partial^2\pi_i/\partial q_i^2=-2b<0$. The profit is a strictly concave
   parabola in $q_i$, so a point where the first derivative is zero is the unique maximum, and the
   derivative is decreasing in $q_i$.
4. **First-order condition** ([[Listas/theory/math/M02-optimization#First-order condition|M02]]).
   Set the derivative to zero: $a-c-bq_j-2bq_i=0$. Add $2bq_i$ to both sides:
   $2bq_i=a-c-bq_j$. Divide both sides by $2b>0$:
   $$q_i=\frac{a-c-bq_j}{2b}=\frac{a-c}{2b}-\frac12q_j .$$
5. **Corner** ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02]]).
   If $a-c-bq_j\le0$, i.e. $q_j\ge(a-c)/b$, the derivative at $q_i=0$ is $a-c-bq_j\le0$, and since
   the derivative decreases in $q_i$ it is negative for every $q_i>0$: profit falls as soon as the
   firm produces, so $q_i=0$. Combining the two cases gives $BR_i(q_j)=\max\{0,(a-c-bq_j)/(2b)\}$.
   (Outputs with $Q>a/b$ drive the price to zero and earn $-cq_i\le0$, so they are never better than
   the formula's answer.)
6. **Equilibrium: both firms on their best responses at once**
   ([[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|C06]]). For an interior
   equilibrium, move the $q$ terms of each FOC to the right-hand side:
   $$2bq_1+bq_2=a-c,\qquad bq_1+2bq_2=a-c .$$
   Subtract the second from the first: $bq_1-bq_2=0$, so $q_1=q_2$ (symmetry is **derived**, not
   assumed). Substitute $q_2=q_1$ into the first: $3bq_1=a-c$; divide by $3b$:
   $q_1^*=(a-c)/(3b)$ ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).
7. **No corner equilibrium.** If $q_1=0$, firm 2's best reply is $(a-c)/(2b)$, and firm 1's best reply
   to that is $\bigl(a-c-(a-c)/2\bigr)/(2b)=(a-c)/(4b)>0$, not 0. So the interior point is the
   unique equilibrium.
8. **Price and profit.** $Q^*=2(a-c)/(3b)$, so $P^*=a-bQ^*=a-\tfrac23(a-c)=\tfrac{3a-2a+2c}{3}=\tfrac{a+2c}{3}$.
   The margin is $P^*-c=\tfrac{a+2c-3c}{3}=\tfrac{a-c}{3}$ and
   $\pi_i^*=(P^*-c)q_i^*=\tfrac{a-c}{3}\cdot\tfrac{a-c}{3b}=\tfrac{(a-c)^2}{9b}$.
9. **The identity $P-c=bq_i$.** The FOC says $a-c-bq_j-bq_i=bq_i$; the left side is $P-c$. So at any
   interior best reply the margin equals $b$ times own output, and $\pi_i=(P-c)q_i=bq_i^2$.

The same equilibrium is what survives iterated elimination of never-best replies: outputs above
$(a-c)/(2b)$ are never a best reply, which raises the minimum best reply, and so on, converging to
$(a-c)/(3b)$ ([[Listas/theory/concepts/C03-iesds#IESDS in continuous games|C03, IESDS in continuous games]];
[[Notas/L01/L01-07-cournot-iesds|L01 Cournot by IESDS]]).

### Generic illustration

$P=40-2Q$, $c=4$ (so $a=40$, $b=2$, $a-c=36$).

- Profit: $\pi_i=(40-2q_i-2q_j-4)q_i=(36-2q_j)q_i-2q_i^2$.
- FOC: $36-2q_j-4q_i=0\Rightarrow q_i=9-\tfrac12q_j$; corner at $q_j\ge18$.
- Equilibrium: $q_i=9-\tfrac12q_i\Rightarrow\tfrac32q_i=9\Rightarrow q_i^*=6$; formula check
  $36/(3\cdot2)=6$.
- $Q^*=12$, $P^*=40-24=16$; formula check $(40+8)/3=16$.
- $\pi_i^*=(16-4)\cdot6=72$; identity check $b\,q_i^2=2\cdot36=72$.

On a graph with $q_1$ horizontal and $q_2$ vertical, $BR_1$ runs from $(9,0)$ to $(0,18)$ and $BR_2$
from $(0,9)$ to $(18,0)$; they cross once at $(6,6)$
([[Listas/theory/math/M03-linear-systems#Intersection of two lines on a graph|M03, intersection of lines]]).

### Recognize it when

- Firms choose **quantities, outputs, capacities, production levels** simultaneously.
- The good is homogeneous and a single market price $P(Q)$ depends on **total** output.
- The question asks for "reaction functions", "best-response functions", "the Cournot equilibrium".

### Common mistakes

- Differentiating $P(Q)Q$ with respect to $Q$ (the monopolist's problem) instead of $P(q_i+q_j)q_i$
  with respect to $q_i$ alone: the rival's output is a constant in firm $i$'s problem.
- Losing the factor 2 on $q_i^2$: the derivative of $-bq_i^2$ is $-2bq_i$, not $-bq_i$.
- Imposing $q_1=q_2$ in the FOC **before** differentiating. Symmetry may be imposed only after the
  FOC is written, and only when the firms are identical.
- Forgetting the corner $\max\{0,\cdot\}$ in the best response.
- Calling the equilibrium "the intersection of the demand and the best response": it is the
  intersection of the two best responses.
- Reporting the joint-profit split $(a-c)/(4b)$ each as the equilibrium; it is not a best reply to
  itself (see [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition]]).

## n firms and the competitive limit

### Statement

With $n$ identical firms (marginal cost $c$) the unique Nash equilibrium is symmetric:

$$q_i^*=\frac{a-c}{(n+1)b},\qquad Q^*=\frac{n}{n+1}\cdot\frac{a-c}{b},\qquad
P^*=\frac{a+nc}{n+1},\qquad \pi_i^*=\frac{(a-c)^2}{(n+1)^2b}.$$

As $n\to\infty$: $q_i^*\to0$, $Q^*\to(a-c)/b$ (the competitive quantity), $P^*\to c$, and
industry profit $n(a-c)^2/((n+1)^2b)\to0$. With $n=1$ the formulas give the monopoly outcome.

### Intuition

Each firm's own output depresses the price on its **own** units only; with many firms each firm's
share is small, so the price effect it internalizes is small, and it behaves almost like a price
taker. The markup $P^*-c=(a-c)/(n+1)$ shrinks like $1/(n+1)$.

### Derivation

1. **Profit with $n$ firms.** $\pi_i=\bigl(a-c-bQ_{-i}-bq_i\bigr)q_i=(a-c-bQ_{-i})q_i-bq_i^2$.
2. **FOC**, as in the duopoly with $Q_{-i}$ in place of $q_j$
   ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]):
   $a-c-bQ_{-i}-2bq_i=0$. SOC: $-2b<0$.
3. **Rewrite with total output.** Since $Q_{-i}+q_i=Q$, we have $bQ_{-i}+2bq_i=bQ+bq_i$. The FOC
   becomes $a-c-bQ-bq_i=0$, i.e.
   $$q_i=\frac{a-c-bQ}{b}\qquad\text{for every active firm } i .$$
   The right side does not depend on $i$, so **all active firms produce the same output**.
4. **No firm is inactive.** A firm with $q_i=0$ needs its derivative at zero to be $\le0$:
   $a-c-bQ\le0$. But then every active firm's output $(a-c-bQ)/b\le0$, so no firm produces, $Q=0$,
   and $a-c\le0$, contradicting $a>c$.
5. **Sum trick** ([[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|M03]]).
   Add the $n$ equations $bq_i=a-c-bQ$: $bQ=n(a-c)-nbQ$. Add $nbQ$ to both sides:
   $(n+1)bQ=n(a-c)$. Divide by $(n+1)b$:
   $$Q^*=\frac{n(a-c)}{(n+1)b},\qquad q_i^*=\frac{Q^*}{n}=\frac{a-c}{(n+1)b}.$$
6. **Price.** $P^*=a-bQ^*=a-\frac{n(a-c)}{n+1}=\frac{(n+1)a-na+nc}{n+1}=\frac{a+nc}{n+1}$.
7. **Profit.** $P^*-c=\frac{a+nc-(n+1)c}{n+1}=\frac{a-c}{n+1}$, so
   $\pi_i^*=\frac{a-c}{n+1}\cdot\frac{a-c}{(n+1)b}=\frac{(a-c)^2}{(n+1)^2b}$.
8. **Limits.** Divide numerator and denominator by $n$:
   $P^*=\frac{a/n+c}{1/n+1}\to\frac{0+c}{0+1}=c$, and $\frac{n}{n+1}=\frac{1}{1+1/n}\to1$, so
   $Q^*\to(a-c)/b$. The per-firm output has $n+1$ in the denominator and a fixed numerator, so it goes
   to 0.
9. **Monotonicity in $n$.** $\frac{n+1}{n+2}-\frac{n}{n+1}=\frac{(n+1)^2-n(n+2)}{(n+1)(n+2)}=\frac{1}{(n+1)(n+2)}>0$:
   total output rises with every entrant, and the price falls.

### Generic illustration

$P=40-2Q$, $c=4$: $q_i^*=18/(n+1)$, $Q^*=18n/(n+1)$, $P^*=(40+4n)/(n+1)$,
$\pi_i^*=1296/(2(n+1)^2)=648/(n+1)^2$.

| $n$ | $q_i^*$ | $Q^*$ | $P^*$ | $\pi_i^*$ |
|---|---|---|---|---|
| 1 | 9 | 9 | 22 | 162 |
| 2 | 6 | 12 | 16 | 72 |
| 3 | 4.5 | 13.5 | 13 | 40.5 |
| 5 | 3 | 15 | 10 | 18 |
| $\to\infty$ | $\to0$ | $\to18$ | $\to4$ | $\to0$ |

Check one row by the margin identity: $n=3$, $P^*-c=9=b\,q_i^*=2\cdot4.5$.

### Recognize it when

- "$n$ firms", "as the number of firms grows", "free entry", "is this familiar?" (the competitive
  limit).
- Payoffs depend on own output and the **sum** of the others' outputs.

### Common mistakes

- Writing the FOC with $2bQ_{-i}$ or with $bQ$ in place of $bQ_{-i}$: only own output carries the
  factor 2.
- Solving $n$ equations one by one instead of using the sum trick, or imposing symmetry before step 3
  shows that it holds.
- Concluding that the per-firm profit times $n$ is constant: industry profit falls with $n$.
- Saying $P^*$ reaches $c$ at a finite $n$; it only approaches it.

## Asymmetric costs

### Statement

Duopoly with marginal costs $c_1,c_2<a$. If $a-2c_i+c_j>0$ for both firms, the unique equilibrium is
interior:

$$q_i^*=\frac{a-2c_i+c_j}{3b},\qquad Q^*=\frac{2a-c_1-c_2}{3b},\qquad P^*=\frac{a+c_1+c_2}{3},\qquad
\pi_i^*=b\,(q_i^*)^2 .$$

If $c_1\ge\frac{a+c_2}{2}$ (firm 1's cost is at least firm 2's **monopoly price**), the unique
equilibrium is the corner $q_1^*=0$, $q_2^*=\frac{a-c_2}{2b}$: firm 2 is a monopolist.

**$n$ firms with costs $c_1\le c_2\le\dots\le c_n$.** If the set of active firms is $A$ with $k$ members
and $C_A=\sum_{j\in A}c_j$, then
$$P^*=\frac{a+C_A}{k+1},\qquad q_i^*=\frac{P^*-c_i}{b}\ (i\in A),$$
and the set is consistent iff every $i\in A$ has $c_i<P^*$ and every firm outside has $c_i\ge P^*$.

### Intuition

A lower cost shifts a firm's best response outward, so it produces more and the rival, whose best
reply slopes down, produces less. The more efficient firm sells exactly $(c_j-c_i)/b$ more. A firm is
active only if it can sell at a margin: if its cost is at least the price that the other firm would set
alone, even its first unit loses money.

### Derivation

1. **Best responses** with own cost $c_i$: same steps as in [[Listas/theory/concepts/C07-cournot#The Cournot duopoly]],
   $BR_i(q_j)=\max\{0,(a-c_i-bq_j)/(2b)\}$.
2. **Interior system** ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]):
   $$2bq_1+bq_2=a-c_1\quad(1),\qquad bq_1+2bq_2=a-c_2\quad(2).$$
   Multiply (1) by 2: $4bq_1+2bq_2=2a-2c_1$. Subtract (2): $3bq_1=2a-2c_1-a+c_2=a-2c_1+c_2$. Divide
   by $3b$: $q_1^*=(a-2c_1+c_2)/(3b)$. Swapping the labels gives $q_2^*$.
3. **Total, price, margin.** Add: $Q^*=\frac{(a-2c_1+c_2)+(a-2c_2+c_1)}{3b}=\frac{2a-c_1-c_2}{3b}$.
   Then $P^*=a-\frac{2a-c_1-c_2}{3}=\frac{a+c_1+c_2}{3}$, and
   $P^*-c_1=\frac{a+c_2-2c_1}{3}=b\,q_1^*$, as the identity predicts.
4. **Output gap.** $q_1^*-q_2^*=\frac{(a-2c_1+c_2)-(a-2c_2+c_1)}{3b}=\frac{c_2-c_1}{b}$.
5. **When the formula fails** ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04, thresholds]]).
   $q_1^*>0\iff a-2c_1+c_2>0\iff 2c_1<a+c_2\iff c_1<\frac{a+c_2}{2}$ (add $2c_1$ to both sides, then
   divide by 2). So the interior formula is valid only below that threshold; above it, it returns a
   negative quantity, which is not a strategy.
6. **The corner equilibrium.** Suppose $c_1\ge\frac{a+c_2}{2}$. Candidate: $q_1=0$,
   $q_2=\frac{a-c_2}{2b}$.
   - Firm 2: $BR_2(0)=\frac{a-c_2}{2b}$. ✓
   - Firm 1: $BR_1\bigl(\tfrac{a-c_2}{2b}\bigr)=\max\Bigl\{0,\frac{a-c_1-\frac{a-c_2}{2}}{2b}\Bigr\}=\max\Bigl\{0,\frac{a-2c_1+c_2}{4b}\Bigr\}=0$,
     because the numerator is $\le0$ in this region. ✓
   - Reading: firm 2's monopoly price is $a-b\frac{a-c_2}{2b}=\frac{a+c_2}{2}\le c_1$, so firm 1
     cannot sell a unit at a margin.
7. **Uniqueness in the corner region.** No interior equilibrium exists (step 5). The other corner,
   $q_2=0$, fails: firm 1 would produce $\frac{a-c_1}{2b}$ and firm 2's best reply to it is
   $\frac{a-2c_2+c_1}{4b}>0$, positive because $c_2<c_1<a$ makes $a+c_1-2c_2>0$.
8. **$n$ heterogeneous firms.** Each active firm's FOC is $a-c_i-bQ-bq_i=0$, i.e. $bq_i=P-c_i$
   (as in [[Listas/theory/concepts/C07-cournot#n firms and the competitive limit]], step 3). Sum over the $k$ active firms:
   $bQ=k(a-bQ)-C_A$, so $(k+1)bQ=ka-C_A$ and
   $P=a-bQ=\frac{(k+1)a-ka+C_A}{k+1}=\frac{a+C_A}{k+1}$. An inactive firm needs its derivative at
   zero, $a-c_i-bQ=P-c_i$, to be $\le0$: $c_i\ge P$. **Procedure:** order firms by cost, add them one at
   a time, recompute $P$, and stop when the next firm's cost is at least the current $P$.
9. **Comparative statics (interior)**
   ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01, partial derivatives]]):
   $\partial q_1^*/\partial c_1=-\frac{2}{3b}$, $\partial q_2^*/\partial c_1=+\frac{1}{3b}$,
   $\partial P^*/\partial c_1=+\frac13$. A cost increase passes one-third into the price; the rival
   picks up half the output the firm sheds.

### Generic illustration

$P=40-2Q$.

- **Interior.** $c_1=4$, $c_2=10$: threshold check $c_2=10<\frac{40+4}{2}=22$. Then
  $q_1^*=\frac{40-8+10}{6}=7$, $q_2^*=\frac{40-20+4}{6}=4$, $P^*=\frac{40+14}{3}=18$. Margins:
  $18-4=14=2\cdot7$ ✓, $18-10=8=2\cdot4$ ✓. Profits $98$ and $32$. Gap $7-4=3=(10-4)/2$ ✓.
- **Corner.** $c_1=4$, $c_2=25\ge22$: the formula would give $q_2=\frac{40-50+4}{6}=-1$, which is not
  a strategy. The equilibrium is $q_2^*=0$, $q_1^*=\frac{36}{4}=9$, price $22\le25$: firm 2 cannot
  sell at a margin.
- **Three firms.** $c=(4,6,18)$. All three: $P=\frac{40+28}{4}=17<18$, so firm 3 would be inactive;
  drop it. Two firms: $P=\frac{40+10}{3}=\frac{50}{3}\approx16.7<18$ ✓ consistent. Outputs
  $q_1=\frac{50/3-4}{2}=\frac{19}{3}$, $q_2=\frac{50/3-6}{2}=\frac{16}{3}$; the duopoly formula gives
  $\frac{40-8+6}{6}=\frac{19}{3}$ ✓.

### Recognize it when

- "Firms have different marginal costs", "$c_1<c_2$", "what if one firm is much less efficient?",
  "does the high-cost firm produce?".
- A parameter restriction in the statement (e.g. a bound on $c_i$ relative to $a$) signals that the
  answer changes form across a threshold.

### Common mistakes

- Reporting a negative quantity from the interior formula instead of switching to the corner.
- Checking only the excluded firm in the corner equilibrium: the active firm must also be on its
  best response, at its **monopoly** output, not at the interior formula.
- Swapping $c_i$ and $c_j$ in $a-2c_i+c_j$: own cost enters with weight 2, the rival's with weight 1.
- In the $n$-firm case, computing $P$ with a firm included whose cost exceeds that price.

## Cournot against monopoly and competition

### Statement

With common cost $c$:

| Structure | Total output | Price | Industry profit |
|---|---|---|---|
| Monopoly (or cartel) | $Q^m=\frac{a-c}{2b}$ | $\frac{a+c}{2}$ | $\frac{(a-c)^2}{4b}$ |
| Cournot duopoly | $\frac{2(a-c)}{3b}$ | $\frac{a+2c}{3}$ | $\frac{2(a-c)^2}{9b}$ |
| Cournot, $n$ firms | $\frac{n}{n+1}\frac{a-c}{b}$ | $\frac{a+nc}{n+1}$ | $\frac{n(a-c)^2}{(n+1)^2b}$ |
| Perfect competition | $Q^c=\frac{a-c}{b}$ | $c$ | 0 |

Cournot output lies strictly between monopoly and competition, and industry profit is strictly below
monopoly profit; yet the monopoly split $q_i=Q^m/2$ is **not** an equilibrium, because each firm's
best reply to it is larger. Deadweight loss: $\frac{(a-c)^2}{8b}$ (monopoly),
$\frac{(a-c)^2}{18b}$ (duopoly), $\frac{(a-c)^2}{2b(n+1)^2}$ ($n$ firms).

### Intuition

When firm $i$ adds a unit, the price falls on all units sold. A monopolist counts the loss on every
unit; a Cournot firm counts it only on its own units and ignores the loss it inflicts on its rival.
This negative externality between firms is why they overproduce relative to the cartel, which is good
for consumers and bad for joint profit: the cartel is a prisoner's dilemma.

### Derivation

1. **Monopoly.** Maximize $(a-bQ-c)Q=(a-c)Q-bQ^2$. FOC: $a-c-2bQ=0\Rightarrow Q^m=\frac{a-c}{2b}$
   (SOC $-2b<0$). Price $a-\frac{a-c}{2}=\frac{a+c}{2}$; profit
   $\bigl(\frac{a+c}{2}-c\bigr)\frac{a-c}{2b}=\frac{(a-c)^2}{4b}$.
2. **Competition.** Price equals marginal cost: $a-bQ=c\Rightarrow Q^c=\frac{a-c}{b}=2Q^m$.
3. **Ordering of outputs.** Each is $\frac{a-c}{b}$ times $\tfrac12$, $\tfrac23$ (or
   $\tfrac{n}{n+1}$), $1$; since $\tfrac12<\tfrac23\le\tfrac{n}{n+1}<1$ for $n\ge2$, the outputs are
   ordered and prices in reverse.
4. **Profits.** $\frac{2}{9}<\frac14$ because $\frac{8}{36}<\frac{9}{36}$.
5. **Why the cartel split is not an equilibrium.** Best reply to $q_j=\frac{a-c}{4b}$:
   $$BR_i=\frac{a-c-b\frac{a-c}{4b}}{2b}=\frac{\tfrac34(a-c)}{2b}=\frac{3(a-c)}{8b}>\frac{2(a-c)}{8b}=\frac{a-c}{4b}.$$
6. **Where the externality sits.** Differentiate joint profit $(a-c-bQ)Q$ with respect to $q_i$
   ([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01, product rule]]): since
   $\partial Q/\partial q_i=1$, the derivative is $(a-c-bQ)+Q\cdot(-b)=a-c-2bQ$. Firm $i$'s own
   derivative is $a-c-bQ-bq_i$. The difference is $(a-c-bQ-bq_i)-(a-c-2bQ)=b(Q-q_i)=bq_j>0$: at
   the cartel point a Cournot firm's marginal profit is positive, so it expands.
7. **Welfare.** Consumer surplus is the triangle between demand and price:
   $CS=\tfrac12(a-P)Q=\tfrac12(bQ)Q=\tfrac{b}{2}Q^2$ (the area under a straight line; see
   [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07, integrals]] for the
   general area). The deadweight loss is the triangle between $Q$ and $Q^c$ with height $P-c$:
   $DWL=\tfrac12(P-c)(Q^c-Q)$. Monopoly: $\tfrac12\cdot\tfrac{a-c}{2}\cdot\tfrac{a-c}{2b}=\tfrac{(a-c)^2}{8b}$.
   $n$ firms: $P-c=\tfrac{a-c}{n+1}$ and $Q^c-Q=\tfrac{a-c}{b}\bigl(1-\tfrac{n}{n+1}\bigr)=\tfrac{a-c}{(n+1)b}$,
   so $DWL=\tfrac{(a-c)^2}{2b(n+1)^2}$; $n=2$ gives $\tfrac{(a-c)^2}{18b}$.

### Generic illustration

$P=40-2Q$, $c=4$. Total surplus at the competitive outcome is $\tfrac12\cdot36\cdot18=324$.

| Structure | $Q$ | $P$ | Industry profit | $CS=Q^2$ | DWL | Sum |
|---|---|---|---|---|---|---|
| Monopoly | 9 | 22 | 162 | 81 | 81 | 324 |
| Cournot, 2 | 12 | 16 | 144 | 144 | 36 | 324 |
| Cournot, 3 | 13.5 | 13 | 121.5 | 182.25 | 20.25 | 324 |
| Competition | 18 | 4 | 0 | 324 | 0 | 324 |

Cartel deviation: at the split $(4.5,4.5)$ each earns $(22-4)\cdot4.5=81$. The best reply to $4.5$ is
$9-2.25=6.75$; then $Q=11.25$, $P=17.5$, the deviator earns $13.5\cdot6.75=91.125>81$ and the loyal
firm $13.5\cdot4.5=60.75$. Restricting each firm to {split, best reply to the split} produces a
prisoner's-dilemma matrix ([[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02, social dilemmas]]).

### Recognize it when

- "Compare with monopoly / perfect competition", "is the cartel stable?", "consumer surplus",
  "deadweight loss", "why don't the firms produce the monopoly quantity?".
- The question sets up collusion in one period; the repeated version is
  [[Listas/theory/concepts/C18-collusion#Cournot collusion and punishments|C18, Cournot collusion]]; the
  sequential version is [[Listas/theory/concepts/C13-commitment-stackelberg#Stackelberg leadership|C13, Stackelberg]].

### Common mistakes

- Comparing **per-firm** Cournot output with **total** monopoly output.
- Thinking Cournot profit is higher than monopoly because "two firms earn more": industry profit is
  lower.
- Computing consumer surplus as $(a-P)Q$ without the $\tfrac12$.
- Treating the cartel as an equilibrium of the one-shot game because it is Pareto-better for the
  firms.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### The Cournot duopoly

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.4 Three student claims, three missing pieces|C2.4 Three student claims, three missing pieces]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 9|Question 9]]

### n firms and the competitive limit

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]]

### Asymmetric costs

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 6|Question 6]]

### Cournot against monopoly and competition

- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]]
<!-- used-in:end -->
