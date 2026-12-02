---
tags: [notes, lecture-09, pitfalls, true-false, self-test, mechanism-design, screening]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf; Tadelis (2013) Ch. 14 pp. 288–299; Cabral (2017) §6.2–6.3; rules/00_estilo_avaliacao.md (True/False style)"
---

# Lecture 9 · Pitfalls and an original True/False self-test

> Prev: [[L09-11-formulas]] · Next: [[L09-13-python]] · Map: [[L09-00-map]]

---

## Part I — the confusions this material produces

### 1 · "The revelation principle says real mechanisms should ask people their types"

**It is a statement about what is achievable, not about how to run things.** It says any outcome some
mechanism implements is also implemented truthfully by the direct one, so the **search** for the best
outcome can be restricted to truthful direct mechanisms. Real mechanisms (first-price auctions, tariffs)
stay indirect for practical reasons; the first-price auction and its direct twin (note 05 §4) produce the
same outcome. → [[L09-05-revelation-principle]] §5.

### 2 · "Implementation means every equilibrium gives $f$"

**Tadelis's Def. 14.3 asks for one.** That is partial implementation. Majority voting implements the
majority rule through its truthful equilibrium, although "everyone votes $b$" is also an equilibrium
(p. 292). → [[L09-03-mechanisms-implementation]] §5.

### 3 · "Both IR constraints bind" / "IC$_L$ binds"

**Only IR$_L$ and IC$_H$ bind.** IR$_H$ is implied by IC$_H$ and IR$_L$ (the high type can always mimic); IC$_L$
is slack whenever $q_H>q_L$. At $\alpha_H=\tfrac14$: IR$_H$ slack by $\tfrac23$ (the rent), IC$_L$ slack by $\tfrac43$.
Imposing IR$_H$ as binding gives $p_H=4$ and the high type would buy the low item. →
[[L09-08-screening-private-info]] §2, §5.

### 4 · "No distortion at the top means the high type gets nothing"

**It concerns quantity, not surplus.** The high type buys the efficient $q_H^*$ ($c'(q_H^*)=\theta_H$) **and** keeps
the rent $(\theta_H-\theta_L)q_L^*$. It is the **low** type who gets zero surplus — and a distorted quantity. →
[[L09-08-screening-private-info]] §4.

### 5 · "The seller distorts the low quantity because selling to the low type is unprofitable"

**Each low unit is profitable on its own; it is the rent it creates that costs.** At the efficient $q_L$
the seller earns $\theta_L-c'(q_L)=0$ on the marginal low unit but pays $\Delta$ more rent to the high type, with
odds $\alpha_H/\alpha_L$. The FOC (7) balances the two; exclusion happens only when the rent cost exceeds the
**whole** low-type value at $q=0$. → [[L09-08-screening-private-info]] §3, §6.

### 6 · "Screening always produces quantity discounts"

**Not in the slides' linear-value model.** At $\alpha_H=\tfrac14$ the low item costs 1 per unit and the high item
$\tfrac53$ per unit; only the increment is priced at $\theta_H=2$. Quantity discounts appear with downward-sloping
demands (Cabral 6.15: average $\tfrac7{16}$ for the big buyer vs $\tfrac34$). → [[L09-09-applications]] §5.

### 7 · "Finer screening raises total surplus because it raises output"

**It raises profit, not necessarily surplus.** In Cabral 6.15, going from one two-part tariff to the menu
raises profit ($\tfrac9{16}\to\tfrac58$) but lowers total surplus ($\tfrac{45}{64}\to\tfrac{11}{16}$): the low type's marginal price
rises from $\tfrac14$ to $\tfrac12$. Cabral's own part (d) gets this wrong. → [[L09-09-applications]] §4.

### 8 · "VCG is the answer to every design problem"

**It buys dominant-strategy truth-telling and efficiency, and pays with the budget.** In the Clarke
project the designer collects 5 she cannot return (MWG Prop. 23.C.6: no efficient dominant-strategy
mechanism is balanced in general). It also maximises **surplus**, not the designer's revenue — a
monopolist does not use VCG. → [[L09-06-dominant-strategies-vcg]] §5.2, §6.

### 9 · "Truth-telling in VCG is strictly dominant"

**Weakly.** In the Clarke project, any report $\hat\theta_1\ge5$ gives player 1 the same payoff as the truth; in the
second-price auction any winning bid gives the same payoff. Truth is **a** best reply to every profile,
not the unique one. → [[L09-06-dominant-strategies-vcg]] §5.

### 10 · "Screening and signaling are the same game read twice"

**Timing and solution concept differ.** Signaling: the informed move first, PBE, many equilibria (the
off-path beliefs), wasteful signal, the **low** type's mimicking constraint binds. Screening: the uninformed
move first, an optimisation, one solution, the **high** type's mimicking constraint binds. →
[[L09-10-screening-vs-signaling]] §1.

### 11 · "Budget feasibility means transfers sum to zero"

**It means $\sum_im_i\le0$.** The designer may keep money (the auction seller does). Exact balance is a
stronger, separate property. → [[L09-02-setup]] §4.

---

## Part II — original True/False self-test

Scoring as in `rules/00_estilo_avaliacao.md`: score $=\max\{0,\ \text{correct}-\text{wrong}/2\}\times$ item value;
blanks are not wrong. **[E]** easy · **[M]** medium · **[P]** hard.

### Block A — mechanisms, implementation, the revelation principle

**1.** A mechanism is a Bayesian game whose action sets and outcome function are chosen by the designer.
**[E]**
**T.** Def. 14.1: $\Gamma=\langle A_1,\dots,A_n,g\rangle$; with the common prior and payoffs $v_i(g(s),\theta_i)$ it is a
Bayesian game (Tadelis p. 291).

**2.** A mechanism implements $f$ only if every Bayesian Nash equilibrium of the mechanism yields
$f(\theta)$ in every state. **[E]**
**F.** Def. 14.3 needs **some** BNE with $g(s^*(\theta))=f(\theta)$ for all $\theta$ (partial implementation); other
equilibria may exist, as in majority voting.

**3.** The revelation principle implies that if no direct mechanism makes truth-telling a BNE for $f$,
then no mechanism implements $f$ in BNE. **[M]**
**T.** That is the contrapositive of "implementable ⇒ truthfully implementable" (Prop. 14.1).

**4.** The proof of the revelation principle uses the fact that a lie in the direct mechanism corresponds
to a deviation available in the original mechanism. **[M]**
**T.** Reporting $\theta_i'$ makes the designer play $s_i^*(\theta_i')\in A_i$, a deviation already ruled out by (14.2);
substituting $g(s^*(\cdot))=f(\cdot)$ gives truthful IC.

**5.** In a direct revelation mechanism the action set of each player is her type set. **[E]**
**T.** Def. 14.4: $A_i=\Theta_i$ and $g=f$.

**6.** With quasilinear payoffs, transfers between players can change which alternative is Pareto
optimal. **[M]**
**F.** Prop. 14.2: $x$ is Pareto optimal iff it maximises $\sum_iu_i(x,\theta_i)$; transfers are a wash and only
redistribute.

**7.** In a VCG mechanism the function $h_i(\hat\theta_{-i})$ can be chosen to depend on player $i$'s own report
without affecting incentives. **[M]**
**F.** $h_i$ must depend only on $\hat\theta_{-i}$; if it moved with $\hat\theta_i$ it would enter $i$'s maximisation (5) and
could break truth-telling.

**8.** The Clarke pivotal mechanism for a single indivisible object is the second-price sealed-bid
auction. **[E]**
**T.** Example 14.3: only the winner is pivotal, and she pays the externality $\max_{j\ne i^*}\hat\theta_j$.

**9.** In the public project with net values $(6,-3,-2)$ and the Clarke tax, every player pays a positive
tax. **[M]**
**F.** Only player 1 is pivotal (without her the sum is $-5<0$); she pays 5. Players 2 and 3 do not change
the decision and pay 0.

**10.** VCG mechanisms always satisfy budget balance. **[P]**
**F.** They are feasible here ($\sum m_i=-5\le0$) but not balanced; MWG Prop. 23.C.6 shows efficiency, dominant
strategies and balance are generally incompatible.

### Block B — screening

**11.** Under complete information the monopolist sells each type the efficient quantity. **[E]**
**T.** With IR binding ($p=\theta q$), profit equals total surplus $\theta q-c(q)$, maximised at $\theta=c'(q)$ (frame 26).

**12.** With $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$, the complete-information menu $\{(1,1),(2,4)\}$ is incentive
compatible. **[E]**
**F.** The high type gets $2\cdot1-1=1$ from $(1,1)$ and $0$ from $(2,4)$: IC$_H$ fails (frame 27).

**13.** Adding IC$_H$ and IC$_L$ shows that any incentive-compatible menu has $q_H\ge q_L$. **[M]**
**T.** $\theta_H(q_H-q_L)\ge p_H-p_L\ge\theta_L(q_H-q_L)$, so $(\theta_H-\theta_L)(q_H-q_L)\ge0$ (frame 29).

**14.** At the optimal menu the high type's participation constraint binds. **[E]**
**F.** IR$_H$ is redundant and slack by the rent $(\theta_H-\theta_L)q_L^*$ whenever $q_L^*>0$.

**15.** If IR$_L$ were slack at a candidate menu, raising both prices by the same small amount would raise
profit without violating any constraint. **[M]**
**T.** Both IC constraints compare items whose prices rise equally; IR$_L$ survives for small $\varepsilon$; IR$_H$
follows from IC$_H$ and IR$_L$ (frame 30).

**16.** The high type's quantity is distorted upward to make the high item less attractive to the low
type. **[M]**
**F.** No distortion at the top: $c'(q_H^*)=\theta_H$. The distortion is downward, on the low type, to make the
low item less attractive to the high type.

**17.** The information rent of the high type is $(\theta_H-\theta_L)q_L^*$, so it falls when the low type's quantity
is cut. **[E]**
**T.** From binding IC$_H$, $\theta_Hq_H^*-p_H^*=(\theta_H-\theta_L)q_L^*$; cutting $q_L$ is exactly how the seller reduces it.

**18.** With $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$ and $\alpha_H=\tfrac14$, the optimal low quantity is $\tfrac23$ and the
expected profit is $\tfrac23$. **[M]**
**T.** (7): $1-\tfrac13\cdot1=\tfrac23$; profit $\tfrac14(\tfrac{10}3-2)+\tfrac34(\tfrac23-\tfrac29)=\tfrac13+\tfrac13=\tfrac23$.

**19.** In the same example, the gap between complete-information and private-information profit is
entirely deadweight loss. **[P]**
**F.** The gap $\tfrac78-\tfrac23=\tfrac5{24}$ splits into the expected rent $\tfrac16$ (a transfer to buyers) and the deadweight
loss $\tfrac1{24}$.

**20.** A larger share of high types makes the seller distort the low type's quantity more. **[M]**
**T.** The rent cost in (7) is weighted by $\alpha_H/\alpha_L$, which rises with $\alpha_H$; $q_L^*$ falls, reaching 0 at
$\alpha_H=\theta_L/\theta_H$.

**21.** With $\theta_L=1$, $\theta_H=2$ and $\alpha_H=\tfrac12$ the monopolist serves only the high type and leaves her a
positive rent. **[P]**
**F.** She serves only the high type, $(q_H,p_H)=(2,4)$, but with $q_L^*=0$ the rent $(\theta_H-\theta_L)\cdot0$ is zero: full
extraction.

### Block C — applications and comparison

**22.** In Cabral's iMac example, the full version's price is set by the high type's incentive constraint
and the stripped version's by the low type's participation constraint. **[E]**
**T.** $1500-p_F\ge800-500$ gives $p_F=1200$; $p_S\le500$ gives $p_S=500$ (pp. 132–133).

**23.** A scaled-down version that is worthless to high-value buyers lets the seller serve low-value buyers
without leaving any information rent. **[M]**
**T.** IC$_H$ reads $v_H^{full}-p_F\ge0-p_S$, slack at $p_F=v_H^{full}$: SpokenWord sells at \$400 and \$50 with no rent
(Cabral 6.10).

**24.** In the optimal menu of two-part tariffs, the high-demand type pays a marginal price equal to
marginal cost. **[E]**
**T.** Cabral p. 139: $p_2=c$ (no distortion at the top); the low-demand type pays $p_1>c$.

**25.** Moving from a single two-part tariff to a menu of two-part tariffs always raises total surplus.
**[P]**
**F.** Cabral 6.15: surplus falls from $\tfrac{45}{64}$ to $\tfrac{11}{16}$ while profit rises from $\tfrac9{16}$ to $\tfrac58$.

**26.** In signaling the uninformed party moves first; in screening the informed party moves first.
**[E]**
**F.** The reverse (frame 34): the worker (informed) signals; the monopolist (uninformed) screens.

**27.** Screening problems typically have a continuum of equilibria supported by off-path beliefs, like
signaling games. **[M]**
**F.** Screening is solved as an optimisation subject to IC and IR, with a unique optimal menu; beliefs off
the path play no role (frame 34).
