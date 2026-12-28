---
tags: [theory, index, lists]
date: 2026-12-05
---

# Theory behind the lists · index

These notes explain **the theory the solutions use**, derived step by step down to basic
calculus. They contain **no solutions**: the solutions stay in the `*-solutions.pdf` files. Read
them in one of two directions:

- **From a question:** open the list's map in [`maps/`](#maps). Each question has a block naming the
  notes and sections it uses and, part by part, how that theory enters the solution (the method,
  never the result). The practice lists (`Listas/pratica-lecture-NN.md`) also carry a "Theory used"
  line under each item.
- **From a concept:** open a note in [`concepts/`](#concepts) or [`math/`](#math). Its last section,
  "Used in", lists every question that uses each of its sections.

Each concept note derives its results with every algebra and calculus step written out, and cites
the math note behind each step, so a step you do not follow sends you to a note that builds it from
the definition. The illustrations in the notes are generic models, never a list exercise.

The lecture notes in `Notas/LNN/` remain the course-order presentation; these notes are the
technique-order toolkit for solving, and link to the lecture notes where they overlap.

Rebuild the links after any map or note edit: `python Listas/theory/build_theory_links.py`
(`--check` only verifies).

## Catalog

The headings below are the contract between notes and maps: every note uses exactly these
section headings (`##`), maps link to them as `[[Listas/theory/<folder>/<note>#<Heading>|label]]`,
and the build script fails on a link to a heading that does not exist. Every note ends with a
`## Used in` section, filled by the script.

### Math

#### math/M01-derivatives | Derivatives from scratch
- The derivative as a slope
- Power constant and sum rules
- Product and quotient rules
- Chain rule
- Partial derivatives

#### math/M02-optimization | Maximizing a function of one variable
- First-order condition
- Second-order condition and concavity
- Corner solutions and non-negativity
- Maximizing over a finite set or a kinked function
- Optimizing while the other choices are held fixed

#### math/M03-linear-systems | Solving linear equations and systems
- One linear equation
- Two equations by substitution
- Symmetric systems and the symmetric guess
- Many identical equations and the sum trick
- Intersection of two lines on a graph

#### math/M04-inequalities | Inequalities, thresholds and cases
- Rules for manipulating inequalities
- Solving for a threshold parameter
- Case analysis and piecewise functions
- Comparing linear functions of a probability

#### math/M05-geometric-series | Geometric series and discounting
- Finite geometric sum
- Infinite geometric sum
- Present value of payoff streams
- Discount factor as patience or continuation probability
- Alternating and delayed streams

#### math/M06-probability | Probability, expected value and Bayes' rule
- Probability distributions over finite outcomes
- Expected value and linearity
- Independence and joint probabilities
- Conditional probability
- Bayes' rule
- Expected utility and risk attitudes

#### math/M07-continuous-distributions | Continuous distributions, integrals and order statistics
- Density and cumulative distribution
- Integrals from scratch
- The uniform distribution
- Expectations and conditional expectations
- Probability that one draw beats the others
- Differentiating an integral
- Order statistics

#### math/M08-algebra-tools | Quadratics, logarithms, limits and recursions
- Quadratic equations and the quadratic formula
- Quadratic inequalities and factoring
- Exponentials and logarithms
- Limits
- Linear recursions and fixed points
- Arithmetic sums and integer parts
- Continuity and the intermediate value theorem
- Matching coefficients

#### math/M09-multivariable-optimization | Several variables, comparative statics and the envelope theorem
- Several first-order conditions at once
- Second-order conditions with the Hessian
- Lagrange multipliers
- Implicit differentiation and comparative statics
- Envelope theorem
- Monotone transformations and increasing differences
- Separable differential equations

#### math/M10-counting-and-proofs | Counting and proof techniques
- Counting with the multiplication principle
- Proof by contradiction
- Proof by induction
- Constructing counterexamples

### Concepts

#### concepts/C01-normal-form-games | Normal-form games
- Players strategies and payoffs
- Building payoff functions from a story
- Matrix representation
- Common knowledge and rationality
- Evaluating solution concepts
- Zero-sum games and minimax
- Other-regarding preferences

#### concepts/C02-dominance | Strict and weak dominance
- Strict dominance
- Weak dominance
- Dominant-strategy equilibrium
- Pareto efficiency and social dilemmas

#### concepts/C03-iesds | Iterated elimination of strictly dominated strategies
- The procedure
- Order independence and weak elimination
- IESDS in continuous games
- Dominance by mixed strategies

#### concepts/C04-best-response-rationalizability | Beliefs, best responses and rationalizability
- Beliefs and best responses
- Best-response correspondences
- Never-best responses and rationalizability

#### concepts/C05-nash-equilibrium | Nash equilibrium in finite games
- Definition as mutual best responses
- Finding pure equilibria in a matrix
- Multiplicity coordination and Pareto ranking
- Relation to dominance and IESDS

#### concepts/C06-continuous-games | Nash equilibrium in continuous games
- Best-response functions from first-order conditions
- Solving for the equilibrium
- Symmetric equilibria and n players
- Strategic complements and substitutes
- Public goods and the commons

#### concepts/C07-cournot | Cournot quantity competition
- The Cournot duopoly
- n firms and the competitive limit
- Asymmetric costs
- Cournot against monopoly and competition

#### concepts/C08-bertrand | Bertrand price competition
- Homogeneous goods and undercutting
- Asymmetric costs and discrete prices
- Differentiated products

#### concepts/C09-hotelling | Spatial competition and the median
- The Hotelling location game
- Median voter logic
- Discrete locations and more players

#### concepts/C10-mixed-strategies | Mixed strategies and the indifference principle
- Mixed strategies and expected payoffs
- The indifference principle
- Solving 2x2 games
- Larger games and supports
- Symmetric mixed equilibria with n players
- Best-response diagrams
- Existence of Nash equilibrium

#### concepts/C11-extensive-form | Extensive-form games and strategies
- Game trees and information sets
- Perfect and imperfect information
- Strategies as complete contingent plans
- From tree to normal form
- Behavioral strategies and perfect recall

#### concepts/C12-backward-induction-spe | Backward induction and subgame perfection
- Backward induction
- Subgames
- Subgame-perfect equilibrium
- Nash equilibria with non-credible threats
- Continuous actions in sequential games
- Existence of an optimum and tie-breaking

#### concepts/C13-commitment-stackelberg | Commitment, Stackelberg and entry deterrence
- Stackelberg leadership
- First-mover advantage and disadvantage
- Entry deterrence and credible commitment
- Time inconsistency and tying hands
- Hold-up and specific investment
- Limit pricing

#### concepts/C14-multistage-carrot-stick | Multistage games and the one-stage deviation principle
- Multistage games with observed actions
- The one-stage deviation principle
- Carrot and stick in two stages
- Payoffs summed across stages

#### concepts/C15-bargaining | Bargaining
- Ultimatum game
- Finite alternating offers
- Infinite alternating offers
- Outside options and bargaining power
- Nash bargaining solution
- Multilateral bargaining

#### concepts/C16-finitely-repeated | Finitely repeated games
- Unraveling with a unique stage equilibrium
- Multiple stage equilibria and rewards
- Reputation and finite horizons

#### concepts/C17-infinitely-repeated | Infinitely repeated games and trigger strategies
- Discounted payoffs and averages
- Histories and strategies
- Grim trigger
- The critical discount factor
- One-shot deviation check
- Tit-for-tat and other strategies
- Folk theorem
- Probability of continuation
- Feasible and minmax payoffs
- Penal codes harsher than Nash reversion

#### concepts/C18-collusion | Collusion and cartel stability
- The cartel as a repeated prisoners dilemma
- Bertrand collusion
- Cournot collusion and punishments
- Number of firms demand and monitoring
- Imperfect monitoring and price wars
- Multimarket contact

#### concepts/C19-relational-contracts | Relational contracts, reputation and efficiency wages
- Trust games and reputation
- Efficiency wages and the no-shirking condition
- Relational contracts
- Bonds and third-party enforcement
- Tournaments and relative performance pay

#### concepts/C20-bayesian-games | Bayesian games and Bayesian Nash equilibrium
- Types priors and the Harsanyi transformation
- Type-contingent strategies
- Bayesian Nash equilibrium
- Continuous types and threshold strategies
- Cournot with private information
- Purification of mixed strategies
- Pivotal voting and the swing voters curse

#### concepts/C21-auctions | Auctions
- Auction formats and private values
- Second-price auction and weak dominance
- First-price auction and bid shading
- All-pay and other formats
- Revenue equivalence and expected revenue
- Common values and the winners curse
- Reserve prices
- Double auctions and bilateral trade
- The bid function as a differential equation

#### concepts/C22-adverse-selection | Adverse selection and market unraveling
- Hidden information
- The lemons market
- Unraveling with continuous quality
- Remedies for adverse selection
- Competitive equilibrium with adverse selection

#### concepts/C23-pbe | Perfect Bayesian equilibrium
- Beliefs at information sets
- Sequential rationality
- Bayes consistency on the path
- Off-path beliefs
- Why subgame perfection is not enough
- Sequential equilibrium

#### concepts/C24-signaling | Signaling games
- Senders receivers and messages
- Matrix form of a signaling game
- Separating equilibria
- Pooling equilibria
- Semi-separating equilibria
- Education signaling
- Intuitive criterion
- Dominated messages

#### concepts/C25-screening | Screening and price discrimination
- Screening versus signaling
- Participation constraints
- Incentive-compatibility constraints
- Which constraints bind
- Versioning quality and two-part tariffs
- Excluding the low type

#### concepts/C26-mechanism-design | Mechanism design
- Mechanisms and the revelation principle
- Truthful implementation
- VCG and the pivot mechanism
- Budget balance and impossibility

#### concepts/C27-value-maximization | Value maximization, efficiency and the Coase theorem
- Value maximization and quasi-linear preferences
- The Coase theorem
- Wealth effects and willingness to pay versus accept
- Complementarities in organizational design

#### concepts/C28-monopoly-and-surplus | Monopoly pricing, price discrimination and surplus
- Monopoly pricing
- Consumer producer and total surplus
- Third-degree price discrimination

## Maps

One file per list in `maps/`. Written from the list statements and their worked solutions:

| Map | List | Solutions |
|---|---|---|
| [[Listas/theory/maps/pratica-lecture-01\|pratica-lecture-01]] … [[Listas/theory/maps/pratica-lecture-09\|pratica-lecture-09]] | `Listas/pratica-lecture-NN.md` | `Listas/pratica-lecture-NN-solutions.pdf` |
| [[Listas/theory/maps/ps-1\|ps-1]] … [[Listas/theory/maps/ps-4\|ps-4]] | `Listas/PS_N.pdf` (course problem sets) | `Listas/PS 1 - Resolução (1).pdf`, `PS_2 (Solutions).pdf`, `PS3 (Solutions).pdf`, `PS4 (Solutions).pdf` |
| [[Listas/theory/maps/lista-lecture-01\|lista-lecture-01]] | `Listas/lista-lecture-01.pdf` | `lista-lecture-01-gabarito.pdf` |
| [[Listas/theory/maps/lista-aulas-01-02\|lista-aulas-01-02]] | `Listas/lista-aulas-01-02.pdf` | `lista-aulas-01-02-gabarito.pdf` |
| [[Listas/theory/maps/conceptual-lectures-01-09\|conceptual-lectures-01-09]] (generated by `Listas/make_conceptual.py`) | conceptual questions at the end of `Listas/pratica-lecture-0N.md` and of the `lista-reais` lists | same `-solutions.pdf` files |
| [[Listas/theory/maps/mock-exam-G1-lectures-1-3\|mock-exam-G1-lectures-1-3]] · [[Listas/theory/maps/mock-exam-G2-lectures-4-6\|-G2-lectures-4-6]] · [[Listas/theory/maps/mock-exam-G3-lectures-7-8\|-G3-lectures-7-8]] | `Prova/mock-exam-G<k>-lectures-<a>-<b>.pdf` (group mock exams) | `Prova/mock-exam-G<k>-lectures-<a>-<b>-key.pdf` |

Generated by the build script from the practice maps (same exercises, same statements):

| Map | Lists it covers |
|---|---|
| [[Listas/theory/maps/lista-reais-lectures-01-09\|lista-reais-lectures-01-09]] | `lista-reais-lectures-01-09.pdf`, `-01-07`, `-01-05` and the per-lecture `lista-reais-lecture-0N.pdf` (both numberings given) |
| [[Listas/theory/maps/lista-reais-lectures-01-04\|lista-reais-lectures-01-04]] | `lista-reais-lectures-01-04.pdf` |
| [[Listas/theory/maps/lista-exam-review\|lista-exam-review]] | `lista-exam-review.pdf` |

Not mapped: `pratica-aula-01.md` and `pratica-aula-01-02.md` (the superseded Milgrom & Roberts
plan, outside the real schedule) and `lista-exam.tex` (an empty template).

### Block format (one per question)

```markdown
## 6. Tadelis 4.5
<!-- ex: tadelis-4-5 -->
- **Statement:** [[Listas/pratica-lecture-01#6. Tadelis 4.5|list item]] · **Solution:** `Listas/pratica-lecture-01-solutions/item06.tex`
- **Theory used:** [[Listas/theory/concepts/C03-iesds#The procedure|IESDS, the procedure]] · …
- **Math used:** [[Listas/theory/math/M04-inequalities#Rules for manipulating inequalities|inequalities]] · …
- **How the theory enters (method, no answers):**
  - (a) which principle is applied, to what object, and why it applies here
  - (b) …
- **Trap:** the mistake this question is built to catch
```

The heading repeats the list's own item heading, so `[[…#6. Tadelis 4.5]]` reaches both. The
`ex` slug (book-chapter-exercise, e.g. `munoz-garcia-1-13`, `mwg-8-b-4`, `mr-8-math-4`,
`ps1-q3`) is what the script uses to reuse a block in the lists that print the same exercise.
