---
tags: [theory, math]
date: 2026-12-05
---

# Continuous distributions, integrals and order statistics

When a type, a valuation, a cost or a quality can take any value in an interval, probabilities
come from a density and expectations are integrals. This is the language of auctions (a bidder
wins if her bid beats every rival's), of adverse selection with continuous quality (the average
quality of the goods still offered at a price), and of Bayesian games with threshold strategies
(the probability that the other type is above a cutoff). This note builds the integral from its
definition, connects it to derivatives through the fundamental theorem, and derives the
distribution facts the concept notes use: the uniform distribution, conditional expectations such
as $E[v\mid v < x]$, the probability $F(x)^{n-1}$ that one draw beats $n-1$ others, and the rule for
differentiating an integral whose limit is the choice variable.

**Prerequisites:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]] · [[Listas/theory/math/M06-probability#Conditional probability|M06 · conditional probability]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]].
**Lecture notes:** [[Notas/L07/L07-04-threshold-strategies-purification|L07 thresholds and purification]] · [[Notas/L07/L07-05-adverse-selection-lemons|L07 adverse selection]] · [[Notas/L07/L07-06-second-price-english|L07 second-price and English]] · [[Notas/L07/L07-07-first-price-dutch|L07 first-price and Dutch]] · [[Notas/L07/L07-08-revenue-equivalence|L07 revenue equivalence]].
**Books:** Tadelis 2.1.3 Lotteries over Continuous Outcomes (p. 17) and 2.2.2 Expected Payoff: The Continuous Case (p. 20); §19.3 Calculus and Optimization (p. 373); §19.4 Probability and Random Variables (p. 378; 19.4.4 Expected Values, p. 382); 13.1.3 First-Price Sealed-Bid and Dutch Auctions (p. 276) and 13.1.4 Revenue Equivalence (p. 279) · Gibbons §3.2.B An Auction (p. 155).

## Density and cumulative distribution

**Statement.** The *cumulative distribution function* (CDF) of a random variable $X$ is

$$F(x) = P(X \le x).$$

It is non-decreasing, tends to $0$ as $x \to -\infty$ and to $1$ as $x \to +\infty$, and
$P(a < X \le b) = F(b) - F(a)$. $X$ is *continuous with density* $f \ge 0$ if

$$F(x) = \int_{-\infty}^{x} f(t)\,dt \qquad\text{equivalently}\qquad f(x) = F'(x)\ \text{where } F \text{ is differentiable},$$

with $\int_{-\infty}^{\infty}f = 1$. For a continuous $X$, $P(X = x) = 0$ for every single point, so
$P(X < x) = P(X \le x)$ and ties between independent continuous draws have probability zero. The
*support* is the set of values where $f > 0$. The *survival function* is $1 - F(x) = P(X > x)$.

**Intuition.** $F(x)$ accumulates probability from the left up to $x$. The density is not a
probability; it is probability per unit length: $P(x < X \le x + dx) \approx f(x)\,dx$. Where the
density is high, values are concentrated.

**Derivation.**
1. *Interval probability.* $\{X \le b\}$ is the disjoint union of $\{X \le a\}$ and $\{a < X \le b\}$
   (for $a < b$), so $F(b) = F(a) + P(a < X \le b)$
   ([[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06 · union of disjoint events]]).
2. *Monotonicity.* From step 1, $F(b) - F(a)$ is a probability, hence $\ge 0$.
3. *Density as a derivative.* The difference quotient of $F$ is
   $\tfrac{F(x+h) - F(x)}{h} = \tfrac{P(x < X \le x+h)}{h}$ (step 1): probability per unit length over a
   small window. Its limit ([[Listas/theory/math/M01-derivatives#The derivative as a slope|M01]]) is $f(x)$.
4. *Single points.* $P(X = x) \le P(x - h < X \le x) = F(x) - F(x - h)$ for every $h > 0$, and the right
   side tends to $0$ as $h \to 0$ when $F$ is continuous.

**Generic illustration.** A cost $X$ on $[0, 1]$ with $F(x) = x^2$ (so $F(x) = 0$ for $x < 0$, $1$ for $x > 1$).
- Density: $f(x) = 2x$ on $[0,1]$ (power rule). High costs are more likely than low ones.
- $P(X > \tfrac12) = 1 - F(\tfrac12) = 1 - \tfrac14 = \tfrac34$.
- $P(0.2 < X \le 0.5) = 0.25 - 0.04 = 0.21$.
- $P(X = 0.5) = 0$, so "$X < 0.5$" and "$X \le 0.5$" have the same probability, $0.25$.

**Recognize it when** a value, cost, quality or type is "distributed on $[a, b]$", "drawn from $F$",
has "density $f$", or the question asks the probability that a variable is above or below a cutoff.

**Common mistakes.**
- Reading $f(x)$ as a probability (a density can exceed $1$).
- Forgetting that $F$ is $0$ below the support and $1$ above it.
- Worrying about ties between continuous draws; they have probability zero.

## Integrals from scratch

**Statement.**
1. *Definition.* For a continuous $g$ on $[a, b]$, cut the interval into $n$ pieces of width
   $\Delta = \tfrac{b - a}{n}$ with points $x_k = a + k\Delta$. The *integral* is the limit of the
   Riemann sums
   $$\int_a^b g(x)\,dx = \lim_{n\to\infty}\sum_{k=1}^{n} g(x_k)\,\Delta,$$
   the signed area between the graph of $g$ and the horizontal axis.
2. *Antiderivative.* $G$ is an antiderivative of $g$ if $G' = g$. Any two antiderivatives differ by a
   constant; the family is written $\int g(x)\,dx = G(x) + C$.
3. *Fundamental theorem of calculus (FTC).* (i) $\tfrac{d}{dx}\int_a^x g(t)\,dt = g(x)$.
   (ii) If $G' = g$, then $\int_a^b g(x)\,dx = G(b) - G(a) \equiv \big[G(x)\big]_a^b$.
4. *Rules.* Linearity $\int(\alpha g + \beta h) = \alpha\int g + \beta\int h$; additivity
   $\int_a^b + \int_b^c = \int_a^c$; and the power rule
   $$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad (n \neq -1), \qquad \int\frac{1}{x}\,dx = \ln x + C \quad (x > 0).$$
5. *Two techniques that reverse derivative rules.* Substitution (reverse chain rule):
   $\int g(\phi(x))\phi'(x)\,dx = G(\phi(x)) + C$. Integration by parts (reverse product rule):
   $\int_a^b u\,v'\,dx = \big[uv\big]_a^b - \int_a^b u'\,v\,dx$.

**Intuition.** An integral adds up many thin rectangles of height $g(x)$ and width $dx$. The FTC
says that adding up a rate gives the total change: if $g$ is the rate at which $G$ changes, the area
under $g$ from $a$ to $b$ is how much $G$ changed. Integration is differentiation run backwards,
which is why every derivative rule of [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]
gives an integration rule.

**Derivation.**
1. *FTC (i).* Let $A(x) = \int_a^x g(t)\,dt$. By additivity, $A(x+h) - A(x) = \int_x^{x+h}g(t)\,dt$, the area
   of a thin strip of width $h$. On $[x, x+h]$, $g$ lies between its minimum $m_h$ and maximum $M_h$,
   so the strip's area lies between $m_h h$ and $M_h h$ (rectangles below and above). Divide by $h > 0$:
   $m_h \le \tfrac{A(x+h) - A(x)}{h} \le M_h$. As $h \to 0$, continuity of $g$ squeezes both $m_h$ and $M_h$
   to $g(x)$. So $A'(x) = g(x)$.
2. *FTC (ii).* Both $A$ and $G$ have derivative $g$, so $(A - G)' = 0$. A function with zero derivative
   is constant (mean value theorem, [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]):
   $A(x) = G(x) + C$. At $x = a$: $0 = A(a) = G(a) + C$, so $C = -G(a)$ and $A(b) = G(b) - G(a)$.
3. *Power rule for integrals.* Differentiate the candidate: $\big(\tfrac{x^{n+1}}{n+1}\big)' = \tfrac{(n+1)x^n}{n+1} = x^n$
   (power rule for derivatives); so it is an antiderivative. For $n = -1$ the formula would divide by
   zero; instead $(\ln x)' = 1/x$ ([[Listas/theory/math/M01-derivatives#Chain rule|M01]]).
4. *Linearity.* The derivative of $\alpha G + \beta H$ is $\alpha g + \beta h$ (sum and constant-multiple rules).
5. *Integration by parts.* Integrate the product rule $(uv)' = u'v + uv'$ from $a$ to $b$ and use FTC (ii)
   on the left: $[uv]_a^b = \int u'v + \int uv'$; rearrange.
6. *A Riemann sum by hand.* For $\int_0^1 x\,dx$ with $n$ pieces: $\sum_{k=1}^n\tfrac{k}{n}\cdot\tfrac1n = \tfrac{1}{n^2}\sum_{k=1}^n k$.
   Pair the first and last terms, the second and second-to-last, ...: each pair sums to $n + 1$ and
   there are $n/2$ pairs, so $\sum_{k=1}^n k = \tfrac{n(n+1)}{2}$. The Riemann sum is $\tfrac{n+1}{2n} \to \tfrac12$,
   matching $\big[\tfrac{x^2}{2}\big]_0^1 = \tfrac12$.

**Generic illustration.**
- $\int_0^2(3x^2 - 4x + 1)\,dx$: antiderivative term by term $x^3 - 2x^2 + x$; evaluate
  $(8 - 8 + 2) - 0 = 2$.
- *Total cost from marginal cost.* Marginal cost $MC(q) = 4 + 2q$; the variable cost of the first $5$ units
  is $\int_0^5(4 + 2q)\,dq = [4q + q^2]_0^5 = 20 + 25 = 45$.
- *Substitution.* $\int_0^1 2x(1 + x^2)^3\,dx$: with $\phi = 1 + x^2$, $\phi' = 2x$, antiderivative
  $\tfrac{(1+x^2)^4}{4}$; value $\tfrac{16}{4} - \tfrac14 = \tfrac{15}{4}$.
- *By parts.* $\int_0^1 x\,e^x\,dx$ with $u = x$, $v = e^x$: $[x e^x]_0^1 - \int_0^1 e^x\,dx = e - (e - 1) = 1$.

**Recognize it when** an expectation, a probability or a total must be computed from a density or a
marginal quantity: "expected value of $v$ on $[a,b]$", "expected revenue", "consumer surplus",
"area under".

**Common mistakes.**
- Evaluating $G(a) - G(b)$ instead of $G(b) - G(a)$.
- Using the power rule with $n = -1$.
- Confusing the integration variable with the limit: in $\int_0^x t\,dt$ the answer is a function of $x$, not of $t$.

## The uniform distribution

**Statement.** $X$ is *uniform on* $[a, b]$ ($a < b$), written $X \sim U[a, b]$, if its density is constant
on the interval:

$$f(x) = \begin{cases}\dfrac{1}{b-a} & a \le x \le b,\\[2mm] 0 & \text{otherwise,}\end{cases}\qquad F(x) = \begin{cases}0 & x < a,\\[1mm] \dfrac{x-a}{b-a} & a \le x \le b,\\[2mm] 1 & x > b.\end{cases}$$

Then $E[X] = \tfrac{a+b}{2}$ and $\mathrm{Var}(X) = \tfrac{(b-a)^2}{12}$. The probability of a sub-interval is
its length divided by $b - a$. For $U[0,1]$: $f = 1$ and $F(x) = x$ on $[0,1]$.

**Intuition.** Every value in the interval is equally likely, so probability is proportional to
length and the mean is the midpoint.

**Derivation.**
1. *Normalization.* The density must integrate to $1$: $\int_a^b c\,dx = c(b-a) = 1 \Rightarrow c = \tfrac{1}{b-a}$.
2. *CDF.* For $a \le x \le b$: $F(x) = \int_a^x\tfrac{1}{b-a}\,dt = \tfrac{x - a}{b - a}$ (FTC (ii) with antiderivative $\tfrac{t}{b-a}$).
3. *Mean.* $E[X] = \int_a^b x\,\tfrac{1}{b-a}\,dx = \tfrac{1}{b-a}\big[\tfrac{x^2}{2}\big]_a^b = \tfrac{b^2 - a^2}{2(b-a)} = \tfrac{(b-a)(b+a)}{2(b-a)} = \tfrac{a+b}{2}$
   (difference of squares, cancel $b - a$).
4. *Variance.* $E[X^2] = \tfrac{1}{b-a}\big[\tfrac{x^3}{3}\big]_a^b = \tfrac{b^3 - a^3}{3(b-a)} = \tfrac{a^2 + ab + b^2}{3}$
   (using $b^3 - a^3 = (b-a)(a^2 + ab + b^2)$). Then
   $\mathrm{Var} = E[X^2] - (E[X])^2 = \tfrac{4a^2 + 4ab + 4b^2 - 3a^2 - 6ab - 3b^2}{12} = \tfrac{a^2 - 2ab + b^2}{12} = \tfrac{(b-a)^2}{12}$.
5. *Sub-interval.* For $a \le c < d \le b$: $P(c < X \le d) = F(d) - F(c) = \tfrac{d - c}{b - a}$.

**Generic illustration.** A buyer's value is $U[10, 30]$.
- $P(v > 25) = 1 - \tfrac{25 - 10}{20} = \tfrac14$; $E[v] = 20$; $\mathrm{Var}(v) = \tfrac{400}{12} \approx 33.3$.
- A seller who posts price $p \in [10, 30]$ sells with probability $P(v \ge p) = \tfrac{30 - p}{20}$, so expected
  revenue is $R(p) = \tfrac{p(30 - p)}{20}$.
- $R'(p) = \tfrac{30 - 2p}{20}$ (product rule or expand first); FOC gives $p = 15$, inside $[10, 30]$;
  $R'' = -\tfrac{1}{10} < 0$, so it is the maximum ([[Listas/theory/math/M02-optimization#First-order condition|M02]]).
  Expected revenue $\tfrac{15\cdot15}{20} = 11.25$, versus $10$ from the safe price $p = 10$.

**Recognize it when** a statement says "uniformly distributed", "equally likely on $[a,b]$", or "drawn
at random from an interval".

**Common mistakes.**
- Using $F(x) = x$ outside $U[0,1]$ (on $[a, b]$ it is $\tfrac{x-a}{b-a}$).
- Using density $1$ instead of $\tfrac{1}{b-a}$.
- Forgetting to cap $F$ at $0$ and $1$ when a cutoff lies outside the support.

## Expectations and conditional expectations

**Statement.** For a continuous $X$ with density $f$:

$$E[X] = \int x\,f(x)\,dx, \qquad E[g(X)] = \int g(x)\,f(x)\,dx .$$

Conditional on an event $\{X < c\}$ with $F(c) > 0$, $X$ has density $\tfrac{f(x)}{F(c)}$ for $x < c$ (and $0$
otherwise), so

$$E[X\mid X < c] = \frac{\int_{-\infty}^{c}x\,f(x)\,dx}{F(c)}, \qquad E[X\mid X > c] = \frac{\int_{c}^{\infty}x\,f(x)\,dx}{1 - F(c)}.$$

For $X \sim U[a, b]$ and $a < c \le b$: $E[X\mid X < c] = \tfrac{a + c}{2}$, and for $a \le c < b$:
$E[X\mid X > c] = \tfrac{c + b}{2}$. In particular, for $v \sim U[0,1]$: $E[v\mid v < x] = \tfrac{x}{2}$.

**Intuition.** Conditioning on "below $c$" discards the part of the distribution above $c$ and
rescales the rest so it integrates to one, exactly as in the finite case
([[Listas/theory/math/M06-probability#Conditional probability|M06]]). For a uniform distribution, the
conditional distribution is uniform on the smaller interval, so its mean is that interval's midpoint.
This is the computation behind "the average quality of the cars offered at price $p$" and "the
expected value of the highest rival given that I win".

**Derivation.**
1. *Conditional CDF.* For $t < c$: $P(X \le t\mid X < c) = \tfrac{P(X \le t,\ X < c)}{P(X < c)} = \tfrac{F(t)}{F(c)}$
   (definition of conditional probability; $\{X \le t\} \subseteq \{X < c\}$ when $t < c$).
2. *Conditional density.* Differentiate in $t$: $\tfrac{f(t)}{F(c)}$ ($F(c)$ is a constant).
3. *Conditional mean.* Integrate $t$ against that density: $\int_{-\infty}^c t\,\tfrac{f(t)}{F(c)}\,dt$, and pull
   out the constant $\tfrac{1}{F(c)}$.
4. *Uniform case.* $\int_a^c x\,\tfrac{1}{b-a}\,dx = \tfrac{c^2 - a^2}{2(b-a)}$ and $F(c) = \tfrac{c-a}{b-a}$. Divide:
   $\tfrac{c^2 - a^2}{2(c - a)} = \tfrac{(c-a)(c+a)}{2(c-a)} = \tfrac{a+c}{2}$. With $a = 0$, $b = 1$, $c = x$: $\tfrac{x}{2}$.
5. *Above a cutoff.* Same steps with $\{X > c\}$, probability $1 - F(c)$, giving $\tfrac{c+b}{2}$ for the uniform.
6. *Law of total expectation (check).* $E[X] = F(c)E[X\mid X < c] + (1 - F(c))E[X\mid X > c]$. Uniform on $[0,1]$:
   $c\cdot\tfrac{c}{2} + (1 - c)\tfrac{1 + c}{2} = \tfrac{c^2 + 1 - c^2}{2} = \tfrac12$ ✓.

**Generic illustration.**
- Quality $\theta \sim U[a, b]$; owners sell only if $\theta$ is below a price-related cutoff $c$. The
  average quality on offer is $E[\theta\mid\theta < c] = \tfrac{a + c}{2}$, which falls as $c$ falls: a lower
  cutoff leaves worse goods on the market.
- Non-uniform: $F(x) = x^2$ on $[0,1]$, $f(x) = 2x$. $E[X] = \int_0^1 2x^2\,dx = \tfrac23$.
  $E[X\mid X < c] = \tfrac{\int_0^c 2t^2\,dt}{c^2} = \tfrac{2c^3/3}{c^2} = \tfrac{2c}{3}$.
- $E[g(X)]$: for $X \sim U[0,1]$, $E[X^2] = \int_0^1 x^2\,dx = \tfrac13 \neq (E[X])^2 = \tfrac14$.

**Recognize it when** the question needs an average over the part of a distribution that satisfies
a condition: "the average value of the types who accept", "expected quality of the goods sold",
"expected payment given that the bidder wins", "the expected value of the other's type given it is
below my cutoff".

**Common mistakes.**
- Forgetting to divide by $F(c)$ (that gives $\int_{-\infty}^c x f$, which is not an average).
- Using the unconditional mean $\tfrac{a+b}{2}$ when the problem conditions on an event.
- Writing $E[X\mid X < c] = \tfrac{c}{2}$ when the support starts at $a \ne 0$.

## Probability that one draw beats the others

**Statement.** Let $X_1, \dots, X_n$ be independent draws from a continuous CDF $F$. For a number $x$:

$$P\big(X_j < x \ \text{for every } j \neq i\big) = F(x)^{\,n-1}.$$

Hence:
- the probability that $X_i$ is the highest, given $X_i = x$, is $F(x)^{n-1}$; unconditionally it is $\tfrac1n$;
- the maximum $M = \max_j X_j$ has CDF $F(x)^n$ and density $n\,F(x)^{n-1}f(x)$; for $U[0,1]$,
  $E[M] = \tfrac{n}{n+1}$;
- if the rivals act on their draws through a strictly increasing rule $\beta$ (e.g. a bid $\beta(X_j)$),
  a player who chooses the number $b$ beats a given rival iff $\beta(X_j) < b \iff X_j < \beta^{-1}(b)$, so
  $$P(\text{beat all } n-1 \text{ rivals with } b) = F\big(\beta^{-1}(b)\big)^{n-1},$$
  capped at $1$ when $b$ exceeds every possible rival choice.

**Intuition.** Beating all the others means beating each one, and the others are independent, so
the probabilities multiply ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]).
Each rival is below $x$ with probability $F(x)$, so $n-1$ rivals are all below with probability
$F(x)$ multiplied by itself $n-1$ times. When rivals translate draws into actions, you invert their
rule to ask which draws lead to an action below yours.

**Derivation.**
1. *Each rival.* $P(X_j < x) = F(x)$ (continuous, so $<$ and $\le$ agree).
2. *Independence.* The events $\{X_j < x\}$, $j \ne i$, are independent, so
   $P(\text{all } n-1) = \prod_{j\neq i}F(x) = F(x)^{n-1}$.
3. *Maximum.* $\{M \le x\} = \{X_j \le x \text{ for all } j\}$, probability $F(x)^n$. Differentiate with the
   chain rule ([[Listas/theory/math/M01-derivatives#Chain rule|M01]], outer $u^n$, inner $F$): density
   $nF(x)^{n-1}f(x)$.
4. *Unconditional probability of being highest.* Average step 2 over $X_i$'s own density:
   $\int F(x)^{n-1}f(x)\,dx = \big[\tfrac{F(x)^n}{n}\big] = \tfrac1n - 0$ (substitution with $\phi = F$). Symmetry
   gives the same answer: each of the $n$ draws is equally likely to be the highest.
5. *Expected maximum for $U[0,1]$.* Density $nx^{n-1}$; $E[M] = \int_0^1 x\cdot nx^{n-1}\,dx = n\big[\tfrac{x^{n+1}}{n+1}\big]_0^1 = \tfrac{n}{n+1}$.
6. *Through a strategy.* If $\beta$ is strictly increasing it has an inverse, and $\beta(X_j) < b \iff X_j < \beta^{-1}(b)$
   (apply the increasing function $\beta^{-1}$ to both sides; the direction is kept). Then steps 1–2 with
   $x = \beta^{-1}(b)$.

**Generic illustration.**
- Values $U[0,1]$, four bidders. A bidder with value $0.7$ has the highest value with probability
  $0.7^3 = 0.343$. Each bidder is highest with probability $\tfrac14$ before values are drawn. The highest of
  the four values is on average $\tfrac45$.
- Two rivals with values $U[0,1]$ each bid $0.6$ times their value. A bid $b \le 0.6$ beats one rival iff
  $0.6\,v_j < b \iff v_j < \tfrac{b}{0.6}$, probability $\tfrac{b}{0.6}$; it beats both with probability
  $\big(\tfrac{b}{0.6}\big)^2$. A bid above $0.6$ wins for sure. A bidder with value $v$ then expects
  $(v - b)\big(\tfrac{b}{0.6}\big)^2$ from a bid $b \le 0.6$ in a pay-your-bid format: a product of a win
  probability and a surplus ([[Listas/theory/math/M01-derivatives#Product and quotient rules|M01 · product rule]]).
- Non-uniform rivals with $F(x) = x^2$ on $[0,1]$, three of them: $P(\text{all below } 0.5) = (0.25)^3 \approx 0.0156$.

**Recognize it when** a player wins if her draw, bid, quality or score is the highest (or lowest)
among several independent draws: auctions, contests, procurement with the lowest cost winning, or
"the probability that no other firm has a lower cost".

**Common mistakes.**
- Using $F(x)^n$ (which includes the player herself) instead of $F(x)^{n-1}$.
- Forgetting to invert the rivals' rule: the probability concerns their *values* below $\beta^{-1}(b)$, not below $b$.
- Not capping the probability at $1$ when $b$ is above the highest possible rival action.
- For "lowest wins", using $F$ instead of $1 - F$: $P(\text{all rivals above } x) = (1 - F(x))^{n-1}$.

## Differentiating an integral

**Statement (Leibniz rule).** For differentiable limits $a(x), b(x)$ and an integrand $g(t, x)$ with a
continuous partial derivative in $x$:

$$\frac{d}{dx}\int_{a(x)}^{b(x)}g(t, x)\,dt = g\big(b(x), x\big)\,b'(x) - g\big(a(x), x\big)\,a'(x) + \int_{a(x)}^{b(x)}\frac{\partial g}{\partial x}(t, x)\,dt .$$

Special cases: $\tfrac{d}{dx}\int_0^x g(t)\,dt = g(x)$ (FTC (i)); $\tfrac{d}{dx}\int_x^{c}g(t)\,dt = -g(x)$;
$\tfrac{d}{dx}\int_a^b g(t, x)\,dt = \int_a^b\tfrac{\partial g}{\partial x}\,dt$ (fixed limits).

**Intuition.** Moving $x$ changes the integral in up to three ways: the upper end moves (adding a
strip of height $g$ at the top), the lower end moves (removing a strip at the bottom), and the
integrand itself shifts everywhere in between. When the choice variable is a cutoff (which types
act, which draws are accepted), the boundary terms are the marginal types, and setting the
derivative to zero says "the marginal type is indifferent".

**Derivation.**
1. *Variable upper limit, integrand free of $x$.* Let $G$ be an antiderivative of $g$; then
   $\int_a^{b(x)}g(t)\,dt = G(b(x)) - G(a)$ (FTC (ii)). Differentiate with the chain rule
   ([[Listas/theory/math/M01-derivatives#Chain rule|M01]]): $G'(b(x))\,b'(x) = g(b(x))\,b'(x)$.
2. *Variable lower limit.* $\int_{a(x)}^{b}g = G(b) - G(a(x))$, derivative $-g(a(x))\,a'(x)$. The minus sign:
   raising the lower limit removes area.
3. *Integrand depends on $x$ (fixed limits).* The difference quotient is
   $\int_a^b\tfrac{g(t, x+h) - g(t, x)}{h}\,dt$ (linearity of the integral). As $h \to 0$, the integrand
   tends to $\tfrac{\partial g}{\partial x}(t, x)$ ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]);
   under the stated continuity, the limit can be taken inside the integral.
4. *General case.* Write $\Phi(x) = H(a(x), b(x), x)$ with $H(\alpha, \beta, y) = \int_\alpha^\beta g(t, y)\,dt$ and add the
   three partial effects (total derivative, [[Listas/theory/math/M01-derivatives#Partial derivatives|M01]]):
   $\tfrac{\partial H}{\partial\beta}b' + \tfrac{\partial H}{\partial\alpha}a' + \tfrac{\partial H}{\partial y}$, which are steps 1, 2 and 3.

**Generic illustration.**

*A boundary term that vanishes.* $A(x) = \int_0^x(x - t)f(t)\,dt$ (the expected amount by which $x$
exceeds a random $t$, counting only $t < x$). Leibniz: boundary term $(x - x)f(x)\cdot 1 = 0$, plus
$\int_0^x\tfrac{\partial}{\partial x}(x - t)f(t)\,dt = \int_0^x f(t)\,dt = F(x)$. So $A'(x) = F(x)$. Check with
$U[0,1]$: $A(x) = \int_0^x(x - t)\,dt = x^2 - \tfrac{x^2}{2} = \tfrac{x^2}{2}$, and $A'(x) = x = F(x)$ ✓.

*Choosing a cutoff.* A firm observes a project's return $v$ (density $f$ on $[0,1]$) and invests, at cost
$k \in (0,1)$, only if $v \ge c$. Its expected profit as a function of the cutoff is
$\Pi(c) = \int_c^1(v - k)f(v)\,dv$.
- Leibniz (lower limit $c$, integrand free of $c$): $\Pi'(c) = -(c - k)f(c)$.
- FOC: $(c - k)f(c) = 0 \Rightarrow c = k$ (where $f(k) > 0$): the marginal project just breaks even.
- Sign: $\Pi'(c) > 0$ for $c < k$ (dropping loss-making projects helps) and $< 0$ for $c > k$, so $c = k$ is
  the maximum ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · monotonicity from the sign of the derivative]]).

**Recognize it when** a choice variable appears in the limits of an integral (a cutoff type, a
reserve price, a threshold strategy, a bid that determines which rival types you beat) or inside an
integrand you must differentiate, e.g. an expected payoff written as $\int$ over the opponent's types.

**Common mistakes.**
- Dropping the boundary term, or its minus sign at the lower limit.
- Differentiating with respect to the dummy variable $t$ instead of $x$.
- Forgetting the chain-rule factor $b'(x)$ when the limit is a function of the choice (e.g. $\beta^{-1}(b)$).

## Order statistics

**Statement.** Sort $n$ independent draws $X_1, \dots, X_n$ from a continuous CDF $F$ (density $f$) from
lowest to highest: $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$. $X_{(k)}$ is the *$k$-th order statistic*; the
highest is $X_{(n)}$ and the second-highest $X_{(n-1)}$. Their distributions:

| Object | CDF | Density |
|---|---|---|
| Highest $X_{(n)}$ | $F(x)^n$ | $n\,F(x)^{n-1}f(x)$ |
| Second-highest $X_{(n-1)}$ | $F(x)^n + n\,F(x)^{n-1}\big(1 - F(x)\big)$ | $n(n-1)\,F(x)^{n-2}\big(1 - F(x)\big)f(x)$ |
| Highest of the other $n-1$, $Y$ | $G(y) = F(y)^{n-1}$ | $g(y) = (n-1)F(y)^{n-2}f(y)$ |

For $U[0,1]$: $E[X_{(n)}] = \tfrac{n}{n+1}$, $E[X_{(n-1)}] = \tfrac{n-1}{n+1}$, and in general
$E[X_{(k)}] = \tfrac{k}{n+1}$ (on $U[a,b]$: $a + (b-a)\tfrac{k}{n+1}$). For the highest rival $Y$ and a
number $x$ with $G(x) > 0$:

$$E[Y\mid Y < x] = \frac{\int_0^x y\,g(y)\,dy}{G(x)} = x - \frac{\int_0^x G(y)\,dy}{G(x)}\qquad(\text{support starting at } 0).$$

**Intuition.** Order statistics describe "the best of $n$" and "the runner-up". The highest draw is
below $x$ only if all draws are; the second-highest is below $x$ if at most one draw is above it. For
uniform draws, the $n$ points cut $[0,1]$ into $n+1$ gaps that are equally long on average, each of
expected length $\tfrac{1}{n+1}$, so the $k$-th lowest point sits on average at $\tfrac{k}{n+1}$. In an
auction, the winner's value is the highest order statistic and the price in a second-price format is
the second-highest; the highest *rival* $Y$ is what a bidder must beat.

**Derivation.**
1. *Highest.* Shown in [[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|the previous section]]:
   $P(X_{(n)} \le x) = F(x)^n$; density by the chain rule.
2. *Second-highest, CDF.* $X_{(n-1)} \le x$ iff at most one draw exceeds $x$. Exactly zero above: $F^n$.
   Exactly one above: choose which of the $n$ draws it is ($n$ ways), that one above ($1 - F$), the other
   $n-1$ below ($F^{n-1}$), by independence: $nF^{n-1}(1 - F)$. The two cases are disjoint; add them.
3. *Second-highest, density.* Differentiate step 2 (power, product and chain rules,
   [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]):
   $nF^{n-1}f + n\big[(n-1)F^{n-2}f(1 - F) - F^{n-1}f\big] = n(n-1)F^{n-2}(1-F)f$, since $nF^{n-1}f - nF^{n-1}f = 0$.
4. *Uniform means.* With $F(x) = x$, $f = 1$ on $[0,1]$:
   - $E[X_{(n)}] = \int_0^1 x\cdot nx^{n-1}\,dx = \tfrac{n}{n+1}$ (power rule for integrals);
   - $E[X_{(n-1)}] = \int_0^1 x\cdot n(n-1)x^{n-2}(1 - x)\,dx = n(n-1)\int_0^1(x^{n-1} - x^n)\,dx = n(n-1)\big(\tfrac1n - \tfrac{1}{n+1}\big) = n(n-1)\tfrac{1}{n(n+1)} = \tfrac{n-1}{n+1}$.
   The general $\tfrac{k}{n+1}$ follows the same way from the density of $X_{(k)}$ (at least $k$ draws below $x$); the two cases above are the ones the course uses.
5. *Highest rival.* $Y = \max_{j\neq i}X_j$ is the highest of $n-1$ draws: step 1 with $n-1$ in place of $n$.
6. *Conditional mean of the highest rival.* By [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|conditional expectations]],
   $E[Y\mid Y < x] = \tfrac{1}{G(x)}\int_0^x y\,g(y)\,dy$. Integrate by parts
   ([[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|integrals]]) with $u = y$, $v = G$:
   $\int_0^x y\,g(y)\,dy = \big[yG(y)\big]_0^x - \int_0^x G(y)\,dy = xG(x) - \int_0^x G(y)\,dy$. Divide by $G(x)$.
7. *Uniform case of step 6.* $G(y) = y^{n-1}$, $\int_0^x y^{n-1}\,dy = \tfrac{x^n}{n}$, so
   $E[Y\mid Y < x] = x - \tfrac{x^n/n}{x^{n-1}} = x - \tfrac{x}{n} = \tfrac{(n-1)x}{n}$.

**Generic illustration.** Five values drawn from $U[0,1]$.
- Expected highest $\tfrac56 \approx 0.833$; expected second-highest $\tfrac46 \approx 0.667$; expected lowest $\tfrac16$.
- $P(\text{second-highest} \le 0.5) = 0.5^5 + 5\cdot0.5^4\cdot0.5 = \tfrac{1}{32} + \tfrac{5}{32} = \tfrac{6}{32} = 0.1875$.
- On $U[100, 160]$ instead, the expected highest is $100 + 60\cdot\tfrac56 = 150$.
- Non-uniform, one rival with $F(y) = y^2$ on $[0,1]$: $G = y^2$, and step 6 gives
  $E[Y\mid Y < x] = x - \tfrac{x^3/3}{x^2} = \tfrac{2x}{3}$, the same as the direct computation in
  [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|conditional expectations]] ✓.

**Recognize it when** a question asks for the expected value of the winner, the expected price paid
when the price is set by the runner-up, the expected revenue of an auction, or the expected
highest competing value given that a bidder wins.

**Common mistakes.**
- Using the highest order statistic where the price is set by the second-highest (or the reverse).
- Using $n$ draws for "the highest rival" (it is $n-1$).
- Forgetting the $n$ ways to choose which single draw lies above $x$ in the second-highest CDF.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Density and cumulative distribution

- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Integrals from scratch

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### The uniform distribution

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Expectations and conditional expectations

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 1|Question 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Probability that one draw beats the others

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Differentiating an integral

- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]

### Order statistics

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
<!-- used-in:end -->
