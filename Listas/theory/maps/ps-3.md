---
tags: [theory, map]
date: 2026-12-05
---

# Theory map · ps-3

The 12 questions of the course Problem Set 3 (Part 1, "Jogos repetidos", Tadelis Ch. 10; Part 2, "Jogos bayesianos e leilões", Tadelis Ch. 12–13), statements in `Listas/PS_3.pdf` (Portuguese), worked solutions in `Listas/PS3 (Solutions).pdf` (no worked solution for question 11). Index: [[Listas/theory/00-index|theory index]].

## Question 1
<!-- ex: ps3-q1 -->
- **Statement:** `Listas/PS_3.pdf`, question 1 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 1
- **Theory used:** [[Listas/theory/concepts/C05-nash-equilibrium#Finding pure equilibria in a matrix|pure equilibria in a matrix]] · [[Listas/theory/concepts/C17-infinitely-repeated#Discounted payoffs and averages|discounted payoffs]] · [[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|histories and strategies]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|mutual best responses]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|present value]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequality rules]]
- **How the theory enters (method, no answers):**
  - a) Mark each player's best replies in the $2\times2$ matrix and read off the mutual best replies (C05).
  - b) Against "always $m$", "always $M$" yields a constant stream; its present value is an infinite geometric sum (M05; C17 · Discounted payoffs).
  - c) One period of $F$, then $M$ forever: today's payoff plus $\delta$ times the geometric sum (M05 · Present value).
  - d) An SPE needs no profitable one-shot deviation after any history (C17 · One-shot deviation check); compare (b) with (c) and simplify the inequality, keeping track of the sign of $1-\delta$ (M04). One history with a profitable deviation is enough to rule the profile out.
  - e) "Stage equilibrium after every history" is history-independent, so the continuation after a deviation equals the continuation after conforming; the comparison reduces to today's stage payoffs, settled by the best-reply property (C17 · Histories and strategies; C05 · Mutual best responses).
- **Trap:** reading mutual cooperation as an SPE because it is better for both; a history-independent strategy carries no punishment, so nothing deters the one-shot gain.

## Question 2
<!-- ex: ps3-q2 -->
- **Statement:** `Listas/PS_3.pdf`, question 2 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 2
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Tit-for-tat and other strategies|tit-for-tat]] · [[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|histories and strategies]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|alternating and delayed streams]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequality rules]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|quadratic inequalities]]
- **How the theory enters (method, no answers):**
  - a) Read $s_i(h)$: cooperate at the empty history, otherwise copy the rival's last action (C17 · Tit-for-tat).
  - b) On-path history: the prescribed action and the constant stream it produces when both follow the strategy (M05 · Infinite sum).
  - c) Deviate once, then return to the strategy: trace the play the two strategies generate (the rival retaliates one period while you have already returned) and discount it (M05 · Delayed streams).
  - d) History in which only player 2 deviated: the strategy prescribes retaliation, and two tit-for-tat players then alternate; value the two-period cycle (M05 · Alternating streams).
  - e) At the same history, deviate by forgiving instead, then follow the strategy: the play returns to mutual cooperation (M05).
  - f) Each history class gives one inequality (c against b, e against d); simplify each (M04), one of them a quadratic in $\delta$ (M08 · Quadratic inequalities and factoring), and intersect the two sets. The one-shot deviation principle justifies checking only single deviations, and every history falls into one of the classes already checked (C17 · One-shot deviation check, Histories and strategies).
- **Trap:** checking only the on-path history; tit-for-tat must also be optimal after the rival's deviation, where it asks a player to punish and be punished in turn.

## Question 3
<!-- ex: ps3-q3 -->
- **Statement:** `Listas/PS_3.pdf`, question 3 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 3
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Tit-for-tat and other strategies|length-T punishments]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger (benchmark)]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|present value]] · [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|delayed streams]] · [[Listas/theory/math/M05-geometric-series#Finite geometric sum|finite geometric sum]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequality rules]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|factoring out a known root]] · [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]]
- **How the theory enters (method, no answers):**
  - (a) $T=1$: on-path stream against the deviation stream (gain today, one period of $(F,f)$, then cooperation resumes) as present values (M05); multiply by $1-\delta>0$, factor and solve for $\delta$ (M04; M08 · Quadratic inequalities and factoring; C17 · One-shot deviation check). Off-path histories need no separate check: the punishment is a stage equilibrium and a deviation only restarts it.
  - (b) $T=2$: the same steps give a cubic with the root $\delta=1$; divide it out and solve the remaining quadratic, keeping the root in $(0,1)$ (M08 · Factoring, Quadratic formula).
  - (c) The deviator's loss is a finite geometric sum of length $T$ of per-period losses (M05 · Finite sum), larger for a longer punishment; compare the thresholds and relate them to grim trigger (C17 · Critical discount factor).
- **Trap:** writing the deviation stream as if punishment lasted forever, or forgetting that cooperation resumes after $T$ periods.

## Question 4
<!-- ex: ps3-q4 -->
- **Statement:** `Listas/PS_3.pdf`, question 4 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 4
- **Theory used:** [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|Cournot duopoly]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|best responses from FOCs]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|joint-profit benchmark]] · [[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|strategies as maps from histories]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C18-collusion#Cournot collusion and punishments|Cournot collusion]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|power and sum rules]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric guess]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Present value of payoff streams|present value]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]]
- **How the theory enters (method, no answers):**
  - a) i) Each firm's profit is quadratic in its own quantity: FOC, best response, symmetric guess (C07; C06; M01, M02, M03). ii) Maximise joint profit in total output with one FOC and split equally (C07 · Joint-profit benchmark; M02).
  - b) Write $s_i(h)$ as a map: the collusive quantity at the empty history and at every history of mutual collusion, the Cournot quantity after any other history (C17 · Histories and strategies, Grim trigger).
  - c) Off the path the rival plays Cournot forever whatever happens, and Cournot is a best reply to Cournot, so a deviation changes only today's payoff and lowers it, for every $\delta$ (C17 · One-shot deviation check).
  - d) On the path the best deviation is the best response of (a) evaluated at the rival's collusive quantity (C06); the deviation stream is the deviation profit then Cournot profit forever (M05); compare it with the collusive stream and solve for $\delta$ (M04; C18; C17 · Critical discount factor).
- **Trap:** using the Cournot quantity as the deviation instead of the best response to the rival's collusive quantity.

## Question 5
<!-- ex: ps3-q5 -->
- **Statement:** `Listas/PS_3.pdf`, question 5 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 5
- **Theory used:** [[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|strategies as maps from histories]] · [[Listas/theory/concepts/C17-infinitely-repeated#Tit-for-tat and other strategies|one-period punishments]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C18-collusion#Cournot collusion and punishments|Cournot collusion and punishments]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]]
- **Math used:** [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|delayed streams]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequality rules]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]]
- **How the theory enters (method, no answers):**
  - a) Rewrite the map of 4b so the Cournot quantity is prescribed only in the period right after a deviation, collusion otherwise (C17 · Histories and strategies, Tit-for-tat and other strategies).
  - b) On the path, the conforming and deviating streams coincide from the second period after the deviation, so only two periods enter the comparison (M05 · Delayed streams); solve the linear inequality for $\delta$ and check whether the solution lies inside $(0,1)$ (M04; C17 · One-shot deviation check).
  - c) Compare with question 4: a one-period punishment costs the deviator one period of the collusion-minus-Cournot gap instead of an infinite stream of it (C18 · Cournot collusion and punishments; C17 · Critical discount factor).
- **Trap:** reporting a "threshold" without checking that it is an admissible discount factor.

## Question 6
<!-- ex: ps3-q6 -->
- **Statement:** `Listas/PS_3.pdf`, question 6 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 6
- **Theory used:** [[Listas/theory/concepts/C07-cournot#Asymmetric costs|asymmetric costs]] · [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|best responses from FOCs]] · [[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|solving for the equilibrium]] · [[Listas/theory/concepts/C07-cournot#Cournot against monopoly and competition|joint-profit benchmark]] · [[Listas/theory/concepts/C18-collusion#Cournot collusion and punishments|Cournot collusion]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Power constant and sum rules|power and sum rules]] · [[Listas/theory/math/M01-derivatives#Partial derivatives|partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|two equations by substitution]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]] · [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|combining inequalities]]
- **How the theory enters (method, no answers):**
  - a) Each firm's FOC, with its own quadratic cost, gives a linear best response (M01, M02; C06); the two lines are not symmetric, so solve the $2\times2$ system by substitution (M03; C07 · Asymmetric costs). Joint maximisation: set both partial derivatives of total profit to zero (M01 · Partial derivatives) and solve the second linear system (M03); evaluate each firm's profit at both solutions (C07 · Joint-profit benchmark).
  - b) Firm 1's best deviation is its best response evaluated at firm 2's collusive quantity; the stream is deviation profit then Cournot profit forever; compare it with the collusive stream (M05) and solve for firm 1's $\delta$ (M04; C17; C18).
  - c) The same for firm 2, with its own best response and profits.
  - d) With a single, institutionally given $\delta$, both firms' conditions must hold at once; intersect the two sets (M04).
- **Trap:** assuming one common threshold: with different costs each firm has its own deviation gain and its own condition.

## Question 7
<!-- ex: ps3-q7 -->
- **Statement:** `Listas/PS_3.pdf`, question 7 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 7
- **Theory used:** [[Listas/theory/concepts/C01-normal-form-games#Players strategies and payoffs|players, strategies and payoffs]] · [[Listas/theory/concepts/C01-normal-form-games#Building payoff functions from a story|building payoff functions]] · [[Listas/theory/concepts/C08-bertrand#Homogeneous goods and undercutting|homogeneous Bertrand and undercutting]] · [[Listas/theory/concepts/C05-nash-equilibrium#Definition as mutual best responses|mutual best responses]] · [[Listas/theory/concepts/C17-infinitely-repeated#Histories and strategies|strategies as maps from histories]] · [[Listas/theory/concepts/C18-collusion#Bertrand collusion|Bertrand collusion]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C17-infinitely-repeated#Tit-for-tat and other strategies|finite-length punishments]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|piecewise payoffs and case analysis]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M02-optimization#Maximizing over a finite set or a kinked function|maximising a discontinuous payoff (undercutting by ε)]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M05-geometric-series#Alternating and delayed streams|delayed streams]] · [[Listas/theory/math/M08-algebra-tools#Limits|limit as ε → 0]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]] · [[Listas/theory/math/M08-algebra-tools#Quadratic inequalities and factoring|factoring a cubic]] · [[Listas/theory/math/M08-algebra-tools#Quadratic equations and the quadratic formula|quadratic formula]]
- **How the theory enters (method, no answers):**
  - a) Players, price sets $p_i\ge0$, and a piecewise payoff (lower price takes the market, ties split it) (C01; M04 · Case analysis). Equilibria: check profitable deviations case by case for every candidate pair, including the undercutting deviation (C08; C05).
  - b) The monopoly price from the FOC of $(200-p)p$ (M02); write $s_i(h)$: monopoly price at the empty history and after every collusive history, the static Bertrand price otherwise (C17 · Histories and strategies; C18 · Bertrand collusion).
  - c) Off the path the stage equilibrium is played forever, so there is no gain (C17 · One-shot deviation check). On the path the best deviation undercuts by $\varepsilon$ and takes the whole market; take the limit $\varepsilon\to0$ (M02 · Discontinuous payoff; M08 · Limits), compare streams (M05) and solve for $\delta$ (M04; C17 · Grim trigger).
  - d) A two-period punishment: the deviation stream is the undercut profit, two periods of zero profit, then the collusive share again (M05 · Delayed streams); the inequality is a cubic with the root $\delta=1$; factor it and solve the quadratic (M08 · Quadratic inequalities and factoring, Quadratic formula); compare with (c) (C17 · Tit-for-tat and other strategies).
- **Trap:** valuing the deviation as matching the monopoly price, which only splits the market; the deviation undercuts and is a limit as $\varepsilon\to0$.

## Question 8
<!-- ex: ps3-q8 -->
- **Statement:** `Listas/PS_3.pdf`, question 8 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 8
- **Theory used:** [[Listas/theory/concepts/C06-continuous-games#Best-response functions from first-order conditions|best responses from FOCs]] · [[Listas/theory/concepts/C06-continuous-games#Solving for the equilibrium|solving for the equilibrium]] · [[Listas/theory/concepts/C02-dominance#Pareto efficiency and social dilemmas|binding agreement (joint optimum)]] · [[Listas/theory/concepts/C17-infinitely-repeated#Grim trigger|grim trigger]] · [[Listas/theory/concepts/C17-infinitely-repeated#One-shot deviation check|one-shot deviation check]] · [[Listas/theory/concepts/C17-infinitely-repeated#The critical discount factor|critical discount factor]]
- **Math used:** [[Listas/theory/math/M01-derivatives#Partial derivatives|partial derivatives]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M02-optimization#Corner solutions and non-negativity|corner solutions (action caps)]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric guess]] · [[Listas/theory/math/M05-geometric-series#Infinite geometric sum|infinite geometric sum]] · [[Listas/theory/math/M04-inequalities#Solving for a threshold parameter|solving for a threshold]]
- **How the theory enters (method, no answers):**
  - (a) Recall the stage equilibrium: FOC in own campaigning, best response, symmetric fixed point (C06; M01, M02, M03); evaluate its payoff, which is the punishment payoff.
  - (b) Maximise $u_1+u_2$ over the non-negative action set; written as a sum of non-positive terms the maximiser is read off at a corner (M02 · Corner solutions; C02).
  - (c) Grim trigger toward (b): the best deviation is the best response at the partner's agreed level, followed by the stage-Nash payoff forever (M05); solve the inequality for $\delta$ (C17; M04).
  - (d) With $a_i\in[0,\tfrac12]$ the best response hits the cap, so it is a corner solution (M02) and the stage equilibrium, and therefore the punishment payoff, changes; check that the deviation is still feasible and redo (c). To judge the policy, weigh the one-shot effect of the cap against its effect on the sustainable range of $\delta$ (C17 · Critical discount factor).
- **Trap:** keeping the old punishment payoff after the cap, or judging the policy by the one-shot equilibrium alone.

## Question 9
<!-- ex: ps3-q9 -->
- **Statement:** `Listas/PS_3.pdf`, question 9 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 9
- **Theory used:** [[Listas/theory/concepts/C20-bayesian-games#Types priors and the Harsanyi transformation|types, priors, Harsanyi]] · [[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|type-contingent strategies]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]] · [[Listas/theory/concepts/C20-bayesian-games#Cournot with private information|Cournot with private information]] · [[Listas/theory/concepts/C07-cournot#The Cournot duopoly|Cournot duopoly]]
- **Math used:** [[Listas/theory/math/M06-probability#Independence and joint probabilities|independence]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value and linearity]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M03-linear-systems#Symmetric systems and the symmetric guess|symmetric guess]] · [[Listas/theory/math/M03-linear-systems#Two equations by substitution|two equations by substitution]]
- **How the theory enters (method, no answers):**
  - (single question) Treat each (firm, cost type) pair as a player choosing a quantity (C20 · Harsanyi, Type-contingent strategies). With independent types, a type's expected profit puts the rival's *expected* quantity $\mu q_{jL}+(1-\mu)q_{jH}$ in the price, by linearity of expectation (M06). The FOC of each type gives four linear best responses (M02; C20 · Cournot with private information); the symmetric guess across firms ($q_{1t}=q_{2t}$) reduces them to two equations in $q_L,q_H$, solved by substitution (M03); check that each type is best-responding (C20 · Bayesian Nash equilibrium) and compare with complete-information Cournot (C07).
- **Trap:** letting a type's quantity depend on the rival's realised cost, or plugging in the rival's average cost instead of the rival's expected quantity.

## Question 10
<!-- ex: ps3-q10 -->
- **Statement:** `Listas/PS_3.pdf`, question 10 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 10
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Auction formats and private values|auction formats and private values]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]] · [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price auction and weak dominance]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|first-price auction]]
- **Math used:** [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]]
- **How the theory enters (method, no answers):**
  - Second-price: fix an overbid $b'>v_i$ and compare it with $b=v_i$ in every case of the highest rival bid $m$: above $b'$, equal to $b'$, strictly between $v_i$ and $b'$, equal to $v_i$, below $v_i$, with ties split (M04 · Case analysis). Weak dominance needs "at least as good" in every case and "strictly better" in at least one (C02 · Weak dominance; C21 · Second-price auction).
  - First-price: redo the case comparison with the winner paying his own bid (C21 · First-price auction).
- **Trap:** skipping the case $v_i<m<b'$, where the overbid wins at a loss, or forgetting that weak dominance requires one strict case.

## Question 11
<!-- ex: ps3-q11 -->
- **Statement:** `Listas/PS_3.pdf`, question 11 · **Solution:** none; `Listas/PS3 (Solutions).pdf` goes from question 10 to question 12
- **Theory used:** [[Listas/theory/concepts/C21-auctions#Auction formats and private values|independent private values]] · [[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|bidding functions]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|symmetric Bayesian Nash equilibrium]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|first-price auction and bid shading]] · [[Listas/theory/concepts/C21-auctions#The bid function as a differential equation|the bid function as a differential equation]] · [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price auction]] · [[Listas/theory/concepts/C21-auctions#Revenue equivalence and expected revenue|expected revenue]]
- **Math used:** [[Listas/theory/math/M07-continuous-distributions#The uniform distribution|uniform distribution]] · [[Listas/theory/math/M07-continuous-distributions#Density and cumulative distribution|density and CDF]] · [[Listas/theory/math/M07-continuous-distributions#Probability that one draw beats the others|probability that one draw beats another]] · [[Listas/theory/math/M01-derivatives#Chain rule|chain rule (derivative of an inverse)]] · [[Listas/theory/math/M02-optimization#First-order condition|first-order condition]] · [[Listas/theory/math/M09-multivariable-optimization#Separable differential equations|differential equations]] · [[Listas/theory/math/M07-continuous-distributions#Order statistics|order statistics]] · [[Listas/theory/math/M07-continuous-distributions#Expectations and conditional expectations|expectations]] · [[Listas/theory/math/M07-continuous-distributions#Integrals from scratch|integrals]]
- **How the theory enters (method, no answers):**
  - a) If the rival bids $\sigma(\theta_j)$ with $\sigma$ increasing, a bid $b$ wins iff $\theta_j<\sigma^{-1}(b)$, which has probability $F(\sigma^{-1}(b))$ (M07 · Uniform, CDF, One draw beats another); ties have probability zero. The expected payoff is $(\theta_i-b)$ times that probability; differentiate in $b$, using the derivative of the inverse function (M01 · Chain rule; M02 · FOC). Impose $b=\sigma(\theta_i)$ (symmetric equilibrium, C20) to get a differential equation in $\sigma$, and solve it with the boundary condition at the lowest type (C21 · The bid function as a differential equation; M09 · Differential equations).
  - b) Apply the weak-dominance result of question 10: bidding one's value (C21 · Second-price auction).
  - c) Revenue: in the first-price auction, the expected highest bid; in the second-price auction, the expected second-highest value; get them from the distribution of the maximum and minimum of two independent uniforms (M07 · Order statistics) and integrate (M07 · Expectations, Integrals; C21 · Revenue equivalence).
- **Trap:** differentiating with respect to the type instead of the bid, or writing the win probability as $F(b)$ instead of $F(\sigma^{-1}(b))$.

## Question 12
<!-- ex: ps3-q12 -->
- **Statement:** `Listas/PS_3.pdf`, question 12 · **Solution:** `Listas/PS3 (Solutions).pdf`, question 12
- **Theory used:** [[Listas/theory/concepts/C20-bayesian-games#Types priors and the Harsanyi transformation|signals as types]] · [[Listas/theory/concepts/C21-auctions#Common values and the winners curse|common values and the winner's curse]] · [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price payment rule]] · [[Listas/theory/concepts/C20-bayesian-games#Type-contingent strategies|type-contingent bids]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]]
- **Math used:** [[Listas/theory/math/M06-probability#Probability distributions over finite outcomes|finite distributions]] · [[Listas/theory/math/M06-probability#Independence and joint probabilities|joint probabilities (correlated signals)]] · [[Listas/theory/math/M06-probability#Conditional probability|conditional probability]] · [[Listas/theory/math/M06-probability#Bayes' rule|Bayes' rule]] · [[Listas/theory/math/M06-probability#Expected value and linearity|expected value]] · [[Listas/theory/math/M04-inequalities#Case analysis and piecewise functions|case analysis]]
- **How the theory enters (method, no answers):**
  - a) Build the joint distribution of $(v,\theta_i)$ from the prior and the signal rule; get $P(\theta_i)$ by total probability, then $P(v\mid\theta_i)$ by Bayes' rule (M06), and the conditional expectation.
  - b) Under "bid $E[v\mid\theta_i]$": for each own signal compute $P(\theta_j\mid\theta_i)$ (the signals are correlated through $v$), then in each case who wins or ties, the price paid (the other bid), and the true $v$ implied by both signals (M06 · Conditional probability; C21 · Second-price rule; M04 · Case analysis); average with those probabilities (M06 · Expected value).
  - c) Read the sign of (b) through the event of winning: winning tells a bidder that the rival's signal was low (C21 · Winner's curse).
  - d) Propose type-contingent bids equal to $E[v\mid\theta_i,\text{win or tie}]$, computed with probabilities conditional on that event (M06 · Bayes' rule); then check, type by type and case by case over the rival's type, that no other bid raises expected payoff (C20 · Bayesian Nash equilibrium; M04).
- **Trap:** treating the two signals as independent, or bidding $E[v\mid\theta_i]$ without conditioning on the event of winning.
