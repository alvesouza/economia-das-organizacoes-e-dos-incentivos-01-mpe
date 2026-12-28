---
tags: [theory, concept]
date: 2026-12-05
---

# Mechanism design

Mechanism design is game theory in reverse: instead of solving a given game, a designer chooses
the rules (who can say or do what, and what outcome and payments follow) so that the equilibrium of
the resulting Bayesian game delivers an outcome she wants, even though only the players know their
types. The tools answer "can this allocation rule be achieved when people may lie?", "what payments
make honesty optimal?", "can we reach efficiency without losing money?". Reach for this note when a
statement mentions a "direct (revelation) mechanism", "truth-telling", "incentive compatible", a
"choice rule" or "social choice function", the Vickrey–Clarke–Groves or Clarke ("pivotal") mechanism,
"budget balance", or asks whether some rule "can be implemented".

**Prerequisites:** [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|maximizing over a finite set]] ·
[[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequalities]] ·
[[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]] ·
[[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] ·
[[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]] ·
[[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|Pareto efficiency]] ·
[[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]] ·
[[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price auction]] ·
[[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|C25 · IC constraints]].

**Lecture notes:** [[Notas/L09/L09-01-designing-games|L09 · designing games]] ·
[[Notas/L09/L09-02-setup|L09 · setup]] ·
[[Notas/L09/L09-03-mechanisms-implementation|L09 · mechanisms and implementation]] ·
[[Notas/L09/L09-04-direct-mechanisms-ic-ir|L09 · direct mechanisms, IC and IR]] ·
[[Notas/L09/L09-05-revelation-principle|L09 · revelation principle]] ·
[[Notas/L09/L09-06-dominant-strategies-vcg|L09 · dominant strategies and VCG]] ·
[[Notas/L09/L09-11-formulas|L09 · formulas]].

**Books:** slides `Aula/Lecture09.pdf` (frames 4–23) · Tadelis (2013) Ch. 14 "Mechanism Design",
pp. 288–299: §14.1 (p. 288), §14.2 "The Revelation Principle" (p. 292), §14.3 "Dominant Strategies
and Vickrey-Clarke-Groves Mechanisms" (p. 295) · Gibbons (1992) §3.3 "The Revelation Principle",
p. 164 · MWG Ch. 23 "Incentives and Mechanism Design" (from p. 857): §23.B–23.D (Groves
mechanisms and the budget, Props. 23.C.4–23.C.6, pp. 876–881; Bayesian implementation from p. 883)
and §23.E (participation constraints and the Myerson–Satterthwaite theorem).

**Notation** (as in [[Notas/L09/L09-02-setup|L09 · setup]]). Players $i\in N=\{1,\dots,n\}$; public
alternatives $x\in X$; types $\theta_i\in\Theta_i$, profile $\theta=(\theta_i,\theta_{-i})$ drawn from a common prior;
**quasilinear** payoffs $v_i=u_i(x,\theta_i)+m_i$, with $m_i$ a money transfer **to** $i$ ($m_i<0$ is a payment).
Feasibility without outside funds: $\sum_im_i\le0$; **budget balance**: $\sum_im_i=0$. A **choice rule**
$f(\theta)=(x(\theta),m_1(\theta),\dots,m_n(\theta))$. A report (announcement) is $\hat\theta_i$, possibly false.

## Mechanisms and the revelation principle

### Statement

A **mechanism** $\Gamma=\langle A_1,\dots,A_n,g\rangle$ gives each player an action set $A_i$ and an outcome
function $g:A_1\times\dots\times A_n\to X\times\mathbb R^n$ (Tadelis Def. 14.1, p. 291). Together with the types it
is a Bayesian game ([[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|C20 · type-contingent strategies]]);
a strategy is $s_i:\Theta_i\to A_i$. $\Gamma$ **implements** $f$ in Bayesian Nash equilibrium if some BNE $s^*$ has
$g(s^*(\theta))=f(\theta)$ for every $\theta$ (Def. 14.3).

A **direct revelation mechanism** has $A_i=\Theta_i$ and $g=f$: each player reports a type, the designer
applies $f$ to the reports (Def. 14.4).

**Revelation principle** (Tadelis Prop. 14.1, p. 293). $f$ is implementable in BNE by some mechanism
if and only if truth-telling is a BNE of its direct mechanism. The same holds with "dominant
strategies" in place of "BNE" (MWG Prop. 23.C.1).

### Intuition

Any clever mechanism can be simulated by a designer who asks for types and then plays, on each
player's behalf, the action that type would have chosen. Lying to this "computer program" amounts
to taking another type's equilibrium action, a deviation the player already rejected in the original
game. So the designer loses nothing by restricting attention to honest, direct mechanisms, and her
search over all possible games becomes a maximization subject to incentive constraints.

### Derivation

**($\Leftarrow$) Truthful implies implementable.** If truth is a BNE of the direct mechanism, the direct
mechanism itself is a mechanism ($A_i=\Theta_i$, $g=f$) whose BNE yields $f$. Done.

**($\Rightarrow$) Implementable implies truthful.** Let $\Gamma$ implement $f$ with BNE $s^*$:

$$g\bigl(s^*(\theta)\bigr)=f(\theta)\qquad\text{for all }\theta. \tag{1}$$

*Step 1 (the BNE condition).* For every $i$, every $\theta_i$ and every $a_i\in A_i$:

$$E_{\theta_{-i}}\bigl[v_i\bigl(g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[v_i\bigl(g(a_i,s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]. \tag{2}$$

*Step 2 (a particular deviation).* Pick $a_i=s_i^*(\theta_i')$ for some other type $\theta_i'$; it is an element of $A_i$, so
(2) applies:

$$E\bigl[v_i\bigl(g(s_i^*(\theta_i),s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]\ \ge\ E\bigl[v_i\bigl(g(s_i^*(\theta_i'),s_{-i}^*(\theta_{-i})),\theta_i\bigr)\bigm|\theta_i\bigr]. \tag{3}$$

*Step 3 (substitute (1)).* The left argument is $g(s^*(\theta_i,\theta_{-i}))=f(\theta_i,\theta_{-i})$; the right is
$g(s^*(\theta_i',\theta_{-i}))=f(\theta_i',\theta_{-i})$, by (1) at the profile $(\theta_i',\theta_{-i})$. So

$$E\bigl[v_i\bigl(f(\theta_i,\theta_{-i}),\theta_i\bigr)\bigm|\theta_i\bigr]\ \ge\ E\bigl[v_i\bigl(f(\theta_i',\theta_{-i}),\theta_i\bigr)\bigm|\theta_i\bigr]\quad\text{for all }\theta_i' ,$$

which says that reporting $\theta_i$ truthfully is a best reply when the others report truthfully: truth is a
BNE of the direct mechanism. $\blacksquare$

**The designer's problem after the principle** (slides frame 23):

$$\max_{f(\cdot)}\ \text{objective}\quad\text{s.t.}\quad\text{IC (truth is optimal for every type)},\quad\text{IR (participation is optimal for every type)}.$$

Monopoly screening is exactly this program with one player
([[Listas/theory/concepts/C25-screening#Which constraints bind|C25 · which constraints bind]]).

### Generic illustration

**An indirect mechanism made direct** (constructed). Two neighbors decide on a shared project costing
4. Each values it at $\theta_i\in\{1,3\}$. Indirect rule $\Gamma$: each says Yes or No; the project is built iff both
say Yes, and then each pays 2.

*Equilibrium of $\Gamma$.* Type 3: if the other says Yes, Yes gives $3-2=1$ and No gives $0$; if the other says
No, both give $0$. So Yes is weakly dominant. Type 1: if the other says Yes, Yes gives $1-2=-1<0$; otherwise
both give $0$. So No is weakly dominant. $s^*(3)=\text{Yes}$, $s^*(1)=\text{No}$.

*The direct mechanism.* Ask each neighbor $\hat\theta_i\in\{1,3\}$, translate with $s^*$, apply $g$: build iff both
report 3, each paying 2. The implemented rule is $f(\theta)=$ "build iff $\theta_1=\theta_2=3$, each pays 2". A type 3
who reports 1 is treated as saying No, a choice she already found weakly worse; a type 1 who reports
3 is treated as saying Yes, also weakly worse. Truth is (weakly) dominant in the direct mechanism,
as the principle predicts.

**A menu is a direct mechanism.** The optimal menu of
[[Listas/theory/concepts/C25-screening#Which constraints bind|C25]], $\{(1.5,\,3),\ (3,\,7.5)\}$ for
$\theta_L=2$, $\theta_H=3$, is the direct mechanism "report $\hat\theta$, receive $(q(\hat\theta),p(\hat\theta))$". Truth for the high type:
$3(3)-7.5=1.5\ge3(1.5)-3=1.5$; for the low type: $2(1.5)-3=0\ge2(3)-7.5=-1.5$.

### Recognize it when

- "Construct the direct revelation mechanism associated with…", "by the revelation principle, without
  loss of generality…".
- A statement describes an indirect game (bids, votes, menus) and asks what rule it implements.
- A designer's problem must be written as a maximization.

### Common mistakes

- Reading the principle as "real mechanisms ask for types". It is a search tool; real mechanisms are
  often indirect.
- Thinking the direct mechanism's truth-telling equilibrium is necessarily unique; the principle is
  about **an** equilibrium (partial implementation).
- Forgetting that the direct mechanism uses the original equilibrium strategies $s^*$; a different
  translation does not inherit incentive compatibility.

## Truthful implementation

### Statement

$f$ is **truthfully implementable in BNE** (Bayesian incentive compatible, BIC) if for all $i$, $\theta_i$, $\hat\theta_i$
(Tadelis Def. 14.5, p. 293):

$$E_{\theta_{-i}}\bigl[u_i\bigl(x(\theta_i,\theta_{-i}),\theta_i\bigr)+m_i(\theta_i,\theta_{-i})\bigm|\theta_i\bigr]\ \ge\ E_{\theta_{-i}}\bigl[u_i\bigl(x(\hat\theta_i,\theta_{-i}),\theta_i\bigr)+m_i(\hat\theta_i,\theta_{-i})\bigm|\theta_i\bigr].$$

It is **truthfully implementable in dominant strategies** (DSIC) if, for all $i$, $\theta_i$, $\hat\theta_i$ and **every**
profile of others' reports $\hat\theta_{-i}$ (Def. 14.6):

$$u_i\bigl(x(\theta_i,\hat\theta_{-i}),\theta_i\bigr)+m_i(\theta_i,\hat\theta_{-i})\ \ge\ u_i\bigl(x(\hat\theta_i,\hat\theta_{-i}),\theta_i\bigr)+m_i(\hat\theta_i,\hat\theta_{-i}).$$

**IR** (interim): $E[v_i(f(\theta_i,\theta_{-i}),\theta_i)\mid\theta_i]\ge\bar u_i(\theta_i)$ for every type.

### Intuition

Each inequality is one potential lie: "type $\theta_i$ claiming to be $\hat\theta_i$". The rule is
implementable exactly when no lie pays. BIC asks this on average over the others' types, assuming
they are honest; DSIC asks it against anything the others might report, which is more demanding but
frees players from knowing the prior or trusting the others.

### Derivation

**Checking a rule, the recipe.**

1. List each player's types and each possible false report.
2. For DSIC: for each profile of others' reports, compute the payoff from truth and from each lie
   (a finite comparison, [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02]]).
   One profile where a lie pays strictly is enough to break DSIC.
3. For BIC: weight those payoffs by the probabilities of the others' types
   ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]) and compare
   expectations.
4. DSIC implies BIC: if truth is best against every $\hat\theta_{-i}$, it is best against the honest ones, and an
   average of inequalities that each hold also holds.

**Why money is needed.** Without transfers, player $i$ reports to get the $x$ that maximizes her own
$u_i$; if that differs from what the rule picks at her true type, she lies. A transfer that moves with
her report can offset the gain from lying; the next section builds one that does so for every rule
that maximizes total surplus.

### Generic illustration

**A rule that invites free riding** (constructed). Same project (cost 4, values $\theta_i\in\{1,3\}$, prior
$\Pr(\theta_j=3)=r\in(0,1)$). Rule: build iff $\hat\theta_1+\hat\theta_2\ge4$; if built, each pays in proportion to her report,
$4\hat\theta_i/(\hat\theta_1+\hat\theta_2)$. The decision is efficient (build iff total value covers the cost).

| Report profile | Built? | Payments |
|---|---|---|
| $(1,1)$ | no ($2<4$) | — |
| $(1,3)$ or $(3,1)$ | yes ($4\ge4$) | reporter of 1 pays $1$, reporter of 3 pays $3$ |
| $(3,3)$ | yes ($6\ge4$) | $2$ each |

*True type 3, other reports 3.* Truth: built, pays 2, payoff $3-2=1$. Lie (report 1): profile $(1,3)$, built,
pays 1, payoff $3-1=2>1$. **A lie pays: not DSIC.**

*True type 3, other reports 1.* Truth: built, pays 3, payoff $0$. Lie: not built, payoff $0$. Tie.

*True type 1.* Against 3: truth gives $1-1=0$; lie gives $1-2=-1$. Against 1: truth gives $0$; lie gives $1-3=-2$.
Truth is best.

*BIC for type 3.* Truth: $r(1)+(1-r)(0)=r$. Lie: $r(2)+(1-r)(0)=2r$. Since $r>0$, $2r>r$: **not BIC either**.
The high type understates to shift the cost onto her neighbor.

### Recognize it when

- "Is truth-telling a dominant strategy?", "is the mechanism incentive compatible?", "will player $i$
  report truthfully if the others do?".
- Payments or outcomes that depend on a player's own report in a way she could exploit (cost shares
  proportional to stated value, prices equal to own bid).

### Common mistakes

- Checking DSIC only against truthful opponents; that is BIC.
- Checking only "upward" or only "downward" lies.
- Concluding DSIC from one profile where truth is optimal; it must hold at **every** profile of
  others' reports.
- Forgetting IR: a rule can be IC yet leave some type worse off than not participating.

## VCG and the pivot mechanism

### Statement

With quasilinear payoffs, $x$ is Pareto optimal iff it maximizes $\sum_iu_i(x,\theta_i)$ (Tadelis Prop. 14.2,
p. 296). The **first-best decision rule** is $x^*(\theta)\in\arg\max_{x\in X}\sum_iu_i(x,\theta_i)$.

**VCG (Groves) mechanism** (Def. 14.7, p. 297): decide $x^*(\hat\theta)$ and pay

$$m_i(\hat\theta)=\sum_{j\ne i}u_j\bigl(x^*(\hat\theta),\hat\theta_j\bigr)+h_i(\hat\theta_{-i}),$$

with $h_i$ any function of the **others'** reports. **Prop. 14.3:** truth-telling is a (weakly) dominant
strategy in every VCG mechanism.

**Clarke pivot mechanism** (p. 298): $h_i(\hat\theta_{-i})=-\max_{x\in X}\sum_{j\ne i}u_j(x,\hat\theta_j)$, so

$$m_i(\hat\theta)=\underbrace{\sum_{j\ne i}u_j\bigl(x^*(\hat\theta),\hat\theta_j\bigr)}_{\text{others' welfare with }i}-\underbrace{\sum_{j\ne i}u_j\bigl(x^*_{-i}(\hat\theta_{-i}),\hat\theta_j\bigr)}_{\text{others' welfare without }i}\ \le\ 0 :$$

player $i$ pays the harm her presence imposes on the others; she pays nothing unless she is
**pivotal** (changes the decision). For one object it is the second-price auction (Example 14.3).

### Intuition

A Groves transfer pays each player the others' reported welfare. Her payoff then becomes total
welfare (with her true value and the others' reports), plus a term she cannot affect. Maximizing
total welfare is exactly what the mechanism does when she tells the truth, so lying can only make
the mechanism choose a worse alternative from her own point of view. The Clarke choice of $h_i$ makes
each payment the externality she imposes.

### Derivation

**Step 1 (her objective).** Player $i$ with true $\theta_i$ faces arbitrary reports $\hat\theta_{-i}$. Reporting $\hat\theta_i$ gives

$$u_i\bigl(x^*(\hat\theta_i,\hat\theta_{-i}),\theta_i\bigr)+\sum_{j\ne i}u_j\bigl(x^*(\hat\theta_i,\hat\theta_{-i}),\hat\theta_j\bigr)+h_i(\hat\theta_{-i}).$$

**Step 2 (drop the constant).** $h_i(\hat\theta_{-i})$ does not depend on $\hat\theta_i$; it shifts every option equally and does
not affect the comparison.

**Step 3 (bound every report).** Define $S(x)=u_i(x,\theta_i)+\sum_{j\ne i}u_j(x,\hat\theta_j)$. Whatever she reports, the
mechanism picks **some** $x\in X$, so her payoff (minus $h_i$) is $S(x^*(\hat\theta_i,\hat\theta_{-i}))\le\max_{x\in X}S(x)$, since
nothing exceeds the maximum.

**Step 4 (truth attains the bound).** Reporting $\hat\theta_i=\theta_i$ makes the mechanism choose
$x^*(\theta_i,\hat\theta_{-i})\in\arg\max_x[u_i(x,\theta_i)+\sum_{j\ne i}u_j(x,\hat\theta_j)]=\arg\max_xS(x)$ by the definition of $x^*$. So truth
gives exactly $\max_xS(x)$.

**Step 5 (dominance).** Steps 3–4 hold for **every** $\hat\theta_{-i}$, true or not: truth is a best report against
every profile of others' reports, i.e. weakly dominant
([[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]]). It is only **weakly**
dominant: any lie that leads to the same decision (or to another maximizer of $S$) ties with truth.
$\blacksquare$

**Step 6 (pivot payments are non-positive).** $x^*_{-i}(\hat\theta_{-i})$ maximizes $\sum_{j\ne i}u_j(\cdot,\hat\theta_j)$ over $X$, and
$x^*(\hat\theta)$ is one element of $X$, so $\sum_{j\ne i}u_j(x^*(\hat\theta),\hat\theta_j)\le\sum_{j\ne i}u_j(x^*_{-i},\hat\theta_j)$: $m_i\le0$. Two cases
([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · cases]]): if $x^*(\hat\theta)$ also
maximizes the others' welfare, $m_i=0$ (not pivotal); otherwise $m_i<0$.

**Step 7 (one object = second-price auction).** $u_i=\theta_ix_i$, $\sum_ix_i=1$. The first best gives the object to
the highest report. A loser is not pivotal ($m_i=0$). For the winner $i^*$: with her, the others get $0$;
without her, the object goes to the highest other report, worth $\max_{j\ne i^*}\hat\theta_j$. So
$m_{i^*}=0-\max_{j\ne i^*}\hat\theta_j$: she pays the second-highest report
([[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|C21 · second-price auction]]).

### Generic illustration

**Public project, pivot mechanism** (constructed). Three players, net values (value minus assigned
cost share) $\theta=(2,\ 3,\ -4)$; $u_i(\text{build})=\theta_i$, $u_i(\text{not})=0$. Build iff $\sum_i\hat\theta_i\ge0$. All truthful: $2+3-4=1\ge0$,
**build**.

| $i$ | Others' welfare at "build" | Others' best without $i$ | $m_i$ | Payoff $\theta_i+m_i$ |
|---|---|---|---|---|
| 1 | $3-4=-1$ | $\max(-1,0)=0$ (not build) | $-1-0=-1$ | $2-1=1$ |
| 2 | $2-4=-2$ | $\max(-2,0)=0$ (not build) | $-2-0=-2$ | $3-2=1$ |
| 3 | $2+3=5$ | $\max(5,0)=5$ (build) | $5-5=0$ | $-4$ |

Players 1 and 2 are pivotal; player 3 is not.

*Truth check for player 2* (true value 3, others report $2,-4$). Report $\hat\theta_2$: build iff $\hat\theta_2-2\ge0$, i.e.
$\hat\theta_2\ge2$. If built, she pays $2$ (the others' loss, independent of her report) and gets $3-2=1$; if
not, $0$. Truth ($3\ge2$) gives $1$, the maximum; every report $\ge2$ ties: weak dominance.

*Truth check for player 3* (true $-4$, others $2,3$). Reporting below $-5$ stops the project; then she is
pivotal and pays $5-0=5$: payoff $0-5=-5<-4$. Truth is best.

### Recognize it when

- "Vickrey–Clarke–Groves", "Groves mechanism", "Clarke tax", "pivotal mechanism", "each agent pays
  the externality".
- A public decision with money transfers and a request for a truthful mechanism.
- "Show that the second-price auction is a special case of…".

### Common mistakes

- Paying $i$ her **own** value instead of the others' values.
- Letting $h_i$ depend on $i$'s own report; that breaks the proof at Step 2.
- Computing "others' welfare without $i$" at the decision taken **with** $i$; it must be the decision
  that would be optimal for the others alone.
- Claiming truth is strictly dominant; it is weakly dominant.
- Concluding that VCG is individually rational: player 3 above ends with $-4<0$.

## Budget balance and impossibility

### Statement

A mechanism is **feasible** (no outside funds) if $\sum_im_i(\hat\theta)\le0$ and **budget balanced** if
$\sum_im_i(\hat\theta)=0$ for every profile.

1. The pivot mechanism is feasible but typically runs a **surplus** ($\sum_im_i<0$) that cannot be returned
   to the players without breaking incentives (except through functions of the others' reports).
2. **Green–Laffont / Groves:** when types are rich enough, the Groves mechanisms are the **only** ones that
   implement the first best in dominant strategies, and none of them is budget balanced in general
   (MWG Props. 23.C.5–23.C.6, pp. 878–881).
3. Giving up dominance helps: the Bayesian "expected externality" mechanism achieves efficiency, BIC
   and budget balance, but may violate IR (MWG §23.D, from p. 883).
4. **Myerson–Satterthwaite** (MWG §23.E). In bilateral trade with independent private values (seller's
   value $s$, buyer's value $b$, each with a positive density on an interval, the intervals overlapping so that
   trade is efficient for some draws and not for others), **no** mechanism is simultaneously Bayesian
   incentive compatible, interim individually rational, ex post efficient, and budget balanced
   (without an outside subsidy).

### Intuition

To make each player internalize everyone else's welfare, VCG pays each one the others' welfare, so
money is handed out several times over and has to be clawed back through the $h_i$, which may depend
only on others' reports. Getting the claw-back to sum exactly to zero is generally impossible. In
bilateral trade the tension is starkest: efficiency needs each side to capture the whole gain from
trade, which costs more than the gain itself, and participation prevents charging for it up front.

### Derivation

**Step 1 (the Groves budget).** Sum the transfers:

$$\sum_im_i(\hat\theta)=\sum_i\sum_{j\ne i}u_j\bigl(x^*(\hat\theta),\hat\theta_j\bigr)+\sum_ih_i(\hat\theta_{-i}).$$

Each $u_j$ appears once for every $i\ne j$, i.e. $n-1$ times, so with $W(\hat\theta)\equiv\sum_ju_j(x^*(\hat\theta),\hat\theta_j)$ (maximal total
welfare at the reports):

$$\sum_im_i(\hat\theta)=(n-1)\,W(\hat\theta)+\sum_ih_i(\hat\theta_{-i}).$$

**Step 2 (two players).** With $n=2$, budget balance at every profile requires

$$W(\hat\theta_1,\hat\theta_2)=-h_1(\hat\theta_2)-h_2(\hat\theta_1)\qquad\text{for all }(\hat\theta_1,\hat\theta_2):$$

$W$ must be a sum of a function of $\hat\theta_1$ alone and a function of $\hat\theta_2$ alone (**additively separable**).

**Step 3 (a test for separability).** If $W(a,b)=A(a)+B(b)$, then for any $a,a'$ and $b,b'$:

$$W(a,b)+W(a',b')=A(a)+B(b)+A(a')+B(b')=W(a,b')+W(a',b).$$

If some four points violate this equality, no choice of $h_1,h_2$ balances the budget, so no Groves
mechanism (hence, by item 2 of the statement, no dominant-strategy efficient mechanism) is budget
balanced.

**Step 4 (bilateral trade).** Seller value $s$, buyer value $b$; $x=1$ means trade. Write $u_S(x,s)=-sx$ (the
seller gives up a good worth $s$) and $u_B(x,b)=bx$. Total welfare $(b-s)x$ is maximized by trading iff
$b\ge s$, so $W(s,b)=\max(b-s,\,0)$. The Groves mechanism with $h_S=h_B=0$ pays the seller $u_B=\hat b$ and charges
the buyer $-u_S=\hat s$ when trade occurs: the designer pays out $\hat b-\hat s=W\ge0$, a **deficit** on every trade.

### Generic illustration

**Bilateral trade, separability fails.** Take $s\in\{1,3\}$, $b\in\{2,4\}$:

$$W(1,4)+W(3,2)=3+0=3,\qquad W(1,2)+W(3,4)=1+1=2 .$$

$3\ne2$, so $W$ is not additively separable and no Groves mechanism balances the budget here. At
$(s,b)=(1,4)$ the $h=0$ Groves mechanism trades, the buyer pays $1$, the seller receives $4$, and the
designer is short $3$: each side keeps the whole gain $4-1=3$.

**The pivot surplus.** In the public-project example of the previous section the transfers are
$(-1,-2,0)$: $\sum_im_i=-3<0$. The 3 is collected and wasted from the players' point of view. Handing it
back in proportion to reports would make each player's transfer depend on her own report and break
Step 2 of the VCG proof; returning a share that depends only on the others' reports is allowed but
cannot in general return all of it. The same example shows the IR problem: player 3 ends at $-4$.

### Recognize it when

- "Is the mechanism budget balanced?", "who finances the transfers?", "does the designer run a deficit
  or a surplus?".
- Bilateral trade with private values on both sides, and a question about efficient trade.
- "Can efficiency, incentive compatibility and voluntary participation all be achieved?"

### Common mistakes

- Confusing feasibility ($\sum m_i\le0$) with budget balance ($\sum m_i=0$).
- Fixing the surplus by rebating it according to own reports; this destroys truth-telling.
- Reading Myerson–Satterthwaite as "trade is impossible"; it says that the four properties cannot
  hold **together**; dropping efficiency (accepting some lost trades) or allowing a subsidy restores
  the rest.
- Forgetting the theorem's conditions (independent private values, overlapping supports); with
  supports that do not overlap, a posted price between them is efficient and balanced.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Mechanisms and the revelation principle

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.1 What the revelation principle says|C9.1 What the revelation principle says]] · [[Listas/theory/maps/conceptual-lectures-01-09#C9.4 Two silent assumptions of a menu|C9.4 Two silent assumptions of a menu]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]] · [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|9. MWG 14.C.7]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]

### Truthful implementation

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.1 What the revelation principle says|C9.1 What the revelation principle says]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]] · [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]] · [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]

### VCG and the pivot mechanism

- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|2. MWG 23.B.3]]

### Budget balance and impossibility

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
<!-- used-in:end -->
