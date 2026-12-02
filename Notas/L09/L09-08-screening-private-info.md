---
tags: [notes, lecture-09, screening, information-rent, no-distortion-at-the-top, exclusion]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 28–32 ('Screening: private information', 'the constraints', 'which constraints bind?' Proposition, 'the solution', 'properties of the optimal menu'); MWG §14.C pp. 494–501 (Lemmas 14.C.1–14.C.4, Prop. 14.C.3, problem 14.C.10) as G. Numerical cases alpha_H = 1/4 and 1/2: this unit's illustration on the slides' c = q^2/2, theta_L = 1, theta_H = 2"
---

# Screening II · Private information: two constraints bind, the low type is cut, the high type earns a rent

> **Claim.** By the revelation principle the monopolist offers a menu $\{(q_L,p_L),(q_H,p_H)\}$ subject to
> IR$_L$, IR$_H$, IC$_L$, IC$_H$. Only **IR$_L$** and **IC$_H$** bind; they pin both prices, and the problem
> collapses to choosing two quantities. The high type buys the **efficient** quantity ("no distortion at
> the top") but keeps an **information rent** $(\theta_H-\theta_L)q_L$; the low type pays her full value for a
> **reduced** quantity. Cutting $q_L$ is how the seller shrinks the rent — and if high types are common
> enough ($\alpha_H\ge\theta_L/\theta_H$), she stops serving the low type altogether.
>
> Prev: [[L09-07-screening-benchmark]] · Next: [[L09-09-applications]] · Map: [[L09-00-map]]

**Notation.** As in [[L09-07-screening-benchmark]]: $\theta_L<\theta_H$ values per unit, $\alpha_L+\alpha_H=1$,
$c(q)$ with $c'\ge0$, $c''\ge0$, $c'(0)=0$; $(q_k,p_k)$ the item for type $k$; $\Delta\equiv\theta_H-\theta_L>0$; stars mark
the optimum; $k$ the curvature in $c=kq^2/2$.

---

## 1 · C — the problem (slides frame 28)

The monopolist chooses a menu to maximise expected profit

$$\max_{q_L,p_L,q_H,p_H}\ \alpha_H\bigl(p_H-c(q_H)\bigr)+\alpha_L\bigl(p_L-c(q_L)\bigr) \tag{1}$$

subject to

$$\theta_Lq_L-p_L\ge0\quad(\text{IR}_L),\qquad\theta_Hq_H-p_H\ge0\quad(\text{IR}_H),$$
$$\theta_Lq_L-p_L\ge\theta_Lq_H-p_H\quad(\text{IC}_L),\qquad\theta_Hq_H-p_H\ge\theta_Hq_L-p_L\quad(\text{IC}_H).$$

IR$_\theta$: type $\theta$ prefers buying $q_\theta$ for $p_\theta$ to buying nothing and paying nothing. IC$_\theta$: type $\theta$
prefers her own item to the other type's (frame 29). From note 04 §4: the high type can always get at
least as much as the low type by mimicking, and IC forces $q_H\ge q_L$.

---

## 2 · C — which constraints bind (Proposition, slides frame 30)

> **Proposition.** (1) The constraint IR$_H$ is redundant. (2) IR$_L$ and IC$_H$ hold with equality at the
> optimum. (3) If a menu satisfies IR$_L$ and IC$_H$ with equality, then it satisfies IC$_L$ if and only if
> $q_H\ge q_L$.

**Proof of (1).** Chain IC$_H$, the inequality $(\theta_H-\theta_L)q_L\ge0$, and IR$_L$:

$$\theta_Hq_H-p_H\ \overset{\text{IC}_H}{\ge}\ \theta_Hq_L-p_L\ \ge\ \theta_Lq_L-p_L\ \overset{\text{IR}_L}{\ge}\ 0. \tag{2}$$

So IR$_H$ holds whenever IC$_H$ and IR$_L$ do; drop it.

**Proof of (2).**
- *IR$_L$ binds.* If $\theta_Lq_L-p_L>0$, raise **both** prices by a small $\varepsilon>0$. Each IC compares two items
  whose prices both rise by $\varepsilon$, so both sides fall by $\varepsilon$ and IC$_L$, IC$_H$ still hold; IR$_L$ still holds
  for $\varepsilon$ small; IR$_H$ follows from (2). Profit rises by $(\alpha_H+\alpha_L)\varepsilon=\varepsilon$. Contradiction.
- *IC$_H$ binds.* If IC$_H$ is slack, raise $p_H$ alone by a small $\varepsilon$. IC$_H$ still holds for $\varepsilon$ small;
  IC$_L$'s right side $\theta_Lq_H-p_H$ falls, so IC$_L$ is easier; IR$_L$ is untouched; IR$_H$ follows from (2).
  Profit rises by $\alpha_H\varepsilon$. Contradiction.

**Proof of (3).** With IR$_L$ and IC$_H$ binding:

$$p_L=\theta_Lq_L, \tag{3}$$
$$p_H=\theta_Hq_H-(\theta_Hq_L-p_L)=\theta_Hq_H-(\theta_Hq_L-\theta_Lq_L)=\theta_Hq_H-\Delta q_L. \tag{4}$$

Substitute (3) and (4) into IC$_L$, $\theta_Lq_L-p_L\ge\theta_Lq_H-p_H$:

$$\theta_Lq_L-(\theta_Lq_L)\ \ge\ \theta_Lq_H-(\theta_Hq_H-\Delta q_L)$$
$$0\ \ge\ -(\theta_H-\theta_L)q_H+\Delta q_L$$
$$0\ \ge\ -\Delta(q_H-q_L)\iff q_H\ge q_L. \qquad∎$$

> **Read the binding pair.** The **low type is held to her participation constraint** — she gets
> nothing. The **high type is held to her incentive constraint** — she is indifferent between her
> item and mimicking, and mimicking pays $(\theta_H-\theta_L)q_L$ by (2). Which constraints bind is
> "downward": the type with the better outside option (mimicry) is the one that must be bribed.

---

## 3 · C — the reduced problem and its solution (slides frame 31)

Substitute (3) and (4) into the objective (1):

$$\alpha_H\bigl(\theta_Hq_H-\Delta q_L-c(q_H)\bigr)+\alpha_L\bigl(\theta_Lq_L-c(q_L)\bigr).$$

Collect the $q_L$ terms, writing $\alpha_H\Delta q_L=\alpha_L\cdot\frac{\alpha_H}{\alpha_L}\Delta q_L$:

$$\max_{q_H\ge q_L\ge0}\ \alpha_H\bigl(\theta_Hq_H-c(q_H)\bigr)+\alpha_L\Bigl(\Bigl(\theta_L-\frac{\alpha_H}{\alpha_L}\Delta\Bigr)q_L-c(q_L)\Bigr). \tag{5}$$

Ignoring $q_H\ge q_L$, the problem separates. First-order conditions:

$$\theta_H=c'(q_H^*), \tag{6}$$
$$\theta_L-\frac{\alpha_H}{\alpha_L}(\theta_H-\theta_L)=c'(q_L^*). \tag{7}$$

The bracket in (7) is the low type's **virtual value**: her value minus the rent each extra unit of
$q_L$ hands the high type, weighted by the odds $\alpha_H/\alpha_L$. Since $c''\ge0$ and the left side of (7) is
below $\theta_H$, $q_H^*\ge q_L^*$: ignoring the constraint was fine (frame 31). Prices follow from (3)–(4):

$$p_L^*=\theta_Lq_L^*,\qquad p_H^*=\theta_Hq_H^*-(\theta_H-\theta_L)q_L^*. \tag{8}$$

**The marginal trade-off behind (7).** Raise $q_L$ by $dq$. With probability $\alpha_L$ the seller gains the low
type's extra surplus $(\theta_L-c'(q_L))dq$ — she can charge for it through (3). With probability $\alpha_H$ she must
cut $p_H$ by $\Delta\,dq$, because the low item just became worth $\Delta\,dq$ more to a mimicking high type. At
the optimum, $\alpha_L(\theta_L-c'(q_L))=\alpha_H\Delta$, which is (7) multiplied by $\alpha_L$.

---

## 4 · C — the four properties (slides frame 32)

From (6)–(8):

1. **Low type fully extracted:** $\theta_Lq_L^*-p_L^*=0$ by (3).
2. **Low type buys less than efficient:** (7) gives $c'(q_L^*)=\theta_L-\frac{\alpha_H}{\alpha_L}\Delta<\theta_L$, while efficiency
   needs $c'(q)=\theta_L$; with $c'$ increasing, $q_L^*$ is below the efficient $q_L$.
3. **High type earns an information rent:** substituting (8),
$$\theta_Hq_H^*-p_H^*=\theta_Hq_H^*-\bigl(\theta_Hq_H^*-\Delta q_L^*\bigr)=(\theta_H-\theta_L)q_L^*>0\quad(\text{if }q_L^*>0). \tag{9}$$
4. **No distortion at the top:** $c'(q_H^*)=\theta_H$ by (6) — the efficient quantity.

> **Trade-off (frame 32).** Distorting $q_L$ downward makes the low item less attractive to the high
> type, which reduces her information rent. **The monopolist gives up efficiency to extract more
> surplus.** Nobody distorts $q_H$: no one wants to mimic the high type, so her quantity carries no
> rent cost.

---

## 5 · Worked — the slides' cost and types, $\alpha_H=\tfrac14$ (illustrative)

$c(q)=q^2/2$ so $c'(q)=q$; $\theta_L=1$, $\theta_H=2$, $\Delta=1$; $\alpha_H=\tfrac14$, $\alpha_L=\tfrac34$, $\frac{\alpha_H}{\alpha_L}=\frac{1/4}{3/4}=\tfrac13$.

| Step | Computation | Result |
|---|---|---|
| (6) | $2=q_H$ | $q_H^*=2$ |
| (7) | $1-\tfrac13(2-1)=q_L$ | $q_L^*=\tfrac23$ |
| (8), low | $p_L^*=(1)\bigl(\tfrac23\bigr)$ | $\tfrac23$ |
| (8), high | $p_H^*=(2)(2)-(1)\bigl(\tfrac23\bigr)=4-\tfrac23$ | $\tfrac{10}3$ |
| (9) rent | $(2-1)\bigl(\tfrac23\bigr)$ | $\tfrac23$ |
| Profit from H | $p_H^*-c(q_H^*)=\tfrac{10}3-\tfrac{4}{2}=\tfrac43$ | weight $\tfrac14$: $\tfrac13$ |
| Profit from L | $p_L^*-c(q_L^*)=\tfrac23-\tfrac{(2/3)^2}{2}=\tfrac23-\tfrac29=\tfrac49$ | weight $\tfrac34$: $\tfrac13$ |
| Expected profit | $\tfrac13+\tfrac13$ | $\tfrac23$ (vs $\tfrac78$ with complete information, note 07 (6)) |

**Where the $\tfrac78-\tfrac23=\tfrac5{24}$ went.**
- Expected rent to the buyer: $\alpha_H\cdot\tfrac23=\tfrac14\cdot\tfrac23=\tfrac16=\tfrac4{24}$ — a **transfer**.
- Deadweight loss on the low type: efficient surplus $1\cdot1-\tfrac12=\tfrac12$, actual $\tfrac23-\tfrac29=\tfrac49$, loss
  $\tfrac12-\tfrac49=\tfrac1{18}$, weighted $\tfrac34\cdot\tfrac1{18}=\tfrac1{24}$ — a **real loss**.
- Check: $\tfrac4{24}+\tfrac1{24}=\tfrac5{24}$ ✓. Total surplus $\tfrac23+\tfrac16=\tfrac56=\tfrac78-\tfrac1{24}$.

**Constraint check.** IR$_L$: $\tfrac23-\tfrac23=0$ (binds). IC$_H$: $2\cdot2-\tfrac{10}3=\tfrac23=2\cdot\tfrac23-\tfrac23$ (binds).
IR$_H$: $\tfrac23>0$ (slack, = the rent). IC$_L$: $0\ge1\cdot2-\tfrac{10}3=-\tfrac43$ (slack by $\tfrac43$).

![The (q, p) plane for the optimal menu at alpha_H = 1/4. The orange line p = q is the low type's zero-utility line, on which her item (2/3, 2/3) sits: IR_L binds. The grey line p = 2q is the high type's zero-utility line. The dashed blue line p = 2q − 2/3 is the high type's indifference line through the low item; the high item (2, 10/3) lies on it, so IC_H binds. Hollow points mark the complete-information offers (1, 1) and (2, 4). A purple double arrow at q = 2 between 4 and 10/3 is the rent 2/3; an orange arrow shows q_L cut from 1 to 2/3.](figures/L09-screening-menu.png)
*Figure — the optimal menu: the low item on the low type's zero line (IR$_L$), the high item on the high type's indifference line through the low item (IC$_H$), at the efficient $q_H=2$. Source: slides frames 30–32; $\alpha_H=1/4$ illustrative.*

Moving $q_L$ toward 1 would slide the low item up the orange line. The dashed blue line would then
shift down, and the high item would have to move down with it: a bigger rent. Moving $q_L$ toward 0
pulls the dashed line up to $p=2q$ and the rent to zero, at the cost of the low type's trade. The
optimum $q_L^*=\tfrac23$ balances the two at the margin.

---

## 6 · C — exclusion (the corner $q_L^*=0$)

Equation (7) assumed an interior $q_L^*$. The objective in (5) is concave in $q_L$; its derivative at $q_L=0$ is
$\alpha_L(\theta_L-\tfrac{\alpha_H}{\alpha_L}\Delta-c'(0))=\alpha_L(\theta_L-\tfrac{\alpha_H}{\alpha_L}\Delta)$, using $c'(0)=0$. If this is $\le0$, the best $q_L$ is
$0$: the low type is **not served** ($q_L^*=p_L^*=0$, which still satisfies IR$_L$ and IC). The condition:

$$\theta_L\le\frac{\alpha_H}{\alpha_L}(\theta_H-\theta_L)$$
$$(1-\alpha_H)\theta_L\le\alpha_H(\theta_H-\theta_L)$$
$$\theta_L\le\alpha_H\theta_H\iff\boxed{\alpha_H\ \ge\ \frac{\theta_L}{\theta_H}}. \tag{10}$$

With $q_L^*=0$, (9) gives rent $0$ and (8) gives $p_H^*=\theta_Hq_H^*$: the seller sells **only to the high type, and
extracts everything from her**.

**Worked, $\alpha_H=\tfrac12$ (illustrative).** $\theta_L/\theta_H=\tfrac12$, so (10) holds with equality:
$\frac{\alpha_H}{\alpha_L}=1$ and (7)'s left side is $1-1\cdot1=0=c'(q_L)\Rightarrow q_L^*=0$. The menu is just $(q_H,p_H)=(2,4)$: **two
units for 4**. Profit $\tfrac12(4-2)=1$, against complete information
$\tfrac12(2)+\tfrac12\bigl(\tfrac12\bigr)=\tfrac54$; the whole gap $\tfrac14$ is the low type's lost trade (no rent is paid).

![Two panels against the share of high types alpha_H from 0 to 0.95, with alpha_H at least 1/2 shaded as the exclusion region. Left: q_H* = 2 flat (no distortion at the top), the efficient q_L = 1 dotted, and q_L* = max{0, 1 − alpha_H/alpha_L} falling from 1 to 0 at alpha_H = 1/2 and staying at 0; a dot marks alpha_H = 1/4, q_L* = 2/3. Right: complete-information profit rising linearly from 1/2, the optimal-menu profit below it touching it only at alpha_H = 0 (dots at 2/3 vs 7/8 for alpha_H = 1/4, profit 1 at 1/2), and the expected rent alpha_H (theta_H − theta_L) q_L*, a hump that returns to 0 at alpha_H = 1/2.](figures/L09-distortion-vs-alpha.png)
*Figure — the more likely the high type, the more the seller sacrifices the low type to protect revenue from the high one; at $\alpha_H=\theta_L/\theta_H=1/2$ the low type is dropped. Source: (7), (10) with $c=q^2/2$, $\theta_L=1$, $\theta_H=2$.*

In the left panel the distortion grows smoothly with $\alpha_H$, because the rent cost of each low unit
is weighted by $\alpha_H/\alpha_L$. In the right panel the expected rent first rises (more high types to pay)
and then falls (smaller $q_L$ to pay on), vanishing at exclusion. Past that point the seller's profit
falls short of complete information only by the lost low-type surplus, $\alpha_L\theta_L^2/2$.

> **Interactive companion.** [The Screening Menu](companions/companion-screening-menu.html) — move
> $\theta_L$, $\theta_H$, $\alpha_H$ and the cost curvature $k$; the page draws the menu on the $(q,p)$ plane, lists
> which constraints bind, the rent, profit against complete information, the deadweight loss, and marks
> the exclusion threshold $\alpha_H^*=\theta_L/\theta_H$ (exactly reachable: 0.50 at the defaults).

---

## 7 · G — MWG §14.C

MWG prove the same structure for the owner–manager model with a risk-averse manager: Lemma 14.C.1
(drop one participation constraint, pp. 494–495), Lemma 14.C.2 (the low state's participation binds),
Lemmas 14.C.3–14.C.4 (no distortion in the "good" state, downward distortion in the other, pp.
496–497) and Prop. 14.C.3 (pp. 498–499); the monopolistic screening problem (14.C.10, pp. 500–501) "follows
exactly the same lines". With a continuum of types the virtual value becomes $\theta-\frac{1-F(\theta)}{f(\theta)}$ and
"no distortion at the top" applies only to the highest type (MWG §23.F). **Not examinable.**

---

## Links

- Prev: [[L09-07-screening-benchmark]] · Next: [[L09-09-applications]].
- IC/IR and monotonicity: [[L09-04-direct-mechanisms-ic-ir]] §2–4; the revelation principle that
  justifies a menu: [[L09-05-revelation-principle]] §5.
- Code: `optimal_menu`, `slack`, the LP brute force that does not assume the Proposition, and 5000
  random parameter checks, [[L09-13-python]] §1–3, §5.
- Exercises (number and page only): Cabral 6.14 (p. 153, quality as the screening variable);
  MWG 14.C.7 (p. 509, all pricing regimes for two types); Muñoz-Garcia Ch. 9 Ex. 8 (pp. 442–443,
  screening by waiting time). Worked in `Listas/pratica-lecture-09-solutions.pdf` items 5, 9, 7.
