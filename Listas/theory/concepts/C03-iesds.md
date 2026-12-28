---
tags: [theory, concept]
date: 2026-12-05
---

# Iterated elimination of strictly dominated strategies

Rationality removes a player's strictly dominated strategies; common knowledge of rationality lets
every player also remove the **others'** dominated strategies, look at the smaller game that is
left, and remove what has **become** dominated there, round after round. The procedure (IESDS)
predicts something in many games that have no dominant strategy, including games with a continuum
of strategies, where the surviving set shrinks to a point. Reach for it when a question asks
"which strategies survive iterated elimination?", "what does common knowledge of rationality
predict?", or "is the game dominance solvable?", and when dominance alone (C02) leaves several
strategies standing.

**Prerequisites:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C01-normal-form-games#Common knowledge and rationality|C01 · common knowledge]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · linear functions of a probability]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · optimizing with others fixed]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · geometric sequences]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|M08 · recursions and fixed points]].
**Lecture notes:** [[Notas/L01/L01-06-iesds|L01 · IESDS]] · [[Notas/L01/L01-07-cournot-iesds|L01 · Cournot by IESDS]] · [[Notas/L01/L01-08-spatial-competition|L01 · spatial competition]] · [[Notas/L02/L02-08-iesds-rationalizability-revisited|L02 · IESDS and rationalizability revisited]].
**Books:** Tadelis §4.2 Iterated Elimination of Strictly Dominated Pure Strategies (p. 63; the 3×3 game (4.1) p. 64, algorithm and Def. 4.4 p. 65, §4.2.2 Cournot p. 65 and Figure 4.1 p. 67, §4.2.3 evaluation and Prop. 4.2 pp. 67–68), §6.3 IESDS and Rationalizability Revisited (p. 114); Gibbons §1.1.B (p. 4; Figures 1.1.1–1.1.4 pp. 5–7), §1.3.A (pp. 31–33); MWG §8.B (p. 236; order of deletion pp. 239–240, Figure 8.B.3); Muñoz-Garcia & Toro-Gonzalez Ch. 1 (IDSDS Ex. 6–13 pp. 11–26, continuous strategies Ex. 14–15 pp. 28–29, IDSDS vs. IDWDS Ex. 16–17 pp. 31–33).

## The procedure

### Statement

Let $S_i^0=S_i$ for every player. For each round $k\ge1$ and each player $i$ (slides, Lecture 1):

$$S_i^k=\Bigl\{s_i\in S_i^{k-1}:\ \text{there is no } s_i'\in S_i^{k-1}\ \text{with}\ u_i(s_i',s_{-i})>u_i(s_i,s_{-i})\ \ \forall s_{-i}\in S_{-i}^{k-1}\Bigr\},\qquad S_i^\infty=\bigcap_{k\ge1}S_i^k ,$$

where $S_{-i}^{k-1}=\prod_{j\ne i}S_j^{k-1}$ is the set of the others' **surviving** profiles. In
words: in each round, remove for every player at once every strategy that is strictly dominated by
another surviving strategy **against the opponents' surviving strategies only**; stop when nothing
more can be removed (Tadelis's algorithm, p. 65).

- **Definition 4.4** (Tadelis p. 65): any profile in $S^\infty=S_1^\infty\times\dots\times S_n^\infty$
  is an **iterated-elimination equilibrium**. If $S^\infty$ is a single profile the game is
  **dominance solvable**.
- **Proposition 4.2** (p. 68): if $s^*$ is a strict dominant-strategy equilibrium, then $s^*$ is the
  unique profile that survives IESDS.
- **Evaluation** (Tadelis §4.2.3): in finite games IESDS always exists (the procedure ends with
  nonempty sets); it often fails uniqueness; it is invariant to small payoff changes (every
  removal rests on strict inequalities); its outcome need not be Pareto optimal.

### Intuition

Each round adds one layer of "I know that you know": round 1 uses rationality; round 2 uses the
knowledge that the others are rational (so their round-1 strategies are gone); round 3 uses the
knowledge that they know I am rational; and so on
([[Listas/theory/concepts/C01-normal-form-games#Common knowledge and rationality|C01]]).
Removing a rival's strategy can only make my comparisons easier, because I need to beat fewer
columns; that is why a strategy that was safe in round 1 can fall in round 2.

### Derivation

**Why the restriction to survivors matters.** A strategy $s_i$ survives round 1 if, for every
alternative $s_i'$, there is **some** $s_{-i}\in S_{-i}^0$ where $s_i$ does at least as well. If all
such protecting profiles are removed in round 1, then in round 2 the comparison runs over a smaller
set and $s_i$ can fall: dominance is a "for all" statement, and a "for all" over a smaller set is
easier to satisfy.

**Proposition 4.2, step by step.**

1. $s_i^*$ strictly dominant: for every $s_i\ne s_i^*$,
   $u_i(s_i^*,s_{-i})>u_i(s_i,s_{-i})$ for all $s_{-i}\in S_{-i}=S_{-i}^0$.
2. So in round 1 every $s_i\ne s_i^*$ is removed (dominated by $s_i^*$, which is available).
3. $s_i^*$ itself is not removed: a dominator $s_i'$ would need
   $u_i(s_i',\cdot)>u_i(s_i^*,\cdot)$ everywhere, but step 1 with $s_i=s_i'$ says the opposite.
4. Hence $S_i^1=\{s_i^*\}$ for every $i$; a singleton has nothing left to remove;
   $S^\infty=\{s^*\}$. $\blacksquare$

**Existence in finite games (why the sets never empty).** In any round, take a surviving
$s_{-i}$ and a strategy $\hat s_i$ that maximizes $u_i(\cdot,s_{-i})$ over $S_i^{k-1}$ (a finite set
has a maximum; [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite max]]).
No $s_i'$ can satisfy $u_i(s_i',s_{-i})>u_i(\hat s_i,s_{-i})$ at that $s_{-i}$, so $\hat s_i$ is not
strictly dominated and survives. Each round removes at least one strategy or stops, so a finite
game stops after at most $\sum_i(|S_i|-1)$ rounds.

**Knowledge used.** The prediction after $K$ rounds uses rationality plus $K-1$ levels of mutual
knowledge of rationality.

### Generic illustration

| 1 \ 2 | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 4, 1 | 1, 2 | 1, 0 |
| $M$ | 1, 0 | 3, 3 | 0, 2 |
| $B$ | 3, 4 | 0, 1 | 5, 0 |

**Round 1** (needs: 2 is rational). *Player 1:* no row dominates another in the full game:
$T$ vs $M$ fails at $C$ ($1<3$); $T$ vs $B$ fails at $R$ ($1<5$); $B$ vs $M$ fails at $C$
($0<3$); $M$ vs $T$ and $B$ vs $T$ fail at $L$ ($1<4$, $3<4$); $M$ vs $B$ fails at $L$ ($1<3$).
*Player 2* (compare columns, row by row): $C$ vs $R$: $2>0$, $3>2$, $1>0$, so **$R$ is strictly
dominated by $C$**. $C$ vs $L$ fails at $B$ ($1<4$); $L$ vs $C$ fails at $T$ ($1<2$); $L$ vs $R$
fails at $M$ ($0<2$). Remove $R$: $S_1^1=\{T,M,B\}$, $S_2^1=\{L,C\}$.

**Round 2** (needs: 1 knows 2 is rational). *Player 1* against $\{L,C\}$ only: $T$ vs $B$:
$4>3$, $1>0$, so **$B$ is dominated by $T$**. (It survived round 1 only because of its 5 at $R$.)
$T$ vs $M$ still fails at $C$. *Player 2* (rows $T,M,B$ all still present): $C$ vs $L$ still fails
at $B$. Remove $B$: $S_1^2=\{T,M\}$, $S_2^2=\{L,C\}$.

**Round 3** (needs: 2 knows 1 knows 2 is rational). *Player 2* against $\{T,M\}$: $C$ vs $L$:
$2>1$, $3>0$, so **$L$ is dominated by $C$** (it was protected only by row $B$). *Player 1*: $T$
vs $M$ still fails. Remove $L$: $S_2^3=\{C\}$.

**Round 4** (one more level). *Player 1* against $C$ only: $u_1(M,C)=3>1=u_1(T,C)$. Remove $T$.

**Round 5:** nothing left to remove. $S^\infty=\{(M,C)\}$, payoffs $(3,3)$: the game is dominance
solvable. Note that $(B,L)$ gives $(3,4)$, which **Pareto dominates** $(3,3)$: IESDS predicts
behaviour, not efficiency.

### Recognize it when

- "Which strategies survive iterated elimination of strictly dominated strategies?", "is the game
  dominance solvable?", "what does common knowledge of rationality predict?".
- A strategy that looks good only against a strategy of the opponent that the opponent would
  never play.
- A question asks how many levels of knowledge a prediction requires.

### Common mistakes

- Using a dominator that was already removed, or checking dominance against rival strategies
  that were already removed (both directions of the restriction matter).
- Removing a strategy because it is dominated "in most columns".
- Stopping after one pass: a removal for one player can create new dominance for the other.
- Removing **weakly** dominated strategies in IESDS (that is a different procedure; next section).
- Reporting payoffs instead of the surviving profile(s).

## Order independence and weak elimination

### Statement

- **Strict elimination: order does not matter.** If at some point several strategies (of one or
  several players) are strictly dominated, they can be removed all at once or one at a time, in
  any order, without changing the set that survives in the end (MWG pp. 239–240, for finite games).
- **Weak elimination: order matters.** Iterated elimination of **weakly** dominated strategies can
  end at different profiles depending on the order of removal (MWG Figure 8.B.3, p. 238), and it can
  remove Nash equilibria.

### Intuition

A strictly dominated strategy stays dominated when the rivals' set shrinks (fewer comparisons to
win), and its dominator, or something that beats the dominator, is still around; so removing other
strategies first never rescues it. A weakly dominated strategy depends on ties, and which ties
remain depends on which rival strategies have been removed: removing one rival strategy can turn
a tie into a strict loss for one player and a strict gain for another.

### Derivation

**Two facts behind order independence.**

1. *Monotonicity.* If $s_i'$ strictly dominates $s_i$ against a set of rival profiles $T_{-i}$, it
   strictly dominates $s_i$ against every subset $T'_{-i}\subseteq T_{-i}$: each inequality required
   over $T'_{-i}$ is one of those already holding over $T_{-i}$.
2. *Transitivity.* If $a$ strictly dominates $b$ and $b$ strictly dominates $c$ (against the same
   rival set), then for every $s_{-i}$, $u_i(a,s_{-i})>u_i(b,s_{-i})>u_i(c,s_{-i})$, so $a$ strictly
   dominates $c$. In a finite set, following "is dominated by" from any dominated strategy cannot
   cycle (strict inequalities cannot return to their start), so it ends at a strategy that is not
   dominated and that, by transitivity, dominates the starting one.

Assembling these two facts into a proof of order independence is MWG Exercise 8.B.4, a list item,
so the proof is not written out here.

**Why weak elimination breaks.** Monotonicity fails for weak dominance: "$\ge$ everywhere and $>$
somewhere" over $T_{-i}$ does **not** imply the same over a subset, because the subset may keep only
the profiles where the two strategies tie. Then the "$>$ somewhere" clause fails and the weak
dominance disappears, or a different tie is broken in the other player's comparison.

### Generic illustration

| 1 \ 2 | $L$ | $R$ |
|---|---|---|
| $U$ | 3, 2 | 2, 0 |
| $M$ | 4, 0 | 1, 2 |
| $D$ | 4, 5 | 2, 5 |

*Strict dominance:* none. $D$ vs $U$: $4>3$ but $2=2$; $D$ vs $M$: $4=4$ but $2>1$. Player 2: $L$
vs $R$ is $2>0$ at $U$ but $0<2$ at $M$. So IESDS removes nothing.

*Weak dominance:* $D$ weakly dominates both $U$ and $M$. Two orders:

| Order | Step 1 | Step 2 (player 2, remaining rows) | Step 3 | End |
|---|---|---|---|---|
| remove $U$ first | rows $\{M,D\}$ | $R$ vs $L$: $2>0$ at $M$, $5=5$ at $D$: remove $L$ | at $R$: $D$ ($2$) beats $M$ ($1$): remove $M$ | $(D,R)$, payoffs $(2,5)$ |
| remove $M$ first | rows $\{U,D\}$ | $L$ vs $R$: $2>0$ at $U$, $5=5$ at $D$: remove $R$ | at $L$: $D$ ($4$) beats $U$ ($3$): remove $U$ | $(D,L)$, payoffs $(4,5)$ |

A third order (remove $U$ and $M$ together) leaves $\{D\}\times\{L,R\}$, where player 2 ties
($5=5$) and nothing more can be removed. Three orders, three answers, and player 1's final payoff
is 2 or 4 depending only on the order.

### Recognize it when

- "Does the order of elimination matter?", "eliminate weakly dominated strategies", "IDWDS".
- A matrix with several ties in the same row or column.
- A question compares the result of strict and weak elimination.

### Common mistakes

- Assuming that because strict elimination is order-free, weak elimination is too.
- Removing a strictly dominated strategy and its dominator in the same breath, then claiming the
  order does not matter in that case (the dominator must survive or be replaced by a surviving one).
- Treating the outcome of one weak-elimination order as "the" prediction of the game.

## IESDS in continuous games

### Statement

With a continuum of strategies (quantities, efforts, prices), the surviving set of each round is
often an **interval** $[L^k,U^k]$. When each player's best response to a single rival choice $y$ is
a decreasing line $BR(y)=\max\{0,\,A-ry\}$ with $0<r<1$ (strategic substitutes,
[[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06]]), and the
payoff is a concave quadratic in own choice:

1. In each round, strategies **above** the largest surviving best response, and **below** the
   smallest one, are strictly dominated; the survivors are exactly the best responses to surviving
   rival choices.
2. The endpoints follow $U^k=BR(L^{k-1})$ and $L^k=BR(U^{k-1})$.
3. The distance of the updated endpoint from the fixed point $x^*=BR(x^*)$ is multiplied by $-r$ each
   round: the interval alternates sides and shrinks geometrically to $\{x^*\}$.

If $BR$ is increasing (strategic complements) on a bounded set $[0,\bar x]$, both endpoints move
monotonically: $L^k=BR(L^{k-1})$ climbs, $U^k=BR(U^{k-1})$ falls, and both converge to the fixed
point when the slope is below 1.

### Intuition

Round 1 removes what is never a best reply to anything; the remaining choices are a band. Knowing
the rival is in that band, I know my best replies lie in a narrower band (the image of the rival's
band through my best-response line), and so on. A best-response line flatter than 45° maps every
interval into a shorter one, so the bands nest and close in on the point where the two
best-response lines cross.

### Derivation

Take the payoff, with $x$ own choice, $y$ the rival's, constants $\alpha>0$, $\gamma>0$, $\beta$:

$$u(x,y)=(\alpha-\beta y)\,x-\tfrac{\gamma}{2}\,x^2,\qquad x\ge0 .$$

**Step 1. The best response.** Hold $y$ fixed and treat $u$ as a function of $x$ alone
([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]]).

- Differentiate term by term: $(\alpha-\beta y)x$ is a constant times $x$, derivative
  $\alpha-\beta y$; $\tfrac\gamma2x^2$ has derivative $\tfrac\gamma2\cdot2x=\gamma x$ (power rule,
  [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]). So
  $\partial u/\partial x=\alpha-\beta y-\gamma x$.
- FOC: $\alpha-\beta y-\gamma x=0$; add $\gamma x$: $\gamma x=\alpha-\beta y$; divide by $\gamma>0$:
  $x=b(y)\equiv\dfrac{\alpha-\beta y}{\gamma}$.
- SOC: $\partial^2u/\partial x^2=-\gamma<0$: strictly concave, so $b(y)$ is the unique unconstrained
  maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).
- Corner: if $b(y)<0$, the payoff is decreasing on $x\ge0$ and the best choice is $x=0$
  ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).
  So $BR(y)=\max\{0,b(y)\}$.

**Step 2. Payoff differences measure distance to the best response.** Expand the square
$\tfrac\gamma2\,b^2-\tfrac\gamma2\,(x-b)^2$ with $b=b(y)$:

$$\tfrac\gamma2b^2-\tfrac\gamma2\bigl(x^2-2xb+b^2\bigr)=\gamma xb-\tfrac\gamma2x^2=(\alpha-\beta y)x-\tfrac\gamma2x^2=u(x,y),$$

using $\gamma b=\alpha-\beta y$. So $u(x,y)=\tfrac\gamma2b(y)^2-\tfrac\gamma2\bigl(x-b(y)\bigr)^2$, and for any
two choices $x,z$:

$$u(x,y)-u(z,y)=\tfrac\gamma2\Bigl[\bigl(z-b(y)\bigr)^2-\bigl(x-b(y)\bigr)^2\Bigr].$$

**$x$ beats $z$ against $y$ exactly when $x$ is closer to $b(y)$ than $z$ is.**

**Step 3. The dominance lemma.** Suppose every surviving rival choice $y$ has $b(y)\le h$, where
$h\ge0$. Take any $z>h$. For each surviving $y$: $b(y)\le h<z$, so $|h-b(y)|=h-b(y)<z-b(y)=|z-b(y)|$;
by Step 2, $u(h,y)>u(z,y)$. This holds for **every** surviving $y$, so $z$ is strictly dominated by
$h$. Symmetrically, if every surviving $y$ has $b(y)\ge\ell\ge0$, every $z<\ell$ is strictly
dominated by $\ell$. Choices inside the band of best responses are **not** dominated: each is the
best response to some surviving $y$ (a continuous $b$ on an interval takes every value in between: [[Listas/theory/math/M08-algebra-tools#Continuity and the intermediate value theorem|M08 · IVT]]), and a best response to some belief is never strictly dominated
([[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04 · Prop. 4.3]]).

**Step 4. The recursion (substitutes, $\beta>0$).** $b$ is decreasing, so over surviving rivals
$y\in[L,U]$ the best responses fill $[BR(U),BR(L)]$. Hence

$$U^k=BR(L^{k-1}),\qquad L^k=BR(U^{k-1}),\qquad\text{starting from }S^0=[0,\infty).$$

In round 1 the rival can be anywhere in $[0,\infty)$: the largest best response is $BR(0)=\alpha/\gamma$
and the smallest is $0$ (a large enough $y$ makes $b(y)<0$). So $S^1=[0,\alpha/\gamma]$.

**Step 5. The fixed point.** Solve $x=b(x)$: $x=\dfrac{\alpha-\beta x}{\gamma}$; multiply by $\gamma$:
$\gamma x=\alpha-\beta x$; add $\beta x$: $(\gamma+\beta)x=\alpha$; divide by $\gamma+\beta>0$:

$$x^*=\frac{\alpha}{\gamma+\beta}$$

([[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]]).

**Step 6. The distance shrinks geometrically.** For any $y$ in the interior region,

$$b(y)-x^*=b(y)-b(x^*)=\frac{\alpha-\beta y}{\gamma}-\frac{\alpha-\beta x^*}{\gamma}=-\frac\beta\gamma\,(y-x^*).$$

Each application of the best response multiplies the distance to $x^*$ by $-\beta/\gamma$: it
**shrinks** it by the factor $r=\beta/\gamma$ and **flips** its side. The endpoint updated in round
$k$ is the best response to the endpoint updated in round $k-1$ ($U^1=BR(L^0)$, $L^2=BR(U^1)$,
$U^3=BR(L^2)$, …), so with $e_0=L^0=0$ and $e_k=BR(e_{k-1})$:

$$e_k-x^*=\Bigl(-\frac\beta\gamma\Bigr)(e_{k-1}-x^*)=\dots=\Bigl(-\frac\beta\gamma\Bigr)^{k}(e_0-x^*)=-x^*\Bigl(-\frac\beta\gamma\Bigr)^{k}$$

(apply the one-step relation $k$ times; [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|M08 · linear recursions]]), which gives the closed form
$e_k=x^*\bigl[1-(-\beta/\gamma)^k\bigr]$. Check $k=1$:
$x^*\bigl(1+\frac\beta\gamma\bigr)=\frac{\alpha}{\gamma+\beta}\cdot\frac{\gamma+\beta}{\gamma}=\frac\alpha\gamma=BR(0)$ ✓. Since $r^k\to0$ when $|r|<1$
([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|M05 · geometric terms vanish]]),
$e_k\to x^*$ whenever $\beta<\gamma$. If $\beta\ge\gamma$ the factor does not shrink the distance and
the bands stop closing in.

**Step 7. The limit without the sequence.** If the procedure settled at an interval
$[\ell^*,h^*]$, then $h^*=b(\ell^*)$ and $\ell^*=b(h^*)$. Subtract: $h^*-\ell^*=b(\ell^*)-b(h^*)=\frac\beta\gamma(h^*-\ell^*)$,
so $\bigl(1-\frac\beta\gamma\bigr)(h^*-\ell^*)=0$; with $\beta\ne\gamma$ the bracket is nonzero, so
$h^*=\ell^*$, and the common value solves $x=b(x)$: it is $x^*$.

**Complements ($\beta<0$) on a bounded set $[0,\bar x]$.** Now $b$ is increasing, so over $[L,U]$ the
best responses fill $[b(L),b(U)]$ and $L^k=b(L^{k-1})$, $U^k=b(U^{k-1})$. By Step 6 each endpoint's
distance to $x^*$ is multiplied by $|\beta|/\gamma$ **without** changing side: the lower endpoint
climbs, the upper falls, both converge to $x^*=\alpha/(\gamma+\beta)=\alpha/(\gamma-|\beta|)$ when
$|\beta|<\gamma$.

### Generic illustration

**Substitutes.** $u(x,y)=(12-y)\,x-\tfrac32x^2$ for both players, $x,y\ge0$. Here $\alpha=12$,
$\beta=1$, $\gamma=3$.

- Best response: $\partial u/\partial x=12-y-3x=0\Rightarrow b(y)=\dfrac{12-y}{3}$; SOC $-3<0$;
  $BR(y)=\max\{0,(12-y)/3\}$.
- Fixed point: $x=(12-x)/3\Rightarrow3x=12-x\Rightarrow4x=12\Rightarrow x^*=3$.
- Factor: $-\beta/\gamma=-\tfrac13$.

| Round $k$ | $L^k$ | $U^k$ | Width | Endpoint that moved |
|---|---|---|---|---|
| 1 | 0 | $BR(0)=4$ | 4 | upper |
| 2 | $BR(4)=\tfrac83$ | 4 | $\tfrac43$ | lower |
| 3 | $\tfrac83$ | $BR(\tfrac83)=\tfrac{28}9$ | $\tfrac49$ | upper |
| 4 | $BR(\tfrac{28}9)=\tfrac{80}{27}$ | $\tfrac{28}9$ | $\tfrac4{27}$ | lower |
| 5 | $\tfrac{80}{27}$ | $\tfrac{244}{81}$ | $\tfrac4{81}$ | upper |

Arithmetic of round 3: $BR(\tfrac83)=\bigl(12-\tfrac83\bigr)/3=\bigl(\tfrac{36}3-\tfrac83\bigr)/3=\tfrac{28}{3}\cdot\tfrac13=\tfrac{28}9$.
Check with the closed form: $e_3=3\bigl[1-(-\tfrac13)^3\bigr]=3\bigl(1+\tfrac1{27}\bigr)=\tfrac{28}9$ ✓.
The width is $4/3^{k-1}$: divided by 3 every round. Distances to 3 of the updated endpoints:
$1,\ -\tfrac13,\ \tfrac19,\ -\tfrac1{27},\dots$

Round-1 dominance, verified with Step 2: for $z>4$ and any $y\ge0$, $b(y)\le4<z$, so 4 is closer to
$b(y)$ and $u(4,y)>u(z,y)$. Directly: $u(4,y)-u(z,y)=(4-z)(12-y)-\tfrac32(16-z^2)=(4-z)\bigl[12-y-\tfrac32(4+z)\bigr]=(4-z)\bigl(6-y-\tfrac32z\bigr)$
(factor $16-z^2=(4-z)(4+z)$); with $z>4$ both factors are negative, so the product is positive ✓.

**Complements on a bounded set.** $u(x,y)=\bigl(4+\tfrac12y\bigr)x-x^2$ with $x,y\in[0,10]$:
$\alpha=4$, $\beta=-\tfrac12$, $\gamma=2$, $b(y)=2+\tfrac y4$, fixed point
$x=2+\tfrac x4\Rightarrow\tfrac34x=2\Rightarrow x^*=\tfrac83$.

| Round $k$ | $L^k=b(L^{k-1})$ | $U^k=b(U^{k-1})$ |
|---|---|---|
| 0 | 0 | 10 |
| 1 | 2 | 4.5 |
| 2 | 2.5 | 3.125 |
| 3 | 2.625 | 2.78125 |
| 4 | 2.65625 | 2.6953125 |

Both endpoints approach $\tfrac83\approx2.667$ from their own side; each distance is divided by 4
every round ($x^*-L^k=\tfrac83\cdot4^{-k}$, $U^k-x^*=\tfrac{22}3\cdot4^{-k}$).

### Recognize it when

- A game with continuous strategies and "which choices survive one round / iterated elimination?".
- A best response that is a straight line with slope between $-1$ and $1$.
- A question asks for the limit of a sequence of intervals, or for "the prediction of common
  knowledge of rationality" in an oligopoly, effort or contribution game.

### Common mistakes

- Removing in round 1 the strategies **below** $BR(\text{largest rival choice})$ when the rival's
  set is still unbounded (round 1 only cuts from above in the substitutes case).
- Updating both endpoints from the same endpoint ($U^k=BR(U^{k-1})$) with a **decreasing** best
  response: the upper bound comes from the rival's lower bound.
- Claiming that choices inside the band are dominated because they are not the fixed point.
- Treating convergence as automatic: it needs the composite slope below 1 in absolute value.
- Forgetting the corner $BR=0$ when the rival's choice is large.

## Dominance by mixed strategies

### Statement

A **mixed strategy** $\sigma_i\in\Delta S_i$ assigns a probability $\sigma_i(s_i)\ge0$ to each pure
strategy, with $\sum_{s_i}\sigma_i(s_i)=1$; its payoff is the expected payoff
$u_i(\sigma_i,s_{-i})=\sum_{s_i}\sigma_i(s_i)\,u_i(s_i,s_{-i})$
([[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10]]).

**Definition 6.7** (Tadelis p. 114). The pure strategy $s_i$ is **strictly dominated by
$\sigma_i$** if $u_i(\sigma_i,s_{-i})>u_i(s_i,s_{-i})$ for all $s_{-i}\in S_{-i}$.

- A pure strategy can be dominated by a mixture without being dominated by any pure strategy
  (Gibbons Fig. 1.3.1, p. 32).
- It suffices to check the inequality against the others' **pure** profiles.
- IESDS with mixed dominators removes more; in two-player games its survivors coincide with the
  rationalizable strategies (Tadelis Prop. 6.2, p. 116;
  [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]).

### Intuition

A strategy that is mediocre everywhere can lose to a coin flip between two strategies that are each
excellent somewhere and poor elsewhere: the average of "great here, bad there" and "bad here, great
there" can beat "middling everywhere" in every column. A player who never plays such a strategy is
not using the mixture; she is simply never in a situation where the middling strategy is the best
reply.

### Derivation

**Checking pure columns suffices.** Let the rivals use a mixed profile $\sigma_{-i}$, a probability
$\mu(s_{-i})$ on each pure profile. Then

$$u_i(\sigma_i,\sigma_{-i})-u_i(s_i,\sigma_{-i})=\sum_{s_{-i}}\mu(s_{-i})\bigl[u_i(\sigma_i,s_{-i})-u_i(s_i,s_{-i})\bigr],$$

by linearity of expectation ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
If every bracket is positive, the weighted sum with nonnegative weights summing to 1 is positive.
So strict dominance against all pure $s_{-i}$ implies strict dominance against all mixed beliefs.

**Finding the dominating mixtures (two pure strategies $a,b$ mixed with weight $p$ on $a$).**

1. For each rival pure profile $s_{-i}$, the mixture's payoff is the linear function
   $p\,u_i(a,s_{-i})+(1-p)\,u_i(b,s_{-i})$ of $p$.
2. Require it to exceed $u_i(s_i,s_{-i})$: one linear inequality in $p$ per column.
3. Solve each for $p$, keeping track of the direction when dividing by a negative number
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]).
4. The dominating weights are the intersection of the solution sets; if it is empty, no mixture of
   $a$ and $b$ dominates $s_i$ (another pair, or three strategies, may still work).

Because the conditions are strict, the solution set is open: if one mixture dominates, all nearby
mixtures do.

### Generic illustration

Player 1's payoffs (player 2 has $L$, $R$):

| | $L$ | $R$ |
|---|---|---|
| $T$ | 5 | 0 |
| $M$ | 0 | 5 |
| $B$ | 2 | 2 |

*Pure dominance of $B$?* $T$ fails at $R$ ($0<2$); $M$ fails at $L$ ($0<2$). $B$ is not dominated
by any pure strategy.

*Mixture $pT+(1-p)M$.*

- Column $L$: $5p+0\cdot(1-p)=5p>2$; divide by 5: $p>\tfrac25$.
- Column $R$: $0\cdot p+5(1-p)=5-5p>2$; subtract 5: $-5p>-3$; divide by $-5$ (direction flips):
  $p<\tfrac35$.

So every mixture with $\tfrac25<p<\tfrac35$ strictly dominates $B$; for example $p=\tfrac12$ pays
$2.5$ in both columns, and $2.5>2$. In an iterated elimination, $B$ can be removed in round 1 even
though no pure strategy beats it.

*Why $B$ is never chosen, seen from beliefs.* If player 1 believes $L$ has probability $q$, the
expected payoffs are $T$: $5q$, $M$: $5-5q$, $B$: $2$. The larger of $5q$ and $5-5q$ is at least
$2.5$ (they cross at $q=\tfrac12$, value $2.5$), so $B$ is below the best alternative for every
$q$: never a best response
([[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]).

### Recognize it when

- "Is this strategy dominated by a mixed strategy?", "find a mixed strategy that dominates…".
- A middle strategy with moderate payoffs everywhere, flanked by strategies that are extreme in
  opposite directions.
- IESDS with pure dominators stalls, and the question hints that more can be removed (Tadelis §6.3).

### Common mistakes

- Concluding "not dominated" after checking only pure dominators.
- Flipping the inequality wrongly (or forgetting to) when dividing by a negative coefficient of $p$.
- Checking the mixture against mixed columns one by one (unnecessary) but forgetting a pure
  column (necessary).
- Reporting a single dominating mixture as if it were the only one.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### The procedure

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.1 Strict dominance, weak dominance and what IESDS promises|C1.1 Strict dominance, weak dominance and what IESDS promises]] · [[Listas/theory/maps/conceptual-lectures-01-09#C1.3 Do pharmacy choices reject IESDS?|C1.3 Do pharmacy choices reject IESDS?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C1.4 Two arguments with a missing ingredient|C1.4 Two arguments with a missing ingredient]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 1|Question 1]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|5. Muñoz-Garcia Ex. 13]] · [[Listas/theory/maps/pratica-lecture-01#6. Tadelis 4.5|6. Tadelis 4.5]] · [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]] · [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-01#14. Muñoz-Garcia Ex. 12|14. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]] · [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]] · [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]] · [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 1|Question 1]]

### Order independence and weak elimination

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 2|Question 2]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#19. Muñoz-Garcia Ex. 16|19. Muñoz-Garcia Ex. 16]] · [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]]

### IESDS in continuous games

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]

### Dominance by mixed strategies

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]]
<!-- used-in:end -->
