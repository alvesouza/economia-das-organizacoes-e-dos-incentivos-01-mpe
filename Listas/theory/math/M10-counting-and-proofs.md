---
tags: [theory, math]
date: 2026-12-05
---

# Counting and proof techniques

Some questions ask for no number at all, but for a count or an argument: how many strategies a
player has, how many histories a repeated game has after $t$ periods, "show that no equilibrium has
property X", "prove that the result holds for every number of rounds", "is this claim true in
general?". This note covers the counting rule behind strategy spaces and the three proof patterns
the course relies on: contradiction (assume the opposite and reach an impossibility), induction (a
base case plus a step that carries the claim from $n$ to $n+1$, the logic of backward induction over
stages) and counterexamples (one instance that refutes a general claim).

**Prerequisites:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules for inequalities]] · [[Listas/theory/math/M08-algebra-tools#Arithmetic sums and integer parts|M08 · arithmetic sums]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05 · finite geometric sum]].
**Lecture notes:** [[Notas/L01/L01-02-information-and-strategies|L01 information and strategies]] · [[Notas/L03/L03-02-strategies|L03 strategies]] · [[Notas/L03/L03-03-normal-form-and-paths|L03 normal form and paths]] · [[Notas/L03/L03-04-sequential-rationality-backward-induction|L03 backward induction]] · [[Notas/L05/L05-01-finite-repetition-unraveling|L05 finite repetition and unraveling]] · [[Notas/L02/L02-09-existence|L02 existence]].
**Books:** Tadelis §19.1 Sets and Sequences (p. 369) · Tadelis §7.2 Strategies and Nash Equilibrium (p. 137) for strategies as complete contingent plans · Tadelis §8.1 Sequential Rationality and Backward Induction (p. 152) · Tadelis §10.1 Finitely Repeated Games (p. 190) · MWG §7.D Strategies and the Normal Form Representation of a Game (p. 228).

## Counting with the multiplication principle

**Statement.**
1. *Multiplication principle.* If an object is built by $k$ successive choices, where the $j$-th
   choice has $n_j$ options whatever the earlier choices were, then the number of distinct objects is
   $$n_1 \cdot n_2 \cdots n_k = \prod_{j=1}^k n_j .$$
   Equivalently, for finite sets, $|A_1 \times A_2 \times \dots \times A_k| = |A_1|\,|A_2|\cdots|A_k|$.
2. *Counting functions.* The number of functions from a finite set $M_1$ to a finite set $M_2$ is
   $$|M_2|^{|M_1|} .$$
3. Related counts (same principle): the number of subsets of an $n$-element set is $2^n$; the number of
   ordered lists of $k$ distinct items from $n$ is $n(n-1)\cdots(n-k+1)$; the number of orderings of $n$
   items is $n! = n(n-1)\cdots 1$; the number of unordered $k$-element subsets is
   $\binom nk = \tfrac{n!}{k!\,(n-k)!}$.

**Intuition.** Draw the choices as a tree: $n_1$ branches, each splitting into $n_2$, each of those
into $n_3$, and so on. The objects are the leaves, and the leaves multiply. A function from $M_1$ to
$M_2$ is a list of answers, one for each element of $M_1$, each answer chosen among $|M_2|$ options; so
it is $|M_1|$ successive choices with $|M_2|$ options each. Because a strategy in a game is a complete
contingent plan, i.e. a function assigning an action to *every* situation in which the player might
have to move, counting strategies is counting functions, which is why strategy sets grow so fast
([[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as complete contingent plans]]).

**Derivation.**
1. *Two choices.* List the objects in a table with one row per option of the first choice and one
   column per option of the second. Every object occupies exactly one cell, and every cell is one
   object: $n_1$ rows times $n_2$ columns gives $n_1 n_2$ cells.
2. *$k$ choices, by induction* ([[Listas/theory/math/M10-counting-and-proofs#Proof by induction|Proof by induction]]).
   The case $k = 1$ is immediate. If $k - 1$ choices give $n_1\cdots n_{k-1}$ partial objects, each of them
   is extended by the $k$-th choice in $n_k$ ways, and different (partial object, $k$-th option) pairs give
   different objects; by step 1 the total is $(n_1\cdots n_{k-1})\cdot n_k$.
3. *Functions.* Write $M_1 = \{m_1, \dots, m_K\}$. A function $f: M_1 \to M_2$ is determined by the list
   $(f(m_1), \dots, f(m_K))$, and every such list defines a function. Each entry has $|M_2|$ options, so by
   step 2 there are $|M_2|\cdot|M_2|\cdots|M_2|$ ($K$ factors) $= |M_2|^{|M_1|}$ lists.
4. *Subsets.* A subset of $\{1, \dots, n\}$ is the same as a function to $\{\text{in}, \text{out}\}$: $2^n$.
5. *Ordered lists without repetition.* The first item has $n$ options, the second $n - 1$ (one is used),
   and so on to $n - k + 1$. *Unordered subsets:* each unordered $k$-set appears as $k!$ ordered lists
   (step 5 with $n = k$), so divide: $\binom nk = \tfrac{n(n-1)\cdots(n-k+1)}{k!}$.

**Generic illustration.**

*A pricing rule.* A retailer sets one of $3$ price levels in each of $4$ regions. A pricing rule is a
function from the $4$ regions to the $3$ prices: $3^4 = 81$ rules. If one region is restricted to $2$ of
the prices: $2\cdot 3^3 = 54$.

*A type-contingent plan.* An agent who may be of $3$ types (low, middle, high) and chooses among $2$
actions has $2^3 = 8$ plans "action as a function of type"; the $8$ include plans that ignore the type
(always the first action, always the second) and plans that treat types differently.

*Histories.* In a two-stage interaction where agent A has $2$ actions and agent B has $3$, and both observe
the first-stage outcome, there are $2\cdot 3 = 6$ possible first-stage outcomes. A plan for A must say
what A does at the start and what A does after each of the $6$ outcomes: $2\cdot 2^6 = 128$ plans. After
$t$ stages there are $6^t$ possible sequences of outcomes, so the number of plans explodes with $t$.

*Committees.* A committee of $3$ out of $8$ people can be formed in $\binom83 = \tfrac{8\cdot7\cdot6}{3\cdot2\cdot1} = 56$
ways; if the $3$ seats are distinct roles (chair, secretary, treasurer), in $8\cdot7\cdot6 = 336$ ways.

**Recognize it when** the statement asks "how many strategies / pure strategies / outcomes /
histories / terminal nodes / type profiles", asks for the size of a normal form built from a tree, or
needs the number of coalitions that could form.

**Common mistakes.**
- Adding the options at different decision points instead of multiplying them.
- Counting only the decision points on the path actually played; a complete plan specifies an action
  at every point where the player could be called on, including those its own earlier moves rule out.
- Confusing $|M_2|^{|M_1|}$ with $|M_1|^{|M_2|}$: the exponent is the number of things that each need an answer.
- Counting ordered lists when the order does not matter, or the reverse.

## Proof by contradiction

**Statement.** To prove a statement $P$, assume that $P$ is false and derive a contradiction: a
statement known to be false (such as $0 > 0$, or "$x$ is optimal and $x$ is not optimal"). Then $P$ must
be true. The common form for "no object has property X": suppose some object has property X, and show
that some player could then profitably deviate, or that some inequality fails.

**Intuition.** A statement and its negation cannot both be false. If assuming the negation leads to
something impossible, the negation was the false one. In game theory the "impossibility" is usually
a profitable deviation: "suppose this were an equilibrium; then player $i$ would gain by doing
something else; but in an equilibrium no player gains by deviating".

**Derivation.**
1. *Logic.* Every statement is either true or false (excluded middle), and no statement is both
   (non-contradiction).
2. Suppose $\neg P$ (not $P$) and, by valid steps, derive some $Q$ together with $\neg Q$. Valid steps
   preserve truth, so if $\neg P$ were true, $Q$ and $\neg Q$ would both be true, which step 1 forbids.
3. Hence $\neg P$ is false, and by step 1 $P$ is true.
4. *Recipe for equilibrium claims.* To show "no profile with property X is an equilibrium": take an
   arbitrary profile with property X; exhibit one player and one alternative action that gives that
   player a strictly higher payoff; conclude that the profile violates the definition of equilibrium.
   The deviation must be constructed explicitly and the payoff comparison computed.

**Generic illustration.**

*A strictly concave function has at most one maximizer.* Let $f$ be strictly concave on an interval:
$f(\lambda x + (1-\lambda)y) > \lambda f(x) + (1-\lambda)f(y)$ for $x \neq y$ and $\lambda \in (0,1)$
([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
- Suppose, for contradiction, that $x \neq y$ both maximize $f$, with common maximal value $M$.
- Take the midpoint $z = \tfrac{x+y}{2}$, which lies in the interval. Strict concavity with $\lambda = \tfrac12$:
  $f(z) > \tfrac12 f(x) + \tfrac12 f(y) = \tfrac12 M + \tfrac12 M = M$.
- So $f(z) > M$, contradicting that $M$ is the maximal value. Hence there is at most one maximizer.

*No highest price below a bound.* Claim: the set of prices $p < \bar p$ has no largest element. Suppose
$p^*$ were the largest. Then $p' = \tfrac{p^* + \bar p}{2}$ satisfies $p^* < p' < \bar p$ (the average of two
different numbers lies strictly between them), so $p'$ is in the set and exceeds $p^*$: a contradiction.
This is the reason a best response can fail to exist when a payoff improves as you approach a
boundary that you cannot reach
([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · non-existence]]).

*A deviation argument, generically.* Two sellers of an identical good with zero cost each pick a
whole-number price in $\{1, 2, \dots, 10\}$; the cheaper one sells $1$ unit, and a tie splits the unit.
Claim: $(10, 10)$ is not an equilibrium. Suppose it were. Each seller earns $\tfrac12\cdot 10 = 5$. If
seller 1 deviates to $9$, she sells the whole unit and earns $9 > 5$. This contradicts the definition
of equilibrium (no profitable deviation), so $(10,10)$ is not one.

**Recognize it when** the statement says "show that there is no...", "prove that ... cannot be an
equilibrium", "show uniqueness", or a claim concerns every element of an infinite set, where checking
one by one is impossible.

**Common mistakes.**
- Assuming the conclusion instead of its negation.
- Exhibiting a deviation that is not actually profitable (forgetting a tie rule or a cost), or one
  that is not feasible.
- Proving only that one particular profile fails when the claim is about all profiles with the property.

## Proof by induction

**Statement.** Let $P(n)$ be a statement about each integer $n \ge n_0$. If

1. (*base case*) $P(n_0)$ is true, and
2. (*inductive step*) for every $n \ge n_0$, $P(n)$ implies $P(n+1)$,

then $P(n)$ is true for every $n \ge n_0$. *Strong induction* allows the step to assume
$P(n_0), \dots, P(n)$ all together. *Backward induction* in a finite game is the same logic run over
the number of remaining stages: the claim is proved for games with one stage left, and then for $k+1$
stages left assuming it for $k$.

**Intuition.** Dominoes: the first falls, and each one knocks over the next, so all fall. The step
never proves $P(n)$ outright; it proves the *link* "if $n$, then $n+1$". In a game with $T$ rounds, the
last round is a one-shot problem (the base case); the inductive step says "if play from round $k+1$ on
is pinned down, then play in round $k$ is pinned down too", because round $k$'s choices only need the
continuation that follows them.

**Derivation.**
1. Suppose the base case and the step hold, but $P(n)$ fails for some $n \ge n_0$. Among the integers
   where it fails, take the smallest, $m$ (every non-empty set of integers $\ge n_0$ has a smallest
   element: the *well-ordering* property).
2. $m \neq n_0$, because $P(n_0)$ holds. So $m - 1 \ge n_0$, and $P(m-1)$ holds because $m$ was the smallest
   failure.
3. The inductive step with $n = m - 1$ gives $P(m)$: a contradiction
   ([[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|Proof by contradiction]]).
   So $P(n)$ holds for all $n \ge n_0$.

**Generic illustration.**

*The arithmetic sum.* $P(n)$: $1 + 2 + \dots + n = \tfrac{n(n+1)}{2}$.
- Base, $n = 1$: left side $1$, right side $\tfrac{1\cdot2}{2} = 1$.
- Step: assume $P(n)$. Then $1 + \dots + n + (n+1) = \tfrac{n(n+1)}{2} + (n+1)$ (inductive hypothesis)
  $= (n+1)\big(\tfrac n2 + 1\big)$ (factor $n+1$) $= \tfrac{(n+1)(n+2)}{2}$, which is $P(n+1)$
  ([[Listas/theory/math/M08-algebra-tools#Arithmetic sums and integer parts|M08]] gives a direct proof).

*The geometric sum.* $P(n)$: $\sum_{t=0}^{n-1}\delta^t = \tfrac{1 - \delta^n}{1 - \delta}$ for $\delta \neq 1$.
- Base, $n = 1$: $1 = \tfrac{1 - \delta}{1 - \delta}$.
- Step: $\sum_{t=0}^{n}\delta^t = \tfrac{1 - \delta^n}{1 - \delta} + \delta^n = \tfrac{1 - \delta^n + \delta^n - \delta^{n+1}}{1 - \delta} = \tfrac{1 - \delta^{n+1}}{1 - \delta}$
  (common denominator) ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05]]).

*An inequality (Bernoulli).* $P(n)$: $(1 + r)^n \ge 1 + nr$ for $r \ge -1$ and $n \ge 0$ (compound growth is at
least simple growth).
- Base, $n = 0$: $1 \ge 1$.
- Step: $(1 + r)^{n+1} = (1 + r)^n(1 + r) \ge (1 + nr)(1 + r)$, multiplying the hypothesis by $1 + r \ge 0$
  (direction kept, [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]);
  expand: $1 + r + nr + nr^2 \ge 1 + (n+1)r$ because $nr^2 \ge 0$.

*The shape of a backward-induction proof.* Claim: "in a $T$-period interaction with property X, the
equilibrium play in every period is Y". Base: with one period left the interaction is a one-shot
game, and you show Y there directly. Step: assume that from period $k+1$ on play is Y regardless of
what happened before; then the period-$k$ choices cannot affect the future, so period $k$ is again a
one-shot problem plus a constant, and Y follows. The step must use the hypothesis about the
continuation; that is what makes it induction rather than an assertion
([[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|C16 · unraveling]]).

**Recognize it when** a claim is stated "for every $n$", "for any number of rounds / periods /
players", when a formula is guessed from small cases and must be confirmed, or when a finite game is
solved from the end.

**Common mistakes.**
- Skipping the base case, or checking a base case different from the one the step starts from.
- Proving the step by assuming $P(n+1)$.
- An inductive step that silently fails for one value of $n$ (often the smallest), so the chain breaks.
- Extending a backward-induction argument to an infinite horizon, where there is no last period to
  start from.

## Constructing counterexamples

**Statement.** A universal claim "for every $x$ in $S$, $P(x)$" is **refuted** by a single $x_0 \in S$ for
which $P(x_0)$ fails: a *counterexample*. Conversely, no number of examples **proves** a universal
claim. A good counterexample is as simple as possible: fewest players, fewest actions, linear or
quadratic functions, extreme parameter values ($0$, $1$, a tie), and every number verified.

**Intuition.** "Always" is a strong word; one exception is enough to break it. The art is to look
where a claim is fragile: at boundaries, at ties, in the smallest case where the claimed property and
its rivals can come apart. In game theory most counterexamples are $2\times2$ matrices.

**Derivation.**
1. The negation of "for every $x \in S$, $P(x)$" is "there exists $x \in S$ such that not $P(x)$" (the
   statement fails exactly when at least one instance fails).
2. Exhibiting such an $x_0$, and verifying that it lies in $S$ and that $P(x_0)$ fails, proves the negation;
   so the universal claim is false.
3. *Checklist.* (a) The example satisfies **every** hypothesis of the claim. (b) The conclusion fails,
   shown by explicit computation. (c) Say which hypothesis would have to be added to rescue the claim:
   this is what makes a counterexample informative.

**Generic illustration.**

*"Every critical point is a maximum."* $f(x) = x^3$ has $f'(0) = 0$, but $f(0.1) = 0.001 > 0 = f(0)$: not a
maximum. Missing hypothesis: concavity ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).

*"If both own second partials are negative, the function is concave."* $f(x,y) = -x^2 - y^2 + 3xy$ has
$f_{xx} = f_{yy} = -2$ but rises along the diagonal
([[Listas/theory/math/M09-multivariable-optimization#Second-order conditions with the Hessian|M09 · Hessian]]).
Missing hypothesis: $\det H \ge 0$.

*"The product of two concave functions is concave."* $f(x) = x$ and $g(x) = x$ are concave (linear),
but $fg = x^2$ has second derivative $2 > 0$: convex. Restricting to $x > 0$, where both are positive
and increasing, does not rescue the claim (the same example works there); check the second
derivative of the product directly.

*"A unique Nash equilibrium must be in dominant strategies."* Take

| A \ B | $L$ | $R$ |
|---|---|---|
| $T$ | $2, 1$ | $1, 0$ |
| $D$ | $1, 0$ | $0, 2$ |

- Player A: $T$ gives $2 > 1$ against $L$ and $1 > 0$ against $R$, so $T$ strictly dominates $D$.
- Player B: against $T$, $L$ gives $1 > 0$; against $D$, $R$ gives $2 > 0$. B's best action depends on A's,
  so B has no dominant strategy.
- Equilibria: A never plays $D$ (strictly dominated); against $T$, B plays $L$. So $(T, L)$ is the unique
  Nash equilibrium, yet B's strategy is not dominant: the claim is false. What is true is the converse:
  if every player has a strictly dominant strategy, that profile is the unique Nash equilibrium ([[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · relation to dominance]]).

**Recognize it when** the statement says "true or false", "is it always the case that",
"show by example that", "does ... imply ...?", or asks whether a result survives when an assumption
is dropped.

**Common mistakes.**
- A "counterexample" that violates one of the claim's hypotheses (so it refutes nothing).
- Offering a general argument where a single explicit example suffices, or several examples where a
  proof is needed.
- Not verifying every number: one arithmetic slip turns a counterexample into an example.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Counting with the multiplication principle

- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|3. Muñoz-Garcia Ex. 2]] · [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#2. Tadelis 7.1|2. Tadelis 7.1]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]]

### Proof by contradiction

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 1|Question 1]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#11. Tadelis 4.1|11. Tadelis 4.1]] · [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]] · [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#17. Gibbons 2.1|17. Gibbons 2.1]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#18. MWG 13.C.1|18. MWG 13.C.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### Proof by induction

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#20. MWG 8.B.4|20. MWG 8.B.4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#9. Tadelis 5.1|9. Tadelis 5.1]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#5. Milgrom & Roberts Mathematical Exercise 4|5. Milgrom & Roberts Mathematical Exercise 4]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]]

### Constructing counterexamples

- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 2|Question 2]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 6|Question 6]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 10|Question 10]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#12. Tadelis 4.2|12. Tadelis 4.2]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#10. Tadelis 5.2|10. Tadelis 5.2]] · [[Listas/theory/maps/pratica-lecture-02#11. Tadelis 5.3|11. Tadelis 5.3]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#20. MWG 12.AA.1|20. MWG 12.AA.1]]
<!-- used-in:end -->
