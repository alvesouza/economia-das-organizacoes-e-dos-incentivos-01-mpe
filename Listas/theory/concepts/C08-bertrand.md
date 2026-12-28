---
tags: [theory, concept]
date: 2026-12-05
---

# Bertrand price competition

Bertrand is the model of firms that compete by **posting prices** and serving whatever demand
arrives. With a homogeneous good, consumers buy only from the cheapest firm, so a firm's payoff
**jumps** at the rival's price; there is no first-order condition to write, and the equilibrium is
found by a case analysis of profitable deviations (undercutting). With differentiated goods demand
is smooth again, and the equilibrium comes from first-order conditions, as in Cournot. Reach for it
when firms choose prices, when a question asks whether two firms are enough for competitive pricing,
when prices live on a grid (cents, whole dollars), or when firms' costs differ.

**Prerequisites:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis and piecewise functions]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|manipulating inequalities]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|maximizing over a finite set or a kinked function]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|product rule]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric systems]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|Nash equilibrium as mutual best responses]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|strategic complements and substitutes]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|the Cournot duopoly]]
**Lecture notes:** [[Notas/L02/L02-04-bertrand|L02 Bertrand]] (case table, cent grid, unequal costs, Gibbons's differentiated demand) · [[Notas/L02/L02-09-existence|L02 existence]] · [[Notas/L01/L01-08-spatial-competition|L01 spatial competition]] (Cabral's linear city) · [[Notas/L06/L06-03-bertrand-market-structure|L06 Bertrand and market structure]]
**Books:** Tadelis §5.2.4 Bertrand Duopoly (p. 88) · Gibbons §1.2.B Bertrand Model of Duopoly (p. 21) · MWG §12.C Static Models of Oligopoly (p. 387) · Cabral §14.2, Hotelling's linear city (pp. 354, 358–360) · Muñoz-Garcia & Toro-Gonzalez Ch. 2 (pp. 37–84) and Ch. 5 (pp. 215–271).

Notation: $p_i\ge0$ firm $i$'s price; $D(p)$ market demand at price $p$, strictly decreasing where
positive, with $D(p)>0$ for $p<a$ and $D(p)=0$ for $p\ge a$ (linear case $D(p)=(a-p)/b$);
$c_i$ firm $i$'s constant marginal cost; $\Pi_i(p)=(p-c_i)D(p)$ the profit firm $i$ would earn
**serving the whole market** at $p$; $p_i^m=\arg\max_p\Pi_i(p)$ its monopoly price ($\frac{a+c_i}{2}$
in the linear case).

## Homogeneous goods and undercutting

### Statement

Two firms with the same marginal cost $c<a$ set prices simultaneously. Consumers buy from the
cheaper firm and split equally at a tie:

$$u_i(p_i,p_j)=\begin{cases}\Pi(p_i)=(p_i-c)D(p_i)&p_i<p_j,\\[2pt]\tfrac12\Pi(p_i)&p_i=p_j,\\[2pt]0&p_i>p_j.\end{cases}$$

**Result (continuous prices).** The unique Nash equilibrium is $p_1=p_2=c$; both firms earn zero.
With $n\ge3$ identical firms, the equilibrium **outcome** is the same (price $c$, zero profits): in
every equilibrium at least two firms post $c$, and the others post any price $\ge c$.

The best response to $p_j$ is: every $p_i>p_j$ if $p_j<c$; every $p_i\ge c$ if $p_j=c$; **empty** if
$c<p_j\le p^m$; and $\{p^m\}$ if $p_j>p^m$.

### Intuition

Whenever the lowest price is above cost, a firm that is tied or undersold can take the whole market by
shaving its price by a hair, at almost the same margin; that nearly doubles (or creates) its profit.
The only place where undercutting stops paying is where there is no margin left to undercut: at cost.
Two firms are enough to reproduce perfect competition (the **Bertrand paradox**), because the assumptions
(homogeneous good, simultaneous prices, unlimited capacity) make demand infinitely elastic at the
rival's price.

### Derivation

The payoff is discontinuous at $p_i=p_j$, so there is no FOC
([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02, kinked functions]]).
Instead, take an arbitrary profile and check whether some firm gains by deviating. Let
$\underline p=\min\{p_1,p_2\}$. Every profile falls in exactly one of five cases
([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04, case analysis]]):

| Case | Profile | Who deviates, and to what | Why it is strictly better |
|---|---|---|---|
| A | $\underline p<c$ | a firm selling at $\underline p$ moves to any price above the rival's | it sold $D(\underline p)>0$ units at a loss ($\underline p<c<a$); after the move it sells nothing and earns 0 |
| B | $p_1=p_2=p>c$ | firm 1 moves to $p-\varepsilon$ | see step 2 below |
| C | $c<p_i<p_j$ | firm $j$ (selling nothing) moves to some $p'\in(c,\min\{p_i,a\})$ | it earned 0; now it earns $\Pi(p')>0$ |
| D | $c=p_i<p_j$ | firm $i$ (earning 0) moves to some $p'\in(c,\min\{p_j,a\})$ | it earned $(c-c)D(c)=0$; now $\Pi(p')>0$ |
| E | $p_1=p_2=c$ | nobody | see step 3 below |

1. **Exhaustiveness.** Either $\underline p<c$ (A), or $\underline p=c$ with a tie (E) or without (D),
   or $\underline p>c$ with a tie (B) or without (C). Five cases, no overlap.
2. **Case B in detail.** If $p\ge a$, both earn 0 (no demand) and a move to $p^m<a$ earns
   $\Pi(p^m)>0$. If $c<p<a$, each earns $\tfrac12\Pi(p)>0$. A move to $p-\varepsilon$ earns
   $\Pi(p-\varepsilon)$. Because $\Pi$ is continuous, $\Pi(p-\varepsilon)\to\Pi(p)$ as
   $\varepsilon\to0$, so for $\varepsilon$ small enough $\Pi(p-\varepsilon)>\tfrac12\Pi(p)$ (a number
   close to $\Pi(p)$ exceeds half of it, since $\Pi(p)>0$).
3. **Case E is an equilibrium.** Both earn 0. A deviation to $p'<c$ sells at a loss; a deviation to
   $p'>c$ sells nothing and earns 0. No deviation earns strictly more than 0, so each $p_i=c$ is a
   best response to $p_j=c$.
4. **The empty best response.** Fix $p_j\in(c,p^m]$. Prices above $p_j$ earn 0, the tie earns
   $\tfrac12\Pi(p_j)$, and prices just below earn $\Pi(p_i)$, which rises toward $\Pi(p_j)$ as
   $p_i\uparrow p_j$ ($\Pi$ is increasing below $p^m$). For any $p_i<p_j$ the price
   $\frac{p_i+p_j}{2}$ earns more, so the supremum $\Pi(p_j)$ is **not attained**: no best response.
5. **$n$ firms.** The same five cases apply to the lowest price and the firms posting it. If only one
   firm posts $c$, it earns 0 and can raise its price toward the second-lowest price for a positive
   profit (case D). If at least two post $c$, a lone deviator either sells at a loss or sells nothing.
6. **A remark on dominance.** $p_i=c$ is weakly dominated by any price in $(c,a)$: that price earns 0
   when undercut and a positive profit otherwise, while $c$ always earns 0. A Nash equilibrium may use
   weakly dominated strategies ([[Listas/theory/concepts/C02-dominance#Weak dominance|C02, weak dominance]]).

### Generic illustration

$D(p)=30-p$, $c=6$, so $\Pi(p)=(p-6)(30-p)$ and $p^m=18$.

- $(12,12)$: each earns $\tfrac12\cdot6\cdot18=54$. Firm 1 at $11.9$ earns $5.9\cdot18.1=106.79>54$.
  Not an equilibrium (case B).
- $(6,12)$: firm 1 earns $0$. At $11$ it earns $5\cdot19=95$. Not an equilibrium (case D).
- $(9,12)$: firm 2 earns 0; at $8$ it earns $2\cdot22=44$. Not an equilibrium (case C).
- $(6,6)$: both earn 0; at $7$ a firm sells nothing; at $5$ it earns $-1\cdot25=-25$. Equilibrium.

### Recognize it when

- Firms **set prices**; consumers "buy from the firm with the lowest price"; "if prices are equal the
  market is split".
- "Show that the unique equilibrium is $p_1=p_2=c$", "Bertrand paradox", "are two firms enough?".

### Common mistakes

- Proposing $p=c+\varepsilon$ as the equilibrium with continuous prices: for any positive margin a
  smaller undercut does better, so there is no such "smallest" price.
- In case D, checking only the high-priced firm (which indeed cannot gain) and forgetting that the
  firm at cost earns 0 and can **raise** its price.
- Concluding from "every $p_1\ge c$ is a best reply to $p_2=c$" that $(p_1,c)$ is an equilibrium for
  every $p_1\ge c$: firm 2's price must also be a best reply to $p_1$.
- Claiming that each firm's equilibrium **strategy** is unique with $n\ge3$ firms; only the outcome is.
- Writing a FOC for a discontinuous payoff.

## Asymmetric costs and discrete prices

### Statement

**(i) Discrete grid, equal costs.** Prices are multiples of $\Delta>0$, and $c$ and $c+\Delta$ lie on
the grid with $c+\Delta<a$. The Nash equilibria are exactly $(c,c)$ and $(c+\Delta,c+\Delta)$.

**(ii) Continuous prices, unequal costs.** If $c_1<c_2<p_1^m$, there is **no** Nash equilibrium in pure
strategies. (If instead $c_2\ge p_1^m$, firm 1 is effectively a monopolist and posts $p_1^m$.)

**(iii) Fixes for (ii).** With a price grid, equilibria exist in which the efficient firm prices one
tick below the inefficient firm and serves the market. With a tie-breaking rule that gives the whole
market to the efficient firm, $p_1=p_2=c_2$ is an equilibrium. In both, the price is pinned near
$c_2$, not $c_1$: the efficient firm earns a margin of about $c_2-c_1$.

### Intuition

On a grid the undercut has a minimum size $\Delta$, so it stops paying one tick earlier: at
$c+\Delta$, undercutting to $c$ gives up the whole margin, while tying keeps half of it. With unequal
costs and continuous prices, the efficient firm wants to price "just below" $c_2$, and there is no
largest price strictly below $c_2$; the equilibrium fails for the same reason as the empty best
response above, not because the concept is wrong.

### Derivation

**(i) Grid with equal costs.** Write a tied price as $p=c+k\Delta$, $k$ an integer.

1. $k\ge2$, $p<a$: tying earns $\tfrac12k\Delta D(p)$; undercutting by one tick earns
   $(k-1)\Delta D(p-\Delta)$. Since $D$ is decreasing, $D(p-\Delta)>D(p)$; and $k-1\ge\tfrac k2$ for
   $k\ge2$ (multiply both sides by 2: $2k-2\ge k\iff k\ge2$). Multiplying the two inequalities
   between positive numbers, $(k-1)D(p-\Delta)>\tfrac k2D(p)$: the undercut is strictly better
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]). Not an
   equilibrium. (If $p\ge a$, a move to a grid price in $(c,a)$ gives a positive profit.)
2. $k=1$: tying earns $\tfrac12\Delta D(c+\Delta)>0$; undercutting to $c$ earns 0; any higher price
   earns 0. Equilibrium.
3. $k=0$: as case E above. Equilibrium. $k<0$: loss, as case A.
4. Untied profiles $p_i<p_j$: if $p_i>c$, firm $j$ earns 0 and tying at $p_i$ earns
   $\tfrac12(p_i-c)D(p_i)>0$; if $p_i=c$, firm $i$ earns 0 and moving to $p_j-\Delta$ (or tying at
   $p_j=c+\Delta$) earns a positive amount; if $p_i<c$, firm $i$ loses money. None is an equilibrium.

**(ii) Continuous prices, $c_1<c_2<p_1^m$: no pure equilibrium.** Suppose $(p_1,p_2)$ were one.

1. **No firm sells below its own cost.** A firm selling a positive quantity at $p_i<c_i$ could move
   above the rival and earn 0.
2. **$p_1<p_2$.** Firm 1 serves the market at $p_1\ge c_1$. If $p_1<p_1^m$ and $p_1<p_2$, raising the
   price slightly (staying below both $p_2$ and $p_1^m$) raises $\Pi_1$, because $\Pi_1$ is increasing
   below $p_1^m$. So $p_1\ge p_1^m$; if $p_1>p_1^m$, lowering to $p_1^m$ helps; so $p_1=p_1^m<p_2$.
   Then firm 2 earns 0 and can post $p'\in(c_2,p_1^m)$, a non-empty interval because $c_2<p_1^m$,
   earning $\Pi_2(p')>0$. Contradiction.
3. **$p_1>p_2$.** Firm 2 serves the market at $p_2\ge c_2>c_1$ (step 1). Firm 1 earns 0 and can post
   $p'\in(c_1,\min\{p_2,a\})$, earning $\Pi_1(p')>0$. Contradiction.
4. **$p_1=p_2=p$.** If $p<c_2$, firm 2 sells half the market at a loss (step 1). If $p\ge c_2$ (and
   $p<a$), firm 1 earns $\tfrac12\Pi_1(p)$ with $\Pi_1(p)>0$, and undercutting to $p-\varepsilon$
   earns close to $\Pi_1(p)$, more than half of it. If $p\ge a$, firm 1 moves to $p_1^m$.
   Contradiction.
5. Cases 2–4 cover every profile, so no pure equilibrium exists. The failure is a discontinuity of
   the payoff, which is why Nash's existence theorem does not apply
   ([[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10, existence]]).

**(iii) Grid with unequal costs: the conditions to check.** On a grid, a candidate in which firm 1
serves the market at $p_1=p_2-\Delta$ is an equilibrium when:

- **Firm 2 cannot gain.** Firm 2 sells nothing and earns 0. Tying at $p_1$ earns
  $\tfrac12(p_1-c_2)D(p_1)$ and undercutting earns $(p_1-\Delta-c_2)D(p_1-\Delta)$; both are $\le0$
  iff $p_1\le c_2$. Note that firm 2's own price may be **below its cost** here: it sells nothing, so
  it loses nothing. Such a price is weakly dominated, but it can be part of a Nash equilibrium.
- **Firm 1 cannot gain.** Firm 1's alternatives are a lower price (worse while it is below $p_1^m$),
  a tie at $p_2$ (half the market at a margin one tick larger), or anything above $p_2$ (zero). The
  binding comparison is the undercut against the tie, the inequality of step (i)1 with $c_1$ in place
  of $c$.

### Generic illustration

$D(p)=20-p$, whole-dollar prices ($\Delta=1$).

- **Equal costs $c=5$.** $(6,6)$: each earns $\tfrac12\cdot1\cdot14=7$; undercutting to 5 earns 0.
  Equilibrium. $(7,7)$: each earns $\tfrac12\cdot2\cdot13=13$; undercutting to 6 earns
  $1\cdot14=14>13$. Not an equilibrium.
- **Unequal costs $c_1=2$, $c_2=5$** ($p_1^m=11$). Try $p_2=4$, $p_1=3$: firm 2 sells nothing at a
  price below its cost; tying at 3 would earn $\tfrac12(3-5)\cdot17<0$, so it stays. Firm 1 earns
  $1\cdot17=17$; tying at 4 earns $\tfrac12\cdot2\cdot16=16<17$; so it stays. Equilibrium. Try
  $p_2=3$, $p_1=2$: firm 1 earns 0, tying at 3 earns $\tfrac12\cdot1\cdot17=8.5$. Not an
  equilibrium. Try $p_2=7$, $p_1=6$: firm 2 can tie at 6 for $\tfrac12\cdot1\cdot14=7>0$. Not an
  equilibrium. Running through the remaining candidates the same way leaves $(3,4)$, $(4,5)$ and
  $(5,6)$.
- **Same costs, continuous prices.** Against $p_2=5$, firm 1 earns $(p_1-2)(20-p_1)\to3\cdot15=45$ as
  $p_1\uparrow5$, but only $\tfrac12\cdot45=22.5$ at $p_1=5$ and 0 above: the supremum 45 is not
  attained, so firm 1 has no best response.

### Recognize it when

- "Prices must be in cents / whole dollars", "increments of $\epsilon$", "how many equilibria?".
- "Firm 1 has a lower marginal cost", "does an equilibrium exist?", "who serves the market?".

### Common mistakes

- Forgetting the $(c+\Delta,c+\Delta)$ equilibrium on a grid, or the equilibria in which the
  high-cost firm posts a price below its own cost while selling nothing.
- Asserting $p_1=p_2=c_2$ is an equilibrium under the equal-split tie rule: firm 1 would undercut.
- Concluding that the efficient firm prices at its **own** cost: it prices near the rival's cost.
- Using the limit of grid equilibria as $\Delta\to0$ as if it were an equilibrium of the continuous
  game.

## Differentiated products

### Statement

Firm $i$'s demand is $q_i=a-bp_i+dp_j$ with $b>d>0$ ($b$ own-price effect, $d$ cross-price effect;
the goods are substitutes because $d>0$), and constant marginal cost $c_i$. Profit
$\pi_i=(p_i-c_i)(a-bp_i+dp_j)$. Then

$$BR_i(p_j)=\frac{a+bc_i+dp_j}{2b},$$

an **upward-sloping** line (slope $\frac{d}{2b}\in(0,\tfrac12)$): prices are **strategic
complements**. With equal costs the unique equilibrium is

$$p^*=\frac{a+bc}{2b-d},\qquad p^*-c=\frac{a-(b-d)c}{2b-d},\qquad q^*=b(p^*-c),\qquad\pi^*=b(p^*-c)^2 .$$

With costs $c_1,c_2$:
$$p_1^*=\frac{2b(a+bc_1)+d(a+bc_2)}{4b^2-d^2},\qquad p_2^*=\frac{2b(a+bc_2)+d(a+bc_1)}{4b^2-d^2}.$$

### Intuition

A firm that raises its price loses only some customers, so demand is no longer infinitely elastic at
the rival's price, and each firm keeps a margin. When the rival raises its price, some of its
customers drift over, which makes a higher own price more attractive: the best replies slope up.
Prices end above cost: differentiation softens price competition.

### Derivation

1. **Differentiate the profit with the product rule**
   ([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]): with $f=p_i-c_i$
   ($f'=1$) and $g=a-bp_i+dp_j$ ($g'=-b$),
   $$\frac{\partial\pi_i}{\partial p_i}=1\cdot(a-bp_i+dp_j)+(p_i-c_i)(-b)=a-2bp_i+dp_j+bc_i .$$
2. **SOC:** $\partial^2\pi_i/\partial p_i^2=-2b<0$; the FOC gives the maximum.
3. **FOC:** $a-2bp_i+dp_j+bc_i=0\Rightarrow2bp_i=a+bc_i+dp_j\Rightarrow p_i=\frac{a+bc_i+dp_j}{2b}$
   (divide by $2b>0$).
4. **Margin identity.** The FOC can be read as $a-bp_i+dp_j=b(p_i-c_i)$, i.e. $q_i=b(p_i-c_i)$, so
   $\pi_i=(p_i-c_i)q_i=b(p_i-c_i)^2$ at any best reply.
5. **Symmetric costs.** The system is $2bp_1-dp_2=a+bc$, $2bp_2-dp_1=a+bc$. Subtract:
   $2b(p_1-p_2)+d(p_1-p_2)=0$, i.e. $(2b+d)(p_1-p_2)=0$, so $p_1=p_2$ because $2b+d>0$. Substitute:
   $(2b-d)p=a+bc$; divide by $2b-d>0$ (true because $b>d$):
   $p^*=\frac{a+bc}{2b-d}$ ([[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03]]).
   Margin: $p^*-c=\frac{a+bc-(2b-d)c}{2b-d}=\frac{a-(b-d)c}{2b-d}$, positive when $a>(b-d)c$.
6. **Asymmetric costs.** From $2bp_1-dp_2=a+bc_1$, get $p_2=\frac{2bp_1-a-bc_1}{d}$; substituting into
   $2bp_2-dp_1=a+bc_2$ and multiplying through by $d$:
   $2b(2bp_1-a-bc_1)-d^2p_1=d(a+bc_2)$, so $(4b^2-d^2)p_1=2b(a+bc_1)+d(a+bc_2)$
   ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]). Firm 1's price
   rises with firm 2's cost: through strategic complementarity, a rival's cost shock raises everyone's
   price.
7. **Hotelling's linear city as a special case.** Firms at the two ends of $[0,1]$, consumers
   uniform, transport cost $t$ per unit distance. The consumer at $x$ is indifferent when
   $p_1+tx=p_2+t(1-x)$; solve: $2tx=p_2-p_1+t$, $x=\tfrac12+\frac{p_2-p_1}{2t}$. Firm 1's demand is
   the mass to the left, $q_1=\tfrac12+\frac{p_2-p_1}{2t}$: a linear demand with $b=d=\frac1{2t}$ and
   intercept $\tfrac12$ (here $b=d$, so total demand is fixed at 1; the formulas above still apply
   because they only need $2b>d$). The FOC $\tfrac12+\frac{p_2-2p_1+c}{2t}=0$ gives
   $p_1=\frac{t+c+p_2}{2}$, and with equal costs $p^*=c+t$: the margin equals the transport cost
   (Cabral §14.2). As $t\to0$ the goods become homogeneous and the price falls to $c$, the Bertrand
   result.

### Generic illustration

$q_i=24-2p_i+p_j$ ($a=24$, $b=2$, $d=1$).

- **Equal costs $c=3$.** $BR_i=\frac{24+6+p_j}{4}=\frac{30+p_j}{4}$. Symmetric:
  $4p=30+p\Rightarrow p^*=10$; formula $\frac{24+6}{4-1}=10$ ✓. $q^*=24-20+10=14=2(10-3)$ ✓,
  $\pi^*=7\cdot14=98$.
- **Unequal costs $c_1=3$, $c_2=5$.** System $4p_1-p_2=30$, $-p_1+4p_2=34$. From the first,
  $p_2=4p_1-30$; substitute: $-p_1+16p_1-120=34\Rightarrow p_1=\frac{154}{15}\approx10.27$, then
  $p_2=\frac{616-450}{15}=\frac{166}{15}\approx11.07$. Firm 1's price rose from 10 to 10.27 although
  its own cost did not change. Quantities $q_1=2\bigl(\frac{154}{15}-3\bigr)=\frac{218}{15}$,
  $q_2=2\bigl(\frac{166}{15}-5\bigr)=\frac{182}{15}$.

### Recognize it when

- "Imperfect substitutes", "differentiated products", demand of each firm depends on **both** prices.
- Consumers located on a line with transport costs and firms choosing prices.
- "Are prices strategic complements or substitutes?", "what happens to firm 1's price when firm 2's
  cost rises?".

### Common mistakes

- Applying the undercutting argument to differentiated demand: demand is continuous in prices, so
  use FOCs.
- Dropping the $(p_i-c_i)\cdot(-b)$ term of the product rule.
- Imposing $p_1=p_2$ when costs differ.
- Reading $d$ as "closeness of substitutes" with everything else fixed: in $a-bp_i+dp_j$ a larger
  $d$ also raises the demand level at equal prices, so comparative statics in $d$ mix two effects.
- Forgetting the conditions ($2b>d$, $a>(b-d)c$) that make the equilibrium price positive and above
  cost.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Homogeneous goods and undercutting

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.3 Prices above cost in a pricing experiment|C2.3 Prices above cost in a pricing experiment]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#15. Gibbons 1.7|15. Gibbons 1.7]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Asymmetric costs and discrete prices

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.3 Prices above cost in a pricing experiment|C2.3 Prices above cost in a pricing experiment]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 5|Question 5]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 12|Question 12]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]]

### Differentiated products

- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 9|Question 9]]
<!-- used-in:end -->
