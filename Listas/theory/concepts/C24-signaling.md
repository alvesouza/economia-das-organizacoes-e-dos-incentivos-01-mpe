---
tags: [theory, concept]
date: 2026-12-05
---

# Signaling games

A signaling game is the simplest dynamic game of incomplete information: an informed **sender**
learns her type and chooses a message; an uninformed **receiver** sees the message, updates her
belief about the type, and chooses an action that matters to both. The tool answers questions of
the form "can the good type prove she is good?", "when does an action reveal private information,
and at what cost?", "which equilibria survive reasonable beliefs?". Every candidate equilibrium is
checked with the same five-step recipe, built on [[Listas/theory/concepts/C23-pbe#Beliefs at information sets|PBE]]:
fix the sender's strategy, update beliefs by Bayes' rule on used messages, find the receiver's best
replies, choose off-path beliefs, and check each type's incentive constraints as inequalities.

**Prerequisites:** [[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]] ·
[[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequalities]] ·
[[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|thresholds]] ·
[[Listas/theory/math/M03-linear-systems#One linear equation|one linear equation]] ·
[[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|the indifference principle]] ·
[[Listas/theory/concepts/C22-adverse-selection#Hidden information|hidden information]] ·
[[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|C23 · Bayes on the path]] ·
[[Listas/theory/concepts/C23-pbe#Off-path beliefs|C23 · off-path beliefs]].

**Lecture notes:** [[Notas/L08/L08-04-signaling-games|L08 · signaling games]] ·
[[Notas/L08/L08-05-mba-game|L08 · MBA game]] · [[Notas/L08/L08-06-spence-job-market|L08 · Spence]] ·
[[Notas/L08/L08-07-limit-pricing|L08 · limit pricing]] ·
[[Notas/L08/L08-08-intuitive-criterion|L08 · intuitive criterion]] ·
[[Notas/L09/L09-10-screening-vs-signaling|L09 · screening vs signaling]].

**Books:** Tadelis (2013) Ch. 16 "Signaling Games", pp. 318–338 (§16.1 p. 319, §16.2 p. 323,
§16.3 p. 332) · Gibbons (1992) §4.2 "Signaling Games", p. 183 (4.2.A p. 183, 4.2.B Job-Market
Signaling p. 190) and §4.4 "Refinements of Perfect Bayesian Equilibrium", p. 233 · MWG §13.C
"Signaling", pp. 450–459, and Appendix A "Reasonable-Beliefs Refinements in Signaling Games", p. 467
· Milgrom & Roberts (1992) "Signalling, Screening and Self-Selection", p. 154.

**Notation.** Types $t\in T$ with prior $p(t)>0$; messages $m\in M$; receiver actions $a\in A$; payoffs
$U_S(t,m,a)$ and $U_R(t,m,a)$. Sender strategy $m(t)$ (or mixing probabilities $\sigma(m\mid t)$); receiver
strategy $a(m)$ (or $\beta(a\mid m)$); belief $\mu(t\mid m)$. With two types we write $\mu(m)=\mu(t_1\mid m)$.
$u^*(t)$ is type $t$'s payoff in the equilibrium under study.

**The generic warranty game** (constructed for this note). A seller is Good ($G$, prior $\rho=0.4$) or
Bad ($B$, prior $0.6$). She either posts a warranty ($W$) or not ($N$). Posting costs $k_G=1$ for the good
type and $k_B$ for the bad one (a bad product triggers more claims), paid whether or not the good
sells. The buyer sees the message and chooses Buy or Not. The seller earns $3$ from a sale. The
buyer gets $+1$ from buying a good product, $-1$ from buying a bad one, $0$ from not buying. Two
parameter cases: **case I**, $k_B=4$; **case II**, $k_B=2$. Seller payoffs:

| Type | $W$, Buy | $W$, Not | $N$, Buy | $N$, Not |
|---|---|---|---|---|
| $G$ | $3-1=2$ | $-1$ | $3$ | $0$ |
| $B$ | $3-k_B$ | $-k_B$ | $3$ | $0$ |

## Senders receivers and messages

### Statement

A signaling game (Gibbons §4.2.A, pp. 183–188; Tadelis pp. 318–319):

1. Nature draws $t\in T$ with prior $p(t)$; the sender observes $t$, the receiver does not.
2. The sender chooses $m\in M$.
3. The receiver observes $m$ (not $t$) and chooses $a\in A$.
4. Payoffs $U_S(t,m,a)$, $U_R(t,m,a)$.

A pure strategy is a **function**: $m(\cdot):T\to M$ for the sender, $a(\cdot):M\to A$ for the receiver; so
the sender has $|M|^{|T|}$ pure strategies and the receiver $|A|^{|M|}$. A pure-strategy PBE is
$(m^*(\cdot),a^*(\cdot),\mu)$ such that

- **(1)** after every $m$ the receiver has a belief $\mu(\cdot\mid m)$ over $T$;
- **(2R)** $a^*(m)\in\arg\max_a\sum_t\mu(t\mid m)U_R(t,m,a)$ for every $m$;
- **(2S)** $m^*(t)\in\arg\max_mU_S(t,m,a^*(m))$ for every $t$;
- **(3)** for every message sent by some type, $\mu(t\mid m)$ follows Bayes' rule.

An equilibrium is **pooling** if all types send the same message, **separating** if different types
send different messages, and **semi-separating** (hybrid) if some type mixes so that a message is sent
by more than one type but not with the same probabilities.

### Intuition

A message is informative only if types **want** to send different ones. If a message were free, the
bad type would send whatever the good type sends, and it would say nothing. So a working signal
must cost the types differently (Tadelis's component 2, p. 318): the good type finds it worth paying
for, the bad type does not. Everything below is that one idea written as inequalities.

### Derivation

**Step 1 (the receiver's best reply as a function of the belief, two types).** After $m$, with
$\mu=\mu(t_1\mid m)$, action $a$ beats action $b$ iff

$$\mu\,[U_R(t_1,m,a)-U_R(t_1,m,b)]+(1-\mu)\,[U_R(t_2,m,a)-U_R(t_2,m,b)]\ \ge\ 0,$$

a linear inequality in $\mu$ solved by a cutoff $\bar\mu$ (derivation in
[[Listas/theory/concepts/C23-pbe#Beliefs at information sets|C23 · beliefs at information sets]]).
The receiver's whole strategy is then summarized by "which side of $\bar\mu$ is the belief on".

**Step 2 (the recipe for a candidate).** For every candidate sender strategy:

1. **Fix the sender's strategy** (pooling on some $m$, a separating assignment, or a mixing pattern).
2. **Beliefs on used messages** by Bayes' rule
   ([[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|C23 · Bayes on the path]]).
3. **Receiver's best reply** to each on-path belief (Step 1).
4. **Unused messages:** choose a reply that deters deviations, and find the beliefs that make it a
   best reply ([[Listas/theory/concepts/C23-pbe#Off-path beliefs|C23 · off-path beliefs]]).
5. **Sender incentive constraints:** for each type $t$ and each message $m'\ne m^*(t)$,
   $$U_S(t,m^*(t),a^*(m^*(t)))\ \ge\ U_S(t,m',a^*(m')).$$
   Each is an inequality; the candidate is a PBE iff all hold.

With two types and two messages there are four candidate sender strategies (two pooling, two
separating); check all four.

**Step 3 (why differential cost is needed).** Let a message $m_s$ cost $k_t$ to type $t$ and win a prize
worth $P$ (the receiver's favorable reply) only if it convinces. For the good type to send it and the
bad type to refrain, Step 2's constraints are

$$P-k_G\ \ge\ 0\quad\text{and}\quad 0\ \ge\ P-k_B .$$

Rearranged ([[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · rules]]): $k_G\le P\le k_B$.
Both can hold only if $k_G\le k_B$: the signal must be **cheaper for the type that wants to be
recognized**. With equal costs, the interval collapses to one point.

### Generic illustration

**The warranty game, Step 1.** After any message, with $\mu=\Pr(G\mid m)$:

$$E[\text{Buy}]=\mu(1)+(1-\mu)(-1)=2\mu-1,\qquad E[\text{Not}]=0 .$$

Buy is a best reply iff $2\mu-1\ge0\iff\mu\ge\tfrac12$; Not is a best reply iff $\mu\le\tfrac12$ (both at
$\mu=\tfrac12$). Cutoff $\bar\mu=\tfrac12$.

**Strategy count.** Two types, two messages: the sender has $2^2=4$ pure strategies
($WW$, $WN$, $NW$, $NN$, listing $G$'s message first); the buyer has $2^2=4$ (one reply per message).

**Step 3 here.** The prize from a convincing $W$ is $P=3$. Separation needs $k_G\le3\le k_B$: true in case I
($1\le3\le4$), false in case II ($k_B=2<3$). The next three sections confirm this through the recipe.

### Recognize it when

- An informed party moves first and the uninformed one reacts after observing the move: education
  before a wage, advertising before a purchase, an output or price before an entry decision
  ([[Listas/theory/concepts/C13-commitment-stackelberg#Entry deterrence and credible commitment|C13 · entry deterrence]]),
  a warranty, a dividend.
- The question names "separating", "pooling", "semi-separating" or "hybrid" equilibria.
- The action costs the types differently, or is worth differently to them.

### Common mistakes

- Treating the sender's strategy as one message rather than a function from types to messages.
- Letting the receiver condition on the type. She conditions only on the message.
- Checking only the four candidates' on-path behavior and forgetting that the receiver's strategy
  must also specify a reply to unused messages.
- Mixing up signaling with screening, where the **uninformed** side moves first
  ([[Listas/theory/concepts/C25-screening#Screening versus signaling|C25 · screening versus signaling]]).

## Matrix form of a signaling game

### Statement

A question that says "write the game in matrix form" or "find all pure BNE from the matrix" asks for the
**Bayesian normal form** of the signaling game: an ordinary matrix whose rows and columns are whole
plans.

- **Rows: the sender's plans.** One message **per type**, written in a fixed type order: with types
  $(t_1,t_2)$ the label $m_1m_2$ means "$t_1$ sends $m_1$, $t_2$ sends $m_2$". The number of rows is the
  product of the types' message counts ($|M|^{|T|}$ when every type has the same options).
- **Columns: the receiver's plans.** One action **per message she can observe** (one per information
  set), in a fixed message order: with messages $(m,m')$ the label $a\,a'$ means "$a$ after $m$, $a'$ after
  $m'$". A message that ends the game (an exit) gives her no move and no letter. The number of
  columns is $|A|^{\#\text{information sets}}$.
- **Cells: ex ante expected payoffs.** For a row $m(\cdot)$ and a column $a(\cdot)$,
  $$\bar U_j\big(m(\cdot),a(\cdot)\big)=\sum_{t}p(t)\,U_j\big(t,\ m(t),\ a(m(t))\big),\qquad j\in\{S,R\}.$$
- **Reading the matrix.** Underline the sender's best payoff in each column and the receiver's best
  payoff in each row; cells with both underlined are the pure BNE (equivalence of BNE and Nash
  equilibrium of the Bayesian normal form,
  [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|C20 · Bayesian Nash equilibrium]]).
  Every PBE is among them; which ones are PBE is decided afterwards, with beliefs.

### Intuition

Each player moves **once**. The two letters are not two moves: they are a complete contingent plan
([[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · contingent plans]]),
one entry for each situation the player might be in when she moves. What counts as a "situation"
depends on what the player knows:

- the **sender** knows her type, so her situations are her types: "if I am $t_1$ I send this, if I am
  $t_2$ I send that". She must plan for the type she is not, because the receiver's forecast of her
  behaviour depends on what every type would do;
- the **receiver** sees the message but not the type, so her situations are the messages (her
  information sets): "if I see $m$ I do this, if I see $m'$ I do that". She cannot have a reply per
  type: both types' nodes after $m$ are in the same information set.

A cell then tells one story per type: that type sends the message its letter says, the receiver
answers with the letter for **that** message, and the outcome is weighted by the type's prior.

### Derivation

The guide, step by step.

1. **List the primitives.** Types with their prior; each type's available messages; the receiver's
   actions; who observes what. Draw the tree if it helps: Nature, the sender's move, the receiver's
   information sets (one per observable message).
2. **Fix the label conventions and write them down.** Rows: (message of $t_1$, message of $t_2$).
   Columns: (action after $m$, action after $m'$). Every later step reads letters by position, so a
   convention stated once prevents most errors.
3. **Enumerate the rows.** Every combination of one message per type; count them by the multiplication
   principle ([[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10]]).
   If one type has an extra option, the count is the product of the separate counts.
4. **Enumerate the columns.** Every combination of one action per information set of the receiver.
   Messages that end the game do not create an information set.
5. **Build the terminal-payoff table.** One line per (type, message, action): the pair
   $(U_S,U_R)$ at that terminal node. All cells are assembled from this table.
6. **Fill one cell.** For the row $m(\cdot)$ and column $a(\cdot)$, for each type $t$:
   (i) read $t$'s message $m(t)$ from the row; (ii) read the receiver's reply **to that message** from
   the column, $a(m(t))$; (iii) look up $(U_S,U_R)$ for $(t,m(t),a(m(t)))$; (iv) multiply by $p(t)$.
   Add over types, separately for each player
   ([[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value]]).
7. **Fill the rest, with two shortcuts.** (a) Each type's contribution depends only on its own letter
   and on the column letter for that message, so compute each $p(t)\,U(t,m,a)$ once and reuse it.
   (b) If no type sends some message under a row, the column's letter for that message is never read:
   in that row, columns that differ only in that letter have **identical** cells.
8. **Underline best replies.** Sender: in each column, the highest first payoff. Receiver: in each row,
   the highest second payoff. Ties: underline all.
9. **Read off the pure BNE**: cells with both payoffs underlined. Write each as (row, column), the full
   plans, never only the outcome.
10. **Then test for PBE outside the matrix.** Shortcut 7(b) is the warning: the matrix cannot tell
    whether a reply to an unused message is a best reply to some belief. For each BNE, check the
    receiver's reply at every information set against beliefs (Bayes' rule on used messages, any
    supporting belief on unused ones), with the recipe of the previous section.

### Generic illustration

**The warranty game, case I** ($\rho=0.4$, $k_G=1$, $k_B=4$). To avoid a clash with the message $N$,
write the buyer's actions as $Y$ (buy) and $O$ (not buy).

**Step 2, conventions.** Rows: (message of $G$, message of $B$): $WW$, $WN$, $NW$, $NN$. Columns: (reply
after $W$, reply after $N$): $YY$, $YO$, $OY$, $OO$. Four rows ($2^2$), four columns ($2^2$).

**Step 5, terminal payoffs** (seller, buyer):

| Type | $W$, $Y$ | $W$, $O$ | $N$, $Y$ | $N$, $O$ |
|---|---|---|---|---|
| $G$ (0.4) | $(2,\ 1)$ | $(-1,\ 0)$ | $(3,\ 1)$ | $(0,\ 0)$ |
| $B$ (0.6) | $(-1,\ -1)$ | $(-4,\ 0)$ | $(3,\ -1)$ | $(0,\ 0)$ |

**Step 6, two cells in full.**

- $(WN,\ YO)$. $G$ sends $W$; the reply to $W$ is the first letter, $Y$: $(2,1)$. $B$ sends $N$; the
  reply to $N$ is the second letter, $O$: $(0,0)$. Seller $0.4(2)+0.6(0)=0.8$; buyer
  $0.4(1)+0.6(0)=0.4$. Cell $(0.8,\ 0.4)$.
- $(WW,\ YY)$. Both types send $W$, both are answered $Y$: $G$ gives $(2,1)$, $B$ gives $(-1,-1)$.
  Seller $0.4(2)+0.6(-1)=0.2$; buyer $0.4(1)+0.6(-1)=-0.2$. Cell $(0.2,\ -0.2)$.

**Steps 7–8, the whole matrix**, best replies underlined:

| | $YY$ | $YO$ | $OY$ | $OO$ |
|---|---|---|---|---|
| $WW$ | $0.2,\ -0.2$ | $0.2,\ -0.2$ | $-2.8,\ \underline{0}$ | $-2.8,\ \underline{0}$ |
| $WN$ | $2.6,\ -0.2$ | $\underline{0.8},\ \underline{0.4}$ | $1.4,\ -0.6$ | $-0.4,\ 0$ |
| $NW$ | $0.6,\ -0.2$ | $-0.6,\ -0.6$ | $-1.2,\ \underline{0.4}$ | $-2.4,\ 0$ |
| $NN$ | $\underline{3},\ -0.2$ | $0,\ \underline{0}$ | $\underline{3},\ -0.2$ | $\underline{0},\ \underline{0}$ |

Shortcut 7(b) is visible: in row $WW$ no one sends $N$, so $YY=YO$ and $OY=OO$; in row $NN$ no one sends
$W$, so $YY=OY$ and $YO=OO$.

**Step 9.** Pure BNE: $(WN,\ YO)$, separating, and $(NN,\ OO)$, pooling on no warranty.

**Step 10, why the off-path letter still matters.** $(NN,\ YO)$ and $(NN,\ OO)$ have the same cell
$(0,0)$, yet only the second is a BNE. Under $YO$ the buyer would buy after a warranty, so $G$ gains by
switching to $W$ ($2>0$): in column $YO$ the row $WN$ (0.8) beats $NN$ (0). The reply to an unused
message changes the sender's incentive to deviate even though it never shows in the equilibrium cell.
Whether $O$ after $W$ is a best reply to some belief is the PBE question
([[Listas/theory/concepts/C23-pbe#Off-path beliefs|C23 · off-path beliefs]]): here $O$ needs
$\mu(W)\le\frac12$, which is allowed off the path.

**A type with an extra option.** If $B$ could also leave the market ($X$, which ends the game), $B$ would
have three messages and the rows would be $2\times3=6$ ($WW$, $WN$, $WX$, $NW$, $NN$, $NX$). The columns
would not change: $X$ gives the buyer no move, so she still has one letter per information set ($W$,
$N$). In a cell, the type that exits contributes its exit payoff whatever the column says.

### Recognize it when

- "Write the game in matrix (normal, strategic) form", "Bayesian normal form", "find all pure-strategy
  BNE" for a game where an informed player moves first and an uninformed player answers.
- Row labels are pairs or triples of messages ($SX$, $BB$, $EG$) and column labels pairs of replies
  ($AF$, $FA$, $JN$).
- The next part asks which of the BNE are PBE: the matrix comes first, beliefs second.

### Common mistakes

- Reading $AF$ as "first $A$, then $F$": it is "$A$ if I see the first message, $F$ if I see the
  second". Each player moves once.
- Giving the receiver one reply per **type**: she cannot see the type, only the message.
- Using the wrong column letter: a type that sends the second message reads the **second** letter of
  the column. Write the conventions down (Step 2) and read by position.
- Creating a receiver letter for a message that ends the game, or forgetting a type's extra option
  in the row count.
- Weighting only the sender's payoffs by the prior: the receiver's cell entry is the same weighted
  average over types.
- Declaring a matrix BNE a PBE without checking the replies to unused messages against beliefs
  (Step 10).

## Separating equilibria

### Statement

In a separating equilibrium $m^*(t)\ne m^*(t')$ for $t\ne t'$. Bayes' rule makes every on-path belief
degenerate: $\mu(t\mid m^*(t))=1$. The receiver therefore replies to each message as if she knew the
type, $a^*(m^*(t))=\arg\max_aU_R(t,m^*(t),a)$, and the equilibrium is a PBE iff each type's **incentive
constraint against mimicking** holds:

$$U_S\bigl(t,m^*(t),a^*(m^*(t))\bigr)\ \ge\ U_S\bigl(t,m^*(t'),a^*(m^*(t'))\bigr)\qquad\text{for all }t\ne t',$$

plus, when there are more messages than types, the constraints against off-path messages under the
chosen off-path beliefs.

### Intuition

Separation is full revelation: after the message the receiver knows everything. The only question
is whether each type is content with being recognized as itself. The binding worry is the type that
would gain from being mistaken for another (usually the low type copying the high one); its
constraint pins how costly the high type's message must be.

### Derivation

**Two types, two messages, sender strategy $t_1\to m_1$, $t_2\to m_2$.**

*Step 1 (beliefs).* With prior $p=p(t_1)$, Bayes' rule
([[Listas/theory/math/M06-probability#Bayes' rule|M06 · Bayes' rule]]):

$$\mu(m_1)=\frac{p\cdot1}{p\cdot1+(1-p)\cdot0}=1,\qquad \mu(m_2)=\frac{p\cdot0}{p\cdot0+(1-p)\cdot1}=0 .$$

*Step 2 (receiver).* $a^*(m_1)$ is the best action against $t_1$ for sure; $a^*(m_2)$ the best against $t_2$.

*Step 3 (no off-path messages).* Both messages are used; nothing is left to choose.

*Step 4 (sender ICs).*

$$\text{IC}_1:\ U_S(t_1,m_1,a^*(m_1))\ge U_S(t_1,m_2,a^*(m_2)),\qquad
\text{IC}_2:\ U_S(t_2,m_2,a^*(m_2))\ge U_S(t_2,m_1,a^*(m_1)).$$

Plug in the numbers; if both hold, $(m^*,a^*,\mu)$ is a separating PBE. If one fails, the candidate is
dead whatever the beliefs, because there is no off-path belief to adjust.

**With a continuum of messages** (education, quantities), the on-path messages are two points and
every other message is off path. The ICs then become: no type prefers the other type's message,
and no type prefers any off-path message given the off-path beliefs. The usual supporting belief is
a threshold, "the high type iff the message is at least $m_H$", which makes every off-path message
weakly worse than one of the two on-path ones ([[Listas/theory/concepts/C24-signaling#Education signaling|education signaling]]).

### Generic illustration

**Warranty game, candidate $G\to W$, $B\to N$.**

1. Beliefs: $\mu(W)=1$, $\mu(N)=0$.
2. Replies: after $W$, $2(1)-1=1>0$: Buy. After $N$, $2(0)-1=-1<0$: Not.
3. ICs:
   - $G$: $W$ gives $2$; switching to $N$ gives Not, $0$. $2\ge0$ holds.
   - $B$: $N$ gives $0$; switching to $W$ gives Buy, $3-k_B$. Needs $0\ge3-k_B\iff k_B\ge3$.

Case I ($k_B=4$): $0\ge-1$ holds, so
$$\bigl(G\to W,\ B\to N;\ \text{Buy after }W,\ \text{Not after }N;\ \mu(W)=1,\ \mu(N)=0\bigr)$$
is a separating PBE. Case II ($k_B=2$): $0\ge1$ fails; the bad type would post the warranty to be
bought. No separating PBE of this form.

**Candidate $G\to N$, $B\to W$.** Beliefs $\mu(N)=1$, $\mu(W)=0$; replies Buy after $N$, Not after $W$. $B$ gets
$-k_B$ from $W$ and would get $3$ from $N$: IC$_B$ fails in both cases. Not a PBE.

### Recognize it when

- "Find a separating PBE in which type $t_1$ chooses…", "can the types be distinguished in
  equilibrium?".
- The candidate assigns different messages to different types.
- A question asks for "the range of costs" or "the range of education levels" that supports
  revelation: that range comes from the two ICs.

### Common mistakes

- Checking only the low type's constraint. The high type's constraint (that it prefers its costly
  message to being taken for the low type) caps how costly the signal may be.
- Leaving out the off-path messages when the message space is continuous.
- Using the prior in the receiver's reply after a separating message.
- Concluding "no separating equilibrium" after testing only one of the two separating assignments.

## Pooling equilibria

### Statement

In a pooling equilibrium every type sends the same $m^*$. Bayes' rule leaves the prior unchanged:
$\mu(t\mid m^*)=p(t)$. Every other message is off the path; its belief is free. The candidate is a PBE iff
there exist off-path beliefs whose best replies make no type want to deviate:

$$U_S(t,m^*,a^*(m^*))\ \ge\ U_S(t,m',a^*(m'))\qquad\text{for every }t\text{ and every }m'\ne m^*,$$

with $a^*(m')$ a best reply to the chosen $\mu(\cdot\mid m')$.

### Intuition

Pooling means the message carries no information: the receiver acts on the prior. What keeps the
types together is the threat of an unfavorable reading of any deviation. PBE lets the receiver
believe that a deviator is the worst type, so pooling is often easy to sustain, sometimes too easy
([[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]]).

### Derivation

*Step 1 (beliefs on the path).* With all types sending $m^*$ ($\sigma(m^*\mid t)=1$ for all $t$):

$$\mu(t\mid m^*)=\frac{p(t)\cdot1}{\sum_{t'}p(t')\cdot1}=\frac{p(t)}{1}=p(t),$$

since priors sum to one.

*Step 2 (receiver on the path).* $a^*(m^*)$ is the best reply to the prior.

*Step 3 (off-path replies).* For each unused $m'$, choose the reply worst for the would-be deviators
(the "harshest" reply), then find the set of beliefs that make it optimal (cutoff from
[[Listas/theory/concepts/C23-pbe#Beliefs at information sets|C23]]). If the harshest supportable reply
does not deter, nothing will, and the candidate fails.

*Step 4 (ICs).* For each type compare its pooling payoff with the deviation payoff.

*Step 5 (report).* State the pooling message, the reply on the path, the reply off the path, and the
**range** of off-path beliefs that supports it.

### Generic illustration

**Warranty game, pooling on $N$ (both cases).**

1. $\mu(N)=\rho=0.4$.
2. Reply after $N$: $2(0.4)-1=-0.2<0$: Not. Payoffs: $u^*(G)=0$, $u^*(B)=0$.
3. Off path, $W$. If the buyer bought after $W$, $G$ would get $2>0$ and deviate. So the reply must be
   Not, which is a best reply iff $\mu(W)\le\tfrac12$.
4. With Not after $W$: $G$ gets $-1<0$, $B$ gets $-k_B<0$. Both ICs hold.

$$\bigl(\text{both }N;\ \text{Not after }N,\ \text{Not after }W;\ \mu(N)=0.4,\ \mu(W)\in[0,\tfrac12]\bigr)$$

is a pooling PBE in both cases: the market shuts down, and the warranty is deterred by the belief
that a warranty comes from a bad seller at least half the time.

**Pooling on $W$.** $\mu(W)=0.4$, reply Not; $G$ gets $-1$. Off path, $N$: whatever the reply, $G$ gets $0$ or
$3$, both above $-1$. IC$_G$ fails for every off-path belief. Not a PBE.

**What the prior changes.** If instead $\rho=0.6$, then $\mu(N)=0.6\ge\tfrac12$ and the buyer buys after $N$;
both types get $3$ from pooling on $N$, and $W$ gives at most $3-k_t<3$: pooling on $N$ holds for **any**
off-path belief. The threshold $\rho$ vs $\bar\mu$ decides the on-path reply.

### Recognize it when

- "Find a pooling PBE in which both types choose…", "for which beliefs off the equilibrium path…".
- The candidate makes the message independent of the type.
- The question asks whether the receiver "learns anything".

### Common mistakes

- Giving a single off-path belief when the question asks for all beliefs that support the
  equilibrium. The answer is a set.
- Forgetting that $\mu(m^*)$ is the prior, not $\tfrac12$.
- Choosing an off-path reply that no belief supports (for instance, a reply that is worse for the
  receiver at every type).
- Declaring the pooling candidate a PBE without checking every type against every unused message.

## Semi-separating equilibria

### Statement

In a semi-separating (hybrid) equilibrium at least one type mixes, so some message is sent by more
than one type with different probabilities. If $t_1$ sends $m$ for sure and $t_2$ sends $m$ with probability
$\sigma\in(0,1)$:

$$\mu(m)=\frac{p}{p+(1-p)\sigma}\ \in\ (p,1).$$

Equilibrium requires (i) the mixing type is **indifferent** between the messages it mixes over; (ii)
the receiver's reply to each message is a best reply to its posterior, and if the receiver mixes, the
posterior makes her indifferent; (iii) non-mixing types prefer their message.

### Intuition

When the costly message is too cheap for the bad type to separate, but too valuable for pooling to
hold, the types partially separate: the bad type imitates just often enough that the receiver
becomes unsure, and the receiver rewards the message just often enough that imitation is a fair
gamble. Two indifference conditions, one per side, pin the two mixing probabilities.

### Derivation

**Two types $G,B$; $G$ always sends $s$; $B$ sends $s$ with probability $\sigma$ and $n$ otherwise; the receiver
plays the favorable action $F$ after $s$ with probability $\beta$.**

*Step 1 (beliefs).* After $s$ (Bayes, prior $\rho=p(G)$):

$$\mu(s)=\frac{\rho\cdot1}{\rho\cdot1+(1-\rho)\sigma}.$$

After $n$, sent only by $B$ (with probability $1-\sigma>0$): $\mu(n)=0$.

*Step 2 (receiver indifferent after $s$).* For her to mix, her expected payoffs from $F$ and from the
other action must be equal ([[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]]);
this holds only at her cutoff belief, $\mu(s)=\bar\mu$. Solve for $\sigma$:

$$\frac{\rho}{\rho+(1-\rho)\sigma}=\bar\mu\ \Longrightarrow\ \rho=\bar\mu\rho+\bar\mu(1-\rho)\sigma\ \Longrightarrow\ \sigma=\frac{\rho(1-\bar\mu)}{\bar\mu(1-\rho)} .$$

(Multiply both sides by the denominator, collect the $\sigma$ term, divide by $\bar\mu(1-\rho)>0$:
[[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]].) A valid
$\sigma\in(0,1)$ needs $\rho<\bar\mu$: the prior alone must not already earn the favorable reply.

*Step 3 (sender $B$ indifferent).* $B$'s expected payoff from $s$ is $\beta\,U_S(B,s,F)+(1-\beta)\,U_S(B,s,\neg F)$;
from $n$ it is $U_S(B,n,a^*(n))$. Set them equal and solve the linear equation for $\beta$.

*Step 4 (the pure type).* Check $G$ strictly (or weakly) prefers $s$ at that $\beta$.

### Generic illustration

**Warranty game, case II ($k_B=2$), $G$ always posts $W$, $B$ posts with probability $\sigma$.**

1. After $N$ (only $B$): $\mu(N)=0$, reply Not, so $B$ gets $0$ from $N$.
2. Buyer mixes after $W$ only if $\mu(W)=\bar\mu=\tfrac12$:
   $$\frac{0.4}{0.4+0.6\sigma}=\frac12\ \Longrightarrow\ 0.8=0.4+0.6\sigma\ \Longrightarrow\ \sigma=\frac{0.4}{0.6}=\frac23 .$$
   (Formula: $\sigma=\dfrac{0.4(1-\tfrac12)}{\tfrac12(0.6)}=\dfrac{0.2}{0.3}=\tfrac23$.)
3. $B$ indifferent: from $W$, $\beta(3-2)+(1-\beta)(-2)=3\beta-2$; from $N$, $0$. So $3\beta-2=0\iff\beta=\tfrac23$.
4. $G$: from $W$, $\beta(2)+(1-\beta)(-1)=3\beta-1=1$; from $N$, $0$. $1>0$: $G$ posts.

$$\bigl(G:W;\ B:W\text{ w.p. }\tfrac23;\ \text{Buy after }W\text{ w.p. }\tfrac23,\ \text{Not after }N;\ \mu(W)=\tfrac12,\ \mu(N)=0\bigr).$$

The warranty is informative ($\tfrac12>0.4$) but not conclusive.

**Case I has no such equilibrium:** $B$ from $W$ gets $3\beta-4\le-1<0$ for every $\beta\in[0,1]$, so $B$ can never
be indifferent with $N$; it never posts.

### Recognize it when

- No pure separating or pooling PBE exists (or the question says "semi-separating", "hybrid",
  "randomizes").
- One type would mimic in the separating candidate, while the other would deviate from pooling.
- The question asks for "the probability with which the low type sends…".

### Common mistakes

- Making the wrong player indifferent: the **sender's** mixing probability comes from the
  **receiver's** indifference, and the receiver's mixing probability from the sender's.
- Forgetting that $\mu(n)$ after the message sent only by the mixing type is 0 (it is on the path).
- Accepting $\sigma>1$ from Step 2; that means the prior already exceeds the cutoff and the
  candidate is pooling.
- Not checking the pure type's preference at the equilibrium $\beta$.

## Education signaling

### Statement

Spence's model with cost $c(e,\theta)=e/\theta$ (Gibbons §4.2.B, pp. 190–205; MWG §13.C, pp. 450–459):

- productivity $\theta\in\{\theta_L,\theta_H\}$, $0<\theta_L<\theta_H$, $\Pr(\theta_H)=p$; $\Delta\equiv\theta_H-\theta_L$;
- the worker chooses education $e\ge0$; education does **not** raise productivity;
- competitive firms observe $e$ and pay expected productivity, $w(e)=\mu(e)\theta_H+(1-\mu(e))\theta_L=\theta_L+\mu(e)\Delta$;
- worker's payoff $w-e/\theta$.

Results:

$$\text{separating: } e_L=0,\quad e_H\in\bigl[\theta_L\Delta,\ \theta_H\Delta\bigr];\qquad
\text{pooling: } e_p\in\bigl[0,\ \theta_Lp\Delta\bigr].$$

### Intuition

Education is a signal because it is cheaper for the able: the marginal cost $1/\theta$ falls with $\theta$
(**single crossing**: in the $(e,w)$ plane the low type's indifference lines $w=u+e/\theta_L$ are steeper).
A high type buys enough education that the low type would rather be paid as low than pay for it.
Since education produces nothing, every unit is waste, and the separating level is pinned by the
low type's mimicking constraint, not by any return to schooling.

### Derivation

**Step 1 (wage from zero profit).** Firms compete à la Bertrand for the worker
([[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · undercutting]]): any
wage below expected productivity would be undercut, any above loses money, so

$$w(e)=\mu(e)\theta_H+\bigl(1-\mu(e)\bigr)\theta_L=\theta_L+\mu(e)(\theta_H-\theta_L).$$

**Step 2 (single crossing).** Differentiate the cost in $e$
([[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]]):
$\partial c/\partial e=1/\theta$, which is smaller for $\theta_H$. An indifference curve $w-e/\theta=u$ is $w=u+e/\theta$,
slope $1/\theta$: steeper for $\theta_L$.

**Step 3 (separating: the low type chooses $e_L=0$).** In a separating PBE, $\mu(e_L)=0$, so $w(e_L)=\theta_L$
whatever $e_L$ is. The payoff $\theta_L-e_L/\theta_L$ is decreasing in $e_L$; on $e_L\ge0$ the maximum is at the
corner $e_L=0$ ([[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corners]]).
(If the candidate had $e_L>0$, the low type could deviate to $0$, earn at least $\theta_L$ under the belief
"low", and save the cost.)

**Step 4 (off-path beliefs).** Use the threshold belief $\mu(e)=1$ if $e\ge e_H$, $\mu(e)=0$ otherwise. Then
any $e\in(0,e_H)$ pays $\theta_L$ at positive cost (worse than $e=0$) and any $e>e_H$ pays $\theta_H$ at a
higher cost than $e_H$ (worse than $e_H$). So only two comparisons remain.

**Step 5 (IC of the low type: no mimicking).**

$$\theta_L-\frac{0}{\theta_L}\ \ge\ \theta_H-\frac{e_H}{\theta_L}.$$

Add $e_H/\theta_L$ and subtract $\theta_L$ on both sides:
$\dfrac{e_H}{\theta_L}\ge\theta_H-\theta_L=\Delta$. Multiply by $\theta_L>0$ (direction kept,
[[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04]]):

$$e_H\ \ge\ \theta_L\Delta .$$

**Step 6 (IC of the high type: signaling beats being taken for low).**

$$\theta_H-\frac{e_H}{\theta_H}\ \ge\ \theta_L .$$

Subtract $\theta_L$, add $e_H/\theta_H$: $\Delta\ge e_H/\theta_H$; multiply by $\theta_H>0$:

$$e_H\ \le\ \theta_H\Delta .$$

**Step 7 (the range is non-empty).** $\theta_L\Delta<\theta_H\Delta$ because $\theta_L<\theta_H$ and $\Delta>0$. Every
$e_H\in[\theta_L\Delta,\theta_H\Delta]$ is a separating PBE; the **least-cost** one is $e_H=\theta_L\Delta$, where the low
type is exactly indifferent.

**Step 8 (pooling).** Both types choose $e_p$; Bayes gives $\mu(e_p)=p$, so $w(e_p)=\bar w\equiv\theta_L+p\Delta$. With
the harshest off-path belief $\mu(e)=0$ for $e\ne e_p$, the best deviation is $e=0$ at wage $\theta_L$. Low type:

$$\bar w-\frac{e_p}{\theta_L}\ \ge\ \theta_L\iff\frac{e_p}{\theta_L}\le p\Delta\iff e_p\le\theta_Lp\Delta .$$

High type, by the same steps: $e_p\le\theta_Hp\Delta$, which is looser. So $e_p\in[0,\theta_Lp\Delta]$.

**Step 9 (who gains from signaling).** The high type prefers the least-cost separating outcome to a
world with no signal (wage $\bar w$ at $e=0$) iff

$$\theta_H-\frac{\theta_L\Delta}{\theta_H}\ \ge\ \theta_L+p\Delta .$$

Subtract $\theta_L$: $\Delta-\frac{\theta_L}{\theta_H}\Delta\ge p\Delta$. Divide by $\Delta>0$: $1-\frac{\theta_L}{\theta_H}\ge p$, i.e.
$p\le1-\theta_L/\theta_H$. The low type always loses ($\theta_L<\bar w$ when $p>0$).

### Semi-separating education equilibria

The high type chooses $e_h$; the low type chooses $e_h$ with probability $\pi$ and $0$ otherwise. Bayes:
$r\equiv\mu(e_h)=\dfrac{p}{p+(1-p)\pi}$, so $w_h=\theta_L+r\Delta$. The low type must be indifferent:

$$w_h-\frac{e_h}{\theta_L}=\theta_L\ \Longrightarrow\ \theta_L+r\Delta-\frac{e_h}{\theta_L}=\theta_L\ \Longrightarrow\ r=\frac{e_h}{\theta_L\Delta}.$$

Invert Bayes for $\pi$: $p=r\bigl(p+(1-p)\pi\bigr)\Rightarrow\pi=\dfrac{p(1-r)}{r(1-p)}$. Valid iff $p\le r\le1$, i.e.
$e_h\in[\theta_Lp\Delta,\ \theta_L\Delta]$: hybrids connect the largest pooling level to the least-cost separating level.

### Generic illustration

$\theta_L=2$, $\theta_H=4$, $p=\tfrac14$, so $\Delta=2$, $\bar w=2+\tfrac14(2)=2.5$.

| Object | Formula | Value |
|---|---|---|
| Separating range | $[\theta_L\Delta,\ \theta_H\Delta]$ | $[4,\ 8]$ |
| Least-cost $e_H$ | $\theta_L\Delta$ | $4$ |
| Low type's check at $e_H=4$ | $2$ vs $4-4/2=2$ | indifferent |
| High type at $e_H=4$ | $4-4/4$ | $3>2.5$: gains from signaling |
| Gain threshold | $1-\theta_L/\theta_H$ | $p\le\tfrac12$; here $\tfrac14$ |
| Pooling range | $[0,\ \theta_Lp\Delta]$ | $[0,\ 1]$ |
| Hybrid at $e_h=2$ | $r=2/(2\cdot2)$, $\pi=\frac{(1/4)(1/2)}{(1/2)(3/4)}$ | $r=\tfrac12$, $\pi=\tfrac13$ |
| Hybrid range | $[\theta_Lp\Delta,\ \theta_L\Delta]$ | $[1,\ 4]$ |

Check of the hybrid at $e_h=2$: $w_h=2+\tfrac12(2)=3$; low type $3-2/2=2=\theta_L$ (indifferent); high type
$3-2/4=2.5>2$ (prefers $e_h$ to $e=0$).

### Recognize it when

- A worker, student, firm or professional chooses a costly, unproductive action observed by a market
  that pays expected value.
- A cost of the form $e/\theta$, $e^2/\theta$ or $c_\theta e$ with the cost falling in the type.
- "Characterize the set of separating equilibria", "the least amount of education", "is education
  wasteful?".

### Common mistakes

- Giving the low type positive education in a separating equilibrium.
- Writing the low type's mimicking constraint with the **high** type's cost ($e_H/\theta_H$): the
  mimicker pays her own cost.
- Forgetting the high type's constraint, which bounds the range from above.
- Using the wage $\theta_H$ on the pooling path instead of the average $\bar w$.
- Treating the least-cost separating equilibrium as the only PBE; it is the only one that survives the
  intuitive criterion (next section), not the only PBE.

## Intuitive criterion

### Statement

Cho and Kreps's **intuitive criterion** (Tadelis Def. 16.1, p. 333; Gibbons §4.4, pp. 233–244; MWG
13.AA). Fix a PBE with payoffs $u^*(t)$ and an off-path message $m'$.

- Type $t$ is **equilibrium-dominated** at $m'$ if its **best** payoff from $m'$, over every reply that is
  a best reply to **some** belief, is strictly below its equilibrium payoff:
  $\max_{a\in BR(T,m')}U_S(t,m',a)<u^*(t)$. Let $\Theta'$ be the set of such types.
- The PBE **fails** the criterion if some type $t'\notin\Theta'$ does strictly better from $m'$ than in
  equilibrium under **every** reply that is a best reply to some belief concentrated on $T\setminus\Theta'$:
  $\min_{a\in BR(T\setminus\Theta',m')}U_S(t',m',a)>u^*(t')$.

### Intuition

A deviation should be read as coming from a type that could gain by it. If one type could never
benefit from an unused message, whatever the receiver concluded, the receiver should not attribute
it to that type; and if, once so read, the message strictly benefits another type, that type can
"make a speech" and break the equilibrium. It is forward induction: past moves are read as rational.

### Derivation

**The test, step by step (two types).**

1. Write each type's equilibrium payoff $u^*(t)$.
2. For each off-path message $m'$, list the receiver's replies that are best replies to some belief
   (with a cutoff belief, typically both actions).
3. For each type compute $\max$ over those replies of its payoff from $m'$. Types with $\max<u^*(t)$ form
   $\Theta'$ (equilibrium-dominated).
4. If $\Theta'$ is empty or contains every type, the criterion has no bite at $m'$. Otherwise restrict
   beliefs to $T\setminus\Theta'$ (with two types, $\mu=1$ on the remaining type) and find the receiver's best
   replies to those beliefs.
5. If the remaining type's payoff from $m'$ under those replies (the minimum, if several) is strictly
   above $u^*(t')$, the PBE **fails**. Repeat for every off-path message; pass only if no message breaks it.

**Spence with $c=e/\theta$: separating at $e_H>\theta_L\Delta$ fails.** Equilibrium payoffs:
$u^*(L)=\theta_L$, $u^*(H)=\theta_H-e_H/\theta_H$. Take $e'$ strictly between $\theta_L\Delta$ and $e_H$. The best any
belief can give is the wage $\theta_H$, so the low type's best from $e'$ is

$$\theta_H-\frac{e'}{\theta_L}\ <\ \theta_H-\frac{\theta_L\Delta}{\theta_L}=\theta_H-\Delta=\theta_L=u^*(L)$$

(the inequality because $e'>\theta_L\Delta$ and dividing by $\theta_L>0$ keeps direction; subtracting a larger
number gives a smaller result). So $L\in\Theta'$. With belief $\mu=1$ the wage is $\theta_H$, and the high type gets

$$\theta_H-\frac{e'}{\theta_H}\ >\ \theta_H-\frac{e_H}{\theta_H}=u^*(H)$$

because $e'<e_H$. The equilibrium fails. At $e_H=\theta_L\Delta$ the interval $(\theta_L\Delta,e_H)$ is empty; every
$e'<\theta_L\Delta$ leaves the low type's best payoff above $\theta_L$, so she is not excluded, the belief "low"
remains allowed, and the deviation can be punished. **Only the least-cost separating PBE passes.**

**Spence: every pooling PBE fails.** Pooling payoffs $u_L^*=\bar w-e_p/\theta_L$, $u_H^*=\bar w-e_p/\theta_H$. A deviation
$e$ excludes the low type iff $\theta_H-e/\theta_L<u_L^*$, i.e. (rearranging as in Step 5 above)

$$e\ >\ \theta_L(\theta_H-u_L^*)=\theta_L(\theta_H-\bar w)+e_p,$$

and benefits the high type once believed iff $\theta_H-e/\theta_H>u_H^*$, i.e.

$$e\ <\ \theta_H(\theta_H-u_H^*)=\theta_H(\theta_H-\bar w)+e_p .$$

The interval $\bigl(\theta_L(\theta_H-\bar w)+e_p,\ \theta_H(\theta_H-\bar w)+e_p\bigr)$ is non-empty because $\theta_H>\theta_L$ and
$\theta_H-\bar w=(1-p)\Delta>0$. Any $e$ in it breaks the pooling PBE.

### Generic illustration

**Spence numbers** ($\theta_L=2$, $\theta_H=4$, $\bar w=2.5$). Pooling at $e_p=0$: breaking deviations
$e\in(2(1.5)+0,\ 4(1.5)+0)=(3,\ 6)$. At $e=5$: low type's best $4-5/2=1.5<2.5$ (excluded); high type
believed high $4-5/4=2.75>2.5$ (gains). Separating at $e_H=6$: breaking deviations $(4,6)$, e.g. $e'=5$:
low $4-2.5=1.5<2$, high $4-1.25=2.75>4-1.5=2.5$.

**Warranty game, pooling on $N$.** Equilibrium payoffs $u^*(G)=u^*(B)=0$. Off path, $W$; both Buy and Not are
best replies to some belief.

- Case I ($k_B=4$): $B$'s best from $W$ is $\max(3-4,\,-4)=-1<0$: equilibrium-dominated. $G$'s best is
  $\max(2,-1)=2\ge0$: kept. Beliefs on $G$ only: $\mu(W)=1$, reply Buy, $G$ gets $2>0$. **Fails**: only the
  separating PBE survives.
- Case II ($k_B=2$): $B$'s best from $W$ is $\max(1,-2)=1\ge0$: not excluded. $G$ is not excluded either.
  $\Theta'=\varnothing$: the criterion has no bite and the pooling PBE **passes**.

### Recognize it when

- "Which of these equilibria survive the intuitive criterion (Cho–Kreps)?", "equilibrium
  dominance", "reasonable beliefs", "forward induction".
- A signaling game with a continuum of PBE and a request to select one.
- A pooling equilibrium sustained by a pessimistic off-path belief that one type would never want to
  justify.

### Common mistakes

- Comparing a type's deviation payoff with its payoff under some other equilibrium, instead of its
  payoff in **this** equilibrium.
- Using only the most favorable reply in step 3 for the excluded type but forgetting that the
  surviving type must gain under **every** reply consistent with the restricted beliefs.
- Confusing **dominated** (another message's worst beats this message's best) with
  **equilibrium-dominated** (the equilibrium payoff beats this message's best); the criterion uses the
  latter.
- Applying the test to a message used on the path; the criterion only restricts off-path beliefs, so a
  separating equilibrium with no unused messages passes trivially.
- Thinking the criterion always kills pooling; it does so only when some type is
  equilibrium-dominated at the deviation (case II above shows it can have no bite).

## Dominated messages

### Statement

Message $m$ is **strictly dominated** for type $t$ if some other message $m'$ guarantees $t$ more than the
best $m$ can give:

$$\min_{a\in BR(m')}U_S(t,m',a)\ >\ \max_{a\in BR(m)}U_S(t,m,a),$$

where $BR(m)$ is the set of receiver actions that are best replies to **some** belief after $m$.
Gibbons's **Signaling Requirement 5** (§4.4, p. 237; MWG (13.AA.2), p. 468): if $m$ is dominated for $t$ and
not dominated for every type, the receiver's belief after $m$ puts **zero** probability on $t$. Every
dominated message is equilibrium-dominated, so Requirement 5 is weaker than the
[[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]] (Gibbons's Requirement 6).

### Intuition

A type would never send a message that is worse for it than another message under every
reasonable reply; the receiver should not believe it came from that type. Unlike the intuitive
criterion, this test does not look at the equilibrium at all: it compares messages with each other,
so it applies the same way to every candidate equilibrium.

### Derivation

**The test, step by step.**

1. For each message, list the receiver's best replies to some belief (with a cutoff belief, usually
   all actions; with a competitive wage, every wage between the lowest and highest productivity).
2. For type $t$ and message $m$, compute $\max_{a\in BR(m)}U_S(t,m,a)$, the best $m$ can do.
3. For each other message $m'$, compute $\min_{a\in BR(m')}U_S(t,m',a)$, the worst $m'$ can do.
4. If some $m'$'s worst exceeds $m$'s best, $m$ is dominated for $t$: set $\mu(t\mid m)=0$ and recompute the
   receiver's reply after $m$.
5. Check whether, with that reply, some type now prefers to deviate to $m$; if so the candidate fails.

**Dominated implies equilibrium-dominated.** Suppose $m$ is dominated for $t$ by $m'$. In any PBE, type $t$
could send $m'$, so its equilibrium payoff satisfies (IC, then "a value is at least the minimum", then
dominance):

$$u^*(t)\ \ge\ U_S(t,m',a^*(m'))\ \ge\ \min_{a\in BR(m')}U_S(t,m',a)\ >\ \max_{a\in BR(m)}U_S(t,m,a).$$

The chain says $t$'s equilibrium payoff beats the best $m$ can give: $m$ is equilibrium-dominated for $t$.
The converse fails: equilibrium dominance uses $u^*(t)$, which can be much higher than the worst payoff
of any single alternative message.

### Generic illustration

**Warranty game, case I ($k_B=4$).** For the bad type, $W$'s best is $\max(3-4,\,-4)=-1$ and $N$'s worst is
$\min(3,\,0)=0>-1$: $W$ is dominated for $B$. For $G$, $W$'s best is $2$ and $N$'s worst is $0$: not dominated.
Requirement 5 sets $\mu(W)=1$, the buyer buys after $W$, and in the pooling-on-$N$ PBE the good type gets
$2>0$ by posting: that PBE fails Requirement 5 already. Case II ($k_B=2$): $W$'s best for $B$ is $1>0$, not
dominated; nothing is ruled out.

**Spence with $c=e/\theta$** ($\theta_L=2$, $\theta_H=4$, $p=\tfrac14$). Best replies to any belief are wages in $[\theta_L,\theta_H]=[2,4]$.
For the low type, education $e$ at best earns $4-e/2$, while $e=0$ guarantees at least $2$. So $e$ is dominated
for $L$ iff

$$4-\frac e2<2\iff e>4=\theta_L\Delta .$$

Requirement 5 then forces $\mu(e)=1$ and $w(e)=4$ for every $e>4$. A separating PBE with $e_H>4$ fails: the
high type can choose $e\in(4,e_H)$, be paid $4$, and pay less. The pooling PBE fail as well here: at
$e$ slightly above $4$ the high type gets close to $4-4/4=3$, more than any pooling payoff
$2.5-e_p/4\le2.5$. (If high types were common enough that the high type preferred pooling to $3$, some
pooling PBE would survive Requirement 5, and only the intuitive criterion would remove them.)

### Recognize it when

- "Apply Signaling Requirement 5", "eliminate dominated strategies for the sender", "no type would
  ever choose this message".
- A message whose cost for one type exceeds the largest gain any reply could bring.
- As the first, cheapest test before the intuitive criterion.

### Common mistakes

- Comparing best with best (or worst with worst); dominance compares the **worst** of the alternative
  with the **best** of the message.
- Letting the receiver's replies range over actions that are best replies to no belief (or over all
  wages); that makes almost nothing dominated.
- Applying the restriction when the message is dominated for **every** type; then the requirement
  says nothing and the belief stays free.
- Confusing it with the intuitive criterion, which uses the equilibrium payoff $u^*(t)$.

## Used in
<!-- used-in:start -->
Questions whose solution uses each section (from the theory maps; the real-exercise lists reuse the practice-list blocks, so they are not repeated here).

### Senders receivers and messages

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C6.4 Who needs to know the prior?|C6.4 Who needs to know the prior?]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Matrix form of a signaling game

- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#10. Tadelis 15.5|10. Tadelis 15.5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 3|Question 3]] · [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Separating equilibria

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C7.4 When a warranty convinces, and when nothing is hidden|C7.4 When a warranty convinces, and when nothing is hidden]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.1 Bids, prices and signals|C8.1 Bids, prices and signals]] · [[Listas/theory/maps/conceptual-lectures-01-09#C8.4 Results used outside their conditions|C8.4 Results used outside their conditions]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 4|Question 4]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#12. Tadelis 16.4|12. Tadelis 16.4]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Pooling equilibria

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 5|Question 5]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#4. Muñoz-Garcia Ch. 9 Ex. 1|4. Muñoz-Garcia Ch. 9 Ex. 1]] · [[Listas/theory/maps/pratica-lecture-08#5. Gibbons 4.3|5. Gibbons 4.3]] · [[Listas/theory/maps/pratica-lecture-08#6. Gibbons 4.4|6. Gibbons 4.4]] · [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#13. Tadelis 16.3|13. Tadelis 16.3]] · [[Listas/theory/maps/pratica-lecture-08#14. Muñoz-Garcia Ch. 11 Ex. 5|14. Muñoz-Garcia Ch. 11 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Semi-separating equilibria

- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#11. Muñoz-Garcia Ch. 9 Ex. 5|11. Muñoz-Garcia Ch. 9 Ex. 5]] · [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]]

### Education signaling

- **Conceptual questions:** [[Listas/theory/maps/conceptual-lectures-01-09#C8.4 Results used outside their conditions|C8.4 Results used outside their conditions]]
- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 5|Question 5]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#7. Tadelis 16.5|7. Tadelis 16.5]] · [[Listas/theory/maps/pratica-lecture-08#8. Muñoz-Garcia Ch. 9 Ex. 2|8. Muñoz-Garcia Ch. 9 Ex. 2]] · [[Listas/theory/maps/pratica-lecture-08#15. Tadelis 16.6|15. Tadelis 16.6]] · [[Listas/theory/maps/pratica-lecture-08#19. MWG 13.C.5|19. MWG 13.C.5]] · [[Listas/theory/maps/pratica-lecture-08#21. Gibbons 4.7|21. Gibbons 4.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]] · [[Listas/theory/maps/pratica-lecture-08#24. MWG 13.C.2|24. MWG 13.C.2]] · [[Listas/theory/maps/pratica-lecture-08#25. MWG 13.C.4|25. MWG 13.C.4]]
- **PS 4:** [[Listas/theory/maps/ps-4#Question 4|Question 4]]

### Intuitive criterion

- **Mock exam G3 (L7-8):** [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 4|Question 4]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 7|Question 7]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8#Question 8|Question 8]]
- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#16. Tadelis 16.8|16. Tadelis 16.8]] · [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]] · [[Listas/theory/maps/pratica-lecture-08#22. Tadelis 16.7|22. Tadelis 16.7]] · [[Listas/theory/maps/pratica-lecture-08#23. Muñoz-Garcia Ch. 11 Ex. 4|23. Muñoz-Garcia Ch. 11 Ex. 4]]

### Dominated messages

- **Practice L8:** [[Listas/theory/maps/pratica-lecture-08#17. Gibbons 4.16|17. Gibbons 4.16]]
<!-- used-in:end -->
