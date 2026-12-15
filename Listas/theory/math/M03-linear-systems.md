---
tags: [theory, math]
date: 2026-12-05
---

# Solving linear equations and systems

Once each player's best response is written as an equation, a Nash equilibrium is a point where
all those equations hold at once. With linear demand and quadratic costs the best responses are
straight lines, so finding the equilibrium means solving a system of linear equations. The same
algebra solves an indifference condition for a mixing probability, a break-even condition, or a
zero-profit condition. This note covers one equation, two equations, symmetric systems, systems of
$n$ identical equations, and the graphical reading of a solution as the crossing of two lines.

**Prerequisites:** [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · best responses from FOCs]] (where the equations come from).
**Lecture notes:** [[Notas/L02/L02-03-cournot|L02 Cournot]] (§2 solves the two lines step by step) · [[Notas/L02/L02-04-bertrand|L02 Bertrand]] · [[Notas/L02/L02-05-commons|L02 commons]] · [[Notas/L02/L02-07-mixed-strategies|L02 mixed strategies]].
**Books:** Tadelis §19.2 Functions (p. 371); §5.2.3 Cournot Duopoly (p. 87) and §5.2.4 Bertrand Duopoly (p. 88) for best-response lines solved together · Gibbons §1.2.A Cournot Model of Duopoly (p. 14).

## One linear equation

**Statement.** An equation is *linear* in the unknown $x$ if it can be written $a x + b = c x + d$
with numbers (or parameters) $a, b, c, d$ that do not involve $x$. If $a \neq c$ it has the unique
solution

$$x = \frac{d - b}{a - c}.$$

If $a = c$ and $b = d$, every $x$ solves it; if $a = c$ and $b \neq d$, no $x$ does.

**Intuition.** Two allowed moves keep the set of solutions unchanged: adding (or subtracting) the
same quantity on both sides, and multiplying (or dividing) both sides by the same **nonzero**
number. Solving is using these moves to isolate $x$.

**Derivation.**
1. Subtract $c x$ from both sides: $a x - c x + b = d$.
2. Subtract $b$ from both sides: $(a - c)x = d - b$ (factor $x$ out of $ax - cx$).
3. If $a - c \neq 0$, divide both sides by $a - c$: $x = \tfrac{d - b}{a - c}$.
4. If $a - c = 0$, step 2 reads $0 = d - b$: true for every $x$ when $b = d$, false for every $x$ otherwise.

*Fractions.* If coefficients are fractions, multiply both sides by a common denominator first (a
nonzero number, so allowed): $\tfrac{x}{3} + \tfrac{1}{2} = \tfrac{x}{4} + 1$ becomes, after multiplying by $12$,
$4x + 6 = 3x + 12$, so $x = 6$.

*Parameters.* Treat parameters as numbers, but check before dividing that the coefficient you divide
by cannot be zero for the parameter values allowed.

**Generic illustration.**

*A first-order condition.* $34 - 4q = 0$: subtract $34$, $-4q = -34$; divide by $-4$: $q = 8.5$.

*An indifference condition for a probability.* A player's two actions earn, against an opponent who
plays Left with probability $p$, the expected payoffs $3p + 1(1-p)$ and $0\cdot p + 2(1-p)$
([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]). Indifference:
- $3p + 1 - p = 2 - 2p$ (expand both sides);
- $2p + 1 = 2 - 2p$ (collect $p$ terms on the left);
- $4p = 1$ (add $2p$, subtract $1$);
- $p = \tfrac14$ (divide by $4$), which lies in $[0,1]$ as a probability must.

*A parameter in the coefficient.* Solve $(2 - \gamma)e = \theta$ for $e$: if $\gamma \neq 2$,
$e = \tfrac{\theta}{2 - \gamma}$. If the model assumes $\gamma < 2$, the coefficient is positive and
the division is safe.

**Recognize it when** a single FOC, an indifference condition, a break-even or zero-profit
condition, or an "at what price/probability/level is X equal to Y" question has the unknown only to
the first power.

**Common mistakes.**
- Sign errors when moving a term across the equals sign (it changes sign).
- Dividing by an expression that can be zero (e.g. $1 - \gamma$, $a - c$, a probability).
- Accepting a solution outside the meaningful range (a probability above $1$, a negative quantity).

## Two equations by substitution

**Statement.** Two linear equations in $x$ and $y$,

$$a_{11}x + a_{12}y = b_1, \qquad a_{21}x + a_{22}y = b_2,$$

have a unique solution iff the *determinant* $\Delta = a_{11}a_{22} - a_{12}a_{21} \neq 0$, and then

$$x = \frac{b_1 a_{22} - a_{12} b_2}{\Delta}, \qquad y = \frac{a_{11} b_2 - b_1 a_{21}}{\Delta}.$$

In the best-response form $x = \alpha - \beta y$, $y = \gamma - \kappa x$, the solution is
$x = \tfrac{\alpha - \beta\gamma}{1 - \beta\kappa}$, $y = \gamma - \kappa x$, provided $\beta\kappa \neq 1$.

**Intuition.** Substitution turns two unknowns into one: use one equation to express $y$ through
$x$, plug that expression into the other equation, and you are back to
[[Listas/theory/math/M03-linear-systems#One linear equation|one linear equation]].

**Derivation (best-response form).**
1. Equation 2 gives $y$ as a function of $x$: $y = \gamma - \kappa x$.
2. Substitute into equation 1: $x = \alpha - \beta(\gamma - \kappa x)$.
3. Expand: $x = \alpha - \beta\gamma + \beta\kappa x$.
4. Collect $x$ terms: $x - \beta\kappa x = \alpha - \beta\gamma$, i.e. $(1 - \beta\kappa)x = \alpha - \beta\gamma$.
5. Divide by $1 - \beta\kappa \neq 0$: $x = \tfrac{\alpha - \beta\gamma}{1 - \beta\kappa}$.
6. Back-substitute into step 1 to get $y$.

**Derivation (general form, elimination).**
1. Multiply equation 1 by $a_{22}$ and equation 2 by $a_{12}$:
   $a_{11}a_{22}x + a_{12}a_{22}y = b_1a_{22}$ and $a_{21}a_{12}x + a_{22}a_{12}y = b_2a_{12}$.
2. Subtract the second from the first; the $y$ terms cancel: $(a_{11}a_{22} - a_{12}a_{21})x = b_1a_{22} - a_{12}b_2$.
3. Divide by $\Delta \neq 0$. The formula for $y$ follows the same way (multiply by $a_{21}$ and $a_{11}$).
4. If $\Delta = 0$, the two lines are parallel (no solution) or the same line (infinitely many).

**Generic illustration.** Two best responses $x = 9 - \tfrac12 y$ and $y = 6 - \tfrac12 x$.
1. Substitute the second into the first: $x = 9 - \tfrac12\big(6 - \tfrac12 x\big)$.
2. Expand: $x = 9 - 3 + \tfrac14 x = 6 + \tfrac14 x$.
3. Collect: $\tfrac34 x = 6$; multiply by $\tfrac43$: $x = 8$.
4. Back-substitute: $y = 6 - \tfrac12(8) = 2$.
5. Verify in *both* equations: $9 - \tfrac12(2) = 8$ ✓ and $6 - \tfrac12(8) = 2$ ✓.

With the formula: $\alpha = 9$, $\beta = \tfrac12$, $\gamma = 6$, $\kappa = \tfrac12$:
$x = \tfrac{9 - 3}{1 - 1/4} = \tfrac{6}{3/4} = 8$.

**Recognize it when** two players have different best responses (different costs, different
valuations, different weights) and the question asks for the equilibrium, or two conditions (an
indifference condition for each player, a market-clearing and a zero-profit condition) must hold
together.

**Common mistakes.**
- Substituting an equation back into itself (you get $x = x$ and learn nothing).
- Arithmetic slips in fractions; always verify the pair in both original equations.
- Forgetting to check the solution against the constraints ($x, y \ge 0$); a negative value signals
  a [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner]], and the system must be re-solved with that player at zero.

## Symmetric systems and the symmetric guess

**Statement.** A system is *symmetric* if swapping the names of the unknowns maps the system onto
itself: e.g. $x = \phi(y)$ and $y = \phi(x)$ with the same function $\phi$. Then:

1. If $(x, y)$ is a solution, so is $(y, x)$.
2. If the solution is unique, it is symmetric: $x = y$.
3. A symmetric solution $x = y = s$ solves the single equation $s = \phi(s)$.

For the linear case $x = \alpha - \beta y$, $y = \alpha - \beta x$ with $\beta \neq \pm 1$: the unique solution
is $x = y = \tfrac{\alpha}{1 + \beta}$.

**Intuition.** If the players are identical in every respect the model specifies, nothing in the
equations can tell them apart, so a unique answer cannot treat them differently. Guessing $x = y$
cuts the work in half. But the guess only finds *symmetric* solutions: asymmetric ones may also
exist when uniqueness fails.

**Derivation.**
1. *Swap.* If $x = \phi(y)$ and $y = \phi(x)$ hold, read them in the other order: $y = \phi(x)$ and
   $x = \phi(y)$, which says the pair $(y, x)$ also solves the system.
2. *Uniqueness implies symmetry.* If only one solution exists, $(x, y)$ and $(y, x)$ are the same pair: $x = y$.
3. *Proving uniqueness in the linear case (subtraction trick).* Subtract the second equation from
   the first, side by side: $x - y = (\alpha - \beta y) - (\alpha - \beta x) = \beta x - \beta y = \beta(x - y)$.
   Move the right side over: $(x - y) - \beta(x - y) = 0$, i.e. $(1 - \beta)(x - y) = 0$. A product is
   zero only if a factor is zero, so if $\beta \ne 1$ then $x - y = 0$: every solution is symmetric.
4. *Solve the reduced equation.* Put $y = x = s$: $s = \alpha - \beta s \Rightarrow (1 + \beta)s = \alpha \Rightarrow s = \tfrac{\alpha}{1 + \beta}$ (for $\beta \neq -1$).
   Together, steps 3 and 4 give exactly one solution when $\beta \ne 1$ and $\beta \neq -1$ (the
   determinant of [[Listas/theory/math/M03-linear-systems#Two equations by substitution|the system]] is $1 - \beta^2$).

**Generic illustration.** The effort game of
[[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02]]:
$e_1 = \tfrac{\theta + \gamma e_2}{2}$, $e_2 = \tfrac{\theta + \gamma e_1}{2}$.
- Subtract: $e_1 - e_2 = \tfrac{\gamma}{2}(e_2 - e_1)$, so $(e_1 - e_2)\big(1 + \tfrac{\gamma}{2}\big) = 0$. For
  $\gamma > 0$ the bracket is positive, so $e_1 = e_2$: the equilibrium is unique and symmetric.
- Impose $e_1 = e_2 = e$: $e = \tfrac{\theta + \gamma e}{2}$; multiply by $2$: $2e = \theta + \gamma e$;
  collect: $(2 - \gamma)e = \theta$; divide (for $\gamma \ne 2$): $e = \tfrac{\theta}{2 - \gamma}$.

*When the guess misses solutions.* With best responses $x = \max\{0, 1 - y\}$ and $y = \max\{0, 1 - x\}$
(perfect substitutes in contributions), every pair with $x + y = 1$, $x, y \ge 0$, solves the system;
the symmetric guess finds only $x = y = \tfrac12$.

**Recognize it when** the statement says the players are "identical", "symmetric", have "the same
cost/valuation", or asks for "the symmetric equilibrium".

**Common mistakes.**
- Imposing symmetry *before* differentiating (writing the payoff as a function of a common $s$ and
  differentiating in $s$): this moves everyone's choice at once and gives the wrong FOC
  ([[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]). Differentiate first, then set $x = y$.
- Using the symmetric guess when players differ (different costs): the solution is then asymmetric.
- Claiming uniqueness from the symmetric guess alone.

## Many identical equations and the sum trick

**Statement.** Suppose each of $n$ players has a first-order condition of the form

$$\alpha_i - \beta x_i - \gamma X = 0, \qquad i = 1, \dots, n, \qquad X = \sum_{j=1}^n x_j,$$

with $\beta > 0$, $\gamma \ge 0$. Summing the $n$ equations gives the total, and the total gives each
individual choice:

$$X = \frac{\sum_{i=1}^n \alpha_i}{\beta + n\gamma}, \qquad x_i = \frac{\alpha_i - \gamma X}{\beta}.$$

When all $\alpha_i = \alpha$: $X = \tfrac{n\alpha}{\beta + n\gamma}$ and $x_i = \tfrac{\alpha}{\beta + n\gamma}$.

**Intuition.** Each equation involves the player's own choice and the total. Adding them up
produces one equation in the total alone; once the total is known, every player's own equation
gives her choice. This is how $n$-firm oligopoly and $n$-player contribution games are solved
without handling $n$ unknowns separately.

**Derivation.**
1. *Rewrite "the others" through the total.* Many FOCs come as $\alpha_i - c\,x_i - \gamma\sum_{j\ne i}x_j = 0$.
   Use $\sum_{j\neq i}x_j = X - x_i$: $\alpha_i - c\,x_i - \gamma(X - x_i) = \alpha_i - (c - \gamma)x_i - \gamma X = 0$.
   This is the form above with $\beta = c - \gamma$.
2. *Sum over $i$.* $\sum_i \alpha_i - \beta\sum_i x_i - \sum_i \gamma X = 0$. Since $\sum_i x_i = X$ and
   $\gamma X$ is the same in every equation (it appears $n$ times): $\sum_i\alpha_i - \beta X - n\gamma X = 0$.
3. *Solve for $X$.* $(\beta + n\gamma)X = \sum_i \alpha_i$, so $X = \tfrac{\sum_i\alpha_i}{\beta + n\gamma}$
   (dividing by $\beta + n\gamma > 0$).
4. *Back out each $x_i$.* From player $i$'s own equation: $\beta x_i = \alpha_i - \gamma X$, so
   $x_i = \tfrac{\alpha_i - \gamma X}{\beta}$.
5. *Identical players.* With $\alpha_i = \alpha$: $X = \tfrac{n\alpha}{\beta + n\gamma}$ and
   $x_i = \tfrac{1}{\beta}\big(\alpha - \tfrac{n\gamma\alpha}{\beta + n\gamma}\big) = \tfrac{\alpha}{\beta}\cdot\tfrac{\beta}{\beta + n\gamma} = \tfrac{\alpha}{\beta + n\gamma}$.
   The [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric guess]]
   gives the same: $\alpha - \beta x - \gamma n x = 0$.

*Corners.* If some $x_i$ from step 4 is negative, that player is at the corner $x_i = 0$
([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02]]); drop her equation, set
$x_i = 0$, and redo steps 2–4 with the remaining players.

**Generic illustration.** Three players with $\alpha_1 = 10$, $\alpha_2 = 12$, $\alpha_3 = 14$,
$\beta = 1$, $\gamma = 1$:
- $X = \tfrac{10 + 12 + 14}{1 + 3\cdot 1} = \tfrac{36}{4} = 9$;
- $x_1 = 10 - 9 = 1$, $x_2 = 12 - 9 = 3$, $x_3 = 14 - 9 = 5$;
- check: $1 + 3 + 5 = 9$ ✓, and player 2's equation $12 - 3 - 9 = 0$ ✓.

If instead $\alpha_1 = 4$, step 4 would give $x_1 = 4 - \tfrac{30}{4} < 0$: player 1 is at the
corner, and the system is re-solved for players 2 and 3 alone ($X = \tfrac{26}{3}$, $x_2 = \tfrac{10}{3}$,
$x_3 = \tfrac{16}{3}$), after which player 1's FOC at zero, $4 - 0 - \tfrac{26}{3} < 0$, confirms the corner.

**Recognize it when** there are $n$ players (often "$n$ identical firms" or "$n$ citizens"), each
payoff depends on own choice and the total (total output, total contribution, total use of a
common resource), or costs differ across many players.

**Common mistakes.**
- Confusing $X$ (the total, including $x_i$) with $X_{-i}$ (the others' total).
- Forgetting the factor $n$ on $\gamma X$ when summing.
- Keeping a negative $x_i$ instead of moving that player to the corner and re-solving.

## Intersection of two lines on a graph

**Statement.** Each linear equation in two unknowns is a straight line in the $(x, y)$ plane; a
solution of the system is a point on both lines. Two lines either cross once (unique solution),
are parallel (none) or coincide (infinitely many). A best response written as $x = \alpha - \beta y$
and drawn with $x$ on the horizontal axis has slope $\tfrac{dy}{dx} = -\tfrac{1}{\beta}$ (solve for $y$:
$y = \tfrac{\alpha - x}{\beta}$), not $-\beta$.

**Intuition.** Player 1's best response is the curve of "where 1 wants to be" for each $y$; player
2's is "where 2 wants to be" for each $x$. An equilibrium is where both are where they want to be:
the crossing. The picture also shows corners (a line hitting an axis), multiplicity (overlapping
segments) and how a parameter change shifts a line and moves the crossing.

**Derivation.**
1. *A line from two points.* An equation $a x + b y = c$ with $b \ne 0$ is $y = \tfrac{c}{b} - \tfrac{a}{b}x$:
   intercept $\tfrac{c}{b}$, slope $-\tfrac{a}{b}$. Its intercepts with the axes are $(c/a, 0)$ and $(0, c/b)$.
2. *Crossing.* At the crossing both equations hold, which is the
   [[Listas/theory/math/M03-linear-systems#Two equations by substitution|system]]; the determinant
   $\Delta = 0$ exactly when the two slopes are equal (parallel or identical lines).
3. *Best response drawn "the other way".* Player 1's best response gives $x$ as a function of $y$.
   To draw it in the $(x, y)$ plane, either plot points $(\alpha - \beta y, y)$ for several $y$, or
   invert it: $y = (\alpha - x)/\beta$. Its slope in the picture is $-1/\beta$.
4. *Corners on the picture.* A best response $x = \max\{0, \alpha - \beta y\}$ is the line until it
   reaches the vertical axis at $y = \alpha/\beta$, then runs up the axis $x = 0$.

**Generic illustration.** The lines of the
[[Listas/theory/math/M03-linear-systems#Two equations by substitution|substitution example]], drawn with
$x$ horizontal and $y$ vertical:
- Player 1: $x = 9 - \tfrac12 y$, i.e. $y = 18 - 2x$. Intercepts $(9, 0)$ and $(0, 18)$; slope $-2$ (steep).
- Player 2: $y = 6 - \tfrac12 x$. Intercepts $(0, 6)$ and $(12, 0)$; slope $-\tfrac12$ (flat).
- The steep line starts above the flat one at $x = 0$ ($18 > 6$) and ends below it at $x = 9$
  ($0 < 1.5$), so they cross once in between, at $(8, 2)$.
- If player 1's intercept rises from $9$ to $10$, the steep line shifts right and the crossing moves
  to $x = \tfrac{10 - 3}{3/4} = \tfrac{28}{3}$, $y = 6 - \tfrac{14}{3} = \tfrac{4}{3}$: more of $x$, less of $y$, as
  expected with downward-sloping (substitute) best responses.

**Recognize it when** the question asks to "draw the best responses", "show the equilibrium in a
graph", "explain graphically what happens when the cost rises", or when best responses are piecewise
(mixed strategies give step-shaped best responses, [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · diagrams]]).

**Common mistakes.**
- Drawing $x = \alpha - \beta y$ with slope $-\beta$ in a picture that has $x$ on the horizontal axis.
- Reading coordinates off a sketch that is not to scale; compute the crossing algebraically.
- Forgetting the axis segments where a best response is at a corner.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### One linear equation

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#8. Muñoz-Garcia Ex. 12|8. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|8. Cabral 6.15]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Two equations by substitution

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 4|Question 4]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 3|Question 3]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 9|Question 9]]

### Symmetric systems and the symmetric guess

- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#3. Gibbons 2.6|3. Gibbons 2.6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#1. Muñoz-Garcia Ch. 5 Ex. 4|1. Muñoz-Garcia Ch. 5 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 3|Question 3]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 4|Question 4]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]] · [[Listas/theory/maps/ps-3#Question 9|Question 9]]

### Many identical equations and the sum trick

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]]

### Intersection of two lines on a graph

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|5. Muñoz-Garcia Ex. 7 (Ch. 2)]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]]
<!-- used-in:end -->
