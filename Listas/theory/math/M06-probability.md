---
tags: [theory, math]
date: 2026-12-05
---

# Probability, expected value and Bayes' rule

Uncertainty enters games in three ways: players randomize (mixed strategies), Nature draws
something players do not see (types, qualities, states), and players learn from what they observe
(beliefs updated by actions or signals). All three use the same small toolkit: a probability
distribution over finitely many outcomes, expected values and their linearity, independence,
conditional probability, Bayes' rule, and expected utility. This note builds each from the
definitions, with economics-flavoured illustrations (priors over types, buyers' valuations, signals
about quality).

**Prerequisites:** none for the definitions; [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · concavity]] for risk attitudes.
**Lecture notes:** [[Notas/L02/L02-07-mixed-strategies|L02 mixed strategies]] · [[Notas/L07/L07-01-bayesian-games-harsanyi|L07 Bayesian games]] · [[Notas/L07/L07-02-bayesian-nash-equilibrium|L07 BNE]] · [[Notas/L07/L07-05-adverse-selection-lemons|L07 adverse selection]] · [[Notas/L08/L08-02-beliefs-and-pbe|L08 beliefs and PBE]].
**Books:** Tadelis §2.1 Risk, Nature, and Random Outcomes (p. 14; 2.1.1 Finite Outcomes and Simple Lotteries, p. 15; 2.1.2 Simple versus Compound Lotteries, p. 16), §2.2 Evaluating Random Outcomes (p. 18; 2.2.1 Expected Payoff: The Finite Case, p. 19; 2.2.4 Risk Attitudes, p. 22), §6.1.4 Expected Payoffs (p. 105), §12.1.2 Deriving Posteriors from a Common Prior (p. 247), §19.4 Probability and Random Variables (p. 378; 19.4.3 Independence, Conditional Probability, and Bayes' Rule, p. 380; 19.4.4 Expected Values, p. 382) · Varian (2014, with Calculus) Ch. 12: expected utility (p. 225), §12.5 Risk aversion (p. 228) · M&R Ch. 7, certainty equivalents and risk premia (p. 210).

## Probability distributions over finite outcomes

**Statement.** Let $\Omega = \{\omega_1, \dots, \omega_n\}$ be a finite set of outcomes. A *probability
distribution* on $\Omega$ assigns numbers $p(\omega_k) = p_k$ with

$$p_k \ge 0 \quad\text{for every } k, \qquad \sum_{k=1}^n p_k = 1.$$

An *event* is a subset $A \subseteq \Omega$; its probability is $P(A) = \sum_{\omega\in A}p(\omega)$. Then
$P(\Omega) = 1$, $P(\emptyset) = 0$, $P(A^c) = 1 - P(A)$ for the complement $A^c = \Omega\setminus A$, and

$$P(A\cup B) = P(A) + P(B) - P(A\cap B).$$

A *random variable* is a function $X:\Omega\to\mathbb R$ (a payoff, a value, a cost attached to each
outcome). In games: a *mixed strategy* is a distribution over a player's pure strategies; a *prior*
is a distribution over Nature's draw of types; a *lottery* is a distribution over monetary outcomes.

**Intuition.** Probabilities are weights that say how likely each outcome is, adding to one because
something must happen. The probability of an event adds up the weights of the outcomes it contains.

**Derivation.**
1. *Complement.* $A$ and $A^c$ split $\Omega$ into two disjoint parts, so $P(A) + P(A^c) = \sum_{\Omega}p = 1$.
2. *Union.* Adding $P(A) + P(B)$ counts every outcome of $A\cap B$ twice (once in each sum); subtract
   it once: $P(A\cup B) = P(A) + P(B) - P(A\cap B)$. If $A$ and $B$ are disjoint, $P(A\cap B) = 0$.
3. *Compound lotteries.* If a first draw picks lottery $L_j$ with probability $q_j$ and $L_j$ gives
   outcome $\omega$ with probability $p_j(\omega)$, the overall probability of $\omega$ is
   $\sum_j q_j p_j(\omega)$ (the law of total probability, derived in
   [[Listas/theory/math/M06-probability#Conditional probability|Conditional probability]]).

**Generic illustration.** A seller faces a buyer whose value for a good is $2$, $5$ or $8$ with
prior probabilities $0.5$, $0.3$ and $0.2$.
- Check: all non-negative, $0.5 + 0.3 + 0.2 = 1$ ✓.
- $P(\text{value} \ge 5) = 0.3 + 0.2 = 0.5$; $P(\text{value} < 5) = 1 - 0.5 = 0.5$ (complement).
- A firm's cost is low with probability $0.4$ and its demand is high with probability $0.5$; if
  "low cost and high demand" has probability $0.25$, then
  $P(\text{low cost or high demand}) = 0.4 + 0.5 - 0.25 = 0.65$.

**Recognize it when** a statement says "with probability", "Nature chooses", "the type is ... with
probability", "a fraction of the population", "randomizes", or describes a lottery.

**Common mistakes.**
- Probabilities that do not add to one (often a forgotten $1 - p$ branch).
- Double counting overlapping events in a union.
- Treating a frequency in a population and a probability for a randomly drawn member as different objects; they are the same number.

## Expected value and linearity

**Statement.** The *expected value* of a random variable $X$ taking value $x_k$ with probability $p_k$ is

$$E[X] = \sum_{k=1}^n p_k\,x_k .$$

For constants $a, b$ and random variables $X, Y$ on the same outcomes, **linearity**:

$$E[aX + b] = a\,E[X] + b, \qquad E[X + Y] = E[X] + E[Y],$$

whether or not $X$ and $Y$ are independent. For a function $g$, $E[g(X)] = \sum_k p_k g(x_k)$, which in
general differs from $g(E[X])$.

A mixed strategy $\sigma_i$ that plays pure strategy $s$ with probability $\sigma_i(s)$ gives expected payoff
$u_i(\sigma_i, s_{-i}) = \sum_s \sigma_i(s)\,u_i(s, s_{-i})$: a weighted average of pure-strategy payoffs.

**Intuition.** The expected value is the probability-weighted average of the outcomes: the long-run
average over many independent repetitions. Being an average, it lies between the smallest and the
largest outcome, so a mix of pure strategies can never pay more than its best component.

**Derivation.**
1. *Affine transformation.* $E[aX + b] = \sum_k p_k(a x_k + b) = a\sum_k p_kx_k + b\sum_k p_k = aE[X] + b\cdot 1$
   (distribute, factor out constants, use $\sum p_k = 1$).
2. *Sums.* Write both variables outcome by outcome: $E[X+Y] = \sum_\omega p(\omega)\big(X(\omega) + Y(\omega)\big) = \sum_\omega p(\omega)X(\omega) + \sum_\omega p(\omega)Y(\omega)$
   (split the sum). No independence is used.
3. *Average lies between extremes.* If $m \le x_k \le M$ for all $k$, multiply by $p_k \ge 0$ and add:
   $m\sum p_k \le \sum p_kx_k \le M\sum p_k$, i.e. $m \le E[X] \le M$.
4. *A mix cannot beat its best component.* Apply step 3 to the payoffs of the pure strategies in the
   mix: $\sum_s\sigma_i(s)u_i(s, s_{-i}) \le \max_{s:\,\sigma_i(s)>0}u_i(s, s_{-i})$. Equality requires
   every strategy used with positive probability to give that maximum: this is the root of the
   [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|indifference principle]].
5. *Linearity in the probabilities.* With two pure strategies, the payoff of playing the first with
   probability $p$ is $p\,u_1 + (1 - p)u_2$, a line in $p$
   ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]).

**Generic illustration.** The seller above posts a price and sells iff the buyer's value is at least
the price (values $2, 5, 8$ with probabilities $0.5, 0.3, 0.2$).
- Price $2$: sells always; expected revenue $2\cdot 1 = 2$.
- Price $5$: sells with probability $0.5$; expected revenue $5\cdot 0.5 = 2.5$.
- Price $8$: sells with probability $0.2$; expected revenue $8\cdot0.2 = 1.6$.
- Among these, price $5$ is best ([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · finite set]]).
- Expected value of the buyer's value: $0.5\cdot2 + 0.3\cdot5 + 0.2\cdot8 = 1 + 1.5 + 1.6 = 4.1$.
- Linearity: if the buyer's surplus at price $2$ is $X - 2$, its expectation is $4.1 - 2 = 2.1$.

**Recognize it when** the statement asks for an "expected payoff", "expected profit", "on average",
compares a sure amount with a gamble (for a risk-neutral player), or evaluates a mixed strategy.

**Common mistakes.**
- Replacing $E[g(X)]$ by $g(E[X])$ when $g$ is not linear (e.g. a square root utility, or a profit that is not linear in a random cost).
- Assuming $E[XY] = E[X]E[Y]$ without independence.
- Forgetting the outcomes with zero payoff (they still take probability mass).

## Independence and joint probabilities

**Statement.** Events $A$ and $B$ are *independent* if

$$P(A\cap B) = P(A)\,P(B).$$

Random variables $X$ and $Y$ are independent if $P(X = x, Y = y) = P(X = x)\,P(Y = y)$ for all values
$x, y$. Events $A_1, \dots, A_m$ are (mutually) independent if the product rule holds for every
subcollection. Consequences: $P(\text{all } A_k) = \prod_k P(A_k)$ and
$P(\text{at least one } A_k) = 1 - \prod_k\big(1 - P(A_k)\big)$.

The *joint distribution* of two variables is the table of $P(X = x, Y = y)$; the *marginal*
distribution of $X$ is obtained by summing a row: $P(X = x) = \sum_y P(X = x, Y = y)$.

In a game, players' mixed strategies are independent randomizations, so the probability of a
pure-strategy profile is the **product** of each player's probability of her component.

**Intuition.** Independence means learning that $B$ happened does not change the chance of $A$. Then
the chance of both is "a fraction of a fraction". Types drawn independently, separate coin flips by
different players and successive continuation draws are independent; a common shock or a
correlated prior is not.

**Derivation.**
1. *Marginals.* The events $\{X = x, Y = y\}$ for the different $y$ are disjoint and together make up
   $\{X = x\}$, so their probabilities add.
2. *"None" and "at least one".* If $A_1,\dots,A_m$ are independent, so are their complements (for two
   events: $P(A^c\cap B^c) = 1 - P(A) - P(B) + P(A)P(B) = (1 - P(A))(1 - P(B))$, using the union rule).
   Hence $P(\text{none}) = \prod_k(1 - P(A_k))$, and "at least one" is the complement of "none".
3. *Profiles in a game.* Player 1 plays $s_1$ with probability $\sigma_1(s_1)$, player 2 plays $s_2$ with
   probability $\sigma_2(s_2)$, independently: $P(s_1, s_2) = \sigma_1(s_1)\sigma_2(s_2)$, and the expected
   payoff is $\sum_{s_1,s_2}\sigma_1(s_1)\sigma_2(s_2)u_1(s_1,s_2)$.

**Generic illustration.**
- Player 1 plays Up with probability $0.4$; player 2 plays Left with probability $0.7$. Joint table:
  $P(U,L) = 0.28$, $P(U,R) = 0.12$, $P(D,L) = 0.42$, $P(D,R) = 0.18$. Sum: $1$ ✓; row $U$ sums to $0.4$ ✓.
- Three potential entrants each enter with probability $0.2$, independently.
  $P(\text{no entry}) = 0.8^3 = 0.512$; $P(\text{at least one}) = 1 - 0.512 = 0.488$;
  $P(\text{exactly one}) = 3\cdot0.2\cdot0.8^2 = 0.384$ (three choices of who enters, each with probability $0.2\cdot0.8\cdot0.8$).

**Recognize it when** several players randomize, several types are drawn "independently", a
probability of "all", "none", "at least one" or "exactly $k$" is needed, or a game may end in each
period ([[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|M05]]).

**Common mistakes.**
- Multiplying probabilities of events that are not independent (types drawn from a correlated prior, a signal and the type it reveals).
- Adding probabilities of "all" events instead of multiplying.
- Computing "at least one" by adding the individual probabilities (it can exceed one).

## Conditional probability

**Statement.** For events $A$, $B$ with $P(B) > 0$, the probability of $A$ *given* $B$ is

$$P(A\mid B) = \frac{P(A\cap B)}{P(B)}.$$

Two consequences:

- *Multiplication rule:* $P(A\cap B) = P(A\mid B)\,P(B) = P(B\mid A)\,P(A)$.
- *Law of total probability:* if $B_1,\dots,B_m$ partition $\Omega$ (disjoint, covering everything),
  $P(A) = \sum_{k=1}^m P(A\mid B_k)\,P(B_k)$.

The *conditional expectation* of $X$ given $B$ is $E[X\mid B] = \sum_x x\,P(X = x\mid B)$. Independence
of $A$ and $B$ is equivalent to $P(A\mid B) = P(A)$.

**Intuition.** Conditioning on $B$ throws away every outcome outside $B$ and rescales the remaining
weights so they add to one again. "Given that the buyer accepted, what is the chance she is a high
type?" restricts attention to the accepting buyers.

**Derivation.**
1. *Rescaling.* Inside $B$, outcome $\omega$ has weight $p(\omega)$; these weights add to $P(B)$, so the
   rescaled weights $p(\omega)/P(B)$ add to one. The conditional probability of $A$ adds the rescaled
   weights of outcomes in both $A$ and $B$: $\sum_{\omega\in A\cap B}p(\omega)/P(B) = P(A\cap B)/P(B)$.
2. *Multiplication rule.* Multiply the definition by $P(B)$; the second form swaps the roles of $A$ and $B$.
3. *Total probability.* $A = (A\cap B_1)\cup\dots\cup(A\cap B_m)$, a disjoint union because the $B_k$ are
   disjoint; so $P(A) = \sum_k P(A\cap B_k) = \sum_k P(A\mid B_k)P(B_k)$ (multiplication rule on each term).
4. *Independence.* $P(A\mid B) = P(A) \iff P(A\cap B)/P(B) = P(A) \iff P(A\cap B) = P(A)P(B)$.

**Generic illustration.** A product is of high quality ($H$) with prior probability $0.3$ and low
($L$) with $0.7$. A test returns "good" with probability $0.8$ for $H$ and $0.4$ for $L$.
- Joint probabilities (multiplication rule): $P(H \cap \text{good}) = 0.8\cdot0.3 = 0.24$;
  $P(L \cap \text{good}) = 0.4\cdot0.7 = 0.28$; $P(H \cap \text{bad}) = 0.2\cdot0.3 = 0.06$; $P(L \cap \text{bad}) = 0.6\cdot0.7 = 0.42$.
  Sum: $1$ ✓.
- Total probability: $P(\text{good}) = 0.24 + 0.28 = 0.52$; $P(\text{bad}) = 0.48$.
- Conditional expectation: if $H$ is worth $10$ and $L$ worth $4$, then $E[\text{value}] = 0.3\cdot10 + 0.7\cdot4 = 5.8$,
  and $E[\text{value}\mid\text{good}]$ uses the posterior from [[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]].

**Recognize it when** the statement says "given that", "conditional on", "among those who", "if the
player observes", or asks for an expected payoff of a type who knows something the others do not.

**Common mistakes.**
- Confusing $P(A\mid B)$ with $P(B\mid A)$: $P(\text{good}\mid H) = 0.8$ but $P(H\mid\text{good})$ is much lower.
- Dividing by $P(A)$ instead of $P(B)$.
- Conditioning on an event of probability zero (the formula is undefined there).

## Bayes' rule

**Statement.** For events $A$ and $B$ with $P(B) > 0$:

$$P(A\mid B) = \frac{P(B\mid A)\,P(A)}{P(B)} = \frac{P(B\mid A)\,P(A)}{\sum_{k}P(B\mid A_k)\,P(A_k)},$$

where $A_1, \dots, A_m$ is a partition containing $A$ (the possible types or states). $P(A)$ is the
*prior*, $P(B\mid A)$ the *likelihood*, $P(A\mid B)$ the *posterior*. In odds form, for two states:

$$\frac{P(A_1\mid B)}{P(A_2\mid B)} = \frac{P(B\mid A_1)}{P(B\mid A_2)}\cdot\frac{P(A_1)}{P(A_2)}.$$

*Beliefs from strategies.* If a type-$H$ sender (prior $\pi$) sends message $m$ with probability
$\sigma_H$ and a type-$L$ sender (prior $1 - \pi$) with probability $\sigma_L$, the receiver's posterior
after $m$ is

$$\mu(H\mid m) = \frac{\sigma_H\,\pi}{\sigma_H\,\pi + \sigma_L(1-\pi)}, \qquad\text{defined when } \sigma_H\pi + \sigma_L(1-\pi) > 0 .$$

**Intuition.** The posterior is the share of the observation's probability that comes from $A$.
An observation that is more likely under $A$ than under the alternatives shifts belief toward $A$;
one that is equally likely under all of them (pooling) teaches nothing.

**Derivation.**
1. Write the joint probability in two ways with the multiplication rule
   ([[Listas/theory/math/M06-probability#Conditional probability|Conditional probability]]):
   $P(A\mid B)P(B) = P(A\cap B) = P(B\mid A)P(A)$.
2. Divide both sides by $P(B) > 0$: $P(A\mid B) = \tfrac{P(B\mid A)P(A)}{P(B)}$.
3. Expand the denominator by the law of total probability: $P(B) = \sum_k P(B\mid A_k)P(A_k)$.
4. *Odds form:* write step 2 for $A_1$ and for $A_2$ and divide; $P(B)$ cancels.
5. *Beliefs from strategies:* apply step 3 with $A_1 = H$, $A_2 = L$, $B = $ "message $m$ is sent", and
   likelihoods $P(m\mid H) = \sigma_H$, $P(m\mid L) = \sigma_L$.
6. *Special cases.* Separating ($\sigma_H = 1$, $\sigma_L = 0$): $\mu(H\mid m) = \tfrac{\pi}{\pi} = 1$.
   Pooling ($\sigma_H = \sigma_L = \sigma > 0$): $\mu = \tfrac{\sigma\pi}{\sigma\pi + \sigma(1-\pi)} = \pi$, the prior.
   Never sent ($\sigma_H = \sigma_L = 0$): the denominator is $0$ and Bayes' rule says nothing; the belief
   is then an off-path belief ([[Listas/theory/concepts/C23-pbe#Off-path beliefs|C23]]).
7. *Posteriors average to the prior.* $\sum_B P(A\mid B)P(B) = \sum_B P(A\cap B) = P(A)$: a consistency check
   on any computation.

**Generic illustration.** Continue the test example (prior $P(H) = 0.3$, $P(\text{good}\mid H) = 0.8$,
$P(\text{good}\mid L) = 0.4$).
- $P(H\mid\text{good}) = \tfrac{0.8\cdot0.3}{0.8\cdot0.3 + 0.4\cdot0.7} = \tfrac{0.24}{0.52} = \tfrac{6}{13} \approx 0.462$.
- $P(H\mid\text{bad}) = \tfrac{0.2\cdot0.3}{0.2\cdot0.3 + 0.6\cdot0.7} = \tfrac{0.06}{0.48} = 0.125$.
- Check (step 7): $0.52\cdot\tfrac{6}{13} + 0.48\cdot0.125 = 0.24 + 0.06 = 0.3$ ✓.
- Odds form: prior odds $0.3/0.7 = 3/7$, likelihood ratio of "good" $0.8/0.4 = 2$, posterior odds
  $6/7$, so $P(H\mid\text{good}) = \tfrac{6}{6+7} = \tfrac{6}{13}$ ✓.
- $E[\text{value}\mid\text{good}] = \tfrac{6}{13}\cdot10 + \tfrac{7}{13}\cdot4 = \tfrac{88}{13} \approx 6.77$, above the
  unconditional $5.8$.
- *Partial pooling:* with prior $\pi = 0.5$, $\sigma_H = 1$, $\sigma_L = 0.25$:
  $\mu(H\mid m) = \tfrac{0.5}{0.5 + 0.125} = 0.8$.

**Recognize it when** a player observes an action, a signal, an outcome or a message and must
update beliefs about a type or state; the statement mentions "posterior", "beliefs consistent with
the strategies", "updates", or asks what an uninformed player infers.

**Common mistakes.**
- Forgetting the denominator (reporting $P(B\mid A)P(A)$ as the posterior).
- Base-rate neglect: ignoring the prior and reading the likelihood $P(B\mid A)$ as the posterior.
- Applying Bayes' rule to a message sent with probability zero.
- Using the prior instead of the posterior after an informative action.

## Expected utility and risk attitudes

**Statement.** A *lottery* $L$ gives outcome $x_k$ with probability $p_k$. Under the von
Neumann–Morgenstern (vNM) expected-utility hypothesis, a decision maker with *Bernoulli utility*
$u$ ranks lotteries by

$$U(L) = E[u(X)] = \sum_k p_k\,u(x_k).$$

- *Risk neutral:* $u$ linear, so $U(L) = u(E[X])$: only the mean matters.
- *Risk averse:* $u$ concave; then $E[u(X)] \le u(E[X])$ (Jensen's inequality).
- *Risk loving:* $u$ convex; then $E[u(X)] \ge u(E[X])$.

The *certainty equivalent* $CE$ solves $u(CE) = E[u(X)]$; the *risk premium* is $E[X] - CE$
(positive for a risk-averse agent). Expected-utility rankings are unchanged by positive affine
transformations $\tilde u = a + bu$, $b > 0$, but can change under non-linear increasing ones. In game
theory, the payoffs in a matrix are already vNM utilities, so a mixed-strategy payoff is computed by
averaging them directly ([[Listas/theory/math/M06-probability#Expected value and linearity|Expected value and linearity]]).

**Intuition.** A risk-averse person values a sure amount equal to the mean more than the gamble,
because with concave utility the loss from the bad outcome outweighs the gain from the good one.
The certainty equivalent is the sure amount that leaves her just as well off as the gamble; the gap
to the mean is what she would pay to get rid of the risk.

**Derivation.**
1. *Jensen for two outcomes.* Concavity ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]])
   says $u(\lambda x + (1-\lambda)y) \ge \lambda u(x) + (1-\lambda)u(y)$. Put $\lambda = p$: the left side is
   $u(E[X])$ for the lottery ($x$ with probability $p$, $y$ with $1-p$); the right side is $E[u(X)]$.
   So $u(E[X]) \ge E[u(X)]$. (For more outcomes, apply the two-point step repeatedly.)
2. *Risk premium is positive.* $u(CE) = E[u(X)] \le u(E[X])$, and $u$ is increasing, so $CE \le E[X]$.
3. *Affine invariance.* $E[a + bu(X)] = a + bE[u(X)]$ (linearity), so with $b > 0$ the ranking of any two
   lotteries is unchanged. A non-linear increasing transformation such as $\sqrt{u}$ does not commute
   with the expectation, so it can reverse rankings of lotteries (it preserves rankings of sure outcomes only).
4. *Linear $u$.* $E[a + bX] = a + bE[X]$: utility depends only on the mean.

**Generic illustration.** An investor with $u(w) = \sqrt w$ faces a lottery paying $16$ or $64$ with
probability $\tfrac12$ each.
- $E[X] = \tfrac12(16 + 64) = 40$.
- $E[u(X)] = \tfrac12(\sqrt{16} + \sqrt{64}) = \tfrac12(4 + 8) = 6$; compare $u(40) = \sqrt{40} \approx 6.32 > 6$: risk averse.
- $CE$: $\sqrt{CE} = 6 \Rightarrow CE = 36$. Risk premium $40 - 36 = 4$.
- A risk-neutral investor ($u(w) = w$) values the lottery at $40$ and would accept any sure amount above $40$ in exchange.
- Affine check: $\tilde u(w) = 3 + 2\sqrt{w}$ gives $E[\tilde u] = 15$ and $\tilde u(36) = 15$: same $CE$.

**Recognize it when** a statement gives a utility function over money ($\sqrt w$, $\ln w$, $-e^{-aw}$),
mentions "risk averse", "risk neutral", "insurance", "certainty equivalent", or asks whether a
player prefers a sure payment to a gamble.

**Common mistakes.**
- Computing $u(E[X])$ instead of $E[u(X)]$.
- Treating game payoffs as money and applying a utility function on top when the problem says they are utilities.
- Applying a non-linear transformation to payoffs and expecting mixed-strategy equilibria to survive it.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Probability distributions over finite outcomes

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Expected value and linearity

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.2 Testing ``work or shirk?''|C3.2 Testing ``work or shirk?'']] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.4 Talk, refunds and credibility|C4.4 Talk, refunds and credibility]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.2 A used-car market in the classroom|C7.2 A used-car market in the classroom]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.3 Winners who lose money|C8.3 Winners who lose money]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 7|Question 7]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 9|Question 9]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 4|Question 4]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]] · [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]] · [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]] · [[Listas/theory/maps/pratica-lecture-01#24. Tadelis 4.4|24. Tadelis 4.4]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]] · [[Listas/theory/maps/pratica-lecture-02#17. MWG 8.D.2|17. MWG 8.D.2]] · [[Listas/theory/maps/pratica-lecture-02#18. MWG 8.C.1|18. MWG 8.C.1]] · [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]] · [[Listas/theory/maps/pratica-lecture-03#15. Tadelis 6.3|15. Tadelis 6.3]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#6. Milgrom & Roberts Food for Thought 3|6. Milgrom & Roberts Food for Thought 3]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Independence and joint probabilities

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.2 Does a message help Alex and Chris meet?|C2.2 Does a message help Alex and Chris meet?]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#17. Milgrom & Roberts Mathematical Exercise 3|17. Milgrom & Roberts Mathematical Exercise 3]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]

### Conditional probability

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.3 Winners who lose money|C8.3 Winners who lose money]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 6|Question 6]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 12|Question 12]]

### Bayes' rule

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 5|Question 5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Expected utility and risk attitudes

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.2 The valuation cards, with money|C8.2 The valuation cards, with money]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]]
<!-- used-in:end -->
