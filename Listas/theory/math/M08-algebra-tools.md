---
tags: [theory, math]
date: 2026-12-05
---

# Quadratics, logarithms, limits and recursions

The solutions keep reaching for a handful of algebra tools that sit between "solve a linear
equation" and "take a derivative": a threshold that solves a quadratic, the range of a parameter
where a quadratic is negative, the number of periods $T$ after which a discounted payoff falls below
a bound, what happens to an equilibrium as the number of firms grows or as the time between offers
shrinks, a recursion that links round $k$ of a game to round $k+1$, a majority that must be a whole
number of voters, the existence of a type who is exactly indifferent, and an unknown strategy pinned
down by guessing its shape. This note builds each of these tools from its definition, so that the
concept notes can cite a step instead of asking you to trust it.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#The derivative as a slope|M01 · the derivative as a slope]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules for inequalities]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]].
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 Cournot]] (the many-firm limit) · [[Notas/L02/L02-09-existence|L02 existence]] · [[Notas/L04/L04-06-finite-alternating-offers|L04 finite alternating offers]] · [[Notas/L04/L04-07-rubinstein-infinite-horizon|L04 Rubinstein]] · [[Notas/L04/L04-08-legislative-bargaining|L04 legislative bargaining]] · [[Notas/L05/L05-05-critical-discount-factor|L05 critical discount factor]] · [[Notas/L07/L07-04-threshold-strategies-purification|L07 threshold strategies]] · [[Notas/L07/L07-07-first-price-dutch|L07 first-price and Dutch]].
**Books:** Tadelis, Ch. 19 Mathematical Appendix: §19.1 Sets and Sequences (p. 369), §19.2 Functions (p. 371), §19.3 Calculus and Optimization (p. 373) · Tadelis §11.2 Finitely Many Rounds of Bargaining (p. 224) and §11.3 The Infinite-Horizon Game (p. 228) for recursions and limits · Tadelis §6.4 Nash's Existence Theorem (p. 117) for continuity arguments · Gibbons §3.2.B An Auction (p. 155), where a linear strategy is guessed and its coefficients matched.

## Quadratic equations and the quadratic formula

**Statement.** Let $a, b, c$ be real numbers with $a \neq 0$. The equation

$$a x^2 + b x + c = 0$$

has real solutions if and only if its *discriminant* $D = b^2 - 4ac$ is non-negative, and then they are

$$x = \frac{-b \pm \sqrt{D}}{2a} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$

If $D > 0$ there are two distinct roots $r_1 < r_2$ (when $a>0$, $r_1$ takes the minus sign); if
$D = 0$ there is one (double) root $-b/(2a)$; if $D < 0$ there is none. Whenever the roots exist,
the polynomial factors as $a x^2 + bx + c = a(x - r_1)(x - r_2)$, and

$$r_1 + r_2 = -\frac{b}{a}, \qquad r_1 r_2 = \frac{c}{a} \qquad \text{(Vieta's formulas).}$$

**Intuition.** A quadratic is a parabola. Shifting the variable to the vertex turns it into
"a constant plus a multiple of a square", and a square can be undone by a square root, which is
why the formula contains $\pm\sqrt{\cdot}$: two points sit symmetrically around the vertex
$-b/(2a)$, at distance $\sqrt{D}/(2|a|)$ on each side. The discriminant says whether the parabola
reaches the axis at all.

**Derivation (completing the square).**
1. Divide both sides by $a \neq 0$: $x^2 + \tfrac{b}{a}x + \tfrac{c}{a} = 0$.
2. Subtract $\tfrac{c}{a}$ from both sides: $x^2 + \tfrac{b}{a}x = -\tfrac{c}{a}$.
3. Add $\big(\tfrac{b}{2a}\big)^2$ to both sides. The left side becomes a perfect square, because
   $\big(x + \tfrac{b}{2a}\big)^2 = x^2 + 2\cdot\tfrac{b}{2a}x + \tfrac{b^2}{4a^2} = x^2 + \tfrac{b}{a}x + \tfrac{b^2}{4a^2}$
   (expand $(u+v)^2 = u^2 + 2uv + v^2$):
   $$\Big(x + \frac{b}{2a}\Big)^2 = \frac{b^2}{4a^2} - \frac{c}{a} = \frac{b^2}{4a^2} - \frac{4ac}{4a^2} = \frac{b^2 - 4ac}{4a^2}$$
   (common denominator $4a^2$: multiply $\tfrac{c}{a}$ by $\tfrac{4a}{4a}$).
4. The left side is a square, hence $\ge 0$; the denominator $4a^2 > 0$. So a real solution needs
   $b^2 - 4ac \ge 0$. If $D < 0$ the right side is negative and no real $x$ works.
5. If $D \ge 0$, take square roots: a number whose square is $s \ge 0$ is $\sqrt{s}$ or $-\sqrt{s}$.
   Since $\sqrt{4a^2} = 2|a|$ and the $\pm$ absorbs the sign of $a$:
   $x + \tfrac{b}{2a} = \pm\tfrac{\sqrt{D}}{2a}$.
6. Subtract $\tfrac{b}{2a}$: $x = \tfrac{-b \pm \sqrt{D}}{2a}$.

*Vieta's formulas.* Expand $a(x - r_1)(x - r_2) = a x^2 - a(r_1 + r_2)x + a r_1 r_2$ and compare with
$ax^2 + bx + c$ term by term (equal polynomials have equal coefficients:
[[Listas/theory/math/M08-algebra-tools#Matching coefficients|Matching coefficients]]):
$-a(r_1 + r_2) = b$ and $a r_1 r_2 = c$. Divide by $a$. Directly from the formula:
$r_1 + r_2 = \tfrac{-b - \sqrt D - b + \sqrt D}{2a} = -\tfrac{b}{a}$ and
$r_1 r_2 = \tfrac{(-b)^2 - (\sqrt D)^2}{4a^2} = \tfrac{b^2 - b^2 + 4ac}{4a^2} = \tfrac{c}{a}$ (difference of squares).

*The vertex.* Step 3 rewritten without dividing by $a$:
$ax^2 + bx + c = a\big(x + \tfrac{b}{2a}\big)^2 - \tfrac{D}{4a}$. The square vanishes only at $x = -\tfrac{b}{2a}$, so
that is the maximum point if $a < 0$ and the minimum point if $a > 0$; the same point the FOC
$2ax + b = 0$ gives ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · completing the square]]).

**Generic illustration.**

*Break-even outputs.* A firm's profit is $\pi(q) = 12q - q^2 - 20$ (a fixed cost of $20$). Where is
profit exactly zero?
- Set $\pi(q) = 0$ and multiply by $-1$: $q^2 - 12q + 20 = 0$, so $a = 1$, $b = -12$, $c = 20$.
- Discriminant: $D = 144 - 80 = 64$, $\sqrt D = 8$.
- Roots: $q = \tfrac{12 \pm 8}{2}$, i.e. $q = 2$ and $q = 10$.
- Checks: Vieta gives $2 + 10 = 12 = -b/a$ and $2\cdot 10 = 20 = c/a$; and $\pi(2) = 24 - 4 - 20 = 0$.
- The vertex is at $q = 6$, midway between the roots, with $\pi(6) = 72 - 36 - 20 = 16$.

*Choosing the feasible root.* A probability $p$ must solve $2p^2 - 5p + 2 = 0$. $D = 25 - 16 = 9$, so
$p = \tfrac{5 \pm 3}{4}$, i.e. $p = 2$ or $p = \tfrac12$. Only $p = \tfrac12$ lies in $[0,1]$; the other
root is an artefact of the algebra, not a second answer.

**Recognize it when** an indifference or zero-profit condition contains the unknown squared (a
quadratic cost, a product of two linear terms, a probability multiplied by a probability, a
discount factor $\delta$ appearing as $\delta$ and $\delta^2$), or when a first-order condition is
itself quadratic, as when the payoff is cubic.

**Common mistakes.**
- Dividing by $2$ instead of $2a$, or applying the formula before moving every term to one side.
- Keeping both roots when the variable must lie in a range ($q \ge 0$, $p \in [0,1]$, $\delta \in (0,1)$).
- Dividing both sides by $x$ to "simplify" $ax^2 + bx = 0$, which loses the root $x = 0$; factor instead: $x(ax + b) = 0$.

## Quadratic inequalities and factoring

**Statement.**
1. *Sign of a quadratic.* Let $Q(x) = a x^2 + bx + c$ with $a \neq 0$ and real roots $r_1 \le r_2$. Then
   $Q(x)$ has the **sign of $a$ outside the roots** ($x < r_1$ or $x > r_2$) and the **opposite sign
   strictly between them** ($r_1 < x < r_2$). If $D < 0$, $Q(x)$ has the sign of $a$ for every $x$.
2. *Factor theorem.* For a polynomial $P$ and a number $r$: $P(r) = 0$ if and only if
   $P(x) = (x - r)\,S(x)$ for some polynomial $S$ of degree one less than $P$.
3. Consequently, a nonzero polynomial of degree $n$ has at most $n$ roots.

**Intuition.** A product is negative exactly when an odd number of its factors are negative. In
$a(x - r_1)(x - r_2)$ the factor $(x - r_1)$ changes sign at $r_1$ and $(x - r_2)$ at $r_2$, so the
sign of $Q$ can only change at the roots. With $a > 0$ the parabola opens upward: positive far
away, dipping below the axis between the roots. Knowing one root of a cubic lets you divide it out
and reduce the rest to a quadratic.

**Derivation.**

*Sign rule.*
1. Factor: $Q(x) = a(x - r_1)(x - r_2)$ ([[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|Vieta]]).
2. Sign table for $r_1 < r_2$:

| Range | $x - r_1$ | $x - r_2$ | $(x - r_1)(x - r_2)$ | $Q(x)$ |
|---|---|---|---|---|
| $x < r_1$ | $-$ | $-$ | $+$ | sign of $a$ |
| $r_1 < x < r_2$ | $+$ | $-$ | $-$ | opposite of $a$ |
| $x > r_2$ | $+$ | $+$ | $+$ | sign of $a$ |

   (A product of two negatives is positive; of a positive and a negative, negative.)
3. If $D < 0$, write $Q(x) = a\big[(x + \tfrac{b}{2a})^2 + \tfrac{-D}{4a^2}\big]$ (completing the square as in
   the previous section). The bracket is a square plus a positive number, so it is $> 0$; hence $Q$ has
   the sign of $a$ everywhere.

*Factor theorem.*
1. For every integer $k \ge 1$: $x^k - r^k = (x - r)(x^{k-1} + x^{k-2}r + \dots + x r^{k-2} + r^{k-1})$.
   Check by expanding the right side: multiplying by $x$ gives $x^k + x^{k-1}r + \dots + x r^{k-1}$;
   multiplying by $-r$ gives $-x^{k-1}r - \dots - x r^{k-1} - r^k$; every middle term cancels,
   leaving $x^k - r^k$ (the same telescoping as in [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]).
2. Write $P(x) = \sum_{k=0}^n p_k x^k$. Since $P(r) = 0$:
   $P(x) = P(x) - P(r) = \sum_{k=1}^n p_k (x^k - r^k)$ (the $k = 0$ terms cancel).
3. Each $x^k - r^k$ contains the factor $(x - r)$ by step 1; pull it out of the sum:
   $P(x) = (x - r)S(x)$ with $S$ a polynomial of degree $n - 1$.
4. Conversely, if $P(x) = (x - r)S(x)$, then $P(r) = 0\cdot S(r) = 0$.
5. *At most $n$ roots.* Each root peels off one factor $(x - r_i)$ and lowers the degree by one; after
   $n$ roots the quotient is a nonzero constant, which has no roots.

*Finding the quotient (synthetic division).* To divide $P(x) = p_n x^n + \dots + p_0$ by $(x - r)$:
bring down $s_{n-1} = p_n$; then repeatedly $s_{k-1} = p_k + r\,s_k$; the last number produced,
$p_0 + r s_0$, equals $P(r)$ and must be $0$. The $s_k$ are the coefficients of $S$.

**Generic illustration.**

*A quadratic inequality.* For which probabilities $p \in [0,1]$ is $2p^2 - 3p + 1 \le 0$?
- Roots: $D = 9 - 8 = 1$, $p = \tfrac{3 \pm 1}{4}$, i.e. $r_1 = \tfrac12$, $r_2 = 1$.
- $a = 2 > 0$, so the quadratic is $\le 0$ between the roots (and $= 0$ at them): $\tfrac12 \le p \le 1$.
- Check an interior point: $p = 0.75$ gives $2(0.5625) - 2.25 + 1 = -0.125 \le 0$; an outside point,
  $p = 0$, gives $1 > 0$.

*A cubic with a known root.* A cubic first-order condition reads $x^3 - 6x^2 + 11x - 6 = 0$. Try small
integers: $P(1) = 1 - 6 + 11 - 6 = 0$, so $(x - 1)$ is a factor.
- Synthetic division by $(x - 1)$ on the coefficients $1, -6, 11, -6$: bring down $1$; $-6 + 1\cdot1 = -5$;
  $11 + 1\cdot(-5) = 6$; remainder $-6 + 1\cdot 6 = 0$. So $P(x) = (x - 1)(x^2 - 5x + 6)$.
- Factor the quadratic: two numbers with product $6$ and sum $-5$ are $-2, -3$: $P(x) = (x-1)(x-2)(x-3)$.
- Sign: positive for $x > 3$, negative on $(2,3)$, positive on $(1,2)$, negative for $x < 1$ (the
  sign flips at each simple root).

*Factoring out a parameter instead of dividing.* $\delta^2 - \delta = \delta(\delta - 1)$. For
$\delta \in (0,1)$, $\delta > 0$ and $\delta - 1 < 0$, so $\delta^2 - \delta < 0$: there was no need to
divide by $\delta$ and worry about its sign.

**Recognize it when** a condition reads "for which values of the parameter is ... $\ge 0$" and the
expression is quadratic in that parameter, or a polynomial condition has an obvious root ($1$, $0$,
$\delta = 1$, $p = 1$) that you can divide out.

**Common mistakes.**
- Taking the solution of $Q(x) < 0$ to be "outside the roots" when $a > 0$ (it is between them), or
  forgetting to flip the reading when $a < 0$.
- Dividing an inequality by an expression of unknown sign
  ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]); factor it and use a sign table.
- Forgetting the region where the variable is allowed: the answer is the intersection of the sign
  region with the feasible range.

## Exponentials and logarithms

**Statement.** For a base $a > 0$:
- *Integer powers:* $a^n = a\cdot a\cdots a$ ($n$ factors), $a^0 = 1$, $a^{-n} = 1/a^n$.
- *Rational and real powers:* $a^{m/n} = \sqrt[n]{a^m}$; real exponents are defined by continuity.
  The rules $a^{x+y} = a^x a^y$, $(a^x)^y = a^{xy}$ and $(ab)^x = a^x b^x$ hold for all real $x, y$.
- *The natural exponential* $e^x$ has base $e \approx 2.71828$, the number with
  $\lim_{h\to 0}\tfrac{e^h - 1}{h} = 1$ ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]).
- *The natural logarithm* $\ln x$, for $x > 0$, is the inverse of $e^x$: $y = \ln x \iff e^y = x$. So
  $e^{\ln x} = x$ and $\ln(e^y) = y$.

Log rules, for $x, y > 0$ and real $r$:

| Rule | Formula |
|---|---|
| Product | $\ln(xy) = \ln x + \ln y$ |
| Quotient | $\ln(x/y) = \ln x - \ln y$ |
| Power | $\ln(x^r) = r\ln x$ |
| Values | $\ln 1 = 0$, $\ln e = 1$, $\ln x < 0 \iff 0 < x < 1$ |
| Any base | $a^x = e^{x\ln a}$, and $\log_a x = \ln x / \ln a$ |
| Derivatives | $(e^x)' = e^x$, $(\ln x)' = 1/x$, $(a^x)' = a^x\ln a$ |

Both $e^x$ and $\ln x$ are strictly increasing; $\ln$ is strictly concave.

**Intuition.** Exponentials turn sums in the exponent into products ($\delta^{s+t} = \delta^s\delta^t$:
waiting $s$ periods and then $t$ more discounts by the product). Logarithms undo that: they turn
products into sums and powers into multiples, which is how you get an unknown exponent "down" to
solve for it, as in "how many periods $T$ until $\delta^T$ falls below a bound?".

**Derivation.**
1. *Exponent rules for integers.* $a^m a^n$ is $m$ factors of $a$ followed by $n$ more, i.e. $m + n$
   factors: $a^{m+n}$. $(a^m)^n$ is $n$ blocks of $m$ factors: $a^{mn}$. The definition $a^0 = 1$ is
   forced by $a^0 a^n = a^{0+n} = a^n$; and $a^{-n} = 1/a^n$ is forced by $a^{-n}a^n = a^0 = 1$.
2. *Product rule for logs.* Let $u = \ln x$ and $v = \ln y$, so $e^u = x$ and $e^v = y$. Then
   $xy = e^u e^v = e^{u+v}$ (exponent rule). Apply $\ln$ to both sides: $\ln(xy) = u + v = \ln x + \ln y$.
3. *Quotient rule.* $\ln x = \ln\big(\tfrac{x}{y}\cdot y\big) = \ln\tfrac{x}{y} + \ln y$ (product rule);
   subtract $\ln y$.
4. *Power rule.* $x^r = (e^{\ln x})^r = e^{r\ln x}$ (exponent rule $(a^x)^y = a^{xy}$); apply $\ln$:
   $\ln(x^r) = r\ln x$. With $x = a$ this also gives $a^x = e^{x\ln a}$.
5. *Values and sign.* $\ln 1 = 0$ because $e^0 = 1$. Since $e^y$ is increasing and $e^0 = 1$, $e^y < 1$
   exactly when $y < 0$; so $\ln x < 0$ exactly when $x < 1$. In particular $\ln\delta < 0$ for every
   discount factor $\delta \in (0,1)$.
6. *Derivative of $\ln x$.* Differentiate both sides of the identity $e^{\ln x} = x$. Left side, by the
   [[Listas/theory/math/M01-derivatives#Chain rule|chain rule]] (outer $e^u$ with derivative $e^u$, inner $\ln x$):
   $e^{\ln x}\cdot(\ln x)' = x\,(\ln x)'$. Right side: $1$. So $x(\ln x)' = 1$ and $(\ln x)' = 1/x$.
   Then $(\ln x)'' = -1/x^2 < 0$: $\ln$ is strictly concave
   ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
7. *Solving for an exponent.* For $\delta \in (0,1)$ and $k > 0$:
   - $\delta^T \le k$; both sides are positive and $\ln$ is increasing, so apply it without changing the
     direction: $T\ln\delta \le \ln k$ (power rule).
   - Divide by $\ln\delta < 0$ (step 5): the inequality **flips**
     ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]): $T \ge \tfrac{\ln k}{\ln \delta}$.

**Generic illustration.**

*How long until a payoff is worth less than half?* With $\delta = 0.9$, find the smallest whole $T$ with
$0.9^T \le 0.5$.
- Take logs: $T\ln 0.9 \le \ln 0.5$.
- $\ln 0.9 \approx -0.10536 < 0$, so dividing flips: $T \ge \tfrac{\ln 0.5}{\ln 0.9} \approx \tfrac{-0.69315}{-0.10536} \approx 6.58$.
- $T$ is a whole number, so $T = 7$ ([[Listas/theory/math/M08-algebra-tools#Arithmetic sums and integer parts|integer parts]]).
- Check: $0.9^6 = 0.531 > 0.5$ and $0.9^7 = 0.478 \le 0.5$.

*Log utility.* With $u(w) = \ln w$, marginal utility is $u'(w) = 1/w$ (falling in $w$) and
$u(2w) - u(w) = \ln 2$ for every $w$: doubling wealth always adds the same utility. A gamble between
$w = 50$ and $w = 200$ with equal odds gives expected utility $\tfrac12(\ln 50 + \ln 200) = \tfrac12\ln(10{,}000) = \ln 100$,
the utility of $100$ for sure, although the expected wealth is $125$
([[Listas/theory/math/M06-probability#Expected utility and risk attitudes|M06 · risk attitudes]]).

*A product turned into a sum.* Maximizing $x^{0.3}(10 - x)^{0.7}$ is the same as maximizing
$0.3\ln x + 0.7\ln(10 - x)$ ([[Listas/theory/math/M09-multivariable-optimization#Monotone transformations and increasing differences|M09 · monotone transformations]]).

**Recognize it when** an unknown sits in an exponent ($\delta^T$, $(1+r)^n$, $p^n$), a payoff is a
product of powers (Cobb–Douglas, the Nash product in bargaining), utility is logarithmic, or the
statement uses continuous-time discounting $e^{-rt}$.

**Common mistakes.**
- Forgetting that dividing by $\ln\delta$ (negative) flips an inequality.
- Writing $\ln(x + y) = \ln x + \ln y$; the product rule is for products only.
- Taking $\ln$ of a quantity that can be zero or negative (a profit, a net payoff).

## Limits

**Statement.**
1. *Limit of a function.* $\lim_{x\to a} f(x) = L$ means: for every tolerance $\varepsilon > 0$ there is a
   $\eta > 0$ such that $|f(x) - L| < \varepsilon$ whenever $0 < |x - a| < \eta$. The value $f(a)$ itself plays
   no role.
2. *Limit of a sequence.* $\lim_{n\to\infty} x_n = L$ means: for every $\varepsilon > 0$ there is an $N$ such
   that $|x_n - L| < \varepsilon$ for all $n \ge N$.
3. *Rules.* If $f \to L$ and $g \to M$, then $f + g \to L + M$, $f g \to LM$, $c f \to cL$, and
   $f/g \to L/M$ provided $M \neq 0$. If $f$ is continuous at $L$, $f(x_n) \to f(L)$.
4. *Standard limits.* $\tfrac1n \to 0$; $b^n \to 0$ for $|b| < 1$; $\tfrac{n}{n+1} \to 1$; $\big(1 + \tfrac{r}{n}\big)^n \to e^r$.
5. *l'Hôpital's rule* (the version used here). If $f(a) = g(a) = 0$, $f$ and $g$ are differentiable at
   $a$ and $g'(a) \neq 0$, then $\lim_{x\to a}\tfrac{f(x)}{g(x)} = \tfrac{f'(a)}{g'(a)}$. (A more general version
   allows $f'/g'$ to have a limit instead of being evaluated at $a$, and also covers $\infty/\infty$.)

**Intuition.** A limit is where a quantity *settles* as something becomes very large or very small:
the share of each firm as the market fills up, the value of $\delta$ as bargaining rounds become
instantaneous. A $0/0$ form is not a number; it says "both pieces vanish, compare how fast". l'Hôpital
compares their speeds through their derivatives.

**Derivation.**
1. *$1/n \to 0$.* Given $\varepsilon > 0$, choose $N > 1/\varepsilon$. For $n \ge N$: $0 < \tfrac1n \le \tfrac1N < \varepsilon$.
2. *$n/(n+1) \to 1$.* Divide numerator and denominator by $n$ (allowed, $n \ge 1$):
   $\tfrac{n}{n+1} = \tfrac{1}{1 + 1/n}$. By step 1 the denominator tends to $1$; by the quotient rule the
   fraction tends to $1/1 = 1$. Directly: $1 - \tfrac{n}{n+1} = \tfrac{1}{n+1} < \tfrac1n \to 0$.
   *General rational functions:* divide top and bottom by the highest power of $n$ in the denominator;
   every term with a negative power of $n$ vanishes. E.g. $\tfrac{3n^2 + 1}{2n^2 + 5n} = \tfrac{3 + 1/n^2}{2 + 5/n} \to \tfrac32$.
3. *$b^n \to 0$ for $|b|<1$.* $|b^n| = |b|^n$; with $|b| < 1$, $\ln|b| < 0$ and
   $|b|^n = e^{n\ln|b|}$, whose exponent goes to $-\infty$, so $|b|^n \to 0$
   (for $b = 0$ it is $0$ already).
4. *l'Hôpital.* Since $f(a) = g(a) = 0$, for $x \neq a$:
   $$\frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{\big(f(x) - f(a)\big)/(x - a)}{\big(g(x) - g(a)\big)/(x - a)}$$
   (subtract zeros, then divide top and bottom by $x - a \neq 0$). As $x \to a$ the numerator tends to
   $f'(a)$ and the denominator to $g'(a) \neq 0$ by the
   [[Listas/theory/math/M01-derivatives#The derivative as a slope|definition of the derivative]]; the quotient rule for limits gives $f'(a)/g'(a)$.
5. *Continuous compounding, $(1 + r/n)^n \to e^r$.*
   - Take logs: $\ln\big(1 + \tfrac rn\big)^n = n\ln\big(1 + \tfrac rn\big)$ (power rule for logs).
   - Put $h = 1/n \to 0$: this is $\tfrac{\ln(1 + rh)}{h}$, a $0/0$ form at $h = 0$.
   - l'Hôpital with $f(h) = \ln(1 + rh)$, $f'(h) = \tfrac{r}{1 + rh}$ (chain rule), $g(h) = h$, $g' = 1$:
     the limit is $f'(0)/1 = r$.
   - $e^x$ is continuous, so $(1 + r/n)^n = e^{n\ln(1 + r/n)} \to e^r$.
6. *Discounting over a short period, $\delta = e^{-r\Delta}$.* If time is continuous with interest rate
   $r > 0$, a payoff $\Delta$ time units later is worth $\delta = e^{-r\Delta}$ today (the limit of compounding
   $n$ times per unit of time: $(1 + r/n)^{-n\Delta} \to e^{-r\Delta}$, by step 5).
   - $\Delta \to 0$: $e^{-r\Delta} \to e^0 = 1$ (continuity). Shorter delays mean more patient players.
   - Rate at which $\delta$ approaches $1$: $\lim_{\Delta\to 0}\tfrac{1 - e^{-r\Delta}}{\Delta}$ is $0/0$; l'Hôpital
     with $f(\Delta) = 1 - e^{-r\Delta}$, $f'(\Delta) = r e^{-r\Delta}$ (chain rule), $g(\Delta) = \Delta$: the limit is
     $r e^0 = r$. So $1 - \delta \approx r\Delta$ for short delays, and ratios of such terms for two players
     with rates $r_1, r_2$ tend to ratios of the rates.

**Generic illustration.**
- *Compounding.* With $r = 0.1$: $(1.01)^{10} \approx 1.10462$, $(1.001)^{100} \approx 1.10512$, and
  $e^{0.1} \approx 1.10517$: the sequence climbs to $e^r$.
- *Short delays.* With $r = 0.1$: $\Delta = 0.1$ gives $\tfrac{1 - e^{-0.01}}{0.1} \approx 0.09950$, and
  $\Delta = 0.01$ gives $\approx 0.09995$, approaching $r = 0.1$.
- *A $0/0$ removed by factoring.* $\lim_{\delta\to1}\tfrac{1 - \delta^2}{1 - \delta}$: factor
  $1 - \delta^2 = (1 - \delta)(1 + \delta)$ and cancel ($\delta \neq 1$): the ratio is $1 + \delta \to 2$.
  l'Hôpital agrees: $\tfrac{-2\delta}{-1} \to 2$.
- *A share that settles.* If each of $n$ symmetric players ends up with a quantity proportional to
  $\tfrac{1}{n+1}$, the total is proportional to $\tfrac{n}{n+1} \to 1$, while each player's quantity
  goes to $0$: the aggregate converges even though every individual piece vanishes
  ([[Listas/theory/concepts/C07-cournot#n firms and the competitive limit|C07 · the competitive limit]]).

**Recognize it when** the statement says "as the number of firms grows", "as $\delta \to 1$", "as the
time between offers goes to zero", "in the limit", "very patient players", or a formula evaluated at
the boundary gives $0/0$.

**Common mistakes.**
- Plugging in the limit point when the result is $0/0$ and declaring the limit undefined or zero.
- Applying l'Hôpital when the form is not $0/0$ (or $\infty/\infty$): $\lim_{x\to 0}\tfrac{x+1}{x+2} = \tfrac12$,
  not $\tfrac11$.
- Differentiating the quotient with the quotient rule; l'Hôpital differentiates numerator and
  denominator **separately**.
- Concluding that because each player's share vanishes, the total does too.

## Linear recursions and fixed points

**Statement.** A *linear (first-order) recursion* is a rule

$$x_{k+1} = a + b\,x_k, \qquad k = 0, 1, 2, \dots$$

with constants $a, b$ and a starting value $x_0$. If $b \neq 1$, its unique *fixed point* (a value the
rule maps to itself) is

$$x^* = \frac{a}{1 - b},$$

and the solution is

$$x_k = x^* + b^k\,(x_0 - x^*).$$

Hence: if $|b| < 1$, $x_k \to x^*$ from every starting value; if $|b| > 1$ and $x_0 \neq x^*$, $|x_k| \to \infty$;
if $b < 0$ the path alternates above and below $x^*$. (If $b = 1$: $x_k = x_0 + ka$, no fixed point
unless $a = 0$.)

**Intuition.** The fixed point is the value that reproduces itself; the gap from it is multiplied by
$b$ every step. A factor smaller than one in absolute value shrinks the gap geometrically, so the
sequence homes in. This is the algebra behind three recurring arguments: backward induction over
rounds (each round's value is a linear function of the next round's), stationary values in infinite
games ("the value tomorrow equals the value today"), and best-response dynamics that settle at an
equilibrium.

**Derivation.**
1. *Fixed point.* A fixed point satisfies $x^* = a + b x^*$. Subtract $b x^*$: $(1 - b)x^* = a$; divide
   by $1 - b \neq 0$: $x^* = \tfrac{a}{1-b}$ ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]).
2. *The gap obeys a simpler rule.* Subtract the fixed-point equation from the recursion:
   $x_{k+1} - x^* = (a + b x_k) - (a + b x^*) = b\,(x_k - x^*)$. Write $y_k = x_k - x^*$: $y_{k+1} = b\,y_k$.
3. *Iterate.* $y_1 = b y_0$, $y_2 = b y_1 = b^2 y_0$, and in general $y_k = b^k y_0$ (by induction:
   if $y_k = b^k y_0$ then $y_{k+1} = b\cdot b^k y_0 = b^{k+1}y_0$;
   [[Listas/theory/math/M10-counting-and-proofs#Proof by induction|M10 · induction]]).
4. Add $x^*$ back: $x_k = x^* + b^k(x_0 - x^*)$.
5. *Convergence.* If $|b| < 1$, $b^k \to 0$ ([[Listas/theory/math/M08-algebra-tools#Limits|Limits]], standard
   limit 3), so $x_k \to x^*$. If $|b| > 1$, $|b|^k \to \infty$ and the gap explodes. If $b < 0$, $b^k$
   alternates in sign, so $x_k$ alternates around $x^*$.
6. *Same result by summing.* Unrolling directly: $x_k = a + b x_{k-1} = a + ab + b^2 x_{k-2} = \dots = a(1 + b + \dots + b^{k-1}) + b^k x_0$.
   The [[Listas/theory/math/M05-geometric-series#Finite geometric sum|finite geometric sum]] gives
   $a\tfrac{1 - b^k}{1 - b} + b^k x_0 = x^* - b^k x^* + b^k x_0$, the formula of step 4.

*Stationary guess in an infinite problem.* When a problem looks the same from every period on, its
value $V$ satisfies an equation of the form $V = a + bV$ (today's payoff plus $b$ times the same value
from tomorrow on). Solving it is step 1: $V = \tfrac{a}{1-b}$. For $V = \pi + \delta V$ this is
$V = \tfrac{\pi}{1-\delta}$, the [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]]
obtained without summing.

**Generic illustration.**

*Monotone convergence.* $x_{k+1} = 10 + 0.6x_k$, $x_0 = 0$.
- Fixed point: $x^* = \tfrac{10}{1 - 0.6} = 25$.
- Formula: $x_k = 25 + 0.6^k(0 - 25) = 25(1 - 0.6^k)$.
- Check by iterating: $x_1 = 10$, $x_2 = 10 + 6 = 16$, $x_3 = 10 + 9.6 = 19.6$; formula at $k = 3$:
  $25(1 - 0.216) = 19.6$.

*Oscillating convergence.* $x_{k+1} = 3 - 0.5x_k$, $x_0 = 0$. Fixed point $\tfrac{3}{1.5} = 2$;
$x_k = 2 + (-0.5)^k(0 - 2)$: $x_1 = 3$, $x_2 = 1.5$, $x_3 = 2.25$, $x_4 = 1.875$, closing in on $2$ from
alternate sides.

*Best-response dynamics.* In the partnership game of
[[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]], each
partner's best response is $e_i = \tfrac{\theta + \gamma e_j}{2}$. If partners take turns best-responding
to the latest effort of the other, effort follows $e_{k+1} = \tfrac{\theta}{2} + \tfrac{\gamma}{2}e_k$:
here $a = \theta/2$, $b = \gamma/2$. With $0 < \gamma < 2$, $|b| < 1$, so the process converges to
$\tfrac{\theta/2}{1 - \gamma/2} = \tfrac{\theta}{2 - \gamma}$, the equilibrium effort found there.

**Recognize it when** the statement has rounds or periods linked to each other ("if the game has
$k+1$ rounds, the first proposer ..."), asks for a stationary or limit value as the horizon grows,
uses a value that "repeats itself" from tomorrow on, or describes adjustment over time towards an
equilibrium.

**Common mistakes.**
- Solving $x = a + bx$ as $x = a/(1 + b)$; the sign depends on how $b$ enters, so write the recursion
  in the form $x_{k+1} = a + b x_k$ first, with $b$ carrying its sign (e.g. $b = -\delta$).
- Assuming convergence without checking $|b| < 1$.
- Indexing confusion: in backward induction $k$ often counts rounds *remaining*, not rounds played,
  so the recursion runs from the end of the game towards its start.

## Arithmetic sums and integer parts

**Statement.**
1. *Arithmetic sum.* For an integer $n \ge 1$: $\displaystyle\sum_{k=1}^{n} k = 1 + 2 + \dots + n = \frac{n(n+1)}{2}$.
   More generally, for a sequence with first term $u_1$ and constant step $d$ ($u_k = u_1 + (k-1)d$):
   $$\sum_{k=1}^n u_k = n\,\frac{u_1 + u_n}{2} = n u_1 + \frac{n(n-1)}{2}\,d .$$
2. *Floor and ceiling.* For real $x$, the *floor* $\lfloor x\rfloor$ is the largest integer $\le x$, and the
   *ceiling* $\lceil x\rceil$ the smallest integer $\ge x$. Defining property:
   $$\lfloor x\rfloor \le x < \lfloor x\rfloor + 1, \qquad \lceil x\rceil - 1 < x \le \lceil x\rceil .$$
3. Consequences, for integer $m$ and real $x$:
   - the smallest integer $m$ with $m \ge x$ is $\lceil x\rceil$;
   - the smallest integer $m$ with $m > x$ is $\lfloor x\rfloor + 1$;
   - the largest integer $m$ with $m \le x$ is $\lfloor x\rfloor$; with $m < x$ it is $\lceil x\rceil - 1$;
   - the smallest number of voters forming a strict majority of $n$ is $\lfloor n/2\rfloor + 1$;
   - the number of multiples of $k$ in $\{1, \dots, N\}$ is $\lfloor N/k\rfloor$.

**Intuition.** Pair the first term with the last, the second with the second-to-last: every pair has
the same sum, so the total is (number of pairs) times (pair sum), which is $n$ times the average of the
first and last terms. Integer parts appear when an answer must be a whole number of periods, voters,
units or price ticks: solve the continuous inequality first, then round in the direction the
inequality allows.

**Derivation.**
1. *Gauss's pairing.* Write $S = 1 + 2 + \dots + n$ forwards and backwards and add column by column:
   $$\begin{aligned} S &= 1 + 2 + \dots + n\\ S &= n + (n-1) + \dots + 1\\ 2S &= (n+1) + (n+1) + \dots + (n+1) = n(n+1).\end{aligned}$$
   Divide by $2$. (A proof by induction is in [[Listas/theory/math/M10-counting-and-proofs#Proof by induction|M10]].)
2. *General arithmetic sum.* $\sum_{k=1}^n (u_1 + (k-1)d) = n u_1 + d\sum_{k=1}^{n}(k - 1)$ (split the sum,
   factor the constant). $\sum_{k=1}^n (k-1) = 0 + 1 + \dots + (n-1) = \tfrac{(n-1)n}{2}$ by step 1 with $n - 1$.
   And $n u_1 + \tfrac{n(n-1)}{2}d = \tfrac{n}{2}\big(2u_1 + (n-1)d\big) = \tfrac n2(u_1 + u_n)$.
3. *Smallest integer above $x$.* Let $m = \lfloor x\rfloor + 1$. By the defining property, $x < m$. Any
   smaller integer is $\le \lfloor x\rfloor \le x$, so it is not $> x$. Hence $m$ is the smallest. The
   ceiling case is the same argument with $\le$.
4. *Strict majority.* A coalition of $m$ out of $n$ is a strict majority iff $m > n/2$. By step 3 the
   smallest such integer is $\lfloor n/2\rfloor + 1$: for $n = 7$, $\lfloor 3.5\rfloor + 1 = 4$; for $n = 8$,
   $\lfloor 4\rfloor + 1 = 5$.
5. *Multiples.* The multiples of $k$ up to $N$ are $k, 2k, \dots, jk$ with $jk \le N$, i.e. $j \le N/k$; the
   largest such integer $j$ is $\lfloor N/k\rfloor$.

**Generic illustration.**

*Rising unit costs.* The $k$-th unit costs $1 + 2k$ to produce ($3, 5, 7, \dots$). Cost of $n$ units:
an arithmetic sum with $u_1 = 3$, $u_n = 2n + 1$: $C(n) = n\,\tfrac{3 + 2n + 1}{2} = n(n + 2)$. Check
$n = 3$: $3 + 5 + 7 = 15 = 3\cdot 5$. If each unit sells for $20$, the firm produces while the next unit's
cost is at most $20$: $1 + 2k \le 20 \iff k \le 9.5$, so the largest whole number of units is
$\lfloor 9.5\rfloor = 9$.

*Periods until a threshold.* From the [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|logarithm example]],
$T \ge 6.58$; the smallest integer is $\lceil 6.58\rceil = 7$. Had the condition been strict ($T > 7$),
the answer would be $\lfloor 7\rfloor + 1 = 8$: at an integer bound the strictness matters.

*A price grid.* Prices move in steps of $0.05$. A seller wants the highest grid price strictly below
$2.37$: the grid prices are $0.05j$; $0.05j < 2.37 \iff j < 47.4$, so $j = \lceil 47.4\rceil - 1 = 47$ and the
price is $2.35$.

**Recognize it when** the answer must be a whole number (periods, rounds, players, voters, units,
price ticks), the statement says "at least", "more than half", "the smallest number of", or a cost
or payoff grows by a constant amount per step.

**Common mistakes.**
- Rounding to the nearest integer instead of in the direction the inequality requires.
- Treating $\ge$ and $>$ alike at an integer boundary ($\lceil 7\rceil = 7$ but $\lfloor 7\rfloor + 1 = 8$).
- Writing $n/2$ for a majority when $n$ is odd (not an integer) or even (a tie, not a majority).
- Using $n(n-1)/2$ where $n(n+1)/2$ is needed: check the first and last terms of the sum.

## Continuity and the intermediate value theorem

**Statement.**
1. A function $f$ is *continuous at* $x_0$ if $\lim_{x\to x_0} f(x) = f(x_0)$: no jump, no hole. It is
   continuous on an interval if it is continuous at every point of it. Polynomials, $e^x$, $\ln x$ (for
   $x > 0$), sums, products, quotients (where the denominator is not zero) and compositions of
   continuous functions are continuous; differentiable functions are continuous
   ([[Listas/theory/math/M01-derivatives#The derivative as a slope|M01]], fact 5).
2. **Intermediate value theorem (IVT).** If $f$ is continuous on $[a, b]$ and $y$ is any number between
   $f(a)$ and $f(b)$, then there is a $c \in [a, b]$ with $f(c) = y$. In particular, if $f(a) < 0 < f(b)$
   (or the reverse), $f$ has a root in $(a, b)$.
3. *Uniqueness add-on.* If moreover $f$ is strictly increasing (or strictly decreasing), the root is
   unique.
4. *One-dimensional fixed point.* If $g: [0,1] \to [0,1]$ is continuous, there is an $x^*$ with $g(x^*) = x^*$.

**Intuition.** A continuous path from below the axis to above it must cross the axis; it cannot jump
over. In games, the typical use is a *cutoff* or *indifferent type*: if a type near the bottom prefers
action $A$, a type near the top prefers $B$, and the payoff difference moves continuously with the
type, some type in between is exactly indifferent. The theorem gives existence; monotonicity gives
uniqueness; neither tells you where the root is (that takes algebra, or bisection).

**Derivation (by bisection).** Assume $f(a) < 0 < f(b)$ (the general case $y$ applies this to $f - y$).
1. Set $[a_0, b_0] = [a, b]$. At step $k$, look at the midpoint $m_k = \tfrac{a_k + b_k}{2}$. If
   $f(m_k) = 0$, stop: a root is found. If $f(m_k) < 0$, set $[a_{k+1}, b_{k+1}] = [m_k, b_k]$; if $f(m_k) > 0$,
   set $[a_{k+1}, b_{k+1}] = [a_k, m_k]$. Either way $f(a_{k+1}) < 0 < f(b_{k+1})$.
2. The intervals are nested and their lengths are $\tfrac{b - a}{2^k} \to 0$. The left ends $a_k$ form an
   increasing sequence bounded by $b$; by the completeness of the real numbers (every bounded increasing
   sequence converges) $a_k \to c$ for some $c \in [a,b]$, and $b_k = a_k + \tfrac{b-a}{2^k} \to c$ as well.
3. Continuity: $f(a_k) \to f(c)$ and $f(b_k) \to f(c)$. Each $f(a_k) < 0$, so the limit satisfies
   $f(c) \le 0$; each $f(b_k) > 0$, so $f(c) \ge 0$. Hence $f(c) = 0$.
4. *Uniqueness.* If $f$ is strictly increasing and $c < c'$ were two roots, then $f(c) < f(c')$, i.e.
   $0 < 0$, a contradiction ([[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10]]).
5. *Fixed point.* Put $h(x) = g(x) - x$, continuous on $[0,1]$. Since $g(0) \ge 0$, $h(0) \ge 0$; since
   $g(1) \le 1$, $h(1) \le 0$. If either is zero we are done; otherwise $h(0) > 0 > h(1)$ and the IVT
   gives $h(x^*) = 0$, i.e. $g(x^*) = x^*$. (Nash's existence theorem rests on a many-dimensional version
   of this idea: [[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10 · existence]].)

**Generic illustration.**

*Locating a root.* $g(x) = x^3 + x - 3$ on $[1, 2]$: $g(1) = -1 < 0$ and $g(2) = 7 > 0$, so a root
exists; $g'(x) = 3x^2 + 1 > 0$, so it is unique. Bisection: $g(1.5) = 1.875 > 0 \Rightarrow [1, 1.5]$;
$g(1.25) \approx 0.203 > 0 \Rightarrow [1, 1.25]$; $g(1.125) \approx -0.451 < 0 \Rightarrow [1.125, 1.25]$;
$g(1.1875) \approx -0.138 < 0 \Rightarrow [1.1875, 1.25]$. The root is about $1.21$.

*An indifferent type.* A worker of ability $t \in [0,1]$ chooses between a safe job paying $0.5$ and a
risky project whose payoff is $D(t) = 2t^2 - 0.2$ (continuous in $t$). At $t = 0$ the project gives
$-0.2 < 0.5$; at $t = 1$ it gives $1.8 > 0.5$. The difference $2t^2 - 0.7$ is continuous, negative at $0$,
positive at $1$, and strictly increasing on $[0,1]$, so exactly one cutoff $t^*$ exists: all types
above it take the project, all below take the safe job. Here algebra finds it,
$t^* = \sqrt{0.35} \approx 0.59$; the IVT guarantees it even when algebra cannot
([[Listas/theory/concepts/C20-bayesian-games#Continuous types and threshold strategies|C20 · threshold strategies]]).

**Recognize it when** the statement asks you to "show that there exists" a type, price or probability
with some equality, to justify a threshold or cutoff strategy, or when the payoff difference between
two actions changes sign across the range of a parameter.

**Common mistakes.**
- Applying the IVT to a function with a jump (a tie-breaking rule, a discrete grid, a payoff that
  changes when someone is just indifferent).
- Concluding uniqueness from the IVT alone; uniqueness needs monotonicity.
- Checking the sign at only one end of the interval.

## Matching coefficients

**Statement.** If two polynomials agree at every point of an interval,

$$\alpha_0 + \alpha_1 x + \dots + \alpha_n x^n = \beta_0 + \beta_1 x + \dots + \beta_n x^n \quad\text{for all } x \in I,$$

then $\alpha_k = \beta_k$ for every $k$. **Method of undetermined coefficients:** to find an unknown
function (a strategy $s(t)$ that must satisfy an optimality condition for every type $t$), guess a
form with unknown coefficients, for instance $s(t) = \alpha + \beta t$; substitute it into the condition;
collect terms by powers of $t$; and set the coefficient of each power equal on both sides. This gives
one equation per power, a system for the unknown coefficients
([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).

**Intuition.** An identity "for all $t$" is infinitely many equations. A line $\alpha + \beta t$ that is
zero everywhere must have zero height ($\alpha = 0$) and zero slope ($\beta = 0$). So once both sides are
polynomials in $t$, the identity splits into one equation per power. If the guess is right, the
system has a solution; if no choice of coefficients works, the guess was the wrong shape.

**Derivation.**
1. Subtract: the difference $P(x) = \sum_k (\alpha_k - \beta_k)x^k$ is zero for every $x \in I$.
2. An interval contains infinitely many points, so $P$ has infinitely many roots. A nonzero polynomial
   of degree $\le n$ has at most $n$ roots
   ([[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|factor theorem]]). Hence
   $P$ is the zero polynomial: every coefficient $\alpha_k - \beta_k = 0$.
3. *A calculus check for the linear case.* If $c_0 + c_1 x = 0$ for all $x$ in an interval, differentiate
   both sides: $c_1 = 0$; then $c_0 = 0$. For higher degrees, differentiate repeatedly.
4. *Why the guess must be verified.* Matching only shows that *if* a solution of the guessed shape
   exists, its coefficients are these. After solving, substitute back and check the condition holds
   for every $t$, and that the resulting strategy is feasible (within bounds, increasing if required).

**Generic illustration.** A team project: two partners with privately known productivities $t_i$,
independent and uniform on $[0,1]$. Partner $i$ chooses effort $x$ to maximize
$t_i x + \lambda x\,x_j - x^2$, with $0 < \lambda < 2$, without seeing $t_j$. Find a symmetric linear strategy.

- *Optimality for a given type.* Given the partner uses $x_j = s(t_j)$, partner $i$'s expected payoff is
  $t x + \lambda x\,m - x^2$ with $m = E[s(t_j)]$ (linearity of expectation,
  [[Listas/theory/math/M06-probability#Expected value and linearity|M06]]). FOC:
  $t + \lambda m - 2x = 0$, so $x = \tfrac{t + \lambda m}{2}$; the SOC is $-2 < 0$.
- *Guess.* $s(t) = \alpha + \beta t$. Then $m = \alpha + \beta E[t_j] = \alpha + \tfrac{\beta}{2}$ (mean of the uniform
  on $[0,1]$ is $\tfrac12$, [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07]]).
- *Substitute.* Optimality requires, for every $t \in [0,1]$:
  $\alpha + \beta t = \tfrac12 t + \tfrac{\lambda}{2}\big(\alpha + \tfrac{\beta}{2}\big)$.
- *Match the coefficient of $t$:* $\beta = \tfrac12$.
- *Match the constant:* $\alpha = \tfrac{\lambda}{2}\big(\alpha + \tfrac14\big)$. Multiply by $2$: $2\alpha = \lambda\alpha + \tfrac{\lambda}{4}$;
  subtract $\lambda\alpha$: $(2 - \lambda)\alpha = \tfrac{\lambda}{4}$; divide by $2 - \lambda > 0$:
  $\alpha = \tfrac{\lambda}{4(2 - \lambda)}$.
- *Verify with $\lambda = 1$:* $\alpha = \tfrac14$, so $s(t) = \tfrac14 + \tfrac t2$ and $m = \tfrac14 + \tfrac14 = \tfrac12$. The
  best response is $\tfrac{t + 1\cdot\frac12}{2} = \tfrac t2 + \tfrac14 = s(t)$ for every $t$. Effort is non-negative,
  so no corner arises.

*When the guess is the wrong shape.* Suppose a condition requires $s(t) = t^2 + \tfrac12 s(t)$ for all $t$.
Guessing $s(t) = \alpha + \beta t$ gives $\alpha + \beta t = t^2 + \tfrac\alpha2 + \tfrac\beta2 t$; the $t^2$ coefficient is
$0$ on the left and $1$ on the right, so no linear guess works. Enlarging the guess to
$\alpha + \beta t + \gamma t^2$ and matching gives $\gamma = 1 + \tfrac\gamma2$, $\beta = \tfrac\beta2$, $\alpha = \tfrac\alpha2$, so
$s(t) = 2t^2$.

**Recognize it when** the statement asks for a strategy "of the form $a + bt$", says "suppose the
other players use linear strategies", or an equilibrium condition must hold "for every type" or "for
every value", so that both sides are functions of the type.

**Common mistakes.**
- Matching coefficients before both sides are fully expanded and collected by powers.
- Treating the expectation $m$ as a free constant instead of a function of the guessed coefficients.
- Forgetting to check that the solution satisfies the condition and the feasibility constraints for
  every type, including the endpoints.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Quadratic equations and the quadratic formula

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 9|Question 9]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 12|Question 12]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Quadratic inequalities and factoring

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Exponentials and logarithms

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]

### Limits

- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]

### Linear recursions and fixed points

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 1|Question 1]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]

### Arithmetic sums and integer parts

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 5|Question 5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]]

### Continuity and the intermediate value theorem

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]]

### Matching coefficients

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
<!-- used-in:end -->
