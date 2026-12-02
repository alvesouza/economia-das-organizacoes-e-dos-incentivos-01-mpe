---
tags: [notes, lecture-09, mechanism-design, dominant-strategies, vcg, groves, clarke, beyond-slides]
date: 2026-12-02
status: taught
source: "Tadelis (2013) §14.3 pp. 295–299 (Def. 14.6, Prop. 14.2, Def. 14.7, Prop. 14.3, the pivotal mechanism p. 298, Example 14.3 pp. 298–299). NOT in the slides: book material beyond the lecture. MWG §23.C pp. 869–883 (Prop. 23.C.4 Groves, Clarke pivot, Prop. 23.C.6 budget balance) as G"
---

# 14.3 · Dominant strategies and Vickrey–Clarke–Groves mechanisms

> **Book material beyond the slides.** The lecture stopped at the revelation principle and moved to
> screening; Tadelis §14.3 is in the assigned chapter (pp. 288–302) but was not presented. Read it as
> the bridge between the auction lecture and this one: **the second-price auction is a VCG mechanism.**

> **Claim.** With quasilinear payoffs, an alternative is Pareto optimal iff it maximises the sum of
> values (Prop. 14.2). A **VCG mechanism** picks that alternative from the reports and pays each player
> the others' reported values of it, plus anything that does not depend on her own report (Def. 14.7).
> Then each player's payoff **is** total surplus, so telling the truth is a **dominant** strategy
> (Prop. 14.3). Clarke's pivotal choice charges each player the externality she imposes; for one object
> it is exactly the second-price auction. The price: the transfers generally do **not** balance.
>
> Prev: [[L09-05-revelation-principle]] · Next: [[L09-07-screening-benchmark]] · Map: [[L09-00-map]]

**Notation.** $x^*(\hat\theta)$ the first-best decision at reports $\hat\theta$; $h_i(\hat\theta_{-i})$ an arbitrary
function of the others' reports; $x_{-i}^*(\hat\theta_{-i})$ the first-best decision for society without $i$;
$m_i$ transfer to $i$ (negative = a tax); other symbols as in [[L09-02-setup]].

---

## 1 · C — dominant-strategy implementation (Def. 14.6, p. 295)

> **Definition 14.6.** $s^*(\cdot)$ is a dominant strategy equilibrium of $\Gamma$ if for every $i\in N$ and every
> $\theta_i\in\Theta_i$
> $$v_i\bigl(g(s_i^*(\theta_i),a_{-i}),\theta_i\bigr)\ \ge\ v_i\bigl(g(a_i,a_{-i}),\theta_i\bigr)\quad\text{for all }a_i\in A_i\text{ and all }a_{-i}\in A_{-i}. \tag{1}$$

Compared with BNE (note 03, (2)) there is **no expectation** and the inequality must hold against **every**
profile of the others' actions: a player need not forecast the others' play, nor know the prior
(p. 295). By the revelation principle, it is enough to check truth-telling in the direct mechanism:

$$v_i\bigl(f(\theta_i,\theta_{-i}),\theta_i\bigr)\ \ge\ v_i\bigl(f(\hat\theta_i,\theta_{-i}),\theta_i\bigr)\quad\forall\hat\theta_i\in\Theta_i,\ \forall\theta_{-i}\in\Theta_{-i}. \tag{2}$$

---

## 2 · C — efficiency with quasilinear payoffs (Prop. 14.2, p. 296)

**Why money makes efficiency a sum (p. 295).** Suppose $i$ prefers $x'$ to $x$ by more than $j$ prefers $x$ to
$x'$:

$$u_i(x',\theta_i)-u_i(x,\theta_i)\ >\ u_j(x,\theta_j)-u_j(x',\theta_j).$$

Pick $k$ strictly between the two sides, switch from $x$ to $x'$ and transfer $k$ from $i$ to $j$. Player
$i$'s change is $[u_i(x')-u_i(x)]-k>0$; player $j$'s is $k-[u_j(x)-u_j(x')]>0$. Both gain.

> **Proposition 14.2.** In the quasilinear environment, given $\theta\in\Theta$, an alternative $x\in X$ is
> Pareto optimal if and only if it solves $\max_{x\in X}\sum_{i=1}^n u_i(x,\theta_i)$.

Transfers are a "wash" for efficiency (one player's gain is another's loss); only the choice of $x$
matters. The **first-best decision rule** is

$$x^*(\theta)\in\arg\max_{x\in X}\sum_{i=1}^nu_i(x,\theta_i). \tag{3}$$

**Why truth fails with no transfers (pp. 296–297).** If $m_i\equiv0$, player $i$ reports to get the $x$ that
maximises **her** $u_i$, not the sum: she ignores the **externality** her report imposes on the
others, $\sum_{j\ne i}[u_j(x^*(\theta),\theta_j)-u_j(x',\theta_j)]$.

---

## 3 · C — the VCG mechanism (Def. 14.7 and Prop. 14.3, p. 297)

> **Definition 14.7.** Given announcements $\hat\theta$, the choice rule $f(\hat\theta)=(x(\hat\theta),m_1(\hat\theta),\dots,m_n(\hat\theta))$ is a
> Vickrey–Clarke–Groves (VCG) mechanism if $x(\cdot)$ is the first-best decision rule and for all $i\in N$
> $$m_i(\hat\theta)=\sum_{j\ne i}u_j\bigl(x(\hat\theta_i,\hat\theta_{-i}),\hat\theta_j\bigr)+h_i(\hat\theta_{-i}), \tag{4}$$
> where $h_i(\hat\theta_{-i})$ is an arbitrary function of $\hat\theta_{-i}$.

> **Proposition 14.3.** Any VCG mechanism is truthfully implementable in dominant strategies.

**Proof, step by step (p. 297).** Player $i$ with true type $\theta_i$, facing any reports $\hat\theta_{-i}$, chooses
$\hat\theta_i$ to maximise $u_i(x(\hat\theta),\theta_i)+m_i(\hat\theta)$. Substituting (4):

$$\max_{\hat\theta_i\in\Theta_i}\ u_i\bigl(x(\hat\theta_i,\hat\theta_{-i}),\theta_i\bigr)+\sum_{j\ne i}u_j\bigl(x(\hat\theta_i,\hat\theta_{-i}),\hat\theta_j\bigr)+h_i(\hat\theta_{-i}). \tag{5}$$

1. $h_i(\hat\theta_{-i})$ does not depend on $\hat\theta_i$: drop it.
2. $\hat\theta_i$ enters only through the decision $x(\hat\theta_i,\hat\theta_{-i})$. So ask which decision $i$ wants:
$$\max_{x\in X}\ u_i(x,\theta_i)+\sum_{j\ne i}u_j(x,\hat\theta_j). \tag{6}$$
3. (6) is total surplus evaluated at **her true type** and the others' **reported** types; its maximiser
   is $x^*(\theta_i,\hat\theta_{-i})$ by (3).
4. Announcing $\hat\theta_i=\theta_i$ makes the mechanism choose exactly $x(\theta_i,\hat\theta_{-i})=x^*(\theta_i,\hat\theta_{-i})$. So truth
   attains the maximum of (5), **whatever** $\hat\theta_{-i}$ is — whether or not the others are truthful. ∎

> **The trick.** The transfer makes $i$ the residual claimant of the others' (reported) welfare, so
> her private objective becomes the designer's. The others' reports need not be true; they are
> merely **treated as** true (p. 297).

---

## 4 · C — Clarke's pivotal mechanism (p. 298)

Choose $h_i$ to be minus the others' best total without $i$:

$$h_i(\hat\theta_{-i})=-\sum_{j\ne i}u_j\bigl(x_{-i}^*(\hat\theta_{-i}),\hat\theta_j\bigr),\qquad x_{-i}^*(\hat\theta_{-i})\in\arg\max_{x\in X}\sum_{j\ne i}u_j(x,\hat\theta_j). \tag{7}$$

Substituting (7) into (4):

$$m_i(\hat\theta)=\sum_{j\ne i}u_j\bigl(x(\hat\theta),\hat\theta_j\bigr)-\sum_{j\ne i}u_j\bigl(x_{-i}^*(\hat\theta_{-i}),\hat\theta_j\bigr). \tag{8}$$

Two cases (p. 298):

- **Case 1**, $x(\hat\theta)=x_{-i}^*(\hat\theta_{-i})$: $i$'s presence changes nothing; the two sums in (8) are equal,
  $m_i=0$.
- **Case 2**, $x(\hat\theta)\ne x_{-i}^*(\hat\theta_{-i})$: $i$ is **pivotal**; (8) is negative — she pays the loss her
  presence imposes on the others.

---

## 5 · Worked examples

### 5.1 · Example 14.3 — one indivisible object (pp. 298–299)

$u_i(x,\theta_i)=\theta_ix_i$, $\sum_ix_i=1$. The first best gives the object to $i^*\in\arg\max_i\theta_i$. In (8):

- for $i\ne i^*$: removing $i$ does not change who wins, so $m_i=0$;
- for $i^*$: with her, the others get $\sum_{j\ne i^*}u_j(x(\hat\theta),\hat\theta_j)=0$; without her the object goes to the
  second-highest, worth $\max_{j\ne i^*}\hat\theta_j$. So
$$m_{i^*}=0-\max_{j\ne i^*}\hat\theta_j=-\max_{j\ne i^*}\hat\theta_j.$$

That is the **second-price sealed-bid auction** — Vickrey (1961), "the Vickrey auction" (p. 299).

**Numbers (illustrative).** Values $(0.7,0.4,0.2)$: bidder 1 wins and pays $0.4$; $m=(-0.4,0,0)$.

![Left panel: one bidder's payoff against her bid b when her value is 0.7 and the highest rival bid is 0.4. The second-price (Clarke pivot) payoff is 0 below 0.4 and a flat 0.3 above it, so the truthful bid 0.7 is among the maximisers. The first-price payoff is 0 below 0.4 and then falls linearly as 0.7 minus b, so bidding the value 0.7 gives 0 and the best bid is just above 0.4. Right panel: in a public project with net values 6, minus 3, minus 2, player 1's payoff against her report is 0 for reports below 5 and a flat 1 from 5 on; the truthful report 6 attains the maximum.](figures/L09-vcg-pivot.png)
*Figure — the pivot mechanism makes the payoff flat beyond the pivotal point, so truth is always a best reply; paying one's own bid does not. Source: Tadelis Example 14.3, pp. 298–299; right panel illustrative values.*

In the left panel, the second-price payoff does not depend on the bid once the bidder wins. The bid
decides only **whether** she wins, and it should be "yes" exactly when her value beats the rival's
bid, which bidding her value achieves. Under first price the bid also sets the price, so she shades.

### 5.2 · A public project with the Clarke tax (illustrative values)

Build ($x=1$) or not ($x=0$); $u_i(1,\theta_i)=\theta_i$ is $i$'s net value (after her cost share), $u_i(0)=0$.
Build iff $\sum_i\hat\theta_i\ge0$. True values $\theta=(6,-3,-2)$, all truthful:

| | Sum with $i$ | Decision | Others' sum without $i$ | $x_{-i}^*$ | $m_i$ by (8) |
|---|---|---|---|---|---|
| $i=1$ | $6-3-2=1\ge0$ | build | $-3-2=-5<0$ | not build | $(-5)-0=-5$ |
| $i=2$ | $1$ | build | $6-2=4\ge0$ | build | $4-4=0$ |
| $i=3$ | $1$ | build | $6-3=3\ge0$ | build | $3-3=0$ |

Player 1 is pivotal and pays $5$ — exactly the harm $(-3)+(-2)$ her vote imposes. Payoffs:
$6-5=1$, $-3$, $-2$. Her payoff against her report (right panel) is $0$ for $\hat\theta_1<5$ (project not built)
and $1$ for $\hat\theta_1\ge5$, so the truth $6$ is a best reply; so is any report $\ge5$ — dominance is **weak**.

**Budget.** $\sum_im_i=-5\le0$: feasible (note 02, (3)) but **not balanced** — the 5 is collected and
cannot be handed back to the players without destroying their incentives.

> **Interactive companion.** [The Pivotal Tax](companions/companion-pivot-mechanism.html) — move the
> three true values and player 1's report; watch the decision, who is pivotal, each Clarke tax, the
> budget surplus, and player 1's payoff curve, whose flat top always contains the truth.

---

## 6 · G — the budget problem (MWG §23.C)

MWG Prop. 23.C.4 (pp. 876–877) is the Groves result; Prop. 23.C.5 (Green–Laffont, pp. 878–879) says that when
values are rich enough, **only** Groves mechanisms implement the efficient decision in dominant
strategies, and Prop. 23.C.6 (pp. 880–881) that then **no** such mechanism is budget balanced in general.
Bayesian implementation (§23.D from p. 883, the expected-externality mechanism) restores balance by
giving up dominance. **Not examinable**; named so that "VCG solves everything" is not the take-away.

---

## Links

- Prev: [[L09-05-revelation-principle]] · Next: [[L09-07-screening-benchmark]].
- The second-price auction's dominance argument and revenue: [[../L07/L07-00-map|L07]] §07–09.
- Code: `vcg_clarke` and `dominant_truth`, [[L09-13-python]] §7.
- Exercises (number and page only): MWG 23.B.3 (p. 918, truthful bidding in the second-price
  auction with three bidders); Tadelis 14.1 (p. 299, dominance of truth-telling in a two-type direct
  mechanism).
