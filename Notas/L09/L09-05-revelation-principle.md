---
tags: [notes, lecture-09, mechanism-design, revelation-principle]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 22–23; Tadelis (2013) §14.2 pp. 293–294 (Prop. 14.1, eqs. 14.2–14.3, the 'computer program' argument p. 294); MWG Prop. 14.C.2 (pp. 492–493), Prop. 23.C.1 (pp. 870–871), Prop. 23.D.1 (pp. 884–885) as G"
---

# 14.2 · The revelation principle: whatever any game can do, truth-telling can do

> **Claim.** A choice rule is implementable in BNE by **some** mechanism **if and only if** truth-telling
> is a BNE of its direct mechanism (Tadelis Prop. 14.1). The proof is one substitution: a lie in the
> direct mechanism is a particular deviation in the original game, and equilibrium already ruled
> every deviation out. Hence the designer can search only over **direct, truthful** mechanisms, and
> her problem becomes an optimisation: **maximise her objective subject to IC and IR.**
>
> Prev: [[L09-04-direct-mechanisms-ic-ir]] · Next: [[L09-06-dominant-strategies-vcg]] · Map: [[L09-00-map]]

**Notation.** $\Gamma=\langle A_1,\dots,A_n,g\rangle$ an arbitrary mechanism with BNE $s^*$; $\Gamma^*$ the direct
mechanism built from it; $\theta_i'$ a type player $i$ pretends to be; other symbols as in notes 02–04.

---

## 1 · C — the statement (Prop. 14.1, p. 293; slides frame 22)

> **Proposition 14.1 (The Revelation Principle for Bayesian Nash Implementation).** A choice rule
> $f(\cdot)$ is implementable in Bayesian Nash equilibrium if and only if it is truthfully implementable
> in Bayesian Nash equilibrium.

"Implementable" means: there exists **some** mechanism with a BNE delivering $f$ (Def. 14.3).
"Truthfully implementable" means: truth is a BNE of the **direct** mechanism (Def. 14.5).

---

## 2 · C — the proof, every step (Tadelis pp. 293–294)

**(⇐) Truthful ⇒ implementable.** If truth is a BNE of the direct mechanism
$\langle\Theta_1,\dots,\Theta_n,f\rangle$, that direct mechanism is a mechanism (with $A_i=\Theta_i$, $g=f$)
whose BNE delivers $f$. Done by definition.

**(⇒) Implementable ⇒ truthful.** Suppose $\Gamma=\langle A_1,\dots,A_n,g\rangle$ implements $f$ with BNE
$s^*$, so

$$g(s^*(\theta))=f(\theta)\quad\text{for all }\theta\in\Theta. \tag{1}$$

*Step 1 — the BNE condition.* For every $i$ and $\theta_i$ (Def. 14.2):

$$E_{\theta_{-i}}\bigl[v_i(g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i})),\theta_i)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i(g(a_i,s_{-i}^*(\theta_{-i})),\theta_i)\bigm|\theta_i\bigr]\quad\forall a_i\in A_i. \tag{2}$$

This is Tadelis's (14.2).

*Step 2 — a particular deviation.* One way for type $\theta_i$ to deviate is to play the action her
strategy prescribes for **another** type $\theta_i'$, i.e. $a_i=s_i^*(\theta_i')$. Since $s_i^*(\theta_i')\in A_i$,
condition (2) holds for it:

$$E_{\theta_{-i}}\bigl[v_i(g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i})),\theta_i)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i(g(s_i^*(\theta_i'),s_{-i}^*(\theta_{-i})),\theta_i)\bigm|\theta_i\bigr]\quad\forall\theta_i'\in\Theta_i. \tag{3}$$

This is Tadelis's (14.3).

*Step 3 — substitute (1) into (3).* On the left, $g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i}))=g(s^*(\theta_i,\theta_{-i}))=f(\theta_i,\theta_{-i})$.
On the right, $g(s_i^*(\theta_i'),s_{-i}^*(\theta_{-i}))=g(s^*(\theta_i',\theta_{-i}))=f(\theta_i',\theta_{-i})$, by (1) applied at
the state $(\theta_i',\theta_{-i})$. So (3) becomes

$$E_{\theta_{-i}}\bigl[v_i(f(\theta_i,\theta_{-i}),\theta_i)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i(f(\theta_i',\theta_{-i}),\theta_i)\bigm|\theta_i\bigr]\quad\forall\theta_i'\in\Theta_i, \tag{4}$$

which is exactly Def. 14.5's condition (note 04, (2)): $f$ is truthfully implementable. ∎

> **Why it is so short.** The direct mechanism offers player $i$ **fewer** deviations (only
> "pretend to be $\theta_i'$") than the original game (any $a_i\in A_i$). An equilibrium that survives
> every deviation survives the subset. Nothing about the original game's cleverness survives
> except its outcome.

---

## 3 · U — the computer-program intuition (slides frame 22; Tadelis p. 294)

![Two-panel diagram. Left: Tadelis Fig. 14.1, types to actions to outcomes. Right, top row "Indirect Gamma": theta_i goes into the player's own box "program s_i*(.)", which outputs a_i, which goes into g(a). Bottom row "Direct Gamma*": the player sends a report hat-theta_i into a dashed box labelled "designer's computer" that contains s_i*(hat-theta_i), then g, then f(hat-theta). Caption line at the bottom: lying to the program cannot help, s_i* was already a best reply, so truth is a BNE.](figures/L09-revelation-principle.png)
*Figure — right panel: the designer "imports" each player's equilibrium program and runs it on the reports. Source: Tadelis p. 294; slides frame 22.*

1. Some clever mechanism $\Gamma$ implements $f$ with strategies $s_i^*$.
2. Each player could write a **computer program** that computes her equilibrium action $s_i^*(\theta_i)$
   from her type; she types in $\theta_i$ and sends the output.
3. The designer can **run these programs herself**: ask for $\hat\theta_i$, compute $s_i^*(\hat\theta_i)$, then
   $g(s^*(\hat\theta))=f(\hat\theta)$.
4. **Lying to the program cannot help**: $s_i^*$ was already a best response, so feeding it a false
   type is a deviation the player already declined. Truth-telling is an equilibrium of this direct
   mechanism (frame 22).

Tadelis's one-line reason (p. 294): **in equilibrium players are neither wrong nor surprised** — they
know $\Gamma$ implements $f$, so the designer might as well implement it directly.

---

## 4 · Worked — a first-price auction turned into a direct mechanism

(Constructed for this note; the auction numbers are the standard ones of [[../L07/L07-00-map|L07]].)
Two bidders, values i.i.d. $U[0,1]$. In the first-price auction the symmetric BNE is
$s^*(\theta)=\theta/2$. Build $\Gamma^*$: each bidder reports $\hat\theta$; the designer bids $\hat\theta/2$ for her;
the higher bid wins and pays it.

*Bidder's expected payoff from report $\hat\theta$, true value $\theta$, rival truthful.* She wins iff
$\hat\theta/2>\theta_j/2$, i.e. iff $\theta_j<\hat\theta$, which has probability $\hat\theta$; she then pays $\hat\theta/2$:

$$U(\hat\theta;\theta)=\hat\theta\Bigl(\theta-\frac{\hat\theta}{2}\Bigr)=\theta\hat\theta-\frac{\hat\theta^2}{2}. \tag{5}$$

*First-order condition in $\hat\theta$:*

$$\frac{\partial U}{\partial\hat\theta}=\theta-\hat\theta=0\ \Longrightarrow\ \hat\theta=\theta,\qquad\frac{\partial^2U}{\partial\hat\theta^2}=-1<0. \tag{6}$$

Truth is the best reply: at $\theta=0.6$, $U(0.6;0.6)=0.6\cdot0.3=0.18$, while $U(0.5;0.6)=0.5\cdot0.35=0.175$
and $U(0.7;0.6)=0.7\cdot0.25=0.175$. The outcome is the auction's: the higher value wins and pays half
of it. (`direct_fpa_payoff`, [[L09-13-python]] §6.)

---

## 5 · C — why it is so useful (slides frame 23)

The set of possible mechanisms is huge — any action sets, any rules. The revelation principle says
that **without loss of generality** we can look only at direct mechanisms in which players tell the
truth. The designer's problem becomes:

$$\max_{f(\cdot)}\ \text{designer's objective}\quad\text{s.t.}\quad\begin{cases}\text{IC: each type prefers to tell the truth}\\[2pt]\text{IR: each type prefers to participate}\end{cases} \tag{7}$$

**Screening (frame 23).** Instead of searching over all pricing schemes — linear prices, block tariffs,
two-part tariffs, bundles, coupons — the monopolist only chooses a menu $\{(q_L,p_L),(q_H,p_H)\}$
satisfying IC$_L$, IC$_H$, IR$_L$, IR$_H$. Any outcome a fancier scheme could achieve is achieved by the
menu of the two bundles the types end up buying under it.

> **The principle is a search tool, not a prescription.** It does not say real mechanisms should ask
> for types; real ones (auctions, tariffs) are often indirect for practical reasons. It says that to
> find the **best achievable outcome**, one may optimise over truthful direct mechanisms.

---

## 6 · G — the versions in MWG

- **Prop. 14.C.2** (pp. 492–493): the revelation principle for the owner–manager hidden-information model
  — the owner can restrict himself to contracts that ask the manager to announce the state and make
  truth optimal.
- **Prop. 23.C.1** (pp. 870–871): the revelation principle for **dominant-strategy** implementation.
- **Prop. 23.D.1** (pp. 884–885): the version for **Bayesian Nash** implementation — Tadelis's Prop. 14.1.

The principle fails or needs care when the designer cannot commit to $g$ after hearing reports, or
under full implementation (bad equilibria of $\Gamma^*$). **Not examinable.**

---

## Links

- Prev: [[L09-04-direct-mechanisms-ic-ir]] · Next: [[L09-06-dominant-strategies-vcg]].
- The optimisation (7) solved for screening: [[L09-08-screening-private-info]].
- Code: the direct first-price mechanism, [[L09-13-python]] §6.
- Exercises (number and page only): MWG 23.B.4 (p. 918) part (b) — the double auction's direct
  mechanism is truthful (solution in `Listas/lista-reais-lecture-09-solutions.pdf`).
