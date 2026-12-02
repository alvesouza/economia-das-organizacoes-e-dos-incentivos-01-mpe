---
tags: [notes, lecture-09, screening, versioning, two-part-tariff, nonlinear-pricing, applications]
date: 2026-12-02
status: taught
source: "Cabral (2017) §6.2 'Self selection' pp. 130–133 (versioning and damaged goods, Pex/Apex fares, Dupuit p. 131, the iMac example pp. 131–132, incentive and participation constraints and information rent pp. 132–133), §6.3 'Non-linear pricing' pp. 135–140 (two-part tariffs, menus of calling plans pp. 139–140); slides frame 19 (examples of screening mechanisms); real-list answers (Listas/lista-reais-lecture-09-solutions.pdf, asserted in check_I_L09.py)"
---

# Screening III · Applications: versioning, two-part tariffs, quantity discounts, airline fares

> **Claim.** Every real screening device is the slides' menu with a different "quantity": the
> **quality** of a version, the **number of units** in a block, the **marginal price** of a calling plan,
> the **restrictions** on a fare. In each, the same pattern appears: the low type's participation
> constraint and the high type's incentive constraint bind; the low type's offer is **degraded**
> (sometimes deliberately damaged) to keep the high type from taking it; the high type keeps an
> **information rent**; and when the low segment is small, the seller drops it.
>
> Prev: [[L09-08-screening-private-info]] · Next: [[L09-10-screening-vs-signaling]] · Map: [[L09-00-map]]

**Notation.** $v_k^j$ = value of version $j$ to type $k$ ($k\in\{H,L\}$, $j\in\{\text{full},\text{low}\}$); $N_k$ = number of
buyers of type $k$; $c$ = unit cost; $p_j$ = price of version $j$; for tariffs $(f,p)$ a fixed fee and a
marginal price, $D_k(p)$ and $CS_k(p)$ type $k$'s demand and consumer surplus.

---

## 1 · U — the dictionary (slides frame 19; Cabral pp. 130–132, 139)

| Device | What plays $q$ | Low type's offer | Source |
|---|---|---|---|
| Versioning, damaged goods | quality / features | stripped-down version | Cabral §6.2, pp. 130–133 |
| Quantity discounts, package sizes | units | small package | slides frame 19 |
| Menus of two-part tariffs (calling plans) | marginal price (lower = "more") | high marginal price, low fee | Cabral §6.3, pp. 139–140 |
| Airline fares | flexibility | Pex/Apex: advance purchase, Saturday-night stay | Cabral p. 131; Muñoz-Garcia Ch. 9 Ex. 8 |
| Economy vs business class | comfort | economy | slides frame 19 |

Cabral's examples of **damaged goods** (p. 131 and Box 6.3, p. 132): Mathematica's student version with the
maths co-processor disabled; Intel's 486SX = 486DX with the co-processor disabled; IBM's LaserPrinter E
slowed by firmware from 10 to 5 pages per minute. Dupuit (quoted p. 131) on third-class rail carriages
without roofs: the company "hits the poor, not because it wants to hurt them, but to frighten the
rich". That is property 2 of note 08 — **distort the low offer to protect the high price**.

---

## 2 · C — versioning, worked: Cabral's iMac example (pp. 131–133)

Data (p. 131): 1 million high-end buyers value the full iMac at \$1,500 and a stripped-down version
at \$800; 2 million low-end buyers value them at \$600 and \$500. Unit cost \$300 for either.

| Strategy | Who buys what | Profit |
|---|---|---|
| Full version only, \$1,500 | high types | $(1500-300)\times1\text{m}=\$1.2$bn |
| Full \$1,500, stripped \$500 | **fails**: high types get $1500-1500=0$ from full, $800-500=300$ from stripped | — |
| Full \$1,200, stripped \$500 | high: full; low: stripped | $(500-300)\times2\text{m}+(1200-300)\times1\text{m}=0.4+0.9=\$1.3$bn |

**The two binding constraints (pp. 132–133).**

- *Participation constraint* of the low type (= IR$_L$): the stripped price cannot exceed their
  value, $p_{\text{low}}\le500$; set $p_{\text{low}}=500$.
- *Incentive constraint* of the high type (= IC$_H$):
$$1500-p_{\text{full}}\ \ge\ 800-p_{\text{low}}=800-(500)=300\ \Longrightarrow\ p_{\text{full}}\le1200;$$
  profit rises with $p_{\text{full}}$, so $p_{\text{full}}=1200$.
- *Information rent* of the high type: $1500-1200=\$300$ per buyer (Cabral's term, p. 133).

**Cabral's question "what if production cost were \$400?" (p. 132), answered here.** The same menu earns
$(500-400)\times2+(1200-400)\times1=0.2+0.8=\$1.0$bn; full version only earns $(1500-400)\times1=\$1.1$bn. **Drop the
stripped version.** The general test: serving the low segment adds $N_L(v_L^{\text{low}}-c)$ but costs the rent
$N_H(v_H^{\text{low}}-v_L^{\text{low}})$ on every high buyer:

$$\text{serve both}\iff N_L(v_L^{\text{low}}-c)\ \ge\ N_H\bigl(v_H^{\text{low}}-v_L^{\text{low}}\bigr). \tag{1}$$

At $c=300$: $2(200)=400\ge1(300)=300$ ✓. At $c=400$: $2(100)=200<300$ ✗. This is the discrete twin of the
exclusion condition (10) of note 08: drop the low type when high types are numerous relative to what
the low type adds.

---

## 3 · C — the real-list versioning cases (answers only; statements in the list)

| Item | What it shows | Answer (asserted in `check_I_L09.py`) |
|---|---|---|
| Cabral 6.10 SpokenWord (p. 151) | a scaled-down version **worthless to the high type** costs no rent | full \$400, scaled \$50: profit **\$450M** (vs \$400M full only). With an intermediate version the IC$_H$ price falls to \$275: $275+75=\$350$M $<\$400$M, so it is useless |
| Cabral 6.11 SoS (pp. 151–152) | IC$_H$ binds; exclusion when the low segment shrinks | one version: \$250 to all, **\$345M**; with the wired version: \$375 / \$250, **\$445M**; with only **300,000** low types: Bluetooth only at \$450, **\$280M** (the menu gives \$265M) |
| Cabral 6.14 BlackInk (p. 153) | the low version's **quality** is distorted | two versions: $a=1$ at \$400 for professionals, $a=\tfrac47$ at $\$\tfrac{400}7$ for students; profit $\$\tfrac{3200}7\text{M}\approx\$457.14$M |

**SoS in the language of note 08** (numbers of the list's solution). High types $N_H=0.8$m value Bluetooth
\$450, wired \$325; low types $N_L=1.5$m value either at \$250; cost \$100.
IR$_L$: $p_{\text{wired}}=250$. IC$_H$: $450-p_{\text{BT}}=325-(250)=75\Rightarrow p_{\text{BT}}=375$, rent \$75.
Profit $0.8(375-100)+1.5(250-100)=220+225=\$445$M. With $N_L=0.3$m: $0.8(275)+0.3(150)=220+45=\$265$M $<0.8(450-100)=\$280$M —
test (1): $0.3(150)=45<0.8(75)=60$, drop the low segment.

**BlackInk.** Students' speed $a$ is the quality; professionals value the student version at $800(a-\tfrac12)$.
Lowering $a$ from 1 to $\tfrac47$ cuts the student price from \$100 to $\$\tfrac{400}7$ but makes the student
version worth only $800(\tfrac47-\tfrac12)=\tfrac{400}7$ to a professional — exactly its price, so professionals keep
\$400 for the full printer and earn **no** rent. Quality distortion for the low type, efficient quality at
the top.

---

## 4 · C — menus of two-part tariffs (Cabral §6.3, pp. 139–140; Cabral 6.15)

With one type, the optimal two-part tariff sets $p=c$ and $f=CS(c)$ (note 07 §5). With two types, offering
both their complete-information tariffs fails: both pick the lower fee (p. 139). Cabral states the
optimal menu (p. 139):

$$f_1=CS_1(p_1),\ p_1>c;\qquad p_2=c,\ f_2>f_1,\quad CS_2(p_2)-f_2=CS_2(p_1)-f_1. \tag{2}$$

Line by line against note 08: the low-demand type's fee extracts her surplus (IR$_L$ binds); her
marginal price is **above cost** (downward distortion); the high-demand type faces **marginal cost** (no
distortion at the top); her fee is cut until she is indifferent (IC$_H$ binds); her surplus
$CS_2(p_1)-f_1>0$ is the **information rent** (p. 140).

**Worked — Cabral 6.15 (p. 153; answers from the list).** $D_1=1-p$, $D_2=2(1-p)$, equal numbers, MC $=0$.
So $CS_1(p)=\tfrac{(1-p)^2}2$ and $CS_2(p)=(1-p)^2$. The menu $(p_1,f_1)=(\tfrac12,\tfrac18)$, $(p_2,f_2)=(0,\tfrac78)$:

- IR$_1$: $CS_1(\tfrac12)=\tfrac{(1/2)^2}{2}=\tfrac18=f_1$ ✓ (binds).
- IC$_2$: $CS_2(0)-f_2=1-\tfrac78=\tfrac18$ and $CS_2(\tfrac12)-f_1=\tfrac14-\tfrac18=\tfrac18$ ✓ (binds); rent $\tfrac18$.
- Profit per consumer: $\tfrac12\bigl[(\tfrac18+\tfrac12\cdot\tfrac12)+\tfrac78\bigr]=\tfrac12\bigl[\tfrac38+\tfrac78\bigr]=\tfrac58$.

| Regime | Profit per consumer | Total surplus per consumer |
|---|---|---|
| (a) linear price $p=\tfrac12$ | $\tfrac38$ | $\tfrac9{16}$ |
| (b) one two-part tariff, $p=\tfrac14$, $f=\tfrac9{32}$ | $\tfrac9{16}$ | $\tfrac{45}{64}$ |
| (c) menu $(\tfrac12,\tfrac18)$, $(0,\tfrac78)$ | $\tfrac58$ | $\tfrac{11}{16}$ |

![Bar chart, three regimes of Cabral 6.15. Profit per consumer (blue): 3/8, 9/16, 5/8, rising at every step. Total surplus per consumer (green): 9/16, 45/64, 11/16, highest at the single two-part tariff.](figures/L09-nonlinear-pricing.png)
*Figure — finer screening always raises profit but not necessarily surplus: moving from one tariff to the menu raises type 1's marginal price from $\tfrac14$ to $\tfrac12$ (more distortion at the bottom), which costs more surplus than type 2's move to $p=0$ adds. Source: Cabral Exercise 6.15, p. 153; numbers from `check_I_L09.py`.*

**Erratum.** Part (d) of Cabral 6.15 claims total surplus rises from (b) to (c); it falls,
$\tfrac{45}{64}=0.703>\tfrac{11}{16}=0.6875$ (`.agent/notes/errata-game-theory-books.md`). The exercise also cites
"Section 6.2" for a model that is in §6.3.

---

## 5 · C — quantity discounts: when they appear and when they do not

In Cabral 6.15(c) the big buyer pays less per unit: type 2 buys $D_2(0)=2$ units for $\tfrac78$, an average of
$\tfrac7{16}\approx0.44$; type 1 buys $D_1(\tfrac12)=\tfrac12$ unit for $\tfrac18+\tfrac14=\tfrac38$, an average of $\tfrac34$. A **quantity
discount** emerges from screening.

In the slides' model the opposite happens at the illustrative $\alpha_H=\tfrac14$: the low item costs
$\tfrac{2/3}{2/3}=1$ per unit, the high item $\tfrac{10/3}{2}=\tfrac53$ per unit. With **linear** value $\theta q$ the screening
variable is the bundle, and the extra units $q_H-q_L$ are sold at $\frac{p_H-p_L}{q_H-q_L}=\frac{8/3}{4/3}=2=\theta_H$. Whether
average prices fall with quantity depends on the shape of demand, not on screening itself. (See
[[L09-12-pitfalls]] §6.)

---

## 6 · U — airline fares and advance purchase (Cabral p. 131; Muñoz-Garcia Ch. 9 Ex. 8)

Pex/Apex fares are normal economy seats with restrictions — advance purchase, a Saturday-night stay —
that "create no particular benefit to the airlines; they are simply a means of reducing the quality of
the service" (Cabral p. 131). Business travellers, who value flexibility more, would rather pay the
full fare than accept them. The waiting time plays $q$ (reversed: more waiting = lower quality), and the
restrictions are the low type's distortion. Muñoz-Garcia Ch. 9 Ex. 8 (pp. 442–443; = MWG 14.C.8,
Air Shangri-la, pp. 509–510) solves the two-type version; its printed summary "serve everyone if
$c<v/\theta_T$" ignores the profit comparison — at its own numbers business-only wins for $c>\tfrac59$ (errata note;
asserted in `check_I_L09.py`).

---

## 7 · G — the fully non-linear tariff (MWG 14.C.7)

MWG 14.C.7 (p. 509) compares linear pricing, third-degree discrimination, a two-part tariff and the
fully non-linear (screening) tariff for two types with concave value $\theta v(x)$. The list's solution
shows, at $\theta_L=1$, $\theta_H=\tfrac32$, $\lambda=\tfrac34$, $c=\tfrac14$, profits $\tfrac{17}{60}$ (non-linear) $>\tfrac{1081}{3840}$ (two-part)
$>\tfrac{1369}{8448}$ (linear), and the high type's quantity efficient only under the non-linear tariff.

---

## Links

- Prev: [[L09-08-screening-private-info]] · Next: [[L09-10-screening-vs-signaling]].
- The general solution these cases instantiate: [[L09-08-screening-private-info]] §2–6.
- Code: the iMac and gym numbers, [[L09-13-python]] §8; the list's enumerators in
  `Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py`.
- Practice: `Listas/pratica-lecture-09.md` items 3–5, 7–9 (statements and sources);
  solutions `Listas/pratica-lecture-09-solutions.pdf`; real list `Listas/lista-reais-lecture-09.pdf`.
- Exercises (number and page only): Cabral 6.10, 6.11 (pp. 151–152), 6.14, 6.15 (p. 153);
  Muñoz-Garcia Ch. 9 Ex. 8 (pp. 442–443); MWG 14.C.7 (p. 509).
