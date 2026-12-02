---
tags: [notes, lecture-09, formulas, reference, mechanism-design, screening]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf (37 frames); Tadelis (2013) Ch. 14, pp. 288–299; MWG §14.C, §23.B–23.D; Cabral (2017) §6.2–6.3 pp. 130–140; real-list answers (check_I_L09.py)"
---

# Lecture 9 · Formulas — every definition, every result, every number

> Prev: [[L09-10-screening-vs-signaling]] · Next: [[L09-12-pitfalls]] · Map: [[L09-00-map]]

---

## 0 · The exam specification, mapped

**Taught unit**: the specification is the slides' content (frames 4–35) and Tadelis Ch. 14, item by item.

| # | Item (slides / chapter) | Note |
|---|---|---|
| 1 | From playing games to designing them; game theory in reverse (frames 4–5) | [[L09-01-designing-games]] |
| 2 | Players, public alternatives, types, prior, quasilinear payoffs, no outside funds, choice rule (frames 7–11; §14.1.1–14.1.2) | [[L09-02-setup]] |
| 3 | The mechanism game; mechanism; implementation (frames 13–17; Defs. 14.1–14.3) | [[L09-03-mechanisms-implementation]] |
| 4 | Direct revelation mechanism; truthful implementation; IC (frames 20–21; Defs. 14.4–14.5) | [[L09-04-direct-mechanisms-ic-ir]] |
| 5 | The revelation principle with the computer-program intuition (frame 22; Prop. 14.1) | [[L09-05-revelation-principle]] |
| 6 | Why it is useful: max objective s.t. IC and IR; IR (frame 23) | [[L09-05-revelation-principle]] §5, [[L09-04-direct-mechanisms-ic-ir]] §3 |
| 7 | Screening model; complete-information benchmark; two-part tariff; example $(1,1)$, $(2,4)$ (frames 25–27) | [[L09-07-screening-benchmark]] |
| 8 | Private information: constraints, monotonicity, which bind, solution, FOCs (frames 28–31) | [[L09-08-screening-private-info]] §1–3 |
| 9 | Four properties; the trade-off (frame 32) | [[L09-08-screening-private-info]] §4–6 |
| 10 | Screening vs signaling; wrap-up (frames 34–35) | [[L09-10-screening-vs-signaling]] |
| 11 | **Book, beyond the slides:** dominant strategies, Prop. 14.2, VCG, Clarke pivot, Example 14.3 (§14.3) | [[L09-06-dominant-strategies-vcg]] |
| 12 | Applications: versioning, two-part tariffs, quantity discounts, fares (Cabral §6.2–6.3; real list) | [[L09-09-applications]] |
| 13 | Formal side (MWG §14.C, §23.B–23.D) — **G**, named | notes 02 §7, 03 §6, 04 §5, 05 §6, 06 §6, 07 §6, 08 §7 |

---

## 1 · Definitions and results

### 1.1 · Tadelis, numbered

| Item | Statement | Note |
|---|---|---|
| (14.1) (p. 289) | quasilinear payoff $v_i(x,m_i,\theta_i)=u_i(x,\theta_i)+m_i$ | 02 §3 |
| feasibility (p. 290) | $Y=\{(x,m_1,\dots,m_n): x\in X,\ m_i\in\mathbb R,\ \sum_im_i\le0\}$ | 02 §4 |
| choice rule (p. 290) | $f(\theta)=(x(\theta),m_1(\theta),\dots,m_n(\theta))$; decision rule $x(\cdot)$, transfer rule $m(\cdot)$ | 02 §5 |
| Def. 14.1 (p. 291) | mechanism $\Gamma=\langle A_1,\dots,A_n,g\rangle$, $g:A_1\times\dots\times A_n\to Y$; strategies $s_i:\Theta_i\to A_i$ | 03 §2 |
| Def. 14.2 (p. 291) | BNE of $\Gamma$: $E[v_i(g(s_i^*(\theta_i),s_{-i}^*),\theta_i)\mid\theta_i]\ge E[v_i(g(a_i,s_{-i}^*),\theta_i)\mid\theta_i]$ $\forall a_i$ | 03 §3 |
| Def. 14.3 (p. 291) | $\Gamma$ implements $f$ if some BNE has $g(s^*(\theta))=f(\theta)$ $\forall\theta$ | 03 §4 |
| Remark (p. 292) | partial vs full implementation (majority voting) | 03 §5 |
| Def. 14.4 (p. 293) | direct revelation mechanism: $A_i=\Theta_i$, $g=f$ | 04 §1 |
| Def. 14.5 (p. 293) | truthfully implementable: truth is a BNE of the direct mechanism (IC) | 04 §2 |
| **Prop. 14.1** (p. 293) | **revelation principle**: implementable in BNE ⟺ truthfully implementable in BNE | 05 §1–2 |
| (14.2)–(14.3) (pp. 293–294) | the BNE condition; its special case $a_i=s_i^*(\theta_i')$ | 05 §2 |
| Def. 14.6 (p. 295) | dominant strategy equilibrium of $\Gamma$ | 06 §1 |
| Prop. 14.2 (p. 296) | quasilinear: $x$ Pareto optimal ⟺ $x\in\arg\max\sum_iu_i(x,\theta_i)$ | 06 §2 |
| Def. 14.7 (p. 297) | VCG: first-best $x$, $m_i=\sum_{j\ne i}u_j(x(\hat\theta),\hat\theta_j)+h_i(\hat\theta_{-i})$ | 06 §3 |
| Prop. 14.3 (p. 297) | any VCG mechanism is truthfully implementable in dominant strategies | 06 §3 |
| pivotal mechanism (p. 298) | $m_i=\sum_{j\ne i}u_j(x(\hat\theta),\hat\theta_j)-\sum_{j\ne i}u_j(x_{-i}^*(\hat\theta_{-i}),\hat\theta_j)$ | 06 §4 |
| Example 14.3 (pp. 298–299) | pivot for one object = second-price (Vickrey) auction | 06 §5.1 |

### 1.2 · The slides' screening results (frames 25–32)

| Item | Statement | Note |
|---|---|---|
| model | monopolist $p-c(q)$, $c'\ge0$, $c''\ge0$, $c'(0)=0$, $c'(\infty)=\infty$; buyer $\theta q-p$, $\theta\in\{\theta_L,\theta_H\}$ | 07 §1 |
| complete info | $p(\theta)=\theta q(\theta)$ (IR binds), $\theta=c'(q(\theta))$ (efficient) | 07 §2 |
| two-part tariff | pay $c(q)$ plus $F=\theta q(\theta)-c(q(\theta))$ | 07 §3 |
| constraints | IR$_\theta$: $\theta q_\theta-p_\theta\ge0$; IC$_\theta$: $\theta q_\theta-p_\theta\ge\theta q_{\theta'}-p_{\theta'}$ | 04 §2–3, 08 §1 |
| monotonicity | $\theta_H(q_H-q_L)\ge p_H-p_L\ge\theta_L(q_H-q_L)\Rightarrow q_H\ge q_L$ | 04 §4 |
| Proposition | IR$_H$ redundant; IR$_L$, IC$_H$ bind; then IC$_L$ ⟺ $q_H\ge q_L$ | 08 §2 |
| prices | $p_L^*=\theta_Lq_L^*$, $p_H^*=\theta_Hq_H^*-(\theta_H-\theta_L)q_L^*$ | 08 §3 |
| FOCs | $\theta_H=c'(q_H^*)$; $\theta_L-\frac{\alpha_H}{\alpha_L}(\theta_H-\theta_L)=c'(q_L^*)$ | 08 §3 |
| four properties | $\theta_Lq_L^*-p_L^*=0$; $c'(q_L^*)<\theta_L$; rent $(\theta_H-\theta_L)q_L^*>0$; $c'(q_H^*)=\theta_H$ | 08 §4 |
| exclusion (derived) | $q_L^*=0$ iff $\alpha_H\ge\theta_L/\theta_H$ | 08 §6 |

### 1.3 · MWG (G, named)

| Item | Where | Note |
|---|---|---|
| Prop. 14.C.1, 14.C.2 (revelation principle), Lemmas 14.C.1–14.C.4, Prop. 14.C.3 | §14.C, pp. 492–499 | 05 §6, 07 §6, 08 §7 |
| monopolistic screening problem (14.C.10) | pp. 500–501 | 07 §6 |
| Def. 23.B.1–23.B.6, Examples 23.B.3–23.B.7 | §23.B, pp. 858–869 | 02 §7, 03 §6 |
| Prop. 23.C.1 (revelation principle, dominant strategies) | pp. 870–871 | 05 §6 |
| Prop. 23.C.4 (Groves), 23.C.5 (only Groves), 23.C.6 (no budget balance) | pp. 876–881 | 06 §6 |
| Prop. 23.D.1 (revelation principle, BNE) | pp. 884–885 | 05 §6 |

---

## 2 · Every number

### 2.1 · Slides' example: $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$

| Case | Quantities | Prices | Rent | Profit | Note |
|---|---|---|---|---|---|
| Complete information | $q_L=1$, $q_H=2$ | $p_L=1$, $p_H=4$ | 0 | $\tfrac12$ (L), $2$ (H); $\tfrac78$ at $\alpha_H=\tfrac14$ | 07 §4 |
| Fees of the tariff | — | $F_L=\tfrac12$, $F_H=2$ | — | — | 07 §4 |
| H takes L's offer | — | — | $2\cdot1-1=1>0$: not IC | — | 07 §4 |
| Private info, $\alpha_H=\tfrac14$ (illustrative) | $q_L^*=\tfrac23$, $q_H^*=2$ | $p_L^*=\tfrac23$, $p_H^*=\tfrac{10}3$ | $\tfrac23$ | $\tfrac23$ vs $\tfrac78$; surplus $\tfrac56$; DWL $\tfrac1{24}$; expected rent $\tfrac16$ | 08 §5 |
| Private info, $\alpha_H=\tfrac12$ (illustrative) | $q_L^*=0$, $q_H^*=2$ | $p_H^*=4$ | 0 | $1$ vs $\tfrac54$ | 08 §6 |
| Exclusion threshold | $\alpha_H^*=\theta_L/\theta_H=\tfrac12$ | | | | 08 §6 |
| Average prices at $\alpha_H=\tfrac14$ | $1$ (L), $\tfrac53$ (H); increment price $2=\theta_H$ | | | | 09 §5 |

### 2.2 · Mechanisms

| Case | Number | Note |
|---|---|---|
| Second-price, values $(7,4,2)$ | bidder 1 wins, pays 4; payoffs $(3,0,0)$ | 03 §4 |
| Direct first-price mechanism | $U(\hat\theta;\theta)=\hat\theta(\theta-\hat\theta/2)$, max at $\hat\theta=\theta$; $U(0.6;0.6)=0.18>0.175=U(0.5;0.6)=U(0.7;0.6)$ | 05 §4 |
| Vickrey, values $(0.7,0.4,0.2)$ | $m=(-0.4,0,0)$ | 06 §5.1 |
| Clarke project, $\theta=(6,-3,-2)$ | build; $m=(-5,0,0)$; payoffs $(1,-3,-2)$; budget surplus 5; truth weakly dominant (any $\hat\theta_1\ge5$ ties) | 06 §5.2 |

### 2.3 · Applications

| Case | Number | Note |
|---|---|---|
| iMac (Cabral pp. 131–132) | full only \$1.2bn; menu \$1,200/\$500 \$1.3bn; rent \$300; cost \$400: menu \$1.0bn < \$1.1bn full only | 09 §2 |
| NPNG gym (Cabral p. 138) | linear $p=3$, $q=7.5$, profit 22.5; two-part $p=0$, $f=45$ | 07 §5 |
| Cabral 6.10 SpokenWord | \$400/\$50, \$450M; intermediate version \$350M < \$400M | 09 §3 |
| Cabral 6.11 SoS | \$345M; \$375/\$250 \$445M (rent \$75); 300,000 low types: \$280M vs menu \$265M | 09 §3 |
| Cabral 6.14 BlackInk | $a=\tfrac47$ at $\$\tfrac{400}7$, $a=1$ at \$400; $\$\tfrac{3200}7$M $\approx$ \$457.14M | 09 §3 |
| Cabral 6.15 | profits $\tfrac38,\tfrac9{16},\tfrac58$; surplus $\tfrac9{16},\tfrac{45}{64},\tfrac{11}{16}$; menu rent $\tfrac18$; averages $\tfrac7{16}$ vs $\tfrac34$ | 09 §4–5 |
| Muñoz-Garcia 9.8 | business-only beats serving both for $c>\tfrac59$ at the book's numbers | 09 §6 |
| MWG 14.C.7 example | profits $\tfrac{17}{60}>\tfrac{1081}{3840}>\tfrac{1369}{8448}$ | 09 §7 |
| Spence (L08) | $e^*=1.5$ | 10 §1 |

All asserted by `python Notas/L09/check_L09.py` ([[L09-13-python]] + the list's `check_I_L09.py`).

---

## 3 · The four lines to write from memory

$$p_L^*=\theta_Lq_L^*,\qquad p_H^*=\theta_Hq_H^*-(\theta_H-\theta_L)q_L^*,\qquad c'(q_H^*)=\theta_H,\qquad c'(q_L^*)=\theta_L-\frac{\alpha_H}{\alpha_L}(\theta_H-\theta_L).$$
