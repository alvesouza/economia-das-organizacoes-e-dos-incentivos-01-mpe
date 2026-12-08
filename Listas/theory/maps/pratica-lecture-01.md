---
tags: [theory, map]
date: 2026-12-05
---

# Theory map · pratica-lecture-01

The 24 book exercises of `Listas/pratica-lecture-01.md` (Lecture 1: normal form, dominance, IESDS); worked solutions in `Listas/pratica-lecture-01-solutions/itemNN.tex` (compiled: `Listas/pratica-lecture-01-solutions.pdf`). Index: [[Listas/theory/00-index|theory index]].

## 1. Tadelis 3.2
<!-- ex: tadelis-3-2 -->
- **Statement:** [[Listas/pratica-lecture-01#1. Tadelis 3.2|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item01.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · players, strategies, payoffs]] · [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C01-normal-form-games#Zero-sum games and minimax|C01 · zero-sum games]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise payoffs]]
- **How the theory enters (method, no answers):**
  - Identify the three objects of a normal-form game (players, strategy sets, payoffs) from the story (C01). The moves are simultaneous, so a strategy is a single action; "same direction" fixes how the two players' labels line up.
  - The story only ranks outcomes (win/lose), so any numbers that respect that ranking serve as payoffs (C01 · payoffs from a story). Write the payoff as a two-case function of whether the sides match (M04 · piecewise), then fill the $2\times2$ matrix and check the sum of payoffs in each cell (C01 · zero-sum games).
  - The solution's preview compares each row cell by cell against the other row (C02) to see whether the IESDS procedure (C03) has anything to remove.
- **Trap:** letting "left" mean different posts for kicker and goalie, which flips the whole matrix.

## 2. Tadelis 3.4
<!-- ex: tadelis-3-4 -->
- **Statement:** [[Listas/pratica-lecture-01#2. Tadelis 3.4|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item02.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · coordination and Pareto ranking]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto efficiency]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - Read each cell's payoff off the story (who catches what in each joint choice) and fill the matrix (C01).
  - The "which orderings make it a stag hunt" part: name a player's four payoffs by own action and partner's action, then state the chain of inequalities that makes each action the best reply to itself and one action the safe one (M04); compare with the ordering that would make one action dominant (prisoner's dilemma, C02).
  - Row-against-row comparison (C02) and the Pareto comparison of the cells (C02, C05) explain why the game is a coordination problem rather than a dilemma.
- **Trap:** reading the hare payoff as depending on the partner's choice; the story says a hare hunter always catches a hare.

## 3. Muñoz-Garcia Ex. 2
<!-- ex: munoz-garcia-1-2 -->
- **Statement:** [[Listas/pratica-lecture-01#3. Muñoz-Garcia Ex. 2|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item03.tex`
- **Theory used:** [[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|C11 · trees and information sets]] · [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as contingent plans]] · [[Listas/theory/concepts/C11-extensive-form#From tree to normal form|C11 · tree to normal form]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]]
- **Math used:** [[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10 · multiplication principle]]
- **How the theory enters (method, no answers):**
  - (a) Player 1 moves once at the root, so a strategy is one action (C11 · contingent plans).
  - (b) Player 2 moves at several nodes she can tell apart (each its own information set), so a strategy lists one reply per node; the number of plans is the product of the choices at each node (C11; counting by the multiplication principle, M10).
  - (c) Each matrix cell is found by following player 1's action and the component of player 2's plan for that node down to a leaf (C11 · tree to normal form). The solution then compares columns and rows to see which comparisons are only weak (C02).
- **Trap:** copying the book's printed matrix; one of its cells does not match the leaf its plan reaches, so rebuild every cell from the tree.

## 4. Muñoz-Garcia Ex. 5
<!-- ex: munoz-garcia-1-5 -->
- **Statement:** [[Listas/pratica-lecture-01#4. Muñoz-Garcia Ex. 5|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item04.tex`
- **Theory used:** [[Listas/theory/concepts/C11-extensive-form#Game trees and information sets|C11 · trees and information sets]] · [[Listas/theory/concepts/C11-extensive-form#Perfect and imperfect information|C11 · imperfect information]] · [[Listas/theory/concepts/C11-extensive-form#Strategies as complete contingent plans|C11 · strategies as contingent plans]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto efficiency]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - (a) Put one prisoner at the root and the other below; payoffs at the leaves are minus the years in jail (C11).
  - (b) Simultaneity is represented by joining the second mover's nodes into one information set, because she cannot observe the first move (C11 · imperfect information).
  - (c) A strategy assigns an action to each information set, so count information sets, not nodes (C11 · contingent plans).
  - The solution's lessons: compare each action against the other column by column (C02, M04), then compare the resulting outcome with the other cells for Pareto efficiency (C02).
- **Trap:** counting the second prisoner's strategies per node instead of per information set.

## 5. Muñoz-Garcia Ex. 13
<!-- ex: munoz-garcia-1-13 -->
- **Statement:** [[Listas/pratica-lecture-01#5. Muñoz-Garcia Ex. 13|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item05.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C01-normal-form-games#Common knowledge and rationality|C01 · common knowledge of rationality]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - (a) A strictly dominant strategy must be the unique best row (column) against every opposing strategy; check the best row per column (C02 · strict dominance).
  - (b) For each pair of strategies, compare payoffs cell by cell; a single tie downgrades strict to weak (C02, M04).
  - (c) Run IESDS round by round on the reduced game, justifying each deletion by rationality and each new round by common knowledge of rationality (C03, C01).
- **Trap:** deleting a strategy that is only weakly dominated (a tie in one cell) during strict IESDS.

## 6. Tadelis 4.5
<!-- ex: tadelis-4-5 -->
- **Statement:** [[Listas/pratica-lecture-01#6. Tadelis 4.5|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item06.tex`
- **Theory used:** [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C01-normal-form-games#Common knowledge and rationality|C01 · common knowledge of rationality]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - Round 1: for each player, compare every pair of strategies over all of the opponent's strategies (C02, M04).
  - Later rounds: redo the comparisons only over the opponent's surviving strategies; a strategy that was not dominated in the full game can become dominated once the opponent's set shrinks (C03).
  - Stop when no strict comparison remains; the solution reads each round as one more layer of knowledge of rationality (C01).
- **Trap:** comparing a column against rows that were already deleted, or stopping after round 1.

## 7. Gibbons 1.2
<!-- ex: gibbons-1-2 -->
- **Statement:** [[Listas/pratica-lecture-01#7. Gibbons 1.2|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item07.tex`
- **Theory used:** [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · Nash and IESDS]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - IESDS part: compare strategies pairwise on the surviving opponent strategies, round by round (C03, C02, M04).
  - Nash part: every Nash equilibrium survives IESDS (C05 · Nash and IESDS), so only the surviving cells need checking; in each, test whether either player has a profitable unilateral switch (C05 · pure equilibria in a matrix).
- **Trap:** deleting a column in round 1 that is only beaten once a row has gone; the order of rounds matters for what can be deleted when.

## 8. Muñoz-Garcia Ex. 9
<!-- ex: munoz-garcia-1-9 -->
- **Statement:** [[Listas/pratica-lecture-01#8. Muñoz-Garcia Ex. 9|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item08.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|C04 · beliefs and best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · coordination games]] · [[Listas/theory/concepts/C01-normal-form-games#Evaluating solution concepts|C01 · evaluating solution concepts]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - Compare each player's two strategies against each of the other's strategies (C02, M04). A strategy that is the strict best reply to some opponent strategy cannot be dominated (C04).
  - Apply IESDS (C03) and read its output against the evaluation criteria for solution concepts (uniqueness; C01 · evaluating solution concepts); the interpretation links the result to coordination games (C05).
- **Trap:** calling a strategy dominated because it is worse in one cell; dominance needs the comparison to go the same way against every opponent strategy.

## 9. Tadelis 3.6
<!-- ex: tadelis-3-6 -->
- **Statement:** [[Listas/pratica-lecture-01#9. Tadelis 3.6|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item09.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · players, strategies, payoffs]] · [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · homogeneous Bertrand]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise payoffs]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · non-negativity]] · [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power rule]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]]
- **How the theory enters (method, no answers):**
  - Invert the demand curve to get the quantity sold at a price, with a floor at zero (M02 · non-negativity). Strategy sets are prices, a continuum, so the normal form is a triple of sets and functions, not a matrix (C01).
  - The payoff is a three-case function of whether the own price is below, equal to or above the rival's, with the tie rule splitting demand (M04 · piecewise; C08 for the undercutting structure).
  - The solution's dominance remark: check whether any price is strictly better than another against every rival price, including the rival price at which every price earns the same (C02); the monopoly price used in the weak-dominance comparison comes from the FOC of price times quantity (M01, M02).
- **Trap:** omitting the tie-breaking rule or the zero floor on demand, which leaves the payoff function undefined on part of the strategy space.

## 10. Tadelis 3.7
<!-- ex: tadelis-3-7 -->
- **Statement:** [[Listas/pratica-lecture-01#10. Tadelis 3.7|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item10.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]] · [[Listas/theory/concepts/C06-continuous-games#Public goods and the commons|C06 · public goods]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M10-counting-and-proofs#Counting with the multiplication principle|M10 · multiplication principle]]
- **How the theory enters (method, no answers):**
  - Code each player's choice as 0/1; the number of profiles is the product of the strategy-set sizes (M10). Write one payoff formula: lamp value times an indicator of "at least two contribute", minus one's own contribution (C01).
  - A three-player game is drawn as one $2\times2$ matrix per strategy of player 3 (C01 · matrix representation).
  - The solution's dominance check splits by how many others contribute and compares the gain from contributing case by case (M04, C02); the reading in terms of pivotality and free riding is the public-good logic (C06).
- **Trap:** forgetting that a contribution is lost when the lamp is not built.

## 11. Tadelis 4.1
<!-- ex: tadelis-4-1 -->
- **Statement:** [[Listas/pratica-lecture-01#11. Tadelis 4.1|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item11.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]]
- **How the theory enters (method, no answers):**
  - Proof by contradiction from the definitions (M10): suppose a second dominant-strategy profile differs from the strict one for some player (C02).
  - Write the two defining inequalities for that player at the same opponent profile: the "$\ge$" from (weak) dominance of the alternative and the "$>$" from strict dominance; they cannot both hold (M04).
  - The argument uses only the "$\ge$" part of weak dominance, so it works under both definitions of weak dominance in use.
- **Trap:** proving only that the strict equilibrium is unique among strict ones; the claim covers weakly dominant profiles too.

## 12. Tadelis 4.2
<!-- ex: tadelis-4-2 -->
- **Statement:** [[Listas/pratica-lecture-01#12. Tadelis 4.2|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item12.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|M10 · constructing counterexamples]]
- **How the theory enters (method, no answers):**
  - (a) Construct a counterexample (M10): a small matrix where every strategy is strictly worse than another against some opponent strategy; then no strategy satisfies "$\ge$ against everything" (C02, M04).
  - (b) Construct a matrix where some player has two strategies that satisfy the "$\ge$" condition against each other, and the other player has a dominant strategy (C02). Then check which definition of weak dominance makes this possible, by writing both definitions at the same opponent profile (M04).
- **Trap:** using the lecture's definition (strict somewhere) in (b), under which the construction is impossible; the exercise uses Tadelis's "$\ge$ only" definition.

## 13. MWG 8.B.1
<!-- ex: mwg-8-b-1 -->
- **Statement:** [[Listas/pratica-lecture-01#13. MWG 8.B.1|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item13.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06 · strategic complements]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · concavity]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis by sign]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|M08 · factoring a quadratic]]
- **How the theory enters (method, no answers):**
  - Write firm $i$'s payoff as subsidy value minus own cost, collect the terms in $h_i$ (the product of the others' hours becomes a coefficient), and hold the others fixed (M02 · others held fixed).
  - The payoff is a concave quadratic in $h_i$ (M02 · concavity), so the best reply comes from the partial derivative set to zero, with the constraint $h_i \ge 0$ (M01, M02 FOC and corner; C06).
  - Key equivalence: with a unique maximizer, a strategy is strictly dominant iff the best reply is the same for every profile of the others (C02). So the question becomes: for which parameter signs does the best reply not move with the others' product (M04 · cases on the signs of $\alpha$ and $\beta$); the strictness of dominance follows from writing the payoff gap as a perfect square (M08)? The interaction term is what makes efforts complements (C06).
- **Trap:** ignoring the constraint $h_i \ge 0$ when the unconstrained best-reply formula can turn negative.

## 14. Muñoz-Garcia Ex. 12
<!-- ex: munoz-garcia-1-12 -->
- **Statement:** [[Listas/pratica-lecture-01#14. Muñoz-Garcia Ex. 12|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item14.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C01-normal-form-games#Common knowledge and rationality|C01 · common knowledge of rationality]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - (a)–(b) Find each player's best strategy against each opposing one; compare pairs cell by cell for strict dominance (C02, M04).
  - (c) Rationality only: each player deletes his own dominated strategies but still evaluates his options against all of the opponent's strategies (C01).
  - (d) Common knowledge: a player also reasons on the opponent's reduced set, which can create new dominance relations; iterate (C03).
- **Trap:** in (c), letting a player use the opponent's deletion, which is exactly what rationality without common knowledge forbids.

## 15. Tadelis 4.6
<!-- ex: tadelis-4-6 -->
- **Statement:** [[Listas/pratica-lecture-01#15. Tadelis 4.6|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item15.tex`
- **Theory used:** [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · best-response correspondences]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C03-iesds#IESDS in continuous games|C03 · IESDS in continuous games]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06 · strategic substitutes]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · concavity]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|M08 · factoring a quadratic]] · [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|M08 · linear recursions and fixed points]]
- **How the theory enters (method, no answers):**
  - (a) The payoff is a concave parabola in own time, so the best reply is the FOC solution floored at zero (M01, M02; C04, C06). It decreases in the other's time (strategic substitutes, C06).
  - (b) Dominance lemma: the payoff difference between two times factors into a product whose sign is known when both lie on the same side of the peak (M08 · factoring). So times outside the range of possible best replies are strictly dominated by the nearest end of that range; times inside are best replies to something and survive (C03).
  - (c) Iterate: the new range is the image of the opponent's surviving interval under the decreasing best reply, giving a recursion for the endpoints. The width shrinks by a constant factor each round and the limit is the fixed point of the best reply (M08 · linear recursions).
- **Trap:** stopping at the first round, or swapping the endpoints when mapping an interval through a decreasing function.

## 16. Tadelis 4.7
<!-- ex: tadelis-4-7 -->
- **Statement:** [[Listas/pratica-lecture-01#16. Tadelis 4.7|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item16.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto and dilemmas]] · [[Listas/theory/concepts/C01-normal-form-games#Zero-sum games and minimax|C01 · zero-sum games]]
- **Math used:** [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06 · complementary probabilities]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - (a) The payoff is the probability of winning. Only four entries are given; the rest follow because exactly one candidate wins, so the two players' probabilities sum to one (M06): a constant-sum game (C01 · zero-sum games). Player 2's payoff is the same rule with roles swapped (C01).
  - (b) Fill the $3\times3$ matrix from the completed probability table (C01).
  - (c) Run IESDS round by round, using the game's symmetry to do player 2's comparisons at once (C03, M04). The interpretation discusses Pareto from the candidates' and voters' points of view (C02).
- **Trap:** leaving the three unstated win probabilities blank instead of deriving them from complementarity.

## 17. Tadelis 4.3
<!-- ex: tadelis-4-3 -->
- **Statement:** [[Listas/pratica-lecture-01#17. Tadelis 4.3|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item17.tex`
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Auction formats and private values|C21 · auction formats]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|C21 · first-price auction]] · [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected value of a coin toss]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise payoffs]]
- **How the theory enters (method, no answers):**
  - (a) Payoff by cases (win, lose, tie); a tie is resolved by a coin, so the payoff is an expected value: one half of the winner's surplus (M04, M06; C21, C01).
  - (b) Compare each pair of bids for each player against all rival bids; separate strict from weak dominance (C02).
  - (c) Iterate IESDS: each deletion for one bidder can make a bid of the other bidder strictly dominated in the next round (C03).
- **Trap:** treating a tie as a sure win, or deleting a bid that is only weakly dominated.

## 18. Tadelis 4.10
<!-- ex: tadelis-4-10 -->
- **Statement:** [[Listas/pratica-lecture-01#18. Tadelis 4.10|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item18.tex`
- **Theory used:** [[Listas/theory/concepts/C09-hotelling#The Hotelling location game|C09 · Hotelling location game]] · [[Listas/theory/concepts/C09-hotelling#Discrete locations and more players|C09 · discrete locations]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04 · rationalizability]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise payoffs]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · closed-form payoff]]
- **How the theory enters (method, no answers):**
  - (a) Strategies are tower numbers. Count customers by tower: each buys from the nearer stand, with ties split; this gives a closed form for the payoff when the stands differ and a fixed split when they coincide (M04, M03; C09). Compare rows of the payoff table for strict dominance (C02).
  - (b) Rationalizable strategies survive IESDS (every strictly dominated strategy is never a best response), so first run IESDS (C03), then check that what is left is self-justifying as a best response to itself (C04).
- **Trap:** forgetting the split of an equidistant middle tower, or of all customers when both stands are at the same tower.

## 19. Muñoz-Garcia Ex. 16
<!-- ex: munoz-garcia-1-16 -->
- **Statement:** [[Listas/pratica-lecture-01#19. Muñoz-Garcia Ex. 16|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item19.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C03-iesds#Order independence and weak elimination|C03 · order independence and weak elimination]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - First check strict dominance across the whole matrix, then list the weak dominance relations, noting at which opponent strategy each strict inequality sits (C02, M04).
  - Run weak deletion in two different orders, starting with different players, and record where each route stops (C03).
  - Explain the difference: strict dominance survives shrinking the opponent's set, weak dominance can vanish once the opponent strategy that carried its strict inequality is deleted (C03).
- **Trap:** checking a weak relation once and assuming it still holds after the opponent's set has changed.

## 20. MWG 8.B.4
<!-- ex: mwg-8-b-4 -->
- **Statement:** [[Listas/pratica-lecture-01#20. MWG 8.B.4|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item20.tex`
- **Theory used:** [[Listas/theory/concepts/C03-iesds#Order independence and weak elimination|C03 · order independence]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · transitivity of inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by induction|M10 · proof by induction]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]]
- **How the theory enters (method, no answers):**
  - Formalize a deletion sequence for a finite game: any nonempty set of currently dominated strategies may be removed at each step (C03).
  - Two facts: inheritance (strict dominance on a set of opponent profiles holds on any subset) and transitivity of "beats" (M04, C02).
  - Show by induction (M10) that the end set of one sequence is never touched by another. When a strategy's dominator is itself deleted, follow the chain of dominators; finiteness lets you pick a maximal element of the last-deleted batch, which gives a dominator inside the end set, a contradiction (M10 · proof by contradiction). Swap the sequences for the reverse inclusion.
- **Trap:** assuming the dominator of a deleted strategy survives to the end; it may itself be deleted, which is why the chain and finiteness are needed.

## 21. MWG 8.B.5
<!-- ex: mwg-8-b-5 -->
- **Statement:** [[Listas/pratica-lecture-01#21. MWG 8.B.5|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item21.tex`
- **Theory used:** [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · Cournot duopoly]] · [[Listas/theory/concepts/C07-cournot#n firms and the competitive limit|C07 · n firms]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C03-iesds#IESDS in continuous games|C03 · IESDS in continuous games]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06 · strategic substitutes]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|M08 · factoring a quadratic]] · [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|M08 · linear recursions and fixed points]]
- **How the theory enters (method, no answers):**
  - Write profit as a concave parabola in own output whose peak depends on the rivals' total output; the best reply is the FOC solution floored at zero (M01, M02; C06, C07). The same factorization as in item 15 gives the dominance lemma (M08 · factoring, C03).
  - (a) Two firms: map the rival's surviving interval through the decreasing best reply to get the new interval; the endpoints follow a linear recursion whose width shrinks by a constant factor, and the limit solves the fixed-point equation (M08 · linear recursions).
  - (b) Three firms: redo round 2 with the range of the rivals' combined output, and check whether every output in the current interval is still a best reply to some surviving profile of the two rivals (C03, C07 · n firms).
- **Trap:** using one rival's range instead of the rivals' combined range in the three-firm case.

## 22. MWG 8.B.7
<!-- ex: mwg-8-b-7 -->
- **Statement:** [[Listas/pratica-lecture-01#22. MWG 8.B.7|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item22.tex`
- **Theory used:** [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies and expected payoffs]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · linearity of expectation]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · a weighted average is at most the maximum]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]]
- **How the theory enters (method, no answers):**
  - By contradiction (M10): suppose a strictly dominant strategy puts positive weight on two or more pure strategies; each of them is a strategy different from the mixture (C10, C02).
  - Fix one opponent profile. By linearity, the mixture's payoff is a weighted average of the payoffs of the pure strategies in its support (M06), hence no larger than the best of them (M04); that contradicts strict dominance against that pure strategy.
  - The remarks contrast this with dominance *by* mixed strategies, where mixing can help (C03).
- **Trap:** extending the argument to weak ("$\ge$") dominance, where ties make it fail.

## 23. MWG 8.B.3
<!-- ex: mwg-8-b-3 -->
- **Statement:** [[Listas/pratica-lecture-01#23. MWG 8.B.3|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item23.tex`
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|C21 · second-price auction]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]] · [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff of a tie]]
- **How the theory enters (method, no answers):**
  - Summarize the rivals by the highest rival bid and the number of rivals at it; the payoff is piecewise in own bid relative to that number, with ties shared at random (M04, M06; C21). The price does not depend on one's own bid.
  - Step 1: show bidding one's value does at least as well as any bid against every rival profile, by cases on the highest rival bid relative to the value (M04, C02).
  - Step 2: for each alternative bid, exhibit a rival bid strictly between the alternative and the value where the alternative does strictly worse (C02).
  - Uniqueness: any other bid, pure or mixed, fails to be a best reply against some rival profile (C02, C10).
- **Trap:** proving only the "weakly dominant" part and forgetting the uniqueness claim (including mixed bids).

## 24. Tadelis 4.4
<!-- ex: tadelis-4-4 -->
- **Statement:** [[Listas/pratica-lecture-01#24. Tadelis 4.4|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item24.tex`
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|C21 · second-price auction]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C21-auctions#Common values and the winners curse|C21 · common values (caveat)]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff of a tie]]
- **How the theory enters (method, no answers):**
  - Model proxy bidding in the limit of a vanishing increment: you win iff your proxy beats the highest rival proxy and pay that rival proxy, so it is a second-price auction (C21).
  - (a)–(b) Compare a bid above (below) your value with bidding your value, case by case on where the highest rival proxy falls relative to the two bids (M04); show "never worse, strictly worse somewhere" (C02).
  - (c) Interpret: bidding your value is optimal whatever the others do; then check what the model leaves out (timing, interdependent values, the positive increment, recomputed with expected tie payoffs, M06; C21 · common values).
- **Trap:** carrying the limit argument over to a positive increment without recomputing the cases for bids within one increment of the value.
