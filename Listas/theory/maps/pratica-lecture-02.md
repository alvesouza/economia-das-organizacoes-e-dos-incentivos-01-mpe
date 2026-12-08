---
tags: [theory, map]
date: 2026-12-05
---

# Theory map · pratica-lecture-02

The 22 book exercises of `Listas/pratica-lecture-02.md` (Lecture 2: best responses, Nash equilibrium, Cournot, Bertrand, mixed strategies); worked solutions in `Listas/pratica-lecture-02-solutions/` (item order in `sol-items.tex`; ten items reuse `Listas/lista-reais-lectures-01-05-solutions/sol-<slug>.tex`; compiled: `Listas/pratica-lecture-02-solutions.pdf`). Index: [[Listas/theory/00-index|theory index]].

## 1. Muñoz-Garcia Ex. 2 (Ch. 2)
<!-- ex: munoz-garcia-2-2 -->
- **Statement:** [[Listas/pratica-lecture-02#1. Muñoz-Garcia Ex. 2 (Ch. 2)|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-munoz-garcia-2-2.tex`
- **Theory used:** [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|C04 · best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity and coordination]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · comparing linear functions of a probability]]
- **How the theory enters (method, no answers):**
  - Mark each player's best response to each of the other's strategies in the matrix (C04); a cell is a pure equilibrium when both payoffs are marked (C05).
  - The book's question is about pure strategies; the solution completes the set with mixed strategies: each player's expected payoff from each action is linear in the other's probability (M06), and setting the two equal gives one linear equation for the *other* player's mixing probability (C10 · indifference, M03). Drawing both best-response correspondences shows which crossings exist (C10 · diagrams, M04).
- **Trap:** reporting one player's choice as "the" equilibrium instead of a profile, or solving a player's indifference for his own probability.

## 2. Tadelis 5.6
<!-- ex: tadelis-5-6 -->
- **Statement:** [[Listas/pratica-lecture-02#2. Tadelis 5.6|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-tadelis-5-6.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|C01 · payoffs from a story]] · [[Listas/theory/concepts/C01-normal-form-games#Matrix representation|C01 · matrix representation]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C10-mixed-strategies#Symmetric mixed equilibria with n players|C10 · symmetric mixed equilibria]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · parameter conditions]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]]
- **How the theory enters (method, no answers):**
  - (a) Build each cell from the story: who gets the resource, whether it is split, and which cost (injury or display) each player bears (C01).
  - (b) Substitute the numbers, mark best responses and check each cell (C05). The solution also checks that the best-response pattern holds for every parameter value satisfying the book's assumptions, by turning each comparison into one of the given inequalities (M04).
  - Beyond the question, a symmetric mixed equilibrium: one probability makes a player indifferent between the two actions, a linear equation in that probability (C10, M03).
- **Trap:** giving the dove a cost when it meets a hawk, or forgetting that both-hawk and both-dove cells split the resource.

## 3. Tadelis 5.5
<!-- ex: tadelis-5-5 -->
- **Statement:** [[Listas/pratica-lecture-02#3. Tadelis 5.5|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-5.tex`
- **Theory used:** [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · best-response correspondences]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C06-continuous-games#Public goods and the commons|C06 · public goods]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto efficiency]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]]
- **How the theory enters (method, no answers):**
  - (a) With three players, tabulate each action's payoff by the number of *other* contributors; the best response is a function of that number (C04, M04).
  - (b) The game is symmetric, so classify profiles by the total number of contributors and, in each class, check whether every player's action is a best response to the count the others produce (C05). The interpretation compares the equilibria with the efficient profile (C02) through free riding (C06).
- **Trap:** checking only the efficient or the "lamp built" profiles; every class of profile has to be tested.

## 4. Gibbons 1.3
<!-- ex: gibbons-1-3 -->
- **Statement:** [[Listas/pratica-lecture-02#4. Gibbons 1.3|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-gibbons-1-3.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · maximizing a discontinuous payoff]]
- **How the theory enters (method, no answers):**
  - The payoff jumps where the shares sum to one, so there is no first-order condition (M02 · kinked function). Instead split the strategy space into the three cases of the sum: equal to, below or above one (M04).
  - In each case either exhibit a profitable unilateral deviation or show that none exists, including deviations that change which case the profile falls in (C05). Collect all profiles that pass (C05 · multiplicity).
- **Trap:** differentiating a discontinuous payoff, or skipping the class of profiles whose shares overshoot the dollar; every class has to be checked for deviations.

## 5. Muñoz-Garcia Ex. 7 (Ch. 2)
<!-- ex: munoz-garcia-2-7 -->
- **Statement:** [[Listas/pratica-lecture-02#5. Muñoz-Garcia Ex. 7 (Ch. 2)|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-munoz-garcia-2-7.tex`
- **Theory used:** [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · Cournot duopoly]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|C06 · solving for the equilibrium]] · [[Listas/theory/concepts/C06-continuous-games#Strategic complements and substitutes|C06 · strategic substitutes]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07 · against monopoly and competition]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|M01 · power and sum rules]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]] · [[Listas/theory/math/M03-linear-systems#Intersection of two lines on a graph|M03 · intersection of two lines]]
- **How the theory enters (method, no answers):**
  - Write firm $i$'s profit as price times own quantity minus cost; hold the rival's quantity fixed and differentiate with respect to own quantity (M01, M02), check concavity with the second derivative, and floor the best response at zero (M02 · corner; C06).
  - The two best responses are lines; the equilibrium is their crossing, found by substituting one into the other (M03; C06 · solving). Confirm the solution lies on the interior branch and rule out corner profiles for uniqueness.
  - Then compute total output, price and profit, and compare with the monopoly and competitive benchmarks (C07).
- **Trap:** maximizing joint profit instead of own profit, or getting the coefficient on own quantity wrong because own output also moves the price.

## 6. Muñoz-Garcia Ex. 1 (Ch. 3)
<!-- ex: munoz-garcia-3-1 -->
- **Statement:** [[Listas/pratica-lecture-02#6. Muñoz-Garcia Ex. 1 (Ch. 3)|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-munoz-garcia-3-1.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|C04 · best responses]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies and expected payoffs]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10 · solving 2x2 games]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · comparing linear functions of a probability]]
- **How the theory enters (method, no answers):**
  - (a) Compare each player's two rows (columns) against both opposing strategies (C02).
  - (b)–(c) Mark best responses and read off cells with both marked (C04, C05).
  - (d) Write each action's expected payoff as a linear function of the opponent's probability (M06, C10); set the two equal and solve the linear equation, which pins down the *opponent's* mix (C10 · indifference, M03).
  - (e) The sign of the payoff difference, a linear function of the opponent's probability, gives a step-shaped best-response correspondence; draw both on the unit square and read the crossings (M04, C10 · diagrams).
- **Trap:** solving player 1's indifference for player 1's own probability, or putting $BR_1$ on the wrong axis.

## 7. Tadelis 6.1
<!-- ex: tadelis-6-1 -->
- **Statement:** [[Listas/pratica-lecture-02#7. Tadelis 6.1|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-6-1.tex`
- **Theory used:** [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies and expected payoffs]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10 · solving 2x2 games]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · comparing linear functions of a probability]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · piecewise correspondences]]
- **How the theory enters (method, no answers):**
  - For each player, write both actions' expected payoffs against the other's probability and their difference, a linear function (M06). Its sign gives the best response: pure on either side of a threshold, the whole interval at the threshold (M04; C10).
  - Draw the two step correspondences in the unit square and find every crossing by cases: above, below and at each threshold (M04, C10 · diagrams). Crossings at corners are pure equilibria, an interior crossing is mixed (C05 · multiplicity).
- **Trap:** equalizing a player's own payoffs to find his own probability; each mix comes from the *other* player's indifference.

## 8. Gibbons 1.12
<!-- ex: gibbons-1-12 -->
- **Statement:** [[Listas/pratica-lecture-02#8. Gibbons 1.12|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-gibbons-1-12.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies and expected payoffs]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10 · solving 2x2 games]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]] · [[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10 · existence]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · comparing linear functions of a probability]]
- **How the theory enters (method, no answers):**
  - Mark best responses to see whether any cell is a pure equilibrium (C05); then argue whether an equilibrium can have only one player mixing.
  - Each player's indifference condition is one linear equation in the opponent's probability (M06, M03; C10 · indifference, solving 2x2).
  - Uniqueness: write both best-response correspondences from the sign of the payoff differences and check their crossings (M04, C10 · diagrams); existence is guaranteed by Nash's theorem (C10).
- **Trap:** assigning each solved probability to the wrong player or the wrong strategy.

## 9. Tadelis 5.1
<!-- ex: tadelis-5-1 -->
- **Statement:** [[Listas/pratica-lecture-02#9. Tadelis 5.1|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-1.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · Nash and dominance/IESDS]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04 · rationalizability]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · chaining strict inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by induction|M10 · proof by induction]]
- **How the theory enters (method, no answers):**
  - Part 1 (strict dominant-strategy equilibrium): apply the defining strict inequality at the equilibrium profile for existence, and at any other profile for uniqueness (C02, C05).
  - Part 2 (unique IESDS survivor): uniqueness by taking the first round in which a component of a candidate equilibrium would be deleted; existence by a chain of dominators whose payoffs against the survivor's profile strictly rise, which must end at the survivor because the game is finite (C03, C05; M04).
  - Part 3 (unique rationalizable profile): for large rounds the only belief left is the point mass on the survivor, so the survivor is a best reply to it; conversely every Nash equilibrium stays rationalizable round by round, by induction (C04, C05; M10 · induction). Each uniqueness half argues by contradiction (M10).
- **Trap:** proving only that the profile is a Nash equilibrium and forgetting uniqueness, or assuming the dominator of a deleted strategy survives to the end.

## 10. Tadelis 5.2
<!-- ex: tadelis-5-2 -->
- **Statement:** [[Listas/pratica-lecture-02#10. Tadelis 5.2|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-2.tex`
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|C02 · dominant-strategy equilibrium]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C05-nash-equilibrium#Multiplicity coordination and Pareto ranking|C05 · multiplicity]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|M10 · constructing counterexamples]]
- **How the theory enters (method, no answers):**
  - Construct a counterexample (M10): a small game whose weak dominance comes with a tie against some opponent strategy (C02); the tie is where a second equilibrium can sit.
  - Verify the weak dominance for each player (C02, M04), then check every cell for profitable unilateral deviations, including the cell built on ties (C05).
- **Trap:** using strict inequalities everywhere, which forces uniqueness, or offering a "second equilibrium" where some deviation is strictly profitable.

## 11. Tadelis 5.3
<!-- ex: tadelis-5-3 -->
- **Statement:** [[Listas/pratica-lecture-02#11. Tadelis 5.3|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-3.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · Nash and IESDS]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · best-response correspondences]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04 · never-best responses]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M10-counting-and-proofs#Constructing counterexamples|M10 · constructing counterexamples]]
- **How the theory enters (method, no answers):**
  - (a) Every Nash equilibrium survives IESDS (C05), so the question is whether anything else survives. In a $2\times2$ game, describe everything by the best replies of each player to each opposing strategy (C04) and split into cases: some player's best reply is the same against both opposing strategies, or both players' best replies switch (M04). In the first case run IESDS (C03); in the second, count the equilibria as fixed points of the composed best replies. Check whether the statement needs a no-ties assumption.
  - (b) Build a counterexample $3\times3$ game (M10) where every strategy is the unique best reply to some opposing strategy, so none is strictly dominated, even by a mixture (C04 · never-best responses, C03 · mixed dominance), and check the matrix for pure equilibria (C05).
- **Trap:** proving (a) without stating where an assumption of no payoff ties is used, or pruning with weak dominance in (b).

## 12. Tadelis 5.8
<!-- ex: tadelis-5-8 -->
- **Statement:** [[Listas/pratica-lecture-02#12. Tadelis 5.8|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-tadelis-5-8.tex`
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|C01 · players, strategies, payoffs]] · [[Listas/theory/concepts/C07-cournot#n firms and the competitive limit|C07 · n firms and the competitive limit]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C06-continuous-games#Symmetric equilibria and n players|C06 · symmetric equilibria with n players]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07 · against monopoly and competition]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Partial derivatives|M01 · partial derivatives]] · [[Listas/theory/math/M02-optimization#Optimizing while the other choices are held fixed|M02 · others held fixed]] · [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · SOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M03-linear-systems#Many identical equations and the sum trick|M03 · sum trick]] · [[Listas/theory/math/M08-algebra-tools#Limits|M08 · limits]]
- **How the theory enters (method, no answers):**
  - (a) Players, quantity sets and profit as a function of own output and the rivals' total (C01), with the price floored at zero.
  - (b) Differentiate profit in own output holding the rivals' total fixed (M01, M02), check concavity, floor at zero (M02 · corner; C06). Rule out corner equilibria, rewrite each FOC in terms of the aggregate, note that every firm's FOC has the same right side, and sum the $n$ equations to solve for the aggregate first (M03 · sum trick; C06 · symmetric).
  - (c) Write the equilibrium price as cost plus a markup that depends on $n$ and let $n$ grow (M08 · limits); compare with the competitive benchmark (C07).
- **Trap:** imposing symmetry before differentiating, so the firm appears to move its rivals' output too.

## 13. Gibbons 1.5
<!-- ex: gibbons-1-5 -->
- **Statement:** [[Listas/pratica-lecture-02#13. Gibbons 1.5|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-gibbons-1-5.tex`
- **Theory used:** [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|C07 · Cournot duopoly]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|C07 · against monopoly (half-monopoly output)]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|C02 · Pareto and the prisoner's dilemma]] · [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|C05 · pure equilibria in a matrix]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · solving for a threshold]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|M08 · factoring a quadratic]]
- **How the theory enters (method, no answers):**
  - Normalize quantities in units of $a-c$ so profit is a simple product of own quantity and the residual margin (C07).
  - First game: compute the four profits, compare rows for strict dominance (C02), find the equilibrium (C05) and compare it with the cooperative cell (C02 · Pareto).
  - Second game: since profit depends on the rival only through its quantity, write the payoff difference between two strategies as a function of the rival's quantity; find the rival quantity where each difference changes sign (M04 · threshold); one difference, evaluated at the smallest rival quantity, factors as a product of two linear terms in the third quantity (M08 · factoring). Split on where the third quantity sits relative to that threshold and check whether some strategy becomes strictly dominated, by pure or mixed strategies (M04 · cases, C03). Then re-check the equilibrium set of the resulting $3\times3$ game cell by cell (C05).
- **Trap:** forgetting to subtract $c$ from the price, or comparing the equilibrium with monopoly profit instead of with the cooperative profile.

## 14. Gibbons 1.6
<!-- ex: gibbons-1-6 -->
- **Statement:** [[Listas/pratica-lecture-02#14. Gibbons 1.6|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-gibbons-1-6.tex`
- **Theory used:** [[Listas/theory/concepts/C07-cournot#Asymmetric costs|C07 · asymmetric costs]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|C06 · best responses from FOC]] · [[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|C06 · solving for the equilibrium]]
- **Math used:** [[Listas/theory/math/M02-optimization#First-order condition|M02 · FOC]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|M02 · corner]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|M03 · substitution]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|M04 · threshold conditions]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]]
- **How the theory enters (method, no answers):**
  - Each firm's best response is the FOC solution with its own marginal cost, floored at zero; the corner occurs when the rival's output alone pushes price to the firm's cost (M02; C06, C07).
  - Interior candidate: solve the two FOCs by substitution (M03); it is an equilibrium only when both outputs are non-negative, which is a condition on the costs (M04 · threshold).
  - For each of the two cost regimes in the statement, check the sign of the interior candidate; where it fails, try the corner profiles (one firm at its monopoly output, the other at zero) and verify the best responses there; rule out the other corner and $(0,0)$ for uniqueness (M04 · cases).
- **Trap:** reporting the interior formula when it is negative instead of switching to the corner of the best response.

## 15. Gibbons 1.7
<!-- ex: gibbons-1-7 -->
- **Statement:** [[Listas/pratica-lecture-02#15. Gibbons 1.7|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-gibbons-1-7.tex`
- **Theory used:** [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · homogeneous Bertrand]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · discontinuous payoff]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]]
- **How the theory enters (method, no answers):**
  - The payoff jumps at equal prices, so no first-order condition (M02); the proof is by deviations (C05).
  - Existence: at the candidate profile, check every deviation upward and downward (C08).
  - Uniqueness: label firms so the first has the lower price and split all other profiles into exhaustive cases by where the lower price sits relative to cost and whether prices tie (M04 · cases); in each, name a deviation and show algebraically that it pays strictly more, e.g. undercutting to a midpoint price (M04 · inequalities, C08).
- **Trap:** undercutting "by epsilon" without checking that the undercutter really gains, or missing the case of one firm at cost and the other above it.

## 16. Tadelis 6.8
<!-- ex: tadelis-6-8 -->
- **Statement:** [[Listas/pratica-lecture-02#16. Tadelis 6.8|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-tadelis-6-8.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C10-mixed-strategies#Symmetric mixed equilibria with n players|C10 · symmetric mixed equilibria with n players]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]]
- **Math used:** [[Listas/theory/math/M06-probability#Independence and joint probabilities|M06 · independence (binomial)]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|M08 · quadratic formula]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]]
- **How the theory enters (method, no answers):**
  - (a) Compute an entrant's payoff for each possible number of entrants, then classify profiles by the number of entrants and test each class for profitable deviations by an entrant and by an outsider (M04, C05).
  - (b) In a symmetric mixed equilibrium each firm must be indifferent between entering and staying out (C10). The number of *other* entrants is binomial in the common probability (M06 · independence); the expected payoff from entering is a quadratic in that probability (M06 · expectation). Set it equal to the outside payoff, solve the quadratic with the formula (M08), and keep only roots that are probabilities; check that pure symmetric profiles fail.
- **Trap:** using a binomial over all three firms instead of the other two, or discarding a root because it gives a zero expected payoff.

## 17. MWG 8.D.2
<!-- ex: mwg-8-d-2 -->
- **Statement:** [[Listas/pratica-lecture-02#17. MWG 8.D.2|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-mwg-8-d-2.tex`
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Relation to dominance and IESDS|C05 · Nash and IESDS]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · a weighted average exceeds a number only if some term does]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · chaining strict inequalities]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by contradiction|M10 · proof by contradiction]]
- **How the theory enters (method, no answers):**
  - For any strategy other than the survivor's, look at the round where it was deleted: its dominator was present and so was the opponents' surviving profile, so the dominator does strictly better against that profile (C03). If the dominator is mixed, one pure strategy in its support must already do better (M06).
  - Repeat from that strategy to build a chain whose payoffs against the survivor's profile strictly rise (M04); in a finite game it cannot cycle, so it ends at a never-deleted strategy, the survivor, contradicting that each link beats the survivor (M10 · contradiction). Hence no unilateral deviation pays (C05).
- **Trap:** proving only the converse (every Nash equilibrium survives IESDS), which leaves existence unproved.

## 18. MWG 8.C.1
<!-- ex: mwg-8-c-1 -->
- **Statement:** [[Listas/pratica-lecture-02#18. MWG 8.C.1|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-mwg-8-c-1.tex`
- **Theory used:** [[Listas/theory/concepts/C04-best-response-rationalizability#Never-best responses and rationalizability|C04 · never-best responses and rationalizability]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Beliefs and best responses|C04 · beliefs and best responses]] · [[Listas/theory/concepts/C03-iesds#The procedure|C03 · IESDS procedure]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expectation of positive differences]] · [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|M06 · beliefs as distributions]] · [[Listas/theory/math/M10-counting-and-proofs#Proof by induction|M10 · proof by induction]]
- **How the theory enters (method, no answers):**
  - Define both iterated procedures round by round (C03, C04).
  - Inclusion, by induction on rounds (M10): a strategy strictly dominated against every opponent profile in the current set is strictly worse against every belief supported on that set, since an expectation of strictly positive differences is strictly positive (M06; C03 · mixed dominance), so it is never a best response.
  - Non-emptiness: in a finite game every belief has a best reply, and that reply survives every round (C04). Combine the inclusion with non-emptiness and the hypothesis of a unique IESDS survivor.
- **Trap:** forgetting the non-emptiness step; the inclusion alone does not give equality.

## 19. MWG 8.D.3
<!-- ex: mwg-8-d-3 -->
- **Statement:** [[Listas/pratica-lecture-02#19. MWG 8.D.3|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-mwg-8-d-3.tex`
- **Theory used:** [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|C21 · first-price auction]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|C02 · strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|C02 · weak dominance]] · [[Listas/theory/concepts/C03-iesds#Dominance by mixed strategies|C03 · dominance by mixed strategies]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]] · [[Listas/theory/concepts/C08-bertrand#Asymmetric costs and discrete prices|C08 · undercutting on a grid]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff of a tie]]
- **How the theory enters (method, no answers):**
  - Payoff by cases (win, tie with probability one half, lose) (M04, M06; C21).
  - (a) To test strict dominance of a bid by any pure or mixed strategy, look for a rival bid against which both earn the same (C02, C03).
  - (b) For weak dominance, compare candidate bids case by case on the rival's bid: never worse, strictly better somewhere (C02).
  - (c) Split candidate equilibria into ties and wins. For each, check the one-unit deviations up and down, as in Bertrand on a grid (C08, C05), which turns into inequalities on the common bid or the winning bid relative to the two valuations (M04). Then ask whether the resulting set is non-empty and whether it has one element.
- **Trap:** carrying the continuous-bid intuition over to a dollar grid, or testing dominance only against low rival bids; very high rival bids, against which every bid loses, decide strictness.

## 20. Tadelis 5.12
<!-- ex: tadelis-5-12 -->
- **Statement:** [[Listas/pratica-lecture-02#20. Tadelis 5.12|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-12.tex`
- **Theory used:** [[Listas/theory/concepts/C08-bertrand#Asymmetric costs and discrete prices|C08 · asymmetric costs and discrete prices]] · [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|C08 · undercutting]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M02-optimization#Second-order condition and concavity|M02 · where a concave profit is increasing]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|M02 · maximizing on a grid]] · [[Listas/theory/math/M08-algebra-tools#Arithmetic sums and integer parts|M08 · counting grid points]]
- **How the theory enters (method, no answers):**
  - Write each firm's demand by cases (lower price, tie, higher price) and profit as margin times demand (M04; C08).
  - Lemma: compare a tie with undercutting by one cent; expand the difference and sign each term (M04).
  - Cases on the order of prices: for ties and for the high-cost firm being cheaper, exhibit a profitable deviation (C05). For the low-cost firm being cheaper, find when the high-cost firm cannot profitably match, then use that the low-cost firm's profit rises with its price in the relevant range (M02) to pin the gap between the prices; check both ends of the range (C08 · discrete prices). Count the grid points that pass (M02 · grid; M08 · counting grid points).
- **Trap:** pinning the high-cost firm's price at its cost, or treating the lowest candidate price as an equilibrium without checking the low-cost firm's deviation to a tie.

## 21. MWG 8.D.6
<!-- ex: mwg-8-d-6 -->
- **Statement:** [[Listas/pratica-lecture-02#21. MWG 8.D.6|list item]] · **Solution:** `Listas/lista-reais-lectures-01-05-solutions/sol-mwg-8-d-6.tex`
- **Theory used:** [[Listas/theory/concepts/C10-mixed-strategies#Existence of Nash equilibrium|C10 · existence]] · [[Listas/theory/concepts/C10-mixed-strategies#Best-response diagrams|C10 · best-response diagrams]] · [[Listas/theory/concepts/C10-mixed-strategies#The indifference principle|C10 · indifference principle]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|C10 · solving 2x2 games]] · [[Listas/theory/concepts/C10-mixed-strategies#Mixed strategies and expected payoffs|C10 · mixed strategies and expected payoffs]]
- **Math used:** [[Listas/theory/math/M06-probability#Expected value and linearity|M06 · expected payoff]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|M04 · sign of an affine function on the unit interval]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M03-linear-systems#One linear equation|M03 · one linear equation]]
- **How the theory enters (method, no answers):**
  - Describe each player's strategy by one probability; each player's gain from his first action over his second is an affine function of the other's probability (M06), and expected payoff is linear in own probability, so the best response is a step correspondence (C10).
  - Sign lemma: an affine function on $[0,1]$ either keeps a sign or changes sign exactly once (M04). Split into cases on player 1's gain; if it keeps a sign, pair the always-best pure action with player 2's best reply to it. Otherwise split on player 2's gain the same way; in the last case solve each indifference equation (M03) and check the two zeros form a crossing (C10 · indifference, diagrams).
- **Trap:** proving only the generic case; the interior formulas divide by numbers that can be zero, which the sign cases are there to cover.

## 22. Tadelis 5.15
<!-- ex: tadelis-5-15 -->
- **Statement:** [[Listas/pratica-lecture-02#22. Tadelis 5.15|list item]] · **Solution:** `Listas/pratica-lecture-02-solutions/sol-tadelis-5-15.tex`
- **Theory used:** [[Listas/theory/concepts/C09-hotelling#The Hotelling location game|C09 · Hotelling location game]] · [[Listas/theory/concepts/C09-hotelling#Median voter logic|C09 · median voter]] · [[Listas/theory/concepts/C04-best-response-rationalizability#Best-response correspondences|C04 · best-response correspondences]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|C05 · Nash as mutual best responses]]
- **Math used:** [[Listas/theory/math/M07-continuous-distributions#Density and cumulative distribution|M07 · CDF]] · [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|M07 · uniform distribution]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|M04 · case analysis]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|M04 · inequalities]] · [[Listas/theory/math/M08-algebra-tools#Continuity and the intermediate value theorem|M08 · continuity and IVT]]
- **How the theory enters (method, no answers):**
  - Vote shares: with two distinct platforms, the lower one gets every voter below the midpoint, a share given by the CDF at the midpoint (M07); for the uniform, the share exceeds one half exactly when the midpoint is on one side of the centre (M07 · uniform).
  - (a) Cases on own platform below, equal to or above the rival's; collect the platforms that win, which form a set, not a single point (M04; C04).
  - (b) Existence: check the candidate is in both best-response sets. Uniqueness: show that any other profile violates one of the two best-response conditions (C05, M04).
  - (c) Replace the uniform by a continuous, strictly increasing CDF, so the median exists and is unique (M08 · IVT); the same argument works with the median voter in place of the centre (C09 · median voter).
- **Trap:** closing the best-response interval (an endpoint gives a tie, not a win), or skipping the uniqueness half.
