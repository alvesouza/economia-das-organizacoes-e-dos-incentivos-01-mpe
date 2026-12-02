---
tags: [notes, lecture-09, mechanism-design, quasilinear, choice-rule, budget-balance]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 7–11; Tadelis (2013) §14.1.1 'The Players' pp. 288–289 (eq. 14.1), §14.1.2 'The Mechanism Designer' pp. 289–290 (Examples 14.1 'public good' and 14.2 'allocation of a private good'); MWG §23.B pp. 858–863 (Def. 23.B.1, Examples 23.B.3–23.B.4) as G"
---

# 14.1.1–14.1.2 · The setup: alternatives, types, quasilinear payoffs, and a choice rule

> **Claim.** A mechanism-design problem has five ingredients: players $N$, **public alternatives**
> $X$, private **types** $\theta_i$ drawn from a common prior, **quasilinear** payoffs
> $u_i(x,\theta_i)+m_i$, and a designer with **no outside money** ($\sum_i m_i\le0$). What she wants is
> a **choice rule** $f(\theta)=(x(\theta),m_1(\theta),\dots,m_n(\theta))$ — an outcome for every state. The
> difficulty in one line: $f$ is a function of $\theta$, and only the players see $\theta$.
>
> Prev: [[L09-01-designing-games]] · Next: [[L09-03-mechanisms-implementation]] · Map: [[L09-00-map]]

**Notation.**

| Symbol | Meaning | Range |
|---|---|---|
| $N=\{1,\dots,n\}$ | players | $n\ge1$ |
| $X$ | set of public alternatives | any set |
| $\theta_i\in\Theta_i$ | player $i$'s type (private) | finite or infinite $\Theta_i$ |
| $\theta=(\theta_1,\dots,\theta_n)\in\Theta\equiv\Theta_1\times\dots\times\Theta_n$ | state of the world | — |
| $\varphi(\cdot)$ | common prior over $\Theta$ | probabilities or a density |
| $m_i\in\mathbb R$ | money given to $i$ ($m_i<0$: taken from $i$) | — |
| $u_i(x,\theta_i)$ | money-equivalent value of $x$ for type $\theta_i$ | — |
| $y=(x,m_1,\dots,m_n)$ | an outcome | $y\in Y$ |
| $f(\theta)$ | choice rule; $x(\theta)$ decision rule, $m(\theta)$ transfer rule | $f:\Theta\to Y$ |

---

## 1 · C — players and public alternatives (slides frame 7; Tadelis pp. 288–289)

$X$ is deliberately general (Tadelis p. 289):

- the **attributes of a public good or service** — investment in education, in preserving the
  environment, the size of a water-treatment plant (Example 14.1);
- the **allocation of a private good** — who gets a patent, a licence to pollute, a spectrum licence,
  the object in an auction (Example 14.2).

> **Why "public" even for a private good.** The chosen alternative affects **all** players: if one
> carrier gets the licence, every other carrier does not (Tadelis p. 289; slides frame 7). The
> flexibility of $X$ is what lets one framework cover auctions, public projects and price menus.

---

## 2 · C — types, the state, and the common prior (slides frame 8)

Each player privately observes her type $\theta_i\in\Theta_i$, which fixes her preferences over
outcomes — exactly as in the Bayesian games of [[../L07/L07-00-map|L07]]. The profile
$\theta=(\theta_1,\dots,\theta_n)$ is the **state of the world**, drawn from $\Theta=\Theta_1\times\dots\times\Theta_n$
according to $\varphi(\cdot)$. As before, $\theta_i$ is private and $\varphi$ is common knowledge.

---

## 3 · C — quasilinear payoffs (slides frame 9; Tadelis eq. 14.1, p. 289)

Every alternative has a money-equivalent value and preferences are additive in money:

$$v_i(x,m_i,\theta_i)=u_i(x,\theta_i)+m_i. \tag{1}$$

This is (14.1) in Tadelis. Two consequences used all lecture:

- **Money is a common yardstick.** A transfer of one unit from $i$ to $j$ lowers $v_i$ by 1 and raises
  $v_j$ by 1, whatever the types. So transfers move surplus around without creating or destroying it
  (the root of Prop. 14.2, note 06).
- **Private values.** $v_i$ depends on $\theta_i$ only, not directly on $\theta_{-i}$ (slides frame 9;
  Tadelis p. 289). The common-values cases — the lemons market and common-value auctions of L07 —
  are outside this setup.

**Worked — the screening buyer in this language (slides frame 19).** One player, the buyer, with
$\theta\in\{\theta_L,\theta_H\}$. An alternative is a quantity $x=q$; the money she receives is $m=-p$
(she pays $p$). Then (1) reads

$$v(q,-p,\theta)=\theta q+(-p)=\theta q-p, \tag{2}$$

so $u(q,\theta)=\theta q$ is linear in $q$ with slope $\theta$: each unit is worth $\theta$ to her.

---

## 4 · C — the designer and budget feasibility (slides frame 10; Tadelis pp. 289–290)

The designer has **no source of funds** to pay the players, so transfers must be self-financed:

$$\sum_{i=1}^n m_i\le0. \tag{3}$$

The inequality may be strict: the designer can **keep** money she raises — the seller's revenue in
an auction is $-\sum_i m_i>0$. The feasible outcomes are

$$Y=\Bigl\{(x,m_1,\dots,m_n):\ x\in X,\ m_i\in\mathbb R\ \forall i\in N,\ \sum_{i=1}^n m_i\le0\Bigr\}. \tag{4}$$

> **Budget balance** is (3) with equality. Feasibility only needs $\le$; whether a mechanism can be
> efficient **and** exactly balanced is a separate (hard) question — note 06 §6.

---

## 5 · C — the choice rule (slides frame 11; Tadelis p. 290)

The designer's objective is a **choice rule**: the outcome she would pick in each state,

$$f(\theta)=\bigl(x(\theta),m_1(\theta),\dots,m_n(\theta)\bigr),\qquad x(\theta)\in X,\quad\sum_{i=1}^n m_i(\theta)\le0. \tag{5}$$

- $x(\theta)$ is the **decision rule** — which alternative in each state;
- $(m_1(\theta),\dots,m_n(\theta))$ is the **transfer rule** — who pays or receives what.

**The problem** (frame 11): $f$ depends on $\theta$, which only the players know. Can the designer build
a game whose equilibrium delivers $f(\theta)$ in every state? Notes 03–05 answer it.

---

## 6 · Worked — Tadelis's two examples (p. 290)

### 6.1 · Example 14.1, a public good

$X=[0,\bar x]$ is the size of a water-treatment plant; $u_i(x,\theta_i)$ is citizen $i$'s willingness to
pay (positive or negative) for size $x$. A **utilitarian** designer picks

$$x(\theta)\in\arg\max_{x\in X}\ \sum_{i=1}^n u_i(x,\theta_i). \tag{6}$$

Why asking fails (Tadelis p. 290): citizens who dislike the plant **exaggerate their harm**, those who
want it **exaggerate their benefit**. The report moves $x$; nothing makes the exaggeration costly.

### 6.2 · Example 14.2, allocation of a private good

One spectrum licence, $n$ carriers. $x_i\in\{0,1\}$ says whether $i$ gets it:

$$X=\Bigl\{(x_1,\dots,x_n):\ x_i\in\{0,1\},\ \sum_{i=1}^n x_i=1\Bigr\},\qquad u_i(x,\theta_i)=\theta_ix_i, \tag{7}$$

where $\theta_i$ is $i$'s value of the licence (future profits). The utilitarian rule (6) gives it to the
carrier with the **highest** $\theta_i$; a profit-seeking designer instead wants to collect as much money
as possible from the winner — an auction. Note 06 shows these two goals meet in the second-price
auction.

**Numbers (illustrative).** Three carriers with $\theta=(7,4,2)$: (6) sums $\theta_ix_i$, which is $7$, $4$
or $2$ depending on who gets it, so $x=(1,0,0)$. Total surplus $7$; transfers only divide it.

---

## 7 · G — MWG's formulation (§23.B, pp. 858–863)

MWG calls $f$ a **social choice function** (Def. 23.B.1), writes alternatives as $x=(k,t_1,\dots,t_I)$
with $k$ a project choice and $t_i$ transfers, and runs the same two examples (Example 23.B.3, a
public project; Example 23.B.4, a single indivisible good, pp. 862–863). Ex post efficiency
(Def. 23.B.2, p. 858) is the requirement that $f(\theta)$ be Pareto optimal in every state — Tadelis's
"first-best decision rule" of note 06. **Not examinable** beyond the vocabulary.

---

## Links

- Prev: [[L09-01-designing-games]] · Next: [[L09-03-mechanisms-implementation]].
- Types and the common prior: [[../L07/L07-00-map|L07]] (Bayesian games).
- The running screening example in full: [[L09-07-screening-benchmark]] §1.
- Exercises (number and page only): MWG 23.B.2, 23.B.4 (p. 918) use this setup with two traders;
  solutions in `Listas/lista-reais-lecture-09-solutions.pdf`.
