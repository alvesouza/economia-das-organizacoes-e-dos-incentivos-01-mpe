---
tags: [theory, map]
date: 2026-12-14
---

# Theory map · mock-exam-G3-lectures-7-8

Mock exam G3 (Lectures 7–8: Bayesian games, adverse selection and auctions; signaling and PBE): statements in `Prova/mock-exam-G3-lectures-7-8.tex` (PDF `Prova/mock-exam-G3-lectures-7-8.pdf`); solutions in the same `.tex` under `\solucoestrue` (PDF `Prova/mock-exam-G3-lectures-7-8-key.pdf`). Index: [[Listas/theory/00-index|theory index]].

## Question 1
<!-- ex: mock-exam-g3-q1 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 1 (a–b) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 1
- **Theory used:** [[Listas/theory/concepts/C20-bayesian-games#Continuous types and threshold strategies|threshold strategies]] · [[Listas/theory/concepts/C22-adverse-selection#Unraveling with continuous quality|unravelling with continuous quality]]
- **Math used:** [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]] · [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|conditional expectations]]
- **How the theory enters (method, no answers):**
  - (a) Best response to others' threshold, then the fixed point (C20; M08).
  - (b) Supply at a price, buyers' conditional expected value, fixed point (C22; M07).
- **Trap:** using the two-player threshold; assuming full unravelling.

## Question 2
<!-- ex: mock-exam-g3-q2 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 2 (T/F a–b) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 2
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price weak dominance]] · [[Listas/theory/concepts/C21-auctions#Revenue equivalence and expected revenue|revenue equivalence]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]]
- **How the theory enters (method, no answers):**
  - (a) The case argument compares sure outcomes, so utility curvature is irrelevant (C21; M04).
  - (b) Identify which format shades and apply revenue equivalence (C21).
- **Trap:** attributing shading to the second-price format.

## Question 3
<!-- ex: mock-exam-g3-q3 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 3 (a–d) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 3
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Auction formats and private values|formats and private values]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|first-price shading]] · [[Listas/theory/concepts/C21-auctions#The bid function as a differential equation|bid function as an ODE]] · [[Listas/theory/concepts/C21-auctions#Revenue equivalence and expected revenue|revenue equivalence]]
- **Math used:** [[Listas/theory/math/M07-continuous-distributions#Order statistics|order statistics]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|integrals]] · [[Listas/theory/math/M09-multivariable-optimization#Separable differential equations|differential equations]]
- **How the theory enters (method, no answers):**
  - (a) Types, actions, payoffs; weak dominance by cases; expected second-lowest cost (C21; M07).
  - (b) Deviation payoff, first-order condition at truth, integrate with the boundary at the top cost (C21; M09, M07).
  - (c) Numbers and the graph of bid functions.
  - (d) Signs, limit in $n$; invert the first-order condition in terms of the bid distribution.
- **Trap:** guessing a linear rule without checking optimality.

## Question 4
<!-- ex: mock-exam-g3-q4 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 4 (a–d) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 4
- **Theory used:** [[Listas/theory/concepts/C22-adverse-selection#The lemons market|lemons market]] · [[Listas/theory/concepts/C24-signaling#Separating equilibria|separating equilibria]] · [[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|Pareto efficiency]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|threshold parameter]]
- **How the theory enters (method, no answers):**
  - (a) Average value below the good seller's reservation value; only lemons (C22).
  - (b) Beliefs on and off the path; the two incentive constraints with the right outside options (C24; M04).
  - (c) Numbers, least-cost warranty, surplus, graph.
  - (d) Signs, the single-crossing limit, weak Pareto comparison, intuitive criterion (C24).
- **Trap:** giving the good seller the lemon price as outside option instead of keeping the car.

## Question 5
<!-- ex: mock-exam-g3-q5 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 5 (a–b) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 5
- **Theory used:** [[Listas/theory/concepts/C24-signaling#Pooling equilibria|pooling equilibria]] · [[Listas/theory/concepts/C24-signaling#Education signaling|education signaling]] · [[Listas/theory/concepts/C23-pbe#Off-path beliefs|off-path beliefs]]
- **Math used:** [[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]]
- **How the theory enters (method, no answers):**
  - (a) Check each candidate profile: firm's reply given Bayes beliefs, types' deviations, off-path beliefs (C24, C23; M06).
  - (b) Pooling wage, pessimistic deviation wage, the low type's constraint binds (C24).
- **Trap:** using the high type's constraint for pooling.

## Question 6
<!-- ex: mock-exam-g3-q6 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 6 (T/F a–b) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 6
- **Theory used:** [[Listas/theory/concepts/C23-pbe#Off-path beliefs|off-path beliefs]] · [[Listas/theory/concepts/C23-pbe#Bayes consistency on the path|Bayes consistency]] · [[Listas/theory/concepts/C23-pbe#Sequential rationality|sequential rationality]]
- **Math used:** [[Listas/theory/math/M06-probability#Conditional probability|conditional probability]]
- **How the theory enters (method, no answers):**
  - (a) Identify the education levels nobody chooses and what beliefs there must do (C23).
  - (b) With every set reached, Bayes pins all beliefs and BNE optimality covers every set (C23; M06).
- **Trap:** forgetting the continuum of unused messages.

## Question 7
<!-- ex: mock-exam-g3-q7 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 7 (a–d) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 7
- **Theory used:** [[Listas/theory/concepts/C24-signaling#Education signaling|education signaling]] · [[Listas/theory/concepts/C24-signaling#Separating equilibria|separating equilibria]] · [[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]]
- **Math used:** [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]] · [[Listas/theory/math/M01-derivatives#Chain rule|chain rule]]
- **How the theory enters (method, no answers):**
  - (a) Complete-information optimum; single crossing via the marginal rate of substitution (M02).
  - (b) Low type undistorted; solve the low type's indifference for the mimicking threshold; high type's constrained optimum; check her constraint (C24; M08).
  - (c) Numbers and the $(e,w)$ graph.
  - (d) Distortion condition, signs, limits, selection and welfare (M01).
- **Trap:** distorting the low type; ignoring the productive part of education.

## Question 8
<!-- ex: mock-exam-g3-q8 -->
- **Statement:** `Prova/mock-exam-G3-lectures-7-8.tex`, Question 8 (a–d) · **Solution:** `Prova/mock-exam-G3-lectures-7-8-key.pdf`, Question 8
- **Theory used:** [[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|type-contingent strategies]] · [[Listas/theory/concepts/C23-pbe#Why subgame perfection is not enough|why SPE is not enough]] · [[Listas/theory/concepts/C24-signaling#Intuitive criterion|intuitive criterion]] · [[Listas/theory/concepts/C12-backward-induction-spe#Nash equilibria with non-credible threats|non-credible threats]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|comparing linear functions of a probability]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value]]
- **How the theory enters (method, no answers):**
  - (a) Expected payoffs of each type-contingent strategy against each reply (C20; M06).
  - (b) Incumbent's reply as a function of the belief; check every candidate profile (C23; M04).
  - (c) Equilibrium dominance for each type; compare with the complete-information outcome; graph (C24, C12).
  - (d) General threshold, signs, when the bad equilibrium disappears, Pareto comparison.
- **Trap:** keeping a fight threat that is optimal only under unreasonable beliefs.
