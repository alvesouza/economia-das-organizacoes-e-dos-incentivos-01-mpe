---
tags: [theory, math]
date: 2026-12-05
---

# Derivatives from scratch

A derivative measures how fast a function changes when its argument moves a little: marginal
revenue, marginal cost, the gain from one more unit of effort. Every best response in a game with
continuous choices (quantities, prices, contributions, bids) is found by setting a derivative to
zero, so any question that says "choose $q \ge 0$", "choose a price", "how much effort" or "how does
the payoff change when..." runs through this note. It builds each rule from the definition, so that
the optimization note ([[Listas/theory/math/M02-optimization#First-order condition|M02]]) and every
concept note can cite a rule instead of asking you to trust it.

**Prerequisites:** none; this is the floor. Next: [[Listas/theory/math/M02-optimization#First-order condition|M02 · first-order condition]].
**Lecture notes:** [[Notas/L01/L01-07-cournot-iesds|L01 Cournot by IESDS]] · [[Notas/L02/L02-03-cournot|L02 Cournot]] · [[Notas/L02/L02-05-commons|L02 commons]] · [[Notas/L03/L03-07-stackelberg|L03 Stackelberg]].
**Books:** Tadelis, Ch. 19 Mathematical Appendix, §19.2 Functions (p. 371) and §19.3 Calculus and Optimization (p. 373) · Gibbons §1.2.A Cournot Model of Duopoly (p. 14), where the derivative of a profit function first does game-theoretic work.

## The derivative as a slope

**Statement.** Let $f$ be a real function defined on an open interval that contains the point $x$.
For a number $h \neq 0$, the *difference quotient*

$$\frac{f(x+h)-f(x)}{h}$$

is the slope of the straight line (the *secant*) through the points $(x, f(x))$ and $(x+h, f(x+h))$.
The *derivative* of $f$ at $x$ is the limit of that slope as the second point slides onto the first:

$$f'(x) \;=\; \frac{df}{dx}(x) \;=\; \lim_{h\to 0}\frac{f(x+h)-f(x)}{h},$$

provided the limit exists and is the same whether $h$ approaches $0$ from above ($h>0$) or from
below ($h<0$). When it exists, $f$ is *differentiable* at $x$, and $f'(x)$ is the slope of the
*tangent line* $y = f(x) + f'(x)(t-x)$ at that point.

**Intuition.** Over a small step $h$, the change in $f$ is approximately $f'(x)\,h$. Economists call
$f'(x)$ the *marginal* value: marginal revenue is the extra revenue per extra unit sold when the
unit is tiny. A positive derivative says "moving right raises $f$", a negative one says "moving right
lowers $f$", and a zero derivative says "to first order, a small move changes nothing", which is
why maxima sit where the derivative is zero.

**Derivation.** Three facts follow straight from the definition.

1. *Why you cannot plug in $h=0$.* At $h = 0$ the quotient reads $\tfrac{f(x)-f(x)}{0} = \tfrac{0}{0}$,
   which is undefined. The recipe is always: expand $f(x+h)$, cancel what cancels, divide by $h$
   while $h \neq 0$, and only then let $h \to 0$.
2. *The derivative of $f(x) = x$.* Difference quotient: $\tfrac{(x+h)-x}{h} = \tfrac{h}{h} = 1$ for every
   $h \neq 0$; the limit is $1$. A line of slope one has slope one everywhere.
3. *The derivative of $f(x) = x^2$.*
   - Expand the square: $(x+h)^2 = x^2 + 2xh + h^2$.
   - Subtract $f(x)$: $(x+h)^2 - x^2 = 2xh + h^2$.
   - Divide by $h \ne 0$: $\tfrac{2xh + h^2}{h} = 2x + h$.
   - Let $h \to 0$: $2x + h \to 2x$. So $(x^2)' = 2x$.
4. *A kink has no derivative.* Take $f(x) = |x|$ at $x = 0$. For $h > 0$: $\tfrac{|h| - 0}{h} = 1$.
   For $h < 0$: $\tfrac{|h|}{h} = \tfrac{-h}{h} = -1$. The one-sided limits differ ($+1$ versus $-1$), so
   $f'(0)$ does not exist. Payoffs built from $\max\{\cdot\}$, $\min\{\cdot\}$ or "the lower price
   takes the market" have such kinks; at a kink you compare one-sided slopes instead
   ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · kinked functions]]).
5. *Differentiable implies continuous.* Write $f(x+h) - f(x) = \tfrac{f(x+h)-f(x)}{h}\cdot h$. As
   $h \to 0$ the first factor tends to $f'(x)$ and the second to $0$, so the product tends to
   $f'(x)\cdot 0 = 0$: $f(x+h) \to f(x)$. This fact is used in the product and chain rules below.

**Generic illustration.** A firm's revenue from selling $q$ units is $R(q) = 30q - q^2$. Marginal
revenue from the definition:

- $R(q+h) = 30(q+h) - (q+h)^2 = 30q + 30h - q^2 - 2qh - h^2$ (expand both terms).
- $R(q+h) - R(q) = 30h - 2qh - h^2$ (the $30q$ and $-q^2$ cancel).
- Divide by $h \neq 0$: $30 - 2q - h$.
- Let $h \to 0$: $R'(q) = 30 - 2q$.

Numerical check at $q = 10$: $R(10) = 300 - 100 = 200$ and $R(10.1) = 303 - 102.01 = 200.99$; the
secant slope is $0.99/0.1 = 9.9$, close to $R'(10) = 30 - 20 = 10$, and closer still for smaller
steps. Note that *average* revenue $R(10)/10 = 20$ is a different object from *marginal* revenue $10$.

**Recognize it when** the statement asks for a "marginal" anything, "the effect of a small increase
in", "the rate at which payoff changes", the slope of a curve, or when you must decide whether a
player gains by moving a continuous choice up or down.

**Common mistakes.**
- Setting $h = 0$ before simplifying, which produces $0/0$.
- Confusing average ($R(q)/q$) with marginal ($R'(q)$) values.
- Differentiating through a kink (a $\min$, a $\max$, a tie rule) as if the function were smooth.

## Power constant and sum rules

**Statement.** For a constant $c$, functions $f, g$ differentiable at $x$, and a positive integer $n$:

| Rule | Formula |
|---|---|
| Constant | $(c)' = 0$ |
| Power | $(x^n)' = n\,x^{n-1}$ |
| Constant multiple | $(c\,f)' = c\,f'$ |
| Sum | $(f+g)' = f' + g'$ |

The power rule also holds for any real exponent $r$ when $x > 0$: $(x^r)' = r\,x^{r-1}$; in
particular $(\sqrt{x})' = (x^{1/2})' = \tfrac{1}{2\sqrt{x}}$ and $(1/x)' = (x^{-1})' = -x^{-2}$. Two
further derivatives used with utilities and probabilities: $(e^x)' = e^x$ and $(\ln x)' = 1/x$ for
$x > 0$ (the second is derived in [[Listas/theory/math/M01-derivatives#Chain rule|Chain rule]]).

**Intuition.** A constant does not move, so its slope is zero (a fixed cost does not affect marginal
cost). Scaling a function scales every slope by the same factor. When two functions are added,
their changes add. The power rule says each of the $n$ factors in $x\cdot x\cdots x$ contributes one
"copy" of the change.

**Derivation.**

1. *Constant.* $\tfrac{c - c}{h} = \tfrac{0}{h} = 0$ for every $h \neq 0$, so the limit is $0$.
2. *Power, positive integer $n$.* Expand $(x+h)^n$ by multiplying out the $n$ factors
   $(x+h)(x+h)\cdots(x+h)$: each term picks $x$ or $h$ from each factor.
   - Picking $x$ from all $n$ factors gives $x^n$ (one way).
   - Picking $h$ from exactly one factor and $x$ from the others gives $x^{n-1}h$, and there are $n$
     choices for which factor supplies the $h$: total $n\,x^{n-1}h$.
   - Every other term has at least two factors of $h$, so it has the form (number)$\cdot x^{n-k}h^k$
     with $k \ge 2$.

   Hence $(x+h)^n = x^n + n x^{n-1}h + h^2\cdot P(x,h)$, where $P(x,h)$ is a polynomial (the binomial
   theorem: $P = \binom{n}{2}x^{n-2} + \binom{n}{3}x^{n-3}h + \dots + h^{n-2}$).
   - Subtract $x^n$: $(x+h)^n - x^n = n x^{n-1}h + h^2 P(x,h)$.
   - Divide by $h \ne 0$: $n x^{n-1} + h\,P(x,h)$.
   - Let $h \to 0$: $P(x,h)$ stays bounded (it is a polynomial), so $h\,P(x,h) \to 0$, leaving $n x^{n-1}$.
3. *Square root, from the definition.* Multiply numerator and denominator by the conjugate
   $\sqrt{x+h} + \sqrt{x}$:
   $$\frac{\sqrt{x+h}-\sqrt{x}}{h} = \frac{(\sqrt{x+h}-\sqrt{x})(\sqrt{x+h}+\sqrt{x})}{h(\sqrt{x+h}+\sqrt{x})} = \frac{(x+h) - x}{h(\sqrt{x+h}+\sqrt{x})} = \frac{1}{\sqrt{x+h}+\sqrt{x}},$$
   using $(a-b)(a+b) = a^2 - b^2$. As $h \to 0$ this tends to $\tfrac{1}{2\sqrt x}$, which is
   $\tfrac12 x^{-1/2}$: the power rule with $r = \tfrac12$.
4. *Constant multiple.* $\tfrac{c f(x+h) - c f(x)}{h} = c\cdot\tfrac{f(x+h)-f(x)}{h}$ (factor out $c$);
   the limit of a constant times something is the constant times the limit: $c f'(x)$.
5. *Sum.* $\tfrac{[f(x+h)+g(x+h)] - [f(x)+g(x)]}{h} = \tfrac{f(x+h)-f(x)}{h} + \tfrac{g(x+h)-g(x)}{h}$
   (regroup); the limit of a sum is the sum of the limits: $f'(x) + g'(x)$.
6. *Polynomials.* Combining 1, 2, 4 and 5, any polynomial is differentiated term by term:
   $(a_0 + a_1x + a_2x^2 + \dots + a_nx^n)' = a_1 + 2a_2x + \dots + n a_n x^{n-1}$.
7. *Exponential.* The number $e \approx 2.718$ is defined as the base whose exponential has slope
   $1$ at zero: $\lim_{h\to0}\tfrac{e^h - 1}{h} = 1$. Then
   $\tfrac{e^{x+h} - e^x}{h} = e^x\cdot\tfrac{e^h - 1}{h}$ (factor $e^{x+h} = e^x e^h$) $\to e^x\cdot 1$.

**Generic illustration.** A firm's profit is $\pi(q) = 40q - 2q^2 - 6q - 50$ (revenue $40q - 2q^2$,
variable cost $6q$, fixed cost $50$). Term by term:

- $(40q)' = 40\cdot(q)' = 40$ (constant multiple, power rule with $n=1$);
- $(-2q^2)' = -2\cdot 2q = -4q$ (constant multiple, power rule with $n=2$);
- $(-6q)' = -6$;
- $(-50)' = 0$ (constant rule: the fixed cost has no marginal effect).

Sum rule: $\pi'(q) = 40 - 4q - 6 = 34 - 4q$. A cost function $C(q) = \tfrac13 q^3 + 2\sqrt q$ has
marginal cost $C'(q) = \tfrac13\cdot 3q^2 + 2\cdot\tfrac{1}{2\sqrt q} = q^2 + \tfrac{1}{\sqrt q}$.

**Recognize it when** a payoff is a polynomial in the choice variable (linear demand times quantity,
quadratic effort costs, linear-quadratic utilities), or contains roots and powers of the choice.

**Common mistakes.**
- Forgetting to lower the exponent: $(q^3)' = 3q^2$, not $3q^3$.
- Applying the power rule to an exponential: $\delta^t$ as a function of $t$ is *not* $x^n$; its
  derivative in $t$ is $\delta^t\ln\delta$ (see the chain rule), and in repeated games $t$ is an
  integer anyway, so sums ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]), not derivatives, handle it.
- Concluding that fixed costs are irrelevant everywhere: they drop out of the derivative, but not
  out of the decision to participate ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).

## Product and quotient rules

**Statement.** If $f$ and $g$ are differentiable at $x$, then

$$(f g)'(x) = f'(x)\,g(x) + f(x)\,g'(x), \qquad \left(\frac{f}{g}\right)'(x) = \frac{f'(x)\,g(x) - f(x)\,g'(x)}{g(x)^2}\quad\text{if } g(x) \neq 0.$$

**Intuition.** When both factors of a product move, the product changes because the first factor
moves (holding the second) plus because the second moves (holding the first). Revenue $p\cdot D(p)$
is the standard case: a higher price earns more on the units still sold but loses the units no
longer sold.

**Derivation.**

*Product rule.*
1. Add and subtract the same term $f(x+h)g(x)$ in the numerator (this changes nothing):
   $$f(x+h)g(x+h) - f(x)g(x) = f(x+h)\,[g(x+h) - g(x)] + g(x)\,[f(x+h) - f(x)].$$
2. Divide by $h \neq 0$:
   $$\frac{f(x+h)g(x+h) - f(x)g(x)}{h} = f(x+h)\,\frac{g(x+h)-g(x)}{h} + g(x)\,\frac{f(x+h)-f(x)}{h}.$$
3. Let $h \to 0$: $f(x+h) \to f(x)$ because differentiable functions are continuous
   ([[Listas/theory/math/M01-derivatives#The derivative as a slope|the derivative as a slope]], fact 5);
   the two quotients tend to $g'(x)$ and $f'(x)$. Result: $f(x)g'(x) + g(x)f'(x)$.

*Quotient rule.* Let $Q = f/g$, so $f = Q\cdot g$.
1. Differentiate both sides with the product rule: $f' = Q' g + Q g'$.
2. Solve for $Q'$: subtract $Q g'$ and divide by $g \neq 0$: $Q' = \tfrac{f' - Q g'}{g}$.
3. Substitute $Q = f/g$: $Q' = \tfrac{f' - (f/g)g'}{g}$; multiply numerator and denominator by $g$:
   $Q' = \tfrac{f'g - f g'}{g^2}$.

(Step 1 uses that $Q$ is differentiable, which holds where $g \ne 0$; a direct difference-quotient
proof gives the same formula.)

**Generic illustration.**

*Revenue as price times demand.* Demand is $D(p) = 120 - 3p$, revenue $R(p) = p\,D(p)$. Product rule
with $f(p) = p$, $g(p) = D(p)$: $R'(p) = 1\cdot(120 - 3p) + p\cdot(-3) = 120 - 6p$. The first term is
the gain on inframarginal units, the second the loss from units that drop out. Check by expanding
first: $R(p) = 120p - 3p^2$, so $R'(p) = 120 - 6p$ (same answer).

*Average cost.* $C(q) = 16 + q^2$, average cost $AC(q) = C(q)/q$. Quotient rule with $f = 16 + q^2$,
$g = q$: $AC'(q) = \tfrac{2q\cdot q - (16 + q^2)\cdot 1}{q^2} = \tfrac{q^2 - 16}{q^2}$, which is negative
for $q < 4$, zero at $q = 4$, positive for $q > 4$.

*A contest share.* Player 1's share of a prize when the efforts are $x > 0$ and $y > 0$ is
$s(x) = \tfrac{x}{x+y}$ (with $y$ held fixed). Quotient rule: $s'(x) = \tfrac{1\cdot(x+y) - x\cdot 1}{(x+y)^2} = \tfrac{y}{(x+y)^2} > 0$.

**Recognize it when** the payoff is a product of two things that both depend on the choice (price
times demand at that price, probability of winning times the surplus from winning, quantity times
the price that quantity induces), or a ratio (average cost, market share, a posterior written as a
fraction of a choice variable).

**Common mistakes.**
- Writing $(fg)' = f'g'$.
- Reversing the numerator of the quotient rule ($fg' - f'g$ has the wrong sign) or forgetting the square in the denominator.
- Missing that the "surplus from winning" $(v - b)$ also depends on the bid $b$, so both factors move.

## Chain rule

**Statement.** If $g$ is differentiable at $x$ and $f$ is differentiable at $g(x)$, the composite
$k(x) = f(g(x))$ is differentiable at $x$ and

$$k'(x) = f'\big(g(x)\big)\cdot g'(x).$$

In Leibniz notation, with $u = g(x)$: $\tfrac{dk}{dx} = \tfrac{df}{du}\cdot\tfrac{du}{dx}$.

**Intuition.** A small change $h$ in $x$ moves the inner variable by about $g'(x)h$; that move is
amplified by the outer function at rate $f'(g(x))$. Rates of change multiply along a chain.

**Derivation.**
1. Fix $x$ and define, for every number $k$, the auxiliary function
   $$\varphi(k) = \begin{cases}\dfrac{f(g(x)+k) - f(g(x))}{k} & k \neq 0,\\[2mm] f'(g(x)) & k = 0.\end{cases}$$
   By the definition of $f'(g(x))$, $\varphi(k) \to f'(g(x)) = \varphi(0)$ as $k \to 0$: $\varphi$ is continuous at $0$.
2. For every $k$ (including $k = 0$, where both sides are $0$): $f(g(x)+k) - f(g(x)) = \varphi(k)\cdot k$.
   Multiply the first line of the definition by $k$.
3. Set $k = \Delta g(h) = g(x+h) - g(x)$. Then $g(x)+k = g(x+h)$, so
   $$f(g(x+h)) - f(g(x)) = \varphi(\Delta g(h))\cdot \Delta g(h).$$
4. Divide by $h \neq 0$: $\tfrac{f(g(x+h)) - f(g(x))}{h} = \varphi(\Delta g(h))\cdot\tfrac{g(x+h)-g(x)}{h}$.
5. Let $h\to0$: $\Delta g(h) \to 0$ (continuity of $g$), so $\varphi(\Delta g(h)) \to \varphi(0) = f'(g(x))$
   (continuity of $\varphi$ at $0$); the last factor tends to $g'(x)$. The product tends to $f'(g(x))\,g'(x)$.

(The auxiliary $\varphi$ avoids dividing by $\Delta g(h)$, which can be zero.)

*Consequences.*
- *Power of a linear function:* $\big((a + bx)^n\big)' = n(a+bx)^{n-1}\cdot b$ (outer $u^n$, inner $a + bx$).
- *Logarithm:* $\ln x$ is defined by $e^{\ln x} = x$ for $x > 0$. Differentiate both sides: left side by
  the chain rule (outer $e^u$, inner $\ln x$) gives $e^{\ln x}\cdot(\ln x)' = x\,(\ln x)'$; right side
  gives $1$. So $(\ln x)' = 1/x$.
- *Exponential with another base:* $a^x = e^{x\ln a}$, so $(a^x)' = e^{x\ln a}\cdot\ln a = a^x\ln a$.
- *Logs of a positive payoff:* $(\ln \pi(q))' = \pi'(q)/\pi(q)$. Where $\pi > 0$ this is zero exactly
  where $\pi' = 0$, so maximizing $\ln\pi$ or $\pi$ gives the same choice (a strictly increasing
  transformation keeps the argmax).

**Generic illustration.**

- $\tfrac{d}{dx}(5 + 3x)^4 = 4(5+3x)^3\cdot 3 = 12(5+3x)^3$.
- A cost $C(q) = \sqrt{1 + q^2}$: outer $\sqrt u$ with derivative $\tfrac{1}{2\sqrt u}$, inner $1 + q^2$
  with derivative $2q$; so $C'(q) = \tfrac{2q}{2\sqrt{1+q^2}} = \tfrac{q}{\sqrt{1+q^2}}$.
- Market price depends on total output: $P(Q)$ with $Q = q_1 + q_2$. As a function of $q_1$ alone
  (with $q_2$ fixed), $\tfrac{d}{dq_1}P(q_1 + q_2) = P'(Q)\cdot\tfrac{dQ}{dq_1} = P'(Q)\cdot 1$. If instead
  $q_2$ reacts to $q_1$ through a rule $q_2 = R(q_1)$ (a follower), then $\tfrac{dQ}{dq_1} = 1 + R'(q_1)$
  and the derivative becomes $P'(Q)\,(1 + R'(q_1))$. Whether the other choice is fixed or reacts is
  exactly the difference between simultaneous and sequential games
  ([[Listas/theory/math/M01-derivatives#Partial derivatives|Partial derivatives]], total derivative).

**Recognize it when** a payoff is a function of an expression that contains the choice: utility of
wealth that depends on effort, price of total output, a probability raised to a power
($F(b)^{n-1}$ in auctions, [[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|M07]]),
a square root of a sum of contributions, or when another player's choice reacts to yours.

**Common mistakes.**
- Forgetting the inner derivative: $\tfrac{d}{dx}(5+3x)^4 \neq 4(5+3x)^3$.
- Treating a rival's quantity as reacting when the game is simultaneous (it is held fixed), or as
  fixed when the rival moves after observing you (it reacts).

## Partial derivatives

**Statement.** Let $f(x_1, \dots, x_n)$ depend on several variables. The *partial derivative* of $f$
with respect to $x_i$ is the ordinary derivative in $x_i$ with every other variable held constant:

$$\frac{\partial f}{\partial x_i}(x) = \lim_{h\to 0}\frac{f(x_1,\dots,x_i + h,\dots,x_n) - f(x_1,\dots,x_i,\dots,x_n)}{h}.$$

Notation: $\partial f/\partial x_i$, $f_i$ or $\partial_i f$. Second partials:
$\tfrac{\partial^2 f}{\partial x_i^2}$ (own) and $\tfrac{\partial^2 f}{\partial x_j\,\partial x_i} = \tfrac{\partial}{\partial x_j}\big(\tfrac{\partial f}{\partial x_i}\big)$
(cross). When the second partials are continuous, the order does not matter:
$\tfrac{\partial^2 f}{\partial x_j\partial x_i} = \tfrac{\partial^2 f}{\partial x_i\partial x_j}$ (Young's theorem).

*Total derivative.* If the other variables themselves depend on $x_i$, say $x_j = r_j(x_i)$, then the
full effect of $x_i$ on $f$ is

$$\frac{d}{dx_i} f\big(x_i, r(x_i)\big) = \frac{\partial f}{\partial x_i} + \sum_{j\neq i}\frac{\partial f}{\partial x_j}\cdot r_j'(x_i).$$

**Intuition.** In a game, player $i$'s payoff depends on everyone's choices, but $i$ controls only
$x_i$. The partial derivative answers "what happens to my payoff if I move my own choice a little
while the others stay put?", which is exactly the question a best response asks
([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]). The
cross partial answers "does the other player's choice make my own move more or less valuable?".

**Derivation.**
1. Holding $x_j$ ($j \ne i$) fixed turns $f$ into a function of the single variable $x_i$; the
   partial derivative is the one-variable derivative of that function. Hence every rule above
   (power, sum, product, quotient, chain) applies unchanged, with the other variables treated as
   constants.
2. In particular, a term that does not contain $x_i$ is a constant: its partial with respect to $x_i$
   is $0$ (constant rule). A term $c\,x_i x_j$ is a constant $c x_j$ times $x_i$: its partial is $c\,x_j$
   (constant multiple and power rule with $n = 1$).
3. *Total derivative, two variables.* Let $k(x_1) = f(x_1, r(x_1))$. Moving $x_1$ by $h$ changes $f$
   through its first argument (rate $\partial f/\partial x_1$) and through its second, which moves by
   about $r'(x_1)h$ (rate $\partial f/\partial x_2$). For a differentiable $f$ the two effects add:
   $k'(x_1) = f_1 + f_2\,r'(x_1)$. This is the multivariable chain rule; for a linear-quadratic $f$ you
   can verify it by substituting $r$ and differentiating directly.

**Generic illustration.**

*A linear-demand oligopoly profit, symbolically.* With inverse demand $P = a - b(q_1 + q_2)$ and unit
cost $c$, firm 1's profit is
$$\pi_1(q_1,q_2) = \big(a - b(q_1 + q_2)\big)q_1 - c q_1 = a q_1 - b q_1^2 - b q_1 q_2 - c q_1 \quad\text{(expand)}.$$
- $\tfrac{\partial \pi_1}{\partial q_1} = a - 2b q_1 - b q_2 - c$ (term by term: $aq_1 \to a$; $-bq_1^2 \to -2bq_1$; $-bq_1q_2 \to -bq_2$, $q_2$ a constant; $-cq_1 \to -c$).
- $\tfrac{\partial \pi_1}{\partial q_2} = -b q_1$ (only the cross term contains $q_2$).
- $\tfrac{\partial^2 \pi_1}{\partial q_1^2} = -2b$ and $\tfrac{\partial^2 \pi_1}{\partial q_2\,\partial q_1} = -b$.

*A public-good payoff.* $u_1(x_1, x_2) = 4\sqrt{x_1 + x_2} - x_1$. Chain rule in $x_1$ with $x_2$ fixed
(inner $x_1 + x_2$ has partial $1$): $\tfrac{\partial u_1}{\partial x_1} = \tfrac{4}{2\sqrt{x_1 + x_2}} - 1 = \tfrac{2}{\sqrt{x_1+x_2}} - 1$.
Cross partial: $\tfrac{\partial}{\partial x_2}\big(2(x_1+x_2)^{-1/2}\big) = -(x_1 + x_2)^{-3/2} < 0$.

*Total derivative when the rival reacts.* In the oligopoly above, suppose firm 2 chooses after
seeing $q_1$, according to a rule $q_2 = r(q_1)$ with $r'(q_1) = -\tfrac12$. Then
$\tfrac{d}{dq_1}\pi_1(q_1, r(q_1)) = (a - 2bq_1 - b\,r(q_1) - c) + (-b q_1)\big(-\tfrac12\big)$:
the partial in $q_1$ plus the effect transmitted through the rival's reaction.

**Recognize it when** a payoff depends on several players' choices and you must find how it moves
with one of them, when the statement says "taking the others' choices as given", or when it asks
whether choices are strategic complements or substitutes (sign of the cross partial).

**Common mistakes.**
- Treating the other player's choice as zero instead of as a constant: $\partial(q_1q_2)/\partial q_1 = q_2$, not $0$ or $1$.
- Imposing symmetry ($q_1 = q_2 = q$) *before* differentiating: $\tfrac{d}{dq}(a - 2bq)q$ is not the
  partial derivative of firm 1's profit, because it moves both firms' output at once.
- Using the total derivative in a simultaneous game (the rival does not react) or the partial
  derivative in a sequential one (the follower does react).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### The derivative as a slope

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]

### Power constant and sum rules

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#3. Muñoz-Garcia Ex. 18|3. Muñoz-Garcia Ex. 18]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]]

### Product and quotient rules

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 7|Question 7]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 12|Question 12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 9|Question 9]]

### Chain rule

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 9|Question 9]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Partial derivatives

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]
<!-- used-in:end -->
