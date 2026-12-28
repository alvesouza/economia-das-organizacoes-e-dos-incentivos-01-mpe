---
tags: [theory, concept]
date: 2026-12-05
---

# Auctions

An auction is a Bayesian game: each bidder knows its own value for the object, not the others', and
chooses a bid as a function of its value. This note sets up the formats and the independent
private values model, then derives the equilibrium bidding of each format: truthful bidding as a
weakly dominant strategy in the second-price auction, bid shading in the first-price auction (by
guessing a linear bid and by the first-order condition on the probability of winning), and bidding
in the all-pay auction. It computes expected revenue with order statistics, states and proves revenue
equivalence, treats common values and the winner's curse, reserve prices, the double auction between
a privately informed buyer and seller, and the bid function as a differential equation. Reach for it when a statement
describes bidders, sealed bids, a highest bidder who wins, values drawn from a distribution, or an
object whose worth is the same for everyone but uncertain.

**Prerequisites:** [[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|C20 · type-contingent strategies]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|C20 · BNE]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/math/M07-continuous-distributions#Density and cumulative distribution|M07 · density and CDF]] · [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07 · uniform]] · [[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|M07 · one draw beats the others]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07 · integrals]] · [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07 · expectations]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01 · product rule]] · [[Listas/theory/math/M01-derivatives#Chain rule|M01 · chain rule]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]].
**Lecture notes:** [[Notas/L07/L07-06-second-price-english|L07 · second-price and English]] · [[Notas/L07/L07-07-first-price-dutch|L07 · first-price and Dutch]] · [[Notas/L07/L07-08-revenue-equivalence|L07 · revenue equivalence]] · [[Notas/L07/L07-09-common-values-curses|L07 · common values and curses]].
**Books:** Tadelis Ch. 13, §13.1 Independent Private Values (p. 272: 13.1.1 Second-Price Sealed-Bid Auctions p. 272, 13.1.2 English Auctions p. 275, 13.1.3 First-Price Sealed-Bid and Dutch Auctions p. 276, 13.1.4 Revenue Equivalence p. 279), §13.2 Common Values and the Winner's Curse (p. 282); Gibbons §3.2.B An Auction (p. 155); Cabral §6.4 Auctions and negotiations (p. 140); Muñoz-Garcia & Toro-Gonzalez Ch. 8 Auctions (pp. 349–373).

## Auction formats and private values

### Statement

One indivisible object is sold to one of $n$ bidders.

**Independent private values (IPV).** Bidder $i$'s value $v_i$ is its private type; the values are
independent draws from a CDF $F$ on $[0,\bar v]$ with density $f>0$; each bidder knows its own value
and $F$. A bidder that wins and pays $P$ gets $v_i-P$; one that loses and pays $P$ gets $-P$
(risk-neutral, quasi-linear). A bidding strategy is a function $b_i:[0,\bar v]\to[0,\infty)$, a
type-contingent strategy ([[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|C20]]).

**Formats.**

| Format | Rule | Winner pays |
|---|---|---|
| First-price sealed bid | highest bid wins | its own bid |
| Second-price sealed bid (Vickrey) | highest bid wins | the second-highest bid |
| Dutch (descending clock) | price falls until someone stops it | the price at which it stopped |
| English (ascending clock) | price rises, bidders drop out | the price at which the last rival dropped |
| All-pay | highest bid wins | **every** bidder pays its own bid |

**Strategic equivalences.** The Dutch auction is strategically identical to the first-price sealed-bid
auction (for any values, private or not). Under private values the English auction is equivalent in
outcome to the second-price auction: staying in until the price reaches one's value is weakly dominant,
and the winner pays (about) the second-highest value (Tadelis Prop. 13.2, p. 275).

### Intuition

Formats differ in what the winner pays, and that changes how bids relate to values. In the Dutch
auction nothing is learned before you act (the auction ends the moment anyone acts), so choosing when
to stop the clock is the same as writing down a bid. In the English auction with private values,
the others' dropping out tells you nothing about your own value, so you stay while the price is below
it.

### Derivation

1. **Dutch = first-price.** In the Dutch auction a bidder's only decision is the price $b_i$ at which
   it will stop the clock if no one has stopped it before. No information arrives before that moment
   that could change the plan (if someone else stops first, the auction is over). So a strategy is a
   map from values to stopping prices, exactly a bid function. The highest stopping price stops the
   clock first, and its owner pays it. The map from strategy profiles to outcomes is the same as in the
   first-price auction, hence the same equilibria.
2. **English with private values.** Suppose the current price is $p$ and bidder $i$ is still in.
   If $p<v_i$: staying in can only lead to winning at a price below $v_i$ (positive payoff) or to the
   others staying longer (and then $i$ can still quit later); quitting now gets 0. So staying is weakly
   better. If $p\ge v_i$: winning from now on means paying at least $v_i$, so quitting is weakly
   better. Hence "quit when the price reaches $v_i$" is weakly dominant.
3. **Outcome of the English auction.** With everyone quitting at its value, the clock stops when the
   second-highest value bidder quits, so the highest-value bidder wins and pays the second-highest
   value: the same outcome as truthful bidding in the second-price auction.

### Generic illustration

Four bidders with values $12,9,7,4$.

- English: the price rises; the bidders with 4 and 7 drop out, the one with 9 drops out at 9; the
  bidder with 12 wins and pays 9.
- Second-price with truthful bids: bids $12,9,7,4$; the 12-bidder wins and pays 9.
- First-price or Dutch: the winner pays its own bid, which (next sections) is below its value; whether
  the price exceeds or falls short of 9 depends on the equilibrium bid function.

### Recognize it when

- "Sealed bids", "the highest bidder wins and pays...", "a descending clock", "the auctioneer raises
  the price".
- Values "drawn independently from" a distribution, known only to each bidder.

### Common mistakes

- Treating the English auction as equivalent to the first-price auction (it matches the second-price).
- Forgetting that in the all-pay auction losers pay too.
- Writing a bid as a number when the question needs a bid **function** of the value.

## Second-price auction and weak dominance

### Statement

(Vickrey; Tadelis Prop. 13.1, p. 273.) In a second-price sealed-bid auction with private values,
bidding one's value, $b_i(v_i)=v_i$, **weakly dominates** every other bid: it is never worse, whatever
the others bid, and for each alternative bid it is strictly better against some bids of the others
([[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]]). In particular
truthful bidding is a Bayesian Nash equilibrium for any distribution of values, any number of
bidders, and any beliefs.

### Intuition

Your bid decides **whether** you win, never **what** you pay (you pay the highest rival bid). So the
bid should make you win exactly when winning is worth it, which is when the highest rival bid is
below your value. Bidding your value does that. Overbidding adds only wins at prices above your value;
underbidding loses only wins at prices below it.

### Derivation

Fix bidder $i$ with value $v$ and let $B=\max_{j\ne i}b_j$ be the highest rival bid. With bid $b$,
$i$'s payoff is
$$u(b;B)=\begin{cases}v-B & b>B\\ \dfrac{v-B}{k} & b=B\ (\text{tie among }k\text{ bidders, broken at random})\\ 0 & b<B.\end{cases}$$

**Overbidding, $b'>v$** — case analysis over $B$
([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]):

| Case | Truthful $b=v$ | Overbid $b'$ | Comparison |
|---|---|---|---|
| $B<v$ | wins, $v-B>0$ | wins, $v-B$ | equal |
| $B=v$ | tie, $\frac{v-B}{k}=0$ | wins, $v-B=0$ | equal |
| $v<B<b'$ | loses, $0$ | wins, $v-B<0$ | truthful strictly better |
| $B=b'$ | loses, $0$ | tie, $\frac{v-B}{k}<0$ | truthful strictly better |
| $B>b'$ | loses, $0$ | loses, $0$ | equal |

**Underbidding, $b''<v$:**

| Case | Truthful $b=v$ | Underbid $b''$ | Comparison |
|---|---|---|---|
| $B<b''$ | wins, $v-B$ | wins, $v-B$ | equal |
| $B=b''$ | wins, $v-B>0$ | tie, $\frac{v-B}{k}<v-B$ | truthful strictly better |
| $b''<B<v$ | wins, $v-B>0$ | loses, $0$ | truthful strictly better |
| $B=v$ | tie, $0$ | loses, $0$ | equal |
| $B>v$ | loses, $0$ | loses, $0$ | equal |

1. In both tables truthful bidding is never worse: it weakly dominates every alternative.
2. Each alternative is strictly worse for an interval of $B$ (rival bids between the alternative and
   $v$), which the others' bids can reach, so the dominance is not just equality.
3. Because truthful bidding is a best response to **every** $B$, it is a best response to every
   belief about $B$, so all bidders bidding their values is a BNE whatever $F$ and $n$.
4. **Expected payment.** The truthful winner is the highest-value bidder and pays the second-highest
   value; expected revenue is $E[V_{(2)}]$, the mean of the second-highest of $n$ values (computed in
   the revenue section).

### Generic illustration

Value $v=50$; compare bids 50, 70 and 40 against four possible highest rival bids:

| $B$ | bid 50 | bid 70 | bid 40 |
|---|---|---|---|
| 30 | $50-30=20$ | 20 | 20 |
| 45 | 5 | 5 | 0 |
| 60 | 0 | $50-60=-10$ | 0 |
| 80 | 0 | 0 | 0 |

Bid 50 is never beaten; 70 loses against $B=60$, 40 loses against $B=45$.

### Recognize it when

- "Second-price", "Vickrey", "the winner pays the second-highest bid", "an English auction with
  private values".
- "Show that bidding your value is a weakly dominant strategy."
- A question asks whether the optimal bid depends on the number of bidders, the distribution or risk
  attitudes (under private values it does not).

### Common mistakes

- Checking only overbidding (or only underbidding).
- Ignoring ties, or showing only "never worse" without a case of "strictly better".
- Concluding that truthful bidding is the **only** equilibrium: weak dominance makes it the natural
  one, not the unique Nash equilibrium.
- Carrying the result to common values, where it fails (last section).

## First-price auction and bid shading

### Statement

IPV with $n$ bidders and values i.i.d. with CDF $F$ on $[0,\bar v]$, $F(0)=0$. Let
$G(x)=F(x)^{n-1}$ be the CDF of $Y$, the **highest of the other $n-1$ values**
([[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|M07]]),
with density $g=G'$. The symmetric, increasing BNE of the first-price auction is
$$\beta(v)=E[\,Y\mid Y<v\,]=\frac{\int_0^v x\,g(x)\,dx}{G(v)}=v-\frac{\int_0^vF(x)^{n-1}\,dx}{F(v)^{n-1}}$$
(Tadelis (13.7), p. 278). With values uniform on $[0,1]$:
$$\beta(v)=\frac{n-1}{n}\,v\qquad(\text{Tadelis (13.8), p. 279}).$$
Bids are **shaded** below values ($\beta(v)<v$ for $v>0$), and the shading shrinks as $n$ grows.

### Intuition

In a first-price auction bidding your value guarantees a payoff of zero, so you bid less. Lowering the
bid raises the margin when you win but lowers the chance of winning; the optimal bid balances the two.
In equilibrium you bid what the strongest rival is expected to be worth **given that you beat him**:
just enough to win in exactly the cases a truthful second-price bidder would, paying on average the
same.

### Derivation

**(a) Uniform values on $[0,1]$: guess a linear bid and verify.**

1. Guess that every other bidder bids $b_j=\beta v_j$ for some $\beta>0$.
2. Bidder $i$ with value $v$ bidding $b\in[0,\beta]$ beats bidder $j$ iff $\beta v_j<b\iff v_j<b/\beta$,
   which has probability $F(b/\beta)=b/\beta$ (uniform CDF,
   [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07]]). Ties have
   probability zero.
3. The $n-1$ rivals' values are independent, so $i$ beats all of them with probability
   $(b/\beta)^{n-1}$ ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]).
4. Expected payoff: $U(b)=(v-b)\Big(\dfrac{b}{\beta}\Big)^{n-1}$ for $0\le b\le\beta$. A bid above $\beta$
   wins for sure and pays more than $\beta$, which also wins for sure, so it is never optimal.
5. Differentiate (product rule and power rule,
   [[Listas/theory/math/M01-derivatives#Product and quotient rules|M01]]):
   $U'(b)=-\Big(\dfrac{b}{\beta}\Big)^{n-1}+(v-b)\,\dfrac{(n-1)b^{n-2}}{\beta^{n-1}}=\dfrac{b^{n-2}}{\beta^{n-1}}\big[(n-1)(v-b)-b\big]$
   (factor out $b^{n-2}/\beta^{n-1}$).
6. The bracket is $(n-1)v-nb$: positive for $b<\frac{n-1}{n}v$, negative above. So $U$ rises then
   falls and the unique maximum is at $b=\frac{n-1}{n}v$ (the FOC with a sign check,
   [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]).
7. This best response is linear in $v$ with slope $\frac{n-1}{n}$, whatever $\beta$ the others use. The
   guess is consistent iff $\beta=\frac{n-1}{n}$. It also satisfies step 4's range: $\frac{n-1}{n}v\le\frac{n-1}{n}=\beta$
   because $v\le1$.
8. Hence $\beta(v)=\frac{n-1}{n}v$ is a symmetric BNE.

**(b) Any distribution: the first-order condition on the probability of winning.**

9. Suppose the others use the same strictly increasing, differentiable $\beta$. Bidder $i$ bidding $b$
   wins iff $\beta(v_j)<b$ for all $j$, i.e. $v_j<\beta^{-1}(b)$ for all $j$, with probability
   $F(\beta^{-1}(b))^{n-1}=G(\beta^{-1}(b))$.
10. Expected payoff $U(b;v)=(v-b)\,G(\beta^{-1}(b))$.
11. **Derivative of the inverse.** From $\beta(\beta^{-1}(b))=b$, differentiate both sides in $b$ with
    the chain rule ([[Listas/theory/math/M01-derivatives#Chain rule|M01]]):
    $\beta'(\beta^{-1}(b))\cdot(\beta^{-1})'(b)=1$, so $(\beta^{-1})'(b)=\dfrac{1}{\beta'(\beta^{-1}(b))}$.
12. FOC (product rule, chain rule, step 11):
    $-G(\beta^{-1}(b))+(v-b)\,g(\beta^{-1}(b))\dfrac{1}{\beta'(\beta^{-1}(b))}=0$.
13. **Impose equilibrium.** In a symmetric equilibrium the optimal bid of type $v$ is $b=\beta(v)$,
    so $\beta^{-1}(b)=v$: $\ -G(v)+\big(v-\beta(v)\big)\dfrac{g(v)}{\beta'(v)}=0$.
14. Multiply by $\beta'(v)$ and rearrange: $\beta'(v)G(v)+\beta(v)g(v)=v\,g(v)$.
15. The left side is the derivative of the product $\beta(v)G(v)$ (product rule). So
    $\dfrac{d}{dv}\big[\beta(v)G(v)\big]=v\,g(v)$.
16. Integrate both sides from 0 to $v$ (fundamental theorem of calculus,
    [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|M07]]):
    $\beta(v)G(v)-\beta(0)G(0)=\int_0^vx\,g(x)\,dx$. Since $G(0)=F(0)^{n-1}=0$ and $\beta(0)$ is finite,
    $\beta(v)=\dfrac{\int_0^vx\,g(x)\,dx}{G(v)}$.
17. **As a conditional expectation.** The density of $Y$ conditional on $Y<v$ is $g(x)/G(v)$ on
    $[0,v]$, so step 16 is $E[Y\mid Y<v]$
    ([[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|M07]]).
18. **Integration by parts, from the product rule.** $\frac{d}{dx}[xG(x)]=G(x)+xg(x)$. Integrate from 0
    to $v$: $vG(v)-0=\int_0^vG(x)dx+\int_0^vxg(x)dx$. So $\int_0^vxg(x)dx=vG(v)-\int_0^vG(x)dx$, and
    dividing by $G(v)$: $\beta(v)=v-\dfrac{\int_0^vF(x)^{n-1}dx}{F(v)^{n-1}}$. The subtracted term is
    positive: that is the shading.
19. **Check with the uniform.** $F(x)=x$: $\int_0^vx^{n-1}dx=\frac{v^n}{n}$ (power rule for integrals);
    divided by $v^{n-1}$ gives $\frac{v}{n}$; so $\beta(v)=v-\frac vn=\frac{n-1}{n}v$, as in part (a).

### Generic illustration

Three bidders, values uniform on $[0,60]$, so $F(x)=x/60$ and $G(x)=(x/60)^2$.

- $\int_0^v(x/60)^2dx=\frac{v^3}{3\cdot3600}$; divided by $(v/60)^2=\frac{v^2}{3600}$ gives $\frac v3$; so
  $\beta(v)=v-\frac v3=\frac23v$.
- A bidder with $v=45$ bids $30$. Rivals bid $\frac23v_j$, so it beats one rival iff $v_j<1.5b$:
  probability $1.5b/60=b/40$; both rivals: $(b/40)^2$.
- $U(b)=(45-b)\frac{b^2}{1600}$, $U'(b)=\frac{2b(45-b)-b^2}{1600}=\frac{b(90-3b)}{1600}=0\Rightarrow b=30$. ✓
- Expected payoff $15\cdot(30/40)^2=15\cdot0.5625=8.44$.
- Same bid function from a different primitive: two bidders with $F(x)=x^2$ on $[0,1]$ also have
  $G(x)=x^2$ and therefore also bid $\beta(v)=v-\frac{v^3/3}{v^2}=\frac23v$. Only the distribution of the
  strongest rival, $G$, matters.

### Recognize it when

- "First-price sealed-bid", "Dutch auction", "the winner pays its bid".
- "Show that bidding $kv$ is an equilibrium", "find the symmetric equilibrium bid function".
- A question on how bids change with the number of bidders.

### Common mistakes

- Using the probability that one rival is beaten, $F$, instead of all $n-1$ rivals, $F^{n-1}$.
- Writing the win probability as $F(b)$ instead of $F(\beta^{-1}(b))$: the rival's **bid**, not value,
  must be below $b$.
- Imposing $b=\beta(v)$ before differentiating, which removes the trade-off the FOC is about.
- Forgetting that bids above the highest rival bid are wasted (step 4).
- Dropping the boundary condition $\beta(0)=0$ (a zero-value bidder bids zero).

## All-pay and other formats

### Statement

**All-pay auction** (IPV, $n$ bidders, CDF $F$, $G=F^{n-1}$): the highest bid wins and every bidder pays
its bid. The symmetric increasing BNE is
$$\beta^{AP}(v)=\int_0^vx\,g(x)\,dx=G(v)\,E[Y\mid Y<v],$$
and with values uniform on $[0,1]$,
$$\beta^{AP}(v)=\frac{n-1}{n}\,v^n .$$
The all-pay bid of type $v$ equals its **expected payment** in the first-price and second-price
auctions (an instance of revenue equivalence). All-pay auctions model contests, lobbying, races and
wars of attrition where effort is spent whether or not one wins.

### Intuition

Since the bid is paid for sure, a bidder bids little unless it is likely to win. Low types bid almost
nothing (their chance of winning is tiny); high types bid aggressively. The bid of each type is
exactly what it would pay on average in the other formats, because what the winner pays there is
spread here over all the cases, winning or losing.

### Derivation

1. Suppose the others use a strictly increasing, differentiable $\beta$. Bidding $b$ wins with
   probability $G(\beta^{-1}(b))$ (first-price section, step 9) and costs $b$ for sure:
   $U(b;v)=v\,G(\beta^{-1}(b))-b$.
2. FOC (chain rule and the inverse-function derivative of the previous section, step 11):
   $v\,g(\beta^{-1}(b))\dfrac{1}{\beta'(\beta^{-1}(b))}-1=0$.
3. Equilibrium $b=\beta(v)$: $\dfrac{v\,g(v)}{\beta'(v)}=1$, so $\beta'(v)=v\,g(v)$.
4. Type 0 never wins, so any positive bid gives it a negative payoff: $\beta(0)=0$.
5. Integrate from 0 to $v$: $\beta(v)=\int_0^vx\,g(x)\,dx$, which is $G(v)E[Y\mid Y<v]$ by step 17 of the
   previous section.
6. **Uniform.** $G(x)=x^{n-1}$, $g(x)=(n-1)x^{n-2}$, so
   $\beta(v)=\int_0^v(n-1)x^{n-1}dx=(n-1)\frac{v^n}{n}$.
7. **Comparison with the first-price bid.** $\beta^{AP}(v)=G(v)\,\beta^{FP}(v)$: the all-pay bid is the
   first-price bid times the probability of winning, which is the expected payment of type $v$ in the
   first-price auction. In the second-price auction type $v$ pays $Y$ when $Y<v$, with expectation
   $\int_0^vx\,g(x)dx$: the same number.
8. **Other formats.** Dutch = first-price and English ≈ second-price (first section). Any format with a
   symmetric increasing equilibrium can be solved with the same three steps: write the win probability
   as $G(\beta^{-1}(b))$, write what is paid in each event, take the FOC and impose $b=\beta(v)$.

### Generic illustration

Two bidders, values uniform on $[0,10]$: $F(x)=G(x)=x/10$, $g=1/10$.

- All-pay: $\beta^{AP}(v)=\int_0^vx/10\,dx=v^2/20$. Type $v=8$ bids $3.2$, wins with probability 0.8,
  payoff $0.8\cdot8-3.2=3.2$.
- First-price: $\beta(v)=v/2$, type 8 bids 4, payoff $(8-4)\cdot0.8=3.2$.
- Second-price: type 8 pays the rival's value when it is below 8, expected payment
  $\int_0^8x/10\,dx=3.2$, payoff $6.4-3.2=3.2$.
- Three formats, one expected payoff for type 8, as revenue equivalence predicts.

### Recognize it when

- "Every bidder pays its bid", "contest", "lobbying expenditures", "R&D race where effort is sunk".
- An unusual payment rule (third price, a fee for bidding) where the method of step 8 applies.

### Common mistakes

- Multiplying the bid by the probability of winning in the payoff (the bid is paid for sure).
- Forgetting the boundary condition and adding a constant to $\beta$.
- Comparing all-pay and first-price **bids** and concluding the seller earns less in the all-pay
  auction: the seller collects every bid.

## Revenue equivalence and expected revenue

### Statement

**Order statistics.** Let $V_{(1)}\ge V_{(2)}$ be the highest and second-highest of $n$ i.i.d. values
with CDF $F$. Then
$$\Pr(V_{(1)}\le x)=F(x)^n,\qquad \Pr(V_{(2)}\le x)=F(x)^n+nF(x)^{n-1}\big(1-F(x)\big).$$
For values uniform on $[0,1]$: $E[V_{(1)}]=\frac{n}{n+1}$ and $E[V_{(2)}]=\frac{n-1}{n+1}$.

**Revenue equivalence theorem** (Tadelis p. 280; Myerson, Riley–Samuelson). With IPV, i.i.d. values
from a continuous $F$, risk-neutral bidders, consider any auction format and any symmetric equilibrium
in which (i) the bidder with the highest value wins, and (ii) a bidder with the lowest value has
expected payoff zero. Then every type's expected payment, every type's expected payoff, and the
seller's expected revenue are the same as in the second-price auction:
$$\text{expected revenue}=E[V_{(2)}],\qquad\text{uniform on }[0,1]:\ \frac{n-1}{n+1}.$$
Expected payment of type $v$: $m(v)=vG(v)-\int_0^vG(x)dx$; expected payoff: $U(v)=\int_0^vG(x)dx$.

**When it fails:** risk-averse bidders (first-price raises more), asymmetric value distributions,
correlated or common values, budget constraints, collusion, or formats that do not always allocate to
the highest value.

### Intuition

In every efficient format a bidder of value $v$ wins with the same probability $G(v)$. A bidder could
always pretend to be a slightly different type, so its equilibrium payoff must grow with its type at
exactly the rate at which it wins: that pins down payoffs, hence payments, up to the payoff of the
lowest type. Formats only rearrange **when** and **how** the payment is made, not how much on average.

### Derivation

**Order statistics** ([[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|M07]]).

1. $V_{(1)}\le x$ iff every value is $\le x$; by independence the probability is $F(x)^n$.
2. $V_{(2)}\le x$ iff at most one value exceeds $x$: either none ($F^n$) or exactly one (choose which
   of the $n$, probability $(1-F)F^{n-1}$ each): $F^n+nF^{n-1}(1-F)=nF^{n-1}-(n-1)F^n$.
3. **Uniform, highest.** CDF $x^n$, density $nx^{n-1}$ (power rule). Mean
   $\int_0^1x\cdot nx^{n-1}dx=n\int_0^1x^ndx=\frac{n}{n+1}$.
4. **Uniform, second-highest.** CDF $nx^{n-1}-(n-1)x^n$; differentiate: density
   $n(n-1)x^{n-2}-n(n-1)x^{n-1}=n(n-1)x^{n-2}(1-x)$. Mean
   $n(n-1)\int_0^1(x^{n-1}-x^n)dx=n(n-1)\Big(\frac1n-\frac1{n+1}\Big)=n(n-1)\frac{1}{n(n+1)}=\frac{n-1}{n+1}$.

**Revenue in each format with uniform values.**

5. Second-price: the winner pays $V_{(2)}$; revenue $\frac{n-1}{n+1}$.
6. First-price: the winner is the highest type and pays $\frac{n-1}{n}V_{(1)}$; by linearity of
   expectation revenue is $\frac{n-1}{n}\cdot\frac{n}{n+1}=\frac{n-1}{n+1}$.
7. All-pay: each bidder pays $\frac{n-1}{n}V^n$; $E[V^n]=\int_0^1x^ndx=\frac1{n+1}$; revenue
   $n\cdot\frac{n-1}{n}\cdot\frac1{n+1}=\frac{n-1}{n+1}$.

**The theorem.**

8. In a given format and equilibrium, let $Q(w)$ be the probability of winning and $P(w)$ the expected
   payment of a bidder who behaves as type $w$ would (others following the equilibrium). A type-$v$
   bidder that behaves as $w$ gets $vQ(w)-P(w)$. Equilibrium means $w=v$ is optimal; call the optimum
   $U(v)=vQ(v)-P(v)$.
9. **Two inequalities.** Type $v$ could imitate $v'$: $U(v)\ge vQ(v')-P(v')=U(v')+(v-v')Q(v')$. Type
   $v'$ could imitate $v$: $U(v')\ge U(v)+(v'-v)Q(v)$, i.e. $U(v)-U(v')\le(v-v')Q(v)$.
10. **Squeeze.** For $v>v'$: $(v-v')Q(v')\le U(v)-U(v')\le(v-v')Q(v)$; divide by $v-v'>0$:
    $Q(v')\le\frac{U(v)-U(v')}{v-v'}\le Q(v)$. As $v'\to v$, with $Q$ continuous, the difference
    quotient tends to $Q(v)$, so $U'(v)=Q(v)$ (the derivative as the limit of the difference quotient,
    [[Listas/theory/math/M01-derivatives#The derivative as a slope|M01]]; this is the envelope theorem,
    [[Listas/theory/math/M09-multivariable-optimization#Envelope theorem|M09]]).
11. **Efficiency** (condition (i)): type $v$ wins iff its value is the highest, so $Q(v)=G(v)$ in every
    such format.
12. Integrate step 10 from 0 to $v$: $U(v)=U(0)+\int_0^vG(x)dx$; condition (ii) sets $U(0)=0$. So
    $U(v)=\int_0^vG(x)dx$ in every format.
13. Payment: $P(v)=vQ(v)-U(v)=vG(v)-\int_0^vG(x)dx$, the same in every format. By step 18 of the
    first-price section this equals $\int_0^vxg(x)dx$, type $v$'s expected payment in the second-price
    auction.
14. Expected revenue is $n\,E[P(V)]$, the same in every format; it equals the second-price revenue
    $E[V_{(2)}]$.

### Generic illustration

Four bidders, values uniform on $[0,100]$.

- $E[V_{(1)}]=100\cdot\frac45=80$, $E[V_{(2)}]=100\cdot\frac35=60$.
- Second-price revenue: 60.
- First-price: bids $\frac34v$; revenue $\frac34\cdot80=60$.
- All-pay: $G(x)=(x/100)^3$, $g(x)=3x^2/100^3$, $\beta^{AP}(v)=\int_0^v3x^3/10^6dx=\frac{3v^4}{4\cdot10^6}$;
  $E[V^4]=\frac{100^4}{5}=2\cdot10^7$; each bidder pays on average $\frac{3}{4\cdot10^6}\cdot2\cdot10^7=15$;
  revenue $4\cdot15=60$.
- Same revenue three ways. The distributions differ: the second-price price is more dispersed than the
  first-price price.

### Recognize it when

- "Compare the seller's expected revenue across formats", "which auction should the seller use".
- "Expected price", "expected payment of a bidder with value $v$", "expected value of the highest /
  second-highest bid".
- A question adds risk aversion, asymmetry or common values and asks whether equivalence survives.

### Common mistakes

- Computing first-price revenue as $E[\beta(V)]$ (an average bid) instead of $E[\beta(V_{(1)})]$ (the
  winning bid).
- Taking $E[V_{(2)}]$ as $\frac12$ for every $n$, or confusing $\frac{n}{n+1}$ and $\frac{n-1}{n+1}$.
- Applying revenue equivalence to discrete values, reserve prices that exclude types, or inefficient
  allocations without checking the conditions.
- Concluding equal revenue means equal bids.

## Common values and the winners curse

### Statement

**Common values.** The object is worth the same, $V$, to every bidder, but $V$ is unknown; bidder $i$
observes a private signal $s_i$ correlated with $V$. Winning is **informative**: in a symmetric
equilibrium with bids increasing in signals, you win exactly when your signal is the highest, so
$$E[V\mid s_i,\ i\text{ wins}]\ \le\ E[V\mid s_i].$$
A bidder who bids as if its value were $E[V\mid s_i]$ pays, on average, more than the object is worth
when it wins: the **winner's curse** (Tadelis §13.2, p. 282). Equilibrium bids condition on the event
of winning. In a second-price auction, the symmetric equilibrium bid is the expected value given that
one's signal **ties** with the highest rival signal (Milgrom–Weber):
$$b(s)=E\Big[V\ \Big|\ s_i=s,\ \max_{j\ne i}s_j=s\Big].$$
The winner's curse grows with the number of bidders and with the noise in the signals.

### Intuition

If you win, every rival saw a lower signal than you. Your signal is then likely to be one of the
optimistic draws, so the object is probably worth less than your signal alone suggests. Rational
bidders shade their estimates for this "news of winning"; naive bidders do not, and lose money on
average exactly in the auctions they win.

### Derivation

**A two-bidder example with $\pm1$ noise.** $V$ is drawn from a wide range of integers, so that
away from the ends a signal says nothing about whether its error is up or down. Each bidder observes
$s_i=V+\varepsilon_i$, with $\varepsilon_i\in\{-1,+1\}$ equally likely, independent across bidders and
of $V$.

1. **Before the auction:** $E[V\mid s_i]=s_i-E[\varepsilon_i]=s_i$ (linearity; the error has mean zero).
2. **The four error pairs** $(\varepsilon_1,\varepsilon_2)$ each have probability $\frac14$
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]):
   $(+,+)$ and $(-,-)$ give equal signals; $(+,-)$ gives $s_1>s_2$; $(-,+)$ gives $s_1<s_2$.
3. **Naive bidding**: each bids its signal, ties broken by a fair coin. Bidder 1 wins in $(+,-)$ (for
   sure) and in each tie with probability $\frac12$.
4. Probability of winning and $(+,-)$: $\frac14$. Probability of winning and a tie:
   $\frac12\cdot\frac14+\frac12\cdot\frac14=\frac14$.
5. **Conditional on winning** ([[Listas/theory/math/M06-probability#Conditional probability|M06]]): the
   probability of winning is $\frac14+\frac14=\frac12$; given a win, $(+,-)$ has probability
   $\frac{1/4}{1/2}=\frac12$ and a tie $\frac12$.
6. In $(+,-)$, $V=s_1-1$. In a tie, $\varepsilon_1=\pm1$ equally likely, so $E[V]=s_1$. Hence
   $E[V\mid s_1,\text{win}]=\frac12(s_1-1)+\frac12s_1=s_1-\frac12<s_1$.
7. In a first-price auction with naive bids $s_1$, the winner pays $s_1$ and expects $V=s_1-\frac12$: an
   expected loss of $\frac12$ every time it wins.

**How the curse grows with $n$.** Let $s_i=V+\varepsilon_i$ with $\varepsilon_i$ i.i.d. uniform on
$[-a,a]$ and bids increasing in signals, so the winner is the bidder with the largest error.

8. The winner's overestimate is $s_{\text{win}}-V=\max_i\varepsilon_i$, whose mean is that of the
   largest of $n$ uniforms on $[-a,a]$.
9. Writing $\varepsilon_i=-a+2aU_i$ with $U_i$ uniform on $[0,1]$, the largest error is $-a+2aU_{(1)}$,
   with mean $-a+2a\frac{n}{n+1}=a\frac{n-1}{n+1}$ (revenue section, step 3).
10. So on average the winning signal overstates the value by $a\frac{n-1}{n+1}$: zero with one bidder,
    rising toward $a$ as $n$ grows. More competitors make winning worse news.

**Why the second-price bid conditions on a tie** (heuristic marginal argument).

11. In a second-price auction raising your bid from $b(s)$ slightly changes the outcome only when the
    highest rival bid lies in between, i.e. when the strongest rival's signal $y$ is (almost) exactly
    $s$. In that event you win and pay about $b(s)$, and the object is worth $E[V\mid s_i=s,\,y=s]$.
12. A bid is optimal when that marginal win is worth exactly the price, which gives
    $b(s)=E[V\mid s_i=s,\ \max_{j\ne i}s_j=s]$. With private values this collapses to $b(s)=s$, the
    truthful bid.

### Generic illustration

Signals with errors uniform on $[-6,6]$ ($a=6$):

| Bidders $n$ | 1 | 2 | 5 | 11 |
|---|---|---|---|---|
| Mean overestimate of the winner, $6\frac{n-1}{n+1}$ | 0 | 2 | 4 | 5 |

A bidder who bids its signal minus a fixed margin of 2 breaks even against one rival but loses on
average against ten.

### Recognize it when

- "The value is the same for all bidders but unknown", "oil field", "mineral rights", "takeover target",
  "each bidder has an estimate".
- Signals correlated with a common value; a question about naive bidding, about whether bidding the
  expected value is an equilibrium, or about the effect of more bidders.

### Common mistakes

- Bidding $E[V\mid s_i]$ (ignoring what winning reveals).
- Applying second-price truthful dominance to common values: with common values the other signals
  matter for your own value.
- Thinking the winner's curse is irrational behaviour in equilibrium: equilibrium bidders anticipate it
  and do not suffer it on average.
- Expecting more bidders to raise bids monotonically under common values: they raise competition but
  also deepen the adjustment for the curse.

## Reserve prices

### Statement

A **reserve price** $r$ is a minimum bid: the object is not sold if no bid reaches $r$. In a
second-price auction with reserve $r$ (IPV, $n$ bidders, CDF $F$ on $[0,\bar v]$, density $f$), bidders
with $v\ge r$ still bid their values (the weak-dominance argument applies with the price
$\max\{r,B\}$), bidders with $v<r$ cannot profitably win, and the seller's expected revenue is
$$R(r)=E\big[V_{(2)}\mathbf 1\{V_{(2)}\ge r\}\big]+r\cdot\Pr\big(V_{(1)}\ge r>V_{(2)}\big)+v_0\,F(r)^n ,$$
where $v_0$ is the seller's own value of keeping the object. The **optimal reserve** (Myerson; Riley–
Samuelson) solves
$$r^*-\frac{1-F(r^*)}{f(r^*)}=v_0 ,$$
**independently of $n$**. With values uniform on $[0,1]$ and $v_0=0$: $r^*=\frac12$. The optimal
reserve is above the seller's value, so it sometimes leaves the object unsold although a bidder values
it more: the seller trades efficiency for revenue, as a monopolist does.

### Intuition

A reserve matters only when exactly one bidder is above it (then that bidder pays $r$ instead of the
second value) or when none is (then the object is kept). Raising $r$ a little gains $dr$ in the first
case and loses the sale to a bidder exactly at $r$ in the second. With one bidder this is the
monopoly pricing problem, and the trade-off is the same with any number of bidders because it only
bites in the event where at most one bidder is above $r$.

### Derivation

1. **Revenue by cases** ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]).
   If $V_{(2)}\ge r$, the price is $V_{(2)}$. If $V_{(1)}\ge r>V_{(2)}$, the only bidder above the
   reserve wins and pays $r$. If $V_{(1)}<r$, the object stays with the seller (worth $v_0$, which
   happens with probability $F(r)^n$). Summing gives $R(r)$.
2. **Exactly one above $r$.** Choose which bidder (n ways), it is above $r$ (probability $1-F$), the
   other $n-1$ below ($F^{n-1}$): $\Pr=n(1-F(r))F(r)^{n-1}$
   ([[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10]]).
3. **First term.** $E[V_{(2)}\mathbf 1\{V_{(2)}\ge r\}]=\int_r^{\bar v}x\,f_{(2)}(x)dx$ with
   $f_{(2)}=n(n-1)F^{n-2}(1-F)f$ (revenue section, steps 2 and 4). Its derivative in $r$ is
   $-r\,f_{(2)}(r)$ (lower limit of integration,
   [[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]).
4. **Second term.** Differentiate $r\cdot n(1-F)F^{n-1}$ by the product rule:
   $n(1-F)F^{n-1}+r\,n\big[-fF^{n-1}+(1-F)(n-1)F^{n-2}f\big]$.
5. **Third term.** $\frac{d}{dr}v_0F^n=v_0\,nF^{n-1}f$.
6. **Add.** The terms $\pm r\,n(n-1)F^{n-2}(1-F)f$ from steps 3 and 4 cancel, leaving
   $R'(r)=nF(r)^{n-1}\big[1-F(r)-(r-v_0)f(r)\big]$.
7. **FOC.** For $r$ with $F(r)>0$, $R'(r)=0\iff1-F(r)=(r-v_0)f(r)\iff r-\frac{1-F(r)}{f(r)}=v_0$; $n$ has
   dropped out.
8. **Uniform on $[0,1]$, $v_0=0$:** $1-r-r=0\Rightarrow r^*=\frac12$. The bracket $1-2r$ is positive below
   and negative above, so this is the maximum.
9. **Bidding with a reserve.** For $v\ge r$, bidding $v$ is weakly dominant: the price is now
   $\max\{r,B\}$, and the case analysis of the second-price section goes through with $B$ replaced by
   $\max\{r,B\}$. A bidder with $v<r$ can win only by paying at least $r>v$.

### Generic illustration

Two bidders, values uniform on $[0,100]$, $v_0=0$.

- No reserve: revenue $E[V_{(2)}]=100\cdot\frac13=33.33$.
- Reserve $r=50$ (the optimum, $\frac12$ of the range): with values rescaled to $[0,1]$,
  $\int_{1/2}^1x\cdot2(1-x)dx=2\big[\frac{x^2}2-\frac{x^3}3\big]_{1/2}^1=2\big(\frac16-\frac1{12}\big)=\frac16$, and
  $r\Pr(\text{exactly one above})=\frac12\cdot2\cdot\frac12\cdot\frac12=\frac14$. Revenue
  $100\big(\frac16+\frac14\big)=41.67$.
- Cost: with probability $\frac14$ neither value reaches 50 and the object, worth something to both
  bidders, is not sold.

### Recognize it when

- "Minimum bid", "reserve price", "opening price", "the seller may keep the object".
- A question on whether bidding one's value is still dominant with a reserve, on expected revenue with
  and without it, or on the optimal reserve.

### Common mistakes

- Thinking the optimal reserve rises with the number of bidders: in the symmetric IPV model it does not
  depend on $n$.
- Setting the reserve at the seller's value $v_0$: the optimum is strictly above it.
- Forgetting the event "exactly one bidder above $r$", where the reserve sets the price.
- Applying revenue equivalence across formats with and without a reserve: a reserve excludes types and
  changes the allocation.

## Double auctions and bilateral trade

### Statement

(Chatterjee–Samuelson; Gibbons §3.2.C A Double Auction, p. 158.) A seller with private value $v_s$ and
a buyer with private value $v_b$, independent and uniform on $[0,1]$, simultaneously name an asking
price $p_s$ and an offer $p_b$. If $p_b\ge p_s$ they trade at $p=\frac{p_b+p_s}{2}$; otherwise no trade.
Payoffs: buyer $v_b-p$, seller $p-v_s$ if trade, 0 otherwise.

- **One-price equilibria:** for any $x\in[0,1]$, "buyer offers $x$ iff $v_b\ge x$ (else 0), seller asks
  $x$ iff $v_s\le x$ (else 1)" is a BNE; trade occurs iff $v_s\le x\le v_b$.
- **Linear equilibrium** (found by matching coefficients):
  $$p_b(v_b)=\frac23v_b+\frac1{12},\qquad p_s(v_s)=\frac23v_s+\frac14,$$
  and trade occurs iff $v_b\ge v_s+\frac14$ (Gibbons (3.2.7)–(3.2.8), p. 161).
- **Inefficiency is unavoidable** (Myerson–Satterthwaite): with two-sided private information and
  overlapping value ranges, no voluntary trading mechanism that balances the budget trades in every case
  where $v_b>v_s$.

### Intuition

Each side shades its price to move the split in its favour: the buyer understates, the seller
overstates. Shading costs trades with small gains, because when the values are close the shaded prices
cross. Private information on both sides turns the bargaining problem into the same trade-off between
the share of the gain and the probability of getting any gain at all that drives bid shading.

### Derivation

**Matching coefficients.** Guess $p_s(v_s)=\alpha_s+c_sv_s$ and $p_b(v_b)=\alpha_b+c_bv_b$ with
$c_s,c_b>0$.

1. **Buyer's problem.** Given the seller's linear rule, the ask $p_s$ is uniform on
   $[\alpha_s,\alpha_s+c_s]$ (a linear transformation of a uniform,
   [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07]]), density $\frac1{c_s}$.
   The buyer's expected payoff from offer $p_b$ in that range is
   $\int_{\alpha_s}^{p_b}\Big(v_b-\frac{p_b+x}{2}\Big)\frac{dx}{c_s}$: trade happens when the ask $x$ is
   below $p_b$, at price $\frac{p_b+x}2$.
2. Differentiate in $p_b$ ([[Listas/theory/math/M07-continuous-distributions#Differentiating an integral|M07]]):
   the upper limit contributes the integrand at $x=p_b$, $\big(v_b-p_b\big)\frac1{c_s}$; the integrand's own
   dependence on $p_b$ contributes $\int_{\alpha_s}^{p_b}\big(-\frac12\big)\frac{dx}{c_s}=-\frac{p_b-\alpha_s}{2c_s}$.
3. FOC: $v_b-p_b-\frac{p_b-\alpha_s}{2}=0\Rightarrow\frac32p_b=v_b+\frac{\alpha_s}2\Rightarrow p_b=\frac23v_b+\frac13\alpha_s$.
4. **Seller's problem.** The offer $p_b$ is uniform on $[\alpha_b,\alpha_b+c_b]$. Expected payoff from
   ask $p_s$: $\int_{p_s}^{\alpha_b+c_b}\Big(\frac{p_s+y}{2}-v_s\Big)\frac{dy}{c_b}$.
5. Differentiate: the lower limit contributes $-\big(p_s-v_s\big)\frac1{c_b}$; the integrand contributes
   $\int_{p_s}^{\alpha_b+c_b}\frac12\frac{dy}{c_b}=\frac{\alpha_b+c_b-p_s}{2c_b}$.
6. FOC: $-(p_s-v_s)+\frac{\alpha_b+c_b-p_s}{2}=0\Rightarrow\frac32p_s=v_s+\frac{\alpha_b+c_b}{2}\Rightarrow p_s=\frac23v_s+\frac13(\alpha_b+c_b)$.
7. **Match coefficients** ([[Listas/theory/math/M08-algebra-tools#Matching coefficients|M08]]): the
   best responses must reproduce the guesses for every value, so slopes and intercepts must agree:
   $c_b=\frac23$, $\alpha_b=\frac13\alpha_s$, $c_s=\frac23$, $\alpha_s=\frac13(\alpha_b+c_b)$.
8. **Solve.** Substitute $\alpha_b=\frac{\alpha_s}3$ and $c_b=\frac23$ into the last equation:
   $\alpha_s=\frac{\alpha_s}9+\frac29\Rightarrow\frac89\alpha_s=\frac29\Rightarrow\alpha_s=\frac14$, and
   $\alpha_b=\frac1{12}$ ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).
9. **When they trade.** $\frac23v_b+\frac1{12}\ge\frac23v_s+\frac14\iff\frac23(v_b-v_s)\ge\frac16\iff v_b-v_s\ge\frac14$.
10. **One-price equilibria.** Given the seller's rule (ask $x$ or 1), the buyer can trade only at $x$;
    offering $x$ is a best response iff $v_b\ge x$. Symmetrically for the seller. Trade iff
    $v_s\le x\le v_b$.
11. The derivation treats prices inside the other side's range; offers outside it (which never trade or
    always trade at a worse price) are checked to be worse in the same way.

### Generic illustration

Probabilities of trade with values uniform on $[0,1]$ (all pairs with $v_b>v_s$ would trade under full
efficiency):

- Efficient benchmark: $\Pr(v_b>v_s)=\frac12$.
- Linear equilibrium: $\Pr(v_b-v_s\ge\frac14)$ is the area of the triangle above the line
  $v_b=v_s+\frac14$ in the unit square, $\frac12\big(\frac34\big)^2=\frac{9}{32}=0.281$.
- One-price equilibrium at $x=0.4$: $\Pr(v_s\le0.4)\Pr(v_b\ge0.4)=0.4\cdot0.6=0.24$; at $x=\frac12$,
  $0.25$.
- Every equilibrium misses some profitable trades; the linear one trades most often of these.

### Recognize it when

- Both sides of a trade have private values (buyer's value and seller's cost, firm's productivity and
  worker's outside option).
- "Each names a price; trade at the average if the bid exceeds the ask."
- A question asks whether private information on both sides prevents efficient trade.

### Common mistakes

- Treating the other side's **price** as uniform on $[0,1]$: it is uniform on the image of the linear
  rule.
- Forgetting the term from the price's own dependence on one's offer (the $\frac12$ in steps 2 and 5).
- Matching only slopes or only intercepts.
- Reading the multiplicity of equilibria as a defect of the analysis: the one-price equilibria are
  genuine.

## The bid function as a differential equation

### Statement

In a symmetric IPV first-price auction with $n$ bidders, CDF $F$ and density $f$ on $[\underline v,\bar v]$,
the FOC of the first-price section (step 13) is the **linear first-order differential equation**
$$\beta'(v)+(n-1)\frac{f(v)}{F(v)}\,\beta(v)=(n-1)\frac{f(v)}{F(v)}\,v .$$
Its solution with the boundary condition $\beta(\underline v)=\underline v$ (the lowest type bids its value;
with $\underline v=0$, $\beta(0)=0$) is
$$\beta(v)=v-\frac{\int_{\underline v}^vF(x)^{n-1}dx}{F(v)^{n-1}} .$$
Three uses: **solve** for the bid function (integrating factor $F(v)^{n-1}$); **verify** a candidate
("show that $\beta$ is an equilibrium") by substituting it into the equation and the boundary condition;
and handle **other formats** (all-pay: $\beta'(v)=v\,g(v)$) the same way.

### Intuition

The FOC links a type's bid to the slope of the bid function: bidding a little more wins against the
types just below, at a rate that depends on how steep the rivals' bid function is there. That makes
the equilibrium a differential equation, and like any such equation it needs one boundary condition:
the lowest type, who never wins against a rival using the same increasing function, has no reason to
bid anything but its value.

### Derivation

1. **The equation.** From step 13 of the first-price section, with $G=F^{n-1}$ and $g=(n-1)F^{n-2}f$:
   $\beta'(v)G(v)=\big(v-\beta(v)\big)g(v)$. Divide by $G(v)>0$ and use $\frac gG=(n-1)\frac fF$:
   $\beta'(v)=(n-1)\frac{f}{F}\big(v-\beta(v)\big)$, which rearranges to the linear form.
2. **Homogeneous part (separable).** The equation $\beta_h'=-(n-1)\frac fF\beta_h$ separates:
   $\frac{d\beta_h}{\beta_h}=-(n-1)\frac{f}{F}dv$. Integrate both sides: $\ln|\beta_h|=-(n-1)\ln F+C$, so
   $\beta_h=\frac{K}{F(v)^{n-1}}$ ([[Listas/theory/math/M09-multivariable-optimization#Separable differential equations|M09 · separable differential equations]],
   [[Listas/theory/math/M08-algebra-tools#Exponentials and logarithms|M08 · logarithms]]; the
   antiderivative of $\frac fF$ is $\ln F$ by the chain rule).
3. **Integrating factor.** Multiply the linear equation by $F^{n-1}$: the left side becomes
   $\beta'F^{n-1}+\beta(n-1)F^{n-2}f=\frac{d}{dv}\big[\beta F^{n-1}\big]$ (product rule), the right side
   $v(n-1)F^{n-2}f=v\,g(v)$.
4. **Integrate** from $\underline v$ to $v$: $\beta(v)F(v)^{n-1}-\beta(\underline v)F(\underline v)^{n-1}=\int_{\underline v}^vx\,g(x)dx$. Since
   $F(\underline v)=0$ the second term vanishes for any finite $\beta(\underline v)$.
5. **Boundary condition.** The general solution is the particular one plus $\frac{K}{F^{n-1}}$ (step 2),
   which explodes as $v\to\underline v$; a bid function bounded near $\underline v$ needs $K=0$. Integration by
   parts (first-price section, step 18) then gives the stated formula, and letting $v\to\underline v$ the
   subtracted term goes to 0 (its numerator vanishes faster than its denominator), so
   $\beta(\underline v)=\underline v$.
6. **Verifying a candidate.** To show a given $\tilde\beta$ is the symmetric equilibrium: (i) check it
   is strictly increasing; (ii) substitute into the equation of step 1 and check the identity for all
   $v$; (iii) check the boundary condition. Steps (ii)–(iii) pin it down because the solution of a linear
   equation with a boundary condition is unique (two solutions would differ by $\frac{K}{F^{n-1}}$ with
   $K=0$).
7. **Other formats.** All-pay: the FOC of the all-pay section gives $\beta'(v)=v\,g(v)$, integrated
   directly with $\beta(\underline v)=0$. The same route applies to any format once the win probability is
   written as $G(\beta^{-1}(b))$.

### Generic illustration

Values with $F(v)=v^k$ on $[0,1]$ (the density $kv^{k-1}$ puts more weight on high values when $k>1$).

- $F^{n-1}=v^{k(n-1)}$; write $m=k(n-1)$. Then $\int_0^vx^mdx=\frac{v^{m+1}}{m+1}$ and
  $\beta(v)=v-\frac{v^{m+1}/(m+1)}{v^m}=\frac{m}{m+1}v$.
- With $k=2$, $n=3$: $m=4$ and $\beta(v)=\frac45v$.
- Verify through the equation: $\beta'=\frac45$; the right side is
  $(n-1)\frac fF(v-\beta)=2\cdot\frac{2v}{v^2}\cdot\frac v5=\frac45$. ✓ And $\beta(0)=0$. ✓
- With $k=1$ (uniform) $m=n-1$ and the familiar $\frac{n-1}{n}v$ returns.

### Recognize it when

- "Derive the equilibrium bid function", "show that $\beta(v)=\dots$ is a symmetric equilibrium",
  "values distributed with CDF $F(v)=\dots$".
- Values on an interval not starting at zero (the boundary condition moves to the lowest value).
- An unfamiliar payment rule whose FOC involves $\beta'$.

### Common mistakes

- Dropping the boundary condition and keeping an arbitrary constant.
- Setting $\beta(\underline v)=0$ when the lowest value is $\underline v>0$.
- Writing the FOC with the bidder's own value distribution instead of the distribution of the
  **highest rival** value, $G=F^{n-1}$.
- Verifying only the equation and not that the candidate is increasing (the derivation assumed it).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Auction formats and private values

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 10|Question 10]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Second-price auction and weak dominance

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.1 Bids, prices and signals|C8.1 Bids, prices and signals]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.2 The valuation cards, with money|C8.2 The valuation cards, with money]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]] · [[Listas/theory/maps/pratica-lecture-01#24. Tadelis 4.4|24. Tadelis 4.4]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#5. Tadelis 13.1|5. Tadelis 13.1]] · [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#8. Tadelis 13.2|8. Tadelis 13.2]] · [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 10|Question 10]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]

### First-price auction and bid shading

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.1 Bids, prices and signals|C8.1 Bids, prices and signals]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.2 The valuation cards, with money|C8.2 The valuation cards, with money]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#19. MWG 8.D.3|19. MWG 8.D.3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#6. Muñoz-Garcia Ch. 8 Ex. 4|6. Muñoz-Garcia Ch. 8 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#16. Tadelis 13.9|16. Tadelis 13.9]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 10|Question 10]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### All-pay and other formats

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]

### Revenue equivalence and expected revenue

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.1 Bids, prices and signals|C8.1 Bids, prices and signals]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.2 The valuation cards, with money|C8.2 The valuation cards, with money]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.4 Results used outside their conditions|C8.4 Results used outside their conditions]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 2|Question 2]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#15. Gibbons 3.6|15. Gibbons 3.6]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]

### Common values and the winners curse

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.3 Winners who lose money|C8.3 Winners who lose money]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#24. Tadelis 4.4|24. Tadelis 4.4]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#24. Tadelis 13.10|24. Tadelis 13.10]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 12|Question 12]]

### Reserve prices

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.4 Results used outside their conditions|C8.4 Results used outside their conditions]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#17. Tadelis 13.3|17. Tadelis 13.3]]

### Double auctions and bilateral trade

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]]

### The bid function as a differential equation

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 3|Question 3]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 11|Question 11]]
<!-- used-in:end -->
