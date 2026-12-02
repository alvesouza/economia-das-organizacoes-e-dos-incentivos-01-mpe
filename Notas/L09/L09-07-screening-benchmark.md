---
tags: [notes, lecture-09, screening, monopoly, complete-information, two-part-tariff]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 19, 25–27 ('Screening: the model', 'Benchmark: complete information', 'Benchmark: a two-part tariff', example c = q^2/2, theta_L = 1, theta_H = 2); MWG §14.C pp. 500–501 (monopolistic screening, problem 14.C.10) as G; Cabral (2017) §6.3 pp. 136–138 (two-part tariff, NPNG gym example p. 138)"
---

# Screening I · The model and the complete-information benchmark

> **Claim.** A monopolist sells $q$ units for a total price $p$ to a buyer worth $\theta$ per unit. If she
> could **see** $\theta$ she would make each type a take-it-or-leave-it offer: raise the price until the
> buyer is indifferent ($p=\theta q$), then pick the quantity that maximises total surplus
> ($\theta=c'(q)$). She keeps everything and the quantity is **efficient**. The same outcome is a
> two-part tariff with a personalised fee. With $c=q^2/2$, $\theta_L=1$, $\theta_H=2$ the offers are $(1,1)$ and
> $(2,4)$ — and the high type would rather take $(1,1)$, which is why private information changes
> everything.
>
> Prev: [[L09-06-dominant-strategies-vcg]] · Next: [[L09-08-screening-private-info]] · Map: [[L09-00-map]]

**Notation.**

| Symbol | Meaning | Range |
|---|---|---|
| $q$ | units sold | $q\ge0$ |
| $p$ | **total** price paid for $q$ units | $p\in\mathbb R$ |
| $c(q)$ | monopolist's cost | $c'\ge0$, $c''\ge0$, $c'(0)=0$, $c'(q)\to\infty$ |
| $\theta\in\{\theta_L,\theta_H\}$ | buyer's value per unit | $0<\theta_L<\theta_H$ |
| $\alpha_\theta$ | probability of type $\theta$ ($\alpha_L+\alpha_H=1$) | $(0,1)$ |
| $F$ | fixed fee of a two-part tariff | — |
| $k$ | cost curvature in the example family $c(q)=kq^2/2$ | $k>0$ ($k=1$ in the slides) |

---

## 1 · C — the model (slides frame 25)

- Monopolist's payoff: $p-c(q)$, with $c'\ge0$, $c''\ge0$, $c'(0)=0$, $\lim_{q\to\infty}c'(q)=\infty$.
- Buyer's payoff: $\theta q-p$, with $\theta\in\{\theta_L,\theta_H\}$, $0<\theta_L<\theta_H$, $\Pr\{\theta\}=\alpha_\theta\in(0,1)$.

In mechanism-design language (frame 25): **the monopolist is a revenue-maximising designer facing one
player with private type $\theta$.** The cost assumptions guarantee an interior efficient quantity:
$c'(0)=0<\theta$ makes the first unit worth producing, $c'(q)\to\infty$ stops production somewhere.

> **Linear value, total price.** The buyer's value is linear in $q$ (each unit worth $\theta$); the
> concavity that keeps quantities finite comes from the cost. The "price" is the whole bill $p$,
> not a price per unit — the menu sells **bundles** $(q,p)$.

---

## 2 · C — complete information (slides frame 26)

If $\theta$ is public, the monopolist solves, for each type,

$$\max_{q,p}\ p-c(q)\quad\text{s.t.}\quad\theta q-p\ \ge\ 0\quad\text{(IR)}. \tag{1}$$

**Step 1 (price).** For any $q$, profit rises with $p$, so raise $p$ until IR binds:

$$p(\theta)=\theta\,q(\theta). \tag{2}$$

The buyer gets $\theta q-\theta q=0$.

**Step 2 (quantity).** Substitute (2) into the objective of (1):

$$\max_q\ (\theta q)-c(q). \tag{3}$$

First-order condition:

$$\theta=c'\bigl(q(\theta)\bigr). \tag{4}$$

The second-order condition holds because $-c''\le0$.

> **The pie and its owner.** $\theta q-c(q)$ is the **total surplus** of the trade. The monopolist keeps
> all of it, so she wants the biggest pie: $q(\theta)$ is **efficient** (frame 26). Price discrimination
> of this "first-degree" kind costs nothing in efficiency.

---

## 3 · C — the same outcome as a two-part tariff (slides frame 27)

The complete-information offer can be written as

- a **variable part**: the buyer pays $c(q)$ for $q$ units — i.e. the marginal cost $c'(q)$ for the
  $q$-th unit;
- a **personalised fixed part** (entry fee):
$$F(\theta)=\theta q(\theta)-c\bigl(q(\theta)\bigr). \tag{5}$$

Facing price schedule $c(q)$ plus $F$, a buyer of type $\theta$ chooses $q$ to maximise $\theta q-c(q)-F$, whose
FOC is (4); she pays $c(q(\theta))+F(\theta)=\theta q(\theta)$, which is (2).

---

## 4 · Worked — the slides' example: $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$ (frame 27)

$c'(q)=q$, so (4) reads $\theta=q$.

| | Low type | High type |
|---|---|---|
| Quantity from (4) | $q_L=\theta_L=1$ | $q_H=\theta_H=2$ |
| Price from (2) | $p_L=(1)(1)=1$ | $p_H=(2)(2)=4$ |
| Cost $c(q)=q^2/2$ | $\tfrac12$ | $\tfrac{4}{2}=2$ |
| Profit $p-c$ | $1-\tfrac12=\tfrac12$ | $4-2=2$ |
| Fixed fee (5) | $F_L=1-\tfrac12=\tfrac12$ | $F_H=4-2=2$ |
| Buyer's payoff | $0$ | $0$ |

**Expected profit** (needed in note 08; the probability is the unit's illustration, not the slides'):

$$\Pi^{FI}=\alpha_H(2)+\alpha_L\bigl(\tfrac12\bigr);\qquad\alpha_H=\tfrac14:\ \ \Pi^{FI}=\tfrac14(2)+\tfrac34\bigl(\tfrac12\bigr)=\tfrac12+\tfrac38=\tfrac78. \tag{6}$$

In general, with $c=kq^2/2$: $q(\theta)=\theta/k$, $p(\theta)=\theta^2/k$, profit $\theta^2/(2k)$.

**But if $\theta$ is private (frame 27).** The high type can take the low offer. Her payoff from $(1,1)$:

$$\theta_Hq_L-p_L=(2)(1)-(1)=1\ >\ 0=\theta_Hq_H-p_H,$$

so **this menu is not incentive compatible** (IC$_H$ fails by 1; note 04 §2).

![The (q, p) plane with c(q) = q squared over 2. Two straight zero-utility lines through the origin: p = q for the low type and p = 2q for the high type. Dotted iso-profit parabolas p = q^2/2 + 1/2 and p = q^2/2 + 2 are tangent to them at (1, 1) and (2, 4), the two complete-information offers. A dashed purple line p = 2q − 1 through (1, 1) is the high type's indifference line at utility 1; it lies below (2, 4), and an arrow from (2, 4) to (1, 1) says the high type prefers the low offer, 2 times 1 minus 1 equals 1 > 0.](figures/L09-full-info-benchmark.png)
*Figure — each complete-information offer is a tangency between the type's zero-utility line and an iso-profit curve ($\theta=c'(q)$); the high type's indifference line through $(1,1)$ shows why the pair is not IC. Source: slides frames 26–27.*

In the $(q,p)$ plane a buyer's indifference curves are straight lines of slope $\theta$, $p=\theta q-u$.
**Lower** lines mean **higher** utility, because the same quantity costs less. The high type's lines are
steeper. The line through $(1,1)$ at $u_H=1$ passes below $(2,4)$, so she prefers $(1,1)$. To stop her, the
seller must either cut $p_H$ (leave her a rent) or make $(1,1)$ less attractive by cutting $q_L$ — the
two levers of note 08.

---

## 5 · U — two-part tariffs with homogeneous buyers (Cabral §6.3, pp. 136–138)

Cabral's golf-club argument: with identical buyers and marginal cost $c$, a two-part tariff $(f,p)$ earns
$\Pi(p)=\pi(p)+f$ with $\pi(p)=(p-c)D(p)$; the best fee is $f=CS(p)$, so $\Pi(p)=\pi(p)+CS(p)=W(p)$, total
surplus, maximised at $p=c$ (p. 138). **Worked (NPNG gym, p. 138):** demand $q=15-2.5p$, MC $=0$.

- Linear price: inverse demand $p=6-q/2.5$, $MR=6-q/1.25=0\Rightarrow q=7.5$, $p=6-7.5/2.5=3$, profit
  $3\times7.5=22.5$ per customer.
- Two-part tariff: $p=0$, demand $15$, fee $f=CS(0)=\tfrac12(15\times6)=45$ per customer.

This is the slides' frame 27 in Cabral's language: **marginal price = marginal cost, fee = the
buyer's whole surplus**. With **one** type the tariff extracts everything; notes 08–09 show what is left
of that when types differ and are hidden.

---

## 6 · G — MWG's monopolistic screening (§14.C, pp. 500–501)

MWG solve the owner–manager hidden-information problem (14.C.8) and note in small type that the
monopolistic (or monopsonistic) screening problem (14.C.10) — menus of (wage, task) or (quantity,
transfer) pairs for two types — has exactly the same structure; the Maskin–Riley (1984) non-linear
pricing problem is the version with a buyer. The complete-information benchmark is their
Prop. 14.C.1 (pp. 492–493): efficient effort, full extraction. **Not examinable.**

---

## Links

- Prev: [[L09-06-dominant-strategies-vcg]] · Next: [[L09-08-screening-private-info]].
- The IC check of $(1,1)$, $(2,4)$: [[L09-04-direct-mechanisms-ic-ir]] §2.
- Code: `complete_info`, [[L09-13-python]] §4; Cabral's gym, §8.
- Interactive: [The Screening Menu](companions/companion-screening-menu.html) shows the
  complete-information offers as hollow points beside the optimal menu.
- Exercises (number and page only): Cabral 6.15 (p. 153) parts (a)–(b), a linear price and a single
  two-part tariff; MWG 14.C.7 (p. 509) parts (a)–(c).
