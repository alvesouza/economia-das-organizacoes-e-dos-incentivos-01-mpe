---
tags: [theory, concept]
date: 2026-12-05
---

# Bayesian games and Bayesian Nash equilibrium

In many games a player knows something the others do not: a firm knows its own cost, a bidder its
own value, a seller the quality of what it sells. A Bayesian game models this with **types**: Nature
draws each player's type from a commonly known distribution, each player sees only its own, and
then everyone moves. A strategy becomes a plan that says what each type would do, and an equilibrium
asks every type to best-respond to its beliefs about the others' types. This note builds the model
(Harsanyi's transformation), the strategies and the expected payoffs, the equilibrium concept, and the
three workhorse techniques: solving type by type in finite games, threshold strategies with
continuous types, and first-order conditions per type with expectations (Cournot with private costs).
It continues with Harsanyi's reading of mixed strategies as pure strategies of slightly uncertain
types, and ends with voting, where each voter must condition on the event that its vote is pivotal.
Reach for it when a statement says a player "privately knows", "is of type", "with probability
$\theta$ the cost is", or "values are drawn independently from".

**Prerequisites:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · normal form]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash equilibrium]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|C11 · information sets]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · Cournot]] · [[Listas/theory/math/M06-probability#Conditional probability|M06 · conditional probability]] · [[Listas/theory/math/M06-probability#Bayes' rule|M06 · Bayes' rule]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] · [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07 · uniform distribution]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]].
**Lecture notes:** [[Notas/L07/L07-01-bayesian-games-harsanyi|L07 · Bayesian games and Harsanyi]] · [[Notas/L07/L07-02-bayesian-nash-equilibrium|L07 · Bayesian Nash equilibrium]] · [[Notas/L07/L07-03-cournot-private-costs|L07 · Cournot with private costs]] · [[Notas/L07/L07-04-threshold-strategies-purification|L07 · threshold strategies and purification]].
**Books:** Tadelis Ch. 12, §12.1 Strategic Representation of Bayesian Games (p. 246: 12.1.1 p. 246, 12.1.2 Deriving Posteriors from a Common Prior p. 247, 12.1.3 Strategies and Bayesian Nash Equilibrium p. 249), §12.2 Examples (p. 252: 12.2.1 Teenagers and the Game of Chicken p. 252, 12.2.2 Study Groups p. 255), §12.5 Mixed Strategies Revisited: Harsanyi's Interpretation (p. 264); Gibbons §3.1 (p. 144: 3.1.A Cournot Competition under Asymmetric Information p. 144, 3.1.B Normal-Form Representation p. 146, 3.1.C Definition of BNE p. 149), §3.2.A Mixed Strategies Revisited (p. 152); MWG §8.E Games of Incomplete Information: Bayesian Nash Equilibrium (p. 253); Muñoz-Garcia & Toro-Gonzalez Ch. 7 (pp. 317–347).

## Types priors and the Harsanyi transformation

### Statement

A **Bayesian game** (Tadelis Def. 12.1, p. 246) is
$\langle N,\{A_i\},\{\Theta_i\},\{u_i\},p\rangle$:

- $N=\{1,\dots,n\}$ players; $A_i$ player $i$'s action set;
- $\Theta_i$ player $i$'s **type set**; a type $\theta_i\in\Theta_i$ is everything $i$ privately knows;
- $u_i(a_1,\dots,a_n;\theta_1,\dots,\theta_n)$ payoffs, which may depend on all types;
- $p$ a **common prior**: a probability distribution over type profiles
  $\theta=(\theta_1,\dots,\theta_n)\in\Theta=\Theta_1\times\cdots\times\Theta_n$, known to everyone.

**Beliefs.** A player of type $\theta_i$ forms beliefs about the others' types by conditioning the
prior on its own type:
$$\phi_i(\theta_{-i}\mid\theta_i)=\frac{p(\theta_i,\theta_{-i})}{p(\theta_i)},\qquad
p(\theta_i)=\sum_{\theta_{-i}'}p(\theta_i,\theta_{-i}')>0 .$$
If types are **independent**, $p(\theta)=p_1(\theta_1)\cdots p_n(\theta_n)$ and the belief does not
depend on one's own type: $\phi_i(\theta_{-i}\mid\theta_i)=\prod_{j\ne i}p_j(\theta_j)$.

**Harsanyi transformation.** The game of incomplete information is equivalent to a game of complete
but **imperfect** information: Nature moves first and draws $\theta$ from $p$; each player observes
only its own component; the players then move. Player $i$'s information sets group together all the
nodes that differ only in the others' types
([[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|C11]]).

### Intuition

"I do not know your payoffs" is turned into "I do not know which of several games we are in, but I
know the odds". Once Nature's move is in the tree, the tools for imperfect information apply: players
reason about a probability distribution instead of an unknown, and they all reason from the same
prior, so they can predict each other's reasoning.

### Derivation

1. **Marginal probability of a type.** The event "$i$'s type is $\theta_i$" is the union of the
   disjoint events $\{(\theta_i,\theta_{-i})\}$ over all $\theta_{-i}$, so its probability is the sum
   $p(\theta_i)=\sum_{\theta_{-i}}p(\theta_i,\theta_{-i})$
   ([[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06]]).
2. **Belief as conditional probability.** By definition of conditional probability
   ([[Listas/theory/math/M06-probability#Conditional probability|M06]]),
   $\Pr(\theta_{-i}\mid\theta_i)=\frac{\Pr(\theta_{-i}\text{ and }\theta_i)}{\Pr(\theta_i)}=\frac{p(\theta_i,\theta_{-i})}{p(\theta_i)}$.
   This is Bayes' rule applied to the prior
   ([[Listas/theory/math/M06-probability#Bayes' rule|M06 · Bayes' rule]]).
3. **The beliefs sum to one:** $\sum_{\theta_{-i}}\phi_i(\theta_{-i}\mid\theta_i)=\frac{\sum_{\theta_{-i}}p(\theta_i,\theta_{-i})}{p(\theta_i)}=\frac{p(\theta_i)}{p(\theta_i)}=1$ by step 1.
4. **Independent types.** Substitute the product form:
   $\phi_i=\frac{p_i(\theta_i)\prod_{j\ne i}p_j(\theta_j)}{p_i(\theta_i)\sum_{\theta_{-i}'}\prod_{j\ne i}p_j(\theta_j')}$.
   The denominator's sum is 1 (a product of distributions summed over all profiles), and
   $p_i(\theta_i)$ cancels, leaving $\prod_{j\ne i}p_j(\theta_j)$
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence]]).

### Generic illustration

Two players, each Strong ($s$) or Weak ($w$), with a **correlated** prior:

| $\theta_1\backslash\theta_2$ | $s$ | $w$ |
|---|---|---|
| $s$ | 0.3 | 0.2 |
| $w$ | 0.1 | 0.4 |

- Player 1's marginals: $p(s)=0.3+0.2=0.5$, $p(w)=0.1+0.4=0.5$.
- Player 1 of type $s$: $\phi_1(s\mid s)=0.3/0.5=0.6$, $\phi_1(w\mid s)=0.2/0.5=0.4$. Type $w$:
  $\phi_1(s\mid w)=0.1/0.5=0.2$, $\phi_1(w\mid w)=0.8$.
- Player 2's marginals: $p(s)=0.3+0.1=0.4$, $p(w)=0.6$. Type $s$: $\phi_2(s\mid s)=0.3/0.4=0.75$,
  $\phi_2(w\mid s)=0.25$. Type $w$: $\phi_2(s\mid w)=0.2/0.6=\frac13$, $\phi_2(w\mid w)=\frac23$.
- Different types of the same player hold different beliefs: correlation makes a strong player
  expect a strong rival more often. With independent types all four beliefs would equal the
  marginals.
- In the Harsanyi tree, Nature picks one of four cells; player 1 has two information sets (one per
  own type), each containing the two cells of a row; player 2 has two, one per column.

### Recognize it when

- "Only player 1 knows...", "each firm privately observes its cost", "with probability $\mu$ the
  opponent is...", "values are drawn from".
- A table of joint probabilities over two players' signals or types.
- The question asks for "beliefs", "posteriors", "type spaces" or to "describe the game".

### Common mistakes

- Using the prior instead of the conditional belief when types are correlated.
- Dividing by the wrong marginal (player 2's instead of player 1's) when computing player 1's belief.
- Putting a player's own type inside its uncertainty: player $i$ knows $\theta_i$.
- Forgetting that the prior is common knowledge; without it, players could not compute each other's
  beliefs.

## Type-contingent strategies

### Statement

A **pure strategy** of player $i$ in a Bayesian game (Tadelis Def. 12.3, p. 249) is a function
$$s_i:\Theta_i\to A_i ,$$
one action for each of its possible types, chosen before (or independently of) the realization. With
finite sets there are $|A_i|^{|\Theta_i|}$ pure strategies. A mixed strategy gives each type a
probability distribution over $A_i$.

Two payoff objects:

- **Interim** expected payoff of type $\theta_i$ choosing $a_i$ when the others use $s_{-i}$:
  $$U_i(a_i\mid\theta_i;s_{-i})=\sum_{\theta_{-i}}\phi_i(\theta_{-i}\mid\theta_i)\,u_i\big(a_i,s_{-i}(\theta_{-i});\theta_i,\theta_{-i}\big).$$
- **Ex ante** expected payoff of the strategy profile $s$:
  $$\bar U_i(s)=\sum_{\theta}p(\theta)\,u_i\big(s(\theta);\theta\big)=\sum_{\theta_i}p(\theta_i)\,U_i\big(s_i(\theta_i)\mid\theta_i;s_{-i}\big).$$

The **Bayesian normal form** is the ordinary normal-form game with strategy sets $\{s_i\}$ and payoffs
$\bar U_i$.

### Intuition

Even a player who already knows its own type must think about what it would have done as another
type, because the others do not know which type it is and must forecast its behaviour type by type.
So equilibrium objects are whole plans, not single actions. The interim payoff is what a player who
knows its type maximizes; the ex ante payoff is the average of these over its own types.

### Derivation

1. **Counting strategies.** A strategy assigns an action to each type independently. With
   $|\Theta_i|$ types and $|A_i|$ choices for each, the multiplication principle gives
   $|A_i|\cdot|A_i|\cdots|A_i|=|A_i|^{|\Theta_i|}$
   ([[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10]]).
2. **Ex ante as the average of interim.** Start from $\bar U_i(s)=\sum_\theta p(\theta)u_i(s(\theta);\theta)$.
   Split the sum over $\theta=(\theta_i,\theta_{-i})$ into an outer sum over $\theta_i$ and an inner
   sum over $\theta_{-i}$.
3. Write $p(\theta_i,\theta_{-i})=p(\theta_i)\phi_i(\theta_{-i}\mid\theta_i)$ (the definition of
   conditional probability rearranged).
4. Factor $p(\theta_i)$ out of the inner sum:
   $\bar U_i(s)=\sum_{\theta_i}p(\theta_i)\sum_{\theta_{-i}}\phi_i(\theta_{-i}\mid\theta_i)u_i(\cdot)=\sum_{\theta_i}p(\theta_i)U_i(s_i(\theta_i)\mid\theta_i;s_{-i})$.
   This is the law of total expectation
   ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).

### Generic illustration

An incumbent (player 1) is Strong with probability $0.4$ or Weak with probability $0.6$ and chooses
Fight ($F$) or Accommodate ($A$); simultaneously an entrant (player 2, one type) chooses In or Out.
Payoffs (player 1, player 2):

| Strong | In | Out | | Weak | In | Out |
|---|---|---|---|---|---|---|
| $F$ | $3,\ -2$ | $5,\ 0$ | | $F$ | $-1,\ -2$ | $5,\ 0$ |
| $A$ | $1,\ 2$ | $4,\ 0$ | | $A$ | $2,\ 2$ | $4,\ 0$ |

Player 1 has $2^2=4$ strategies $FF,FA,AF,AA$ (first letter: Strong type's action). The Bayesian normal
form, each entry $0.4\times(\text{Strong payoff})+0.6\times(\text{Weak payoff})$:

| | In | Out |
|---|---|---|
| $FF$ | $0.4(3)+0.6(-1)=0.6,\ \ -2$ | $5,\ 0$ |
| $FA$ | $0.4(3)+0.6(2)=2.4,\ \ 0.4(-2)+0.6(2)=0.4$ | $0.4(5)+0.6(4)=4.4,\ 0$ |
| $AF$ | $0.4(1)+0.6(-1)=-0.2,\ \ 0.4(2)+0.6(-2)=-0.4$ | $0.4(4)+0.6(5)=4.6,\ 0$ |
| $AA$ | $0.4(1)+0.6(2)=1.6,\ \ 2$ | $4,\ 0$ |

The entrant's payoff depends on player 1's type only through the type's action, so each of its
entries averages $-2$ (against $F$) and $2$ (against $A$) with the weights of the types that choose
them.

### Recognize it when

- "What is a strategy for the informed player?", "write the Bayesian normal form", "how many pure
  strategies".
- A matrix whose rows are labelled with pairs like $FA$ or $xy$.

### Common mistakes

- Giving the informed player a single action instead of one action per type.
- Weighting the uninformed player's payoffs by its own (non-existent) types instead of by the
  informed player's type probabilities.
- Averaging payoffs across types for the informed player and then forgetting that each type
  optimizes separately (see the next section).

## Bayesian Nash equilibrium

### Statement

A profile $s^*=(s_1^*,\dots,s_n^*)$ is a **Bayesian Nash equilibrium** (BNE; Tadelis Def. 12.4, (12.2),
p. 251) if for every player $i$, every type $\theta_i$ with $p(\theta_i)>0$ and every action
$a_i\in A_i$:
$$\sum_{\theta_{-i}}\phi_i(\theta_{-i}\mid\theta_i)\,u_i\big(s_i^*(\theta_i),s_{-i}^*(\theta_{-i});\theta\big)\ \ge\ \sum_{\theta_{-i}}\phi_i(\theta_{-i}\mid\theta_i)\,u_i\big(a_i,s_{-i}^*(\theta_{-i});\theta\big).$$
Every type best-responds to its beliefs and to the others' type-contingent strategies.

**Equivalence** (MWG Prop. 8.E.1, p. 256): when every type has positive probability, $s^*$ is a BNE iff
it is a Nash equilibrium of the Bayesian normal form (ex ante payoffs $\bar U_i$).

### Intuition

Each type is treated as a separate decision maker who knows its own payoffs and holds beliefs about the
rest. Maximizing the ex ante average over one's own types is the same as letting each type maximize
its own term, because the types' choices do not interact inside one player's payoff.

### Derivation

1. By the previous section, $\bar U_i(s_i,s_{-i}^*)=\sum_{\theta_i}p(\theta_i)\,U_i(s_i(\theta_i)\mid\theta_i;s_{-i}^*)$.
2. Each term depends on $s_i$ only through the action $s_i(\theta_i)$ of that type, and the actions of
   different types can be chosen separately.
3. **BNE $\Rightarrow$ ex ante Nash.** If every type's action maximizes its own term, then for any
   other strategy $s_i'$, term by term
   $U_i(s_i^*(\theta_i)\mid\theta_i)\ge U_i(s_i'(\theta_i)\mid\theta_i)$; multiply by $p(\theta_i)\ge0$
   and add: $\bar U_i(s_i^*,s_{-i}^*)\ge\bar U_i(s_i',s_{-i}^*)$.
4. **Ex ante Nash $\Rightarrow$ BNE.** Suppose some type $\hat\theta_i$ with $p(\hat\theta_i)>0$ has an
   action $a_i$ with $U_i(a_i\mid\hat\theta_i)>U_i(s_i^*(\hat\theta_i)\mid\hat\theta_i)$. Build $s_i'$
   equal to $s_i^*$ except $s_i'(\hat\theta_i)=a_i$. Then
   $\bar U_i(s_i')-\bar U_i(s_i^*)=p(\hat\theta_i)\big[U_i(a_i\mid\hat\theta_i)-U_i(s_i^*(\hat\theta_i)\mid\hat\theta_i)\big]>0$,
   contradicting ex ante optimality.
5. **Solving recipe.** (i) For each type of each player, write the interim payoff of each action as a
   function of the others' strategies. (ii) Find each type's best response. (iii) Look for profiles
   where all types' best responses are consistent (guess a profile, verify every type; or use the
   Bayesian normal form and underline best responses as in
   [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05]]).

### Generic illustration

The incumbent–entrant game of the previous section, solved type by type.

- **Strong type:** against In, $F$ gives 3 and $A$ gives 1; against Out, 5 versus 4. $F$ is strictly
  dominant for this type.
- **Weak type:** against In, $A$ (2) beats $F$ ($-1$); against Out, $F$ (5) beats $A$ (4). Its best
  response depends on the entrant.
- **Entrant:** Out gives 0. In gives $0.4\cdot(\text{payoff vs Strong's action})+0.6\cdot(\text{payoff vs Weak's action})$.
- **Candidate $(FA,\text{In})$:** Strong fights (dominant), Weak accommodates (best against In), and
  the entrant's In gives $0.4(-2)+0.6(2)=0.4>0$. Every type best-responds: a BNE.
- **Candidate $(FF,\text{Out})$:** Strong fights, Weak fights (best against Out), and In would give
  $-2<0$. A BNE too.
- The Bayesian normal form confirms both: against In the best row is $FA$ (2.4), against Out it is
  $FF$ (5); the entrant's best responses are Out to $FF$ and In to $FA$.
- With a general probability $q$ of Strong, In against $FA$ pays $-2q+2(1-q)=2-4q$, so $(FA,\text{In})$
  is a BNE iff $q\le\frac12$ ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]).

### Recognize it when

- "Find all pure-strategy Bayesian Nash equilibria."
- A game with a matrix per type and a probability for each matrix.
- A question asks whether a profile "is an equilibrium" when some player is uncertain about another's
  payoffs.

### Common mistakes

- Checking only the ex ante payoff of the informed player and missing a type that wants to deviate
  (fine when every type has positive probability, but a type-by-type check is less error-prone).
- Checking each type's best response against the opponent's **actual** type instead of the beliefs.
- Treating "Nash equilibrium of each matrix separately" as the BNE: the uninformed player cannot
  condition on the matrix.
- Forgetting types of zero probability impose no constraint.

## Continuous types and threshold strategies

### Statement

Let types be continuous, $\theta_i\in[\underline\theta,\bar\theta]$, independently drawn from a CDF
$F$, and let each player choose between two actions, 1 and 0. Write player $i$'s **interim gain** from
action 1 over action 0 as $\Delta_i(\theta_i;s_j)$. If $\Delta_i$ is strictly monotone in $\theta_i$
for every strategy of the others, then every best response is a **threshold (cutoff) strategy**:
$$s_i(\theta_i)=1\iff\theta_i\ge\hat\theta_i\quad(\text{or }\theta_i\le\hat\theta_i\text{ if }\Delta_i\text{ is decreasing}).$$
A BNE in threshold strategies is a profile of cutoffs $(\hat\theta_1,\dots,\hat\theta_n)$ such that
each cutoff type is **indifferent**: $\Delta_i(\hat\theta_i;\hat\theta_{-i})=0$. Each player's
probability of choosing action 1 is a probability computed from $F$ at the others' cutoffs, which
turns the problem into a system of equations in a few numbers.

### Intuition

If higher types gain more from an action, then whenever some type takes it, every higher type takes
it too. So a strategy, which could be any function of the type, collapses to a single number: the
type at which the player switches. The switching type is exactly indifferent, and indifference gives
one equation per player.

### Derivation

1. **Best responses are thresholds.** Fix the others' strategies. The set of types that choose action
   1 is $\{\theta_i:\Delta_i(\theta_i)\ge0\}$. If $\Delta_i$ is strictly increasing, then
   $\Delta_i(\theta_i)\ge0$ and $\theta_i'>\theta_i$ imply $\Delta_i(\theta_i')>\Delta_i(\theta_i)\ge0$:
   the set is an upper interval $[\hat\theta_i,\bar\theta]$
   ([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04]]).
2. **The cutoff.** If $\Delta_i$ is continuous and changes sign on the interval, the cutoff solves
   $\Delta_i(\hat\theta_i)=0$. If $\Delta_i>0$ everywhere, $\hat\theta_i=\underline\theta$ (always 1);
   if $\Delta_i<0$ everywhere, $\hat\theta_i=\bar\theta$ (never) — corner cutoffs.
3. **Probabilities from cutoffs.** If $j$ chooses 1 iff $\theta_j\ge\hat\theta_j$, then
   $\Pr(s_j=1)=1-F(\hat\theta_j)$; for the uniform on $[0,\bar c]$, $F(x)=x/\bar c$
   ([[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07]]).
4. **Equilibrium.** Substitute step 3 into the indifference conditions of step 2: one equation per
   player in the cutoffs. Solve the system (symmetric guess when the game is symmetric,
   [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|M03]]), then
   check corner candidates separately.
5. Ties ($\theta_i=\hat\theta_i$ exactly) have probability zero with a continuous distribution, so
   how they are broken does not matter.

### Generic illustration

**Volunteer's dilemma.** Two neighbours each value a public good (say, reporting a broken street lamp)
at $V$, provided **at least one** of them supplies it. Supplying costs player $i$ a private
$\theta_i\sim U[0,\bar c]$, independent, with $V<\bar c$.

1. Payoffs: supply, $V-\theta_i$; do not supply, $V\cdot\Pr(j\text{ supplies})$.
2. Gain $\Delta_i=V-\theta_i-V\Pr(j\text{ supplies})=V\big(1-\Pr(j\text{ supplies})\big)-\theta_i$,
   strictly **decreasing** in $\theta_i$: low-cost types supply. Cutoff rule: supply iff
   $\theta_i\le t_i$.
3. If $j$ uses cutoff $t_j$: $\Pr(j\text{ supplies})=\Pr(\theta_j\le t_j)=t_j/\bar c$. Indifference of
   the cutoff type: $t_i=V\big(1-\frac{t_j}{\bar c}\big)$.
4. Symmetric guess $t_i=t_j=t$: $t=V-\frac{V}{\bar c}t\Rightarrow t\big(1+\frac{V}{\bar c}\big)=V\Rightarrow t=\frac{V\bar c}{\bar c+V}$.
5. Asymmetric solutions? Substitute $t_j=V(1-t_i/\bar c)$ into $t_i$'s equation:
   $t_i=V-\frac{V^2}{\bar c}+\frac{V^2}{\bar c^2}t_i$, so $t_i\big(1-\frac{V^2}{\bar c^2}\big)=V\big(1-\frac V{\bar c}\big)$.
   Since $V<\bar c$, divide by $1-\frac{V^2}{\bar c^2}=\big(1-\frac V{\bar c}\big)\big(1+\frac V{\bar c}\big)>0$:
   $t_i=\frac{V}{1+V/\bar c}$, the symmetric value. The equilibrium is unique.
6. Numbers: $V=2$, $\bar c=3$: $t=\frac{6}{5}=1.2$; each supplies with probability $0.4$; the lamp is
   left unreported with probability $0.6^2=0.36$. Check the cutoff type: $V-t=0.8$ and
   $V\cdot0.4=0.8$. Indifferent.

### Recognize it when

- Types are drawn from an interval (often uniform) and each player has two actions.
- "Show that the best response is a threshold", "find the cutoff type", "participate iff the value is
  above...".
- Free-riding or coordination with privately known costs or benefits.

### Common mistakes

- Writing the probability that the other player acts as $\hat\theta_j$ when it is $1-\hat\theta_j$
  (upper-interval cutoffs) or the reverse.
- Forgetting corner cutoffs (a player who never or always acts).
- Assuming symmetry without checking for asymmetric solutions when the question asks for "all" BNE.
- Applying the threshold argument without checking that the gain is monotone in the type.

## Cournot with private information

### Statement

(Gibbons §3.1.A, p. 144.) Inverse demand $P=a-q_1-q_2$. Firm 1's marginal cost $c$ is common
knowledge. Firm 2's marginal cost is $c_H$ with probability $\theta$ and $c_L<c_H$ with probability
$1-\theta$; firm 2 knows it, firm 1 knows only $\theta$. Strategies: a number $q_1$ for firm 1 and a
pair $\big(q_2(c_H),q_2(c_L)\big)$ for firm 2. Writing $\bar c_2=\theta c_H+(1-\theta)c_L$, the BNE is
$$q_1^*=\frac{a-2c+\bar c_2}{3},\qquad q_2^*(c_H)=\frac{a-2c_H+c}{3}+\frac{1-\theta}{6}(c_H-c_L),\qquad q_2^*(c_L)=\frac{a-2c_L+c}{3}-\frac{\theta}{6}(c_H-c_L),$$
assuming all three are positive.

**Method.** Each type of the informed firm solves its own first-order condition, taking the
uninformed firm's quantity as given; the uninformed firm maximizes **expected** profit, which, because
profit is linear in the rival's quantity, depends only on the rival's **expected** quantity.

### Intuition

The high-cost type would produce little under complete information; here firm 1 cannot tell it apart
from the low-cost type and produces an intermediate amount, which leaves the high-cost type room to
produce a bit more than it otherwise would, and the low-cost type a bit less. Firm 1 responds to the
average rival, not to either type.

### Derivation

1. **Type $c_H$ of firm 2.** Profit $(a-q_1-q_2-c_H)q_2$. Holding $q_1$ fixed, the derivative in
   $q_2$ is $a-q_1-c_H-2q_2$ (expand, then power and sum rules,
   [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01]]); second derivative $-2<0$
   ([[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02]]). FOC:
   $q_2(c_H)=\frac{a-q_1-c_H}{2}$.
2. **Type $c_L$**, the same steps: $q_2(c_L)=\frac{a-q_1-c_L}{2}$.
3. **Firm 1's expected profit.** With probability $\theta$ it faces $q_2(c_H)$, else $q_2(c_L)$:
   $\theta(a-q_1-q_2(c_H)-c)q_1+(1-\theta)(a-q_1-q_2(c_L)-c)q_1=(a-q_1-Eq_2-c)\,q_1$, where
   $Eq_2=\theta q_2(c_H)+(1-\theta)q_2(c_L)$ (collect terms; linearity of expectation,
   [[Listas/theory/math/M06-probability#Expected value and linearity|M06]]).
4. FOC for firm 1: $q_1=\frac{a-c-Eq_2}{2}$.
5. **Expected rival output.** Average steps 1–2 with weights $\theta,1-\theta$:
   $Eq_2=\frac{a-q_1-\bar c_2}{2}$.
6. **Substitute** step 5 into step 4 ([[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03]]):
   $2q_1=a-c-\frac{a-q_1-\bar c_2}{2}$. Multiply by 2: $4q_1=2a-2c-a+q_1+\bar c_2$. Subtract $q_1$:
   $3q_1=a-2c+\bar c_2$, so $q_1^*=\frac{a-2c+\bar c_2}{3}$.
7. **Back to the types.** $q_2^*(c_H)=\frac{a-c_H}{2}-\frac{a-2c+\bar c_2}{6}=\frac{3a-3c_H-a+2c-\bar c_2}{6}=\frac{2a-3c_H+2c-\bar c_2}{6}$.
8. **Match Gibbons's form.** Write $\bar c_2=c_H-(1-\theta)(c_H-c_L)$. Then the numerator is
   $2a-4c_H+2c+(1-\theta)(c_H-c_L)$, so
   $q_2^*(c_H)=\frac{a-2c_H+c}{3}+\frac{1-\theta}{6}(c_H-c_L)$. Symmetrically, with
   $\bar c_2=c_L+\theta(c_H-c_L)$, $q_2^*(c_L)=\frac{a-2c_L+c}{3}-\frac{\theta}{6}(c_H-c_L)$.
9. **Benchmark.** Under complete information firm 2 with cost $c_k$ would produce
   $\frac{a-2c_k+c}{3}$ ([[Listas/theory/concepts/C07-cournot#Asymmetric costs|C07 · asymmetric costs]]);
   the correction terms in step 8 are the effect of firm 1's ignorance.
10. **Both firms privately informed** (method only): write one FOC per type of each firm, take each
    firm's expectation of the other's quantity, and solve the resulting linear system; with symmetric
    firms and priors, guess that each type's quantity does not depend on the firm's identity.

### Generic illustration

$a=20$, $c=4$, $c_H=6$, $c_L=2$, $\theta=0.25$. Then $\bar c_2=0.25\cdot6+0.75\cdot2=3$.

- $q_1^*=\frac{20-8+3}{3}=5$.
- $q_2^*(c_H)=\frac{20-5-6}{2}=4.5$, $q_2^*(c_L)=\frac{20-5-2}{2}=6.5$.
- Consistency: $Eq_2=0.25\cdot4.5+0.75\cdot6.5=6$ and $\frac{20-4-6}{2}=5=q_1^*$.
- Complete-information benchmarks: against $c_H$, $(q_1,q_2)=(6,4)$; against $c_L$, $(\frac{14}{3},\frac{20}{3})$.
  The high-cost type produces more (4.5 > 4) and the low-cost type less (6.5 < 6.67) than with
  complete information.

### Recognize it when

- Cournot or Bertrand competition where a cost, a demand parameter or a sensitivity is "privately
  known" or "high with probability...".
- The question asks for each type's quantity (or price) and the uninformed firm's choice.

### Common mistakes

- Giving firm 2 a single quantity, or letting firm 1 condition on firm 2's realized cost.
- Plugging the **average cost** into firm 2's best response; average the **quantities** (it happens
  to coincide here only because everything is linear).
- Forgetting the second-order condition or the non-negativity of quantities
  ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02]]).

## Purification of mixed strategies

### Statement

(Harsanyi 1973; Tadelis §12.5, p. 264; Gibbons §3.2.A, p. 152.) Take a finite complete-information
game with a mixed-strategy Nash equilibrium. Perturb each player's payoffs by a small private shock
$\varepsilon\theta_i$, with $\theta_i$ drawn independently from a continuous distribution and observed
only by player $i$. Then the perturbed Bayesian game has a BNE in **pure** (threshold) strategies, and
as $\varepsilon\to0$ the probability that each player's pure strategy selects each action converges to
the probability that action has in the mixed equilibrium of the original game.

### Intuition

A mixed strategy need not be a player flipping a coin. It can describe the uncertainty of the
**others** about a player who acts deterministically on small private considerations. Each type
strictly prefers one action (except a single indifferent type), yet from outside the play looks
random with exactly the mixed-equilibrium frequencies, because the cutoff type must be indifferent,
which is the indifference principle again.

### Derivation

Worked on the inspection game below, step by step; the same steps apply to any 2×2 game with a unique
fully mixed equilibrium.

**The unperturbed game.** A worker (row) chooses Work or Shirk; an inspector (column) chooses Inspect
or Not:

| | Inspect | Not |
|---|---|---|
| **Work** | $1,\ -1$ | $1,\ 0$ |
| **Shirk** | $-1,\ 1$ | $3,\ -2$ |

1. No pure equilibrium: against Inspect the worker works, against which the inspector does not
   inspect, against which the worker shirks, against which the inspector inspects.
2. **Mixed equilibrium** ([[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10]]).
   Let $y=\Pr(\text{Inspect})$, $x=\Pr(\text{Shirk})$. Worker: Shirk pays $-y+3(1-y)=3-4y$, Work pays 1;
   indifferent iff $y=\frac12$. Inspector: Inspect pays $x-(1-x)=2x-1$, Not pays $-2x$; indifferent iff
   $4x=1$, $x=\frac14$.

**The perturbed game.** The worker's payoff from Shirk gets $+\varepsilon\theta_1$, the inspector's
payoff from Inspect gets $+\varepsilon\theta_2$, with $\theta_1,\theta_2\sim U[-1,1]$ independent.

3. **Worker's best response.** Shirk iff $3-4y+\varepsilon\theta_1\ge1\iff\theta_1\ge t_1\equiv\frac{4y-2}{\varepsilon}$
   (subtract and divide by $\varepsilon>0$). A threshold, by the previous section.
4. **Probability of shirking.** For $t_1\in[-1,1]$: $x=\Pr(\theta_1\ge t_1)=\frac{1-t_1}{2}$ (uniform on
   an interval of length 2, [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07]]).
5. **Inspector's best response.** Inspect iff $2x-1+\varepsilon\theta_2\ge-2x\iff\theta_2\ge t_2\equiv\frac{1-4x}{\varepsilon}$,
   and $y=\frac{1-t_2}{2}$.
6. **Express each cutoff through the other.** From step 5, $4y-2=2(1-t_2)-2=-2t_2$, so step 3 gives
   $t_1=-\frac{2t_2}{\varepsilon}$. From step 4, $1-4x=1-2(1-t_1)=2t_1-1$, so $t_2=\frac{2t_1-1}{\varepsilon}$.
7. **Solve.** Substitute: $t_1=-\frac{2(2t_1-1)}{\varepsilon^2}$. Multiply by $\varepsilon^2$:
   $\varepsilon^2t_1=-4t_1+2$, so $t_1(4+\varepsilon^2)=2$ and $t_1=\frac{2}{4+\varepsilon^2}$. Then
   $t_2=\frac{1}{\varepsilon}\big(\frac{4}{4+\varepsilon^2}-1\big)=\frac{1}{\varepsilon}\cdot\frac{-\varepsilon^2}{4+\varepsilon^2}=-\frac{\varepsilon}{4+\varepsilon^2}$.
   Both lie in $[-1,1]$ for $\varepsilon\le1$, as steps 4–5 require.
8. **Frequencies.** $x=\frac{1-t_1}{2}=\frac{2+\varepsilon^2}{2(4+\varepsilon^2)}$ and
   $y=\frac{1-t_2}{2}=\frac12+\frac{\varepsilon}{2(4+\varepsilon^2)}$.
9. **Limit.** As $\varepsilon\to0$: $x\to\frac{2}{8}=\frac14$ and $y\to\frac12$, the mixed equilibrium of
   step 2.

### Generic illustration

The frequencies of step 8 for three noise levels:

| $\varepsilon$ | worker's cutoff $t_1$ | $\Pr(\text{Shirk})$ | inspector's cutoff $t_2$ | $\Pr(\text{Inspect})$ |
|---|---|---|---|---|
| 0.5 | 0.4706 | 0.2647 | −0.1176 | 0.5588 |
| 0.1 | 0.4988 | 0.2506 | −0.0249 | 0.5125 |
| 0.01 | 0.49999 | 0.2500 | −0.0025 | 0.5012 |

Every type except the cutoff type plays a pure action strictly; the population frequencies approach
$\frac14$ and $\frac12$.

### Recognize it when

- "Show that as $\varepsilon\to0$ the pure-strategy BNE converges to the mixed equilibrium."
- A payoff "plus $\theta_i$" or "plus $\varepsilon\theta_i$" with $\theta_i$ uniform and privately known,
  added to a game with no pure equilibrium.
- A conceptual question on what mixed strategies mean.

### Common mistakes

- Perturbing a payoff and then solving for a mixed strategy of the perturbed game: the point is that
  each type plays a pure strategy.
- Using the cutoff as the probability: the probability is $\Pr(\theta_i\ge t_i)$, which depends on the
  type distribution.
- Forgetting to check that the cutoffs lie inside the support of the types for the $\varepsilon$
  considered.
- Concluding that the perturbed probabilities equal the mixed ones for every $\varepsilon$: they only
  converge.

## Pivotal voting and the swing voters curse

### Statement

(Tadelis §12.4 Committee Voting, p. 261; Feddersen–Pesendorfer.) Voters with private signals choose
votes, and a voting rule maps votes into a collective decision. A vote changes the outcome only in the
**pivotal event** $\mathrm{Piv}$: the profiles of the others' votes in which this vote decides. Hence a
rational voter with signal $s$ votes as if the pivotal event were known to occur: it compares the
alternatives using the posterior
$$\Pr(\text{state}\mid s,\ \mathrm{Piv}),$$
not $\Pr(\text{state}\mid s)$. Because the others' votes depend on their signals, being pivotal carries
information.

- **Unanimity committees.** Two members approve a project only if both vote yes. If the other member
  votes yes exactly when its signal is good, a member is pivotal only when the other saw a good signal.
  "Vote your signal" is a BNE iff a member with a bad signal still prefers to reject given that the
  other saw a good signal, and a member with a good signal prefers to approve given that the other did.
- **Swing voter's curse.** An uninformed voter who expects other voters to be informed does better by
  **abstaining**: its vote matters only when it overturns or ties the informed votes, which is exactly
  when it is likely to be wrong.

### Intuition

Your vote counts only in rare situations, so those situations are the ones to think about, and they
are informative: under unanimity your "no" matters only when the other member said "yes", which is
evidence the project is good. A voter who ignores this treats its own signal as the only information
and votes too often against the others' information.

### Derivation

**Why condition on being pivotal.**

1. Let $a$ and $a'$ be two votes. Outside $\mathrm{Piv}$ the decision is the same under both, so the
   payoff difference is zero there. The expected payoff difference is therefore
   $\Pr(\mathrm{Piv}\mid s)\cdot E[u(a)-u(a')\mid s,\mathrm{Piv}]$
   (split the expectation over the events $\mathrm{Piv}$ and not $\mathrm{Piv}$,
   [[Listas/theory/math/M06-probability#Conditional probability|M06]]).
2. If $\Pr(\mathrm{Piv}\mid s)>0$, the sign is that of the conditional expectation given $\mathrm{Piv}$.

**Unanimity with two members.** The project is Good with prior probability $\pi$. Approving a Good
project gives each member 1, approving a Bad one gives $-L$, rejecting gives 0. Each member sees a
signal $g$ or $b$, correct with probability $p>\frac12$, independently given the state.

3. Approving is better than rejecting at posterior $\mu=\Pr(\text{Good})$ iff
   $\mu-(1-\mu)L\ge0\iff\mu\ge\frac{L}{1+L}$
   ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]).
4. Under the candidate "vote yes iff $g$", member 1 is pivotal iff member 2 saw $g$.
5. **Bad signal, pivotal.** By Bayes' rule ([[Listas/theory/math/M06-probability#Bayes' rule|M06]]):
   $\Pr(G\mid b_1,g_2)=\frac{\pi(1-p)p}{\pi(1-p)p+(1-\pi)p(1-p)}=\frac{\pi}{\pi+1-\pi}=\pi$: one good and
   one bad signal of equal accuracy cancel, and the posterior is the prior.
6. **Good signal, pivotal.** $\Pr(G\mid g_1,g_2)=\frac{\pi p^2}{\pi p^2+(1-\pi)(1-p)^2}$.
7. **Conclusion.** Informative voting is a BNE iff $\pi<\frac{L}{1+L}$ (the bad-signal member rejects
   when pivotal) and $\frac{\pi p^2}{\pi p^2+(1-\pi)(1-p)^2}\ge\frac{L}{1+L}$ (the good-signal member
   approves when pivotal). If $\pi\ge\frac{L}{1+L}$, a member with a bad signal prefers to vote yes
   when pivotal, so voting one's signal is not an equilibrium although it would be the right choice for
   a member deciding alone.

**Swing voter's curse.** Two voters choose between policies $A$ and $B$ by majority; a tie is broken
by a fair coin; each voter gets 1 if the policy matches the state and 0 otherwise. Voter 1 knows the
state and votes for the right policy; voter 2 knows only that the state is $A$ with probability
$\pi\ge\frac12$.

8. **Voter 2 abstains:** voter 1 alone decides, always correctly: expected payoff 1.
9. **Voter 2 votes $A$:** if the state is $A$ both vote $A$: correct. If it is $B$, the votes tie and
   the coin is right half the time. Expected payoff $\pi+(1-\pi)\frac12=1-\frac{1-\pi}{2}<1$.
10. **Voter 2 votes $B$:** by the same steps, $1-\frac{\pi}{2}<1$.
11. Abstaining is strictly best for any prior: voter 2's vote is pivotal only when it disagrees with
    the informed voter, and then it is wrong for sure.

### Generic illustration

A two-member board approves an investment by unanimity; signals are correct with probability
$p=0.75$; approving a bad investment costs $L$ to each member.

- **$\pi=0.5$, $L=2$** (threshold $\frac{L}{1+L}=\frac23$). Alone with a bad signal, posterior
  $\frac{0.5\cdot0.25}{0.5\cdot0.25+0.5\cdot0.75}=0.25$: reject. Pivotal with a bad signal, posterior
  $\pi=0.5<\frac23$: reject. Pivotal with a good signal,
  $\frac{0.5\cdot0.5625}{0.5\cdot0.5625+0.5\cdot0.0625}=0.9\ge\frac23$: approve. Informative voting is a BNE.
- **$\pi=0.5$, $L=0.5$** (threshold $\frac13$). Alone with a bad signal, posterior $0.25<\frac13$:
  reject. Pivotal with a bad signal, posterior $0.5\ge\frac13$: approve. Informative voting is **not** a
  BNE: the member who would reject on its own information approves once it reasons about being pivotal.

### Recognize it when

- A committee, jury, board or electorate with private information and a voting rule (unanimity,
  majority).
- "Is voting according to one's signal an equilibrium?", "would it be better if one member decided
  alone?", "why do uninformed voters abstain?".

### Common mistakes

- Using $\Pr(\text{state}\mid s)$ instead of $\Pr(\text{state}\mid s,\mathrm{Piv})$.
- Identifying the pivotal event wrongly: under unanimity for conviction or approval, a "yes" vote
  matters only when all others vote yes.
- Forgetting that the pivotal event depends on the strategies being tested; changing the candidate
  strategy changes what being pivotal reveals.
- Thinking abstention by uninformed voters is apathy: in the model it is the best response.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Types priors and the Harsanyi transformation

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.4 Who needs to know the prior?|C6.4 Who needs to know the prior?]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|1. Tadelis 14.1]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]]

### Type-contingent strategies

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.1 What three results say, and what they do not|C6.1 What three results say, and what they do not]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]] · [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Bayesian Nash equilibrium

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.1 What three results say, and what they do not|C6.1 What three results say, and what they do not]] · [[Listas/theory/maps/conceptual-lectures-01-09#C6.4 Who needs to know the prior?|C6.4 Who needs to know the prior?]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]] · [[Listas/theory/maps/pratica-lecture-07#2. Muñoz-Garcia Ch. 7 Ex. 1|2. Muñoz-Garcia Ch. 7 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#3. Gibbons 3.4|3. Gibbons 3.4]] · [[Listas/theory/maps/pratica-lecture-07#4. Tadelis 12.1|4. Tadelis 12.1]] · [[Listas/theory/maps/pratica-lecture-07#10. Gibbons 3.3|10. Gibbons 3.3]] · [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]] · [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]] · [[Listas/theory/maps/pratica-lecture-07#22. Gibbons 3.8|22. Gibbons 3.8]] · [[Listas/theory/maps/pratica-lecture-07#23. Tadelis 13.5|23. Tadelis 13.5]] · [[Listas/theory/maps/pratica-lecture-07#25. Tadelis 13.8|25. Tadelis 13.8]] · [[Listas/theory/maps/pratica-lecture-07#26. Tadelis 13.6|26. Tadelis 13.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|6. MWG 23.B.2]] · [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]] · [[Listas/theory/maps/ps-3#Question 11|Question 11]] · [[Listas/theory/maps/ps-3#Question 12|Question 12]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]] · [[Listas/theory/maps/ps-4#Question 2|Question 2]] · [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Continuous types and threshold strategies

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 1|Question 1]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#7. Muñoz-Garcia Ch. 8 Ex. 1|7. Muñoz-Garcia Ch. 8 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]] · [[Listas/theory/maps/pratica-lecture-07#13. Tadelis 12.5|13. Tadelis 12.5]] · [[Listas/theory/maps/pratica-lecture-07#21. Tadelis 12.7|21. Tadelis 12.7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **Practice L9:** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|10. MWG 23.B.4]]

### Cournot with private information

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#9. Tadelis 12.2|9. Tadelis 12.2]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 9|Question 9]]

### Purification of mixed strategies

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#12. Tadelis 12.9|12. Tadelis 12.9]]

### Pivotal voting and the swing voters curse

- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#18. Tadelis 12.8|18. Tadelis 12.8]]
<!-- used-in:end -->
