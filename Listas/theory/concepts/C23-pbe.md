---
tags: [theory, concept]
date: 2026-12-05
---

# Perfect Bayesian equilibrium

A perfect Bayesian equilibrium (PBE) is the solution concept for dynamic games in which some
player moves without knowing everything that happened before: Nature drew a type she cannot see,
or another player made a move she did not observe. It asks for two objects at once: a strategy
profile and a **system of beliefs** saying where each player thinks she is inside each of her
information sets. Beliefs must come from Bayes' rule wherever the strategies reach an information
set with positive probability, are free where they do not, and every player must best-respond to
her beliefs at every information set, reached or not. Reach for it when a question says "perfect
Bayesian", "beliefs", "sequentially rational", "on/off the equilibrium path", or when a tree has a
dashed line joining nodes and you are asked which Nash or subgame-perfect equilibria are
"reasonable".

**Prerequisites:** [[Listas/theory/math/M06-probability#Conditional probability|conditional probability]] ·
[[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]] ·
[[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] ·
[[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|comparing linear functions of a probability]] ·
[[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|game trees and information sets]] ·
[[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|subgame-perfect equilibrium]] ·
[[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]].

**Lecture notes:** [[Notas/L08/L08-01-subgame-perfection-fails|L08 · why subgame perfection fails]] ·
[[Notas/L08/L08-02-beliefs-and-pbe|L08 · beliefs and PBE]] ·
[[Notas/L08/L08-03-sequential-equilibrium|L08 · sequential equilibrium]] ·
[[Notas/L08/L08-09-formulas|L08 · formulas]] · [[Notas/L08/L08-10-pitfalls|L08 · pitfalls]].

**Books:** Tadelis (2013) Ch. 15 "Sequential Rationality with Incomplete Information", pp. 303–317
(§15.1 p. 303, §15.2 p. 307, §15.3 p. 312) · Gibbons (1992) §4.1 "Introduction to Perfect
Bayesian Equilibrium", p. 175 · MWG §9.C "Beliefs and Sequential Rationality", pp. 282–292, and
§9.D "Reasonable Beliefs and Forward Induction", p. 292.

**Notation.** $h$ an information set, $x\in h$ a decision node in it; $\sigma=(\sigma_1,\dots,\sigma_n)$ a
(possibly mixed) strategy profile; $\mu$ a system of beliefs, $\mu(x)$ the probability the mover at
$h$ assigns to being at $x$; $\Pr(x\mid\sigma)$ the probability that play reaches node $x$ under $\sigma$
(Nature's moves included); $u_i(a\mid x)$ player $i$'s payoff (or continuation payoff) from action $a$
when at node $x$. With two nodes in $h$ we write $\mu=\mu(x_1)$ and $1-\mu=\mu(x_2)$.

**Two generic games used throughout** (constructed for this note). Player 1 chooses $L$, $M$ or $R$.
$R$ ends the game. After $L$ or $M$, player 2 chooses $u$ or $d$ **without seeing** whether 1 played
$L$ or $M$: her two nodes $x_L,x_M$ form one information set $h$. Payoffs $(u_1,u_2)$:

| | $(L,u)$ | $(L,d)$ | $(M,u)$ | $(M,d)$ | $R$ |
|---|---|---|---|---|---|
| Game $\Gamma_1$ | $2,\ 2$ | $0,\ 1$ | $1,\ 1$ | $-1,\ 0$ | $1,\ 3$ |
| Game $\Gamma_2$ | $2,\ 1$ | $0,\ 0$ | $0,\ 0$ | $-1,\ 1$ | $1,\ 3$ |

Player 2's belief is $\mu=\mu(x_L)$, the probability she attaches to "1 played $L$".

## Beliefs at information sets

### Statement

A **system of beliefs** $\mu$ assigns to every information set $h$ a probability distribution over
its nodes:

$$\mu(x)\ \ge\ 0\ \text{ for every }x\in h,\qquad \sum_{x\in h}\mu(x)=1\ \text{ for every }h .$$

An **assessment** is a pair $(\sigma,\mu)$. Tadelis's Requirement 15.1 (p. 308): every player has a
well-defined belief at **each** of her information sets, including those the strategies never reach.
A singleton information set carries the trivial belief $\mu(x)=1$.

Given $\mu$, the **expected payoff** of action $a$ at $h$ is

$$E[u_i(a)\mid h,\mu]=\sum_{x\in h}\mu(x)\,u_i(a\mid x).$$

### Intuition

A player at a multi-node information set cannot evaluate her actions without saying where she
thinks she is: "fight" may be good against a weak entrant and bad against a strong one. Beliefs are
the missing input. Once they are written down, the choice at the information set is an ordinary
expected-payoff maximization, and the whole difficulty moves to the question of which beliefs are
legitimate (the next three sections).

### Derivation

**Step 1 (expected payoff with two nodes).** With $h=\{x_1,x_2\}$ and $\mu=\mu(x_1)$, the definition of
expected value ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]])
gives

$$E[u_i(a)\mid\mu]=\mu\,u_i(a\mid x_1)+(1-\mu)\,u_i(a\mid x_2).$$

Expand the second product (distribute $1-\mu$):

$$E[u_i(a)\mid\mu]=u_i(a\mid x_2)+\mu\bigl[u_i(a\mid x_1)-u_i(a\mid x_2)\bigr].$$

So the expected payoff of each action is a **straight line in $\mu$**, with intercept $u_i(a\mid x_2)$
(its value at $\mu=0$) and slope $u_i(a\mid x_1)-u_i(a\mid x_2)$.

**Step 2 (comparing two actions).** Define the payoff gains of $a$ over $b$ at each node,

$$d_1=u_i(a\mid x_1)-u_i(b\mid x_1),\qquad d_2=u_i(a\mid x_2)-u_i(b\mid x_2).$$

Subtract the two lines of Step 1:

$$E[u_i(a)\mid\mu]-E[u_i(b)\mid\mu]=d_2+\mu(d_1-d_2).$$

Action $a$ is at least as good as $b$ iff this difference is $\ge0$:

$$d_2+\mu(d_1-d_2)\ \ge\ 0 .$$

Subtract $d_2$ from both sides (an inequality keeps its direction when the same number is added or
subtracted, [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules]]):

$$\mu(d_1-d_2)\ \ge\ -d_2 .$$

**Step 3 (case analysis on the sign of $d_1-d_2$,**
[[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]]**).**

- If $d_1>d_2$: divide by the positive number $d_1-d_2$, the direction is kept:
  $\mu\ \ge\ \bar\mu\equiv\dfrac{-d_2}{d_1-d_2}=\dfrac{d_2}{d_2-d_1}$.
- If $d_1<d_2$: divide by the negative number $d_1-d_2$, the direction **flips**:
  $\mu\ \le\ \bar\mu=\dfrac{d_2}{d_2-d_1}$.
- If $d_1=d_2$: the condition is $0\ge-d_2$, true for every $\mu$ (if $d_2\ge0$) or for none (if $d_2<0$).

**Step 4 (dominance at the information set).** If $d_1$ and $d_2$ are both positive, $a$ beats $b$ at
both nodes, so the weighted average $\mu d_1+(1-\mu)d_2$ is positive for every $\mu\in[0,1]$: $a$ is
better **whatever the belief**. A cutoff $\bar\mu$ strictly inside $(0,1)$ appears only when $d_1$ and
$d_2$ have opposite signs. This is the whole of
[[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · comparing linear functions of a probability]]
applied to beliefs.

### Generic illustration

**Game $\Gamma_1$.** At $h$, with $\mu=\mu(x_L)$:

$$E[u_2(u)\mid\mu]=\mu(2)+(1-\mu)(1)=1+\mu,\qquad E[u_2(d)\mid\mu]=\mu(1)+(1-\mu)(0)=\mu .$$

Gains of $u$ over $d$: $d_1=2-1=1$, $d_2=1-0=1$. Both positive: $u$ beats $d$ by exactly
$(1+\mu)-\mu=1$ at **every** belief.

**Game $\Gamma_2$.** At $h$:

$$E[u_2(u)\mid\mu]=\mu(1)+(1-\mu)(0)=\mu,\qquad E[u_2(d)\mid\mu]=\mu(0)+(1-\mu)(1)=1-\mu .$$

Gains of $u$ over $d$: $d_1=1-0=1$, $d_2=0-1=-1$; $d_1>d_2$, so $u$ is at least as good iff

$$\mu\ \ge\ \bar\mu=\frac{d_2}{d_2-d_1}=\frac{-1}{-1-1}=\frac12 .$$

Check by direct comparison: $\mu\ge1-\mu\iff2\mu\ge1\iff\mu\ge\tfrac12$. In $\Gamma_2$ player 2's choice
depends on her belief; in $\Gamma_1$ it does not.

### Recognize it when

- The tree has a dashed line (or an oval) joining two or more nodes of the same player.
- The question asks for "a system of beliefs", "$\mu$", "$p$ and $q$" next to the strategies, or
  says "specify the beliefs that support…".
- A player moves after Nature without observing Nature's draw (an uninformed receiver, an
  incumbent facing an entrant of unknown type).

### Common mistakes

- Writing beliefs only at the information sets that are reached. Requirement 15.1 asks for a belief
  at **every** information set; an equilibrium stated without the off-path belief is incomplete.
- Putting beliefs on the wrong object: $\mu$ is a distribution over the **nodes of one information
  set**, not over the other player's actions in general, and it sums to one within each set.
- Computing expected payoffs with the prior when the belief at that information set differs from
  the prior (after a separating message, for example).
- Dividing by $d_1-d_2$ without checking its sign, which reverses the cutoff.

## Sequential rationality

### Statement

Tadelis's Requirement 15.4 (p. 310): given the beliefs, each player's strategy is **sequentially
rational**: at every information set $h$ of player $i$,

$$E\bigl[u_i(\sigma_i,\sigma_{-i})\bigm|h,\mu\bigr]\ \ge\ E\bigl[u_i(s_i,\sigma_{-i})\bigm|h,\mu\bigr]\qquad\text{for every strategy }s_i ,$$

where the expectation is over the nodes of $h$ (weights $\mu$) and over everything that happens after
$h$ (by the strategies). At an information set followed only by terminal nodes this reduces to:
the action played maximizes $\sum_{x\in h}\mu(x)\,u_i(a\mid x)$.

**Definition (Tadelis Def. 15.3, p. 310).** A profile $\sigma^*$ and beliefs $\mu$ form a **perfect
Bayesian equilibrium** if (i) every information set has a belief, (ii) beliefs on the equilibrium
path follow Bayes' rule ([[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|Bayes consistency on the path]]), (iii) beliefs off the path are
arbitrary ([[Listas/theory/concepts/C23-pbe#Off-path beliefs|Off-path beliefs]]), and (iv) strategies are sequentially rational given $\mu$.

### Intuition

Nash equilibrium only asks that a strategy be optimal **as a whole plan, evaluated before the game
starts**. A plan can then contain an absurd action at a node that the plan itself never reaches,
because a bad action there costs nothing ex ante. Sequential rationality asks the plan to be optimal
**from every information set onward**, as if the player found herself there, so threats must be
ones she would actually carry out.

### Derivation

**Why on-path sequential rationality is already implied by Bayesian Nash equilibrium** (the proof of
Tadelis Prop. 15.1, p. 311). Fix a player $i$ and an information set $h$ of hers. Split the ex-ante
expected payoff by whether $h$ is reached, using the law of total expectation (the definition of
conditional expectation, [[Listas/theory/math/M06-probability#Conditional probability|M06 · conditional probability]]):

$$E[u_i]=\Pr(h)\cdot E[u_i\mid h]+\bigl(1-\Pr(h)\bigr)\cdot E[u_i\mid\text{not }h].$$

Suppose $i$ changes only what she does at $h$ and after it. The second term does not change (those
histories never pass through $h$). The first term changes by

$$\Delta E[u_i]=\Pr(h)\cdot\Delta E[u_i\mid h].$$

- If $\Pr(h)>0$ and the change raises $E[u_i\mid h]$ (so $\Delta E[u_i\mid h]>0$), then
  $\Delta E[u_i]>0$: the ex-ante payoff rises, so the original profile was **not** a Bayesian Nash
  equilibrium. Hence in any BNE the player is already sequentially rational at every information
  set reached with positive probability, with beliefs given by Bayes' rule there.
- If $\Pr(h)=0$, then $\Delta E[u_i]=0\cdot\Delta E[u_i\mid h]=0$ **whatever** she does at $h$: BNE puts no
  discipline on off-path play. This is the only place where PBE adds anything.

**How to impose it: backward through information sets.**

1. Start at the last information sets (followed only by terminal nodes). For each, write the
   expected payoff of every action as a function of the belief (Step 1 of
   [[Listas/theory/concepts/C23-pbe#Beliefs at information sets|Beliefs at information sets]]) and find the best action for each belief.
2. Replace each such information set by the payoffs its best action delivers, given the belief.
3. Move one level up and repeat, now treating the later best actions as fixed. This is backward
   induction ([[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12 · backward induction]])
   with expected payoffs in place of payoffs.

At each step the player solves a maximization over a finite set
([[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · maximizing over a finite set]])
or, with a continuous action, a first-order condition
([[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]).

### Generic illustration

**Game $\Gamma_1$.** Last information set: player 2 at $h$. From the previous section, $u$ beats $d$ by
1 at every belief, so sequential rationality forces **$u$**, whatever $\mu$ is.

First mover: player 1 anticipates $u$ and compares

$$L\to2,\qquad M\to1,\qquad R\to1 .$$

The maximum is $L$. Bayes' rule at $h$ (next section): only $L$ is played, so
$\mu=\Pr(x_L)/\bigl(\Pr(x_L)+\Pr(x_M)\bigr)=1/(1+0)=1$. The assessment

$$\bigl(L,\ u;\ \mu=1\bigr)$$

is sequentially rational at every information set and has Bayes-consistent beliefs: a PBE. It is
the **only** PBE of $\Gamma_1$, because $d$ is never sequentially rational at $h$ and, given $u$, $L$ is
player 1's unique best action.

### Recognize it when

- A Nash equilibrium contains an action at an unreached information set that looks like a threat
  ("fight if entered", "reject if offered").
- The question asks which Bayesian Nash equilibria "are also" perfect Bayesian.
- The phrase "best responds at every information set, given beliefs".

### Common mistakes

- Checking optimality only on the equilibrium path. That is Nash equilibrium; PBE requires the
  check at off-path information sets too.
- Checking a player's off-path action against the wrong continuation: after $h$, later players
  follow **their** equilibrium strategies, not whatever would suit the deviator.
- Forgetting that the belief and the action at an off-path information set must fit each other: one
  belief, and an action that is optimal for that belief.

## Bayes consistency on the path

### Statement

An information set $h$ is **on the equilibrium path** of $\sigma$ if $\Pr(h\mid\sigma)>0$ and **off the path**
if $\Pr(h\mid\sigma)=0$ (Tadelis Def. 15.1, p. 307). Requirement 15.2 (p. 309): on the path, beliefs
follow Bayes' rule,

$$\mu(x)=\frac{\Pr(x\mid\sigma)}{\Pr(h\mid\sigma)}=\frac{\Pr(x\mid\sigma)}{\sum_{x'\in h}\Pr(x'\mid\sigma)}\qquad\text{for }x\in h .$$

In the most frequent case, Nature draws type $t$ with prior $p(t)$ and type $t$ takes the action $m$
that leads to $h$ with probability $\sigma(m\mid t)$; then

$$\mu(t\mid m)=\frac{p(t)\,\sigma(m\mid t)}{\sum_{t'}p(t')\,\sigma(m\mid t')} .$$

### Intuition

The beliefs of an equilibrium are not opinions: they are what a player who knows the equilibrium
strategies **must** conclude after seeing where she is. Two ingredients enter, as Tadelis stresses
(pp. 308–309): an exogenous one (Nature's prior) and an endogenous one (the conjectured strategies).
If types behave differently, observing the action teaches something; if they behave identically, it
teaches nothing.

### Derivation

**Step 1 (conditional probability).** By the definition of conditional probability
([[Listas/theory/math/M06-probability#Conditional probability|M06 · conditional probability]]), for
$\Pr(h)>0$,

$$\Pr(x\mid h)=\frac{\Pr(x\text{ and }h)}{\Pr(h)} .$$

**Step 2 (simplify the numerator).** Node $x$ belongs to $h$, so reaching $x$ implies reaching $h$:
the event "$x$ and $h$" is the event "$x$". Hence $\Pr(x\text{ and }h)=\Pr(x)$.

**Step 3 (expand the denominator).** The nodes of $h$ are mutually exclusive ways of reaching $h$ (play
passes through exactly one of them), so the probability of $h$ is the sum
([[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06 · distributions over finite outcomes]]):

$$\Pr(h)=\sum_{x'\in h}\Pr(x') .$$

**Step 4 (probability of reaching a node).** Moves by Nature and by different players (or by the same
player at different information sets) are randomized independently, so the probability of a path is
the **product** of the probabilities of the moves along it
([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]]). For
"Nature draws $t$, then type $t$ plays $m$": $\Pr(x_t)=p(t)\,\sigma(m\mid t)$. Substituting Steps 2–4
into Step 1 gives the formula in the statement, which is
[[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]].

**Step 5 (the three textbook cases, two types $t_1,t_2$, prior $p=p(t_1)$).**

- *Separating* ($\sigma(m\mid t_1)=1$, $\sigma(m\mid t_2)=0$):
  $\mu(t_1\mid m)=\dfrac{p\cdot1}{p\cdot1+(1-p)\cdot0}=\dfrac{p}{p}=1$. The action reveals $t_1$.
- *Pooling* ($\sigma(m\mid t_1)=\sigma(m\mid t_2)=1$):
  $\mu(t_1\mid m)=\dfrac{p\cdot1}{p\cdot1+(1-p)\cdot1}=\dfrac{p}{1}=p$. The posterior equals the prior.
- *Mixing* ($\sigma(m\mid t_1)=1$, $\sigma(m\mid t_2)=\pi\in(0,1)$):
  $\mu(t_1\mid m)=\dfrac{p}{p+(1-p)\pi}$. Since $0<\pi<1$, the denominator lies strictly between $p$ and
  $1$, so $\mu$ lies strictly between $p$ and $1$: informative but not conclusive.

**Step 6 (when Bayes' rule says nothing).** If $\Pr(h)=0$ the formula reads $\frac{0}{0}$, which is
undefined: Step 1 required $\Pr(h)>0$. That is exactly an off-path information set.

### Generic illustration

**Game $\Gamma_2$ with a mixed first move.** Let player 1 play $L$ with probability $a$, $M$ with
probability $b$, $R$ with probability $1-a-b$. Player 2's nodes are reached with $\Pr(x_L)=a$ and
$\Pr(x_M)=b$, so

$$\mu=\frac{a}{a+b}\qquad(a+b>0).$$

With $a=0.3$, $b=0.1$: $\mu=\dfrac{0.3}{0.4}=0.75\ge\tfrac12$, so (from [[Listas/theory/concepts/C23-pbe#Beliefs at information sets|Beliefs at information sets]])
player 2's sequentially rational reply is $u$. With $a=b=0$ the formula is $\frac00$: $h$ is off the
path.

**A Nature example.** Types $t_1$ (prior $0.3$) and $t_2$ (prior $0.7$); $t_1$ always sends $m$, $t_2$ sends
$m$ with probability $\tfrac12$. Then

$$\mu(t_1\mid m)=\frac{0.3\cdot1}{0.3\cdot1+0.7\cdot\tfrac12}=\frac{0.3}{0.3+0.35}=\frac{0.3}{0.65}=\frac{6}{13}\approx0.46 .$$

The other message $m'$ is sent only by $t_2$ (with probability $\tfrac12>0$), so it is on the path and
$\mu(t_1\mid m')=\dfrac{0.3\cdot0}{0.3\cdot0+0.7\cdot\tfrac12}=0$.

### Recognize it when

- A message or action is used in the candidate equilibrium and you must state what the receiver
  believes after it.
- "Beliefs consistent with the strategies", "update using Bayes' rule", "posterior".
- A type mixes: the posterior depends on the mixing probability, and you will need it to make
  someone indifferent ([[Listas/theory/concepts/C24-signaling#Semi-separating equilibria|C24 · semi-separating]]).

### Common mistakes

- Using the prior after a separating message, or a 0/1 belief after a pooling one.
- Forgetting the prior weights: $\mu=\sigma(m\mid t_1)/[\sigma(m\mid t_1)+\sigma(m\mid t_2)]$ is wrong unless the
  prior is $\tfrac12$.
- Applying Bayes' rule at an information set with $\Pr(h)=0$ and reporting "$\mu=\frac00$" or "the
  prior". Off the path the belief is a free choice (next section), not a computation.
- Treating an information set as off the path because one type never reaches it. It is on the
  path as soon as **some** type reaches it with positive probability.

## Off-path beliefs

### Statement

Tadelis's Requirement 15.3 (p. 310): at information sets **off** the equilibrium path, any belief may
be assigned. A PBE specifies such a belief, and the off-path action must be sequentially rational
**for that belief**. Consequently an off-path action $a$ at $h$ can be part of a PBE iff the set

$$B(a)=\Bigl\{\mu\in\Delta(h):\ a\in\arg\max_{a'}\sum_{x\in h}\mu(x)\,u_i(a'\mid x)\Bigr\}$$

of beliefs that make $a$ a best reply is non-empty, where $\Delta(h)$ is the set of probability
distributions over the nodes of $h$; any $\mu\in B(a)$ supports it.

Gibbons's stronger Requirement 4 (p. 180) asks for Bayes' rule off the path "where possible", which
matters only in games with three or more stages; in two-stage games (all signaling games) it is
vacuous, because an unused message is reached by no strategy (Gibbons p. 186; see
[[Notas/L08/L08-02-beliefs-and-pbe|L08 · beliefs and PBE]] §7).

### Intuition

Bayes' rule cannot tell a player what to think after an event she was sure would not happen, so PBE
leaves it open. This freedom is a double-edged tool. It is what lets an equilibrium deter
deviations ("if you do that, I will think you are the bad type"), and it is also why games with
private information typically have many PBE. Refinements such as
[[Listas/theory/concepts/C23-pbe#Sequential equilibrium|sequential equilibrium]] or the
[[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]] exist to discipline it.

### Derivation

**The recipe for a candidate equilibrium with an off-path information set $h$:**

1. Fix the candidate strategies. Find which information sets are reached with probability zero.
2. At each on-path information set, compute $\mu$ by Bayes' rule and check sequential rationality.
3. At each off-path information set $h$, take the action the candidate prescribes there, say $a$.
   Write the condition "$a$ is a best reply to $\mu$" as an inequality in $\mu$ (Steps 1–3 of
   [[Listas/theory/concepts/C23-pbe#Beliefs at information sets|Beliefs at information sets]]).
4. Solve the inequality for $\mu$
   ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · threshold]]). If the
   solution set intersects $[0,1]$, pick any belief in it and state it; the candidate survives at $h$.
   If it is empty (as when $a$ is worse at every node), **no** belief supports $a$ and the candidate
   is not a PBE.
5. Check every earlier mover's incentives given the off-path action: the off-path action exists
   precisely to make deviations to $h$ unattractive.

**Choosing the off-path action.** When you are free to choose what happens off the path (you are
looking for *some* PBE with a given on-path behavior), pick the off-path action that is **worst for
the potential deviators** among those supportable by some belief. If even the harshest supportable
reply does not deter a deviation, no off-path belief will.

**A mixed off-path action.** If the candidate has the player mix at an off-path $h$, the belief must
make her **indifferent** between the actions she mixes over, which pins $\mu$ to the cutoff $\bar\mu$
of [[Listas/theory/concepts/C23-pbe#Beliefs at information sets|Beliefs at information sets]] Step 3.

### Generic illustration

**Game $\Gamma_2$, candidate $(R,\ d)$.** Player 1 plays $R$, so $\Pr(h)=\Pr(x_L)+\Pr(x_M)=0+0=0$: $h$ is off
the path.

*Step 3–4 at $h$.* $d$ must be a best reply: $E[u_2(d)\mid\mu]\ge E[u_2(u)\mid\mu]$, i.e.

$$1-\mu\ \ge\ \mu\iff1\ge2\mu\iff\mu\le\tfrac12 .$$

So $B(d)=[0,\tfrac12]$: non-empty.

*Step 5.* Given $d$, player 1 compares $L\to0$, $M\to-1$, $R\to1$; $R$ is optimal. So

$$\bigl(R,\ d;\ \mu\le\tfrac12\bigr)\ \text{is a PBE of }\Gamma_2,$$

supported by the belief that a deviator more likely played $M$. (Read the belief as "if I am ever
asked to move, it is more likely that player 1 chose $M$".)

**Game $\Gamma_2$, candidate $(L,\ u)$.** Now $h$ is on the path and Bayes gives $\mu=1\ge\tfrac12$, so $u$ is
sequentially rational; player 1 compares $L\to2$, $M\to0$, $R\to1$ and plays $L$. Also a PBE:
$(L,u;\mu=1)$. $\Gamma_2$ thus has two pure PBE, one of them held up entirely by an off-path belief.

**Game $\Gamma_1$, candidate $(R,\ d)$.** $h$ is again off the path, but $d$ requires $\mu\ge1+\mu$, i.e.
$0\ge1$: false for every $\mu$. $B(d)=\varnothing$, so this candidate is **not** a PBE. Compare the
two games: the same on-path behavior, but in $\Gamma_1$ the threat $d$ is unsupportable while in
$\Gamma_2$ it is supportable.

### Recognize it when

- In the candidate, some type never sends some message, or the first mover takes an action that
  ends the game before an information set is reached.
- "Specify the beliefs off the equilibrium path", "for which beliefs is this a PBE", "find the
  range of $q$".
- A pooling candidate in a signaling game: every unused message is off the path
  ([[Listas/theory/concepts/C24-signaling#Pooling equilibria|C24 · pooling]]).

### Common mistakes

- Setting the off-path belief equal to the prior "by default". It is a choice, and the answer must
  usually be a **range** of beliefs.
- Reporting a range of beliefs that supports the off-path action but forgetting to check that the
  action actually deters the deviation (Step 5).
- Claiming a candidate fails because "Bayes' rule does not apply". Off the path that is the normal
  situation; the candidate fails only if **no** belief makes the prescribed action optimal.
- Imposing that the belief be "reasonable": plain PBE has no such requirement; that is a
  refinement and must be named as one.

## Why subgame perfection is not enough

### Statement

A **subgame** starts at a singleton information set and contains every successor of that node
without cutting any information set
([[Listas/theory/concepts/C12-backward-induction-spe#Subgames|C12 · subgames]]). When a player moves at
an information set with two or more nodes, no subgame starts there. If every move after the first
is of this kind (as after a move by Nature that the second mover cannot see), the only subgame is the
whole game, and **subgame-perfect equilibrium coincides with Nash equilibrium** (Bayesian Nash
equilibrium, if there is a type): non-credible threats at those information sets survive.

PBE fixes this by requiring sequential rationality at **information sets**, which needs beliefs
(Tadelis §15.1, pp. 303–307). Prop. 15.1 (p. 311): a BNE that reaches every information set with
positive probability is, with Bayes beliefs, a PBE; so BNE and PBE can differ **only** off the path.

### Intuition

Subgame perfection removes non-credible threats by asking "would you really do that if you got
there?". The question needs a well-defined "there". With imperfect information a player does not
know which node she is at, the subgame does not exist, and the question cannot be asked. Beliefs
supply the "there": with a belief, even a multi-node information set has a well-defined
continuation problem.

### Derivation

**Step 1 (normal form of $\Gamma_1$).** Player 1 has strategies $\{L,M,R\}$; player 2 has one information
set, so strategies $\{u,d\}$ ([[Listas/theory/concepts/C11-extensive-form#From tree to normal form|C11 · from tree to normal form]]).
Each cell reads the terminal node the pair leads to:

| | $u$ | $d$ |
|---|---|---|
| $L$ | $2,\ 2$ | $0,\ 1$ |
| $M$ | $1,\ 1$ | $-1,\ 0$ |
| $R$ | $1,\ 3$ | $1,\ 3$ |

**Step 2 (pure Nash equilibria,** [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · finding pure equilibria]]**).**

- $(L,u)$: given $u$, player 1's payoffs are $2,1,1$: $L$ is best. Given $L$, player 2's are $2$ ($u$) vs
  $1$ ($d$): $u$ is best. **Nash.**
- $(R,d)$: given $d$, player 1's payoffs are $0,-1,1$: $R$ is best. Given $R$, player 2 gets $3$ with $u$
  and $3$ with $d$: indifferent, so $d$ is a best reply. **Nash.**
- $(R,u)$: given $u$, player 1 prefers $L$ ($2>1$). Not Nash. $(L,d)$: given $L$, player 2 prefers $u$.
  Not Nash. $M$ is strictly dominated by $L$ ($1<2$ against $u$, $-1<0$ against $d$), so no equilibrium
  uses $M$.

**Step 3 (subgames).** Player 2's information set contains $x_L$ and $x_M$, so no subgame starts at
either node. The only subgame is the whole game. Hence both Nash equilibria are subgame perfect:
**SPE $=\{(L,u),(R,d)\}$**.

**Step 4 (PBE).** From [[Listas/theory/concepts/C23-pbe#Sequential rationality|Sequential rationality]], $d$ is not a best reply to any belief
($u$ wins by 1 at every $\mu$). $(R,d)$ is not a PBE; the unique PBE is $(L,u;\mu=1)$.

**Step 5 (the general chain).** In terms of sets of equilibria (pure or mixed):

$$\text{sequential equilibria}\ \subseteq\ \text{PBE}\ \subseteq\ \text{BNE},$$

and, with Gibbons's Requirement 4, PBE $\subseteq$ SPE. Tadelis's weak version (Requirements
15.1–15.4 only) can contain a profile that is not subgame perfect when beliefs in a later proper
subgame contradict the strategies (Gibbons Fig. 4.1.4, pp. 180–181); in two-stage games this cannot
happen.

### Generic illustration

**$\Gamma_1$ with a mixed threat.** Player 2 plays $u$ with probability $y$. Given that, player 1's payoffs
are $L$: $2y+0(1-y)=2y$; $M$: $1\cdot y+(-1)(1-y)=2y-1$; $R$: $1$. $R$ is a best reply iff $1\ge2y$, i.e.
$y\le\tfrac12$ (and $R$ beats $M$ always, since $2y-1<1$). Player 2 is indifferent when $R$ is played. So
every $(R,\ y\le\tfrac12)$ is a Nash equilibrium, and a subgame-perfect one. None is a PBE: at **any**
belief $u$ beats $d$ strictly, so sequential rationality forces $y=1$ at $h$.

**Nature version (same logic).** If Nature first picks whether player 1 is a type for whom only $L$
is available or a type for whom only $M$ is, and player 2 cannot see the type, the same failure
appears: the dashed line removes every proper subgame. This is the entry game of
[[Notas/L08/L08-01-subgame-perfection-fails|L08 · why subgame perfection fails]] in miniature.

### Recognize it when

- "Show that this equilibrium is subgame perfect but not perfect Bayesian."
- "Why does subgame perfection have no bite here?"
- A game tree whose only proper subgame is the whole game because of an information set after
  the first move.

### Common mistakes

- Starting a subgame at a node inside a multi-node information set. That cuts the information set
  and is not a subgame.
- Concluding "the threat is non-credible, so it is not subgame perfect" in a game with no proper
  subgames. It **is** subgame perfect; it is not perfect Bayesian.
- Believing PBE always refines SPE. With Tadelis's weak definition in games of three or more
  stages, check subgame perfection separately (or use Gibbons's Requirement 4).
- Forgetting that a player indifferent on the path (player 2 after $R$) can choose anything in Nash
  equilibrium; that indifference is exactly what PBE removes.

## Sequential equilibrium

### Statement

An assessment $(\sigma,\mu)$ is **consistent** (Tadelis Def. 15.4, p. 313; MWG §9.C) if there is a sequence
of **totally mixed** profiles $\sigma^k\to\sigma$ (every action at every information set played with positive
probability) such that the beliefs $\mu^k$ derived from $\sigma^k$ by Bayes' rule converge to $\mu$:

$$\mu(x)=\lim_{k\to\infty}\mu^k(x)=\lim_{k\to\infty}\frac{\Pr(x\mid\sigma^k)}{\sum_{x'\in h}\Pr(x'\mid\sigma^k)} .$$

A **sequential equilibrium** is a consistent assessment that is sequentially rational (Def. 15.5).
Every finite game has one, and every sequential equilibrium is a PBE and is subgame perfect.

### Intuition

Off-path beliefs are explained as the limit of small mistakes ("trembles"). Under totally mixed
play every information set is reached, so Bayes' rule always applies; the off-path belief is what
Bayes' rule says when the mistakes become vanishingly rare. Because different players tremble
independently, a player who observes one deviation must not invent a second one: her belief must
stay consistent with the other players' equilibrium strategies.

### Derivation

**Step 1 (perturb).** Replace each player's strategy by a totally mixed one: put probability $\varepsilon^k$-sized
weights on every action not used in $\sigma$, with $\varepsilon^k\to0$.

**Step 2 (Bayes along the sequence).** Every node now has $\Pr(x\mid\sigma^k)>0$, so
[[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|Bayes consistency]] gives $\mu^k$, a ratio of
products of move probabilities ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]]).

**Step 3 (cancel common factors and take the limit).** Probabilities that are common to every node of
$h$ (for example, the tremble that brought play to $h$ in the first place) cancel from numerator and
denominator, because each node's probability contains the same factor. What remains depends on the
moves that **distinguish** the nodes. If those moves are equilibrium moves of another player, the limit
equals her equilibrium probabilities; if they are trembles of the same deviator, their relative sizes
are free and any limit can be produced.

**Step 4 (sequential rationality).** Check the prescribed actions against the limiting beliefs as in
[[Listas/theory/concepts/C23-pbe#Sequential rationality|sequential rationality]].

### Generic illustration

**Where consistency adds nothing: $\Gamma_2$, candidate $(R,d;\mu\le\tfrac12)$.** Let player 1 tremble to $L$ with
probability $\lambda\varepsilon$ and to $M$ with $(1-\lambda)\varepsilon$, $\lambda\in(0,1)$. Then

$$\mu^k=\frac{\lambda\varepsilon}{\lambda\varepsilon+(1-\lambda)\varepsilon}=\lambda\quad\text{for every }\varepsilon .$$

Any $\mu\in(0,1)$ (and, by letting $\lambda$ go to $0$ or $1$ along the sequence, any $\mu\in[0,1]$) is consistent.
Choosing $\mu\le\tfrac12$, the PBE is a sequential equilibrium: when both nodes are reached by the
same player's mistakes, consistency leaves the belief free.

**Where consistency bites: a three-player game** (constructed). Player 1 chooses Out, payoffs
$(1,0,0)$, or In. After In, player 2 (who sees In) chooses $a$ or $b$. Player 3 sees In but not player 2's
choice, and chooses $l$ or $r$. Payoffs $(u_1,u_2,u_3)$:

| | $l$ | $r$ |
|---|---|---|
| In, $a$ | $2,\ 2,\ 1$ | $0,\ 1,\ 0$ |
| In, $b$ | $0,\ 0,\ 0$ | $0,\ 0,\ 1$ |

Player 2's $a$ beats $b$ against both replies ($2>0$, $1>0$). Player 3's $r$ is optimal iff
$\mu(a)\cdot0+(1-\mu(a))\cdot1\ge\mu(a)\cdot1+(1-\mu(a))\cdot0$, i.e. $\mu(a)\le\tfrac12$.

- *Candidate $(\text{Out},a,r;\ \mu(a)\le\tfrac12)$.* Player 3's information set is off the path, so a weak PBE
  may set $\mu(a)\le\tfrac12$; then $r$ is optimal, $a$ is optimal for player 2, and Out ($1$) beats In ($0$ against
  $a,r$). It satisfies Requirements 15.1–15.4.
- *Consistency.* Trembles: In with probability $\varepsilon$, $b$ with probability $\eta$ (both $\to0$). Then
  $$\mu^k(a)=\frac{\varepsilon(1-\eta)}{\varepsilon(1-\eta)+\varepsilon\eta}=\frac{1-\eta}{1}\ \longrightarrow\ 1 .$$
  The common factor $\varepsilon$ cancels; what is left is player 2's equilibrium play. So $\mu(a)=1$, $r$ is not
  sequentially rational, and the candidate is **not** a sequential equilibrium (nor subgame perfect:
  after In there is a proper subgame in which player 3 must reply to $a$).
- *The sequential equilibrium.* With $\mu(a)=1$, player 3 plays $l$; player 1 compares In ($2$) with Out ($1$):
  $(\text{In},a,l;\ \mu(a)=1)$.

### Recognize it when

- "Sequential equilibrium", "consistent beliefs", "trembles", "totally mixed strategies", "Kreps–Wilson".
- Games with three or more players or stages in which an off-path information set is reached through
  one deviation followed by another player's equilibrium move.
- Selten's horse and similar trees where a weak PBE looks wrong.

### Common mistakes

- Thinking consistency always pins off-path beliefs. In a two-stage signaling game, the unused message
  is reached only by the sender's trembles, whose relative sizes are free, so every PBE belief is
  consistent.
- Letting two players' trembles be correlated or letting a non-deviator "also deviate" in the belief.
- Forgetting the limit: a belief computed at a fixed $\varepsilon$ is not the consistent belief.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Beliefs at information sets

- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Sequential rationality

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.1 Conditional values and beliefs|C7.1 Conditional values and beliefs]] · [[Listas/theory/maps/conceptual-lectures-01-09#C7.3 Incumbents who fight|C7.3 Incumbents who fight]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 6|Question 6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Bayes consistency on the path

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.1 Conditional values and beliefs|C7.1 Conditional values and beliefs]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 6|Question 6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Off-path beliefs

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 5|Question 5]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 6|Question 6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Why subgame perfection is not enough

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.1 Conditional values and beliefs|C7.1 Conditional values and beliefs]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Sequential equilibrium

- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
<!-- used-in:end -->
