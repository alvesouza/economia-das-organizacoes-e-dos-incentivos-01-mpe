---
tags: [theory, concept]
date: 2026-12-05
---

# Normal-form games

A normal-form game is the bookkeeping that turns a strategic situation into something that can be
solved: who decides, what each can choose, and how every combination of choices is valued by
every player. Every later tool (dominance, IESDS, best responses, Nash equilibrium) takes this
object as input, so a mistake here (a missing strategy, a payoff written as an outcome, a tie rule
left out) propagates into every answer. Reach for this note whenever a question says "model this
situation as a game", "write the normal form", "write the game in matrix form", or describes a
story in words and asks for a prediction.

**Prerequisites:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules for inequalities]] (ordinal invariance), [[Listas/theory/math/M09-multivariable-optimization#Monotone transformations and increasing differences|M09 · monotone transformations]], [[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10 · counting]], [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise functions]] (tie rules, price floors), [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]] (the common-knowledge illustration).
**Lecture notes:** [[Notas/L01/L01-01-games-normal-form|L01 · what a game is]] · [[Notas/L01/L01-02-information-and-strategies|L01 · information and strategies]] · [[Notas/L01/L01-03-solution-concepts|L01 · solution concepts]].
**Books:** Tadelis Ch. 3 opening (pp. 43–45, Def. 3.1 common knowledge p. 45), §3.1 Normal-Form Games with Pure Strategies (p. 46; Defs. 3.2–3.3 pp. 46–47), §3.2 Matrix Representation (p. 50; Def. 3.4 p. 51), §3.3 Solution Concepts (p. 52; §3.3.1 assumptions pp. 54–55); Gibbons §1.1.A (p. 2); MWG §7.D (p. 228); Muñoz-Garcia & Toro-Gonzalez Ch. 1 (pp. 1–36, Ex. 1–4 from extensive to normal form).

## Players strategies and payoffs

### Statement

A **normal-form game** (slides; Tadelis Def. 3.3, p. 47) is a triple

$$G=\langle I,\{S_i\}_{i\in I},\{u_i\}_{i\in I}\rangle ,$$

where

- $I=\{1,2,\dots,n\}$ is the finite set of **players**;
- $S_i$ is the set of **pure strategies** of player $i$ (a pure strategy is a deterministic plan of
  action, Tadelis Def. 3.2, p. 46); $S_i$ may be finite ($\{\text{L},\text{R}\}$) or a continuum
  ($[0,\infty)$, a quantity, a price, an effort);
- $S=S_1\times S_2\times\dots\times S_n$ is the set of **strategy profiles**; a profile is
  $s=(s_1,\dots,s_n)$ with $s_i\in S_i$ for every $i$;
- $u_i:S\to\mathbb R$ is player $i$'s **payoff function**: a number for **every** profile, not only
  for the profiles that "look reasonable". Tadelis writes $v_i$ for the same object.

**"Everyone but $i$"** (Tadelis §4.1.1, p. 59):

$$s_{-i}=(s_1,\dots,s_{i-1},s_{i+1},\dots,s_n)\in S_{-i}=\prod_{j\ne i}S_j,\qquad s=(s_i,s_{-i}).$$

$(s_i,s_{-i})$ is the same profile $s$ with player $i$'s entry pulled to the front for reading; it
is not a new object.

**Static game** (Tadelis p. 44): players choose **without observing** each other's choices. Timing
is irrelevant; information is what matters. A **finite game** (Tadelis Def. 3.4, p. 51) has
finitely many players and finitely many strategies for each.

**Ordinal invariance.** If $f:\mathbb R\to\mathbb R$ is strictly increasing and player $i$'s payoff
$u_i$ is replaced by $f\circ u_i$, every comparison of two of $i$'s strategies against a fixed
$s_{-i}$ keeps its direction. So dominance, IESDS, best responses to pure beliefs and pure Nash
equilibria are unchanged. (Expected payoffs over mixed strategies are not: there cardinal values
matter, [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · expected payoffs]].)

### Intuition

A game differs from a decision problem in one place: $u_i$ depends on **everybody's** choice, not
only on $i$'s. The triple records exactly what each player must know to reason about the others:
who they are, what they can do, and how each of them values each possible combination of
choices. Anything not in the triple (fairness, enforcement, what "should" happen) is not in the
game and cannot be used to solve it.

### Derivation

**Counting profiles.** A profile picks one strategy for each player independently, so by the
multiplication principle ([[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10]]; for each of the $|S_1|$ choices of player 1 there are $|S_2|$ choices of
player 2, and so on)

$$|S|=|S_1|\times|S_2|\times\dots\times|S_n| ,\qquad |S_{-i}|=\prod_{j\ne i}|S_j| .$$

With 3 players and 2 strategies each, $|S|=2\cdot2\cdot2=8$ profiles, and the payoff functions
consist of $8\times3=24$ numbers. With 2 players and 3 strategies each, $|S|=9$ cells and 18
numbers. $|S_{-i}|$ is the number of inequalities in any "for all $s_{-i}$" statement about player
$i$ (C02, C03).

**When a strategy is a plan.** If a player moves after observing something, a strategy must say
what to do in every contingency: with $m$ contingencies and $a$ actions in each, there are $a^m$
pure strategies, not $a$ ([[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as plans]]).
In a static game there is a single contingency, so strategies coincide with actions (Tadelis p. 47).

**Ordinal invariance, step by step.** Fix player $i$, two of her strategies $s_i,s_i'$ and a
profile of the others $s_{-i}$.

1. Suppose $u_i(s_i',s_{-i})>u_i(s_i,s_{-i})$.
2. $f$ strictly increasing means: $a>b\Rightarrow f(a)>f(b)$
   ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules]]: applying
   a strictly increasing function keeps the direction of an inequality).
3. Apply it with $a=u_i(s_i',s_{-i})$, $b=u_i(s_i,s_{-i})$: $f(u_i(s_i',s_{-i}))>f(u_i(s_i,s_{-i}))$.
4. Conversely, if $a\le b$ then $f(a)\le f(b)$ (if $a=b$ the values are equal; if $a<b$ step 2
   with the roles swapped), so a "not better" stays "not better".

Every definition in C02–C05 is a conjunction of comparisons of this form (one player, two of her
strategies, one fixed $s_{-i}$), so every one of them survives the transformation.

**Why not a common transformation of all players?** Each player can be transformed by her own
$f_i$. Comparisons across players ($u_1(s)$ versus $u_2(s)$) are never used by these concepts, so
nothing ties the scales together. Pareto comparisons also survive (each compares $u_i(s)$ with
$u_i(s')$ for the same $i$).

### Generic illustration

**Three coworkers choosing a lunch spot.** Coworkers 1, 2, 3 each pick spot $A$ or $B$ without
knowing the others' picks. Each enjoys company: 1 point for every **other** coworker at the same
spot. Each also has a favourite spot worth 1 extra point: $A$ for coworkers 1 and 2, $B$ for
coworker 3.

- Players: $I=\{1,2,3\}$.
- Strategies: $S_i=\{A,B\}$ for each $i$; $|S|=2^3=8$ profiles; $|S_{-i}|=2^2=4$.
- Let $m_i(s)$ be the number of players $j\ne i$ with $s_j=s_i$, and $f_i$ player $i$'s favourite
  ($f_1=f_2=A$, $f_3=B$). Payoffs:
  $$u_i(s)=m_i(s)+\mathbb 1[s_i=f_i],$$
  where $\mathbb 1[s_i=f_i]$ equals 1 if $i$ is at her favourite spot and 0 otherwise.
- Example values: $u_1(A,A,B)=1+1=2$ (coworker 2 is with her; $A$ is her favourite);
  $u_3(A,A,B)=0+1=1$; $u_3(A,A,A)=2+0=2$; $u_1(B,B,B)=2+0=2$.
- Notation check: for player 2 at $s=(A,B,B)$, $s_{-2}=(A,B)$ and $s=(s_2,s_{-2})=(B,(A,B))$;
  $u_2(s)=1+0=1$ (coworker 3 shares spot $B$; $B$ is not 2's favourite).

Ordinal invariance at work: replace each $u_i$ by $e^{u_i}$ (strictly increasing). Coworker 3's
comparison "against $s_{-3}=(A,A)$, $A$ beats $B$" was $2>1$ and becomes $e^2\approx7.39>e^1\approx2.72$:
same direction, same verdict. (This game returns in
[[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]], where its
equilibria are checked.)

### Recognize it when

- "Model this as a normal-form game", "write the game formally", "what are the players,
  strategies and payoffs".
- A story with simultaneous or unobserved choices and outcomes that depend on everyone's choice.
- A question asks how a prediction changes when payoffs are transformed (ordinal vs cardinal).

### Common mistakes

- Listing payoffs only for "relevant" profiles: $u_i$ must be defined on all of $S$.
- Writing outcomes (grades, years, quantities sold) where payoffs (utilities) are required.
- Confusing "simultaneous" with "at the same instant": the test is that no choice is observed.
- Treating $s_{-i}$ as an extra variable rather than the rest of the same profile.
- Using a cardinal comparison (a sum or an average of payoffs) and claiming it is invariant to any
  increasing transformation.

## Building payoff functions from a story

### Statement

To build $u_i$ from a verbal description, go through four steps (Tadelis p. 45 lists what must be
common knowledge: actions, outcomes, how actions map into outcomes, preferences over outcomes):

1. **Outcome function.** For every profile $s$, what happens: who sells how much, who wins, what
   is produced, who pays what. Write it as a formula or a table, with **every case** covered
   (ties, capacity limits, prices that cannot fall below zero).
2. **Preferences over outcomes.** How player $i$ values each outcome: profit $=$ revenue $-$ cost;
   money plus a weight on the other's money; a probability of winning; and so on.
3. **Compose.** $u_i(s)=$ (value to $i$) of (outcome of $s$).
4. **Strategy sets.** State feasibility: $S_i=[0,\bar x]$, $S_i=[0,\infty)$, a finite list. Bounds
   are part of the game and can matter for the solution (corners).

### Intuition

The story gives outcomes; the game needs utilities. Two stories with the same outcome table can be
different games (a selfish and an altruistic player rank the same outcomes differently), and two
different stories can be the same game. The composition step is where modelling choices are made,
so it should be explicit.

### Derivation

**A revenue-minus-cost payoff, expanded.** Suppose the outcome of $(x_i,x_j)$ is that player $i$
earns a price $P=A-x_i-x_j$ per unit on $x_i$ units and pays $c$ per unit. Then:

$$u_i=P\cdot x_i-c\,x_i$$
$$=(A-x_i-x_j)\,x_i-c\,x_i\qquad\text{(substitute the price)}$$
$$=A x_i-x_i^2-x_ix_j-c\,x_i\qquad\text{(distribute } x_i\text{ over the bracket)}$$
$$=(A-c)\,x_i-x_i^2-x_ix_j\qquad\text{(collect the terms in } x_i\text{)} .$$

The expanded form is what the first-order condition will need
([[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOCs]]).

**A floor creates a piecewise payoff.** If the price cannot be negative, the outcome is
$P=\max\{0,A-x_i-x_j\}$, and

$$u_i(x_i,x_j)=\begin{cases}(A-x_i-x_j)\,x_i-c\,x_i & \text{if } x_i+x_j<A,\\[2pt] -c\,x_i&\text{if } x_i+x_j\ge A,\end{cases}$$

because in the second case $\max\{0,\cdot\}=0$ and revenue vanishes
([[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]]).
At $x_i+x_j=A$ both lines give $-cx_i$, so the function is continuous at the kink.

**A tie rule is part of the outcome function.** If the lower price takes the whole market of $M$
buyers and equal prices split it, then the quantity sold by $i$ is

$$D_i(p_i,p_j)=\begin{cases}M&p_i<p_j\\ M/2&p_i=p_j\\ 0&p_i>p_j\end{cases},\qquad u_i=(p_i-c)\,D_i(p_i,p_j).$$

Omitting the middle line leaves $u_i$ undefined on the diagonal $p_i=p_j$, which is exactly where
equilibria of such games tend to sit.

**Preferences over the others' outcomes.** If a player cares about what the others get (altruism,
envy, fairness), step 2 changes and every cell must be recomputed, though the outcome table stays
the same: see [[Listas/theory/concepts/C01-normal-form-games#Other-regarding preferences|Other-regarding preferences]] below.

### Generic illustration

**Two stadium vendors.** Two vendors sell the same snack to 120 fans; each fan buys one unit from
the cheaper vendor, and equal prices split the fans equally. Each vendor chooses a low price 4 or a
high price 6 before seeing the other's sign; the unit cost is 1.

*Step 1, outcomes.* Units sold by $i$: 120 if $p_i<p_j$, 60 if $p_i=p_j$, 0 if $p_i>p_j$.

*Step 2–3, payoffs (selfish vendors: profit).*

| Profile $(p_1,p_2)$ | Units $(D_1,D_2)$ | $u_1=(p_1-1)D_1$ | $u_2=(p_2-1)D_2$ |
|---|---|---|---|
| $(4,4)$ | $(60,60)$ | $3\cdot60=180$ | $180$ |
| $(4,6)$ | $(120,0)$ | $3\cdot120=360$ | $0$ |
| $(6,4)$ | $(0,120)$ | $0$ | $360$ |
| $(6,6)$ | $(60,60)$ | $5\cdot60=300$ | $300$ |

*Step 4, strategy sets.* $S_1=S_2=\{4,6\}$.

The same outcome table with vendors who care about each other's profit is a different game: see
the illustration of [[Listas/theory/concepts/C01-normal-form-games#Other-regarding preferences|Other-regarding preferences]].

**A continuum with a floor.** Two boats fish a lake for $h_1,h_2\in[0,24]$ hours. The value of an
hour's catch is $20-(h_1+h_2)$ per boat-hour, never below zero, and fuel costs 2 per hour. Then

$$u_i(h_i,h_j)=\begin{cases}(18-h_i-h_j)\,h_i&h_i+h_j<20\\ -2h_i&h_i+h_j\ge20\end{cases}$$

(first line: $(20-h_i-h_j)h_i-2h_i$, then collect the $h_i$ terms: $(20-2-h_i-h_j)h_i$).

### Recognize it when

- The statement is a paragraph of prose and the first part asks for "the game" or "the matrix".
- Words like "splits equally", "if both choose the same", "cannot be negative", "at most",
  "values the other's payoff at": each is a case or a term the payoff must carry.
- A question changes the preferences (altruism, guilt, a sanction, a bonus) and asks whether the
  prediction changes.

### Common mistakes

- Forgetting the tie case, the zero-price floor, or a capacity bound.
- Writing the cost only in the cells where it "matters" (a cost paid regardless of the outcome
  belongs in every cell where the action is taken).
- Mixing up whose payoff goes first in a cell.
- Reusing the outcome table as the payoff table after the story added a preference term.
- Leaving the strategy set unbounded when the story bounds it (hours in a day, a budget).

## Matrix representation

### Statement

A finite two-player game is a **bimatrix** (Tadelis §3.2, pp. 50–52): rows are player 1's
strategies, columns player 2's, and cell $(r,c)$ holds the pair $\bigl(u_1(r,c),\,u_2(r,c)\bigr)$,
**player 1's payoff first** (Gibbons p. 3).

- A game with **three players** is a list of matrices: player 3 chooses the matrix, player 1 the
  row, player 2 the column; each cell holds a triple $(u_1,u_2,u_3)$.
- A two-player game is **symmetric** if $S_1=S_2$ and $u_2(a,b)=u_1(b,a)$ for all $a,b$: player 2's
  payoff at $(a,b)$ is what player 1 would get with the roles swapped. In the matrix, the payoff
  pairs are mirrored across the main diagonal.
- Continuous games (quantities, prices, efforts) are normal-form games that are **not** matrices;
  their payoff functions are formulas (Tadelis pp. 49–50).

### Intuition

The matrix is a lookup table for $u_1$ and $u_2$ at once. Reading player 1's payoffs down a
**column** answers "what is best for 1 if 2 does this?"; reading player 2's payoffs along a **row**
answers the same for 2. Every later method (dominance checks, the underline method) is a scan of
the matrix in one of these two directions.

### Derivation

**Filling a cell.** For cell $(r,c)$: (i) compute the outcome of the profile $(r,c)$; (ii) evaluate
$u_1$ at it; (iii) evaluate $u_2$ at it; (iv) write $(u_1,u_2)$ in that order.

**Checking symmetry.** For each pair of strategies $a,b$, compare the second entry of cell $(a,b)$
with the first entry of cell $(b,a)$; symmetry requires equality for all $|S_1|^2$ ordered pairs. On
the diagonal $(a,a)$ this says $u_1(a,a)=u_2(a,a)$.

**How many numbers.** A two-player matrix with $m$ rows and $k$ columns holds $2mk$ payoffs; a
three-player game with $m,k,\ell$ strategies holds $3mk\ell$ payoffs in $\ell$ matrices of size
$m\times k$.

### Generic illustration

The vendors of the previous section, with $L=4$ and $H=6$:

| 1 \ 2 | $L$ | $H$ |
|---|---|---|
| $L$ | 180, 180 | 360, 0 |
| $H$ | 0, 360 | 300, 300 |

Symmetry check: cell $(L,H)$ has second entry 0 and cell $(H,L)$ has first entry 0 ✓; cell $(H,L)$
has second entry 360 and cell $(L,H)$ has first entry 360 ✓; diagonal cells have equal entries ✓.

**Three vendors**, same 120 fans and prices. The fans split equally among the vendors at the
lowest posted price. Vendor 3 chooses the matrix.

*Vendor 3 plays $L$:*

| 1 \ 2 | $L$ | $H$ |
|---|---|---|
| $L$ | 120, 120, 120 | 180, 0, 180 |
| $H$ | 0, 180, 180 | 0, 0, 360 |

*Vendor 3 plays $H$:*

| 1 \ 2 | $L$ | $H$ |
|---|---|---|
| $L$ | 180, 180, 0 | 360, 0, 0 |
| $H$ | 0, 360, 0 | 200, 200, 200 |

Cell by cell: three at $L$ share 120 fans, $40\cdot(4-1)=120$ each; two at $L$ share, $60\cdot3=180$
each, the $H$ vendor sells nothing; one at $L$ takes all, $120\cdot3=360$; three at $H$ share,
$40\cdot(6-1)=200$ each.

### Recognize it when

- "Write the game in matrix form", "represent as a bimatrix", "draw the payoff table".
- Two or three players with a short list of actions each.
- The question says "it suffices to describe one player's payoffs and explain how the other's
  differ": a symmetric game.

### Common mistakes

- Swapping the order inside a cell (player 2's payoff first).
- Reading player 1's best reply along a row instead of down a column.
- Drawing a three-player game as one matrix with triples but no indication of who picks the matrix.
- Calling a game symmetric because the matrix "looks balanced" without checking
  $u_2(a,b)=u_1(b,a)$ cell by cell.

## Common knowledge and rationality

### Statement

**Common knowledge** (Tadelis Def. 3.1, p. 45). Let $K(E)$ mean "every player knows $E$" and
define $K^1(E)=K(E)$, $K^{m+1}(E)=K\bigl(K^m(E)\bigr)$. The event $E$ is common knowledge if $K^m(E)$
holds for **every** $m\ge1$: everyone knows $E$, everyone knows that everyone knows $E$, and so on
without end. **Mutual knowledge** is $K^1$ alone.

**Complete information**: the game $G$ itself (players, strategy sets, payoff functions) is common
knowledge.

**The maintained assumptions** (Tadelis §3.3.1, pp. 54–55):

| Assumption | Content | What needs it |
|---|---|---|
| Rationality | each player maximizes her payoff given her beliefs | strict dominance ([[Listas/theory/concepts/C02-dominance#Strict dominance|C02]]) |
| Intelligence | each player knows the game and can compute | seeing that a strategy is dominated |
| Common knowledge of rationality | rationality is common knowledge | IESDS and rationalizability ([[Listas/theory/concepts/C03-iesds#The procedure|C03]], [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]) |
| Self-enforcement | a prediction must be something each player is willing to follow on her own | every non-cooperative concept, Nash equilibrium in particular ([[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]]) |

Round $k$ of iterated elimination uses $K^{k-1}$(rationality): round 1 needs only rationality,
round 2 needs "each knows the others are rational", and so on.

### Intuition

A player who must guess what others do needs a model of how they think. Common knowledge is the
assumption that this modelling does not break down at any depth: I can rely on you being rational,
on you relying on me being rational, and so on. Each extra round of "I know that you know" is one
more thing that can fail in practice, so predictions that use many rounds are more fragile than
predictions that use one.

### Derivation

**How much knowledge a $k$-round elimination uses.**

1. Round 1 removes strategies a rational player never uses: needs only that each player is
   rational (and intelligent).
2. Round 2 removes strategies that are dominated **once the others' round-1 removals are taken as
   given**: player $i$ must know the others are rational, $K^1(\text{R})$.
3. Round $k$ removes strategies dominated given the others' round-$(k-1)$ survivors, which were
   computed using $K^{k-2}(\text{R})$; so player $i$ must know that, i.e. $K^{k-1}(\text{R})$.

By induction, a prediction reached after $k$ rounds needs rationality plus $k-1$ levels of mutual
knowledge of rationality; common knowledge covers every finite $k$.

**How fragile one level is: a threshold.** Suppose player 1's best choice depends on player 2
being rational, and player 1 believes that with probability $\varepsilon$ player 2 is not (and then
plays the strategy that hurts 1). Player 1's expected payoff from a strategy is the
probability-weighted average of its payoffs
([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]), and the
comparison of two such averages is a comparison of two linear functions of $\varepsilon$
([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · linear functions of a probability]]).

### Generic illustration

| 1 \ 2 | $L$ | $R$ |
|---|---|---|
| $U$ | 3, 2 | −50, 1 |
| $D$ | 2, 1 | 2, 0 |

*Player 2.* $L$ against $R$: row $U$: $2>1$; row $D$: $1>0$. So $L$ strictly dominates $R$; a
rational player 2 plays $L$.

*Player 1, if she knows 2 is rational.* She expects $L$; $u_1(U,L)=3>2=u_1(D,L)$, so she plays $U$.
The prediction $(U,L)$ uses one level of knowledge of rationality.

*Player 1, if she doubts.* Let $\varepsilon$ be her probability that 2 plays $R$.

$$E[u_1(U)]=3(1-\varepsilon)+(-50)\varepsilon=3-3\varepsilon-50\varepsilon=3-53\varepsilon ,\qquad E[u_1(D)]=2 .$$

$U$ is at least as good as $D$ iff $3-53\varepsilon\ge2$; subtract 2: $1-53\varepsilon\ge0$; add
$53\varepsilon$: $1\ge53\varepsilon$; divide by $53>0$: $\varepsilon\le\tfrac1{53}\approx0.019$. A doubt
of about 2% about the other's rationality overturns the prediction, because the downside ($-50$) is
large relative to the gain from $U$ (1). The same logic is Cabral's warning (p. 163) that
predictions resting on others' rationality can be fragile.

### Recognize it when

- The question asks which assumptions a prediction uses, or "how many levels of knowledge of
  rationality" an elimination needs.
- "Complete information", "common knowledge", "everyone knows that everyone knows".
- A player's best choice depends on whether the other is rational, and the question introduces a
  small probability of irrational play.

### Common mistakes

- Treating mutual knowledge ("everyone knows") as common knowledge.
- Claiming that IESDS needs only rationality: only its first round does.
- Saying Nash equilibrium follows from common knowledge of rationality: that yields
  rationalizability; Nash equilibrium adds correct beliefs
  ([[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]]).
- Confusing complete information (the game is common knowledge) with perfect information (every
  move is observed: [[Listas/theory/concepts/C11-extensive-form#Perfect and imperfect information|C11]]).

## Evaluating solution concepts

### Statement

A **solution concept** is a method that maps every game into a set of strategy profiles, its
**equilibria**: the theory's prediction (Tadelis p. 54; slides, Lecture 1). It is judged on three
criteria (Tadelis §3.3.2, pp. 55–56):

- **Existence:** does it predict something in a wide class of games?
- **Uniqueness:** how sharply does it restrict the prediction (ideally to one profile)?
- **Invariance:** does the prediction survive small changes in the payoffs? Formally, if every payoff
  of every player moves by at most a small $\varepsilon>0$ (players and strategy sets unchanged), the
  set of equilibria should not change.

Outcomes are judged separately, by **Pareto optimality** (§3.3.3, Def. 3.5, p. 57;
[[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02]]): a concept can be
a good predictor and still predict a wasteful outcome.

| Concept | Assumptions used | Existence | Uniqueness | Invariance |
|---|---|---|---|---|
| Strict dominant-strategy equilibrium ([[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02]]) | rationality | rare | yes when it exists (Prop. 4.1) | yes |
| IESDS ([[Listas/theory/concepts/C03-iesds#The procedure|C03]]) | common knowledge of rationality | always, in finite games | often fails | yes |
| Rationalizability ([[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04]]) | common knowledge of rationality | always, in finite games | often fails | yes |
| Pure Nash equilibrium ([[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05]]) | + correct beliefs | not always (mixed: always in finite games) | often fails | strict equilibria yes; non-strict ones can vanish |

### Intuition

The criteria pull against each other. "Anything can happen" always exists and is perfectly robust,
but predicts nothing. "Every player uses a dominant strategy" is sharp and robust, but most games
have no dominant strategies. Each concept of the course is a different compromise; knowing where a
concept sits tells you what to expect when you apply it (for example, that a Nash analysis may
return several equilibria and that this is not an error).

### Derivation

**Invariance of anything that rests on strict inequalities.** Suppose a prediction is justified by
finitely many strict inequalities $u_i(a)-u_i(b)>0$, with smallest margin $g>0$. Perturb every payoff
by at most $\varepsilon$. Each difference of two payoffs moves by at most $2\varepsilon$ (one term can
fall by $\varepsilon$ while the other rises by $\varepsilon$), so each margin stays above
$g-2\varepsilon$, which is positive when $\varepsilon<g/2$
([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]). So strict dominance,
IESDS removals and **strict** Nash equilibria are invariant (C02 gives the same argument in detail).

**Non-invariance of anything that rests on a tie.** If a prediction needs $u_i(a)\ge u_i(b)$ with
equality, raising $u_i(b)$ by any $\delta>0$ reverses it. Weak dominance and non-strict Nash
equilibria fail invariance for this reason.

**Nesting of the predictions** (stated in C03–C05): a strict dominant-strategy equilibrium, when it
exists, is the only survivor of IESDS and the only Nash equilibrium; every Nash equilibrium is
rationalizable; every rationalizable strategy survives IESDS. Sharper concepts predict subsets of
what weaker ones predict, at the price of stronger assumptions.

### Generic illustration

**The two vendors** (prisoner's dilemma of C02: $L$ strictly dominant, margins $360-300=60$ against
$H$ and $180-0=180$ against $L$).

- Existence: a strict dominant-strategy equilibrium exists, $(L,L)$.
- Uniqueness: it is the only one; IESDS and Nash equilibrium give the same single profile.
- Invariance: $g=\min\{60,180\}=60$, so any perturbation of every payoff by less than $30$ keeps $L$
  strictly dominant.
- Outcome: $(L,L)$ is Pareto dominated by $(H,H)$.

**The lunch game** (C05).

- Dominant-strategy equilibrium: none. Coworker 1's best spot flips with the others: against $(A,A)$,
  $A$ gives 3 and $B$ gives 0; against $(B,B)$, $A$ gives 1 and $B$ gives 2.
- IESDS: removes nothing (each spot is best against something), so all 8 profiles survive.
- Nash: two equilibria, $(A,A,A)$ and $(B,B,B)$. Both are strict (C05), hence invariant.

**A non-strict equilibrium that is not invariant.** In the game of
[[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · relation to dominance]],
$(D,R)$ is an equilibrium only because player 1 ties ($u_1(U,R)=u_1(D,R)=0$). Raise $u_1(U,R)$ to
$0.001$: now $U$ is player 1's unique best response to $R$ and $(D,R)$ is no longer an equilibrium.

### Recognize it when

- "Evaluate this solution concept", "is the prediction unique / robust?", "does it always exist?".
- A question compares dominance, IESDS and Nash on the same game.
- A perturbation question: "if a payoff changes slightly, does the prediction change?".

### Common mistakes

- Treating non-uniqueness as a failure of the analysis rather than a property of the concept.
- Calling an equilibrium "bad" because it is Pareto dominated: that judges the outcome, not the
  concept.
- Counting adding a player or a strategy as a "small change" (invariance only moves payoffs,
  Tadelis p. 56).
- Claiming every Nash equilibrium is robust: only strict ones are.

## Zero-sum games and minimax

### Statement

A two-player game is **zero-sum** if $u_1(s)+u_2(s)=0$ for every profile $s$, and **constant-sum** if
$u_1(s)+u_2(s)=k$ for all $s$. (Subtracting the constant $k$ from player 2's payoffs is a strictly
increasing transformation, so constant-sum games behave as zero-sum ones for pure-strategy analysis.)
The game is written as **one matrix** of player 1's payoffs; player 2 receives the negative.
Examples: Rock-Paper-Scissors (Tadelis §3.2.2, p. 52), Matching Pennies (§6.2.1, p. 108). Strictly
competitive games are treated in Muñoz-Garcia & Toro-Gonzalez Ch. 3 (pp. 85–151).

With $u=u_1$:

- player 1's **maxmin** (security) value $\underline v=\max_{s_1}\min_{s_2}u(s_1,s_2)$: what she can
  guarantee;
- the **minmax** value $\overline v=\min_{s_2}\max_{s_1}u(s_1,s_2)$: the least player 2 can hold her to;
- a **saddle point** is a cell $s^*$ that is the **minimum of its row and the maximum of its column**:
  $u(s_1,s_2^*)\le u(s^*)\le u(s_1^*,s_2)$ for all $s_1,s_2$.

Facts: (i) $\underline v\le\overline v$ always; (ii) in a zero-sum game, $s^*$ is a pure Nash
equilibrium iff it is a saddle point; (iii) if a saddle point exists, $\underline v=\overline v=u(s^*)$,
so all pure equilibria give the same payoffs and are interchangeable; (iv) **minimax theorem** (von
Neumann): with mixed strategies, $\max_{\sigma_1}\min_{\sigma_2}u=\min_{\sigma_2}\max_{\sigma_1}u$ (the
**value**), and equilibrium strategies are exactly the maxmin strategies.

**In any game** (not only zero-sum), player $i$'s **minmax payoff**
$\underline v_i=\min_{s_{-i}}\max_{s_i}u_i(s_i,s_{-i})$ is the lowest payoff the others can force on $i$
when she best-responds; it is the punishment benchmark of repeated games (MWG Ch. 12 App. A, p. 421;
[[Listas/theory/concepts/C17-infinitely-repeated#Folk theorem|C17 · folk theorem]]).

### Intuition

When one player's gain is exactly the other's loss, there is nothing to coordinate on and nothing to
share: each player can only defend herself. Maxmin is the cautious "assume the worst" choice; minmax is
the opponent's cautious choice. When the two meet at a saddle point, caution and best-responding
coincide, and the game has a well-defined value.

### Derivation

**(i) $\underline v\le\overline v$.** For any $s_1$ and $s_2$:

$$\min_{t_2}u(s_1,t_2)\ \le\ u(s_1,s_2)\ \le\ \max_{t_1}u(t_1,s_2)$$

(a minimum over a row is at most any entry of the row; a maximum over a column is at least any entry
of the column). The left end does not depend on $s_2$ and the right end does not depend on $s_1$, so
the inequality between the two ends holds for all pairs; take the largest left end over $s_1$ and the
smallest right end over $s_2$: $\underline v\le\overline v$.

**(ii) Equilibrium = saddle point.** Player 1 maximizes $u$: $s_1^*\in BR_1(s_2^*)$ says $u(s^*)$ is the
**maximum of its column**. Player 2 maximizes $-u$, i.e. minimizes $u$: $s_2^*\in BR_2(s_1^*)$ says
$u(s^*)$ is the **minimum of its row**. Both together are the saddle-point inequalities.

**(iii) Saddle point gives the value.** At a saddle point $s^*$:
$\underline v\ge\min_{s_2}u(s_1^*,s_2)=u(s^*)$ (row minimum attained at $s_2^*$) and
$\overline v\le\max_{s_1}u(s_1,s_2^*)=u(s^*)$ (column maximum attained at $s_1^*$). So
$u(s^*)\le\underline v\le\overline v\le u(s^*)$: all equal. Every saddle point therefore has the same
payoff, and if $s^*$ and $t^*$ are saddle points, so is $(s_1^*,t_2^*)$: its payoff is at least the
minimum of row $s_1^*$ (which is $v$) and at most the maximum of column $t_2^*$ (also $v$), so it equals
$v$, the minimum of its row and the maximum of its column.

**(iv) Mixed security levels in a 2×2 game.** With probability $p$ on row 1, player 1's expected payoff
against each column is a line in $p$
([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]). Her guaranteed payoff is the
**lower envelope** (the smaller of the two lines), and she maximizes it. If the lines cross inside
$[0,1]$ with opposite slopes, the maximum of the lower envelope is at the crossing, where the two
lines are equal ([[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04]]):
the same indifference condition that defines a mixed equilibrium
([[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10]]). The minimax theorem is
stated, not proved, in this course.

### Generic illustration

**A saddle point.** Player 1's payoffs (player 2 gets the negative):

| | $L$ | $C$ | $R$ | row min |
|---|---|---|---|---|
| $T$ | 4 | 2 | 5 | **2** |
| $M$ | 3 | 1 | 0 | 0 |
| $B$ | 6 | −1 | 2 | −1 |
| column max | 6 | **2** | 5 | |

$\underline v=\max\{2,0,-1\}=2$ (at $T$); $\overline v=\min\{6,2,5\}=2$ (at $C$). Equal, so $(T,C)$ is a
saddle point: 2 is the smallest entry of row $T$ and the largest of column $C$. It is the pure Nash
equilibrium, and the value of the game is 2.

**No saddle point: mix.**

| | $c_1$ | $c_2$ | row min |
|---|---|---|---|
| $r_1$ | 3 | −1 | −1 |
| $r_2$ | −2 | 1 | −2 |
| column max | 3 | 1 | |

Pure: $\underline v=-1<1=\overline v$, no saddle point. Player 1 puts $p$ on $r_1$:

- against $c_1$: $3p-2(1-p)=5p-2$; against $c_2$: $-p+(1-p)=1-2p$;
- crossing: $5p-2=1-2p$; add $2p+2$: $7p=3$; $p=\tfrac37$; guaranteed payoff $5\cdot\tfrac37-2=\tfrac17$.

Player 2 puts $q$ on $c_1$: row $r_1$ gives $3q-(1-q)=4q-1$, row $r_2$ gives $-2q+(1-q)=1-3q$; she
minimizes the **upper** envelope, at the crossing $4q-1=1-3q$, i.e. $q=\tfrac27$, value
$4\cdot\tfrac27-1=\tfrac17$. Both computations give $\tfrac17$, as the minimax theorem asserts, and
$-1\le\tfrac17\le1$.

### Recognize it when

- "One player's gain is the other's loss", "strictly competitive", "zero-sum", "constant-sum".
- "What can a player guarantee?", "security level", "maxmin", "minmax", "value of the game".
- Repeated-game questions about the harshest punishment the others can impose (minmax payoff).

### Common mistakes

- Using maxmin reasoning in a non-zero-sum game and calling it the equilibrium.
- Swapping the order: $\max\min$ (player 1's guarantee) is not $\min\max$ (player 2's).
- Concluding "the game has no value" when there is no pure saddle point: the value exists in mixed
  strategies.
- Writing both players' payoffs as positive numbers in a zero-sum matrix and reading player 2's
  best responses as maxima of player 1's entries.

## Other-regarding preferences

### Statement

A story fixes **material payoffs** $m_i(s)$ (money, years, grades). Utilities may depend on the others'
material payoffs too; the game is $\langle I,\{S_i\},\{u_i\}\rangle$ with these utilities, and every
solution concept is applied to $u$, never to $m$. Two standard forms:

- **Altruism (or spite):** $u_i=m_i+\lambda\sum_{j\ne i}m_j$, with $\lambda>0$ altruism and $\lambda<0$
  spite. Tadelis's altruistic prisoner's dilemma (p. 53) is of this kind (each year in prison costs the
  prisoner 1 and his partner $\tfrac12$).
- **Inequity aversion** (Fehr–Schmidt form, two players; a standard model, not in the course books):
  $$u_i=m_i-\alpha\max\{m_j-m_i,0\}-\beta\max\{m_i-m_j,0\},\qquad \alpha\ge\beta\ge0,$$
  where $\alpha$ is the distaste for being behind (envy) and $\beta$ for being ahead (guilt).

### Intuition

Self-interest is a modelling assumption, not part of game theory. If people care about others, the
right game has those concerns in the payoffs; solving the selfish game instead is "garbage in, garbage
out" (Tadelis p. 53). Other-regarding terms change the **margins**: altruism makes hurting the other
costly to oneself, guilt makes taking advantage less attractive, envy makes falling behind painful.

### Derivation

Take a symmetric 2×2 game with material payoffs $R,S,T,P$ (as in
[[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02]]) and $T>R>P>S$.

**Altruism.** Recompute each cell with $u_i=m_i+\lambda m_j$:

| 1 \ 2 | $C$ | $D$ |
|---|---|---|
| $C$ | $R(1+\lambda),\ R(1+\lambda)$ | $S+\lambda T,\ T+\lambda S$ |
| $D$ | $T+\lambda S,\ S+\lambda T$ | $P(1+\lambda),\ P(1+\lambda)$ |

1. $C$ beats $D$ against $C$ iff $R(1+\lambda)>T+\lambda S$; expand and collect $\lambda$:
   $\lambda(R-S)>T-R$; divide by $R-S>0$: $\lambda>\dfrac{T-R}{R-S}$.
2. $C$ beats $D$ against $D$ iff $S+\lambda T>P(1+\lambda)$; collect: $\lambda(T-P)>P-S$; divide by
   $T-P>0$: $\lambda>\dfrac{P-S}{T-P}$.
3. $C$ is strictly dominant iff both hold
   ([[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · thresholds]]); if
   only the first holds, $C$ is the best response to $C$ and $D$ to $D$: a coordination game.

**Inequity aversion.** The unequal cells: at $(D,C)$ the defector has $T$, the cooperator $S$, gap
$T-S>0$. So $u(D\text{ vs }C)=T-\beta(T-S)$ and $u(C\text{ vs }D)=S-\alpha(T-S)$; equal cells are unchanged.

1. $C$ is a best response to $C$ iff $R\ge T-\beta(T-S)$; add $\beta(T-S)-R$: $\beta(T-S)\ge T-R$; divide
   by $T-S>0$: $\beta\ge\dfrac{T-R}{T-S}$.
2. Against $D$: $D$ gives $P$, $C$ gives $S-\alpha(T-S)<S<P$; $D$ stays the best response.
3. So with enough guilt, $\beta\ge\frac{T-R}{T-S}$, the prisoner's dilemma becomes a coordination game
   with equilibria $(C,C)$ and $(D,D)$ (a stag hunt,
   [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05]]);
   envy $\alpha$ only reinforces $D$ against $D$.

### Generic illustration

**The two vendors** of the earlier sections: $C=H$ (price 6), $D=L$ (price 4); $R=300$, $S=0$,
$T=360$, $P=180$.

*Altruism*, cell by cell:

| 1 \ 2 | $H$ | $L$ |
|---|---|---|
| $H$ | $300+300\lambda,\ 300+300\lambda$ | $360\lambda,\ 360$ |
| $L$ | $360,\ 360\lambda$ | $180+180\lambda,\ 180+180\lambda$ |

- $H$ beats $L$ against $H$: $300+300\lambda>360\iff300\lambda>60\iff\lambda>\tfrac15$ (the formula:
  $\frac{T-R}{R-S}=\frac{60}{300}$ ✓).
- $H$ beats $L$ against $L$: $360\lambda>180+180\lambda\iff180\lambda>180\iff\lambda>1$ (formula:
  $\frac{P-S}{T-P}=\frac{180}{180}$ ✓).
- So: $\lambda<\tfrac15$, still a prisoner's dilemma; $\tfrac15<\lambda<1$, a coordination game; $\lambda>1$,
  $H$ strictly dominant. The outcome table never changed.

*Inequity aversion:* threshold $\beta\ge\frac{T-R}{T-S}=\frac{60}{360}=\tfrac16$. Check at $\beta=\tfrac14$:
undercutting a rival at 6 gives $360-\tfrac14\cdot360=270<300$, so 6 is the best response to 6, while 4
remains the best response to 4.

### Recognize it when

- "The player also cares about the other's payoff", "feels guilty / envious", "dislikes inequality",
  "altruistic", "weight $\lambda$ on the other's welfare".
- A question asks how much concern for others is needed to sustain cooperation (a threshold on
  $\lambda$, $\alpha$ or $\beta$).
- Experimental-sounding stories (ultimatum offers rejected, gifts, fairness).

### Common mistakes

- Solving the material game and adding the preference term afterwards to the equilibrium payoff only.
- Changing only the cell that "seems" affected: every cell with unequal or other-player payoffs changes.
- Mixing up $\alpha$ (being behind) and $\beta$ (being ahead) in the inequity-aversion form.
- Forgetting the $\max\{\cdot,0\}$: each player is behind or ahead, never both.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Players strategies and payoffs

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 2|Question 2]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#12. Tadelis 5.8|12. Tadelis 5.8]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 6|Question 6]] · [[Listas/theory/maps/ps-1#Question 9|Question 9]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Building payoff functions from a story

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.2 Turning the grade game into an experiment|C1.2 Turning the grade game into an experiment]] · [[Listas/theory/maps/conceptual-lectures-01-09#C3.3 Chris refuses to follow|C3.3 Chris refuses to follow]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 5|Question 5]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 3|Question 3]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#9. Tadelis 3.6|9. Tadelis 3.6]] · [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]] · [[Listas/theory/maps/pratica-lecture-01#17. Tadelis 4.3|17. Tadelis 4.3]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#11. Tadelis 12.3|11. Tadelis 12.3]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 5|Question 5]] · [[Listas/theory/maps/ps-1#Question 8|Question 8]] · [[Listas/theory/maps/ps-1#Question 10|Question 10]]
- **PS 3:** [[Listas/theory/maps/ps-3#Question 7|Question 7]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Matrix representation

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#2. Tadelis 3.4|2. Tadelis 3.4]] · [[Listas/theory/maps/pratica-lecture-01#10. Tadelis 3.7|10. Tadelis 3.7]] · [[Listas/theory/maps/pratica-lecture-01#12. Tadelis 4.2|12. Tadelis 4.2]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]]
- **Practice L2:** [[Listas/theory/maps/pratica-lecture-02#2. Tadelis 5.6|2. Tadelis 5.6]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#1. Tadelis 6.5|1. Tadelis 6.5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 1|Question 1]] · [[Listas/theory/maps/ps-1#Question 3|Question 3]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 2|Question 2]]

### Common knowledge and rationality

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C1.2 Turning the grade game into an experiment|C1.2 Turning the grade game into an experiment]] · [[Listas/theory/maps/conceptual-lectures-01-09#C1.4 Two arguments with a missing ingredient|C1.4 Two arguments with a missing ingredient]]
- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 3|Question 3]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|5. Muñoz-Garcia Ex. 13]] · [[Listas/theory/maps/pratica-lecture-01#6. Tadelis 4.5|6. Tadelis 4.5]] · [[Listas/theory/maps/pratica-lecture-01#14. Muñoz-Garcia Ex. 12|14. Muñoz-Garcia Ex. 12]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#1. Gibbons 3.1|1. Gibbons 3.1]]
- **PS 1:** [[Listas/theory/maps/ps-1#Question 1|Question 1]]

### Evaluating solution concepts

- **Exam-style list, Lecture 1:** [[Listas/theory/maps/lista-lecture-01#Question 1|Question 1]] · [[Listas/theory/maps/lista-lecture-01#Question 4|Question 4]] · [[Listas/theory/maps/lista-lecture-01#Question 6|Question 6]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|8. Muñoz-Garcia Ex. 9]]

### Zero-sum games and minimax

- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 7|Question 7]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#1. Tadelis 3.2|1. Tadelis 3.2]] · [[Listas/theory/maps/pratica-lecture-01#16. Tadelis 4.7|16. Tadelis 4.7]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#16. MWG 9.B.4|16. MWG 9.B.4]]

### Other-regarding preferences

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.3 Chris refuses to follow|C3.3 Chris refuses to follow]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.3 Neutral offers to an unprepared UK|C4.3 Neutral offers to an unprepared UK]] · [[Listas/theory/maps/conceptual-lectures-01-09#C6.2 Why do proposers share?|C6.2 Why do proposers share?]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]]
<!-- used-in:end -->
