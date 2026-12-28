---
tags: [theory, concept]
date: 2026-12-05
---

# Spatial competition and the median

Spatial games put players on a line (a street, a beach, an ideology scale, a product
characteristic) and let each "customer" or "voter" go to the nearest player. With prices fixed, the
only thing a player controls is where it stands, and the share it captures is decided by the
**midpoint** between it and its rival. The tool answers questions such as: where do two stores, two
candidates or two product designs locate; why do they cluster; when does the prediction change with
more players, discrete locations or uneven populations. The method is always the same: write each
player's share as a function of the locations, then test deviations case by case.

**Prerequisites:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis and piecewise functions]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|manipulating inequalities]] · [[Listas/theory/math/M07-continuous-distributions#Density and cumulative distribution|density and CDF]] · [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|the uniform distribution]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|integrals]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|best-response correspondences]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|Nash equilibrium as mutual best responses]] · [[Listas/theory/concepts/C03-iesds#The procedure|IESDS]]
**Lecture notes:** [[Notas/L01/L01-08-spatial-competition|L01 spatial competition]] (the line of blocks by IESDS; Cabral's linear city) · [[Notas/L02/L02-06-hotelling-voting|L02 Hotelling and voting]] (101 citizens, best-response intervals, the continuum remark)
**Books:** Tadelis §5.2.5 Political Ideology and Electoral Competition (p. 93) and Exercises 5.15–5.16 (p. 99); Tadelis Exercise 4.10 (p. 78) is a discrete location game · Cabral §14.2, Hotelling's linear city (pp. 354, 358–360) · Gibbons Problem 1.8 (p. 50) · Muñoz-Garcia & Toro-Gonzalez Ch. 2, Ex. 12 Political Competition (p. 64).

Notation: locations $x_i$ on an interval (normalized to $[0,1]$ unless stated); customers or voters
distributed with CDF $F$ (density $f$); $m=\frac{x_1+x_2}{2}$ the midpoint of two locations; the
**median** $x^{med}$ solves $F(x^{med})=\tfrac12$; $s_i$ player $i$'s share.

## The Hotelling location game

### Statement

Two firms choose locations $x_1,x_2\in[0,1]$ simultaneously. A unit mass of consumers is spread with
continuous, strictly increasing CDF $F$; each buys one unit from the nearer firm (prices are fixed and
equal), splitting equally when the firms coincide. Payoff = share:

$$s_1(x_1,x_2)=\begin{cases}F\!\left(\frac{x_1+x_2}{2}\right)&x_1<x_2,\\[3pt]\tfrac12&x_1=x_2,\\[3pt]1-F\!\left(\frac{x_1+x_2}{2}\right)&x_1>x_2,\end{cases}\qquad s_2=1-s_1 .$$

**Result.** The unique Nash equilibrium is $x_1=x_2=x^{med}$: both firms locate at the median
consumer. With the uniform distribution, $F(z)=z$ and $x^{med}=\tfrac12$. Against a rival at
$x_2\ne x^{med}$ firm 1 has **no** best response (it wants to stand "just next to" the rival on the
larger side); against $x_2=x^{med}$ its unique best response is $x^{med}$.

### Intuition

A firm owns everyone on its side of the midpoint. Moving toward the rival moves the midpoint toward the
rival, so it gains customers in the middle without losing any at its back. The only resting point is
one where neither side of the rival holds more than half the market: the median. Welfare is another
matter: clustering maximizes the distance customers travel, but the firms do not care, because the game
is constant-sum between them.

### Derivation

1. **Who buys where** ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]).
   Take $x_1<x_2$ and a consumer at $z$. If $z\le x_1$ she is closer to firm 1; if $z\ge x_2$, to firm
   2. For $x_1<z<x_2$, she prefers firm 1 iff $z-x_1<x_2-z$; add $z+x_1$ to both sides:
   $2z<x_1+x_2$, i.e. $z<m=\frac{x_1+x_2}{2}$. So firm 1 serves $[0,m)$ and firm 2 serves $(m,1]$.
2. **Shares from the CDF** ([[Listas/theory/math/M07-continuous-distributions#Density and cumulative distribution|M07]]).
   The mass on $[0,m)$ is $F(m)$ (a single point carries no mass), so $s_1=F(m)$ and $s_2=1-F(m)$.
   With the uniform distribution the mass of an interval is its length, so $s_1=m$
   ([[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07, uniform]]).
3. **Best response to $x_2>x^{med}$.** Three regions for $x_1$
   ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04, piecewise]]):
   - $x_1<x_2$: $s_1=F\bigl(\frac{x_1+x_2}{2}\bigr)$, strictly increasing in $x_1$, and tending to
     $F(x_2)>\tfrac12$ as $x_1\uparrow x_2$, but never reaching it;
   - $x_1=x_2$: $s_1=\tfrac12<F(x_2)$;
   - $x_1>x_2$: $s_1=1-F\bigl(\frac{x_1+x_2}{2}\bigr)<1-F(x_2)<\tfrac12$.
   The supremum $F(x_2)$ is not attained: for any $x_1<x_2$, the point halfway between $x_1$ and $x_2$
   does better. So the best response is **empty** (the same structure as the Bertrand undercut,
   [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08]]). By symmetry the
   same holds for $x_2<x^{med}$.
4. **Best response to $x_2=x^{med}$.** For $x_1<x^{med}$: $s_1=F\bigl(\frac{x_1+x^{med}}{2}\bigr)<F(x^{med})=\tfrac12$,
   because the midpoint lies strictly left of $x^{med}$ and $F$ is strictly increasing. For
   $x_1>x^{med}$: $s_1=1-F(\text{midpoint})<1-\tfrac12=\tfrac12$. At $x_1=x^{med}$: $\tfrac12$. So
   $BR_1(x^{med})=\{x^{med}\}$.
5. **Every other profile has a profitable deviation.** Take any profile.
   - **Case $x_1\ne x_2$**, say $x_1<x_2$. Firm 1 moves to $x_1'\in(x_1,x_2)$: its share rises from
     $F\bigl(\frac{x_1+x_2}2\bigr)$ to $F\bigl(\frac{x_1'+x_2}2\bigr)$, strictly larger.
   - **Case $x_1=x_2=x<x^{med}$.** Each has $\tfrac12$. Firm 1 moves to $x+\varepsilon$: it now serves
     everything right of $x+\tfrac\varepsilon2$, a share $1-F\bigl(x+\tfrac\varepsilon2\bigr)$. As
     $\varepsilon\to0$ this tends to $1-F(x)>\tfrac12$ (because $F(x)<\tfrac12$), so for small
     $\varepsilon$ it exceeds $\tfrac12$. The case $x>x^{med}$ is the mirror image.
   - **Case $x_1=x_2=x^{med}$.** Step 4: no deviation helps. This is the unique equilibrium.
6. **Each firm can guarantee one half.** Whatever the rival does, copying its location gives
   $\tfrac12$. So in any equilibrium each firm earns at least $\tfrac12$, and since shares sum to 1,
   exactly $\tfrac12$. This is a quick test for candidate equilibria in any two-player location game
   with a constant total.
7. **Welfare.** Total travel distance with both at $x$ is $\int_0^1|z-x|\,dF(z)$. A planner with two
   stores puts each at the median of the consumers it serves, which is never the common point
   $x^{med}$ (one store would then serve no one). The equilibrium therefore over-concentrates the
   firms; the consumers, who bear the cost, are not players.

**With prices as well as locations.** Moving toward the rival has a **direct effect** (more demand at
given prices, which is the force above) and a **strategic effect** (the products become closer
substitutes and the rival cuts its price). When the strategic effect dominates, firms spread out
(Cabral §14.2, p. 360). The price stage is the linear-city demand of
[[Listas/theory/concepts/C08-bertrand#Differentiated products|C08, differentiated products]].

### Generic illustration

Consumers on $[0,1]$ with density $f(z)=2z$ (more customers toward the right end), so
$F(z)=\int_0^z2u\,du=z^2$ ([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]).

- Median: $z^2=\tfrac12\Rightarrow x^{med}=\frac1{\sqrt2}\approx0.707$, to the right of the geometric
  centre $0.5$.
- At $(0.5,0.5)$ each has $\tfrac12$. Firm 1 moves to $0.6$: it serves $z>0.55$, a share
  $1-0.55^2=1-0.3025=0.6975>\tfrac12$. Profitable: the centre of the interval is not an equilibrium.
- At $(0.5,0.9)$ firm 1 has $F(0.7)=0.49$. Moving to $0.8$ gives $F(0.85)=0.7225$: closer to the
  rival is better.
- At $(0.707,0.707)$: firm 1 at $0.6$ gets $F(0.6535)\approx0.427<\tfrac12$; at $0.8$ it gets
  $1-F(0.7535)\approx1-0.568=0.432<\tfrac12$. No gain: equilibrium.

### Recognize it when

- "Two stores / vendors / stations choose where to locate", "consumers go to the nearest", "prices
  are fixed / identical".
- "Product design on a characteristic line", "minimum differentiation", "why do competitors
  cluster?".
- A question compares the equilibrium with the locations that minimize total travel.

### Common mistakes

- Taking the geometric centre instead of the **median of the distribution**.
- Writing the best response to $x_2\ne x^{med}$ as "$x_2-\varepsilon$": there is no best such point
  with a continuum of locations.
- Forgetting the tie case $x_1=x_2$ when writing the share function.
- Claiming clustering is efficient because the firms' total payoff is the same in every profile:
  efficiency for the firms is not efficiency for the consumers.
- Assuming that a result obtained by IESDS on a discrete line carries over to the continuum (or the
  reverse) without redoing the dominance check
  ([[Listas/theory/concepts/C03-iesds#IESDS in continuous games|C03]]).

## Median voter logic

### Statement

Voters have ideal points $v$ distributed with CDF $F$ on a line and **single-peaked** preferences: a
voter prefers the platform closer to $v$ (e.g. $U_v(a)=-|a-v|$ or $-(a-v)^2$). Two office-motivated
candidates choose platforms $a_1,a_2$ simultaneously; each voter votes for the closer platform; the
candidate with more votes wins (payoff 1), a tie gives $\tfrac12$, losing 0.

**Results.**
1. For $a_j\ne x^{med}$, the best response of candidate $i$ is the open interval of platforms strictly
   between $a_j$ and its **reflection about the median**, $2x^{med}-a_j$.
2. The unique Nash equilibrium is $a_1=a_2=x^{med}$.
3. (Median voter theorem.) The median platform beats or ties every other platform in a pairwise
   majority vote.

### Intuition

Only the midpoint between the two platforms matters: the candidate who has the median voter on his
side of the midpoint wins. A rival away from the median can be beaten by anyone standing closer to the
median than he is on the same side, or not too far on the other side. The race pulls both to the point
that no one can outflank, the median, which in general is not the mean.

### Derivation

1. **Single-peaked voters split at the midpoint.** With quadratic loss, voter $v$ prefers $a_i$ to
   $a_j$ ($a_i<a_j$) iff $-(a_i-v)^2>-(a_j-v)^2$. Multiply by $-1$ (the inequality flips):
   $(a_i-v)^2<(a_j-v)^2$. Expand: $a_i^2-2a_iv<a_j^2-2a_jv$. Rearrange:
   $2v(a_j-a_i)<a_j^2-a_i^2=(a_j-a_i)(a_j+a_i)$. Divide by $2(a_j-a_i)>0$ (direction kept):
   $v<\frac{a_i+a_j}{2}$. Same cut as with absolute distance
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]).
2. **Win condition.** With $a_i<a_j$, candidate $i$'s vote share is $F\bigl(\frac{a_i+a_j}2\bigr)$. He
   wins iff $F\bigl(\frac{a_i+a_j}2\bigr)>\tfrac12$ iff $\frac{a_i+a_j}{2}>x^{med}$ ($F$ strictly
   increasing) iff $a_i>2x^{med}-a_j$ (multiply by 2, subtract $a_j$). Ties occur at
   $a_i=2x^{med}-a_j$ and at $a_i=a_j$.
3. **Best response to $a_j>x^{med}$.** Then $2x^{med}-a_j<x^{med}<a_j$. Platforms in
   $(2x^{med}-a_j,a_j)$ win (step 2 for $a_i<a_j$); $a_i=a_j$ or $a_i=2x^{med}-a_j$ tie; anything
   outside loses. So $BR_i(a_j)=(2x^{med}-a_j,\,a_j)$, an interval centred on the median that does
   **not** contain $a_j$.
4. **Best response to $a_j=x^{med}$.** Any other platform puts the midpoint on the far side of the
   median from it, so it loses; $x^{med}$ ties. $BR_i(x^{med})=\{x^{med}\}$.
5. **Uniqueness.** Every point of $BR_i(a_j)$ for $a_j\ne x^{med}$ satisfies
   $|a_i-x^{med}|<|a_j-x^{med}|$ (step 3). Suppose $(a_1,a_2)$ is an equilibrium with not both at the
   median. *Case 1: exactly one at the median*, say $a_1=x^{med}\ne a_2$. By step 4 the only best
   response to $x^{med}$ is $x^{med}$, so $a_2$ is not a best response. *Case 2: neither at the
   median.* $a_1\in BR_1(a_2)$ gives $|a_1-x^{med}|<|a_2-x^{med}|$, and $a_2\in BR_2(a_1)$ gives
   $|a_2-x^{med}|<|a_1-x^{med}|$; both cannot hold. Hence both platforms are at the median.
6. **Median voter theorem.** Compare $x^{med}$ with any $a>x^{med}$: every voter with
   $v\le x^{med}$ is closer to $x^{med}$, and they are at least half the electorate. Same for
   $a<x^{med}$.
7. **Discrete electorates.** With finitely many voters, $x^{med}$ is any point with at least half the
   voters on each side (weakly). With an odd number of voters the median is unique; with an even
   number there can be a median interval, and the equilibrium set grows accordingly.

### Generic illustration

Nine voters with ideal points $1,2,2,3,7,8,9,10,10$ on a 0–10 scale. The mean is $\frac{52}{9}\approx5.78$;
the median (fifth voter) is $7$.

- Candidate at the mean, $5.78$, against one at $7$: midpoint $6.39$. Voters below it,
  $\{1,2,2,3\}$: 4 votes; above it: 5 votes. **The mean platform loses.**
- Against $a_j=9$, the reflection is $2\cdot7-9=5$: any platform in $(5,9)$ wins. Check $a_i=6$:
  midpoint $7.5$, voters below $\{1,2,2,3,7\}$: 5 of 9. Check $a_i=4$: midpoint $6.5$, voters below:
  4 of 9, loses.
- Both at $7$: each gets 4.5 expected votes and ties; any move loses. Unique equilibrium.

### Recognize it when

- "Candidates / parties choose platforms", "voters vote for the closest", "single-peaked",
  "office-motivated", "maximize the probability of winning".
- A committee or electorate choosing a one-dimensional policy by majority.

### Common mistakes

- Using the **mean** ideal point.
- Treating a win/lose payoff as a vote-share payoff: the best responses differ (an interval here, an
  empty set with shares), even though the equilibrium is the same.
- Writing the best-response interval as $(-a_j,a_j)$ when the median is not at 0: the reflection is
  about the median, $2x^{med}-a_j$.
- Extending the result to several policy dimensions or to policy-motivated candidates, where it can
  fail.

## Discrete locations and more players

### Statement

**(a) Discrete locations, two players.** Locations $1,\dots,L$ on a line with populations
$w_1,\dots,w_L$ (total $T$). A location $\ell$ is a **weighted median** if
$W(\le\ell)\ge\tfrac T2$ and $W(\ge\ell)\ge\tfrac T2$, where $W(\le\ell)=\sum_{k\le\ell}w_k$. Both
players at the same weighted median is a Nash equilibrium; in any equilibrium each player gets exactly
$\tfrac T2$. When the median is unique and no pair of distinct locations splits the population
exactly in half, it is the unique equilibrium.

**(b) Three players on a continuum** (uniform, share payoffs): **no** pure-strategy Nash equilibrium.

**(c) Four players on a continuum** (uniform): two at $\tfrac14$ and two at $\tfrac34$ is an
equilibrium; the clustering at a single point disappears.

### Intuition

On a grid, a step toward the centre is a discrete jump, so the logic of the continuum applies with
"half a block" of customers changing hands at each step; the population weights move the centre to the
weighted median, not to the middle block or the largest town. With three players the middle one is
squeezed: the two outside players always want to close in on it, and once they do, the middle one wants
to jump out. Nothing is stable.

### Derivation

**(a) Discrete line.**

1. **Shares.** For locations $k<\ell$, player A at $k$ serves every location strictly closer to $k$
   than to $\ell$, plus half of a location exactly halfway (if $k+\ell$ is even). Locations below $k$
   all go to A; locations above $\ell$ all go to B.
2. **Guarantee $\tfrac T2$.** Copying the rival gives $\tfrac T2$, so every equilibrium gives each
   exactly $\tfrac T2$ ([[Listas/theory/concepts/C09-hotelling#The Hotelling location game]], step 6).
3. **Both at a median $\ell$ is an equilibrium.** If A deviates to $k>\ell$, every location A wins
   (fully or by half) lies strictly above $\ell$, so A's share is at most $W(>\ell)=T-W(\le\ell)\le\tfrac T2$.
   If A deviates to $k<\ell$, A's share is at most $W(<\ell)=T-W(\ge\ell)\le\tfrac T2$. No gain.
4. **Both at a non-median $\ell$ is not.** If $W(\le\ell)<\tfrac T2$, then $W(\ge\ell+1)=T-W(\le\ell)>\tfrac T2$;
   moving to $\ell+1$ captures every location from $\ell+1$ up, strictly more than $\tfrac T2$.
   Symmetric on the other side.
5. **Distinct locations.** A profile $k<\ell$ can be an equilibrium only if each player already earns
   exactly $\tfrac T2$ (step 2), which requires the midpoint to cut the population exactly in half,
   and no move to raise either share. Check such profiles directly.

**(b) Three players, uniform on $[0,1]$.** Order the locations $x_{(1)}\le x_{(2)}\le x_{(3)}$. Three
exhaustive cases ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]):

1. **All three at one point $x$.** Each gets $\tfrac13$. If $x\le\tfrac12$, a player moving to
   $x+\varepsilon$ gets everything right of $x+\tfrac\varepsilon2$, about $1-x\ge\tfrac12>\tfrac13$.
   If $x>\tfrac12$, move left. Profitable.
2. **Exactly two at one point $y$, the third at $z\ne y$**, say $z<y$. The lone player earns
   everything left of $\frac{z+y}{2}$: $\frac{z+y}2$. Moving to $y-\varepsilon$ ($\varepsilon<y-z$)
   it earns $y-\varepsilon$ plus half the gap, $y-\tfrac\varepsilon2$, and
   $y-\tfrac\varepsilon2>\frac{z+y}{2}\iff\varepsilon<y-z$. Profitable. ($z>y$ is the mirror case.)
3. **Three distinct points.** The leftmost player earns $\frac{x_{(1)}+x_{(2)}}{2}$. Moving to
   $x_{(2)}-\varepsilon$ earns $x_{(2)}-\tfrac\varepsilon2>\frac{x_{(1)}+x_{(2)}}2$ for
   $\varepsilon<x_{(2)}-x_{(1)}$. Profitable.

Every profile has a profitable deviation: no pure equilibrium. Existence is restored in mixed
strategies (not derived here; [[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10, existence]]).

**(c) Four players.** At $(\tfrac14,\tfrac14,\tfrac34,\tfrac34)$ the midpoint between the pairs is
$\tfrac12$; each pair shares $\tfrac12$, so each player gets $\tfrac14$. Check a player at $\tfrac14$:
- to $x\in(\tfrac14,\tfrac34)$: it gets half the gap on each side,
  $\frac{x-1/4}{2}+\frac{3/4-x}{2}=\tfrac14$, no gain;
- to $x<\tfrac14$: it gets $x+\frac{1/4-x}{2}=\frac{x+1/4}{2}<\tfrac14$;
- to $x>\tfrac34$: it gets $\frac{x-3/4}{2}+(1-x)=\tfrac58-\tfrac x2<\tfrac14$;
- to $x=\tfrac34$: three players share $[\tfrac12,1]$, $\tfrac16<\tfrac14$.
No deviation gains; by symmetry the same holds at $\tfrac34$.

### Generic illustration

Four towns on a road, populations $w=(3,1,1,4)$, $T=9$, $\tfrac T2=4.5$.

- Cumulative from the left: $3,4,5,9$; from the right: $9,6,5,4$. Town 3 has $W(\le3)=5\ge4.5$ and
  $W(\ge3)=5\ge4.5$: the weighted median. Town 2 fails ($W(\le2)=4$), town 4 fails ($W(\ge4)=4$).
  Note the median is neither the largest town (4) nor the mean location $\frac{3+2+3+16}{9}\approx2.67$.
- At $(3,3)$ each has $4.5$. Deviation to 4: only town 4, $4<4.5$. To 2: towns 1–2, $4<4.5$. To 1:
  town 1 plus half of town 2, $3.5$. Equilibrium.
- At $(2,2)$: deviation to 3 takes towns 3–4, $5>4.5$. At $(4,4)$: deviation to 3 takes towns 1–3,
  $5>4.5$. At $(2,3)$: the player at 2 has 4 and moving to 3 gives $4.5$. None is an equilibrium.

### Recognize it when

- Locations are numbered blocks, towers, towns or exits; populations differ across locations.
- "Three (or more) vendors / candidates", "does a pure equilibrium exist?".
- A table of payoffs for location pairs is asked for: build it from the midpoint rule of step 1.

### Common mistakes

- Using the middle location or the most populated location instead of the weighted median.
- Forgetting the half share of a location exactly halfway between two players.
- Extending the two-player clustering result to three players.
- Testing only deviations to adjacent locations when a jump to the far side of the rival may pay
  more.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### The Hotelling location game

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]

### Median voter logic

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]

### Discrete locations and more players

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.3 Do pharmacy choices reject IESDS?|C1.3 Do pharmacy choices reject IESDS?]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]]
<!-- used-in:end -->
