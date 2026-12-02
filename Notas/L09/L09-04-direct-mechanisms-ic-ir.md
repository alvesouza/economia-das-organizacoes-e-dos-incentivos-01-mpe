---
tags: [notes, lecture-09, mechanism-design, direct-mechanism, incentive-compatibility, individual-rationality]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 19–21, 23, 29; Tadelis (2013) §14.2 pp. 292–293 (Defs. 14.4–14.5); MWG §14.C pp. 492–493, §23.B p. 867 as G"
---

# 14.2 · Direct mechanisms, incentive compatibility and participation

> **Claim.** The simplest mechanism asks each player her type and applies $f$ to the answers — a
> **direct revelation mechanism**. $f$ is **truthfully implementable** if telling the truth is a BNE
> of it; the inequalities that say so are the **incentive-compatibility (IC) constraints**. Add
> **individual rationality (IR)** — no type is worse off than walking away — and you have the two
> families of constraints of every design problem. In screening, the direct mechanism **is** a menu,
> and adding its two IC constraints already forces the high type to buy more: $q_H\ge q_L$.
>
> Prev: [[L09-03-mechanisms-implementation]] · Next: [[L09-05-revelation-principle]] · Map: [[L09-00-map]]

**Notation.** $\hat\theta_i$ player $i$'s announcement (not necessarily true); $\bar u_i$ her outside
(walk-away) payoff; screening: $(q_k,p_k)$ the item meant for type $k\in\{L,H\}$, $\theta_L<\theta_H$
values per unit; other symbols as in [[L09-02-setup]], [[L09-03-mechanisms-implementation]].

---

## 1 · C — the direct revelation mechanism (Def. 14.4, p. 293; slides frame 20)

> **Definition 14.4.** $\Gamma=\langle\Theta_1,\dots,\Theta_n,f(\cdot)\rangle$ is a direct revelation
> mechanism for the choice rule $f(\cdot)$ if $A_i=\Theta_i$ for all $i\in N$ and $g(\theta)=f(\theta)$ for all
> $\theta\in\Theta$.

Each player announces a type $\hat\theta_i$; the designer applies her choice rule to the announcements,
$f(\hat\theta_1,\dots,\hat\theta_n)$.

**Worked — screening (frame 20).** The buyer announces $\hat\theta\in\{\theta_L,\theta_H\}$ and receives
$(q(\hat\theta),p(\hat\theta))$. Writing $(q_L,p_L)=(q(\theta_L),p(\theta_L))$ and $(q_H,p_H)=(q(\theta_H),p(\theta_H))$:

$$\text{direct mechanism}\;\equiv\;\text{menu }\{(q_L,p_L),\ (q_H,p_H)\}:\ \text{the buyer picks one item.} \tag{1}$$

"Announce $\theta_H$" and "take the large package" are the same action under two names.

---

## 2 · C — truthful implementation and IC (Def. 14.5, p. 293; slides frame 21)

> **Definition 14.5.** $f(\cdot)$ is truthfully implementable in Bayesian Nash equilibrium if truth-telling,
> $s_i^*(\theta_i)=\theta_i$ for all $i$, is a BNE of the direct revelation mechanism: for all $i$ and all
> $\theta_i\in\Theta_i$,
> $$E_{\theta_{-i}}\bigl[v_i(f(\theta_i,\theta_{-i}),\theta_i)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i(f(\hat\theta_i,\theta_{-i}),\theta_i)\bigm|\theta_i\bigr]\quad\forall\,\hat\theta_i\in\Theta_i. \tag{2}$$

Read (2) as Def. 14.2's BNE condition (note 03, (2)) with $A_i=\Theta_i$, $g=f$ and $s_{-i}^*$ = truth:
"if the others tell the truth, I also want to tell the truth". Each inequality, one per (player,
true type, false report), is an **incentive-compatibility constraint**.

**Worked — screening (frame 21).** One player, two types, so (2) is two inequalities. Use the
buyer's payoff $\theta q-p$ (note 02, (2)):

- true type $\theta_H$, report $\theta_L$:
$$\theta_Hq_H-p_H\ \ge\ \theta_Hq_L-p_L \tag{IC$_H$}$$
- true type $\theta_L$, report $\theta_H$:
$$\theta_Lq_L-p_L\ \ge\ \theta_Lq_H-p_H \tag{IC$_L$}$$

"Each type prefers her own item of the menu."

**Numbers — the complete-information offers fail IC$_H$.** The slides' benchmark (frame 27, note 07)
offers $(q_L,p_L)=(1,1)$ and $(q_H,p_H)=(2,4)$ with $\theta_L=1$, $\theta_H=2$. Substituting into IC$_H$:

$$\theta_Hq_H-p_H=(2)(2)-(4)=0\quad\text{vs}\quad\theta_Hq_L-p_L=(2)(1)-(1)=1,$$

so $0\ge1$ is **false**: the high type takes the small offer. IC$_L$ holds: $(1)(1)-1=0\ge(1)(2)-4=-2$.

---

## 3 · C — individual rationality (slides frame 23)

Players can usually **walk away**. IR (participation) requires each type to get at least her outside
payoff $\bar u_i$ from truthful participation:

$$E_{\theta_{-i}}\bigl[v_i(f(\theta_i,\theta_{-i}),\theta_i)\bigm|\theta_i\bigr]\ \ge\ \bar u_i(\theta_i)\quad\text{for all }i,\ \theta_i. \tag{3}$$

**Screening.** Walking away = buying nothing and paying nothing, payoff $\theta\cdot0-0=0$:

$$\theta_Lq_L-p_L\ \ge\ 0 \tag{IR$_L$}$$
$$\theta_Hq_H-p_H\ \ge\ 0 \tag{IR$_H$}$$

> **Two families, two questions.** IC: *does each type pick the item meant for her?* IR: *does each
> type pick an item at all?* The designer's problem (note 05 §5) maximises her objective subject to
> both.

---

## 4 · C — the key tension and monotonicity (slides frame 29)

**The high type can always pretend to be low**, and the low item is worth more to her than to the low
type. Starting from IR$_L$ and using $\theta_H>\theta_L$, $q_L\ge0$:

$$\theta_Hq_L-p_L\ \ge\ \theta_Lq_L-p_L\ \ge\ 0. \tag{4}$$

The first inequality is $(\theta_H-\theta_L)q_L\ge0$; the second is IR$_L$. So whatever the low type gets,
the high type can get at least as much by mimicking — the source of her **information rent**
(note 08).

**Monotonicity.** Rearrange IC$_H$ to put prices on one side:

$$\theta_H(q_H-q_L)\ \ge\ p_H-p_L. \tag{5}$$

Rearrange IC$_L$ the same way:

$$p_H-p_L\ \ge\ \theta_L(q_H-q_L). \tag{6}$$

Chain (5) and (6):

$$\theta_H(q_H-q_L)\ \ge\ p_H-p_L\ \ge\ \theta_L(q_H-q_L). \tag{7}$$

Subtract the right end from the left end:

$$(\theta_H-\theta_L)(q_H-q_L)\ \ge\ 0,$$

and since $\theta_H-\theta_L>0$,

$$\boxed{q_H\ \ge\ q_L}\qquad\text{(IC requires monotonicity).} \tag{8}$$

> **What (7) says in words.** The price of the extra units $q_H-q_L$ must lie between what they are
> worth to the low type and what they are worth to the high type. The high type buys them; the low
> type refuses them. A menu that asked the high type to take **fewer** units cannot be IC.

**Numbers.** In the optimal menu at the illustrative $\alpha_H=\tfrac14$ (note 08), $(q_L,p_L)=(\tfrac23,\tfrac23)$,
$(q_H,p_H)=(2,\tfrac{10}3)$. Check (7): $q_H-q_L=\tfrac43$ and $p_H-p_L=\tfrac83$; so
$2\cdot\tfrac43=\tfrac83\ \ge\ \tfrac83\ \ge\ 1\cdot\tfrac43=\tfrac43$ — the left inequality binds (that is
IC$_H$ binding), the right one is slack.

---

## 5 · G — MWG's version

MWG §14.C (p. 492) writes the owner–manager problem with IC as "truth-telling constraints" and IR as
the reservation-utility constraint; §23.B (p. 867) defines truthful implementation (Def. 23.B.5) exactly
as (2). MWG separates **ex post**, **interim** and **ex ante** participation; (3) is the interim version,
the one the slides use. **Not examinable.**

---

## Links

- Prev: [[L09-03-mechanisms-implementation]] · Next: [[L09-05-revelation-principle]].
- Which of the four screening constraints bind, and why: [[L09-08-screening-private-info]] §2.
- Code: `slack()` checks all four constraints, [[L09-13-python]] §2.
- Exercises (number and page only): Tadelis 14.1 (p. 299, truth-telling in a direct mechanism);
  MWG 23.B.2 (p. 918, a rule that is not truthfully implementable); Cabral 6.10 (p. 151, IC and IR
  with two versions).
