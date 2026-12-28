---
tags: [lista, pratica, lecture-09, topic/mechanism-design, topic/screening]
date: 2026-12-02
status: slides
---

# Practice plan — Lecture 9 (Mechanism design and screening)

10 existing book exercises in one sequence of rising complexity, each reproduced verbatim under
its tier table (transcribed from the PDF pages and checked against the rendered page images on
2026-12-02). Built from the real slides `Aula/Lecture09.pdf` (mechanisms as Bayesian games, direct
revelation, the revelation principle, IC and IR; screening by a monopolist with two buyer types).
Sources: Tadelis (2013) Ch. 14, the chapter the slides follow; Mas-Colell, Whinston & Green (1995)
§14.C (monopolistic screening) and §23.B (the mechanism design problem); Cabral (2017) §6.2 "Self
selection" (versioning) and §6.3 "Non-linear pricing" (menus of two-part tariffs); Muñoz-Garcia & Toro-Gonzalez (2019) Ch. 9
Ex. 8, the only screening exercise in that book. These ten items are block 9 of the real-exercise
list (`lista-reais-lecture-09.pdf`, combined items 81–90), in the same order.

**Answers in the books.** Muñoz-Garcia: a worked answer follows the exercise (item 7). MWG 23.B.2,
23.B.3, 23.B.4: entries in the MWG solutions manual (`Livros/`); MWG 14.C.7: the manual only refers
to Tirole (1988, §3.3 and §3.5.1). Tadelis: none in the book. Cabral: none in the book. Worked
solutions to all 10 items: [[pratica-lecture-09-solutions.pdf]] (the solution files are shared with
the real-exercise list, `lista-reais-lectures-01-05-solutions/sol-*.tex`; numbers asserted by
`check_I_L09.py` there).

**Verification.** Pages come from the book registry (`Livros/book-registry.json`): Tadelis offset 18
(viewer page = printed + 19); Cabral viewer page = printed + 12; Muñoz-Garcia Ch. 9 viewer page =
printed + 9; MWG 2-up scan, viewer page = $\lfloor(\text{printed}+20)/2\rfloor + 1$. Every page was
opened on 2026-12-02: Tadelis 14.1 (p. 299 [318]); MWG 14.C.7 (p. 509 [265]), 23.B.2–23.B.4 (p. 918
[470]), Examples 23.B.4 (pp. 862–863 [442]) and 23.B.6 (p. 866 [444]); Cabral 6.10–6.11 (pp.
151–152 [163–164]), 6.14–6.15 (p. 153 [165]), §6.3 excerpts (pp. 136, 139 [148, 151]); Muñoz-Garcia
Ch. 9 Ex. 8 (pp. 442–443 [451–452]).

**Not here on purpose.** Tadelis §14.5 has only Exercise 14.1. MWG 23.B.1 is Tadelis 14.1 in MWG's
notation (it needs Example 23.B.1 copied in). MWG 14.C.8 (Air Shangri-la) is item 7 with MWG's
wording. MWG 14.C.6 and 14.C.9 build on Exercises 13.D.1–13.D.2 (competitive screening, not in the
slides). MWG 23.C–23.F (dominant-strategy characterizations, expected externality mechanism,
Myerson–Satterthwaite, optimal auctions) are graduate material beyond the lecture. Moral hazard
(MWG 14.B) and cheap talk are out of scope. Revenue equivalence (MWG 23.D.3) belongs to the auction
lecture.

## Weighting

| Block | Subtopic | Items | Weight | Why |
|---|---|---|---|---|
| B1 | Mechanisms, direct revelation, truthful implementation, the revelation principle, dominant strategies (second-price auction as a VCG mechanism) | 4 | 40% | the first half of the slides (frames 4–23) and Tadelis §14.1–14.3 |
| B2 | Screening with discrete versions: IC and IR, which constraints bind, when to drop a type | 3 | 30% | the slides' menu $\{(q_L,p_L),(q_H,p_H)\}$ with two types; Cabral's versioning cases |
| B3 | Screening with a continuous choice: no distortion at the top, downward distortion of the low type, information rent | 3 | 30% | the slides' main result (frames 26–32) |

| Level | Items | Count |
|---|---|---|
| Foundations (truth-telling in a direct mechanism, a dominant-strategy proof, a two-type versioning menu) | 1–3 | 3 |
| Exam (versioning with exclusion, quality screening, a misreporting buyer, screening by waiting time, a menu of two-part tariffs) | 4–8 | 5 |
| Advanced (the full nonlinear tariff against linear, discriminatory and two-part pricing; the double auction) | 9–10 | 2 |

---

## Tier 1 — Foundations

| # | Block | Source | Ch./Sec. | Exercise | Page | What it trains |
|---|---|---|---|---|---|---|
| 1 | B1 | Tadelis | Ch. 14, Exercises | 14.1 | 299 | Is truth-telling dominant in a direct revelation mechanism? Three choice functions |
| 2 | B1 | MWG | §23.B, Exercises | 23.B.3 | 918 | Truthful bidding is weakly dominant in the second-price auction |
| 3 | B2 | Cabral | Ch. 6, Exercises | 6.10 | 151 | Versioning: a scaled-down product as a screening device; IC and IR |

### Statements

#### 1. Tadelis 14.1

<!-- id: Tadelis 14.1 -->
**Source.** Tadelis (2013), *Game Theory: An Introduction*, Ch. 14 Exercises, Exercise 14.1 "Brothers", p. 299 [PDF p. 318]. Reproduced verbatim. Answer: none in the book.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#1. Tadelis 14.1|theory map]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|mechanisms and the revelation principle]] · [[Listas/theory/concepts/C20-bayesian-games#Types priors and the Harsanyi transformation|types]] · [[Listas/theory/concepts/C26-mechanism-design#Truthful implementation|truthful implementation]] · [[Listas/theory/concepts/C02-dominance#Strict dominance|strict dominance]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]] · [[Listas/theory/concepts/C02-dominance#Dominant-strategy equilibrium|dominant-strategy equilibrium]] <!-- theory -->

> **Brothers:** Imagine two brothers who have preferences over the next possible family vacation. The possible options are traveling to Amsterdam ($A$), to Barcelona ($B$), or to Calcutta ($C$). Brother 1's preferences are fixed and his type is $\theta_1$; he prefers $A$ to $B$ and $B$ to $C$. Brother 2 can be one of two types, $\theta_2 \in \{\theta_2', \theta_2''\}$, where type $\theta_2'$ prefers $C$ to $B$ and $B$ to $A$ while type $\theta_2''$ prefers $B$ to $A$ and $A$ to $C$. Their parents wish to implement the following choice function: $f(\theta_1, \theta_2') = B$ and $f(\theta_1, \theta_2'') = A$.
>
> a. If the parents use the direct revelation mechanism, is it a dominant strategy for brother 2 to reveal his type truthfully?
>
> b. Does your answer to (a) change if the choice function is $f(\theta_1, \theta_2') = C$ and $f(\theta_1, \theta_2'') = A$?
>
> c. Does your answer to (a) change if the choice function is $f(\theta_1, \theta_2') = B$ and $f(\theta_1, \theta_2'') = B$?

#### 2. MWG 23.B.3

<!-- id: MWG 23.B.3 -->
**Source.** Mas-Colell, Whinston & Green (1995), *Microeconomic Theory*, Ch. 23 Exercises, Exercise 23.B.3^B, p. 918 [PDF p. 470]. Reproduced verbatim. Example 23.B.6, which defines the auction, and the setting of Example 23.B.4, to which Example 23.B.6 refers, are copied below the statement; the rest of Example 23.B.4 (pp. 863–864: a first-best social choice function and the buyers' incentive to understate under it) is not needed and is left out. Answer: none in the book; an entry is in the MWG solutions manual (`Livros/`).

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#2. MWG 23.B.3|theory map]] · [[Listas/theory/concepts/C02-dominance#Weak dominance|weak dominance]] · [[Listas/theory/concepts/C21-auctions#Second-price auction and weak dominance|second-price auction]] · [[Listas/theory/concepts/C26-mechanism-design#Truthful implementation|truthful implementation]] · [[Listas/theory/concepts/C26-mechanism-design#VCG and the pivot mechanism|VCG and the pivot mechanism]] <!-- theory -->

> **23.B.3^B** Show that $b_i(\theta_i) = \theta_i$ for all $\theta_i \in [0, 1]$ is a weakly dominant strategy for each agent $i$ in the second-price sealed-bid auction.

**Example 23.B.6 (p. 866 [PDF p. 444]), copied from the book because the exercise refers to it.**

> **Example 23.B.6:** *Second-Price Sealed-Bid Auction.*^9^ Once again, consider the auction setting described in Example 23.B.4. In a *second-price sealed-bid auction*, each potential buyer $i$ is allowed to submit a sealed bid, $b_i \ge 0$. The bids are then opened and the buyer with the highest bid gets the good, but now he pays the seller an amount equal to the *second-highest* bid.^10^
>
> By reasoning that parallels that at the end of Example 23.B.4, the strategy $b_i(\theta_i) = \theta_i$ for all $\theta_i \in [0, 1]$ is a weakly dominant strategy for each buyer $i$ (see Exercise 23.B.3). Thus, when $I = 2$ the second-price sealed-bid auction implements the social choice function $f(\theta) = (y_0(\theta), y_1(\theta), y_2(\theta), t_0(\theta), t_1(\theta), t_2(\theta))$ in which
>
> $$\begin{aligned} y_1(\theta) &= 1 \quad \text{if } \theta_1 \ge \theta_2; \quad = 0 \text{ if } \theta_1 < \theta_2 \\ y_2(\theta) &= 1 \quad \text{if } \theta_1 < \theta_2; \quad = 0 \text{ if } \theta_1 \ge \theta_2 \\ y_0(\theta) &= 0 \quad \text{for all } \theta \\ t_1(\theta) &= -\theta_2 y_1(\theta) \\ t_2(\theta) &= -\theta_1 y_2(\theta) \\ t_0(\theta) &= -(t_1(\theta) + t_2(\theta)). \end{aligned}$$
>
> ^9^This auction is also called a *Vickrey auction*, after Vickrey (1961).
>
> ^10^If there is more than one highest bid, we again select the lowest-numbered of these bidders.

**Example 23.B.4, the setting (pp. 862–863 [PDF p. 442]), copied from the book because Example 23.B.6 refers to it.**

> **Example 23.B.4:** *Allocation of a Single Unit of an Indivisible Private Good.* Consider a setting in which there is a single unit of an indivisible private good to be allocated to one of $I$ agents. Monetary transfers can also be made. An outcome here may be represented by a vector $x = (y_1, \ldots, y_I, t_1, \ldots, t_I)$, where $y_i = 1$ if agent $i$ gets the good, $y_i = 0$ if agent $i$ does not get the good, and $t_i$ is the monetary transfer received by agent $i$. The set of feasible alternatives is then
>
> $$X = \Big\{(y_1, \ldots, y_I, t_1, \ldots, t_I)\colon y_i \in \{0, 1\} \text{ and } t_i \in \mathbb{R} \text{ for all } i,\ \textstyle\sum_i y_i = 1, \text{ and } \sum_i t_i \le 0\Big\}.$$
>
> We suppose that type $\theta_i$'s Bernoulli utility function takes the quasilinear form
>
> $$u_i(x, \theta_i) = \theta_i y_i + (\bar{m}_i + t_i),$$
>
> where $\bar{m}_i$ is once again agent $i$'s initial endowment of the numeraire ("money"). Here $\theta_i \in \mathbb{R}$ can be viewed as agent $i$'s valuation of the good, and we take the set of possible valuations for agent $i$ to be $\Theta_i = [\underline{\theta}_i, \bar{\theta}_i] \subset \mathbb{R}$.
>
> In this situation, a social choice function $f(\theta) = (y_1(\theta), \ldots, y_I(\theta), t_1(\theta), \ldots, t_I(\theta))$ is ex post efficient if it always allocates the good to the agent who has the highest valuation (or to one of them if there are several) and if it involves no waste of the numeraire; that is, if for all $\theta = (\theta_1, \ldots, \theta_I) \in \Theta_1 \times \cdots \times \Theta_I$,
>
> $$y_i(\theta)(\theta_i - \operatorname{Max}\{\theta_1, \ldots, \theta_I\}) = 0 \quad \text{for all } i$$
>
> and
>
> $$\textstyle\sum_i t_i(\theta) = 0.$$
>
> [...] The second special case is the *auction* setting. Here, one agent, whom we shall designate as agent 0, is interpreted as the seller of the good (the "auctioneer") and is assumed to derive no value from it (more generally, the seller might have a known value $\theta_0 = \bar{\theta}_0$ different from zero). The other agents, $1, \ldots, I$, are potential buyers (the "bidders").^5^
>
> To illustrate the problem with information revelation in this example, consider an auction setting with two buyers ($I = 2$). In the previous examples, we simplified the discussion of information revelation by assuming that only one agent has more than one possible type. We now suppose instead that both buyers' (privately observed) valuations $\theta_i$ are drawn independently from the uniform distribution on $[0, 1]$ and that this fact is common knowledge among the agents. [...]
>
> ^5^Note that, for ease of notation, we take there to be $I + 1$ agents in the auction setting.

#### 3. Cabral 6.10

<!-- id: Cabral 6.10 -->
**Source.** Cabral (2017), *Introduction to Industrial Organization*, 2nd ed., Ch. 6 Exercises, Exercise 6.10 "SpokenWord", p. 151 [PDF p. 163]. Reproduced verbatim ("worth \$50 to consumers" is as printed; the context says students). Answer: none in the book.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#3. Cabral 6.10|theory map]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Monopoly pricing|monopoly pricing]] · [[Listas/theory/concepts/C25-screening#Screening versus signaling|screening versus signaling]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|versioning]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] · [[Listas/theory/concepts/C25-screening#Excluding the low type|excluding the low type]] <!-- theory -->

> **6.10. SpokenWord.** Your software company has just completed the first version of SpokenWord, a voice-activated word processor. As marketing manager, you have to decide on the pricing of the new software. You commissioned a study to determine the potential demand for SpokenWord. From this study, you know that there are essentially two market segments of equal size, professionals and students (one million each). Professionals would be willing to pay up to \$400 and students up to \$100 for the full version of the software. A substantially scaled-down version of the software would be worth \$50 to consumers and worthless to professionals. It is equally costly to sell any version. In fact, other than the initial development costs, production costs are zero. Although you know there are two market segments, you cannot directly identify a consumer as belonging to a specific market segment.
>
> (a) What are the optimal prices for each version of the software?
>
> Suppose that, instead of the scaled-down version, the firm sells an intermediate version that is valued at \$200 by professionals and \$75 by students.
>
> (b) What are the optimal prices for each version of the software? Is the firm better off by selling the intermediate version instead of the scaled-down version?


## Tier 2 — Exam level

| # | Block | Source | Ch./Sec. | Exercise | Page | What it trains |
|---|---|---|---|---|---|---|
| 4 | B2 | Cabral | Ch. 6, Exercises | 6.11 | 151–152 | Versioning with a binding IC for the high type; when the low version should be dropped |
| 5 | B3 | Cabral | Ch. 6, Exercises | 6.14 | 153 | Quality as the screening variable: the low version's quality is distorted to cut the rent |
| 6 | B1 | MWG | §23.B, Exercises | 23.B.2 | 918 | A split-the-difference trade rule is not truthfully implementable: the buyer understates |
| 7 | B2 | Muñoz-Garcia | Ch. 9 | Ex. 8 | 442–443 | Screening by advance purchase (waiting time): IC and IR, corners, when to serve one type |
| 8 | B3 | Cabral | Ch. 6, Exercises | 6.15 | 153 | Linear price, one two-part tariff, a menu of two-part tariffs; profits and total surplus |

### Statements

#### 4. Cabral 6.11

<!-- id: Cabral 6.11 -->
**Source.** Cabral (2017), *Introduction to Industrial Organization*, 2nd ed., Ch. 6 Exercises, Exercise 6.11 "SoS", pp. 151–152 [PDF pp. 163–164]. Reproduced verbatim. Answer: none in the book.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#4. Cabral 6.11|theory map]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Monopoly pricing|monopoly pricing]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|versioning]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] · [[Listas/theory/concepts/C25-screening#Excluding the low type|excluding the low type]] <!-- theory -->

> **6.11. SoS.** SoS (Sounds of Silence, Inc.) prepares to launch a revolutionary system of Bluetooth-enabled noise-cancellation headphones. It is estimated that about 800,000 consumers would be willing to pay \$450 for the headphones; an additional 1,500,000 consumers would be willing to pay \$250 for the headphones. Though SoS knows this marketing information, it cannot identify a consumer as belonging to one group or the other.
>
> SoS is considering the launch of a stripped-down version of the headphones (the stripped-down version uses wires instead of bluetooth). The 800,000 high-valuation consumers would only be willing to pay \$325 for the stripped-down version. The remaining 1,500,000 consumers don't particularly care about bluetooth vs. wire connections; they are willing to pay the same \$250 for either version.
>
> Both the bluetooth version and the stripped-down version cost the same to produce: \$100 per unit.
>
> (a) Determine the optimal pricing policy assuming that SoS only sells bluetooth-enabled headphones.
>
> (b) Determine the optimal pricing policy assuming that SoS offers the two versions.
>
> (c) Suppose that SoS finds out that the estimate regarding the number of low-valuation users is overly optimistic. In fact, there are only 300,000 consumers who would be willing to pay \$250. How would you change your answer to (a) and (b)?

#### 5. Cabral 6.14

<!-- id: Cabral 6.14 -->
**Source.** Cabral (2017), *Introduction to Industrial Organization*, 2nd ed., Ch. 6 Exercises (Challenging exercises), Exercise 6.14 "BlackInk", p. 153 [PDF p. 165]. Reproduced verbatim. Answer: none in the book.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#5. Cabral 6.14|theory map]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|versioning quality]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] <!-- theory -->

> **6.14. BlackInk.** *Printing Solutions*, the maker of the printer *BlackInk*, faces an important product design dilemma: deciding the speed of its popular laser printer. There are two market segments: Professionals are willing to pay up to \$800 $(a - .5)$ for the printer, where $a$ is printer speed. Students, in turn, are willing to pay up to \$100 $a$. Maximum printer speed corresponds to $a = 1$, whereas $a = 0$ corresponds to a worthless printer. There are one million professionals and one million students. It is equally costly to produce a printer with any level of $a$. In fact, other than the initial development costs, production costs are zero.
>
> How many versions of the *BlackInk* should *Printing Solutions* sell? Which versions? What are the optimal prices of each version?

#### 6. MWG 23.B.2

<!-- id: MWG 23.B.2 -->
**Source.** Mas-Colell, Whinston & Green (1995), *Microeconomic Theory*, Ch. 23 Exercises, Exercise 23.B.2^A, p. 918 [PDF p. 470]. Reproduced verbatim. The setting of Example 23.B.4, to which it refers, is copied below the statement. Answer: none in the book; an entry is in the MWG solutions manual (`Livros/`).

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#6. MWG 23.B.2|theory map]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|direct mechanisms]] · [[Listas/theory/concepts/C26-mechanism-design#Truthful implementation|truthful implementation]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|bid shading]] <!-- theory -->

> **23.B.2^A** Consider a bilateral trade setting (see Example 23.B.4) in which both the seller's (agent 1) and the buyer's (agent 2) types are drawn independently from the uniform distribution on $[0, 1]$. Suppose that we try to implement the social choice function $f(\cdot) = (y_1(\cdot), y_2(\cdot), t_1(\cdot), t_2(\cdot))$ such that
>
> $$\begin{aligned} y_1(\theta_1, \theta_2) &= 1 \text{ if } \theta_1 \ge \theta_2; \ = 0 \text{ if } \theta_1 < \theta_2. \\ y_2(\theta_1, \theta_2) &= 1 \text{ if } \theta_2 > \theta_1; \ = 0 \text{ if } \theta_2 \le \theta_1. \\ t_1(\theta_1, \theta_2) &= \tfrac{1}{2}(\theta_1 + \theta_2)\, y_2(\theta_1, \theta_2). \\ t_2(\theta_1, \theta_2) &= -\tfrac{1}{2}(\theta_1 + \theta_2)\, y_2(\theta_1, \theta_2). \end{aligned}$$
>
> Suppose that the seller truthfully reveals his type for all $\theta_1 \in [0, 1]$. Will the buyer find it worthwhile to reveal his type? Interpret.

**Example 23.B.4, the setting (pp. 862–863 [PDF p. 442]), copied from the book because the exercise refers to it.**

> **Example 23.B.4:** *Allocation of a Single Unit of an Indivisible Private Good.* Consider a setting in which there is a single unit of an indivisible private good to be allocated to one of $I$ agents. Monetary transfers can also be made. An outcome here may be represented by a vector $x = (y_1, \ldots, y_I, t_1, \ldots, t_I)$, where $y_i = 1$ if agent $i$ gets the good, $y_i = 0$ if agent $i$ does not get the good, and $t_i$ is the monetary transfer received by agent $i$. The set of feasible alternatives is then
>
> $$X = \Big\{(y_1, \ldots, y_I, t_1, \ldots, t_I)\colon y_i \in \{0, 1\} \text{ and } t_i \in \mathbb{R} \text{ for all } i,\ \textstyle\sum_i y_i = 1, \text{ and } \sum_i t_i \le 0\Big\}.$$
>
> We suppose that type $\theta_i$'s Bernoulli utility function takes the quasilinear form
>
> $$u_i(x, \theta_i) = \theta_i y_i + (\bar{m}_i + t_i),$$
>
> where $\bar{m}_i$ is once again agent $i$'s initial endowment of the numeraire ("money"). Here $\theta_i \in \mathbb{R}$ can be viewed as agent $i$'s valuation of the good, and we take the set of possible valuations for agent $i$ to be $\Theta_i = [\underline{\theta}_i, \bar{\theta}_i] \subset \mathbb{R}$.
>
> In this situation, a social choice function $f(\theta) = (y_1(\theta), \ldots, y_I(\theta), t_1(\theta), \ldots, t_I(\theta))$ is ex post efficient if it always allocates the good to the agent who has the highest valuation (or to one of them if there are several) and if it involves no waste of the numeraire; that is, if for all $\theta = (\theta_1, \ldots, \theta_I) \in \Theta_1 \times \cdots \times \Theta_I$,
>
> $$y_i(\theta)(\theta_i - \operatorname{Max}\{\theta_1, \ldots, \theta_I\}) = 0 \quad \text{for all } i$$
>
> and
>
> $$\textstyle\sum_i t_i(\theta) = 0.$$
>
> Two special cases that have received a great deal of attention in the literature deserve mention. The first is the case of *bilateral trade*. In this case we have $I = 2$; agent 1 is interpreted as the initial owner of the good (the "seller"), and agent 2 is the potential purchaser of the good (the "buyer"). When $\underline{\theta}_2 > \bar{\theta}_1$ there are certain to be gains from trade regardless of the realizations of $\theta_1$ and $\theta_2$; when $\underline{\theta}_1 > \bar{\theta}_2$ there are certain to be no gains from trade; finally, if $\underline{\theta}_2 < \bar{\theta}_1$ and $\underline{\theta}_1 < \bar{\theta}_2$ then there may or may not be gains from trade, depending on the realization of $\theta$. [...]

#### 7. Muñoz-Garcia Ch. 9 Ex. 8

<!-- id: Muñoz-Garcia Ch. 9 Ex. 8 -->
**Source.** Muñoz-Garcia & Toro-Gonzalez (2019), *Strategy and Game Theory: Practice Exercises with Answers*, Ch. 9, Exercise 8 "Second-Degree Price Discrimination", pp. 442–443 [PDF pp. 451–452]. Reproduced verbatim (statement only; the book's worked answer follows it). "between the Seattle and Pullman" is as printed. The same model is MWG Exercise 14.C.8 (Air Shangri-la, pp. 509–510). Answer: yes, the book's worked answer follows the exercise.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#7. Muñoz-Garcia Ch. 9 Ex. 8|theory map]] · [[Listas/theory/concepts/C25-screening#Screening versus signaling|screening versus signaling]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|versioning (damaged goods)]] · [[Listas/theory/concepts/C25-screening#Excluding the low type|excluding the low type]] <!-- theory -->

> Assume that Alaska Airlines is the only airline flying between the Seattle and Pullman. There are two types of passengers, tourist and businessmen, with the latter being willing to pay more than tourists. The airline, however, cannot directly tell whether a ticket purchaser is a tourist or a business traveler. Nevertheless, the two types differ in how much they are willing to pay to avoid having to purchase their tickets in advance (Passengers do not like to commit themselves in advance to traveling at a particular time.).
>
> More specifically, the utility functions of each traveler net of the price of the ticket, $p$, are:
>
> $$\begin{aligned} &\text{Business traveler}: \ v - \theta_B p - w \\ &\text{Tourist traveler}: \ v - \theta_T p - w \end{aligned}$$
>
> where $w$ is the disutility of buying the ticket $w$ days prior to the flight and the price coefficients are such that $0 < \theta_B < \theta_T$. The proportion of travelers who are tourists is $\lambda$. Assume that the cost that the airline incurs when transporting a passenger is $c > 0$, regardless of the passenger's type.
>
> **Part (a)** Describe the profit-maximizing price discrimination scheme (second degree price discrimination) under the assumption that Alaska Airlines sells tickets to both types of travelers. How does it depend on the underlying parameters $\lambda$, $\theta_B$, $\theta_T$, and $c$.
>
> **Part (b)** Under what circumstances does Alaska Airlines choose to serve only business travelers?

#### 8. Cabral 6.15

<!-- id: Cabral 6.15 -->
**Source.** Cabral (2017), *Introduction to Industrial Organization*, 2nd ed., Ch. 6 Exercises (Challenging exercises), Exercise 6.15 "Multiple two-part tariffs", p. 153 [PDF p. 165]. Reproduced verbatim. The exercise says "Section 6.2", but the non-linear pricing model is in Section 6.3 "Non-linear pricing" (pp. 135–140; Section 6.2 is "Self selection", pp. 130–134); the passages of Section 6.3 that define the model are copied below the statement. Answer: none in the book.

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#8. Cabral 6.15|theory map]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Monopoly pricing|monopoly pricing]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|two-part tariffs]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] · [[Listas/theory/concepts/C25-screening#Excluding the low type|excluding the low type]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Consumer producer and total surplus|consumer, producer and total surplus]] <!-- theory -->

> **6.15. Multiple two-part tariffs.** Consider the model of non-linear pricing introduced in Section 6.2. Suppose there are two types of consumers, in equal number: type 1 have demand $D_1(p) = 1 - p$, and type 2 have demand $D_2(p) = 2\,(1 - p)$. Marginal cost is zero.
>
> (a) Show that if the seller is precluded from using non-linear pricing, then the optimal price is $p = \frac{1}{2}$ and profit (per consumer) $\frac{3}{8}$.
>
> (b) Show that if the seller must set a single two-part tariff, then the optimal values are $f = \frac{9}{32}$ and $p = \frac{1}{4}$, for a profit of $\frac{9}{16}$.
>
> (c) Show that if the seller can set multiple two-part tariffs, then the optimal values are $f_1 = \frac{1}{8}$, $p_1 = \frac{1}{2}$, $f_2 = \frac{7}{8}$, $p_2 = 0$, for a profit of $\frac{5}{8}$.
>
> (d) Show that, like profits, total surplus increases from (a) to (b) and from (b) to (c).

**Section 6.3 "Non-linear pricing" (pp. 136 and 139 [PDF pp. 148 and 151]), copied from the book because the exercise refers to the model of non-linear pricing.**

> [p. 136] The simplest case of non-linear pricing, the one I will focus on for most of this section, is a two-part tariff: a fixed part $f$, which each consumer must pay regardless of quantity purchased, and a variable part $p$, proportional to the quantity purchased.^g^
>
> ^g^Strictly speaking, the amount paid, $f + p\,q$, is a linear function of the quantity bought. The key point is that price per unit, $p + f/q$, is not constant.
>
> [p. 139] **Multiple consumer types and multiple two-part tariffs.** Given that there are different types of consumers, it is natural to assume that the seller sets different two-part tariffs. If the seller could identify directly each consumer's type, then the solution would be quite simple: the seller would set $p = c$ and $f = CS_i(c)$, where $CS_i(p)$ is the consumer surplus for a type $i$ consumer. The problem is that in most real-world cases the seller cannot directly observe the consumer type; and, even if that were possible, price discrimination of this type (imposing different two-part tariffs on different consumers) would most likely be considered illegal.
>
> But suppose the seller offers consumers the choice of different two-part tariffs. Continuing with the example of a telecom operator, this would correspond to offering different optional calling plans, a common practice around the world. Could this improve the seller's profit? Consider the set of two-part tariffs suggested earlier: one calling plan with $p = c$ and $f = CS_1(c)$, intended to be chosen by type 1 consumers; and another calling plan with $p = c$ and $f = CS_2(c)$, intended to be chosen by type 2 consumers. This menu of calling plans would not work. Both consumers would strictly prefer to adopt the first calling plan: the marginal price is the same and the fixed fee is smaller for the first plan.
>
> If the seller wants consumers to be sorted across different calling plans, then it must make sure that type 2 consumers have no incentive to adopt the first calling plan. Moreover, the seller must make sure that each consumer type prefers to pay the fixed fee and consume its optimal quantity than not consuming at all. In the economics jargon, which I introduced in page 132, the seller must take into account (a) incentive constraint (type $i$ prefers plan $i$ to plan $j$); and (b) the participation constraint (each consumer prefers some plan vis-a-vis no plan at all). In fact, this analysis generalizes the principles presented in the previous section. For example, when versioning, the seller must make sure that the high-valuation buyer does not prefer the stripped-down version (incentive constraint); and that the low-valuation buyer prefers buying to not buying (participation constraint).
>
> Let us return to the problem of setting a menu of calling plans. It can be shown that the optimal menu of calling plans consists of $f_1 = CS_1(p_1)$, $p_1 > c$; and $f_2 > f_1$, $p_2 = c$. In words, the high-consumption types pay a relatively high fixed fee but a low marginal fee, $p_2 = c$. The low-consumption types, in turn, pay a lower fixed fee, $f_1 = CS_1(p_1)$, but a higher marginal fee, $p_1 > c$. The optimal value of $f_2$ is the highest value of $f_2$ such that the incentive constraint is satisfied:
>
> $$CS_2(p_2) - f_2 = CS_2(p_1) - f_1$$
>
> The left-hand side gives the net value that a type 2 obtains from choosing plan 2, whereas the right-hand side gives the value that a type 2 obtains from choosing plan 1. Finally, the value of $p_1$ is obtained so as to maximize seller's profit, knowing that revenues are obtained from charging fixed fees as well as marginal fees. Exercise 6.15 considers a specific (and challenging) numerical example.

Note: part (d) is false as printed for the step from (b) to (c): total surplus per consumer is $\frac{9}{16}$, $\frac{45}{64}$ and $\frac{11}{16}$ in (a), (b), (c), so it rises from (a) to (b) and falls slightly from (b) to (c) (item 8 of the solutions shows the computation).


## Tier 3 — Advanced

| # | Block | Source | Ch./Sec. | Exercise | Page | What it trains |
|---|---|---|---|---|---|---|
| 9 | B3 | MWG | §14.C, Exercises | 14.C.7 | 509 | Linear, third-degree, two-part and fully nonlinear pricing for two types; no distortion at the top |
| 10 | B1 | MWG | §23.B, Exercises | 23.B.4 | 918 | The double auction: linear BNE, the social choice function it implements, its incentive compatibility |

### Statements

#### 9. MWG 14.C.7

<!-- id: MWG 14.C.7 -->
**Source.** Mas-Colell, Whinston & Green (1995), *Microeconomic Theory*, Ch. 14 Exercises, Exercise 14.C.7^B (J. Tirole), p. 509 [PDF p. 265]. Reproduced verbatim. Answer: none in the book; the MWG solutions manual (`Livros/`) only refers to Tirole (1988), *The Theory of Industrial Organization*, §3.3 (pp. 142–152) and §3.5.1 (pp. 153–154).

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#9. MWG 14.C.7|theory map]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Monopoly pricing|monopoly pricing]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Third-degree price discrimination|third-degree price discrimination]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|two-part tariffs and menus]] · [[Listas/theory/concepts/C25-screening#Participation constraints|participation constraints]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|revelation principle]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|which constraints bind]] · [[Listas/theory/concepts/C25-screening#Excluding the low type|excluding the low type]] <!-- theory -->

> **14.C.7^B** (J. Tirole) Assume that there are two types of consumers for a firm's product, $\theta_H$ and $\theta_L$. The proportion of type $\theta_L$ consumers is $\lambda$. A type $\theta$'s utility when consuming amount $x$ of the good and paying a total of $T$ for it is $u(x, T) = \theta v(x) - T$, where
>
> $$v(x) = \frac{1 - (1 - x)^2}{2}.$$
>
> The firm is the sole producer of this good, and its cost of production per unit is $c > 0$.
>
> (a) Consider a nondiscriminating monopolist. Derive his optimal pricing policy. Show that he serves both classes of consumers if either $\theta_L$ or $\lambda$ is "large enough."
>
> (b) Consider a monopolist who can distinguish the two types (by some characteristic) but can only charge a simple price $p_i$ to each type $\theta_i$. Characterize his optimal prices.
>
> (c) Suppose the monopolist cannot distinguish the types. Derive the optimal two-part tariff (a pricing policy consisting of a lump-sum charge $F$ plus a linear price per unit purchased of $p$) under the assumption that the monopolist serves both types. Interpret. When will the monopolist serve both types?
>
> (d) Compute the fully optimal nonlinear tariff. How do the quantities purchased by the two types compare with the levels in (a) to (c)?

#### 10. MWG 23.B.4

<!-- id: MWG 23.B.4 -->
**Source.** Mas-Colell, Whinston & Green (1995), *Microeconomic Theory*, Ch. 23 Exercises, Exercise 23.B.4^C, p. 918 [PDF p. 470]. Reproduced verbatim. The setting of Example 23.B.4, to which it refers, is copied below the statement. Answer: none in the book; an entry is in the MWG solutions manual (`Livros/`).

**Theory used.** [[Listas/theory/maps/pratica-lecture-09#10. MWG 23.B.4|theory map]] · [[Listas/theory/concepts/C20-bayesian-games#Bayesian Nash equilibrium|Bayesian Nash equilibrium]] · [[Listas/theory/concepts/C20-bayesian-games#Continuous types and threshold strategies|continuous types]] · [[Listas/theory/concepts/C21-auctions#First-price auction and bid shading|bid shading]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|social choice functions and the revelation principle]] · [[Listas/theory/concepts/C26-mechanism-design#Truthful implementation|truthful implementation]] · [[Listas/theory/concepts/C26-mechanism-design#Budget balance and impossibility|budget balance and impossibility]] <!-- theory -->

> **23.B.4^C** Consider a bilateral trade setting (see Example 23.B.4) in which both the seller's and the buyer's types are drawn independently from the uniform distribution on $[0, 1]$.
>
> (a) Consider the *double auction* mechanism in which the seller (agent 1) and buyer (agent 2) each submit a sealed bid, $b_i \ge 0$. If $b_1 \ge b_2$, the seller keeps the good and no monetary transfer is made; while if $b_2 > b_1$, the buyer gets the good and pays the seller the amount $\frac{1}{2}(b_1 + b_2)$. (The interpretation is that the seller's bid is his minimum acceptable price, while the buyer's is his maximum acceptable price; if trade occurs, the price splits the difference between these amounts.) Solve for a Bayesian Nash equilibrium of this game in which each agent $i$'s strategy takes the form $b_i(\theta_i) = \alpha_i + \beta_i \theta_i$. What social choice function does this equilibrium of this mechanism implement? Is it ex post efficient?
>
> (b) Show that the social choice function derived in (a) is incentive compatible; that is, that it can be truthfully implemented in Bayesian Nash equilibrium.

**Example 23.B.4, the setting (pp. 862–863 [PDF p. 442]), copied from the book because the exercise refers to it.**

> **Example 23.B.4:** *Allocation of a Single Unit of an Indivisible Private Good.* Consider a setting in which there is a single unit of an indivisible private good to be allocated to one of $I$ agents. Monetary transfers can also be made. An outcome here may be represented by a vector $x = (y_1, \ldots, y_I, t_1, \ldots, t_I)$, where $y_i = 1$ if agent $i$ gets the good, $y_i = 0$ if agent $i$ does not get the good, and $t_i$ is the monetary transfer received by agent $i$. The set of feasible alternatives is then
>
> $$X = \Big\{(y_1, \ldots, y_I, t_1, \ldots, t_I)\colon y_i \in \{0, 1\} \text{ and } t_i \in \mathbb{R} \text{ for all } i,\ \textstyle\sum_i y_i = 1, \text{ and } \sum_i t_i \le 0\Big\}.$$
>
> We suppose that type $\theta_i$'s Bernoulli utility function takes the quasilinear form
>
> $$u_i(x, \theta_i) = \theta_i y_i + (\bar{m}_i + t_i),$$
>
> where $\bar{m}_i$ is once again agent $i$'s initial endowment of the numeraire ("money"). Here $\theta_i \in \mathbb{R}$ can be viewed as agent $i$'s valuation of the good, and we take the set of possible valuations for agent $i$ to be $\Theta_i = [\underline{\theta}_i, \bar{\theta}_i] \subset \mathbb{R}$.
>
> In this situation, a social choice function $f(\theta) = (y_1(\theta), \ldots, y_I(\theta), t_1(\theta), \ldots, t_I(\theta))$ is ex post efficient if it always allocates the good to the agent who has the highest valuation (or to one of them if there are several) and if it involves no waste of the numeraire; that is, if for all $\theta = (\theta_1, \ldots, \theta_I) \in \Theta_1 \times \cdots \times \Theta_I$,
>
> $$y_i(\theta)(\theta_i - \operatorname{Max}\{\theta_1, \ldots, \theta_I\}) = 0 \quad \text{for all } i$$
>
> and
>
> $$\textstyle\sum_i t_i(\theta) = 0.$$
>
> Two special cases that have received a great deal of attention in the literature deserve mention. The first is the case of *bilateral trade*. In this case we have $I = 2$; agent 1 is interpreted as the initial owner of the good (the "seller"), and agent 2 is the potential purchaser of the good (the "buyer"). When $\underline{\theta}_2 > \bar{\theta}_1$ there are certain to be gains from trade regardless of the realizations of $\theta_1$ and $\theta_2$; when $\underline{\theta}_1 > \bar{\theta}_2$ there are certain to be no gains from trade; finally, if $\underline{\theta}_2 < \bar{\theta}_1$ and $\underline{\theta}_1 < \bar{\theta}_2$ then there may or may not be gains from trade, depending on the realization of $\theta$. [...]


**Optional extras.**
- MWG 14.C.8 "Air Shangri-la" (pp. 509–510 [265–266]): item 7 in MWG's wording, with a hint (impose $P \ge 0$) and five parts; the solutions manual has an entry.
- MWG 23.B.1 (p. 918 [470]): Tadelis 14.1 in MWG's notation; needs Example 23.B.1 (p. 860).
- MWG 23.D.2 (p. 921 [471]): the expected externality (AGV) mechanism in bilateral trade, the budget-balanced counterpart of item 10; needs §23.D.
- Cabral 6.12 "RawDeal" (p. 152 [164]): optimal two-part tariff with identical consumers (the slides' complete-information benchmark).

---

<!-- conceptual:start -->
## Conceptual questions

Original questions, not from the books, one of each kind required by `rules/00_estilo_avaliacao.md` §2. Outcomes called "hypothetical" are invented for the question. Generated by `Listas/make_conceptual.py` from `Listas/conceptual/lecture-09.tex`; solutions with rubric at the end of `Listas/pratica-lecture-09-solutions.pdf`.

#### C9.1. What the revelation principle says

**Origin:** original question on mechanism design, built on Lecture 9 (“Proposition: the revelation principle”, “Truthful implementation”). Kind: theory and concepts; 10 points.

**Theory used:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.1 What the revelation principle says|theory map]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|Mechanisms and the revelation principle]] · [[Listas/theory/concepts/C26-mechanism-design#Truthful implementation|Truthful implementation]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|Which constraints bind]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|Incentive-compatibility constraints]]

Running example of the lecture: a buyer with value $\theta q-p$, where $\theta\in\{1,2\}$ is private, and a seller with cost $c(q)=q^2/2$.

**(a)** (4 points) Define a mechanism and a direct revelation mechanism. State the revelation principle and give the idea of its proof.

**(b)** (3 points) Which of these does the principle claim? (i) Every choice rule can be implemented. (ii) The truth is the only equilibrium of the direct mechanism. (iii) Firms should ask customers for their type.

**(c)** (3 points) With complete information the seller offers $(q,p)=(1,1)$ to $\theta=1$ and $(2,4)$ to $\theta=2$. Show that this rule cannot be implemented when $\theta$ is private. What must the seller leave to the high type in any menu that gives $q_L>0$ to the low type?

#### C9.2. Do buyers sort themselves?

**Origin:** original question on screening, built on Lecture 9 (“Screening: private information”). Kind: design an experiment; 10 points.

**Theory used:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.2 Do buyers sort themselves?|theory map]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|Which constraints bind]] · [[Listas/theory/concepts/C25-screening#Participation constraints|Participation constraints]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|Incentive-compatibility constraints]] · [[Listas/theory/concepts/C28-monopoly-and-surplus#Consumer producer and total surplus|Consumer producer and total surplus]]

A buyer with value $\theta q-p$ has $\theta=2$ with probability $\tfrac14$ and $\theta=1$ with probability $\tfrac34$. The seller’s cost is $q^2/2$. Menu A is the complete-information offer: small $(1,1)$ and large $(2,4)$. Menu B is the lecture’s screening solution: small $\left(\tfrac23,\tfrac23\right)$ and large $\left(2,\tfrac{10}3\right)$. The buyer can also buy nothing.

**(a)** (4 points) Predict what each type buys from each menu and the seller’s expected profit. When the buyer is indifferent, take the choice that is better for the seller.

**(b)** (3 points) Design an experiment that tests whether incentive compatibility, and not simply a preference for small packages, explains the choices.

**(c)** (3 points) Which results support the theory and which reject it? Why is the total number of sales not informative?

#### C9.3. Heavy users who buy the small plan

**Origin:** original question on screening, built on Lecture 9 (“Screening: which constraints bind?”). Kind: works or fails; 10 points.

**Theory used:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.3 Heavy users who buy the small plan|theory map]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|Incentive-compatibility constraints]] · [[Listas/theory/concepts/C25-screening#Which constraints bind|Which constraints bind]] · [[Listas/theory/concepts/C25-screening#Participation constraints|Participation constraints]] · [[Listas/theory/math/M04-inequalities#Comparing linear functions of a probability|Comparing linear functions of a probability]]

A phone company estimates that heavy users value data at $\theta_H=2$ and light users at $\theta_L=1$ per unit, and offers the lecture’s optimal menu for these numbers: small plan $\left(\tfrac23,\tfrac23\right)$ and large plan $\left(2,\tfrac{10}3\right)$ (quantity, price). In this *hypothetical* case, most heavy users buy the small plan. The marketing director says: “Incentive compatibility does not work in practice.”

**(a)** (4 points) Show that the choice of the heavy users is a best response if their true value is $\theta_H=1.8$. What failed: the theory, or an input?

**(b)** (3 points) Why is the optimal menu so sensitive to a small error in $\theta_H$? What could the company do?

**(c)** (3 points) Name another explanation, besides a wrong estimate, and data that would distinguish the two.

#### C9.4. Two silent assumptions of a menu

**Origin:** original question on commitment and resale, built on Lecture 9 (“The revelation principle”, “Screening: the model”). Kind: what is missing; 10 points.

**Theory used:** [[Listas/theory/maps/conceptual-lectures-01-09#C9.4 Two silent assumptions of a menu|theory map]] · [[Listas/theory/concepts/C26-mechanism-design#Mechanisms and the revelation principle|Mechanisms and the revelation principle]] · [[Listas/theory/concepts/C25-screening#Incentive-compatibility constraints|Incentive-compatibility constraints]] · [[Listas/theory/concepts/C13-commitment-stackelberg#Time inconsistency and tying hands|Time inconsistency and tying hands]] · [[Listas/theory/concepts/C25-screening#Versioning quality and two-part tariffs|Versioning quality and two-part tariffs]]

Buyers have value $\theta q-p$, with $\theta_L=1$ and $\theta_H=2$. The menu is: small $\left(\tfrac23,\tfrac23\right)$ and large $\left(2,\tfrac{10}3\right)$ (quantity, price). The high type is expected to choose the large item, with payoff $\tfrac23$.

**(a)** (4 points) The buyer first says which item she wants. The seller, who has now learned that $\theta=2$, cancels the menu and offers $(2,4)$, take it or leave it. What does the high type do if she foresees this? Which step of the revelation principle breaks?

**(b)** (3 points) Now the seller keeps her word, but nothing prevents a customer from buying several small items. What does the high type do?

**(c)** (3 points) Give a real way of restoring each assumption, and say what the seller loses if neither can be restored.

<!-- conceptual:end -->

## Suggested study order

1. **Mechanisms and the revelation principle.** Read Tadelis §14.1–14.2 (pp. 288–295) and the slides (frames 4–23), then do items **1, 2**, then **6**.
2. **Screening with versions.** Read Cabral §6.2 "Self selection" (pp. 130–134, versioning), then do **3, 4, 5**.
3. **Screening with quantities.** Read the slides (frames 24–32), Cabral §6.3 pp. 135–140 (two-part tariffs and menus) and M&R Ch. 5 "Signalling, Screening and Self-Selection" (p. 154 ff.), then do **7, 8**.
4. **Advanced.** Read MWG §14.C (p. 488 ff.; the monopolistic screening model is in small type near its end, about p. 500) before **9**; read Tadelis §14.3 (pp. 295–299) and MWG §23.B (p. 858 ff.) before **10**.

---

## Consolidated Reading by Book

### Tadelis — Tadelis (2013)
| Topic | Chapter / Section | Pages | Priority |
|---|---|---|---|
| Mechanisms as Bayesian games; implementation | Ch. 14, §14.1 | p. 288–293 | Foundations |
| The revelation principle | Ch. 14, §14.2 | p. 293–295 | Foundations |
| Dominant strategies and VCG mechanisms (second-price auction) | Ch. 14, §14.3 | p. 295–299 | Exam |
| Exercise 14.1 | Ch. 14, Exercises | p. 299 | Foundations |

### Cabral — Cabral (2017)
| Topic | Chapter / Section | Pages | Priority |
|---|---|---|---|
| Self selection: versioning, damaged goods, IC and participation constraints | Ch. 6, §6.2 | p. 130–134 | Foundations |
| Non-linear pricing: two-part tariffs and menus of calling plans | Ch. 6, §6.3 | p. 135–140 | Exam |
| Exercises 6.10, 6.11, 6.14, 6.15 | Ch. 6, Exercises | p. 151–153 | Exam |

### MWG — Mas-Colell, Whinston & Green (1995)
| Topic | Chapter / Section | Pages | Priority |
|---|---|---|---|
| Hidden information and monopolistic screening | §14.C | p. 488 ff. | Advanced |
| The mechanism design problem; revelation principle | §23.B | p. 858 ff. | Advanced |
| Exercises 14.C.7, 23.B.2–23.B.4 | Ch. 14 and 23, Exercises | p. 509, 918 | Advanced |

### Muñoz-Garcia — Muñoz-Garcia & Toro-Gonzalez (2019)
| Topic | Chapter / Section | Pages | Priority |
|---|---|---|---|
| Second-degree price discrimination (worked answer) | Ch. 9, Ex. 8 | p. 442–446 | Exam |

## Consolidated Exercises

| # | Exercise | Book | Page | Topic | Level |
|---|---|---|---|---|---|
| 1 | 14.1 | Tadelis | p. 299 | Truth-telling in a direct mechanism | Foundations |
| 2 | 23.B.3 | MWG | p. 918 | Second-price auction: truthful bidding weakly dominant | Foundations |
| 3 | 6.10 | Cabral | p. 151 | Versioning with a scaled-down product | Foundations |
| 4 | 6.11 | Cabral | p. 151–152 | Versioning; dropping the low version | Exam |
| 5 | 6.14 | Cabral | p. 153 | Quality screening | Exam |
| 6 | 23.B.2 | MWG | p. 918 | Bilateral trade: the buyer understates | Exam |
| 7 | Ch. 9 Ex. 8 | Muñoz-Garcia | p. 442–443 | Screening by advance purchase | Exam |
| 8 | 6.15 | Cabral | p. 153 | Menus of two-part tariffs | Exam |
| 9 | 14.C.7 | MWG | p. 509 | Optimal nonlinear tariff, two types | Advanced |
| 10 | 23.B.4 | MWG | p. 918 | Double auction | Advanced |

## Study roadmap

| Priority | Topic | Reading | Exercises | Suggested time |
|:---:|---|---|---|:---:|
| 1 | Mechanisms, revelation principle, dominant strategies | Tadelis §14.1–14.3 p. 288–299 | Tadelis 14.1; MWG 23.B.3, 23.B.2 | 1.5 h |
| 2 | Screening with versions | Cabral §6.2 p. 130–134 | Cabral 6.10, 6.11, 6.14 | 1.5 h |
| 3 | Screening with quantities and menus | Slides frames 24–32; Cabral §6.3 p. 135–140 | Muñoz-Garcia Ch. 9 Ex. 8; Cabral 6.15 | 1.5–2 h |
| 4 | Advanced | MWG §14.C, §23.B | MWG 14.C.7, 23.B.4 | 2–3 h |
