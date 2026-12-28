---
tags: [theory, math]
date: 2026-12-05
---

# Geometric series and discounting

Whenever payoffs arrive over time (repeated games, bargaining over several rounds, reputations,
relational contracts, efficiency wages), a payoff received $t$ periods from now is weighted by
$\delta^t$, and the value of a stream is a sum of powers of $\delta$. This note derives the closed
forms of those sums, finite and infinite, and applies them to the streams that recur in the
course: constant streams starting now or next period, a deviation gain followed by a punishment, a
switch after $T$ periods, alternating and cyclical streams, and streams that start late. It also
explains the two readings of $\delta$: impatience and the probability that the game continues.

**Prerequisites:** [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]] (for the continuation-probability reading).
**Lecture notes:** [[Notas/L05/L05-03-discounting-histories-strategies|L05 discounting, histories, strategies]] · [[Notas/L05/L05-05-critical-discount-factor|L05 critical discount factor]] · [[Notas/L04/L04-06-finite-alternating-offers|L04 finite alternating offers]] · [[Notas/L04/L04-07-rubinstein-infinite-horizon|L04 Rubinstein]] · [[Notas/L06/L06-07-efficiency-wages|L06 efficiency wages]].
**Books:** Tadelis §2.4.2 Discounting Future Payoffs (p. 28) and §2.5.2 Discounted Future Consumption (p. 31); §10.2.1 Payoffs (p. 193); §11.3 The Infinite-Horizon Game (p. 228) · Gibbons §2.3.B Theory: Infinitely Repeated Games (p. 88).

## Finite geometric sum

**Statement.** For a number $\delta \ne 1$ and an integer $T \ge 1$,

$$S_T = \sum_{t=0}^{T-1}\delta^t = 1 + \delta + \delta^2 + \dots + \delta^{T-1} = \frac{1 - \delta^T}{1 - \delta}.$$

More generally, a sum with first term $a$, common ratio $\delta$ and $T$ terms is
$a\,\tfrac{1 - \delta^T}{1 - \delta}$. The sum from $t = k$ to $t = m$ (with $m \ge k$) has $m - k + 1$
terms and first term $\delta^k$:

$$\sum_{t=k}^{m}\delta^t = \delta^k\,\frac{1 - \delta^{m-k+1}}{1 - \delta}.$$

If $\delta = 1$, every term is $1$ and $S_T = T$.

**Intuition.** Multiplying the sum by $\delta$ shifts every term one place to the right. The shifted
sum and the original share all terms but the first of one and the last of the other, so their
difference is just "first minus one-past-the-last".

**Derivation.**
1. Write the sum: $S_T = 1 + \delta + \delta^2 + \dots + \delta^{T-1}$.
2. Multiply both sides by $\delta$: $\delta S_T = \delta + \delta^2 + \dots + \delta^{T-1} + \delta^{T}$.
3. Subtract line 2 from line 1. Every term from $\delta$ to $\delta^{T-1}$ appears in both and cancels:
   $S_T - \delta S_T = 1 - \delta^T$.
4. Factor the left side: $(1 - \delta)S_T = 1 - \delta^T$.
5. Divide by $1 - \delta \ne 0$: $S_T = \tfrac{1 - \delta^T}{1 - \delta}$.
6. *First term $a$:* $a + a\delta + \dots + a\delta^{T-1} = a\,S_T$ (factor out $a$).
7. *Sum from $k$ to $m$:* factor out $\delta^k$: $\delta^k(1 + \delta + \dots + \delta^{m-k}) = \delta^k S_{m-k+1}$.

**Generic illustration.**
- $1 + \tfrac12 + \tfrac14 + \tfrac18$: $T = 4$, $\delta = \tfrac12$; formula $\tfrac{1 - 1/16}{1/2} = \tfrac{15}{8} = 1.875$. Direct: $1 + 0.5 + 0.25 + 0.125 = 1.875$ ✓.
- A payment of $5$ per period for $4$ periods, the first one today, with $\delta = 0.9$:
  $5\cdot\tfrac{1 - 0.9^4}{1 - 0.9} = 5\cdot\tfrac{1 - 0.6561}{0.1} = 5\cdot 3.439 = 17.195$. Direct:
  $5(1 + 0.9 + 0.81 + 0.729) = 5\cdot 3.439$ ✓.
- Periods $3$ to $6$ only, $\delta = 0.9$: $0.9^3\cdot\tfrac{1 - 0.9^4}{0.1} = 0.729\cdot 3.439 \approx 2.507$.

**Recognize it when** a game is repeated a known, finite number of times, a bargaining game has $T$
rounds, a contract lasts $T$ periods, or a punishment lasts a fixed number of periods.

**Common mistakes.**
- Off-by-one in the number of terms: periods $0$ to $T-1$ are $T$ terms, periods $1$ to $T$ are also
  $T$ terms but start at $\delta$, so their sum is $\delta\,\tfrac{1-\delta^T}{1-\delta}$.
- Writing $\delta^{T-1}$ instead of $\delta^T$ in the numerator.

## Infinite geometric sum

**Statement.** If $|\delta| < 1$,

$$\sum_{t=0}^{\infty}\delta^t = \frac{1}{1-\delta}, \qquad \sum_{t=1}^{\infty}\delta^t = \frac{\delta}{1-\delta}, \qquad \sum_{t=k}^{\infty}\delta^t = \frac{\delta^k}{1-\delta}.$$

If $\delta \ge 1$ the sum of a positive constant stream is infinite. The *recursive form*: a value $V$
that satisfies $V = x + \delta V$ (today's payoff plus the discounted value of the same situation
tomorrow) equals $\tfrac{x}{1-\delta}$.

**Intuition.** With $\delta < 1$ the terms shrink geometrically, so adding infinitely many of them
gives a finite total. The tail starting at period $k$ is the whole sum scaled by $\delta^k$, because
it is the same stream seen $k$ periods later.

**Derivation.**
1. Take the finite sum $S_T = \tfrac{1 - \delta^T}{1 - \delta}$
   ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|Finite geometric sum]]) and let $T \to \infty$.
2. For $0 \le \delta < 1$: $\delta^T \to 0$. Reason: $\delta^T = e^{T\ln\delta}$ and $\ln\delta < 0$, so the
   exponent tends to $-\infty$ and $e^{(\cdot)}$ to $0$. (For $-1 < \delta < 0$, $|\delta^T| = |\delta|^T \to 0$.)
3. Hence $S_T \to \tfrac{1 - 0}{1 - \delta} = \tfrac{1}{1-\delta}$.
4. *Starting at $t = 1$:* $\sum_{t\ge1}\delta^t = \delta\sum_{t\ge0}\delta^t$ (factor out $\delta$) $= \tfrac{\delta}{1-\delta}$.
   Equivalently, $\tfrac{1}{1-\delta} - 1 = \tfrac{1 - (1-\delta)}{1-\delta} = \tfrac{\delta}{1-\delta}$.
5. *Starting at $t = k$:* factor out $\delta^k$: $\tfrac{\delta^k}{1-\delta}$.
6. *Recursive form:* $V = x + \delta V \Rightarrow V - \delta V = x \Rightarrow (1-\delta)V = x \Rightarrow V = \tfrac{x}{1-\delta}$.
   This is the same "$S - \delta S$" step, applied to the value instead of the sum, and it is how
   stationary games are solved: the continuation game looks exactly like the original one.
7. *Divergence for $\delta \ge 1$:* every term is at least $1$, so the partial sums exceed $T$ and grow without bound.

**Generic illustration.** With $\delta = 0.8$: $\sum_{t\ge0}0.8^t = \tfrac{1}{0.2} = 5$;
$\sum_{t\ge1}0.8^t = \tfrac{0.8}{0.2} = 4$; $\sum_{t\ge3}0.8^t = \tfrac{0.512}{0.2} = 2.56$. Check the split:
$1 + 0.8 + 0.64 + 2.56 = 5$ ✓.

**Recognize it when** a game is repeated "forever", "indefinitely", "with no known last period", or
an offer can be rejected and countered without limit.

**Common mistakes.**
- Using $\tfrac{1}{1-\delta}$ for a stream that starts next period (it is $\tfrac{\delta}{1-\delta}$).
- Applying the formula with $\delta \ge 1$.
- Forgetting that $\tfrac{1}{1-\delta}$ multiplies the per-period payoff: $\tfrac{x}{1-\delta}$, not $x + \tfrac{1}{1-\delta}$.

## Present value of payoff streams

**Statement.** A stream $(x_0, x_1, x_2, \dots)$, with $x_t$ received in period $t$, has present value

$$PV = \sum_{t=0}^{\infty}\delta^t x_t, \qquad 0 < \delta < 1,$$

and *average* (per-period equivalent) value $(1-\delta)\,PV$: the constant payment whose stream has
the same present value. The standard streams:

| Stream | Present value |
|---|---|
| $x$ in every period from $t = 0$ | $\dfrac{x}{1-\delta}$ |
| $x$ in every period from $t = 1$ | $\dfrac{\delta x}{1-\delta}$ |
| $d$ at $t = 0$, then $p$ forever | $d + \dfrac{\delta p}{1-\delta}$ |
| $x$ for $T$ periods ($t = 0,\dots,T-1$), then $y$ forever | $x\dfrac{1-\delta^T}{1-\delta} + \dfrac{\delta^T y}{1-\delta}$ |
| $d$ at $t = 0$, $p$ for $t = 1,\dots,T$, then $x$ forever | $d + \delta p\dfrac{1-\delta^T}{1-\delta} + \dfrac{\delta^{T+1}x}{1-\delta}$ |

With an interest rate $r > 0$: $\delta = \tfrac{1}{1+r}$.

**Intuition.** A payoff received $t$ periods later is worth $\delta^t$ times as much today. A stream
is cut into pieces (an initial payoff, a block of $T$ periods, a tail), each piece is a geometric
sum, and the tail is the infinite sum delayed by the number of periods that precede it.

**Derivation.**
1. *Constant stream from $t = 0$:* $\sum_t\delta^t x = x\sum_t\delta^t = \tfrac{x}{1-\delta}$
   ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|Infinite geometric sum]]).
2. *From $t = 1$:* $x\sum_{t\ge1}\delta^t = \tfrac{\delta x}{1-\delta}$.
3. *Deviation stream:* $d\cdot\delta^0 + \sum_{t\ge1}\delta^t p = d + \tfrac{\delta p}{1-\delta}$.
4. *Switch after $T$ periods:* split the sum at $T$:
   $\sum_{t=0}^{T-1}\delta^t x + \sum_{t\ge T}\delta^t y = x\tfrac{1-\delta^T}{1-\delta} + y\tfrac{\delta^T}{1-\delta}$.
5. *Three phases:* the middle block runs over $t = 1,\dots,T$ ($T$ terms, first term $\delta$), giving
   $\delta p\tfrac{1-\delta^T}{1-\delta}$; the tail starts at $T + 1$, giving $\tfrac{\delta^{T+1}x}{1-\delta}$.
6. *Average value:* the constant $\bar x$ with $\tfrac{\bar x}{1-\delta} = PV$ is $\bar x = (1-\delta)PV$.
7. *Interest rate:* a payment of $1$ next period is worth $\tfrac{1}{1+r}$ today, because $\tfrac{1}{1+r}$
   invested today at rate $r$ grows to $1$.

**Generic illustration.** $\delta = 0.75$. Stream A pays $4$ today and $10$ in every later period;
stream B pays $8$ in every period.
- $PV_A = 4 + \tfrac{0.75\cdot 10}{0.25} = 4 + 30 = 34$.
- $PV_B = \tfrac{8}{0.25} = 32$.
- Averages: $(1 - 0.75)\cdot 34 = 8.5$ versus $8$. A is better despite the low start.
- Stream C pays $8$ for two periods and $3$ forever after:
  $8\cdot\tfrac{1 - 0.5625}{0.25} + \tfrac{0.5625\cdot 3}{0.25} = 8\cdot 1.75 + 6.75 = 14 + 6.75 = 20.75$.

**Recognize it when** a player compares "cooperate forever" with "deviate once and be punished",
a contract pays wages over time, or a reputation is worth future business.

**Common mistakes.**
- Mixing timing: the deviation gain is today (undiscounted), the punishment starts tomorrow (discounted by $\delta$).
- Forgetting $\delta^T$ (or $\delta^{T+1}$) on a tail that starts later.
- Comparing an average value with a present value.

## Discount factor as patience or continuation probability

**Statement.** The factor $\delta$ can come from two sources, and they multiply:

1. *Impatience:* a payoff one period later is worth $\beta \in (0,1)$ of the same payoff today; with
   an interest rate $r$, $\beta = \tfrac{1}{1+r}$.
2. *Continuation probability:* after each period the interaction continues with probability
   $q \in (0,1)$ and ends forever with probability $1 - q$, independently across periods.

With both, the expected discounted value of a stream $x_t$ is $\sum_t (\beta q)^t x_t$: the effective
discount factor is $\delta = \beta q$. The expected number of periods played is $\tfrac{1}{1-q}$.

**Intuition.** A payoff in period $t$ is collected only if the relationship survives $t$
continuation draws, which happens with probability $q^t$; if collected it is worth $\beta^t$ today.
A game that might end at any moment behaves like an infinitely repeated game with a lower discount
factor, which is why "no known last period" suffices for infinite-horizon reasoning.

**Derivation.**
1. *Survival to period $t$.* The game reaches $t$ only if it continues after periods $0, 1, \dots, t-1$:
   $t$ independent events, each with probability $q$. By independence
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]), the probability is $q^t$.
2. *Expected value.* The payoff of period $t$ is $x_t$ if the game reaches $t$ and $0$ otherwise. Its
   expectation is $q^t x_t$ ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]);
   discounted, $\beta^t q^t x_t$. Linearity of expectation lets us add over $t$:
   $E\big[\sum_t \beta^t x_t\mathbf{1}\{\text{reach } t\}\big] = \sum_t(\beta q)^t x_t$.
3. *Expected length.* The number of periods played is $\sum_t \mathbf{1}\{\text{reach } t\}$; its expectation
   is $\sum_{t\ge0}q^t = \tfrac{1}{1-q}$.

**Generic illustration.**
- An interest rate of $25\%$ per period gives $\beta = \tfrac{1}{1.25} = 0.8$.
- A partnership that continues each period with probability $q = 0.9$ is expected to last
  $\tfrac{1}{0.1} = 10$ periods. With $\beta = 0.95$ the effective factor is $\delta = 0.95\cdot0.9 = 0.855$.
- A constant payoff of $2$ per period is then worth $\tfrac{2}{1 - 0.855} = \tfrac{2}{0.145} \approx 13.8$.

**Recognize it when** the statement says "the game continues with probability", "the relationship
ends with probability", "the firm survives each year with probability", gives an interest rate, or
asks how patience or the chance of future interaction affects cooperation.

**Common mistakes.**
- Using $\delta = 1 - r$ instead of $\tfrac{1}{1+r}$ (close only for small $r$).
- Adding the two sources ($\beta + q$) instead of multiplying them.
- Treating $1 - q$ (the probability of ending) as the discount factor.

## Alternating and delayed streams

**Statement.**

1. *Alternating stream* $a, b, a, b, \dots$ starting at $t = 0$:
   $$PV = a + \delta b + \delta^2 a + \delta^3 b + \dots = \frac{a + \delta b}{1 - \delta^2}.$$
   Starting with $b$: $\tfrac{b + \delta a}{1-\delta^2}$.
2. *Cycle of length $L$* repeating $(x_0, x_1, \dots, x_{L-1})$ forever:
   $$PV = \frac{\sum_{t=0}^{L-1}\delta^t x_t}{1 - \delta^L}.$$
   A payment $x$ every $L$ periods (and $0$ in between), first paid today: $\tfrac{x}{1-\delta^L}$.
3. *Delay:* any stream that starts $k$ periods later is worth $\delta^k$ times its value had it started today.

**Intuition.** An alternating stream is a stream of *pairs* $(a + \delta b)$, one pair every two
periods, so its ratio is $\delta^2$, not $\delta$. Delay multiplies by $\delta$ per period waited: in
bargaining, an agreement reached one round later shrinks every share by the factor $\delta$.

**Derivation.**
1. *Group in cycles.* For a cycle of length $L$, the stream is the first cycle, plus the same cycle
   delayed by $L$, plus delayed by $2L$, and so on:
   $PV = C + \delta^L C + \delta^{2L}C + \dots$ with $C = \sum_{t=0}^{L-1}\delta^t x_t$.
2. This is an infinite geometric sum with ratio $\delta^L$, and $0 < \delta^L < 1$:
   $PV = C\cdot\tfrac{1}{1-\delta^L}$ ([[Listas/theory/math/M05-geometric-series#Infinite geometric sum|Infinite geometric sum]]).
3. *Recursive check.* After one cycle, the continuation is the same stream: $PV = C + \delta^L PV$,
   so $(1 - \delta^L)PV = C$.
4. *Alternating case:* $L = 2$, $C = a + \delta b$, so $PV = \tfrac{a + \delta b}{1-\delta^2}$.
5. *Delay by $k$:* $\sum_{t\ge0}\delta^{t+k}x_t = \delta^k\sum_{t\ge0}\delta^t x_t$ (factor out $\delta^k$).
6. *Useful factorization:* $1 - \delta^2 = (1-\delta)(1+\delta)$, so the alternating value can also be
   written $\tfrac{a + \delta b}{(1-\delta)(1+\delta)}$, and its average value is $\tfrac{a + \delta b}{1+\delta}$,
   a weighted average of $a$ and $b$ that puts more weight on the first payment.

**Generic illustration.**
- $a = 6$, $b = 2$, $\delta = 0.5$: $PV = \tfrac{6 + 0.5\cdot 2}{1 - 0.25} = \tfrac{7}{0.75} = \tfrac{28}{3} \approx 9.33$.
  Partial sums: $6,\ 7,\ 8.5,\ 8.75,\ 9.125,\ 9.1875,\ 9.28,\ \dots \to 9.33$ ✓. Average value
  $\tfrac{7}{1.5} \approx 4.67$, above the simple average $4$ because the larger payment comes first.
- Starting with $b$: $\tfrac{2 + 0.5\cdot 6}{0.75} = \tfrac{5}{0.75} \approx 6.67$.
- A dividend of $10$ paid every third period, first today, $\delta = 0.9$: $\tfrac{10}{1 - 0.729} = \tfrac{10}{0.271} \approx 36.9$.
- *Delay in bargaining.* A share $s$ agreed in round $t$ (rounds counted from $0$) is worth $\delta^t s$
  today: with $\delta = 0.9$, a share of $0.6$ two rounds from now is worth $0.81\cdot0.6 = 0.486$ today.

**Recognize it when** players take turns (alternating offers, rotating who gets the high payoff,
taking turns in a coordination game), a punishment or reward phase recurs in cycles, or an
agreement or payoff comes after a delay.

**Common mistakes.**
- Using the ratio $\delta$ instead of $\delta^2$ for an alternating stream.
- Mislabeling who receives $a$ first; the first payment is undiscounted.
- Forgetting the $\delta^k$ factor on a delayed stream, or applying it twice.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Finite geometric sum

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#28. Milgrom & Roberts Mathematical Exercise 1|28. Milgrom & Roberts Mathematical Exercise 1]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 3|Question 3]]

### Infinite geometric sum

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.4 A cartel that cannot see its partner|C5.4 A cartel that cannot see its partner]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 2|Question 2]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 10|Question 10]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-05#21. Tadelis 10.7|21. Tadelis 10.7]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#13. Muñoz-Garcia Ch. 6 Ex. 3|13. Muñoz-Garcia Ch. 6 Ex. 3]] · [[Listas/theory/maps/pratica-lecture-06#14. Gibbons 2.15|14. Gibbons 2.15]] · [[Listas/theory/maps/pratica-lecture-06#15. Tadelis 10.4|15. Tadelis 10.4]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#21. Cabral 9.15|21. Cabral 9.15]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#23. Gibbons 2.14|23. Gibbons 2.14]] · [[Listas/theory/maps/pratica-lecture-06#26. Tadelis 10.10|26. Tadelis 10.10]] · [[Listas/theory/maps/pratica-lecture-06#27. Gibbons 2.17|27. Gibbons 2.17]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]] · [[Listas/theory/maps/ps-3#Question 6|Question 6]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]] · [[Listas/theory/maps/ps-3#Question 8|Question 8]]

### Present value of payoff streams

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 7|Question 7]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#5. Tadelis 10.2|5. Tadelis 10.2]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]] · [[Listas/theory/maps/pratica-lecture-05#25. MWG 12.AA.2|25. MWG 12.AA.2]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#9. Tadelis 10.8|9. Tadelis 10.8]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]] · [[Listas/theory/maps/pratica-lecture-06#24. Tadelis 11.7|24. Tadelis 11.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 6|Question 6]] · [[Listas/theory/maps/ps-2#Question 7|Question 7]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 1|Question 1]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 4|Question 4]]

### Discount factor as patience or continuation probability

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C5.2 The shadow of the future in the laboratory|C5.2 The shadow of the future in the laboratory]]
- **Real lists only:** [[Listas/theory/maps/extra-real-lists#Muñoz-Garcia Ch. 6 Ex. 8|Muñoz-Garcia Ch. 6 Ex. 8]]
- **Exam-style list, Aulas 1-2:** [[Listas/theory/maps/lista-aulas-01-02#Question 5|Question 5]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 11|Question 11]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#9. Tadelis 8.15|9. Tadelis 8.15]] · [[Listas/theory/maps/pratica-lecture-04#12. Tadelis 8.16|12. Tadelis 8.16]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#22. Tadelis 9.5|22. Tadelis 9.5]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#2. Cabral 9.1|2. Cabral 9.1]] · [[Listas/theory/maps/pratica-lecture-06#12. Tadelis 11.5|12. Tadelis 11.5]] · [[Listas/theory/maps/pratica-lecture-06#16. Milgrom & Roberts Mathematical Exercise 5|16. Milgrom & Roberts Mathematical Exercise 5]]

### Alternating and delayed streams

- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 5|Question 5]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 6|Question 6]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#6. Muñoz-Garcia Ex. 1|6. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-05#9. Cabral 7.12|9. Cabral 7.12]] · [[Listas/theory/maps/pratica-lecture-05#10. Tadelis 10.3|10. Tadelis 10.3]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#8. Tadelis 11.3|8. Tadelis 11.3]] · [[Listas/theory/maps/pratica-lecture-06#20. Muñoz-Garcia Ch. 6 Ex. 5|20. Muñoz-Garcia Ch. 6 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-06#22. Muñoz-Garcia Ch. 6 Ex. 10|22. Muñoz-Garcia Ch. 6 Ex. 10]] · [[Listas/theory/maps/pratica-lecture-06#25. Cabral 9.19|25. Cabral 9.19]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 2|Question 2]] · [[Listas/theory/maps/ps-3#Question 3|Question 3]] · [[Listas/theory/maps/ps-3#Question 5|Question 5]] · [[Listas/theory/maps/ps-3#Question 7|Question 7]]
<!-- used-in:end -->
