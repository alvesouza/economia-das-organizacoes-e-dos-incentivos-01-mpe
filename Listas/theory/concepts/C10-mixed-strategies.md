---
tags: [theory, concept]
date: 2026-12-05
---

# Mixed strategies and the indifference principle

A mixed strategy lets a player randomize over pure strategies; a mixed-strategy Nash equilibrium is
a profile of mixtures in which every player's mixture is a best response to the others'. The single
working tool is the **indifference principle**: a player can mix only between strategies that pay
the same against the others' equilibrium mixtures, so each player's equilibrium probabilities are
pinned down by the **other** players' indifference conditions. Reach for this note when a game has
no pure equilibrium (outguessing games: inspection, penalty kicks, monitoring), when it has several
pure equilibria and a question asks for "all" equilibria, when $n$ identical players randomize over
entering, volunteering or contributing, and when a question asks why an equilibrium must exist.

**Prerequisites:** [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|probability distributions]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value and linearity]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|independence]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|comparing linear functions of a probability]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]] · [[Listas/theory/math/M03-linear-systems#One linear equation|one linear equation]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|two equations by substitution]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner solutions]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|beliefs and best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|pure equilibria in a matrix]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|dominance by mixed strategies]]
**Lecture notes:** [[Notas/L02/L02-07-mixed-strategies|L02 mixed strategies]] (Defs. 6.1–6.6, the principle of indifference with both proofs, the Battle of the Sexes, Matching Pennies, rock–paper–scissors, Gibbons's 2×2 cases) · [[Notas/L02/L02-09-existence|L02 existence]] · [[Notas/L02/L02-08-iesds-rationalizability-revisited|L02 IESDS and rationalizability revisited]] · [[Notas/L07/L07-04-threshold-strategies-purification|L07 purification]]
**Books:** Tadelis Ch. 6: §6.1 Strategies, Beliefs, and Expected Payoffs (p. 102), §6.2 Mixed-Strategy Nash Equilibrium (p. 107), §6.3 IESDS and Rationalizability Revisited (p. 114), §6.4 Nash's Existence Theorem (p. 117) · Gibbons §1.3.A Mixed Strategies (p. 29), §1.3.B Existence of Nash Equilibrium (p. 33) · MWG §8.D Nash Equilibrium (p. 246) and Appendix A (p. 260); §7.E Randomized Choices (p. 231) · Muñoz-Garcia & Toro-Gonzalez Ch. 3 (pp. 85–151).

Notation: $S_i$ player $i$'s pure strategies; $\sigma_i\in\Delta(S_i)$ a mixed strategy, $\sigma_i(s_i)$ the
probability of $s_i$; $\operatorname{supp}\sigma_i=\{s_i:\sigma_i(s_i)>0\}$; $u_i(s_i,\sigma_{-i})$ the
expected payoff of pure $s_i$ against the others' mixtures. In $2\times2$ games: rows $U,D$, columns
$L,R$; $p=\Pr(U)$, $q=\Pr(L)$; player 1's payoffs $a_{11}=u_1(U,L)$, $a_{12}=u_1(U,R)$,
$a_{21}=u_1(D,L)$, $a_{22}=u_1(D,R)$; player 2's payoffs $b_{11},b_{12},b_{21},b_{22}$ in the same
cells.

Two games are used as running illustrations (neither comes from a list):

| G1 (no pure equilibrium) | $L$ | $R$ |
|---|---|---|
| $U$ | $5,\ -1$ | $1,\ 3$ |
| $D$ | $2,\ 3$ | $6,\ 0$ |

| G2 (coordination) | $S$ | $H$ |
|---|---|---|
| $S$ | $6,\ 6$ | $0,\ 4$ |
| $H$ | $4,\ 0$ | $3,\ 3$ |

## Mixed strategies and expected payoffs

### Statement

A mixed strategy is a probability distribution over $S_i$: $\sigma_i(s_i)\ge0$ and
$\sum_{s_i}\sigma_i(s_i)=1$. Players randomize **independently**, so the probability of a pure profile
is the product of the individual probabilities, and

$$u_i(s_i,\sigma_{-i})=\sum_{s_{-i}}\Bigl(\prod_{j\ne i}\sigma_j(s_j)\Bigr)u_i(s_i,s_{-i}),\qquad
u_i(\sigma_i,\sigma_{-i})=\sum_{s_i}\sigma_i(s_i)\,u_i(s_i,\sigma_{-i}).$$

In a $2\times2$ game player 1's expected payoff is **linear in his own mixing probability**:

$$U_1(p,q)=E_D(q)+p\,\bigl[E_U(q)-E_D(q)\bigr],\quad E_U(q)=a_{11}q+a_{12}(1-q),\quad E_D(q)=a_{21}q+a_{22}(1-q).$$

### Intuition

A mixed strategy's payoff is a weighted average of the payoffs of the pure strategies in it. A weighted
average can never exceed its largest term, so mixing never beats the best pure strategy; it can only
tie with it. Linearity in $p$ means the graph of $U_1$ against $p$ is a straight line: it is maximized at
$p=1$ if it slopes up, at $p=0$ if it slopes down, and everywhere if it is flat.

### Derivation

1. **Expected value of a lottery** ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]):
   the expected payoff is the sum over outcomes of probability times payoff.
2. **Joint probabilities under independence**
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]): $\Pr(U\text{ and }L)=pq$,
   $\Pr(U,R)=p(1-q)$, $\Pr(D,L)=(1-p)q$, $\Pr(D,R)=(1-p)(1-q)$. The four sum to
   $p[q+(1-q)]+(1-p)[q+(1-q)]=p+(1-p)=1$.
3. **Player 1's expected payoff:**
   $$U_1=pq\,a_{11}+p(1-q)a_{12}+(1-p)q\,a_{21}+(1-p)(1-q)a_{22}.$$
   Group the terms with $p$ and with $1-p$ (factor out): $U_1=p\,E_U(q)+(1-p)\,E_D(q)$.
4. **Rewrite as a line in $p$:** expand $(1-p)E_D=E_D-pE_D$, so
   $U_1=E_D(q)+p\,[E_U(q)-E_D(q)]$: intercept $E_D(q)$, slope $\Delta_1(q)=E_U(q)-E_D(q)$.
5. **Maximizing a line over $[0,1]$**
   ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]];
   [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02, corners]]):
   if $\Delta_1>0$ the maximum is at $p=1$; if $\Delta_1<0$, at $p=0$; if $\Delta_1=0$, every $p$ is
   a maximizer.
6. **General weighted-average bound.** For weights $\sigma(s)\ge0$ summing to 1 and numbers $v(s)$
   with maximum $v^{\max}$: $\sum_s\sigma(s)v(s)\le\sum_s\sigma(s)v^{\max}=v^{\max}$ (replace each
   $v(s)$ by the larger $v^{\max}$; the weights are non-negative, so the inequality keeps its
   direction).

### Generic illustration

G1, player 1: $E_U(q)=5q+1\cdot(1-q)=1+4q$, $E_D(q)=2q+6(1-q)=6-4q$, so
$U_1(p,q)=6-4q+p(8q-5)$.

- Against $q=0.3$: slope $8(0.3)-5=-2.6<0$, so $p=0$ (play $D$), worth $6-1.2=4.8$.
- Against $q=0.8$: slope $1.4>0$, so $p=1$ (play $U$), worth $1+3.2=4.2$.
- Against $q=\tfrac58$: slope $0$; every $p$ earns $6-\tfrac52=3.5$.

A three-strategy check: if player 2 had a third column $M$ and mixed $(\tfrac12,\tfrac14,\tfrac14)$ over
$(L,M,R)$ with $u_1(U,M)=4$, then $u_1(U,\sigma_2)=\tfrac12\cdot5+\tfrac14\cdot4+\tfrac14\cdot1=3.75$.

### Recognize it when

- "Randomize", "with probability $p$", "expected payoff", "mixed strategy", "beliefs about the other's
  play".
- A matrix game in which a question asks for the payoff of a strategy against a mixture.

### Common mistakes

- Multiplying a player's own probabilities across his strategies; the products are across
  **different** players.
- Writing $U_1=E_U\cdot E_D$ or squaring probabilities: the payoff is linear, not quadratic, in $p$.
- Forgetting the $(1-q)$ weights, or attaching them to the wrong column.
- Assuming players' randomizations are correlated (they are independent unless the question says
  otherwise).

## The indifference principle

### Statement

$\sigma^*$ is a Nash equilibrium **if and only if**, for every player $i$:

1. every pure strategy in the support earns the same expected payoff:
   $u_i(s_i,\sigma_{-i}^*)=u_i(\sigma^*)$ for all $s_i\in\operatorname{supp}\sigma_i^*$;
2. no pure strategy outside the support earns more:
   $u_i(s_i,\sigma_{-i}^*)\le u_i(\sigma^*)$ for all $s_i\notin\operatorname{supp}\sigma_i^*$.

Consequences: (a) to test a candidate it is enough to check deviations to **pure** strategies;
(b) player $i$'s indifference is an equation in the **other** players' probabilities, so a player's
equilibrium mixture is determined by the opponents' payoffs, not his own.

### Intuition

If one strategy in my support paid strictly more than another, I would move the probability from the
worse to the better and gain: so I can only be willing to randomize when I do not care which strategy
comes out. Since my payoffs depend on what the others do, it is **their** mixture that has to make me
indifferent.

### Derivation

1. **Necessity of (1).** Suppose $s',s''\in\operatorname{supp}\sigma_i^*$ with
   $u_i(s'',\sigma_{-i}^*)>u_i(s',\sigma_{-i}^*)$. Build $\hat\sigma_i$ by moving all the weight of $s'$
   onto $s''$. By linearity (previous section) the payoff changes by
   $\sigma_i^*(s')\,[u_i(s'',\sigma_{-i}^*)-u_i(s',\sigma_{-i}^*)]$, a positive number times a positive
   number, so it rises: $\sigma_i^*$ was not a best response. Hence all support strategies pay the
   same, and the mixture, a weighted average of equal numbers, pays that same amount.
2. **Necessity of (2).** If some $s\notin\operatorname{supp}\sigma_i^*$ paid more than $u_i(\sigma^*)$,
   putting all weight on $s$ would pay more.
3. **Sufficiency.** (1) and (2) together say $u_i(s_i,\sigma_{-i}^*)\le u_i(\sigma^*)$ for **every**
   pure $s_i$. For any mixture $\sigma_i$, by the weighted-average bound,
   $u_i(\sigma_i,\sigma_{-i}^*)=\sum\sigma_i(s_i)u_i(s_i,\sigma_{-i}^*)\le\sum\sigma_i(s_i)u_i(\sigma^*)=u_i(\sigma^*)$.
   So $\sigma_i^*$ is a best response, for every $i$: a Nash equilibrium.
4. **Equality case of the bound.** $\sum\sigma(s)v(s)=v^{\max}$ iff
   $\sum\sigma(s)[v^{\max}-v(s)]=0$; every term is $\ge0$, so every term is 0, so $\sigma(s)>0$ only where
   $v(s)=v^{\max}$. This is (1)–(2) in one line: **the best responses to $\sigma_{-i}$ are exactly the
   mixtures over the best pure responses.**
5. **Whose probability is pinned.** In a $2\times2$ game, player 1's condition (1) is
   $E_U(q)=E_D(q)$: an equation in $q$ only. Player 1's own $p$ does not appear, so it is fixed by player
   2's condition, an equation in $p$ only.

### Generic illustration

G1. Suppose player 2 plays $q=\tfrac12$. Then $E_U=3$ and $E_D=4$. A player 1 who mixes
$p=\tfrac12$ earns $3.5$; moving all weight to $D$ earns $4$. So $(\cdot,q=\tfrac12)$ cannot be part of an
equilibrium in which player 1 mixes. Player 1 is willing to mix only at $q$ solving
$1+4q=6-4q$, i.e. $q=\tfrac58$; this is a condition on **player 2's** behaviour.

### Recognize it when

- "Find the mixed-strategy equilibrium", "what probability makes the other indifferent?", "verify that
  this profile is an equilibrium".
- A comparative-statics question asks how a **player's own** payoff parameter moves **his** equilibrium
  probability (answer: through the other's indifference, often not at all).

### Common mistakes

- Solving player 1's indifference for $p$: it contains only $q$.
- Saying a player mixes "in order to make the other indifferent": it is an equilibrium consequence, not
  the player's motive; each player is simply indifferent.
- Skipping condition (2): a strategy left out of the support may still pay more.
- Requiring the mixing player to strictly prefer the mixture: in equilibrium he is exactly
  indifferent among his support strategies.

## Solving 2x2 games

### Statement

**Procedure.** (1) Find pure equilibria by marking best responses
([[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05]]). (2) Check for
dominant strategies. (3) For a fully mixed equilibrium, solve each player's indifference for the
**other** player's probability:

$$q^*=\frac{a_{22}-a_{12}}{(a_{11}-a_{21})+(a_{22}-a_{12})},\qquad
p^*=\frac{b_{22}-b_{21}}{(b_{11}-b_{12})+(b_{22}-b_{21})}.$$

With $\alpha=a_{11}-a_{21}$ and $\beta=a_{22}-a_{12}$: $q^*\in(0,1)$ **iff $\alpha$ and $\beta$ are
both positive or both negative**, i.e. iff player 1 has no weakly dominant pure strategy. Player 1's
equilibrium payoff is $\dfrac{a_{11}a_{22}-a_{12}a_{21}}{\alpha+\beta}$. Generic $2\times2$ games have
one or three equilibria.

### Intuition

$\alpha$ is how much player 1 prefers $U$ when the column is $L$; $\beta$ is how much he prefers $D$
when the column is $R$. If both are positive, he wants to "match" and is indifferent at one
intermediate belief; if they have opposite signs, one row is better whatever the column, and no belief
makes him indifferent.

### Derivation

1. **Player 1's indifference** ([[Listas/theory/math/M03-linear-systems#One linear equation|M03]]):
   $a_{11}q+a_{12}(1-q)=a_{21}q+a_{22}(1-q)$. Expand: $a_{11}q+a_{12}-a_{12}q=a_{21}q+a_{22}-a_{22}q$.
   Collect $q$ on the left, constants on the right: $q(a_{11}-a_{12}-a_{21}+a_{22})=a_{22}-a_{12}$.
   Divide by the bracket (assumed non-zero): $q^*=\frac{\beta}{\alpha+\beta}$.
2. **Player 2's indifference** between columns: $b_{11}p+b_{21}(1-p)=b_{12}p+b_{22}(1-p)$; the same
   steps give $p^*=\frac{b_{22}-b_{21}}{(b_{11}-b_{12})+(b_{22}-b_{21})}$.
3. **When is $q^*\in(0,1)$?** Case analysis
   ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]):
   - $\alpha,\beta>0$: numerator and denominator positive, and $\beta<\alpha+\beta$: $q^*\in(0,1)$.
   - $\alpha,\beta<0$: $q^*=\frac{|\beta|}{|\alpha|+|\beta|}\in(0,1)$.
   - $\alpha>0>\beta$: if $\alpha+\beta>0$ then $q^*<0$; if $\alpha+\beta<0$ then $q^*>0$ but
     $1-q^*=\frac{\alpha}{\alpha+\beta}<0$, so $q^*>1$. Either way, outside $(0,1)$. Same for
     $\alpha<0<\beta$.
   - $\alpha=0$ or $\beta=0$: $q^*\in\{0,1\}$ or undefined; a row is weakly dominant.
4. **Equilibrium payoff.** $E_U(q^*)=a_{12}+(a_{11}-a_{12})\frac{\beta}{\alpha+\beta}$. Over the common
   denominator, the numerator is
   $a_{12}(a_{11}-a_{21}+a_{22}-a_{12})+(a_{11}-a_{12})(a_{22}-a_{12})$. Expand both products:
   $a_{12}a_{11}-a_{12}a_{21}+a_{12}a_{22}-a_{12}^2+a_{11}a_{22}-a_{11}a_{12}-a_{12}a_{22}+a_{12}^2$.
   Cancel pairs: $a_{11}a_{22}-a_{12}a_{21}$.
5. **Always check** that the probabilities lie strictly inside $(0,1)$ and list the pure equilibria
   as well; the full answer to "find all equilibria" is the union.

### Generic illustration

**G1.** Pure: $(U,L)$: player 2 prefers $R$ ($3>-1$). $(U,R)$: player 1 prefers $D$ ($6>1$). $(D,R)$:
player 2 prefers $L$ ($3>0$). $(D,L)$: player 1 prefers $U$ ($5>2$). No pure equilibrium.
Player 1: $\alpha=5-2=3$, $\beta=6-1=5$, so $q^*=\tfrac58$. Player 2: $E_L(p)=-p+3(1-p)=3-4p$,
$E_R(p)=3p$, equal at $p^*=\tfrac37$; formula: $\frac{0-3}{(-1-3)+(0-3)}=\frac{-3}{-7}$ ✓.
Payoffs: player 1 $\frac{5\cdot6-1\cdot2}{8}=3.5$ (check $E_U(\tfrac58)=\tfrac{25}8+\tfrac38=3.5$);
player 2 $3p^*=\tfrac97$.

**G2.** Pure equilibria $(S,S)$ and $(H,H)$ (each is a mutual best response). Mixed: $\alpha=6-4=2$,
$\beta=3-0=3$, so $q^*=\tfrac35$, and by symmetry $p^*=\tfrac35$. Payoff
$\frac{6\cdot3-0\cdot4}{5}=3.6$ each. Three equilibria; the mixed one pays less than $(S,S)$ but more
than $(H,H)$.

### Recognize it when

- A $2\times2$ matrix and "find all Nash equilibria (pure and mixed)".
- "Penalty kicks", "inspection", "audit", "monitor or not", "attack or defend": games in which one
  player wants to match and the other to mismatch.

### Common mistakes

- Reporting $p^*$ as the solution of player 1's own indifference (the roles are swapped).
- Stopping after the mixed equilibrium and forgetting the pure ones (G2 has three).
- Accepting a "probability" outside $[0,1]$ instead of concluding that no fully mixed equilibrium
  exists.
- Mixing up which cell each $a$ or $b$ refers to; write $E_U$ and $E_D$ out before using the formula.

## Larger games and supports

### Statement

In a finite game, a mixed equilibrium is found by **support enumeration**: guess the supports
$T_1\subseteq S_1$, $T_2\subseteq S_2$; solve the indifference equations of each player over his
support, together with the adding-up constraints; keep the solution only if (i) every probability on
the supports is strictly positive and (ii) no strategy outside a support earns more. A strictly
dominated strategy (by a pure **or a mixed** strategy) is never in the support of an equilibrium, so
eliminate such strategies first. In nondegenerate games the two supports have the same size.

### Intuition

Each guess of supports turns the problem into linear equations. Player 1's support of size $k$ gives
$k-1$ indifference equations on player 2's probabilities, plus one adding-up equation: that pins down
a mixture over $k$ of player 2's strategies, which is why the supports tend to have equal size.
IESDS shrinks the list of supports to try.

### Derivation

1. **Counting equations** ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]).
   If $|T_1|=k$, player 1's indifference $u_1(s,\sigma_2)=u_1(s',\sigma_2)$ for all $s,s'\in T_1$ is
   $k-1$ equations; with $\sum_{t\in T_2}\sigma_2(t)=1$ that is $k$ equations in $|T_2|$ unknowns. For a
   unique generic solution, $|T_2|=k$; the symmetric argument for player 2 gives $|T_1|=|T_2|$.
2. **Dominated strategies get zero weight.** If $s$ is strictly dominated by $\sigma_i'$, then for
   every $\sigma_{-i}$, $u_i(s,\sigma_{-i})<u_i(\sigma_i',\sigma_{-i})\le\max_{t}u_i(t,\sigma_{-i})$ (the
   weighted-average bound), so $s$ is never a best pure response and by the indifference principle it
   cannot be in a support ([[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03]]).
3. **Full support in a $3\times3$ game.** Player 2 mixes $(x,y,z)$ with $x+y+z=1$; player 1's
   indifference $E_T=E_M=E_B$ is two equations; with adding-up, three linear equations in three
   unknowns. Solve by substitution and check positivity; then do the same for player 1's mixture.

### Generic illustration

A zero-sum game (player 2's payoff is minus player 1's), player 1's payoffs:

| | $L$ | $C$ | $R$ |
|---|---|---|---|
| $T$ | 0 | 2 | $-1$ |
| $M$ | $-1$ | 0 | 3 |
| $B$ | 1 | $-2$ | 0 |

No pure equilibrium: best replies cycle $L\to B\to C\to T\to R\to M\to L$.

**Full support, player 2's mixture $(x,y,z)$.** $E_T=2y-z$, $E_M=-x+3z$, $E_B=x-2y$.
- $E_T=E_M$: $2y-z=-x+3z\Rightarrow x+2y=4z$.
- $E_T=E_B$: $2y-z=x-2y\Rightarrow x=4y-z$.
- Substitute: $4y-z+2y=4z\Rightarrow z=\tfrac65y$, then $x=4y-\tfrac65y=\tfrac{14}5y$.
- Adding up: $\tfrac{14}5y+y+\tfrac65y=5y=1\Rightarrow y=\tfrac15$, $x=\tfrac{14}{25}$, $z=\tfrac6{25}$, all
  positive. Common value $E_T=\tfrac25-\tfrac6{25}=\tfrac4{25}$.

**Player 1's mixture $(r,s,t)$** makes player 2 indifferent, i.e. equalizes player 1's expected
payoff across columns: $L$: $t-s$; $C$: $2r-2t$; $R$: $3s-r$. From $t-s=3s-r$: $t=4s-r$. From
$t-s=2r-2t$: $3t=2r+s\Rightarrow12s-3r=2r+s\Rightarrow r=\tfrac{11}5s$, $t=\tfrac95s$. Adding up:
$5s=1$, so $(r,s,t)=(\tfrac{11}{25},\tfrac5{25},\tfrac9{25})$. Check: every column gives player 1
$\tfrac4{25}$ ✓.

**A support that fails.** Try $T_1=\{T,M\}$, $T_2=\{L,R\}$ with $\Pr(L)=x$. Player 1 indifferent:
$-(1-x)=-x+3(1-x)\Rightarrow x-1=3-4x\Rightarrow x=\tfrac45$. Then $E_T=E_M=-\tfrac15$, but
$E_B=x=\tfrac45>-\tfrac15$: condition (ii) fails, so this support is rejected.

### Recognize it when

- A $3\times3$ (or larger) matrix and "find a mixed equilibrium", "is there an equilibrium in which
  player 1 mixes over only two strategies?".
- Rock–paper–scissors-like cycles of best replies.

### Common mistakes

- Solving the indifference equations and forgetting to test the strategies left out of the support.
- Accepting zero or negative probabilities for strategies assumed to be in the support.
- Trying supports that contain a strictly dominated strategy.
- Writing only one indifference equation for a player who mixes over three strategies.

## Symmetric mixed equilibria with n players

### Statement

$n$ identical players each choose between two actions, $A$ (act: enter, volunteer, contribute) and
$B$. In a **symmetric mixed equilibrium** each plays $A$ with the same probability $p\in(0,1)$, and $p$
solves the indifference condition

$$\mathbb E[u(A)\mid\text{others mix }p]=\mathbb E[u(B)\mid\text{others mix }p],$$

where the expectations run over the number $K$ of **other** players choosing $A$, which is binomial:
$\Pr(K=k)=\binom{n-1}{k}p^k(1-p)^{n-1-k}$. In particular $\Pr(\text{no other plays }A)=(1-p)^{n-1}$
and $\Pr(\text{at least one other does})=1-(1-p)^{n-1}$.

**Volunteer's dilemma.** Each gets $v$ if at least one volunteers; a volunteer pays $c$, $0<c<v$. The
symmetric mixed equilibrium is
$$p^*=1-\Bigl(\frac cv\Bigr)^{\frac1{n-1}},\qquad \Pr(\text{nobody volunteers})=\Bigl(\frac cv\Bigr)^{\frac n{n-1}},$$
so each player volunteers less as $n$ grows, and the probability that nobody does **rises** with $n$,
toward $\frac cv$.

### Intuition

Each player only needs to worry about the event in which he is pivotal, here "nobody else acts". In a
symmetric equilibrium that event must be just likely enough to make him indifferent. With more players
the same pivotal probability is reached with a smaller individual $p$, and the group as a whole ends up
less likely to act: the bystander effect.

### Derivation

1. **Independence** ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06]]):
   each other player chooses $B$ with probability $1-p$, independently, so all $n-1$ choose $B$ with
   probability $(1-p)\times\dots\times(1-p)=(1-p)^{n-1}$.
2. **Complement:** "at least one other chooses $A$" is the complement of "none does":
   $1-(1-p)^{n-1}$ ([[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06]]).
3. **Volunteer's payoffs.** Volunteering: $v-c$ for sure. Not volunteering: $v$ if at least one other
   volunteers, 0 otherwise, so $v[1-(1-p)^{n-1}]$.
4. **Why a symmetric equilibrium must be mixed.** If everybody volunteered for sure, each would gain $c$
   by not volunteering; if nobody did, each would gain $v-c>0$ by volunteering. So $p\in(0,1)$ and the
   indifference principle applies.
5. **Indifference:** $v-c=v-v(1-p)^{n-1}$. Subtract $v$ and multiply by $-1$:
   $v(1-p)^{n-1}=c$. Divide by $v>0$: $(1-p)^{n-1}=\frac cv$.
6. **Solve.** Raise both sides to the power $\frac1{n-1}$ (both sides positive):
   $1-p=(c/v)^{1/(n-1)}$, so $p^*=1-(c/v)^{1/(n-1)}$. Uniqueness: $(1-p)^{n-1}$ falls strictly from 1 to
   0 on $[0,1]$, and $c/v\in(0,1)$, so it crosses $c/v$ exactly once.
7. **Nobody volunteers:** $(1-p^*)^n=\bigl((c/v)^{1/(n-1)}\bigr)^n=(c/v)^{n/(n-1)}$ (powers multiply).
8. **Limits.** As $n\to\infty$, $\frac1{n-1}\to0$, so $(c/v)^{1/(n-1)}\to(c/v)^0=1$ and $p^*\to0$; and
   $\frac n{n-1}\to1$, so $\Pr(\text{nobody})\to\frac cv$. Since $\frac cv<1$, the exponent
   $\frac n{n-1}$ falls toward 1 as $n$ rises, which makes $(c/v)^{n/(n-1)}$ **rise**.
9. **General binomial form.** When payoffs depend on how many others act, write
   $\mathbb E[u(A)]=\sum_k\Pr(K=k)\,u(A,k)$ and likewise for $B$, with the binomial weights; the
   pivotal-event shortcut above is the special case where only $k=0$ matters.
10. **Pure equilibria too.** The game also has asymmetric pure equilibria (exactly one volunteer); a
    question asking for "all" equilibria needs both kinds.

### Generic illustration

$v=9$, $c=1$, so $\frac cv=\frac19$.

| $n$ | $(1-p^*)$ | $p^*$ | $\Pr(\text{nobody})=(1-p^*)^n$ |
|---|---|---|---|
| 2 | $\frac19$ | $\frac89\approx0.889$ | $\frac1{81}\approx0.012$ |
| 3 | $\frac13$ | $\frac23\approx0.667$ | $\frac1{27}\approx0.037$ |
| 5 | $9^{-1/4}\approx0.577$ | $\approx0.423$ | $\approx0.064$ |
| $\to\infty$ | $\to1$ | $\to0$ | $\to\frac19\approx0.111$ |

Check $n=3$: not volunteering pays $9[1-(\tfrac13)^2]=9\cdot\tfrac89=8=v-c$ ✓.

### Recognize it when

- "$n$ identical players", "each enters / volunteers / contributes with the same probability",
  "symmetric mixed-strategy equilibrium".
- Payoffs depend on **how many** others take an action (at least one, exactly $k$, at least $k$).

### Common mistakes

- Using $(1-p)^n$ instead of $(1-p)^{n-1}$ in a player's own indifference: he conditions on the
  **others**.
- Treating "at least one other" as $(n-1)p$ instead of $1-(1-p)^{n-1}$.
- Forgetting the pure asymmetric equilibria when asked for all equilibria.
- Concluding that more players make provision more likely because there are more potential
  volunteers.

## Best-response diagrams

### Statement

In a $2\times2$ game, plot player 1's probability $p$ against player 2's probability $q$ in the unit
square. With $\Delta_1(q)=E_U(q)-E_D(q)=(\alpha+\beta)q-\beta$,

$$BR_1(q)=\begin{cases}\{1\}&\Delta_1(q)>0,\\ [0,1]&\Delta_1(q)=0,\\ \{0\}&\Delta_1(q)<0,\end{cases}$$

a step function with a **vertical segment** at $q^*$ when player 1 has no dominant strategy, and a
horizontal line at $p=0$ or $p=1$ when he has one. Player 2's correspondence is drawn in the same
square. **The Nash equilibria are exactly the points where the two graphs intersect.**

### Intuition

Each player's best response flips from one pure strategy to the other at the belief that makes him
indifferent, and at that belief any mixture is optimal; the vertical piece is where mixing is allowed.
An equilibrium needs both players to be on their best responses at once, which is a crossing.

### Derivation

1. **The slope as a line in $q$.** $\Delta_1(q)=a_{11}q+a_{12}(1-q)-a_{21}q-a_{22}(1-q)=(a_{11}-a_{21})q-(a_{22}-a_{12})(1-q)=\alpha q-\beta(1-q)=(\alpha+\beta)q-\beta$.
2. **Sign of $\Delta_1$.** If $\alpha+\beta>0$: $\Delta_1>0\iff q>\frac\beta{\alpha+\beta}=q^*$ (divide by a
   positive number). If $\alpha+\beta<0$: dividing flips the inequality, $\Delta_1>0\iff q<q^*$
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]).
3. **Four shapes for player 1** (Gibbons's cases, see [[Notas/L02/L02-07-mixed-strategies|L02 mixed strategies]] §6):
   $\alpha,\beta>0$: $p=0$ for $q<q^*$, vertical at $q^*$, $p=1$ for $q>q^*$ ("matching");
   $\alpha,\beta<0$: the reverse ("mismatching"); $\alpha>0>\beta$ with $\alpha+\beta$ either sign: $U$
   strictly dominant, $p=1$ everywhere; $\alpha<0<\beta$: $p=0$ everywhere.
4. **Same for player 2**, with roles of $p$ and $q$ swapped: its vertical segment is a **horizontal**
   segment at $p^*$ in a $(q,p)$ diagram.
5. **Reading equilibria** ([[Listas/theory/math/M03-linear-systems#Intersection of two lines on a graph|M03]]):
   a point $(q,p)$ on both graphs has $p\in BR_1(q)$ and $q\in BR_2(p)$, which is the definition of a Nash
   equilibrium ([[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04]]).

### Generic illustration

Axes: $q$ horizontal, $p$ vertical.

- **G1.** Player 1 ($\alpha+\beta=8>0$): $p=0$ for $q<\tfrac58$, vertical at $q=\tfrac58$, $p=1$ for
  $q>\tfrac58$. Player 2: $E_L-E_R=3-7p$, so $q=1$ for $p<\tfrac37$, any $q$ at $p=\tfrac37$, $q=0$ for
  $p>\tfrac37$. The graphs cross once, at $(q,p)=(\tfrac58,\tfrac37)$: one equilibrium, mixed.
- **G2.** Player 1: $p=0$ for $q<\tfrac35$, $p=1$ for $q>\tfrac35$; player 2 the mirror image. They cross
  three times: $(0,0)$ $=(H,H)$, $(1,1)=(S,S)$ and $(\tfrac35,\tfrac35)$.
- **Dominance.** Replace player 1's payoffs in G1 by $u_1(U,\cdot)=(5,7)$: now $\alpha=3>0$ and
  $\beta=6-7=-1<0$, $U$ is strictly dominant, $BR_1\equiv1$, and the only crossing is at $p=1$ with player
  2's best reply to $U$, $q=0$: the pure equilibrium $(U,R)$.

### Recognize it when

- "Draw the best-response functions (correspondences)", "show graphically that the equilibrium is
  unique / that there are three equilibria".
- A comparative-statics question on how a payoff change shifts an equilibrium probability: move the
  vertical segment and see which coordinate of the crossing changes.

### Common mistakes

- Putting a player's own probability on the wrong axis, or drawing $BR_2$ as a function of $q$.
- Omitting the vertical (or horizontal) segment at the indifference belief.
- Reading equilibria off the crossing of the two **payoff lines** $E_U(q)$, $E_D(q)$: that crossing gives
  only $q^*$, not an equilibrium.
- Missing the corner crossings, which are the pure equilibria.

## Existence of Nash equilibrium

### Statement

**Nash's theorem.** Every game with finitely many players and finitely many pure strategies has at
least one Nash equilibrium, possibly in mixed strategies.

A Nash equilibrium is a **fixed point** of the joint best-response correspondence
$BR(\sigma)=BR_1(\sigma_{-1})\times\dots\times BR_n(\sigma_{-n})$: $\sigma^*\in BR(\sigma^*)$. Kakutani's
theorem gives a fixed point when the domain is non-empty, compact and convex and $BR$ is non-empty,
convex-valued and has a closed graph; mixed strategies deliver all of these in finite games. For
continuous strategy sets, a pure equilibrium exists when strategy sets are compact intervals and each
payoff is continuous and quasi-concave in the player's own strategy. Existence is not uniqueness, and
existence can fail when these conditions fail (discontinuous payoffs, as in Bertrand with unequal
costs; non-compact strategy sets).

### Intuition

Without mixing, best responses jump from one pure strategy to another and can leap over each other
(Matching Pennies). Mixing fills the gap: at the switching belief every mixture is a best response, so
the graph of best responses has no holes, and two such connected graphs spanning the square must
cross.

### Derivation

**Every $2\times2$ game has an equilibrium**, by cases on player 1's $(\alpha,\beta)$ and player 2's
$(\gamma,\delta)$ with $\gamma=b_{11}-b_{12}$ (player 2's gain from $L$ over $R$ against $U$) and
$\delta=b_{22}-b_{21}$ (gain from $R$ over $L$ against $D$)
([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]):

1. **Some player has a weakly dominant pure strategy** (e.g. $\alpha\ge0$ and $\beta\le0$, so $U$ is
   weakly better against both columns). Let the other player best-respond to it; the dominant strategy
   is a best response to anything, so the pair is a pure equilibrium.
2. **Both "match"** ($\alpha,\beta>0$ and $\gamma,\delta>0$): $(U,L)$ is an equilibrium, since $U$ is
   better against $L$ ($\alpha>0$) and $L$ is better against $U$ ($\gamma>0$).
3. **Both "mismatch"** ($\alpha,\beta<0$, $\gamma,\delta<0$): $(U,R)$ is an equilibrium: $\beta<0$
   means $U$ is better against $R$, $\gamma<0$ means $R$ is better against $U$.
4. **One matches, one mismatches** (e.g. $\alpha,\beta>0$, $\gamma,\delta<0$): no pure equilibrium (the
   best replies cycle), but by [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games]] step 3 both $q^*$ and $p^*$ lie in $(0,1)$, and
   by the indifference principle the pair is an equilibrium.

The cases exhaust all games (each player either has a weakly dominant strategy or has $\alpha,\beta$ of
the same strict sign), so an equilibrium always exists.

**Why mixed strategies make Kakutani apply.** (a) $\Delta(S_i)$ is a simplex: closed, bounded and
convex. (b) $BR_i(\sigma_{-i})$ is the set of mixtures over the best pure replies (equality case of the
weighted-average bound), and a mixture of such mixtures is again one, so the set is convex. (c) Expected
payoffs are continuous in all probabilities (they are polynomials), which gives the closed graph.
The formal fixed-point argument is in [[Notas/L02/L02-09-existence|L02 existence]].

**A failure.** "Each player names a number in $[0,1)$; the higher number wins 1, ties split": for any
number named, a slightly higher one is better and there is no largest number below 1, so no best
response exists, as with the Bertrand undercut
([[Listas/theory/concepts/C08-bertrand#Asymmetric costs and discrete prices|C08]]). The strategy set is
not closed.

### Generic illustration

- G1 is case 4 (player 1 matches, $\alpha,\beta>0$; player 2 mismatches, $\gamma=-1-3=-4<0$,
  $\delta=0-3=-3<0$): no pure equilibrium, one mixed.
- G2 is case 2: pure equilibria exist, and a mixed one as well.
- Three firms choosing locations on a line with share payoffs have no pure equilibrium
  ([[Listas/theory/concepts/C09-hotelling#Discrete locations and more players|C09]]); the game is not
  finite, but an equilibrium in mixed strategies exists.

### Recognize it when

- "Show that an equilibrium exists", "why must this game have an equilibrium?", "does a pure-strategy
  equilibrium exist?", "prove that every $2\times2$ game has a (possibly mixed) equilibrium".
- A continuous game with a jump in payoffs, where a question asks why no equilibrium is found.

### Common mistakes

- Reading Nash's theorem as guaranteeing a **pure** equilibrium.
- Applying it to games with infinite strategy sets or discontinuous payoffs without checking the
  conditions.
- Inferring uniqueness from existence.
- Forgetting that a pure equilibrium is also a (degenerate) mixed equilibrium, so it counts.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Mixed strategies and expected payoffs

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#22. MWG 8.B.7|22. MWG 8.B.7]] · [[Listas/theory/maps/pratica-lecture-01#23. MWG 8.B.3|23. MWG 8.B.3]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#15. Muñoz-Garcia Ex. 9|15. Muñoz-Garcia Ex. 9]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### The indifference principle

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.1 What a Nash equilibrium adds to rationality|C2.1 What a Nash equilibrium adds to rationality]] · [[Listas/theory/maps/conceptual-lectures-01-09#C3.2 Testing ``work or shirk?''|C3.2 Testing ``work or shirk?'']]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#14. Gibbons 1.14|14. Gibbons 1.14]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]] · [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Solving 2x2 games

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.2 Does a message help Alex and Chris meet?|C2.2 Does a message help Alex and Chris meet?]] · [[Listas/theory/maps/conceptual-lectures-01-09#C3.2 Testing ``work or shirk?''|C3.2 Testing ``work or shirk?'']] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.2 What if preparation were secret?|C4.2 What if preparation were secret?]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 7|Question 7]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Mock exam G2 (L4-6):** [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 1|Question 1]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6#Question 8|Question 8]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#13. Tadelis 9.4|13. Tadelis 9.4]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 7|Question 7]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]

### Larger games and supports

- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 5|Question 5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#9. Gibbons 4.2|9. Gibbons 4.2]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 2|Question 2]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Symmetric mixed equilibria with n players

- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]] · [[Listas/theory/maps/pratica-lecture-02#16. Tadelis 6.8|16. Tadelis 6.8]]

### Best-response diagrams

- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 7|Question 7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|1. Muñoz-Garcia Ex. 2 (Ch. 2)]] · [[Listas/theory/maps/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|6. Muñoz-Garcia Ex. 1 (Ch. 3)]] · [[Listas/theory/maps/pratica-lecture-02#7. Tadelis 6.1|7. Tadelis 6.1]] · [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 4|Question 4]] · [[Listas/theory/maps/ps-1#Question 7|Question 7]]

### Existence of Nash equilibrium

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C2.4 Three student claims, three missing pieces|C2.4 Three student claims, three missing pieces]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 8|Question 8]] · [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 10|Question 10]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#8. Gibbons 1.12|8. Gibbons 1.12]] · [[Listas/theory/maps/pratica-lecture-02#21. MWG 8.D.6|21. MWG 8.D.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]]
<!-- used-in:end -->
