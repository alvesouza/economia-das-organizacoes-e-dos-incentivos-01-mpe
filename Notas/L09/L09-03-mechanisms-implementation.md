---
tags: [notes, lecture-09, mechanism-design, mechanism, implementation, bayesian-nash]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 13–17; Tadelis (2013) §14.1.3 'The Mechanism Game' pp. 290–292 (Defs. 14.1–14.3, Fig. 14.1, Remark on partial implementation p. 292); MWG §23.B pp. 866–868 (Defs. 23.B.3–23.B.6) as G"
---

# 14.1.3 · Mechanisms as Bayesian games, and what "implement" means

> **Claim.** A **mechanism** $\Gamma=\langle A_1,\dots,A_n,g(\cdot)\rangle$ is a set of rules: action sets
> and an outcome function. Given the prior and the types, it is **just a Bayesian game**. It
> **implements** a choice rule $f$ if some Bayesian Nash equilibrium $s^*$ of that game produces
> $g(s^*(\theta))=f(\theta)$ in **every** state. The definition asks for *some* equilibrium to deliver
> $f$ — partial implementation — and ignores bad equilibria.
>
> Prev: [[L09-02-setup]] · Next: [[L09-04-direct-mechanisms-ic-ir]] · Map: [[L09-00-map]]

**Notation.** $A_i$ player $i$'s action set (bids, reports, messages); $a=(a_1,\dots,a_n)$ an action
profile; $g:A_1\times\dots\times A_n\to Y$ the outcome function; $s_i:\Theta_i\to A_i$ a pure strategy;
$s^*$ an equilibrium profile; $E_{\theta_{-i}}[\,\cdot\mid\theta_i]$ expectation over the others' types
given $\theta_i$; other symbols as in [[L09-02-setup]].

---

## 1 · U — why the designer needs a game (slides frames 13–14; Tadelis pp. 290–291)

The designer wants $f:\Theta\to Y$ but does not see $\theta$. She must get the players to reveal it.
Asking may not work: a buyer who values a product highly may pretend to value it little to pay less
(frame 13). Tadelis poses **two questions** (p. 291; frame 14):

1. What information would the players share **if the designer then implemented $f$**?
2. Could she implement $f$ with **some clever set of rules** that ends up revealing the information?

The second question is the reason for the general definition below; the revelation principle
(note 05) will show its answer is the same as the first's.

---

## 2 · C — the mechanism (Def. 14.1, p. 291; slides frames 15–16)

> **Definition 14.1.** A mechanism $\Gamma=\langle A_1,A_2,\dots,A_n,g(\cdot)\rangle$ is a collection of
> $n$ action sets $A_1,\dots,A_n$ and an outcome function $g:A_1\times A_2\times\dots\times A_n\to Y$. A pure
> strategy for player $i$ is a function from types to actions, $s_i:\Theta_i\to A_i$. Payoffs are
> $v_i(g(s),\theta_i)$.

Read it as the designer's two choices — **what players may do** ($A_i$) and **what happens as a
result** ($g$) — followed by play. Each player sees only $\theta_i$; with the common prior $\varphi$ and
payoffs $v_i(g(s),\theta_i)$, this is a Bayesian game (frame 15).

**Worked — the second-price auction as a mechanism (frame 15).** $n$ bidders,
$A_i=[0,\infty)$ (bids). For a bid profile $b$ with highest bid by $i^*$:

$$g(b)=\Bigl(x_{i^*}=1,\ x_j=0\ (j\ne i^*);\quad m_{i^*}=-\max_{j\ne i^*}b_j,\ m_j=0\ (j\ne i^*)\Bigr). \tag{1}$$

Budget feasibility (note 02, (3)): $\sum_i m_i=-\max_{j\ne i^*}b_j\le0$ ✓ — the seller keeps the payment.

**Worked — a price menu as a mechanism.** One buyer, $A=\{\text{item }L,\ \text{item }H,\ \text{nothing}\}$,
and $g(\text{item }k)=(q_k,-p_k)$, $g(\text{nothing})=(0,0)$. The buyer's strategy maps her type to an
item.

---

## 3 · C — equilibrium of the mechanism (Def. 14.2, p. 291)

> **Definition 14.2.** $s^*(\cdot)=(s_1^*(\cdot),\dots,s_n^*(\cdot))$ is a Bayesian Nash equilibrium of
> $\Gamma$ if for every $i\in N$ and every $\theta_i\in\Theta_i$
> $$E_{\theta_{-i}}\bigl[v_i\bigl(g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i\bigl(g(a_i,s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]\quad\text{for all }a_i\in A_i. \tag{2}$$

This is L07's BNE, written with the outcome function in the middle: each type of each player
best-responds to the others' strategies **in expectation over their types**.

---

## 4 · C — implementation (Def. 14.3, p. 291; slides frame 17)

> **Definition 14.3.** A mechanism $\Gamma$ **implements** the choice rule $f(\cdot)$ if there is a
> Bayesian Nash equilibrium $(s_1^*(\theta_1),\dots,s_n^*(\theta_n))$ of $\Gamma$ such that
> $$g\bigl(s_1^*(\theta_1),\dots,s_n^*(\theta_n)\bigr)=f(\theta)\quad\text{for all }\theta\in\Theta. \tag{3}$$

![Two-panel diagram. Left: Tadelis's Fig. 14.1 as a triangle — a box "types theta" at bottom left, "actions (a1,...,an)" at bottom middle, "outcomes Y" at top right; the purple arrow f(theta) goes straight from types to outcomes (what the designer wants), the blue arrow s*(theta) from types to actions, the green arrow g(a) from actions to outcomes. Right: the revelation-principle rewiring, discussed in note 05.](figures/L09-revelation-principle.png)
*Figure — left panel: implementation is a commuting triangle; going types → actions → outcomes along $s^*$ then $g$ lands where $f$ goes directly. Source: Tadelis Fig. 14.1, p. 292; slides frame 17.*

The designer would like to travel along the top arrow, $f$, but cannot: she does not see $\theta$. The
mechanism sends her the long way round. Players choose actions according to their equilibrium
strategies, and the outcome function turns those actions into the outcome $f$ prescribes. The
"for all $\theta$" in (3) is essential: the triangle must commute in **every** state, not on average.

**Worked — implementing the efficient allocation with the second-price auction.** Let
$f(\theta)$ give the object to the highest $\theta_i$ and charge the winner the second-highest value.
In the second-price auction bidding $s_i^*(\theta_i)=\theta_i$ is a (weakly dominant, hence BNE) strategy
(L07; MWG 23.B.3). Substituting $b_i=\theta_i$ into (1):

$$g(\theta_1,\dots,\theta_n)=\Bigl(x_{i^*}=1;\ m_{i^*}=-\max_{j\ne i^*}\theta_j\Bigr)=f(\theta)\quad\text{for every }\theta,$$

so the auction implements $f$. With three bidders and $\theta=(7,4,2)$: bids $(7,4,2)$, bidder 1 wins
and pays $4$; payoffs $(7-4,0,0)=(3,0,0)$.

---

## 5 · C — partial vs full implementation (Remark, p. 292)

Def. 14.3 requires **one** equilibrium that delivers $f$ and tolerates others that do not — it is
**partial** implementation. Tadelis's example (p. 292): three voters, two alternatives $\{a,b\}$, and
$f(\theta)=$ whatever at least two voters strictly prefer. **Majority voting** has the truthful
equilibrium that implements $f$, but also the equilibrium "everyone votes $b$ in every state":
if the other two vote $b$, my vote is never pivotal, so voting $b$ is a best reply — even in a state
where all three prefer $a$.

| Profile (all prefer $a$) | My vote | Outcome | My payoff change |
|---|---|---|---|
| others vote $b,b$ | $a$ | $b$ (2 vs 1) | none |
| others vote $b,b$ | $b$ | $b$ | none |

> **Full implementation** — every equilibrium delivers $f$ — is a harder problem (MWG Ch. 23). The
> course, like Tadelis, uses partial implementation throughout.

---

## 6 · G — MWG's definitions (§23.B, pp. 866–868)

MWG's Def. 23.B.3 (mechanism $\Gamma=(S_1,\dots,S_I,g)$, strategy sets $S_i$) and Def. 23.B.4
(implementation) are Tadelis's 14.1 and 14.3; Def. 23.B.5–23.B.6 distinguish implementation in
dominant strategies from implementation in BNE. Example 23.B.6 (p. 866) shows the second-price
auction implementing the efficient rule in dominant strategies; Example 23.B.5 does the first-price
auction in BNE. **Not examinable.**

---

## Links

- Prev: [[L09-02-setup]] · Next: [[L09-04-direct-mechanisms-ic-ir]].
- The solution concept: BNE, [[../L07/L07-00-map|L07]]; the second-price auction's dominance
  argument: L07 §07–08 and the Lecture 8 slides.
- The right panel of the figure: [[L09-05-revelation-principle]] §3.
- Exercises (number and page only): MWG 23.B.3 (p. 918), truthful bidding in the second-price
  auction; MWG 23.B.4 (p. 918), the double auction as a mechanism.
