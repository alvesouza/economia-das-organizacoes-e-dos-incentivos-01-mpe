---
tags: [theory, math]
date: 2026-12-05
---

# Maximizing a function of one variable

Every player in a game solves a maximization problem: pick the action that gives the highest
payoff, given what the others do. When the action is a number (a quantity, a price, an effort, a
contribution, a bid, a cutoff), that problem is solved with the tools of this note: the first-order
condition, a check that the point is a maximum and not a minimum, attention to boundaries such as
$q \ge 0$, and plain comparison when the choice set is finite or the payoff has kinks. The last
section turns these one-variable tools into best responses by holding the other players' choices
fixed.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#The derivative as a slope|M01 · the derivative as a slope]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]].
**Lecture notes:** [[Notas/L02/L02-01-best-response-rationalizability|L02 best responses]] · [[Notas/L02/L02-03-cournot|L02 Cournot]] · [[Notas/L02/L02-05-commons|L02 commons]] · [[Notas/L02/L02-04-bertrand|L02 Bertrand]] · [[Notas/L03/L03-07-stackelberg|L03 Stackelberg]].
**Books:** Tadelis §19.3 Calculus and Optimization (p. 373); §4.3.1 The Best Response (p. 69); §5.2.2 The Tragedy of the Commons (p. 84) and §5.2.3 Cournot Duopoly (p. 87) for best responses from first-order conditions · Gibbons §1.2.A Cournot Model of Duopoly (p. 14).

## First-order condition

**Statement.** Let $f$ be differentiable on an open interval $I$, and let $x^* \in I$ be a point
where $f$ attains a (local) maximum: $f(x^*) \ge f(x)$ for all $x \in I$ close enough to $x^*$. Then

$$f'(x^*) = 0 .$$

A point with $f'(x) = 0$ is a *critical point*. The condition is **necessary** (every interior
maximum satisfies it) but **not sufficient** (minima and flat inflection points satisfy it too).

**Intuition.** If the slope at $x$ were positive, moving slightly right would raise $f$; if it were
negative, moving slightly left would raise $f$. Only where the slope is zero is there no small move
that helps. In economic language: at an interior optimum the marginal benefit of the choice equals
its marginal cost.

**Derivation.**
1. Because $x^*$ is a maximum, for every small $h$: $f(x^* + h) - f(x^*) \le 0$.
2. Take $h > 0$. Dividing a non-positive number by a positive one keeps the sign
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules]]):
   $\tfrac{f(x^*+h) - f(x^*)}{h} \le 0$. Letting $h \downarrow 0$, the quotient tends to $f'(x^*)$
   ([[Listas/theory/math/M01-derivatives#The derivative as a slope|M01]]), and a limit of non-positive
   numbers is non-positive: $f'(x^*) \le 0$.
3. Take $h < 0$. Dividing a non-positive number by a negative one flips the sign:
   $\tfrac{f(x^*+h) - f(x^*)}{h} \ge 0$. Letting $h \uparrow 0$: $f'(x^*) \ge 0$.
4. Steps 2 and 3 together: $0 \le f'(x^*) \le 0$, so $f'(x^*) = 0$.

Step 3 needs room to the left of $x^*$ and step 2 needs room to the right: that is why the point must
be *interior*. At a boundary only one of the two steps is available
([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|Corner solutions]]).

**Generic illustration.** A monopolist's profit is $\pi(q) = 40q - 2q^2 - 6q - 50$, with
$\pi'(q) = 34 - 4q$ ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]).

- FOC: $34 - 4q = 0$.
- Add $4q$ to both sides: $34 = 4q$; divide by $4$: $q^* = 8.5$
  ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
- Profit there: $\pi(8.5) = 34(8.5) - 2(8.5)^2 - 50 = 289 - 144.5 - 50 = 94.5$.
- Sanity check on both sides: $\pi(8) = 272 - 128 - 50 = 94$ and $\pi(9) = 306 - 162 - 50 = 94$, both lower.

Symbolically, with inverse demand $P = a - bq$ ($b > 0$) and unit cost $c$:
$\pi(q) = (a - bq)q - cq = (a - c)q - bq^2$, so $\pi'(q) = a - c - 2bq$ and the FOC gives
$q^* = \tfrac{a - c}{2b}$ (subtract $a - c$, divide by $-2b \ne 0$).

**Recognize it when** a player chooses a continuous variable on an open range, the payoff is
smooth, and the question asks for "the optimal", "the profit-maximizing", "the best response", or
"the level at which marginal benefit equals marginal cost".

**Common mistakes.**
- Reading $f'(x) = 0$ as proof of a maximum; it can be a minimum (check the
  [[Listas/theory/math/M02-optimization#Second-order condition and concavity|second-order condition]]).
- Reporting a critical point that lies outside the feasible set (a negative quantity, a probability above one).
- Differentiating with respect to the wrong variable (the price when the firm chooses quantity).

## Second-order condition and concavity

**Statement.** Let $f$ be twice differentiable ($f''$ is the derivative of $f'$).

1. *Local test.* If $f'(x^*) = 0$ and $f''(x^*) < 0$, then $x^*$ is a strict local maximum. If
   $f''(x^*) > 0$ it is a strict local minimum. If $f''(x^*) = 0$ the test is silent.
2. *Concavity.* $f$ is *concave* on an interval $I$ if for all $x, y \in I$ and $\lambda \in [0,1]$:
   $$f(\lambda x + (1-\lambda) y) \ \ge\ \lambda f(x) + (1-\lambda) f(y),$$
   i.e. the chord between two points of the graph lies below the graph. For twice-differentiable
   $f$, concavity on $I$ is equivalent to $f''(x) \le 0$ for all $x \in I$.
3. *Global result.* If $f$ is concave on $I$ and $f'(x^*) = 0$ at an interior $x^*$, then $x^*$ is a
   **global** maximum on $I$. If $f'' < 0$ everywhere (strict concavity), the maximizer is unique.

Useful facts: a quadratic $\alpha + \beta x + \gamma x^2$ has $f'' = 2\gamma$, so it is concave iff
$\gamma \le 0$; linear functions are concave (and convex); $\sqrt x$ and $\ln x$ are concave on
$x > 0$; a sum of concave functions is concave; a positive multiple of a concave function is concave.

**Intuition.** $f'' < 0$ means the slope is falling. At a critical point the slope is zero, so it
was positive just before (the function was rising) and is negative just after (the function is
falling): the point is a peak. Concavity makes this true at every point, so there is only one hill
and its top is the global maximum. Diminishing marginal returns is concavity.

**Derivation.**
1. *Sign of the derivative gives monotonicity.* The mean value theorem says that for $x < y$ there is
   a $\xi$ between them with $f(y) - f(x) = f'(\xi)(y - x)$ (a secant slope is attained as a tangent
   slope somewhere in between). Hence: if $f' > 0$ on an interval, $f(y) - f(x) > 0$ there ($f$
   increases); if $f' < 0$, $f$ decreases.
2. *Local test.* Apply step 1 to $f'$: $f''(x^*) < 0$ means $f'$ is decreasing near $x^*$. Since
   $f'(x^*) = 0$: $f' > 0$ just left of $x^*$ and $f' < 0$ just right. By step 1, $f$ rises up to $x^*$
   and falls after it, so $x^*$ is a local maximum.
3. *Global result.* If $f'' \le 0$ on all of $I$, $f'$ is non-increasing on $I$. With $f'(x^*) = 0$:
   $f'(x) \ge 0$ for every $x < x^*$ and $f'(x) \le 0$ for every $x > x^*$. By step 1, $f$ is
   non-decreasing on the left of $x^*$ and non-increasing on the right, so $f(x^*) \ge f(x)$ for every
   $x \in I$.
4. *A calculus-free check for quadratics (completing the square).* For $\gamma < 0$:
   $$\alpha + \beta x + \gamma x^2 = \alpha - \frac{\beta^2}{4\gamma} + \gamma\Big(x + \frac{\beta}{2\gamma}\Big)^2 .$$
   (Expand the right side: $\gamma x^2 + \beta x + \tfrac{\beta^2}{4\gamma} - \tfrac{\beta^2}{4\gamma} + \alpha$.)
   The squared term is $\ge 0$ and multiplied by $\gamma < 0$, so it is $\le 0$ and equals $0$ only at
   $x = -\tfrac{\beta}{2\gamma}$: the unique global maximizer, the same point the FOC
   $\beta + 2\gamma x = 0$ gives.

**Generic illustration.**

*A concave profit.* For $\pi(q) = 34q - 2q^2 - 50$: $\pi''(q) = -4 < 0$ for every $q$, so $\pi$ is
strictly concave and $q^* = 8.5$ from the FOC is the unique global maximum.

*A function with a maximum and a minimum.* $f(x) = \tfrac13 x^3 - 4x^2 + 15x$ on $x \ge 0$.
- $f'(x) = x^2 - 8x + 15 = (x - 3)(x - 5)$ (factor: two numbers with product $15$ and sum $-8$).
- Critical points: $x = 3$ and $x = 5$.
- $f''(x) = 2x - 8$: $f''(3) = -2 < 0$ (local max), $f''(5) = 2 > 0$ (local min).
- $f$ is not concave (it has $f'' > 0$ for $x > 4$), so the local maximum need not be global: indeed
  $f(3) = 9 - 36 + 45 = 18$ while $f(9) = 243 - 324 + 135 = 54$. Without concavity, compare the
  candidates and the boundary behaviour.

*Expected payoffs are linear in a probability.* If a player's payoff is $U(p) = A + Bp$ with
$p \in [0,1]$, then $U'' = 0$: no interior critical point exists unless $B = 0$. The optimum is at
$p = 1$ if $B > 0$, at $p = 0$ if $B < 0$, and every $p$ is optimal if $B = 0$. This is why mixing is
optimal only under indifference ([[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · the indifference principle]]).

**Recognize it when** you have found a critical point and must confirm it is a best response; when
the payoff has a "minus a square" cost ($-e^2/2$, $-bq^2$) or a root/log benefit (concave); or when
a payoff is linear in the choice (no interior optimum).

**Common mistakes.**
- Checking $f''$ at the wrong point, or skipping the check when the cost is convex but revenue is not concave.
- Concluding "global" from $f''(x^*) < 0$ alone when $f$ is not concave everywhere.
- Setting a derivative of a linear payoff to zero; a linear function has no interior peak.

## Corner solutions and non-negativity

**Statement.** Consider $\max_{x \ge 0} f(x)$ with $f$ differentiable. If $x^*$ solves it, then

$$f'(x^*) \le 0, \qquad x^* \ge 0, \qquad x^*\, f'(x^*) = 0 .$$

That is: either $x^* > 0$ and $f'(x^*) = 0$ (interior), or $x^* = 0$ and $f'(0) \le 0$ (corner). With
an upper bound, $\max_{x \le \bar x}$, a corner at $\bar x$ requires $f'(\bar x) \ge 0$. If $f$ is
concave these conditions are also sufficient. For a concave $f$ whose unconstrained critical point
is $\hat x$, the solution on $x \ge 0$ is $x^* = \max\{0, \hat x\}$.

A separate *participation* (shut-down) comparison applies when a fixed cost $F$ is avoided by not
producing: produce the interior optimum only if its profit is at least the profit from staying out.

**Intuition.** At $x = 0$ the player cannot go lower, so a negative slope there is not a reason to
move: it says "I would like a negative quantity", which is impossible, so zero is the best feasible
choice. A best response is "the interior formula when that formula is positive, and zero otherwise".

**Derivation.**
1. *Interior case.* If $x^* > 0$, there is room on both sides; the
   [[Listas/theory/math/M02-optimization#First-order condition|FOC derivation]] applies: $f'(x^*) = 0$.
2. *Corner at zero.* If $x^* = 0$, only moves $h > 0$ are feasible. Optimality gives $f(h) - f(0) \le 0$;
   divide by $h > 0$ (direction kept): $\tfrac{f(h) - f(0)}{h} \le 0$; let $h \downarrow 0$: $f'(0) \le 0$.
   No condition comes from the left, because $h < 0$ is infeasible.
3. *Complementary slackness.* In case 1 the product $x^* f'(x^*) = x^*\cdot 0 = 0$; in case 2 it is
   $0\cdot f'(0) = 0$. So $x^* f'(x^*) = 0$ always.
4. *Sufficiency with concavity and the $\max\{0,\cdot\}$ formula.* If $f$ is concave, $f'$ is
   non-increasing ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|SOC]]).
   If $\hat x \ge 0$, it is feasible and a global maximum. If $\hat x < 0$, then for every $x \ge 0 > \hat x$:
   $f'(x) \le f'(\hat x) = 0$, so $f$ is non-increasing on $[0, \infty)$ and $x^* = 0$.
5. *Upper bound.* At $x^* = \bar x$ only $h < 0$ is feasible: $\tfrac{f(\bar x + h) - f(\bar x)}{h} \ge 0$
   (non-positive over negative), so $f'(\bar x) \ge 0$.

**Generic illustration.**

*A high-cost firm.* $\pi(q) = (20 - q)q - 26q$ on $q \ge 0$. $\pi'(q) = 20 - 2q - 26 = -6 - 2q$. The
FOC gives $\hat q = -3 < 0$; $\pi'' = -2 < 0$, so $\pi$ is concave and $q^* = \max\{0, -3\} = 0$. Check:
$\pi'(0) = -6 \le 0$. Marginal cost $26$ exceeds the highest price $20$, so no unit is worth producing.

*A contribution with a corner.* $u_1(x_1, x_2) = 4\sqrt{x_1 + x_2} - x_1$ with $x_1 \ge 0$ and $x_2$
fixed. From [[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]:
$\partial u_1/\partial x_1 = \tfrac{2}{\sqrt{x_1 + x_2}} - 1$, which is decreasing in $x_1$ (concave).
- Interior FOC: $\tfrac{2}{\sqrt{x_1 + x_2}} = 1 \Rightarrow \sqrt{x_1 + x_2} = 2 \Rightarrow x_1 + x_2 = 4 \Rightarrow \hat x_1 = 4 - x_2$.
- So $x_1^* = \max\{0, 4 - x_2\}$: if the other already supplies $4$ or more, contribute nothing.

*Shut-down with a fixed cost.* $\pi(q) = 34q - 2q^2 - F$ for $q > 0$ and $\pi(0) = 0$ if the fixed cost
$F$ is avoidable. The FOC gives $q = 8.5$ with $\pi(8.5) = 144.5 - F$. Producing beats staying out iff
$144.5 - F \ge 0$, i.e. $F \le 144.5$. The FOC is blind to $F$; the participation comparison is not.

**Recognize it when** the statement says $q_i \ge 0$, $x \in [0, 1]$, "contributes nothing",
"stays out", "may choose not to produce", or when the interior formula can turn negative for some
parameter values (a high cost, a large rival contribution).

**Common mistakes.**
- Reporting a negative quantity or contribution from the interior formula.
- Writing "$f'(0) = 0$" at a corner; at a corner the derivative is typically strictly negative.
- Forgetting the participation comparison when a fixed cost can be avoided.

## Maximizing over a finite set or a kinked function

**Statement.**
1. *Finite choice set.* If the action set $A = \{a_1, \dots, a_m\}$ is finite, a maximizer always
   exists and is found by evaluating $f(a_k)$ for every $k$ and keeping the largest. No derivatives.
2. *Piecewise (kinked) functions.* If $I = I_1 \cup \dots \cup I_m$ and $f$ is smooth on each piece,
   then $\max_I f = \max_k \max_{I_k} f$: maximize on each piece (interior FOC plus the endpoints,
   including the breakpoints), then compare the winners.
3. *Maximum at a kink.* If $f$ has one-sided derivatives at a point $k$, a local maximum at $k$
   requires $f'_-(k) \ge 0 \ge f'_+(k)$ (rising into the kink, falling out of it).
4. *Non-existence.* If $f$ jumps (is discontinuous), the supremum may not be attained: the best value
   can be approached but never reached, and then *no* best response exists.

**Intuition.** Derivatives describe smooth hills. On a list of options, or at a corner of the graph
where the rule changes (the price at which you stop being the cheapest seller, the quantity at
which capacity binds), you go back to the definition of a maximum: nothing else does better.

**Derivation.**
1. *Finite sets.* Compare $f(a_1)$ with $f(a_2)$, keep the larger, compare it with $f(a_3)$, and so on:
   after $m-1$ comparisons the kept value is at least every $f(a_k)$.
2. *Pieces.* Any $x \in I$ lies in some $I_k$, so $f(x) \le \max_{I_k} f \le \max_k \max_{I_k} f$; and
   the right side is attained at the best piece's maximizer. On each piece use the FOC, SOC and
   corner rules above.
3. *Kink condition.* Left of $k$ ($h < 0$): $f(k + h) \le f(k)$ gives a quotient $\ge 0$, so $f'_-(k) \ge 0$.
   Right of $k$ ($h > 0$): quotient $\le 0$, so $f'_+(k) \le 0$. Same argument as the
   [[Listas/theory/math/M02-optimization#First-order condition|FOC]], but the two one-sided limits are allowed to differ.

**Generic illustration.**

*Finite capacity choice.* A plant can be built at size $1$, $2$ or $3$ with profits $7$, $11$ and $9$.
Compare: $11$ is the largest, so size $2$. (Note $11 > 7$ and $11 > 9$; no "derivative" exists.)

*A maximum at a kink.* $f(x) = \min\{3x,\ 24 - x\}$ on $[0, 24]$ (output limited by whichever input is
scarcer). The two lines cross where $3x = 24 - x$, i.e. $4x = 24$, $x = 6$. For $x < 6$, $f(x) = 3x$
(slope $3$); for $x > 6$, $f(x) = 24 - x$ (slope $-1$). At $x = 6$: $f'_-(6) = 3 \ge 0 \ge -1 = f'_+(6)$,
so $x = 6$, with $f(6) = 18$, is the maximum. Setting a derivative to zero finds nothing here.

*No best response.* A seller can post any price $p < \bar p$ and earn $g(p)$, which is increasing in
$p$, while at $p = \bar p$ a tie rule cuts the payoff to $\tfrac12 g(\bar p)$. Prices just below $\bar p$
earn almost $g(\bar p)$, but each $p < \bar p$ is beaten by a price closer to $\bar p$, and $\bar p$ itself
earns less: the supremum $g(\bar p)$ is never attained. With prices on a grid (whole cents), the set
of options is finite and the best choice is the highest grid price below $\bar p$, provided it beats
the tie payoff. This is the logic of undercutting
([[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · undercutting]]).

**Recognize it when** actions are listed (a matrix game, "choose 1, 2 or 3 units", a price grid),
when the payoff uses $\min$, $\max$, "whoever is cheaper sells", capacity limits or tie-breaking
rules, or when the payoff jumps.

**Common mistakes.**
- Applying a FOC to a finite set or across a kink.
- Comparing only interior candidates and forgetting the breakpoints and endpoints.
- Assuming a best response exists when the payoff is discontinuous.

## Optimizing while the other choices are held fixed

**Statement.** In a game with players $i = 1, \dots, n$, player $i$'s payoff $u_i(s_i, s_{-i})$ depends
on her own choice $s_i$ and on the profile $s_{-i}$ of everyone else's choices. Her **best response**
to a given $s_{-i}$ is

$$BR_i(s_{-i}) = \arg\max_{s_i} u_i(s_i, s_{-i}),$$

a one-variable maximization in which $s_{-i}$ is a fixed parameter. If $u_i$ is differentiable and
strictly concave in $s_i$ and the solution is interior, $BR_i(s_{-i})$ is the unique solution of

$$\frac{\partial u_i}{\partial s_i}(s_i, s_{-i}) = 0, \qquad\text{with } \frac{\partial^2 u_i}{\partial s_i^2} < 0 .$$

Solving this equation for $s_i$ gives the **best-response function** $s_i = BR_i(s_{-i})$. With a
constraint $s_i \ge 0$, apply the [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner rule]].
The slope of a best response, for two players, is

$$BR_i'(s_j) = -\,\frac{\partial^2 u_i/\partial s_j\,\partial s_i}{\partial^2 u_i/\partial s_i^2},$$

which, since the denominator is negative, has the **sign of the cross partial**: positive (strategic
complements) or negative (strategic substitutes). A Nash equilibrium with interior choices is a
profile where every player's FOC holds at once: a system of equations
([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).

**Intuition.** A best response is the answer to "if I knew what the others will do, what would I
do?". Knowing their choices turns them into numbers, and the player is left with the one-variable
problem of the sections above. The partial derivative is precisely the tool that differentiates in
one variable while freezing the others ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]),
so "take the partial with respect to my own choice and set it to zero" *is* "find my best response
to the others' given choices". The resulting formula, read as a function of the others' choices,
is a whole plan: one optimal reply for every possible thing the others might do.

**Derivation.**
1. Fix the others at $s_{-i} = \hat s_{-i}$ and define the one-variable function $g(s_i) = u_i(s_i, \hat s_{-i})$.
2. By the definition of a partial derivative, $g'(s_i) = \tfrac{\partial u_i}{\partial s_i}(s_i, \hat s_{-i})$
   and $g''(s_i) = \tfrac{\partial^2 u_i}{\partial s_i^2}(s_i, \hat s_{-i})$.
3. Apply the [[Listas/theory/math/M02-optimization#First-order condition|FOC]] to $g$:
   $\tfrac{\partial u_i}{\partial s_i}(s_i, \hat s_{-i}) = 0$; the
   [[Listas/theory/math/M02-optimization#Second-order condition and concavity|SOC]] to confirm; the corner rule if bounded.
4. Since $\hat s_{-i}$ was arbitrary, the solution is a function of it: $s_i = BR_i(\hat s_{-i})$.
5. *Slope.* The FOC holds identically along the best response: $\tfrac{\partial u_i}{\partial s_i}\big(BR_i(s_j), s_j\big) = 0$
   for every $s_j$. Differentiate both sides in $s_j$ with the chain rule
   ([[Listas/theory/math/M01-derivatives#Chain rule|M01]], total derivative):
   $u_{ii}\cdot BR_i'(s_j) + u_{ij} = 0$, where $u_{ii} = \partial^2 u_i/\partial s_i^2$ and
   $u_{ij} = \partial^2 u_i/\partial s_j\partial s_i$. Subtract $u_{ij}$ and divide by $u_{ii} \neq 0$:
   $BR_i'(s_j) = -u_{ij}/u_{ii}$.
6. *Why not the joint optimum.* A planner maximizing $W = u_1 + u_2$ would use
   $\tfrac{\partial W}{\partial s_1} = \tfrac{\partial u_1}{\partial s_1} + \tfrac{\partial u_2}{\partial s_1}$.
   Player 1's FOC drops the second term, the effect of her choice on the other player (the
   externality). That missing term is why equilibria are often inefficient.

**Generic illustration.** Two partners choose efforts $e_1, e_2 \ge 0$; partner $i$'s payoff is
$u_i(e_i, e_j) = \theta e_i + \gamma e_i e_j - e_i^2$, with $\theta > 0$ and $0 < \gamma < 2$.

- *Own partial (others fixed):* $\tfrac{\partial u_i}{\partial e_i} = \theta + \gamma e_j - 2e_i$
  (term by term; $\gamma e_i e_j \to \gamma e_j$).
- *SOC:* $\tfrac{\partial^2 u_i}{\partial e_i^2} = -2 < 0$: strictly concave in own effort.
- *FOC and best response:* $\theta + \gamma e_j - 2e_i = 0 \Rightarrow e_i = BR_i(e_j) = \tfrac{\theta + \gamma e_j}{2}$
  (add $2e_i$, divide by $2$). It is positive for every $e_j \ge 0$, so no corner arises.
- *Slope:* cross partial $\partial^2 u_i/\partial e_j\partial e_i = \gamma > 0$; $BR_i'(e_j) = -\gamma/(-2) = \gamma/2 > 0$:
  efforts are strategic complements (more effort by the partner raises my marginal return).
- *Equilibrium:* both FOCs at once. By the
  [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric guess]],
  $e = \tfrac{\theta + \gamma e}{2} \Rightarrow 2e - \gamma e = \theta \Rightarrow e = \tfrac{\theta}{2 - \gamma}$
  (positive because $\gamma < 2$).
- *Externality:* partner 1's effort raises partner 2's payoff at rate $\partial u_2/\partial e_1 = \gamma e_2 > 0$,
  which partner 1 ignores; a planner would push efforts higher.

**Recognize it when** the statement says "simultaneously", "taking the others' choices as given",
"find each player's best response", or asks for a Nash equilibrium of a game with continuous
actions (quantities, prices, efforts, contributions, locations, bids).

**Common mistakes.**
- Differentiating with respect to the other player's choice, or with respect to both at once after
  imposing symmetry ($e_1 = e_2 = e$) too early.
- Substituting the rival's best response into your payoff before differentiating in a *simultaneous*
  game; that is the leader's problem in a sequential game
  ([[Listas/theory/concepts/C13-commitment-stackelberg#Stackelberg leadership|C13]]).
- Maximizing the joint payoff instead of the player's own payoff.
- Forgetting that the best response is a function: report $BR_i(s_j)$ for every $s_j$, including
  the range where the corner $s_i = 0$ applies.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### First-order condition

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]] · [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Second-order condition and concavity

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]]

### Corner solutions and non-negativity

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### Maximizing over a finite set or a kinked function

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 2|Question 2]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#4. Gibbons 1.3|4. Gibbons 1.3]] · [[Listas/theory/maps/pratica-lecture-02#15. Gibbons 1.7|15. Gibbons 1.7]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]] · [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]] · [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Optimizing while the other choices are held fixed

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]]
<!-- used-in:end -->
