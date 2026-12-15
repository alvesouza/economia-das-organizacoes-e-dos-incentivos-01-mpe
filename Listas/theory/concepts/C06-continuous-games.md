---
tags: [theory, concept]
date: 2026-12-05
---

# Nash equilibrium in continuous games

When strategies are quantities, prices, efforts or contributions, a player has a continuum of
choices and the matrix gives way to calculus. Each player's best response is found from a
first-order condition, and a Nash equilibrium is a profile where every first-order condition holds
at once: a system of equations, solved by substitution, by a symmetric guess, or by summing. The
same machinery shows **why** equilibria are inefficient in public-good and commons problems: the
private first-order condition leaves out the effect on others. Reach for this note when payoffs
are formulas in continuous choices and a question asks for "the best-response function", "the
Nash equilibrium", "how the equilibrium changes with $n$", whether choices are "strategic
complements or substitutes", or how the equilibrium compares with the social optimum.

**Prerequisites:** [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · best-response correspondences]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash equilibrium]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03 · symmetric guess]] · [[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|M03 · sum trick]] · [[Listas/theory/math/M03-linear-systems#Intersection of two lines on a graph|M03 · intersecting lines]].
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 · Cournot]] · [[Notas/L02/L02-05-commons|L02 · the tragedy of the commons]] · [[Notas/L02/L02-01-best-response-rationalizability|L02 · best responses]] · [[Notas/L01/L01-07-cournot-iesds|L01 · Cournot by IESDS]].
**Books:** Tadelis §5.2 Nash Equilibrium: Some Classic Applications (p. 83; 5.2.2 The Tragedy of the Commons p. 84, 5.2.3 Cournot Duopoly p. 87, 5.2.4 Bertrand Duopoly p. 88), §4.3.4 The Cournot Duopoly Revisited (p. 73); Gibbons §1.2 Applications (p. 14; 1.2.A Cournot p. 14, 1.2.D The Problem of the Commons p. 27); MWG §12.C Static Models of Oligopoly (p. 387); Cabral §7.1 (p. 166, continuous strategies); Muñoz-Garcia & Toro-Gonzalez Ch. 2 (pp. 37–84).

## Best-response functions from first-order conditions

### Statement

Let player $i$ choose $x_i$ in an interval $X_i$ (typically $[0,\infty)$ or $[0,\bar x]$), and let
$u_i(x_i,x_{-i})$ be differentiable in $x_i$. Hold $x_{-i}$ fixed.

- If $u_i$ is **strictly concave** in $x_i$ ($\partial^2u_i/\partial x_i^2<0$), the best response
  $BR_i(x_{-i})$ is unique and is characterized by:
  - **interior:** $\dfrac{\partial u_i}{\partial x_i}=0$ at $x_i=BR_i(x_{-i})$ if that point lies inside $X_i$;
  - **lower corner:** $BR_i=0$ if $\dfrac{\partial u_i}{\partial x_i}\le0$ at $x_i=0$;
  - **upper corner:** $BR_i=\bar x$ if $\dfrac{\partial u_i}{\partial x_i}\ge0$ at $x_i=\bar x$.
- For the **linear-quadratic** payoff
  $$u_i(x_i,x_j)=(\alpha_i+\beta x_j)\,x_i-\tfrac{\gamma}{2}x_i^2,\qquad\gamma>0,$$
  the best response is the line, truncated at zero,
  $$BR_i(x_j)=\max\Bigl\{0,\ \frac{\alpha_i+\beta x_j}{\gamma}\Bigr\}.$$

### Intuition

A best response balances the marginal gain from doing a bit more against its marginal cost, holding
the others fixed. Concavity makes the marginal net gain fall as the player does more, so there is
exactly one point where it crosses zero, unless it is already negative at zero (do nothing) or
still positive at the cap (do the most). The best-response function records that balancing point
for every possible choice of the others.

### Derivation

**The recipe, step by step** ([[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]]):

1. Write $u_i$ with the rivals' choices treated as **constants**.
2. Expand products so every term is a constant times a power of $x_i$.
3. Differentiate term by term with respect to $x_i$: the derivative of $c\,x_i^n$ is $c\,n\,x_i^{n-1}$
   (power rule); terms without $x_i$ have derivative zero
   ([[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]];
   [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]).
4. Set the derivative to zero (FOC) and solve for $x_i$
   ([[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]).
5. Check the SOC: second derivative negative
   ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]]).
6. Check the bounds: if the solution is below the lower bound or above the upper bound, the best
   response is the bound ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).

**Applied to the linear-quadratic payoff.**

1. Expand: $u_i=\alpha_ix_i+\beta x_jx_i-\tfrac\gamma2x_i^2$.
2. Differentiate term by term in $x_i$: $\alpha_ix_i\mapsto\alpha_i$; $\beta x_j\,x_i\mapsto\beta x_j$
   ($\beta x_j$ is a constant here); $\tfrac\gamma2x_i^2\mapsto\tfrac\gamma2\cdot2x_i=\gamma x_i$. So
   $$\frac{\partial u_i}{\partial x_i}=\alpha_i+\beta x_j-\gamma x_i .$$
3. FOC: $\alpha_i+\beta x_j-\gamma x_i=0$. Add $\gamma x_i$ to both sides: $\gamma x_i=\alpha_i+\beta x_j$.
   Divide by $\gamma>0$: $x_i=(\alpha_i+\beta x_j)/\gamma$.
4. SOC: $\partial^2u_i/\partial x_i^2=-\gamma<0$ ✓.
5. Lower corner: if $\alpha_i+\beta x_j\le0$, then at $x_i=0$ the derivative is
   $\alpha_i+\beta x_j\le0$, and since the derivative falls as $x_i$ rises (slope $-\gamma$), it is
   negative for every $x_i>0$: the payoff decreases on $[0,\infty)$ and $BR_i=0$.

**Why the corner rule works in general.** Strict concavity means $\partial u_i/\partial x_i$ is
strictly decreasing in $x_i$. If it is $\le0$ at $x_i=0$, it is $<0$ on $(0,\infty)$, so the payoff is
decreasing there and $0$ is best. If it is $\ge0$ at $\bar x$, it is $>0$ on $[0,\bar x)$, so the payoff
is increasing and $\bar x$ is best.

### Generic illustration

**Linear-quadratic.** $u_i(x_i,x_j)=(6+x_j)\,x_i-2x_i^2$, $x_i\ge0$ ($\alpha=6$, $\beta=1$, $\gamma=4$).

- $\partial u_i/\partial x_i=6+x_j-2\cdot2x_i=6+x_j-4x_i$.
- FOC: $4x_i=6+x_j$, so $BR_i(x_j)=\dfrac{6+x_j}{4}=1.5+0.25\,x_j$.
- SOC: $-4<0$. Corner: $6+x_j>0$ for every $x_j\ge0$, so the lower corner never binds.
- Values: $BR_i(0)=1.5$, $BR_i(2)=2$, $BR_i(10)=4$.

**With an upper bound.** Same payoff with $x_i\in[0,\tfrac74]$. The interior formula exceeds
$\tfrac74$ when $\tfrac{6+x_j}4>\tfrac74$, i.e. $6+x_j>7$, i.e. $x_j>1$. There the derivative at the
cap is $6+x_j-4\cdot\tfrac74=x_j-1>0$, so the payoff is still rising at the cap:

$$BR_i(x_j)=\min\Bigl\{\tfrac74,\ \tfrac{6+x_j}{4}\Bigr\}=\begin{cases}\tfrac{6+x_j}4&x_j\le1\\[2pt] \tfrac74&x_j>1\end{cases}$$

**Not polynomial: a square root.** Two firms choose sales effort $x_i\ge0$. Effort brings returns
$8\sqrt{x_i}$, and each unit of effort costs $3+x_j$ (the rival's effort bids up the same scarce
staff):

$$u_i(x_i,x_j)=8\sqrt{x_i}-(3+x_j)\,x_i=8x_i^{1/2}-(3+x_j)\,x_i .$$

1. Differentiate: $8x_i^{1/2}\mapsto8\cdot\tfrac12x_i^{-1/2}=\dfrac{4}{\sqrt{x_i}}$ (power rule with
   $n=\tfrac12$); $(3+x_j)x_i\mapsto3+x_j$. So $\partial u_i/\partial x_i=\dfrac4{\sqrt{x_i}}-(3+x_j)$.
2. FOC: $\dfrac4{\sqrt{x_i}}=3+x_j$. Multiply both sides by $\sqrt{x_i}>0$: $4=(3+x_j)\sqrt{x_i}$.
   Divide by $3+x_j>0$: $\sqrt{x_i}=\dfrac4{3+x_j}$. Square both sides (both are positive):
   $$BR_i(x_j)=\frac{16}{(3+x_j)^2}.$$
3. SOC: differentiate $4x_i^{-1/2}$ again: $4\cdot(-\tfrac12)x_i^{-3/2}=-2x_i^{-3/2}<0$ ✓.
4. Corner: as $x_i\to0$ the marginal return $4/\sqrt{x_i}$ grows without bound, so it exceeds any
   finite cost: $x_i=0$ is never optimal and the best response is always interior.
- Values: $BR_i(0)=\tfrac{16}9\approx1.78$; $BR_i(1)=\tfrac{16}{16}=1$; $BR_i(5)=\tfrac{16}{64}=0.25$.

### Recognize it when

- Payoffs are formulas in continuous choices ($q_i$, $p_i$, $e_i$, $g_i$, $t_i\ge0$).
- "Find the best-response (reaction) function", "what is $i$'s optimal choice given $x_j$?".
- A strategy set with a lower bound (non-negativity) or a cap (hours in a day, a budget, a legal
  limit).

### Common mistakes

- Differentiating with respect to the wrong variable, or treating $x_j$ as a function of $x_i$.
- Dropping the corner: reporting $(\alpha_i+\beta x_j)/\gamma$ where it is negative, or above a cap.
- Forgetting the SOC, so a minimum is reported as a best response.
- Errors with fractional powers: $\frac{d}{dx}x^{1/2}=\tfrac12x^{-1/2}$, not $\tfrac12x^{1/2}$.

## Solving for the equilibrium

### Statement

A profile $x^*$ is a Nash equilibrium iff $x_i^*=BR_i(x_{-i}^*)$ for every $i$: every player's
first-order (or corner) condition holds **at the same profile**. With two players and linear best
responses, the equilibrium is the intersection of two lines
([[Listas/theory/math/M03-linear-systems#Intersection of two lines on a graph|M03]]). For the
linear-quadratic game with $\gamma^2\ne\beta^2$, the interior candidate is

$$x_1^*=\frac{\gamma\alpha_1+\beta\alpha_2}{\gamma^2-\beta^2},\qquad x_2^*=\frac{\gamma\alpha_2+\beta\alpha_1}{\gamma^2-\beta^2},$$

and it is the equilibrium if both components are nonnegative (and within any caps). If one is
negative, the equilibrium has that player at a corner.

### Intuition

Each best-response function answers "what would I do if I knew your choice?". An equilibrium is a
pair of choices that answer each other: my choice is right given yours and yours given mine.
Graphically, it is where the two reaction curves cross; algebraically, it is the solution of the
system formed by the first-order conditions.

### Derivation

**Several FOCs at once** ([[Listas/theory/math/M09-multivariable-optimization#Several first-order conditions at once|M09]]). **Substitution for the linear-quadratic game**
([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]]).

1. The two best responses (interior): $\gamma x_1=\alpha_1+\beta x_2$ and $\gamma x_2=\alpha_2+\beta x_1$.
2. From the second, $x_2=(\alpha_2+\beta x_1)/\gamma$.
3. Substitute into the first: $\gamma x_1=\alpha_1+\beta\,\dfrac{\alpha_2+\beta x_1}{\gamma}$.
4. Multiply both sides by $\gamma$: $\gamma^2x_1=\gamma\alpha_1+\beta\alpha_2+\beta^2x_1$.
5. Subtract $\beta^2x_1$: $(\gamma^2-\beta^2)\,x_1=\gamma\alpha_1+\beta\alpha_2$.
6. Divide by $\gamma^2-\beta^2\ne0$: $x_1^*=\dfrac{\gamma\alpha_1+\beta\alpha_2}{\gamma^2-\beta^2}$; swap the
   indices for $x_2^*$.

If $\gamma^2=\beta^2$ the two lines are parallel or identical: no solution or a continuum.

**Corners: the procedure.**

1. Solve for the interior candidate.
2. If a component is negative (or above a cap), that player is at the corner in any equilibrium
   near it: set her choice to the bound.
3. Compute the other player's best response to the bound.
4. Verify that the cornered player's best response to that choice is indeed the bound.

**Uniqueness.** With linear best responses, two lines with different slopes cross exactly once; with
truncation, check the candidate corners as well. With nonlinear best responses, solve
$x=BR(x)$ for symmetric equilibria and argue that the solution is unique (for example because one
side is strictly increasing and the other strictly decreasing), then check for asymmetric ones.

**Verification.** Plug the candidate back into each best response; both must hold exactly.

### Generic illustration

**Asymmetric linear.** $u_1=(8+x_2)\,x_1-2x_1^2$ and $u_2=(5+x_1)\,x_2-2x_2^2$ ($\alpha_1=8$,
$\alpha_2=5$, $\beta=1$, $\gamma=4$).

- Best responses: $x_1=\dfrac{8+x_2}4$, $x_2=\dfrac{5+x_1}4$.
- Substitute: $x_1=\dfrac{8+\frac{5+x_1}4}4$. Multiply numerator and denominator by 4:
  $x_1=\dfrac{32+5+x_1}{16}=\dfrac{37+x_1}{16}$.
- Multiply by 16: $16x_1=37+x_1$; subtract $x_1$: $15x_1=37$; $x_1^*=\tfrac{37}{15}\approx2.47$.
- Back-substitute: $x_2^*=\dfrac{5+\frac{37}{15}}4=\dfrac{\frac{75+37}{15}}4=\dfrac{112}{60}=\tfrac{28}{15}\approx1.87$.
- Formula check: $x_1^*=\dfrac{4\cdot8+1\cdot5}{16-1}=\tfrac{37}{15}$ ✓; $x_2^*=\dfrac{4\cdot5+8}{15}=\tfrac{28}{15}$ ✓.
- Verification: $\dfrac{8+\frac{28}{15}}4=\dfrac{148/15}{4}=\tfrac{37}{15}$ ✓.

**A corner equilibrium.** $u_1=(8-2x_2)\,x_1-2x_1^2$ and $u_2=(2-2x_1)\,x_2-2x_2^2$ ($\beta=-2$,
$\gamma=4$, $\alpha_1=8$, $\alpha_2=2$).

- Best responses: $BR_1(x_2)=\max\{0,\,2-\tfrac12x_2\}$, $BR_2(x_1)=\max\{0,\,\tfrac12-\tfrac12x_1\}$.
- Interior candidate: $x_1^*=\dfrac{4\cdot8+(-2)\cdot2}{16-4}=\tfrac{28}{12}=\tfrac73$,
  $x_2^*=\dfrac{4\cdot2+(-2)\cdot8}{12}=-\tfrac8{12}=-\tfrac23<0$: not feasible.
- Set $x_2=0$: $BR_1(0)=2$. Check player 2: $BR_2(2)=\max\{0,\tfrac12-1\}=0$ ✓.
- Equilibrium: $(x_1,x_2)=(2,0)$. The other corner fails: $x_1=0$ gives $BR_2(0)=\tfrac12$, and
  $BR_1(\tfrac12)=\tfrac74\ne0$.

**Nonlinear.** The sales-effort game $u_i=8\sqrt{x_i}-(3+x_j)x_i$, with $BR_i(x_j)=16/(3+x_j)^2$.

- Symmetric guess $x_1=x_2=x$ ([[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03]]):
  $x=\dfrac{16}{(3+x)^2}$; multiply by $(3+x)^2$: $x(3+x)^2=16$.
- Try $x=1$: $1\cdot4^2=16$ ✓. So $x^*=1$.
- Unique symmetric solution: $x(3+x)^2$ is a product of two positive increasing functions on
  $x>0$, hence strictly increasing, so it takes the value 16 only once.
- Asymmetric equilibria would need $x_1=BR(x_2)$ and $x_2=BR(x_1)$ with $x_1\ne x_2$, i.e. a
  solution of $x=BR(BR(x))$ other than $x=1$. A numerical scan of $BR(BR(x))-x$ on $[0,10]$ changes
  sign only at $x=1$, and iterating the best response from $0$ oscillates into 1
  ($0\to1.78\to0.70\to1.17\to0.92\to1.04\to\dots$; near 1 the slope of $BR$ is
  $-32/(3+1)^3=-\tfrac12$, so each step halves the distance). So $(1,1)$ is the equilibrium, with
  payoff $8\cdot1-(3+1)\cdot1=4$ each.

### Recognize it when

- "Find the Nash equilibrium" after (or instead of) "find the best responses" in a continuous game.
- Two reaction lines to be drawn and intersected.
- Asymmetric parameters (different costs, values, weights) across players.

### Common mistakes

- Solving each player's FOC with the other's choice set to the **equilibrium of a different
  game** (for example the symmetric one when the game is asymmetric).
- Reporting a negative candidate as the equilibrium instead of moving to the corner.
- Forgetting to verify: plug the answer back into **both** best responses.
- Squaring an equation without checking signs, which can introduce a spurious root.

## Symmetric equilibria and n players

### Statement

A game is **symmetric** if all players have the same strategy set and
$u_i(x_i,x_{-i})$ is the same function for every $i$ and does not depend on the **order** of the
others' choices. Then:

- the **symmetric guess** $x_1=\dots=x_n=x$ turns $n$ first-order conditions into **one** equation in
  $x$ ([[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03]]);
- the **sum trick** adds the $n$ first-order conditions to get one equation in the total
  $X=\sum_ix_i$ ([[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|M03]]);
- **subtracting** two players' first-order conditions shows whether every interior equilibrium is
  symmetric.

For the aggregate linear-quadratic game $u_i=(\alpha+\beta X_{-i})\,x_i-\tfrac\gamma2x_i^2$, with
$X_{-i}=\sum_{j\ne i}x_j$ and $\gamma>(n-1)\beta$, $\gamma+\beta\ne0$:

$$x^*=\frac{\alpha}{\gamma-(n-1)\beta},\qquad X^*=\frac{n\,\alpha}{\gamma-(n-1)\beta}.$$

### Intuition

In a symmetric game the players face identical problems, so it is natural to look for an
equilibrium in which they make identical choices; that collapses $n$ unknowns to one. The guess is
a shortcut, not a theorem: a symmetric game can also have asymmetric equilibria (corners, multiple
crossings), and the subtraction step is what rules them out when they do not exist.

### Derivation

**First-order condition of player $i$.** Holding $X_{-i}$ fixed, differentiate
$(\alpha+\beta X_{-i})x_i-\tfrac\gamma2x_i^2$ in $x_i$: $\alpha+\beta X_{-i}-\gamma x_i=0$.

**Symmetric guess.** Set $x_j=x$ for all $j$, so $X_{-i}=(n-1)x$:

$$\alpha+\beta(n-1)x-\gamma x=0\ \Longrightarrow\ \bigl(\gamma-(n-1)\beta\bigr)x=\alpha\ \Longrightarrow\ x^*=\frac{\alpha}{\gamma-(n-1)\beta}$$

(collect the terms in $x$, then divide by the coefficient, which is positive by assumption).

**Sum trick (same result, no guess needed).** Add the $n$ FOCs:
$\sum_i\alpha+\beta\sum_iX_{-i}-\gamma\sum_ix_i=0$. Each $x_j$ appears in $X_{-i}$ for the $n-1$ players
$i\ne j$, so $\sum_iX_{-i}=(n-1)X$. Hence $n\alpha+\beta(n-1)X-\gamma X=0$, and
$X^*=\dfrac{n\alpha}{\gamma-(n-1)\beta}$; dividing by $n$ recovers $x^*$ when choices are equal.

**Subtraction: every interior equilibrium is symmetric.** Write the FOCs of players $i$ and $k$ and
subtract:

$$\beta\,(X_{-i}-X_{-k})-\gamma\,(x_i-x_k)=0 .$$

$X_{-i}$ and $X_{-k}$ share every term except that $X_{-i}$ contains $x_k$ and $X_{-k}$ contains
$x_i$: $X_{-i}-X_{-k}=x_k-x_i$. So $-\beta(x_i-x_k)-\gamma(x_i-x_k)=0$, i.e.
$(\beta+\gamma)(x_i-x_k)=0$; with $\beta+\gamma\ne0$, $x_i=x_k$.

**When no equilibrium exists.** With complements ($\beta>0$) and $\gamma\le(n-1)\beta$, the
coefficient $\gamma-(n-1)\beta$ is not positive: the more the others do, the more each wants to do,
by enough that best responses never settle. Adding players can destroy the equilibrium.

**How the equilibrium moves with $n$.** $x^*$ depends on $n$ only through $(n-1)\beta$ in the
denominator: with complements ($\beta>0$) each player does **more** as $n$ grows; with substitutes
($\beta<0$) each does **less**, while the total $X^*=n x^*$ still grows.

### Generic illustration

$u_i=(6+\tfrac12X_{-i})\,x_i-2x_i^2$ with $n=5$ ($\alpha=6$, $\beta=\tfrac12$, $\gamma=4$).

- FOC: $6+\tfrac12X_{-i}-4x_i=0$.
- Symmetric guess, $X_{-i}=4x$: $6+2x-4x=0$, so $2x=6$, $x^*=3$.
- Sum trick: $5\cdot6+\tfrac12\cdot4X-4X=0$, i.e. $30-2X=0$, $X^*=15=5\cdot3$ ✓.
- Check player 1's FOC at the profile: $6+\tfrac12\cdot12-4\cdot3=6+6-12=0$ ✓.
- Existence condition: $\gamma>(n-1)\beta\iff4>\tfrac{n-1}2\iff n<9$. With $n\ge9$ players this game has
  no equilibrium with finite choices.

With substitutes instead, $u_i=(6-\tfrac12X_{-i})x_i-2x_i^2$ and $n=5$: $x^*=\dfrac{6}{4+2}=1$,
$X^*=5$; with $n=2$: $x^*=\dfrac6{4.5}=\tfrac43$, $X^*=\tfrac83$. Each player does less as $n$ rises,
the total rises.

### Recognize it when

- "$n$ identical players/firms/countries", "what happens as $n$ grows?".
- A payoff that depends on the others only through their **sum** (or average).
- A symmetric two-player game where the question asks for "the" equilibrium.

### Common mistakes

- Imposing symmetry **before** differentiating (setting $x_j=x_i$ in the payoff and then
  differentiating in $x_i$ counts the rivals' choices as one's own).
- Writing $X_{-i}=nx$ instead of $(n-1)x$.
- Assuming the symmetric equilibrium is the only one without the subtraction check or a corner
  check.
- Using the formula where the denominator is not positive.

## Strategic complements and substitutes

### Statement

With $u_i$ twice differentiable and strictly concave in own choice:

- choices are **strategic complements** if $\dfrac{\partial^2u_i}{\partial x_i\,\partial x_j}>0$: the
  rival doing more raises my **marginal** payoff, and my best response **increases** in $x_j$;
- **strategic substitutes** if $\dfrac{\partial^2u_i}{\partial x_i\,\partial x_j}<0$: my best response
  **decreases** in $x_j$ (Tadelis p. 93).

The slope of the best response is

$$BR_i'(x_j)=-\,\frac{\partial^2u_i/\partial x_i\,\partial x_j}{\partial^2u_i/\partial x_i^2}.$$

A positive cross partial is the smooth form of **increasing differences** ([[Listas/theory/math/M09-multivariable-optimization#Monotone transformations and increasing differences|M09]]). Examples: Cournot quantities are substitutes
([[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07]]); differentiated-product Bertrand prices
are complements ([[Listas/theory/concepts/C08-bertrand#Differentiated products|C08]]); the commons is a
game of substitutes; team efforts with complementary inputs are complements.

### Intuition

The sign is about **margins**, not levels. My rival's output lowers my profit (a level effect) and
also lowers my gain from one more unit (a marginal effect), so I respond by producing less:
substitutes. A partner's effort may raise the return to my own effort: I respond by working more:
complements. Whether the rival's action helps or hurts me is a separate question from which way I
respond.

### Derivation

**The slope of a best response by implicit differentiation** ([[Listas/theory/math/M09-multivariable-optimization#Implicit differentiation and comparative statics|M09 · implicit differentiation]]).

1. At the best response the FOC holds identically in $x_j$:
   $\dfrac{\partial u_i}{\partial x_i}\bigl(BR_i(x_j),\,x_j\bigr)=0$ for every $x_j$.
2. Differentiate both sides with respect to $x_j$. The left side depends on $x_j$ in two ways:
   through its first argument $BR_i(x_j)$ and directly through its second argument. By the chain rule
   ([[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]];
   [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]):
   $$\frac{\partial^2u_i}{\partial x_i^2}\cdot BR_i'(x_j)+\frac{\partial^2u_i}{\partial x_i\,\partial x_j}=0 .$$
3. Solve for $BR_i'$: subtract the second term and divide by $\partial^2u_i/\partial x_i^2\ne0$.
4. Sign: the SOC makes $\partial^2u_i/\partial x_i^2<0$, so the minus sign and the negative
   denominator cancel: $\operatorname{sign}BR_i'=\operatorname{sign}\dfrac{\partial^2u_i}{\partial x_i\,\partial x_j}$.

**Linear-quadratic case.** $u_i=(\alpha_i+\beta x_j)x_i-\tfrac\gamma2x_i^2$: $\partial u_i/\partial x_i=\alpha_i+\beta x_j-\gamma x_i$;
differentiate in $x_j$: cross partial $=\beta$; differentiate in $x_i$: $-\gamma$. So
$BR_i'=-\beta/(-\gamma)=\beta/\gamma$, matching the line $(\alpha_i+\beta x_j)/\gamma$. Complements iff
$\beta>0$.

**Why the slope magnitude matters.** If both best responses have slope of absolute value below 1,
they cross once, and iterated elimination (or repeated best-responding) converges to the crossing,
because each step multiplies the distance to it by the slope
([[Listas/theory/concepts/C03-iesds#IESDS in continuous games|C03 · IESDS in continuous games]]).

### Generic illustration

**The sales-effort game** $u_i=8x_i^{1/2}-(3+x_j)x_i$.

- $\partial u_i/\partial x_i=4x_i^{-1/2}-3-x_j$.
- Cross partial: differentiate in $x_j$: $-1<0$. **Substitutes.**
- Own second derivative: $-2x_i^{-3/2}$.
- Slope formula: $BR_i'=-\dfrac{-1}{-2x_i^{-3/2}}=-\dfrac{x_i^{3/2}}{2}$. At the best response
  $x_i=16/(3+x_j)^2$, $x_i^{3/2}=\bigl(4/(3+x_j)\bigr)^3=64/(3+x_j)^3$, so $BR_i'=-32/(3+x_j)^3$.
- Direct check: $\dfrac{d}{dx_j}16(3+x_j)^{-2}=16\cdot(-2)(3+x_j)^{-3}\cdot1=-32(3+x_j)^{-3}$ (chain rule
  with inner function $3+x_j$) ✓.

**Two linear games side by side.** $u_i=(6+x_j)x_i-2x_i^2$ has slope $+\tfrac14$ (complements:
reaction lines slope up); $u_i=(6-x_j)x_i-2x_i^2$ has slope $-\tfrac14$ (substitutes: reaction lines
slope down). Their symmetric equilibria: $x=\tfrac{6+x}4\Rightarrow x=2$; $x=\tfrac{6-x}4\Rightarrow5x=6\Rightarrow x=\tfrac65$.
Same stand-alone incentive $\alpha=6$, but complementarity pushes the equilibrium up and
substitutability pushes it down.

### Recognize it when

- "Are the strategies strategic complements or substitutes?", "how does $i$ respond if $j$ increases
  $x_j$?", "do the reaction curves slope up or down?".
- A payoff with an interaction term $x_ix_j$ (its coefficient's sign decides) or a cost/price that
  depends on the rival's choice.
- Comparative statics questions: a shock to one player and the ripple through the other's response.

### Common mistakes

- Reading the sign of $\partial u_i/\partial x_j$ (does the rival hurt me?) instead of the cross partial
  (does the rival change my margin?).
- Forgetting the denominator's sign in the slope formula.
- Assuming substitutes means "the products are substitutes": the term is about best responses.

## Public goods and the commons

### Statement

**Public good.** Each of $n$ players contributes $g_i\ge0$ at unit cost $c$; everyone enjoys a benefit
$B(G)$ of the total $G=\sum_jg_j$, with $B'>0$, $B''<0$:

$$u_i=B(G)-c\,g_i .$$

- **Equilibrium:** a contributor ($g_i>0$) satisfies $B'(G^*)=c$; a non-contributor satisfies
  $B'(G^*)\le c$.
- **Social optimum** (maximize $\sum_iu_i=nB(G)-cG$): $n\,B'(G^{**})=c$ (Samuelson's rule).
- Since $B'$ is decreasing and $nB'(G^{**})=c=B'(G^*)$ means $B'(G^{**})<B'(G^*)$, it follows that
  $G^{**}>G^*$: **under-provision**.

**Commons.** Each player uses $x_i\ge0$ with private benefit $f(x_i)$ ($f''<0$), and **every** player
bears a damage $D(X)$ of the total use $X=\sum_jx_j$ ($D'>0$, $D''\ge0$):

$$u_i=f(x_i)-D(X).$$

- **Equilibrium:** $f'(x_i)=D'(X)$.
- **Social optimum** (maximize $\sum_if(x_i)-nD(X)$): $f'(x_i)=n\,D'(X)$.
- The private condition charges each user **one** share of the marginal damage; the social condition
  charges all $n$: **over-use** (Tadelis's clean-air game, pp. 84–87; Gibbons's village green, pp. 27–29).

### Intuition

In both problems a player's choice spills over onto everyone else, and the first-order condition of
a self-interested player counts only her own slice. A contribution to a public good benefits $n$
people but is paid by one, so too little is contributed; a unit of a common resource harms $n$
people but benefits one, so too much is used. The equilibrium is a social dilemma in continuous
strategies ([[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02]]).

### Derivation

**Public good, player $i$'s FOC.** $G$ depends on $g_i$ with $\partial G/\partial g_i=1$. By the chain
rule ([[Listas/theory/math/M01-derivatives#Chain rule|M01]]):
$\dfrac{\partial u_i}{\partial g_i}=B'(G)\cdot1-c$. Interior: $B'(G)=c$. Corner at $g_i=0$: the derivative
at zero must be $\le0$, i.e. $B'(G)\le c$
([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]). SOC:
$B''(G)<0$ ✓.

**Public good, the planner's FOC.** $W=nB(G)-c\sum_jg_j$; differentiate in $g_i$: $nB'(G)-c=0$.

**Comparison.** $B'(G^*)=c$ and $B'(G^{**})=c/n<c$. A strictly decreasing $B'$ takes a smaller value
only at a larger argument, so $G^{**}>G^*$.

**Commons, user $i$'s FOC.** $\dfrac{\partial u_i}{\partial x_i}=f'(x_i)-D'(X)\cdot\dfrac{\partial X}{\partial x_i}=f'(x_i)-D'(X)=0$.
**Planner:** $\dfrac{\partial}{\partial x_i}\Bigl[\sum_kf(x_k)-nD(X)\Bigr]=f'(x_i)-nD'(X)=0$ (only the $k=i$
term of the sum contains $x_i$).

### Generic illustration

**A public good.** $u_i=4\sqrt G-g_i$, $n$ players ($B(G)=4G^{1/2}$, $c=1$).

- $B'(G)=4\cdot\tfrac12G^{-1/2}=\dfrac2{\sqrt G}$ (power rule).
- Equilibrium: $\dfrac2{\sqrt G}=1\Rightarrow\sqrt G=2\Rightarrow G^*=4$, **whatever $n$ is**. Any
  profile with $g_i\ge0$ and $\sum g_i=4$ is an equilibrium: contributors satisfy the FOC with
  equality, and non-contributors satisfy $B'(4)=1\le1$. The symmetric one is $g_i=4/n$.
- Optimum: $n\cdot\dfrac2{\sqrt G}=1\Rightarrow\sqrt G=2n\Rightarrow G^{**}=4n^2$.
- With $n=2$: symmetric equilibrium $g_i=2$, payoff $4\sqrt4-2=6$; symmetric optimum $g_i=8$, payoff
  $4\sqrt{16}-8=8>6$. Both players gain by contributing more together; neither gains by doing so
  alone.
- Adding players does not raise total provision at all: each new player's contribution is offset
  one for one by the others' (free riding).

**A commons.** $u_i=10x_i-\tfrac12x_i^2-\tfrac14X^2$, $n=2$ (private benefit $f(x)=10x-\tfrac12x^2$,
damage $D(X)=\tfrac14X^2$ borne by each user).

- User $i$'s derivative: $10-x_i-\tfrac14\cdot2X\cdot\dfrac{\partial X}{\partial x_i}=10-x_i-\tfrac12X$.
- Symmetric equilibrium ($X=2x$): $10-x-x=0\Rightarrow x^*=5$, $X^*=10$. SOC: $-1-\tfrac12<0$ ✓.
  Subtracting the two FOCs gives $-(x_1-x_2)=0$, so the equilibrium is symmetric.
- Planner: $10-x_i-2\cdot\tfrac12X=10-x_i-X=0$; symmetric: $10-x-2x=0\Rightarrow x^{**}=\tfrac{10}3$.
- Payoffs: at $x=5$: $50-12.5-\tfrac14\cdot100=12.5$; at $x=\tfrac{10}3$:
  $\tfrac{100}3-\tfrac{50}9-\tfrac14\cdot\tfrac{400}9=\tfrac{300-50-100}9=\tfrac{150}9=\tfrac{50}3\approx16.7$.
  Equal restraint makes both better off.
- General $n$ (same functions): equilibrium $x^*=\dfrac{10}{1+n/2}$, optimum $x^{**}=\dfrac{10}{1+n^2/2}$;
  the gap widens with $n$ because the planner's damage weight grows like $n^2$ and the user's like $n$.

### Recognize it when

- "Contribute", "public good", "shared resource", "pollution", "fishing", "grazing", "free ride",
  "the tragedy of the commons".
- Payoffs that depend on the **total** of everyone's choices in a term each player cannot appropriate.
- A question asks to compare the equilibrium with what "a planner" or "the group" would choose, or
  whether the equilibrium is Pareto optimal.

### Common mistakes

- Forgetting the chain-rule factor $\partial G/\partial g_i=1$ or $\partial X/\partial x_i=1$ (or, with
  $X^2$, forgetting the 2 from the power rule).
- Writing the planner's FOC with one copy of the damage instead of $n$ (or one copy of the benefit
  instead of $n$).
- Claiming a unique equilibrium in a linear-cost public-good game when only the total is pinned down.
- Calling the over-use irrational: each user is best-responding; the inefficiency is the externality.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Best-response functions from first-order conditions

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### Solving for the equilibrium

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 6|Question 6]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### Symmetric equilibria and n players

- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 5|Question 5]]

### Strategic complements and substitutes

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#15. Tadelis 4.6|15. Tadelis 4.6]] · [[Listas/theory/maps/pratica-lecture-01#21. MWG 8.B.5|21. MWG 8.B.5]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 6|Question 6]]

### Public goods and the commons

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#3. Tadelis 5.5|3. Tadelis 5.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 5|Question 5]]
<!-- used-in:end -->
