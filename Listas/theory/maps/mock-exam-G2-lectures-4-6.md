---
tags: [theory, map]
date: 2026-12-14
---

# Theory map · mock-exam-G2-lectures-4-6

Mock exam G2 (Lectures 4–6: multistage games and bargaining; repeated games I; repeated games II: collusion and relational contracts): statements in `Prova/mock-exam-G2-lectures-4-6.tex` (PDF `Prova/mock-exam-G2-lectures-4-6.pdf`); solutions in the same `.tex` under `\solucoestrue` (PDF `Prova/mock-exam-G2-lectures-4-6-key.pdf`). Index: [[Listas/theory/00-index|theory index]].

## Question 1
<!-- ex: mock-exam-g2-q1 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 1 (a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 1
- **Theory used:** [[Listas/theory/concepts/C15-bargaining#Finite alternating offers|finite alternating offers]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#Carrot and stick in two stages|carrot and stick]] · [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|mixed equilibria]]
- **Math used:** [[Listas/theory/math/M08-algebra-tools#Linear recursions and fixed points|recursions]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]]
- **How the theory enters (method, no answers):**
  - (a) Start from the last round and offer each responder her discounted value of proposing next (C15; M08).
  - (b) List all stage-2 equilibria, the mixed one included, use the worst for the deviator as the stick (C14, C10; M04).
- **Trap:** using the pure stick only; applying unravelling with several stage equilibria.

## Question 2
<!-- ex: mock-exam-g2-q2 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 2 (T/F a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 2
- **Theory used:** [[Listas/theory/concepts/C15-bargaining#Ultimatum game|ultimatum game]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#Multistage games with observed actions|multistage games]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#The one-stage deviation principle|one-stage deviation]]
- **Math used:** [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|maximizing over a finite set]]
- **How the theory enters (method, no answers):**
  - (a) Find the responder's sequentially rational replies on the grid, including indifference at zero; then the proposer's best offer (C15; M02).
  - (b) Check one-stage deviations of a history-dependent selection of stage equilibria (C14).
- **Trap:** forgetting that the responder may reject the zero offer on a grid.

## Question 3
<!-- ex: mock-exam-g2-q3 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 3 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 3
- **Theory used:** [[Listas/theory/concepts/C15-bargaining#Infinite alternating offers|infinite alternating offers]] · [[Listas/theory/concepts/C13-commitment-stackelberg#Hold-up and specific investment|hold-up]] · [[Listas/theory/concepts/C27-value-maximization#Value maximization and quasi-linear preferences|value maximization]]
- **Math used:** [[Listas/theory/math/M03-linear-systems#Two equations by substitution|substitution]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|quotient rule]]
- **How the theory enters (method, no answers):**
  - (a) Two indifference conditions for the stationary shares (C15; M03).
  - (b) The investor maximises her share of the return minus the full cost; compare with the planner (C13; M02).
  - (c) Numbers, the other proposer order, the graph of private and social payoffs.
  - (d) Quotient-rule derivatives, limits, remedies through contracting or bargaining power (C27; M01).
- **Trap:** treating the investment as contractible; quoting Rubinstein's formula without deriving it.

## Question 4
<!-- ex: mock-exam-g2-q4 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 4 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 4
- **Theory used:** [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|social dilemmas]] · [[Listas/theory/concepts/C15-bargaining#Finite alternating offers|finite alternating offers]] · [[Listas/theory/concepts/C14-multistage-carrot-stick#Payoffs summed across stages|payoffs summed across stages]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value]]
- **How the theory enters (method, no answers):**
  - (a) Solve the two-round bargaining for a given proposer; the coin gives an expectation (C15; M06).
  - (b) Replace stage 2 by its values and check dominance column by column (C02, C14).
  - (c) Numbers and the region in the parameter plane (M04).
  - (d) Redo with infinite-horizon shares; compare thresholds and read the Pareto change.
- **Trap:** checking dominance only against a cooperating partner.

## Question 5
<!-- ex: mock-exam-g2-q5 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 5 (a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 5
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Discounted payoffs and averages|discounted averages]] · [[Listas/theory/concepts/C16-finitely-repeated#Multiple stage equilibria and rewards|multiple stage equilibria]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|periodic streams]] · [[Listas/theory/math/M08-algebra-tools#Arithmetic sums and integer parts|integer parts]]
- **How the theory enters (method, no answers):**
  - (a) Value one cycle, divide by one minus the cycle's discount, normalise (C17; M05).
  - (b) Find the last cooperative period: gain today against per-period loss times periods left (C16; M08).
- **Trap:** forgetting the normalisation; rounding the number of reward periods down.

## Question 6
<!-- ex: mock-exam-g2-q6 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 6 (T/F a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 6
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Tit-for-tat and other strategies|tit-for-tat]] · [[Listas/theory/concepts/C16-finitely-repeated#Unraveling with a unique stage equilibrium|unravelling]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|alternating streams]]
- **How the theory enters (method, no answers):**
  - (a) Write the four one-stage checks of tit-for-tat by state and intersect them (C17; M05).
  - (b) Backward induction in the finite game; grim trigger in the infinite one (C16, C17).
- **Trap:** carrying grim trigger's bound over to tit-for-tat.

## Question 7
<!-- ex: mock-exam-g2-q7 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 7 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 7
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|social dilemmas]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|present values]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]] · [[Listas/theory/math/M08-algebra-tools#Limits|limits]]
- **How the theory enters (method, no answers):**
  - (a) Stage payoffs by share; check the dilemma (C02).
  - (b) One-shot check on and off the path, solved for the share (C17; M05, M04).
  - (c) Numbers and the feasible band of shares.
  - (d) Existence condition, signs, limits in patience (M08).
- **Trap:** checking only the cooperative path.

## Question 8
<!-- ex: mock-exam-g2-q8 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 8 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 8
- **Theory used:** [[Listas/theory/concepts/C10-mixed-strategies#Solving 2x2 games|mixed equilibria]] · [[Listas/theory/concepts/C17-infinitely-repeated#Feasible and minmax payoffs|feasible and minmax payoffs]] · [[Listas/theory/concepts/C17-infinitely-repeated#Penal codes harsher than Nash reversion|harsher penal codes]] · [[Listas/theory/concepts/C17-infinitely-repeated#Folk theorem|folk theorem]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|quotient rule]]
- **How the theory enters (method, no answers):**
  - (a) Stage equilibria, minmax, feasible set (C10, C17).
  - (b) Two reversion schemes, each a stage equilibrium repeated; compare punishment values (C17; M05).
  - (c) History-independent sequences of stage equilibria are always SPE; compare averages.
  - (d) Signs of the threshold, limits, what the folk theorem adds (M01).
- **Trap:** assuming Nash reversion must use a symmetric equilibrium.

## Question 9
<!-- ex: mock-exam-g2-q9 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 9 (a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 9
- **Theory used:** [[Listas/theory/concepts/C18-collusion#Cournot collusion and punishments|Cournot collusion]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]]
- **Math used:** [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]]
- **How the theory enters (method, no answers):**
  - (a) Cartel, deviation and Cournot profits with three firms; the ratio formula (C18).
  - (b) Write the grim-trigger constraint for a symmetric output and solve the quadratic (C18; M08).
- **Trap:** using the duopoly cutoff for three firms.

## Question 10
<!-- ex: mock-exam-g2-q10 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 10 (T/F a–b) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 10
- **Theory used:** [[Listas/theory/concepts/C18-collusion#Bertrand collusion|Bertrand collusion]] · [[Listas/theory/concepts/C18-collusion#Imperfect monitoring and price wars|price wars]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]]
- **How the theory enters (method, no answers):**
  - (a) Write the collusion constraint and see which demand terms cancel (C18; M05).
  - (b) Recall why trigger-price punishments occur on the path (C18).
- **Trap:** reading price wars as evidence of cheating.

## Question 11
<!-- ex: mock-exam-g2-q11 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 11 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 11
- **Theory used:** [[Listas/theory/concepts/C19-relational-contracts#Trust games and reputation|trust and reputation]] · [[Listas/theory/concepts/C19-relational-contracts#Bonds and third-party enforcement|third-party enforcement]] · [[Listas/theory/concepts/C12-backward-induction-spe#Backward induction|backward induction]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Discount factor as patience or continuation probability|discounting with a detection probability]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]]
- **How the theory enters (method, no answers):**
  - (a) Solve the stage game backwards; compare with buy-and-high-quality (C12).
  - (b) Value honesty and a one-shot cheat with a probability of being posted; solve for the price (C19; M05, M04).
  - (c) Numbers, smallest detection probability, graph.
  - (d) Signs and limits of the premium; read ratings as information flow.
- **Trap:** assuming every cheat is detected.

## Question 12
<!-- ex: mock-exam-g2-q12 -->
- **Statement:** `Prova/mock-exam-G2-lectures-4-6.tex`, Question 12 (a–d) · **Solution:** `Prova/mock-exam-G2-lectures-4-6-key.pdf`, Question 12
- **Theory used:** [[Listas/theory/concepts/C08-bertrand#Asymmetric costs and discrete prices|Bertrand with asymmetric costs]] · [[Listas/theory/concepts/C18-collusion#Bertrand collusion|Bertrand collusion]] · [[Listas/theory/concepts/C15-bargaining#Infinite alternating offers|infinite alternating offers]]
- **Math used:** [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]] · [[Listas/theory/math/M01-derivatives#Product and quotient rules|quotient rule]]
- **How the theory enters (method, no answers):**
  - (a) Competition, monopoly and deviation profits (C08).
  - (b) Two incentive constraints bound the transfer from below and above (C18).
  - (c) Substitute the bargained transfer and solve the quadratic in the discount factor (C15; M08).
  - (d) Simplify the closed form, sign it, read the role of the split (M01).
- **Trap:** checking only the weak firm's temptation.
