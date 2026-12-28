---
tags: [theory, concept]
date: 2026-12-05
---

# Extensive-form games and strategies

The extensive form describes a game as a tree: who moves when, what each mover can do, what each
mover knows when moving (information sets), what Nature draws, and the payoffs at the end of every
path. It is the object behind every sequential game in the course: backward induction, subgame
perfection, bargaining, repeated games and signaling all start from it. This note covers the
representation itself: drawing the tree, classifying its information, writing strategies as complete
contingent plans, counting them, and converting the tree into a normal form in which Nash equilibria
can be found. Reach for it when a question says "draw the game tree", "is this a game of perfect or
imperfect information", "how many strategies / terminal nodes / information sets", "write the normal
(strategic) form", or "find all Nash equilibria" of a sequential game.

**Prerequisites:** [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|probability distributions]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|independence]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|finite geometric sum]] · [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|players, strategies and payoffs]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|matrix representation]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|pure equilibria in a matrix]] · [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|mixed strategies]]
**Lecture notes:** [[Notas/L03/L03-01-extensive-form|L03 extensive form]] (Defs. 7.1–7.3, trust game, card game) · [[Notas/L03/L03-02-strategies|L03 strategies]] (Defs. 7.4–7.7, counting, mixed vs behavioral, perfect recall) · [[Notas/L03/L03-03-normal-form-and-paths|L03 normal form and paths]] (Def. 7.8, equilibria held up by off-path plans) · [[Notas/L01/L01-02-information-and-strategies|L01 information and strategies]]
**Books:** Tadelis Ch. 7: §7.1 The Extensive-Form Game (p. 130; 7.1.1 Game Trees p. 132, 7.1.2 Imperfect versus Perfect Information p. 136), §7.2 Strategies and Nash Equilibrium (p. 137; 7.2.1 Pure Strategies p. 137, 7.2.2 Mixed versus Behavioral Strategies p. 139, 7.2.3 Normal-Form Representation of Extensive-Form Games p. 143), §7.3 Nash Equilibrium and Paths of Play (p. 145) · Gibbons §2.4.A Extensive-Form Representation of Games (p. 115) · MWG §7.C The Extensive Form Representation of a Game (p. 221), §7.D Strategies and the Normal Form Representation of a Game (p. 228), §7.E Randomized Choices (p. 231) · Muñoz-Garcia & Toro-Gonzalez Ch. 1, from extensive to normal form (Ex. 1–4, pp. 2–8).

**Running illustration (not from any list): the design game.**

- Player 1 (an incumbent) picks a design $A$, $B$ or $C$.
- Player 2 (an entrant) sees whether the design is $A$, but cannot tell $B$ from $C$. It then copies
  ($k$) or differentiates ($d$).
- Only after $(A,k)$, player 1 moves again: sue ($s$) or not ($n$).

Terminal payoffs (player 1, player 2):

| Path | $A,k,s$ | $A,k,n$ | $A,d$ | $B,k$ | $B,d$ | $C,k$ | $C,d$ |
|---|---|---|---|---|---|---|---|
| Payoffs | $(2,-1)$ | $(1,3)$ | $(4,2)$ | $(0,3)$ | $(3,1)$ | $(3,0)$ | $(1,2)$ |

## Game trees and information sets

### Statement

A **game tree** (Tadelis Def. 7.1) is a set of nodes with a precedence relation: a **root** $x_0$ that
precedes every other node, every other node with exactly one immediate predecessor, and **terminal
nodes** $Z$ that precede nothing; payoffs $v_i:Z\to\mathbb R$ sit on terminal nodes. Every non-terminal
node belongs either to a player $i$, with an action set $A_i(x)$, or to **Nature**, with a probability
distribution over its branches.

**Information sets** (Def. 7.2): each player's decision nodes are partitioned into information sets
$h\in H_i$. If $h$ contains several nodes, the player knows only that she is at one of them. All nodes
of one information set belong to the same player and have **the same action set**,
$A_i(x)=A_i(x')$, written $A_i(h)$. An information set is drawn as a dashed line (or ellipse) joining its
nodes.

### Intuition

The tree records the order of moves; the information sets record what each mover has observed. Two
nodes joined in one information set are two histories the player cannot tell apart, so she must take
the same action at both. That is also why their menus must coincide: if they differed, the menu itself
would reveal where she is.

### Derivation

1. **Outcomes are paths.** Because every node except the root has exactly one predecessor, tracing
   predecessors back from any terminal node gives a unique path to the root. So terminal nodes and
   complete paths of play are in one-to-one correspondence.
2. **Counting terminal nodes.** If every path has the same number of moves $D$ and every node at depth
   $t$ has $m_t$ branches, each path is a sequence of choices, one from each depth, so (multiplication
   principle) $|Z|=m_1m_2\cdots m_D$. In general trees, count leaves branch by branch: $|Z|$ equals the
   sum over the root's branches of the number of leaves below each.
3. **Counting decision nodes.** With $m$ branches at every node and $D$ levels of moves, there are
   $1+m+m^2+\dots+m^{D-1}$ decision nodes. Call it $N$; then $mN=m+m^2+\dots+m^D$ and subtracting,
   $mN-N=m^D-1$, so $N=\frac{m^D-1}{m-1}$
   ([[Listas/theory/math/M05-geometric-series#Finite geometric sum|M05, finite geometric sum]]).
4. **Why actions must coincide within an information set.** Suppose $x,x'\in h$ and some action $a$ is
   available at $x$ but not at $x'$. A player who sees $a$ on her menu knows she is not at $x'$: she
   can distinguish the nodes, contradicting that they share an information set. So
   $A_i(x)=A_i(x')$.
5. **Counting information sets.** Each player's information sets partition her own decision nodes, so
   the number of information sets is at most the number of decision nodes, with equality iff every
   information set is a singleton.

### Generic illustration

The design game:

- Decision nodes: the root (player 1); three nodes of player 2 (after $A$, $B$, $C$); one node of
  player 1 after $(A,k)$. Five decision nodes.
- Terminal nodes: below $A$: $(A,k,s)$, $(A,k,n)$, $(A,d)$, three leaves; below $B$: two; below $C$: two.
  $|Z|=3+2+2=7$.
- Information sets: player 1 has $\{x_0\}$ and $\{x_{Ak}\}$, two singletons. Player 2 has
  $h_A=\{x_A\}$ and $h_{BC}=\{x_B,x_C\}$. Four information sets in all, for five decision nodes.
- Consistency: $x_B$ and $x_C$ both offer $\{k,d\}$, as Def. 7.2 requires.

### Recognize it when

- "Draw the game tree", "model this as an extensive-form game", "how many terminal nodes / information
  sets?".
- A story with timing words: "first", "then", "after observing", "without observing", "Nature decides".

### Common mistakes

- Joining nodes of **different players**, or nodes with different action sets, in one information set.
- Counting information sets as decision nodes (joined nodes are one set).
- Putting payoffs on intermediate nodes instead of terminal ones.
- Drawing a node with two predecessors (two branches merging): a tree never merges.

## Perfect and imperfect information

### Statement

A game of complete information has **perfect information** when **every information set is a
singleton** and (in Tadelis's Def. 7.3) there are no moves of Nature; otherwise it has **imperfect
information**. Some texts allow Nature in perfect-information games; follow the convention of the
question. **Complete** information (everyone knows the game, including payoffs) is a different property
from **perfect** information (everyone sees all earlier moves).

**Simultaneous moves** are represented by an information set: a later mover who does not observe an
earlier move is drawn with the earlier mover's branches joined. Which player is drawn first does not
matter. Whether players **remember** their own past moves and information (perfect recall) is a
separate property, treated in [[Listas/theory/concepts/C11-extensive-form#Behavioral strategies and perfect recall|Behavioral strategies and perfect recall]].

### Intuition

"Sequential" is about information, not the clock: a player who moves later without seeing the earlier
move is in the same position as one who moves at the same time. Perfect information means every mover
knows exactly where she is in the tree, which is what lets backward induction work node by node.

### Derivation

1. **Test for perfect information.** Go through every player's information sets; if all are singletons
   (and, under Tadelis's convention, no node belongs to Nature), the game has perfect information. One
   non-singleton set (or one Nature node) makes it imperfect.
2. **Two trees, one simultaneous game.** Draw player 1 first with player 2's nodes joined, or player 2
   first with player 1's nodes joined. In both, each player has one information set with the same
   actions, and each pair of actions leads to the same payoff. So both trees produce the same strategy
   sets and the same payoff function: the same normal form (see
   [[Listas/theory/concepts/C11-extensive-form#From tree to normal form]]).

### Generic illustration

- **Design game:** $h_{BC}$ has two nodes, so it has **imperfect** information, although player 2 moves
  strictly after player 1.
- **Variant with full observation:** split $h_{BC}$ into $\{x_B\}$ and $\{x_C\}$: every set is a singleton,
  no Nature: perfect information.
- **Variant with Nature:** let Nature decide whether the court accepts the suit; the game is imperfect
  under Tadelis's convention even if every player observes everything.

### Recognize it when

- "Is it a game of perfect or imperfect information?", "explain briefly".
- "Without observing", "simultaneously", "does not know whether", "Nature draws", a dashed line in the
  figure.

### Common mistakes

- Calling a game with a later mover "perfect information" without checking what the later mover
  observes.
- Confusing **complete** (payoffs known) with **perfect** (moves observed).
- Thinking the order in which a simultaneous game is drawn changes the game.
- Ignoring Nature when applying Tadelis's definition.

## Strategies as complete contingent plans

### Statement

A **pure strategy** (Def. 7.4) is a function $s_i:H_i\to A_i$ with $s_i(h)\in A_i(h)$: one action at
**every** information set of the player, including those that the strategy itself (or the others' play)
prevents from being reached. Hence

$$|S_i|=\prod_{h\in H_i}|A_i(h)|,\qquad\text{and }|S_i|=m^K\text{ if the player has }K\text{ information sets with }m\text{ actions each}.$$

A **mixed strategy** (Def. 7.5) is a probability distribution over $S_i$, i.e. over complete plans;
randomizing information set by information set is the subject of [[Listas/theory/concepts/C11-extensive-form#Behavioral strategies and perfect recall|Behavioral strategies and perfect recall]].

### Intuition

A strategy must be a plan that a deputy could execute without ever calling back: whatever happens, the
plan says what to do. Others' best responses depend on what you **would** do in situations that do not
arise, so the plan must cover them. At each information set the choice is independent of the choices
elsewhere, which is why the counts multiply.

### Derivation

1. **Multiplication principle, by induction on the number of information sets.** With one set $h_1$
   there are $|A(h_1)|$ plans. Suppose plans on $h_1,\dots,h_{K-1}$ number $\prod_{k<K}|A(h_k)|$. Each
   can be extended to $h_K$ in $|A(h_K)|$ ways, and different (plan, action) pairs give different
   functions, so the total is $\prod_{k\le K}|A(h_k)|$. With equal $m$: $m\cdot m\cdots m=m^K$.
2. **Why per information set, not per node.** The player cannot distinguish nodes in one information
   set, so a plan cannot prescribe different actions at them: the choice is one per set. Counting per
   node overcounts.
3. **Reduced plans.** Two strategies that differ only at information sets they themselves make
   unreachable lead to the same outcome against every opponent strategy (they are **outcome
   equivalent**). Merging them gives the reduced normal form; questions about "strategies" still mean the
   full count.

### Generic illustration

Design game.

- **Player 1:** information sets $\{x_0\}$ with $\{A,B,C\}$ and $\{x_{Ak}\}$ with $\{s,n\}$:
  $|S_1|=3\times2=6$: $As,An,Bs,Bn,Cs,Cn$. $Bs$ and $Bn$ differ only at a set that $B$ makes
  unreachable, as do $Cs$ and $Cn$: four reduced plans ($As,An,B,C$).
- **Player 2:** $h_A$ and $h_{BC}$, two actions each: $|S_2|=2\times2=4$. Write $xy$ for "$x$ after $A$,
  $y$ after $B$ or $C$": $kk,kd,dk,dd$.
- **A player with three information sets** of 2, 2 and 3 actions has $2\times2\times3=12$ plans; listing
  them as a tree of choices (first set, then second, then third) is a check that none is missed.

### Recognize it when

- "How many pure strategies does each player have?", "list the strategy sets", "a player has $K$
  information sets with $m$ (or $m_k$) actions".

### Common mistakes

- Listing **actions** instead of plans (player 2 in the design game has 4 strategies, not 2).
- Leaving out actions at information sets the plan itself never reaches.
- Adding the numbers of actions instead of multiplying them.
- Counting per node rather than per information set.

## From tree to normal form

### Statement

Every strategy profile $s=(s_1,\dots,s_n)$ determines a unique path from the root (a probability
distribution over paths when Nature moves), hence a payoff vector (an expected payoff with Nature). The
**normal form** of the tree has strategy sets $S_i$ and these payoffs; it is unique for a given tree,
while several trees can share one normal form. The Nash equilibria of the extensive-form game are, by
definition, the Nash equilibria of its normal form. An information set is **on the equilibrium path**
if it is reached with positive probability under the equilibrium profile, and **off the path**
otherwise (Def. 7.8). Different equilibria can share a path and differ only off it, and an equilibrium
can be sustained by an off-path plan that the player would not carry out if the set were reached.

### Intuition

The normal form imagines every player writing down a complete plan before the game starts and handing
it to a referee, who then plays the tree out. That is enough to define Nash equilibrium, but it
discards the timing: plans at unreached nodes are never tested, which is the gap that backward
induction and subgame perfection close
([[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|C12]]).

### Derivation

1. **Playing a profile out.** Start at the root. At a player's node, take the action her strategy
   prescribes at the information set containing that node; at a Nature node, branch with the given
   probabilities. Because strategies specify an action at every information set and each node has a
   unique successor for each action, the procedure reaches a terminal node (or, with Nature, a
   distribution over terminal nodes).
2. **Expected payoff with Nature** ([[Listas/theory/math/M06-probability#Expected value and linearity|M06]]):
   multiply the probabilities of Nature's branches along each path
   ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06, independence]]) and
   sum probability times payoff over the terminal nodes reached.
3. **Size of the matrix.** The table has $\prod_i|S_i|$ cells, usually many more than terminal nodes;
   the same payoff appears in several cells because strategies that differ only at unreached
   information sets produce the same path.
4. **Finding the equilibria.** Mark each player's best replies in the matrix
   ([[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05]]); cells marked
   for every player are the pure Nash equilibria. Then read each equilibrium's path and compare paths:
   "how many outcomes can be supported" counts **paths**, not equilibria.
5. **Off-path plans.** For each equilibrium, list the information sets off the path and the actions
   planned there. If some player would gain at such a set by acting differently once it is reached,
   the equilibrium rests on a non-credible plan
   ([[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|C12, backward induction]]).

### Generic illustration

**Design game.** Rows: player 1's six plans; columns: player 2's four. Against row $As$ or $An$, only
player 2's first letter matters; against $Bs,Bn,Cs,Cn$, only the second.

| | $kk$ | $kd$ | $dk$ | $dd$ |
|---|---|---|---|---|
| $As$ | $2,-1$ | $2,-1$ | $4,2$ | $4,2$ |
| $An$ | $1,3$ | $1,3$ | $4,2$ | $4,2$ |
| $Bs$ | $0,3$ | $3,1$ | $0,3$ | $3,1$ |
| $Bn$ | $0,3$ | $3,1$ | $0,3$ | $3,1$ |
| $Cs$ | $3,0$ | $1,2$ | $3,0$ | $1,2$ |
| $Cn$ | $3,0$ | $1,2$ | $3,0$ | $1,2$ |

- Player 2's best replies by row: $As$: $dk,dd$ (2 > −1); $An$: $kk,kd$ (3 > 2); $Bs,Bn$: $kk,dk$
  (3 > 1); $Cs,Cn$: $kd,dd$ (2 > 0).
- Player 1's best replies by column: $kk$: $Cs,Cn$ (3); $kd$: $Bs,Bn$ (3); $dk$: $As,An$ (4); $dd$:
  $As,An$ (4).
- Cells marked for both: $(As,dk)$ and $(As,dd)$. Two pure Nash equilibria, **one path**:
  $A\to d$, payoffs $(4,2)$.
- Off the path: player 1's set after $(A,k)$ (plan $s$) and player 2's $h_{BC}$ (plan $k$ in one
  equilibrium, $d$ in the other). Player 1's plan $s$ is what deters copying: against $An$ player 2
  would copy. At that node player 1 compares $s$ (2) with $n$ (1), so the plan is one she would carry
  out.

**A tree with Nature.** Nature draws a good state $G$ (probability $0.6$) or a bad one $B$ (0.4). Player
1, who does not see the state, launches ($L$) or waits ($W$). Player 2 sees the state but not player
1's move and supports ($S$) or opposes ($O$); its strategies are pairs (action in $G$, action in $B$).
Payoffs: $G$: $(L,S)=(4,2)$, $(L,O)=(1,1)$, $(W,S)=(0,1)$, $(W,O)=(0,2)$; $B$: $(L,S)=(-2,0)$,
$(L,O)=(-4,1)$, $(W,S)=(0,1)$, $(W,O)=(0,2)$. Cell $(L,SO)$: player 1 gets
$0.6\cdot4+0.4\cdot(-4)=0.8$; player 2 gets $0.6\cdot2+0.4\cdot1=1.6$.

| | $SS$ | $SO$ | $OS$ | $OO$ |
|---|---|---|---|---|
| $L$ | $1.6,\ 1.2$ | $0.8,\ 1.6$ | $-0.2,\ 0.6$ | $-1.0,\ 1.0$ |
| $W$ | $0,\ 1.0$ | $0,\ 1.4$ | $0,\ 1.6$ | $0,\ 2.0$ |

Player 2's best reply to $L$ is $SO$, to $W$ is $OO$; player 1's best reply to $SO$ is $L$, to $OO$ is
$W$. Pure equilibria: $(L,SO)$ and $(W,OO)$.

### Recognize it when

- "Write the normal form (strategic form) of this game", "represent it in a matrix".
- "Find all (pure-strategy) Nash equilibria of the extensive-form game", "how many outcomes can be
  supported in equilibrium?", "which information sets are off the equilibrium path?".

### Common mistakes

- Using a player's **actions** as rows or columns when she has several information sets.
- Filling a cell with a payoff from a node the profile never reaches.
- Forgetting Nature's probabilities (or using conditional instead of prior probabilities) in the cells.
- Concluding that equilibria with the same path are the same equilibrium, or that the number of
  equilibria equals the number of outcomes.
- Treating every Nash equilibrium of a tree as a backward-induction solution; that requires the
  off-path check in step 5.

## Behavioral strategies and perfect recall

### Statement

A **behavioral strategy** (Tadelis Def. 7.6) assigns to each information set $h\in H_i$ an independent
probability distribution $b_h$ over $A_i(h)$: the player randomizes **when she gets there**, instead of
drawing a complete plan in advance (a **mixed strategy**, Def. 7.5).

A game has **perfect recall** (Def. 7.7) if no player ever forgets what she knew or did: for any two
nodes in the same information set of player $i$, the paths leading to them pass through the same
earlier information sets of $i$ with the same actions taken there. In particular, an information set
cannot contain a node and one of its successors.

**Kuhn's theorem.** In a game of perfect recall, every mixed strategy has an outcome-equivalent
behavioral strategy and vice versa: against any strategies of the others, both generate the same
probability distribution over terminal nodes. Without perfect recall the equivalence can fail.

Conversions (perfect recall): from mixed to behavioral,
$$b_h(a)=\frac{\sum\{\sigma_i(s):s\text{ allows }h\text{ to be reached and }s(h)=a\}}{\sum\{\sigma_i(s):s\text{ allows }h\text{ to be reached}\}};$$
from behavioral to mixed, one choice is $\sigma_i(s)=\prod_{h\in H_i}b_h(s(h))$.

### Intuition

A mixed strategy is "pick an instruction manual at random, then obey it"; a behavioral strategy is "one
manual whose pages say: toss a coin here". If the player remembers everything she did and saw, a coin
tossed on the spot can mimic any correlation the random manual would have built in, because by the time
she reaches a page she already knows which earlier pages were used. A forgetful player cannot condition
on her own past, so only the advance draw can correlate her choices across information sets.

### Derivation

1. **Mixed to behavioral, simple case.** If $h$ is reached whatever $i$'s own plan (for example, $i$
   moves once on every path), every plan "allows" $h$, the denominator is 1, and $b_h(a)$ is the total
   weight of the plans that choose $a$ at $h$.
2. **Mixed to behavioral, general case**
   ([[Listas/theory/math/M06-probability#Conditional probability|M06, conditional probability]]). If
   some of $i$'s plans skip $h$ (her earlier move leads elsewhere), condition on the plans that allow
   $h$: $b_h(a)=\Pr(s(h)=a\mid s\text{ allows }h)$, the ratio above. Perfect recall is what makes this
   well defined: all nodes of $h$ are preceded by the same own actions, so "allows $h$" is one event.
3. **Behavioral to mixed.** Set $\sigma_i(s)=\prod_hb_h(s(h))$: draw the action at each set
   independently ([[Listas/theory/math/M06-probability#Independence and joint probabilities|M06, independence]]).
   It sums to 1 because expanding the product of sums $\prod_h\bigl(\sum_ab_h(a)\bigr)$ gives one term
   per plan, and each factor $\sum_ab_h(a)$ equals 1. Along any path, the probability that the drawn
   plan takes the actions on that path is the product of the $b_h$'s at the sets on the path, which is
   exactly what the behavioral strategy generates.
4. **Non-uniqueness.** Many mixed strategies induce the same $b_h$'s: the map from mixed to behavioral
   is many-to-one, so going back is a choice, not a formula.
5. **Dimension count.** A mixed strategy has $|S_i|-1=\prod_h|A_i(h)|-1$ free probabilities; a
   behavioral one has $\sum_h(|A_i(h)|-1)$. The product grows much faster than the sum.
6. **Where Kuhn fails.** Take a single player who chooses $L$ or $R$, then moves again at an information
   set that joins both successors (she forgot her first move) and again chooses $L$ or $R$. The mixed
   strategy $\tfrac12LL+\tfrac12RR$ produces the paths $LL$ and $RR$ with probability $\tfrac12$ each.
   A behavioral strategy with $b_1=\Pr(L\text{ first})$ and $b_2=\Pr(L\text{ second})$ gives
   $\Pr(LR)=b_1(1-b_2)$; for this to be 0, $b_1=0$ or $b_2=1$. If $b_1=0$, $\Pr(LL)=b_1b_2=0\ne\tfrac12$;
   if $b_2=1$, $\Pr(RR)=(1-b_1)(1-b_2)=0\ne\tfrac12$. No behavioral strategy reproduces the mixture.
7. **Testing perfect recall.** For each information set of player $i$, write for every node the list of
   $i$'s own earlier information sets and actions on the path to it. Perfect recall requires these lists
   to coincide across the nodes of the set.

### Generic illustration

Design game (perfect recall holds: player 2 moves once on every path, and player 1's second set follows
only $A$).

- **Behavioral to mixed for player 2:** $b_{h_A}(k)=0.4$, $b_{h_{BC}}(k)=0.7$. Products:
  $\sigma(kk)=0.4\cdot0.7=0.28$, $\sigma(kd)=0.4\cdot0.3=0.12$, $\sigma(dk)=0.6\cdot0.7=0.42$,
  $\sigma(dd)=0.6\cdot0.3=0.18$; sum $1$ ✓.
- **Back to behavioral** (step 1): $b_{h_A}(k)=\sigma(kk)+\sigma(kd)=0.40$ ✓,
  $b_{h_{BC}}(k)=\sigma(kk)+\sigma(dk)=0.70$ ✓. The mixed strategy $(0.4,0,0.3,0.3)$ over
  $(kk,kd,dk,dd)$ gives the same two numbers ($0.4+0$ and $0.4+0.3$): not unique.
- **Conditioning for player 1** (step 2): let player 1 mix $\sigma(As)=0.2$, $\sigma(An)=0.3$,
  $\sigma(Bs)=0.1$, $\sigma(Bn)=0.1$, $\sigma(Cs)=0.3$, $\sigma(Cn)=0$. Her second set is reached only
  under $As$ or $An$, total weight $0.5$. So $b_{x_{Ak}}(s)=\frac{0.2}{0.5}=0.4$, not $0.2+0.1+0.3=0.6$
  (the plans $Bs$, $Cs$ never get there). At the root: $b(A)=0.5$, $b(B)=0.2$, $b(C)=0.3$.
- **Free parameters:** player 2, mixed $4-1=3$ against behavioral $1+1=2$; player 1, mixed $6-1=5$
  against behavioral $2+1=3$.
- **Imperfect recall variant:** if player 1 also moved after $(B,k)$ and that node shared an information
  set with the node after $(A,k)$, the two nodes would follow different own actions ($A$ versus $B$):
  perfect recall fails, and step 6 shows what can break.

### Recognize it when

- "Mixed versus behavioral strategies", "show that for any behavioral strategy there is a mixed strategy
  with the same distribution over terminal nodes" (and the converse).
- "Perfect recall", "the player forgets", "absent-minded", "merge two information sets", "can you find an
  example where the equivalence fails?".

### Common mistakes

- Computing $b_h$ from all plans, including those that never reach $h$ (step 2's denominator).
- Treating the behavioral-to-mixed map as unique.
- Thinking a behavioral strategy must use the same probabilities at different information sets.
- Calling a game without perfect recall just "imperfect information": the two properties are different
  (a simultaneous-move game has imperfect information and perfect recall).

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Game trees and information sets

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.4 The 4:45 call that cannot be verified|C3.4 The 4:45 call that cannot be verified]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|3. Muñoz-Garcia Ex. 2]] · [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#2. Tadelis 7.1|2. Tadelis 7.1]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#4. Muñoz-Garcia Ex. 1|4. Muñoz-Garcia Ex. 1]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#3. Tadelis 15.3|3. Tadelis 15.3]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 1|Question 1]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 5|Question 5]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Perfect and imperfect information

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.4 The 4:45 call that cannot be verified|C3.4 The 4:45 call that cannot be verified]] · [[Listas/theory/maps/conceptual-lectures-01-09#C4.2 What if preparation were secret?|C4.2 What if preparation were secret?]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#7. Tadelis 8.4|7. Tadelis 8.4]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 4|Question 4]]

### Strategies as complete contingent plans

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C3.1 Plans, actions and sequential rationality|C3.1 Plans, actions and sequential rationality]]
- **Mock exam G1 (L1-3):** [[Listas/theory/maps/mock-exam-G1-lectures-1-3#Question 11|Question 11]]
- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|3. Muñoz-Garcia Ex. 2]] · [[Listas/theory/maps/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|4. Muñoz-Garcia Ex. 5]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#2. Tadelis 7.1|2. Tadelis 7.1]] · [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#7. Muñoz-Garcia Ex. 9|7. Muñoz-Garcia Ex. 9]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]] · [[Listas/theory/maps/pratica-lecture-03#13. Tadelis 8.11|13. Tadelis 8.11]] · [[Listas/theory/maps/pratica-lecture-03#18. MWG 9.B.5|18. MWG 9.B.5]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#2. Gibbons 2.12|2. Gibbons 2.12]] · [[Listas/theory/maps/pratica-lecture-04#6. Tadelis 8.6|6. Tadelis 8.6]] · [[Listas/theory/maps/pratica-lecture-04#10. Tadelis 8.7|10. Tadelis 8.7]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#1. Cabral 7.13|1. Cabral 7.13]] · [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]] · [[Listas/theory/maps/pratica-lecture-05#8. Tadelis 9.3|8. Tadelis 9.3]] · [[Listas/theory/maps/pratica-lecture-05#12. Tadelis 9.2|12. Tadelis 9.2]] · [[Listas/theory/maps/pratica-lecture-05#16. Gibbons 2.11|16. Gibbons 2.11]] · [[Listas/theory/maps/pratica-lecture-05#17. Tadelis 9.1|17. Tadelis 9.1]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#3. Tadelis 11.1|3. Tadelis 11.1]] · [[Listas/theory/maps/pratica-lecture-06#10. Tadelis 11.2|10. Tadelis 11.2]] · [[Listas/theory/maps/pratica-lecture-06#11. Gibbons 2.19|11. Gibbons 2.19]] · [[Listas/theory/maps/pratica-lecture-06#19. Gibbons 2.20|19. Gibbons 2.20]]
- **Practice L7:** [[Listas/theory/maps/pratica-lecture-07#14. Tadelis 12.6|14. Tadelis 12.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#20. Tadelis 15.6|20. Tadelis 15.6]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 1|Question 1]] · [[Listas/theory/maps/ps-2#Question 2|Question 2]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 1|Question 1]]

### From tree to normal form

- **Practice L1:** [[Listas/theory/maps/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|3. Muñoz-Garcia Ex. 2]]
- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#3. Muñoz-Garcia Ex. 3|3. Muñoz-Garcia Ex. 3]] · [[Listas/theory/maps/pratica-lecture-03#4. Tadelis 7.2|4. Tadelis 7.2]] · [[Listas/theory/maps/pratica-lecture-03#5. Muñoz-Garcia Ex. 4|5. Muñoz-Garcia Ex. 4]] · [[Listas/theory/maps/pratica-lecture-03#6. Tadelis 7.6|6. Tadelis 7.6]] · [[Listas/theory/maps/pratica-lecture-03#8. Tadelis 7.4|8. Tadelis 7.4]] · [[Listas/theory/maps/pratica-lecture-03#9. Tadelis 7.9|9. Tadelis 7.9]] · [[Listas/theory/maps/pratica-lecture-03#11. Tadelis 8.5|11. Tadelis 8.5]] · [[Listas/theory/maps/pratica-lecture-03#12. Tadelis 8.10|12. Tadelis 8.10]]
- **Practice L4:** [[Listas/theory/maps/pratica-lecture-04#1. Tadelis 8.8|1. Tadelis 8.8]] · [[Listas/theory/maps/pratica-lecture-04#11. Tadelis 8.12|11. Tadelis 8.12]]
- **Practice L5:** [[Listas/theory/maps/pratica-lecture-05#4. Gibbons 2.22|4. Gibbons 2.22]]
- **Practice L6:** [[Listas/theory/maps/pratica-lecture-06#18. Tadelis 10.6|18. Tadelis 10.6]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#1. Tadelis 15.1|1. Tadelis 15.1]] · [[Listas/theory/maps/pratica-lecture-08#2. Gibbons 4.1|2. Gibbons 4.1]]
- **PS 2:** [[Listas/theory/maps/ps-2#Question 2|Question 2]] · [[Listas/theory/maps/ps-2#Question 3|Question 3]] · [[Listas/theory/maps/ps-2#Question 8|Question 8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]] · [[Listas/theory/maps/ps-4#Question 5|Question 5]]

### Behavioral strategies and perfect recall

- **Practice L3:** [[Listas/theory/maps/pratica-lecture-03#2. Tadelis 7.1|2. Tadelis 7.1]] · [[Listas/theory/maps/pratica-lecture-03#10. Tadelis 7.10|10. Tadelis 7.10]]
<!-- used-in:end -->
