---
tags: [theory, math]
date: 2026-12-05
---

# Several variables, comparative statics and the envelope theorem

[[Listas/theory/math/M02-optimization#First-order condition|M02]] maximizes a function of one
variable. This note handles what comes next: one decision-maker choosing several numbers at once
(a planner choosing every firm's output, a principal choosing a wage and a bonus, a monopolist
choosing two qualities), the check that such a point is really a maximum, maximization subject to an
equality constraint, and the questions economists ask once the optimum is found: *how does the
optimal choice move when a parameter moves* (comparative statics), and *how does the optimal value
move* (the envelope theorem). It ends with two tools that answer such questions without solving the
problem at all (monotone transformations and increasing differences) and with the separable
differential equations that appear when an optimality condition must hold at every type.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives and the total derivative]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · second-order condition]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · best responses]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · two equations]] · [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08 · logarithms]].
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 Cournot]] · [[Notas/L02/L02-05-commons|L02 commons]] · [[Notas/L06/L06-07-efficiency-wages|L06 efficiency wages]] (comparative statics) · [[Notas/L07/L07-07-first-price-dutch|L07 first-price and Dutch]] (the bid function) · [[Notas/L07/L07-08-revenue-equivalence|L07 revenue equivalence]] (envelope) · [[Notas/L09/L09-08-screening-private-info|L09 screening with private information]].
**Books:** Tadelis §19.3 Calculus and Optimization (p. 373) · Tadelis §13.1.3 First-Price Sealed-Bid and Dutch Auctions (p. 276) and §13.1.4 Revenue Equivalence (p. 279) · Gibbons §3.2.B An Auction (p. 155) · Milgrom & Roberts Ch. 8, "a mathematical example, comparative statics for efficiency wages" (p. 254).

## Several first-order conditions at once

**Statement.** Let $f(x_1, \dots, x_n)$ be differentiable on an open set, and let
$x^* = (x_1^*, \dots, x_n^*)$ be an interior (local) maximum. Then every partial derivative vanishes:

$$\frac{\partial f}{\partial x_1}(x^*) = 0, \quad \frac{\partial f}{\partial x_2}(x^*) = 0, \quad \dots, \quad \frac{\partial f}{\partial x_n}(x^*) = 0 .$$

In vector form, the *gradient* $\nabla f(x^*) = (f_1, \dots, f_n)$ is zero. These $n$ equations in $n$
unknowns are solved **simultaneously**. As in one variable, the condition is necessary, not sufficient
([[Listas/theory/math/M09-multivariable-optimization#Second-order conditions with the Hessian|Hessian]]).
With non-negativity constraints, each coordinate gets the corner rule of
[[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02]].

**Intuition.** At the top of a hill there is no uphill direction. In particular there is no uphill
step along any single axis, which is what each partial derivative measures. A single decision-maker
choosing several variables sets all her own partials to zero at once; this differs from a game, where
each player sets only *her* partial to zero and ignores the effect of her choice on the others.

**Derivation.**
1. Fix every coordinate except $x_i$ at its optimal value and define the one-variable function
   $g_i(t) = f(x_1^*, \dots, x_{i-1}^*, t, x_{i+1}^*, \dots, x_n^*)$.
2. Since $x^*$ maximizes $f$ near $x^*$, $t = x_i^*$ maximizes $g_i$ near $x_i^*$ (the points
   $(\dots, t, \dots)$ are some of the points near $x^*$).
3. By the [[Listas/theory/math/M02-optimization#First-order condition|one-variable FOC]], $g_i'(x_i^*) = 0$.
4. By the definition of a partial derivative ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]),
   $g_i'(x_i^*) = \tfrac{\partial f}{\partial x_i}(x^*)$. Repeat for $i = 1, \dots, n$.

**Generic illustration.** A firm sells two related products; its profit from quantities $q_1, q_2$ is

$$\pi(q_1, q_2) = 20q_1 + 16q_2 - q_1^2 - q_1q_2 - q_2^2 .$$

- Partials (term by term, the other quantity held constant):
  $\pi_1 = 20 - 2q_1 - q_2$ and $\pi_2 = 16 - q_1 - 2q_2$.
- FOCs: $20 - 2q_1 - q_2 = 0$ and $16 - q_1 - 2q_2 = 0$.
- From the first, $q_2 = 20 - 2q_1$. Substitute in the second: $16 - q_1 - 40 + 4q_1 = 0$, so $3q_1 = 24$,
  $q_1 = 8$, and $q_2 = 20 - 16 = 4$ ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).
- Check: $\pi_1 = 20 - 16 - 4 = 0$ and $\pi_2 = 16 - 8 - 8 = 0$. Profit: $160 + 64 - 64 - 32 - 16 = 112$.

*Contrast with a game.* If two separate divisions chose $q_1$ and $q_2$, each maximizing its own
profit $20q_1 - q_1^2 - \tfrac12 q_1q_2$ and $16q_2 - q_2^2 - \tfrac12 q_1q_2$ (the cross term split between
them), each would set only its own partial to zero: $20 - 2q_1 - \tfrac12 q_2 = 0$ and
$16 - 2q_2 - \tfrac12 q_1 = 0$. These differ from the joint FOCs by the half of the cross effect that
each division ignores, which is the externality of
[[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02, step 6]].

**Recognize it when** one agent chooses several numbers (a joint-profit or planner problem, a
cartel choosing all members' outputs, a principal choosing several contract terms, a firm choosing
price and quality), or when the statement asks for the "efficient", "joint-profit-maximizing" or
"socially optimal" profile.

**Common mistakes.**
- Solving the FOCs one at a time as if the other variable were known; they hold jointly.
- Using the players' individual FOCs for a planner's problem, or the planner's FOCs for a game.
- Reporting an interior solution with a negative component instead of applying the corner rule.

## Second-order conditions with the Hessian

**Statement.** For a twice-differentiable $f(x, y)$, the *Hessian* is the matrix of second partials

$$H = \begin{pmatrix} f_{xx} & f_{xy}\\ f_{yx} & f_{yy}\end{pmatrix}, \qquad f_{xy} = f_{yx} \text{ (Young's theorem, M01)}.$$

1. *Local test.* At a critical point ($f_x = f_y = 0$):
   - if $f_{xx} < 0$ and $\det H = f_{xx}f_{yy} - f_{xy}^2 > 0$, $H$ is *negative definite* and the point is a strict local maximum;
   - if $f_{xx} > 0$ and $\det H > 0$, it is a strict local minimum;
   - if $\det H < 0$, it is a *saddle* (a maximum in some directions, a minimum in others);
   - if $\det H = 0$, the test is silent.
2. *Concavity.* $f$ is concave on a convex set iff $H$ is negative semidefinite there:
   $f_{xx} \le 0$, $f_{yy} \le 0$ and $f_{xx}f_{yy} - f_{xy}^2 \ge 0$ at every point. If $f$ is concave, any
   critical point is a **global** maximum; if $H$ is negative definite everywhere, it is the unique one.

**Intuition.** Along any straight line through the critical point, $f$ should look like an
upside-down parabola. The own second partials check only the two axis directions; the cross partial
can bend the surface upward along a diagonal even when both axes curve downward. The determinant
condition says the own curvatures are strong enough to outweigh the interaction.

**Derivation.**
1. *Restrict to a line.* Fix a direction $(h, k) \neq (0,0)$ and set $g(t) = f(x^* + th,\ y^* + tk)$.
2. *First derivative,* by the multivariable chain rule
   ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · total derivative]]): $g'(t) = f_x\,h + f_y\,k$,
   evaluated at $(x^* + th, y^* + tk)$. At $t = 0$ this is $0$ (critical point).
3. *Second derivative,* differentiating $f_x h + f_y k$ again with the same rule ($h, k$ are constants):
   $$g''(t) = (f_{xx}h + f_{xy}k)\,h + (f_{yx}h + f_{yy}k)\,k = f_{xx}h^2 + 2f_{xy}hk + f_{yy}k^2 \equiv Q(h,k).$$
4. *Complete the square* in $h$, assuming $f_{xx} \neq 0$
   ([[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|M08]]):
   $$Q(h,k) = f_{xx}\Big(h + \frac{f_{xy}}{f_{xx}}k\Big)^2 + \frac{f_{xx}f_{yy} - f_{xy}^2}{f_{xx}}\,k^2 .$$
   (Expand: $f_{xx}h^2 + 2f_{xy}hk + \tfrac{f_{xy}^2}{f_{xx}}k^2 + f_{yy}k^2 - \tfrac{f_{xy}^2}{f_{xx}}k^2$.)
5. *Sign.* If $f_{xx} < 0$ and $\det H > 0$, both coefficients are negative: the first is $f_{xx}$, the
   second is a positive number over a negative one. Both squares are $\ge 0$ and not both zero (if
   $k = 0$ then $h \neq 0$ and the first square is $h^2 > 0$). So $Q(h,k) < 0$ for every direction.
6. *Conclusion.* $g'(0) = 0$ and $g''(0) < 0$ in every direction, so by the
   [[Listas/theory/math/M02-optimization#Second-order condition and concavity|one-variable test]] the point is
   a maximum along every line through it. If $\det H < 0$, the two coefficients in step 4 have opposite
   signs, so $Q$ is negative in some directions and positive in others: a saddle.
7. *Global version.* If the conditions in 2 of the statement hold at every point, $g$ is concave
   along every line, so $f$ never rises above its value at a critical point along any line from it:
   the critical point is a global maximum.

**Generic illustration.**

*The two-product firm.* For $\pi = 20q_1 + 16q_2 - q_1^2 - q_1q_2 - q_2^2$: $\pi_{11} = -2$, $\pi_{22} = -2$,
$\pi_{12} = -1$. $\det H = (-2)(-2) - (-1)^2 = 3 > 0$ and $\pi_{11} < 0$, everywhere (the Hessian is constant).
So $\pi$ is strictly concave and $(8, 4)$ is the unique global maximum.

*Own curvatures are not enough.* $f(x, y) = -x^2 - y^2 + 3xy$ has $f_{xx} = f_{yy} = -2 < 0$ but
$f_{xy} = 3$, so $\det H = 4 - 9 = -5 < 0$: the origin is a saddle. Along the diagonal $x = y = t$:
$f = -t^2 - t^2 + 3t^2 = t^2$, which rises; along $x = t, y = -t$: $f = -5t^2$, which falls.

**Recognize it when** you found a critical point of a function of two choices and must confirm it is
a maximum, or the statement asks whether a joint problem is "well behaved", has a unique optimum, or
whether an interaction term is "too strong".

**Common mistakes.**
- Checking only $f_{xx} < 0$ and $f_{yy} < 0$ and ignoring the cross partial.
- Writing the determinant as $f_{xx}f_{yy} + f_{xy}^2$.
- Concluding "global" from the test at one point when the Hessian changes sign elsewhere.

## Lagrange multipliers

**Statement.** To maximize $f(x, y)$ subject to the equality constraint $g(x, y) = c$, form the
*Lagrangian*

$$\mathcal{L}(x, y, \lambda) = f(x, y) - \lambda\,\big(g(x, y) - c\big).$$

If $(x^*, y^*)$ solves the problem and $\nabla g(x^*, y^*) \neq (0,0)$, there is a number $\lambda^*$ (the
*multiplier*) such that

$$f_x = \lambda^* g_x, \qquad f_y = \lambda^* g_y, \qquad g(x^*, y^*) = c,$$

all evaluated at $(x^*, y^*)$. Equivalently, $\partial\mathcal{L}/\partial x = \partial\mathcal{L}/\partial y = \partial\mathcal{L}/\partial\lambda = 0$.
With $g_y \neq 0$, dividing the first two gives the *tangency condition* $f_x/f_y = g_x/g_y$. The
multiplier is the shadow value of the constraint: if $V(c)$ is the maximum value, $V'(c) = \lambda^*$
([[Listas/theory/math/M09-multivariable-optimization#Envelope theorem|Envelope theorem]]). For an inequality
constraint $g \le c$, add $\lambda^* \ge 0$ and $\lambda^*(g - c) = 0$ (the constraint either binds or its
multiplier is zero), the same complementary slackness as the
[[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner rule]].

**Intuition.** Along the constraint you cannot move freely: raising $x$ forces $y$ to adjust. At the
optimum, the gain from a feasible trade of $x$ for $y$ is zero, which happens where the level curve of
$f$ just touches the constraint curve (their slopes coincide). The multiplier converts units: it is
how much the objective would rise per unit of extra "budget".

**Derivation (by substitution along the constraint).**
1. Since $g_y \neq 0$, the constraint $g(x, y) = c$ can be solved near the optimum as $y = h(x)$
   (implicit function theorem, [[Listas/theory/math/M09-multivariable-optimization#Implicit differentiation and comparative statics|next section]]).
2. Differentiate the identity $g(x, h(x)) = c$ in $x$ (total derivative; the right side is constant):
   $g_x + g_y h'(x) = 0$, so $h'(x) = -g_x/g_y$.
3. The constrained problem becomes the one-variable problem $\max_x F(x) = f(x, h(x))$. Its
   [[Listas/theory/math/M02-optimization#First-order condition|FOC]], by the total derivative:
   $F'(x^*) = f_x + f_y h'(x^*) = 0$.
4. Substitute step 2: $f_x - f_y\,\tfrac{g_x}{g_y} = 0$.
5. Define $\lambda^* = f_y/g_y$ (a number, evaluated at the optimum). Then step 4 reads $f_x = \lambda^* g_x$,
   and the definition itself reads $f_y = \lambda^* g_y$. The third condition is the constraint.
6. These are exactly the partial derivatives of $\mathcal{L}$ set to zero:
   $\mathcal{L}_x = f_x - \lambda g_x$, $\mathcal{L}_y = f_y - \lambda g_y$, $\mathcal{L}_\lambda = -(g - c)$.

**Generic illustration.** A consumer with income $m = 30$ buys goods $x$ and $y$ at prices $1$ and $2$ and
has utility $u = \ln x + 2\ln y$.
- $\mathcal{L} = \ln x + 2\ln y - \lambda(x + 2y - 30)$.
- $\mathcal{L}_x = \tfrac1x - \lambda = 0 \Rightarrow x = \tfrac1\lambda$ (using $(\ln x)' = 1/x$, [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08]]).
- $\mathcal{L}_y = \tfrac2y - 2\lambda = 0 \Rightarrow y = \tfrac1\lambda$.
- So $x = y$. Budget: $x + 2x = 30$, hence $x = y = 10$ and $\lambda = \tfrac1{10}$.
- Tangency check: $\tfrac{u_x}{u_y} = \tfrac{1/10}{2/10} = \tfrac12 = \tfrac{p_x}{p_y}$.
- Shadow value check: at the optimum $x = m/3$, $y = m/3$, so $V(m) = \ln\tfrac m3 + 2\ln\tfrac m3 = 3\ln\tfrac m3$
  and $V'(m) = \tfrac3m = \tfrac1{10}$ at $m = 30$, equal to $\lambda$.

**Recognize it when** a choice is limited by a budget, a resource total, a time endowment, or a
binding incentive or participation constraint written as an equality, and the statement asks for
the best allocation or for the value of relaxing the constraint.

**Common mistakes.**
- Forgetting the constraint itself as the third equation.
- Writing $\mathcal{L} = f + \lambda(g - c)$ and then misreading the sign of $\lambda$ (either sign convention
  works if used consistently).
- Using the Lagrangian when the constraint does not bind at the optimum.

## Implicit differentiation and comparative statics

**Statement.**
1. *Implicit function theorem (one equation).* Let $F(x, \theta)$ have continuous partials, and let
   $F(x_0, \theta_0) = 0$ with $F_x(x_0, \theta_0) \neq 0$. Then near $(x_0, \theta_0)$ the equation $F(x, \theta) = 0$
   defines $x$ as a differentiable function $x(\theta)$, and
   $$x'(\theta) = -\frac{F_\theta\big(x(\theta), \theta\big)}{F_x\big(x(\theta), \theta\big)} .$$
2. *Comparative statics of an argmax.* Let $x^*(\theta)$ maximize $f(x, \theta)$ in $x$, with interior FOC
   $f_x(x^*(\theta), \theta) = 0$ and strict SOC $f_{xx} < 0$. Applying 1 to $F = f_x$:
   $$x^{*\prime}(\theta) = -\frac{f_{x\theta}}{f_{xx}}, \qquad \text{so}\quad \operatorname{sign} x^{*\prime}(\theta) = \operatorname{sign} f_{x\theta} .$$
   The optimal choice rises with $\theta$ exactly when $\theta$ raises the *marginal* return to $x$.

**Intuition.** The FOC is a balance, "marginal benefit equals marginal cost". A parameter change
tips the balance by $f_{x\theta}$; the choice then moves until the balance is restored, and how far it
must move depends on how fast the marginal payoff falls in $x$, which is $|f_{xx}|$. You learn the
direction of the response without solving for $x^*$, which is why this is the workhorse of
comparative statics. The slope of a best response
([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02, step 5]]) is
the special case where $\theta$ is the other player's choice.

**Derivation.**
1. The equation holds identically along the solution: $F(x(\theta), \theta) = 0$ for every $\theta$ near $\theta_0$.
2. Differentiate both sides in $\theta$. Left side, by the total derivative
   ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]): $F_x\cdot x'(\theta) + F_\theta$. Right side: $0$.
3. Subtract $F_\theta$ and divide by $F_x \neq 0$: $x'(\theta) = -F_\theta/F_x$.
4. For the argmax, $F = f_x$, so $F_x = f_{xx}$ and $F_\theta = f_{x\theta}$. With $f_{xx} < 0$,
   $-f_{x\theta}/f_{xx}$ has the sign of $f_{x\theta}$ (a minus sign over a negative number).
5. (The theorem's existence part, that $x(\theta)$ exists and is differentiable, is what licenses step 2;
   $F_x \neq 0$ means the curve $F = 0$ is not vertical in $x$, so it can be read as a graph over $\theta$.)

*Two equations.* For a system $F^1(x, y, \theta) = 0$, $F^2(x, y, \theta) = 0$ (e.g. two players' FOCs),
differentiate both in $\theta$ to get a linear system in $(x', y')$:
$F^1_x x' + F^1_y y' = -F^1_\theta$ and $F^2_x x' + F^2_y y' = -F^2_\theta$, and solve it by substitution or by
Cramer's rule ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).

**Generic illustration.** An agent chooses effort $x \ge 0$ to maximize $f(x, \theta) = \theta\ln(1 + x) - \tfrac{x^2}{2}$,
where $\theta > 0$ is the value of the project.
- FOC: $f_x = \tfrac{\theta}{1 + x} - x = 0$ (chain rule on $\ln(1+x)$). SOC: $f_{xx} = -\tfrac{\theta}{(1+x)^2} - 1 < 0$.
- Cross partial: $f_{x\theta} = \tfrac{1}{1 + x} > 0$. So $x^{*\prime}(\theta) = -\tfrac{1/(1+x)}{-\theta/(1+x)^2 - 1} = \tfrac{1/(1+x)}{1 + \theta/(1+x)^2} > 0$:
  more valuable projects get more effort.
- At $\theta = 2$: the FOC is $2 = x(1 + x)$, i.e. $x^2 + x - 2 = 0$, so $x^* = 1$ (the root in $x \ge 0$).
  Then $x^{*\prime}(2) = \tfrac{1/2}{1 + 2/4} = \tfrac13$.
- *Check against the explicit solution.* The FOC $x^2 + x - \theta = 0$ gives
  $x^*(\theta) = \tfrac{-1 + \sqrt{1 + 4\theta}}{2}$ ([[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|M08]]),
  and $x^{*\prime}(\theta) = \tfrac12\cdot\tfrac{4}{2\sqrt{1 + 4\theta}} = \tfrac{1}{\sqrt{1 + 4\theta}}$ (chain rule), which at $\theta = 2$ is $\tfrac13$.

**Recognize it when** the statement asks "how does the optimal ... change when ... increases", "is
the equilibrium wage increasing in ...", "what is the effect of a tax / of more competition / of a
higher cost", or asks for the slope of a curve defined by an equation you cannot (or need not) solve.

**Common mistakes.**
- Dropping the minus sign in $-F_\theta/F_x$.
- Differentiating the objective instead of the FOC: comparative statics of the *choice* come from
  differentiating the first-order condition.
- Reading the sign of $x^{*\prime}$ from $f_\theta$ (the effect on the payoff level) instead of $f_{x\theta}$
  (the effect on the marginal payoff).

## Envelope theorem

**Statement.** Let $V(\theta) = \max_x f(x, \theta) = f(x^*(\theta), \theta)$ be the *value function*, with $x^*(\theta)$
an interior, differentiable maximizer. Then

$$V'(\theta) = \frac{\partial f}{\partial \theta}\big(x^*(\theta), \theta\big).$$

Only the **direct** effect of $\theta$ counts; the indirect effect through the re-optimized choice is
zero to first order. For a constrained problem $\max f(x, \theta)$ s.t. $g(x, \theta) = c$, the same argument
gives $V'(\theta) = \tfrac{\partial\mathcal{L}}{\partial\theta}$ at the optimum, and in particular $V'(c) = \lambda^*$.

**Intuition.** At the optimum, a small change in the choice does not change the payoff (the FOC). So
when the parameter moves, re-optimizing the choice is worth nothing to first order: you can compute
the change in the value as if the choice were frozen at its old optimum. In auctions and screening
this turns a hard question ("how does the expected payoff of type $v$ change with $v$?") into an easy
one ("how does the payoff change with $v$ holding the bid fixed?"), which is the engine of revenue
equivalence and information rents.

**Derivation.**
1. $V(\theta) = f(x^*(\theta), \theta)$ is a composite function of $\theta$.
2. Total derivative ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]):
   $V'(\theta) = f_x(x^*(\theta), \theta)\cdot x^{*\prime}(\theta) + f_\theta(x^*(\theta), \theta)$.
3. The FOC says $f_x(x^*(\theta), \theta) = 0$, so the first term vanishes: $V'(\theta) = f_\theta(x^*(\theta), \theta)$.
4. *Constrained version.* Along the optimum the constraint holds, so
   $V(\theta) = \mathcal{L}(x^*(\theta), \lambda^*(\theta), \theta)$. Differentiate: the terms with $\mathcal{L}_x$ and $\mathcal{L}_\lambda$ are
   zero by the Lagrange conditions, leaving $\mathcal{L}_\theta$. With $\theta = c$ and
   $\mathcal{L} = f - \lambda(g - c)$, $\mathcal{L}_c = \lambda$.

**Generic illustration.**

*The effort problem of the previous section.* $V(\theta) = \max_x\, \theta\ln(1 + x) - \tfrac{x^2}{2}$. Envelope:
$V'(\theta) = \ln(1 + x^*(\theta))$, the derivative of $f$ in $\theta$ with $x$ frozen. At $\theta = 2$, $x^* = 1$,
so $V'(2) = \ln 2 \approx 0.693$. Numerical check: $V(2) = 2\ln 2 - \tfrac12 \approx 0.88629$; at
$\theta = 2.01$, $x^* = \tfrac{-1 + \sqrt{9.04}}{2} \approx 1.00333$ and $V(2.01) \approx 0.89323$. The difference
quotient is $\tfrac{0.89323 - 0.88629}{0.01} \approx 0.694$.

*Profit and price.* A price-taking firm's maximal profit is $\Pi(p) = \max_q\, pq - C(q)$. Envelope:
$\Pi'(p) = q^*(p)$: a one-unit price rise raises maximal profit by the quantity currently produced.

*Budget.* In the consumer example of
[[Listas/theory/math/M09-multivariable-optimization#Lagrange multipliers|Lagrange multipliers]], $V'(m) = \lambda = 0.1$.

*The auction form.* If a bidder of value $v$ chooses a bid $b$ to maximize $U(b, v) = (v - b)P(b)$, where $P(b)$
is the probability of winning with bid $b$, then the equilibrium payoff $U^*(v)$ satisfies
$U^{*\prime}(v) = \tfrac{\partial U}{\partial v} = P(b^*(v))$, the probability of winning. Integrating this relation is how
expected payoffs are pinned down without solving for the bid
([[Listas/theory/concepts/C21-auctions#Revenue equivalence and expected revenue|C21 · revenue equivalence]]).

**Recognize it when** the statement asks how a player's *equilibrium payoff* (not choice) changes
with a parameter, about a "value function", "maximal profit", "indirect utility", "information
rent", or the shadow value of a constraint.

**Common mistakes.**
- Adding the indirect effect $f_x x^{*\prime}$ back in (it is zero at an interior optimum).
- Applying the theorem at a non-optimal choice or at a corner where the FOC fails.
- Confusing $V'(\theta)$ (payoff) with $x^{*\prime}(\theta)$ (choice).

## Monotone transformations and increasing differences

**Statement.**
1. *Monotone transformations.* If $\varphi$ is strictly increasing on the range of $f$, then
   $\arg\max_x f(x) = \arg\max_x \varphi(f(x))$. In particular, maximizing $\ln f$ (when $f > 0$), $af + b$
   with $a > 0$, or $f + k(\theta)$ with $k$ independent of $x$ gives the same maximizer as maximizing $f$.
   The maximal *value* changes; the maximizer does not.
2. *Increasing differences.* $f(x, \theta)$ has *increasing differences* in $(x, \theta)$ if for all $x' > x$ the
   gain $f(x', \theta) - f(x, \theta)$ is non-decreasing in $\theta$ (strictly increasing: *strict* increasing
   differences). For smooth $f$ this holds iff $f_{x\theta} \ge 0$ everywhere.
3. *Topkis's monotonicity theorem (informal).* If $f$ has strict increasing differences, then every
   maximizer at a higher $\theta$ is at least as large as every maximizer at a lower $\theta$: $x^*(\theta)$ is
   non-decreasing. No differentiability, concavity or interior solution is needed; $x$ may range over a
   finite set.

**Intuition.** A strictly increasing transformation re-labels payoff levels without changing their
order, so the best option stays the best: this is why taking logs of a product, dropping a constant,
or rescaling payoffs is harmless for finding best responses. Increasing differences says that a
higher $\theta$ makes *going higher* more attractive; then the optimal choice cannot fall when $\theta$ rises.
It gives the comparative-statics conclusion of the
[[Listas/theory/math/M09-multivariable-optimization#Implicit differentiation and comparative statics|implicit-differentiation formula]]
without requiring smoothness or a unique interior optimum.

**Derivation.**

*Monotone transformations.*
1. Let $x^*$ maximize $f$: $f(x^*) \ge f(x)$ for all $x$.
2. $\varphi$ is increasing, so applying it preserves $\ge$: $\varphi(f(x^*)) \ge \varphi(f(x))$ for all $x$. So $x^*$
   maximizes $\varphi\circ f$.
3. Conversely, if $x^*$ maximizes $\varphi\circ f$ but $f(x) > f(x^*)$ for some $x$, strictness gives
   $\varphi(f(x)) > \varphi(f(x^*))$, a contradiction. So the two argmax sets coincide.

*Smooth characterization.* For $x' > x$, $f(x', \theta) - f(x, \theta) = \int_x^{x'} f_x(s, \theta)\,ds$
([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]]). Differentiating in
$\theta$ under the integral ([[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]) gives
$\int_x^{x'} f_{x\theta}(s, \theta)\,ds$, which is $\ge 0$ for all $x' > x$ iff $f_{x\theta} \ge 0$.

*Topkis, by revealed preference and contradiction.*
1. Take $\theta_H > \theta_L$, a maximizer $x_H$ at $\theta_H$ and a maximizer $x_L$ at $\theta_L$. Suppose, for contradiction
   ([[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10]]), that $x_H < x_L$.
2. Optimality at $\theta_L$: $f(x_L, \theta_L) - f(x_H, \theta_L) \ge 0$.
3. Optimality at $\theta_H$: $f(x_H, \theta_H) \ge f(x_L, \theta_H)$, i.e. $f(x_L, \theta_H) - f(x_H, \theta_H) \le 0$.
4. Strict increasing differences with $x_L > x_H$ and $\theta_H > \theta_L$:
   $f(x_L, \theta_H) - f(x_H, \theta_H) > f(x_L, \theta_L) - f(x_H, \theta_L)$.
5. Chain steps 3, 4 and 2: $0 \ge f(x_L, \theta_H) - f(x_H, \theta_H) > f(x_L, \theta_L) - f(x_H, \theta_L) \ge 0$, i.e. $0 > 0$.
   Contradiction; hence $x_H \ge x_L$.

**Generic illustration.**

*Logs of a product.* Maximize $f(x) = x^{0.3}(10 - x)^{0.7}$ on $(0, 10)$. Since $f > 0$ and $\ln$ is strictly
increasing, maximize $\ln f = 0.3\ln x + 0.7\ln(10 - x)$ instead
([[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08 · log rules]]). FOC:
$\tfrac{0.3}{x} - \tfrac{0.7}{10 - x} = 0$ (chain rule on $\ln(10 - x)$ gives $-\tfrac{1}{10-x}$). Cross-multiply:
$0.3(10 - x) = 0.7x$, so $3 = x$. Differentiating the product directly would need the product and chain
rules on fractional powers and give the same point.

*Topkis on a finite set.* A firm picks a capacity $x \in \{0, 1, 2\}$ with costs $c(0) = 0$, $c(1) = 3$, $c(2) = 8$
and revenue $\theta x$, so $f(x, \theta) = \theta x - c(x)$. Here $f(x', \theta) - f(x, \theta) = \theta(x' - x) - (c(x') - c(x))$ is
strictly increasing in $\theta$ for $x' > x$: strict increasing differences. Topkis says capacity is
non-decreasing in $\theta$, and indeed: $1$ beats $0$ iff $\theta > 3$; $2$ beats $1$ iff $\theta > 5$; $2$ beats $0$ iff
$\theta > 4$. So $x^* = 0$ for $\theta < 3$, $x^* = 1$ for $3 < \theta < 5$, $x^* = 2$ for $\theta > 5$. No derivative in $x$ exists.

**Recognize it when** a payoff is a product of powers or probabilities (take logs), payoffs are
rescaled or shifted (best responses unchanged), or the statement asks "is the optimal choice
increasing in the type / the parameter / the other player's action" in a setting that is discrete,
kinked, or not concave; also behind "higher types bid more", "more able workers choose more
education", and strategic complements ([[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06]]).

**Common mistakes.**
- Transforming by a function that is not increasing on the relevant range (squaring a payoff that
  can be negative, taking $\ln$ of a payoff that can be zero).
- Claiming the maximal *value* is unchanged by the transformation.
- Reading "increasing differences" as "$f$ increasing in $\theta$"; it concerns the *gain from a higher $x$*.

## Separable differential equations

**Statement.** A first-order differential equation is *separable* if it has the form

$$\frac{dy}{dx} = g(x)\,h(y).$$

Where $h(y) \neq 0$, every solution satisfies

$$\int \frac{dy}{h(y)} = \int g(x)\,dx + C,$$

i.e. $H(y) = G(x) + C$ with $H' = 1/h$ and $G' = g$. The constant $C$ is fixed by an *initial condition*
$y(x_0) = y_0$: $C = H(y_0) - G(x_0)$. Separately, every $y_0$ with $h(y_0) = 0$ gives a constant solution
$y(x) \equiv y_0$.

*A related trick for linear equations.* An equation $y' + p(x)y = q(x)$ is not separable in general,
but multiplying by a suitable factor $\mu(x)$ (with $\mu' = p\mu$) turns the left side into a product-rule
derivative: $(\mu y)' = \mu q$, which is integrated directly. Recognize $\mu y' + \mu' y$ as $(\mu y)'$
([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01 · product rule]]).

**Intuition.** A differential equation tells you the slope of an unknown function at every point. When
the slope factors into "a part in $x$" times "a part in $y$", divide the $y$-part over and both sides
become derivatives of something: integrate each, and the unknown function is pinned down up to one
constant. The initial condition, often a boundary type whose behaviour is known (the lowest type bids
its value, the lowest type gets zero rent), fixes that constant.

**Derivation.**
1. Let $y(x)$ be a solution on an interval where $h(y(x)) \neq 0$. Divide the equation by $h(y(x))$:
   $\tfrac{y'(x)}{h(y(x))} = g(x)$.
2. Let $H$ be an antiderivative of $1/h$ (so $H'(y) = 1/h(y)$) and $G$ one of $g$
   ([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]]).
3. By the [[Listas/theory/math/M01-derivatives#Chain rule|chain rule]], $\tfrac{d}{dx}H(y(x)) = H'(y(x))\,y'(x) = \tfrac{y'(x)}{h(y(x))} = g(x) = G'(x)$.
4. So $\tfrac{d}{dx}\big[H(y(x)) - G(x)\big] = 0$ on the interval. A function with zero derivative on an
   interval is constant (mean value theorem, [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02, step 1]]):
   $H(y(x)) - G(x) = C$.
5. Solve $H(y) = G(x) + C$ for $y$ when possible, and set $C$ from the initial condition.
6. *Linear trick.* With $\mu' = p\mu$: $(\mu y)' = \mu y' + \mu' y = \mu(y' + p y) = \mu q$ (product rule, then the
   equation). Integrate: $\mu y = \int \mu q\,dx + C$. (Finding $\mu$ is itself separable:
   $\mu'/\mu = p$ gives $\ln\mu = \int p\,dx$.)

**Generic illustration.**

*Constant growth.* $\tfrac{dy}{dt} = k y$ with $y(0) = y_0 > 0$. Separate: $\tfrac{dy}{y} = k\,dt$. Integrate:
$\ln y = kt + C$ (using $(\ln y)' = 1/y$, [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08]]).
Exponentiate: $y = e^C e^{kt}$. Initial condition: $y_0 = e^C$. So $y(t) = y_0 e^{kt}$. Check:
$y' = y_0 k e^{kt} = ky$. (With $k = -r$ this is continuous discounting.)

*Constant-elasticity demand.* Suppose demand satisfies $\tfrac{dq}{dp} = -\varepsilon\,\tfrac{q}{p}$ for $p > 0$ (the
elasticity $-\tfrac{p}{q}\tfrac{dq}{dp}$ equals the constant $\varepsilon > 0$), with $q(1) = 100$.
- Separate: $\tfrac{dq}{q} = -\varepsilon\,\tfrac{dp}{p}$, here $g(p) = -\varepsilon/p$ and $h(q) = q$.
- Integrate: $\ln q = -\varepsilon\ln p + C$.
- Exponentiate: $q = e^C p^{-\varepsilon}$ (power rule for logs: $-\varepsilon\ln p = \ln p^{-\varepsilon}$).
- Initial condition: $q(1) = e^C = 100$. So $q(p) = 100\,p^{-\varepsilon}$.
- Check: $q'(p) = -100\varepsilon p^{-\varepsilon - 1} = -\varepsilon\,\tfrac{100p^{-\varepsilon}}{p} = -\varepsilon\,\tfrac{q}{p}$.

*The linear trick.* $y' + \tfrac{y}{x} = 2$ for $x > 0$, with $y(1) = 3$. Here $p(x) = 1/x$, and $\mu(x) = x$ works
($\mu' = 1 = \tfrac1x\cdot x$). Multiply by $x$: $xy' + y = 2x$, i.e. $(xy)' = 2x$. Integrate: $xy = x^2 + C$. At
$x = 1$: $3 = 1 + C$, $C = 2$. So $y = x + \tfrac2x$. Check: $y' = 1 - \tfrac{2}{x^2}$ and
$y' + \tfrac yx = 1 - \tfrac2{x^2} + 1 + \tfrac2{x^2} = 2$.

**Recognize it when** an optimality condition must hold at every type and involves the derivative
of the unknown strategy (a bid function, a schedule of qualities or transfers), when a rate of change
is proportional to the level (growth, discounting, constant elasticity), or when the statement says
"the derivative of ... satisfies" with a boundary condition at the lowest type
([[Listas/theory/concepts/C21-auctions#The bid function as a differential equation|C21 · the bid function]]).

**Common mistakes.**
- Forgetting the constant of integration, or fixing it before integrating.
- Dropping the constant solutions where $h(y) = 0$.
- Writing $\ln q$ where $q$ can be negative (use $\ln|q|$), or exponentiating $\ln y = kt + C$ as
  $y = e^{kt} + C$ instead of $e^C e^{kt}$.
- Treating a linear equation $y' + p y = q$ as separable when $q \neq 0$ depends on $x$.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Several first-order conditions at once

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]]

### Second-order conditions with the Hessian

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]

### Lagrange multipliers

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]

### Implicit differentiation and comparative statics

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]

### Envelope theorem

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]

### Monotone transformations and increasing differences

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]]

### Separable differential equations

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
<!-- used-in:end -->
