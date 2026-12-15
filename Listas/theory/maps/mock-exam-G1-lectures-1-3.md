---
tags: [theory, map]
date: 2026-12-14
---

# Theory map · mock-exam-G1-lectures-1-3

Mock exam G1 (Lectures 1–3: dominance and IESDS; Nash and mixed strategies; backward induction and SPE): statements in `Prova/mock-exam-G1-lectures-1-3.tex` (PDF `Prova/mock-exam-G1-lectures-1-3.pdf`); solutions in the same `.tex` under `\solucoestrue` (PDF `Prova/mock-exam-G1-lectures-1-3-key.pdf`). Index: [[Listas/theory/00-index|theory index]].

## Question 1
<!-- ex: mock-exam-g1-q1 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 1 (a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 1
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|strict dominance]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|social dilemmas]] · [[Listas/theory/concepts/C03-iesds#The procedure|IESDS, the procedure]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]]
- **How the theory enters (method, no answers):**
  - (a) Rewrite the four payoff cells with the transfers, then compare $C$ and $D$ column by column; dominance needs every column (C02 · Strict dominance; M04 threshold).
  - (b) Compare rows and columns entry by entry, keeping track of which comparisons involve $x$; remove all dominated strategies of both players each round and redo the comparisons in the reduced game (C03; M04 case analysis).
- **Trap:** checking dominance only against a cooperating rival; forgetting that a strategy can become dominated only after another player's strategy is removed.

## Question 2
<!-- ex: mock-exam-g1-q2 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 2 (T/F a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 2
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|dominant-strategy equilibrium]] · [[Listas/theory/concepts/C03-iesds#Order independence and weak elimination|order independence]]
- **Math used:** [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|counterexamples]]
- **How the theory enters (method, no answers):**
  - (a) Test the converse of the result linking dominant-strategy equilibrium and IESDS with a game where IESDS ends at one profile (C02, C03; M10 counterexample).
  - (b) Use transitivity of strict dominance and the fact that removing opponents' strategies only shrinks the set of comparisons (C03).
- **Trap:** reading a one-way implication as an equivalence.

## Question 3
<!-- ex: mock-exam-g1-q3 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 3 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 3
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|payoffs from a story]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|strict dominance]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|Pareto efficiency and social dilemmas]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|proof by contradiction]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|partial derivatives]] · [[Listas/theory/math/M08-algebra-tools#Limits|limits]]
- **How the theory enters (method, no answers):**
  - (a) Write the payoff on profiles through the number of dumpers; difference the two actions holding the others fixed (C01, C02).
  - (b) Group players by action; show domination by a candidate profile in one direction, and argue by contradiction that no profile dominates in the other (C02 · Pareto; M10).
  - (c) Add the fine and its refund to both payoffs, difference, solve for the threshold (M04).
  - (d) Differentiate the threshold, tabulate signs, take limits (M01, M08).
- **Trap:** ignoring the refund of one's own fine; claiming only that full treatment is Pareto optimal.

## Question 4
<!-- ex: mock-exam-g1-q4 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 4 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 4
- **Theory used:** [[Listas/theory/concepts/C07-cournot#Asymmetric costs|asymmetric Cournot]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|best responses from FOCs]] · [[Listas/theory/concepts/C03-iesds#IESDS in continuous games|IESDS in continuous games]] · [[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|Nash and IESDS]]
- **Math used:** [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner solutions]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|two equations by substitution]] · [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|linear recursions]]
- **How the theory enters (method, no answers):**
  - (a) First-order conditions with the non-negativity corner, then solve the two best responses (M02, M03).
  - (b) Show that the surviving set is an interval whose ends are best responses to the rival's ends; write the recursion and its width (C03; M08 recursion).
  - (c) Iterate the recursion with numbers and count rounds; draw the best responses and the nested rectangles.
  - (d) Sign the equilibrium formulas; test Pareto optimality with a small joint output cut.
- **Trap:** asserting the recursion without the dominance argument; treating convergence as finite.

## Question 5
<!-- ex: mock-exam-g1-q5 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 5 (a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 5
- **Theory used:** [[Listas/theory/concepts/C08-bertrand#Asymmetric costs and discrete prices|Bertrand with asymmetric costs]] · [[Listas/theory/concepts/C10-mixed-strategies#Larger games and supports|larger games and supports]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]]
- **How the theory enters (method, no answers):**
  - (a) Rule out unequal prices, then check each common price for profitable deviations by each firm, using the tie rule (C08; M04).
  - (b) Use the indifference principle with full support, then rule out smaller supports (C10).
- **Trap:** keeping only the weak-dominance-refined equilibrium; confusing symmetric with zero-sum.

## Question 6
<!-- ex: mock-exam-g1-q6 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 6 (T/F a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 6
- **Theory used:** [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|never-best responses]] · [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|Bertrand undercutting]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]]
- **Math used:** [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|counterexamples]]
- **How the theory enters (method, no answers):**
  - (a) Build a strategy that is a best response to a mixed belief only, and complete the game so that the opponent is willing to mix (C04; M10).
  - (b) Compare pricing at cost with a price slightly above cost against every rival price (C02 · Weak dominance).
- **Trap:** equating "best response to no pure strategy" with "never played".

## Question 7
<!-- ex: mock-exam-g1-q7 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 7 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 7
- **Theory used:** [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|solving 2x2 games]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|best-response diagrams]] · [[Listas/theory/concepts/C01-normal-form-games#Zero-sum games and minimax|zero-sum games]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|quotient rule]]
- **How the theory enters (method, no answers):**
  - (a) Check the best-reply cycle across the four cells (C01, C10).
  - (b) Each player's indifference pins the other's mix; substitute back for the value (C10; M06).
  - (c) Plug numbers, draw the correspondences, redo after the parameter change.
  - (d) Differentiate the three closed forms with the quotient rule; describe a within-player test of equal success rates (M01).
- **Trap:** deriving a player's mix from her own indifference; testing equal frequencies instead of equal success rates.

## Question 8
<!-- ex: mock-exam-g1-q8 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 8 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 8
- **Theory used:** [[Listas/theory/concepts/C07-cournot#n firms and the competitive limit|Cournot with n firms]] · [[Listas/theory/concepts/C12-backward-induction-spe#Subgame-perfect equilibrium|subgame-perfect equilibrium]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Consumer producer and total surplus|total surplus]]
- **Math used:** [[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|sum trick]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|maximizing over integers]] · [[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|counting]]
- **How the theory enters (method, no answers):**
  - (a) Solve the output subgame for given $n$ with the sum trick (C07; M03).
  - (b) Replace subgames by their equilibrium payoffs; write the entry-stage equilibrium conditions; count the sets of entrants (C12; M10).
  - (c) Build total surplus from consumer surplus and profits; compare integers (C28; M02).
  - (d) Treat $n$ as continuous, differentiate, compare the two closed forms.
- **Trap:** stage-1 analysis with outputs that are not equilibria of the subgame.

## Question 9
<!-- ex: mock-exam-g1-q9 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 9 (a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 9
- **Theory used:** [[Listas/theory/concepts/C12-backward-induction-spe#Subgames|subgames]] · [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|backward induction]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|mixed equilibria]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|comparing linear functions of a probability]]
- **How the theory enters (method, no answers):**
  - (a) List every equilibrium of the simultaneous subgame, mixed included, and fold each back to the first move (C12, C10).
  - (b) Solve the last vote first, then the first vote over the induced outcomes (C12 · Backward induction).
- **Trap:** dropping the mixed subgame equilibrium; using forward-induction arguments.

## Question 10
<!-- ex: mock-exam-g1-q10 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 10 (T/F a–b) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 10
- **Theory used:** [[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|non-credible threats]] · [[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|existence]]
- **Math used:** [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|counterexamples]]
- **How the theory enters (method, no answers):**
  - (a) Find a Nash equilibrium whose path differs from backward induction (C12).
  - (b) Put a simultaneous subgame with only a mixed equilibrium after a first move (C10; M10).
- **Trap:** believing that perfect information makes all Nash paths coincide.

## Question 11
<!-- ex: mock-exam-g1-q11 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 11 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 11
- **Theory used:** [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|strategies as plans]] · [[Listas/theory/concepts/C13-commitment-stackelberg#Entry deterrence and credible commitment|entry deterrence]] · [[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|information sets]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|mixed equilibria]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]] · [[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|counting]]
- **How the theory enters (method, no answers):**
  - (a) Draw the tree; count information sets per player (C11; M10).
  - (b) Backward induction from the last move; find a Nash equilibrium sustained by an off-path threat (C13).
  - (c) Merge the entrant's nodes into one information set; solve the reduced simultaneous game (C11).
  - (d) Each side's indifference pins the other's mix (C10).
- **Trap:** writing equilibria as outcomes; forgetting that unobservable commitment loses its force.

## Question 12
<!-- ex: mock-exam-g1-q12 -->
- **Statement:** `Prova/mock-exam-G1-lectures-1-3.tex`, Question 12 (a–d) · **Solution:** `Prova/mock-exam-G1-lectures-1-3-key.pdf`, Question 12
- **Theory used:** [[Listas/theory/concepts/C13-commitment-stackelberg#Stackelberg leadership|Stackelberg leadership]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|Cournot duopoly]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|strict dominance]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|coordination and Pareto ranking]]
- **Math used:** [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|comparing linear functions of a probability]]
- **How the theory enters (method, no answers):**
  - (a) Solve the three stage-2 subgames (C07, C13; M02).
  - (b) Fold them back into a $2\times2$ timing game and check dominance (C02).
  - (c) Subtract the commitment cost; find the regions and the mixed equilibrium (C05; M04).
  - (d) Solve the indifference condition for $p^*$ and sign it in the cost.
- **Trap:** reading a Pareto-dominated equilibrium as not an equilibrium.
