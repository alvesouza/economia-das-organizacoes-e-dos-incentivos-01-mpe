---
tags: [theory, math]
date: 2026-12-05
---

# Inequalities, thresholds and cases

Game theory answers many questions with an inequality rather than an equation: a strategy is
dominated if its payoff is *lower* against everything; a deviation is unprofitable if the deviation
payoff is *no higher*; cooperation survives if the discount factor is *at least* some threshold;
a type sends a signal if its benefit *exceeds* its cost; a constraint in a contract must hold with
$\ge$. This note collects the rules that keep the direction of an inequality right, the recipe for
solving an inequality for a parameter (a threshold), case analysis when a sign is unknown or a
function is piecewise, and the comparison of payoffs that are linear in a probability.

**Prerequisites:** [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] (same moves, plus a direction to keep track of).
**Lecture notes:** [[Notas/L05/L05-05-critical-discount-factor|L05 critical discount factor]] · [[Notas/L02/L02-07-mixed-strategies|L02 mixed strategies]] · [[Notas/L02/L02-01-best-response-rationalizability|L02 best responses and rationalizability]] · [[Notas/L08/L08-06-spence-job-market|L08 Spence]] · [[Notas/L09/L09-04-direct-mechanisms-ic-ir|L09 IC and IR constraints]].
**Books:** Tadelis §19.1 Sets and Sequences (p. 369) and §19.2 Functions (p. 371); §4.3.2 Beliefs and Best-Response Correspondences (p. 71) for payoffs linear in a belief; §10.3 Subgame-Perfect Equilibria (p. 196) for the discount-factor threshold.

## Rules for manipulating inequalities

**Statement.** For real numbers $a, b, c, d$:

| Operation | Rule |
|---|---|
| Add or subtract any $c$ | $a < b \iff a + c < b + c$ |
| Multiply/divide by $c > 0$ | $a < b \iff ca < cb$ (direction kept) |
| Multiply/divide by $c < 0$ | $a < b \iff ca > cb$ (direction **flips**) |
| Reciprocals of positives | $0 < a < b \Rightarrow \tfrac1a > \tfrac1b$ |
| Squares of non-negatives | $0 \le a < b \Rightarrow a^2 < b^2$ |
| Add two inequalities | $a < b$ and $c < d \Rightarrow a + c < b + d$ |
| Transitivity | $a < b$ and $b < c \Rightarrow a < c$ |

The same rules hold with $\le$ in place of $<$. Two inequalities may be **added**, but not
subtracted or divided by each other. Multiplying by an expression whose sign is unknown is not
allowed without splitting into [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|cases]].

**Intuition.** On the number line, $a < b$ means $a$ is to the left of $b$. Sliding both by the same
amount keeps their order; stretching by a positive factor keeps it; multiplying by a negative number
reflects the line around zero, which reverses left and right.

**Derivation.** All rules follow from two basic facts: $a < b$ means $b - a > 0$; and the product and
the sum of two positive numbers are positive.
1. *Adding $c$.* $(b + c) - (a + c) = b - a > 0$.
2. *Positive multiple.* $cb - ca = c(b - a)$ is a product of two positives, so it is positive: $ca < cb$.
3. *Negative multiple.* If $c < 0$ then $-c > 0$, and $(-c)(b - a) > 0$ by rule 2, i.e. $ca - cb > 0$, so $ca > cb$.
4. *Reciprocals.* $\tfrac1a - \tfrac1b = \tfrac{b - a}{ab}$ (common denominator); numerator and denominator
   are positive, so the difference is positive.
5. *Squares.* $b^2 - a^2 = (b - a)(b + a)$; both factors are positive when $0 \le a < b$.
6. *Adding inequalities.* $(b + d) - (a + c) = (b - a) + (d - c)$, a sum of positives.
7. *Why not subtract.* $1 < 5$ and $0 < 10$, but $1 - 0 = 1$ is not less than $5 - 10 = -5$.

**Generic illustration.**
- Solve $5 - 3x \ge 2x - 10$: add $3x$ to both sides, $5 \ge 5x - 10$; add $10$, $15 \ge 5x$; divide by
  $5 > 0$ (kept), $x \le 3$.
- Solve $4 - 2p > 1$ for a probability $p$: subtract $4$, $-2p > -3$; divide by $-2 < 0$ (**flip**),
  $p < \tfrac32$. Combined with $p \in [0, 1]$, every probability satisfies it.
- With a discount factor $\delta \in (0, 1)$: $1 - \delta > 0$, so multiplying both sides of an
  inequality by $1 - \delta$ keeps its direction; $\tfrac{1}{1-\delta} > 1$ by the reciprocal rule
  ($0 < 1 - \delta < 1$).

**Recognize it when** a statement says "prefers", "at least as good", "profitable deviation",
"dominates", "participation", "incentive compatible", "for which values of", or any condition with
$\ge$, $>$, $\le$, $<$.

**Common mistakes.**
- Dividing by a negative coefficient (often $-(\text{something})$ after rearranging) and keeping the direction.
- Dividing by an expression that could be zero or negative (a probability, $a - c$, $1 - 2\delta$) without checking.
- Subtracting two inequalities.

## Solving for a threshold parameter

**Statement.** A *threshold* is the value of a parameter at which a comparison switches. To solve
"for which values of $\theta$ does $L(\theta) \ge R(\theta)$ hold?":

1. Clear denominators by multiplying by quantities whose sign is known (positive: direction kept).
2. Collect all terms with $\theta$ on one side: $A\,\theta \ge B$ (for a comparison linear in $\theta$).
3. Divide by $A$, keeping the direction if $A > 0$ and flipping it if $A < 0$: $\theta \ge B/A$ or $\theta \le B/A$.
4. Intersect with the allowed range of $\theta$ (e.g. $\delta \in [0,1)$, $p \in [0,1]$, $\theta \ge 0$).
   If the threshold falls outside the range, the condition holds always or never.
5. Decide the boundary: at $\theta = B/A$ the two sides are equal (indifference); whether it is
   included depends on $\ge$ versus $>$ and on the tie convention of the model.

**Intuition.** Most incentive conditions are "the gain from doing X today is smaller than the loss
it causes later" or "the benefit of action A grows with $\theta$ faster than that of B". The point
where the two sides meet is the threshold; on one side of it the condition holds, on the other it
fails.

**Derivation (a deviation condition with a discount factor).** Let a player compare an honest stream
worth $c$ every period forever with a one-time gain $d$ followed by $p$ forever after, where
$d > c > p$ and $\delta \in (0,1)$. Using [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|M05 · present values]]:

$$\frac{c}{1-\delta} \ \ge\ d + \frac{\delta\,p}{1-\delta}.$$

1. Multiply both sides by $1 - \delta > 0$ (direction kept): $c \ge (1-\delta)d + \delta p$.
2. Expand: $c \ge d - \delta d + \delta p$.
3. Subtract $d$: $c - d \ge -\delta d + \delta p = -\delta(d - p)$.
4. Multiply by $-1$ (**flip**): $d - c \le \delta(d - p)$.
5. Divide by $d - p > 0$ (kept): $\delta \ge \dfrac{d - c}{d - p}$.
6. Range: since $0 < d - c < d - p$, the threshold lies strictly between $0$ and $1$, so the condition
   holds for the more patient players and fails for the less patient ones.

**Generic illustration.**

*Numbers.* A supplier earns $9$ per period by dealing honestly, $12$ once by cheating, and $4$ per
period afterwards. Threshold: $\delta \ge \tfrac{12 - 9}{12 - 4} = \tfrac38$. Check at $\delta = \tfrac38$:
left side $\tfrac{9}{5/8} = 14.4$; right side $12 + \tfrac{(3/8)\cdot 4}{5/8} = 12 + 2.4 = 14.4$. Equal, as
a threshold must be.

*A type threshold.* A worker of ability $\theta > 0$ gains $w$ from a credential that costs
$k/\theta$ to obtain. She acquires it iff $w - \tfrac{k}{\theta} \ge 0$. Multiply by $\theta > 0$
(kept): $w\theta - k \ge 0$; add $k$ and divide by $w > 0$: $\theta \ge \tfrac{k}{w}$. Higher types acquire it.

*A threshold outside the range.* If the comparison becomes $\delta \ge \tfrac{5}{4}$, no
$\delta \in [0,1)$ satisfies it: the condition fails for every discount factor.

**Recognize it when** the question asks "for which values of $\delta$ (or $p$, $c$, $\theta$, $n$)
can X be sustained/an equilibrium/optimal?", "what is the minimum discount factor", "which types
choose A", "how large must the penalty be".

**Common mistakes.**
- Multiplying only some terms by $1 - \delta$ when clearing the denominator.
- Losing the flip in step 4 or when dividing by a negative coefficient.
- Reporting a threshold without checking that it lies in the allowed range.
- Swapping strict and weak inequalities without comment at the boundary.

## Case analysis and piecewise functions

**Statement.** When the sign of an expression, the active piece of a function, or the ordering of
two quantities is not known in advance, split the problem into exhaustive cases:

1. List cases that cover every possibility and do not overlap (e.g. $A > 0$, $A = 0$, $A < 0$).
2. Within each case, the unknown sign is known, so the rules apply; solve there.
3. Keep only the solutions that satisfy the case's own condition (intersect).
4. The answer is the union over cases.

A *piecewise function* is defined by different formulas on different ranges:
$f(x) = f_1(x)$ if $x \in I_1$, $f_2(x)$ if $x \in I_2$, ... The functions $|x|$, $\max\{a, b\}$,
$\min\{a, b\}$ and best responses with corners are piecewise.

**Intuition.** You cannot multiply by "$a - 2$" without knowing whether it is positive. So you try
both possibilities separately and, in each, you know the direction. Piecewise payoffs (the cheaper
firm sells; the nearer candidate gets the vote; the bid wins only if highest) are case analyses
built into the model.

**Derivation.**
1. *Absolute value.* By definition $|z| = z$ if $z \ge 0$ and $|z| = -z$ if $z < 0$. So
   $|x - m| \le r$ splits into: case $x \ge m$: $x - m \le r \Rightarrow x \le m + r$; case $x < m$:
   $-(x - m) \le r \Rightarrow x \ge m - r$. Union with case conditions: $m - r \le x \le m + r$.
2. *A sign chart for a ratio.* $\tfrac{N(x)}{D(x)} \ge 0$ holds where $N$ and $D$ have the same sign (or
   $N = 0$, $D \ne 0$). Find where each factor changes sign, then check each interval.
3. *Max and min.* $\max\{a, b\} = a$ if $a \ge b$ and $b$ otherwise; $\min\{a,b\} = a$ if $a \le b$ and $b$ otherwise.

**Generic illustration.**

*A parameter multiplying the unknown.* Solve $(a - 2)x > 4$ for $x$.
- Case $a > 2$: divide by $a - 2 > 0$, $x > \tfrac{4}{a - 2}$.
- Case $a = 2$: $0 > 4$ is false, no solution.
- Case $a < 2$: divide by $a - 2 < 0$ (**flip**), $x < \tfrac{4}{a-2}$ (a negative bound).

*Distance and a nearer option.* A voter at position $0.3$ prefers an option at $x$ to one at $0.8$ iff
$|0.3 - x| < |0.3 - 0.8| = 0.5$, i.e. $-0.5 < 0.3 - x < 0.5$, i.e. $-0.2 < x < 0.8$.

*A ratio.* $\tfrac{x - 1}{x + 2} \ge 0$. Sign changes at $x = 1$ (numerator) and $x = -2$ (denominator,
excluded). Intervals: $x < -2$: $(-)/(-) > 0$ ✓; $-2 < x < 1$: $(-)/(+) < 0$ ✗; $x \ge 1$: $(+ \text{ or } 0)/(+) \ge 0$ ✓.
Answer: $x < -2$ or $x \ge 1$.

*A piecewise payoff.* A seller's demand is $D$ if her price is strictly below the rival's, $D/2$ if
equal, $0$ if above. Any statement about her best price must treat the three cases separately
([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · kinked functions]]).

**Recognize it when** a coefficient has an unknown sign, the payoff uses $|\cdot|$, $\max$, $\min$ or
"whoever is higher/cheaper/closer", a best response has a corner, or the answer is expected "in
terms of the parameters" and changes form across parameter ranges.

**Common mistakes.**
- Forgetting the case where the coefficient is zero.
- Not intersecting a case's solution with the case's own condition.
- Missing the tie case ($a = b$) when the model has a specific tie rule.

## Comparing linear functions of a probability

**Statement.** Let a player believe the opponent plays one action with probability $p \in [0,1]$
and another with probability $1 - p$. The expected payoff of action $A$ is

$$E_A(p) = p\,u(A, \text{first}) + (1-p)\,u(A, \text{second}) = u(A,\text{second}) + p\,\big[u(A,\text{first}) - u(A,\text{second})\big],$$

a straight line in $p$ ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]).
For two actions with lines $E_A(p) = a_0 + a_1 p$ and $E_B(p) = b_0 + b_1 p$:

- the difference $E_A(p) - E_B(p) = (a_0 - b_0) + (a_1 - b_1)p$ is itself linear, so it changes sign **at most once**;
- if $a_1 \ne b_1$, the lines cross at $\hat p = \dfrac{b_0 - a_0}{a_1 - b_1}$; $A$ is better for $p > \hat p$
  when $a_1 > b_1$, and for $p < \hat p$ when $a_1 < b_1$;
- if $\hat p \notin [0,1]$, one action is better for every belief.

With more than two actions, the best payoff for each $p$ is the **upper envelope**
$\max_k E_k(p)$, a convex, piecewise-linear function; each action is a best response on an interval
of beliefs (possibly empty).

**Intuition.** Against a belief $p$, an expected payoff is a weighted average of two numbers, so it
moves in a straight line from its value at $p = 0$ to its value at $p = 1$. Two straight lines cross
at most once, which is why best responses to beliefs switch at cutoffs, and why an action that is
never on top of the envelope is never a best response.

**Derivation.**
1. *Linearity.* Expand: $p\,u_1 + (1 - p)u_2 = p\,u_1 + u_2 - p\,u_2 = u_2 + p(u_1 - u_2)$. Intercept
   $u_2$ (the payoff at $p = 0$), slope $u_1 - u_2$.
2. *Crossing.* Set $a_0 + a_1 p = b_0 + b_1 p$; collect: $(a_1 - b_1)p = b_0 - a_0$; divide by $a_1 - b_1 \neq 0$.
3. *Which side.* $E_A - E_B > 0 \iff (a_1 - b_1)p > b_0 - a_0$; dividing by $a_1 - b_1$ keeps the
   direction if it is positive ($p > \hat p$) and flips it if negative ($p < \hat p$)
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|rules]]).
4. *Envelope is convex.* Each $E_k$ is linear, hence convex; the maximum of convex functions is
   convex (for any two beliefs and a weight $\lambda$, every $E_k$ at the mixed belief is at most the
   weighted average of its values, which is at most the weighted average of the maxima).

**Generic illustration.** Three actions $T$, $M$, $B$ for the row player; the column player plays
$L$ with probability $p$. Payoffs: $T$ gives $6$ against $L$ and $0$ against $R$; $M$ gives $3$ against
both; $B$ gives $0$ against $L$ and $5$ against $R$.
- $E_T(p) = 6p$, $E_M(p) = 3$, $E_B(p) = 5(1 - p) = 5 - 5p$.
- $T$ vs $M$: $6p \ge 3 \iff p \ge \tfrac12$.
- $B$ vs $M$: $5 - 5p \ge 3 \iff -5p \ge -2 \iff p \le \tfrac25$ (divide by $-5$, flip).
- $T$ vs $B$: $6p \ge 5 - 5p \iff 11p \ge 5 \iff p \ge \tfrac{5}{11}$.
- Envelope: $B$ for $p < \tfrac25$, $M$ for $\tfrac25 < p < \tfrac12$, $T$ for $p > \tfrac12$ (ties at the cutoffs).
  The $T$–$B$ crossing at $p = \tfrac5{11} \approx 0.45$ is irrelevant: there $M$ is above both. Check at $p = 0.45$:
  $E_T = 2.7$, $E_M = 3$, $E_B = 2.75$.
- If $M$ paid $2$ instead of $3$, it would lie below the envelope of $T$ and $B$ everywhere (at their
  crossing both pay $\tfrac{30}{11} \approx 2.73 > 2$): $M$ would never be a best response.

**Recognize it when** payoffs depend on a belief or on an opponent's mixing probability, the
question asks "for which beliefs is X a best response", "is X ever a best response", "which action
should a type choose given the probability that...", or a mixed equilibrium is being checked.

**Common mistakes.**
- Writing $E_A(p) = p\,u_1$ and forgetting the $(1 - p)$ term.
- Comparing only pairs of actions and missing a third action that is better at the pairwise crossing.
- Accepting a crossing $\hat p$ outside $[0,1]$.
- Confusing whose probability is solved for: an indifference condition for player 1's actions pins
  down *player 2's* mixing probability ([[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10]]).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Rules for manipulating inequalities

- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]] · [[Listas/theory/maps/lista-aulas-01-02#Question 6|Question 6]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]] · [[Listas/theory/maps/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|5. Muñoz-Garcia Ex. 13]] · [[Listas/theory/maps/pratica-lecture-01#6. Tadelis 4.5|6. Tadelis 4.5]] · [[Listas/theory/maps/pratica-lecture-01#7. Gibbons 1.2|7. Gibbons 1.2]] · [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-01#11. Tadelis 4.1|11. Tadelis 4.1]] · [[Listas/theory/maps/pratica-lecture-01#12. Tadelis 4.2|12. Tadelis 4.2]] · [[Listas/theory/maps/pratica-lecture-01#14. Muñoz-Garcia Ex. 12|14. Muñoz-Garcia Ex. 12]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]] · [[Listas/theory/maps/pratica-lecture-01#19. Muñoz-Garcia Ex. 16|19. Muñoz-Garcia Ex. 16]] · [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]] · [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]] · [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]] · [[Listas/theory/maps/pratica-lecture-02#15. Gibbons 1.7|15. Gibbons 1.7]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]] · [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]] · [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#2. Cabral 7.8|2. Cabral 7.8]] · [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#23. Gibbons 2.8|23. Gibbons 2.8]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#7. Milgrom & Roberts Food for Thought 4|7. Milgrom & Roberts Food for Thought 4]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#5. Tadelis 13.1|5. Tadelis 13.1]] · [[Listas/theory/maps/pratica-lecture-07#8. Tadelis 13.2|8. Tadelis 13.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#19. MWG 13.B.1|19. MWG 13.B.1]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]] · [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|3. Cabral 6.10]] · [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|4. Cabral 6.11]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 1|Question 1]] · [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 1|Question 1]] · [[Listas/theory/maps/ps-2#Question 2|Question 2]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Solving for a threshold parameter

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.4 Two arguments with a missing ingredient|C1.4 Two arguments with a missing ingredient]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.3 Neutral offers to an unprepared UK|C4.3 Neutral offers to an unprepared UK]] · [[Listas/theory/maps/conceptual-lectures-01-09#C5.3 When nobody wants to use the stick|C5.3 When nobody wants to use the stick]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.2 A used-car market in the classroom|C7.2 A used-car market in the classroom]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.4 When a warranty convinces, and when nothing is hidden|C7.4 When a warranty convinces, and when nothing is hidden]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]] · [[Listas/theory/maps/lista-aulas-01-02#Question 3|Question 3]] · [[Listas/theory/maps/lista-aulas-01-02#Question 4|Question 4]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 4|Question 4]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 11|Question 11]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 4|Question 4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#7. Tadelis 10.9|7. Tadelis 10.9]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]] · [[Listas/theory/maps/pratica-lecture-05#14. Muñoz-Garcia Ex. 6|14. Muñoz-Garcia Ex. 6]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#19. Tadelis 9.6|19. Tadelis 9.6]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#6. Milgrom & Roberts Food for Thought 3|6. Milgrom & Roberts Food for Thought 3]] · [[Listas/theory/maps/pratica-lecture-06#7. Milgrom & Roberts Food for Thought 4|7. Milgrom & Roberts Food for Thought 4]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]] · [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Case analysis and piecewise functions

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 5|Question 5]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]] · [[Listas/theory/maps/pratica-lecture-01#13. MWG 8.B.1|13. MWG 8.B.1]] · [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]] · [[Listas/theory/maps/pratica-lecture-01#18. Tadelis 4.10|18. Tadelis 4.10]] · [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]] · [[Listas/theory/maps/pratica-lecture-01#24. Tadelis 4.4|24. Tadelis 4.4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#3. Tadelis 5.5|3. Tadelis 5.5]] · [[Listas/theory/maps/pratica-lecture-02#4. Gibbons 1.3|4. Gibbons 1.3]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]] · [[Listas/theory/maps/pratica-lecture-02#13. Gibbons 1.5|13. Gibbons 1.5]] · [[Listas/theory/maps/pratica-lecture-02#14. Gibbons 1.6|14. Gibbons 1.6]] · [[Listas/theory/maps/pratica-lecture-02#15. Gibbons 1.7|15. Gibbons 1.7]] · [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]] · [[Listas/theory/maps/pratica-lecture-02#20. Tadelis 5.12|20. Tadelis 5.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]] · [[Listas/theory/maps/pratica-lecture-02#22. Tadelis 5.15|22. Tadelis 5.15]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#4. Muñoz-Garcia Ex. 11|4. Muñoz-Garcia Ex. 11]] · [[Listas/theory/maps/pratica-lecture-04#5. Tadelis 8.13|5. Tadelis 8.13]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#11. Gibbons 2.10|11. Gibbons 2.10]] · [[Listas/theory/maps/pratica-lecture-05#18. Tadelis 10.5|18. Tadelis 10.5]] · [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]] · [[Listas/theory/maps/pratica-lecture-05#24. Gibbons 2.16|24. Gibbons 2.16]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#5. Tadelis 13.1|5. Tadelis 13.1]] · [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#8. Tadelis 13.2|8. Tadelis 13.2]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#20. MWG 13.B.2|20. MWG 13.B.2]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]] · [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|5. Cabral 6.14]] · [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|7. Muñoz-Garcia Ch. 9 Ex. 8]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 10|Question 10]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]] · [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Comparing linear functions of a probability

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.3 Incumbents who fight|C7.3 Incumbents who fight]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.3 Heavy users who buy the small plan|C9.3 Heavy users who buy the small plan]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 12|Question 12]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]
<!-- used-in:end -->
