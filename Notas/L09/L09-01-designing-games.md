---
tags: [notes, lecture-09, mechanism-design, game-theory-in-reverse]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 4–5 ('From playing games to designing them', 'What is mechanism design?'); Tadelis (2013) Ch. 14 opening, p. 288; Milgrom & Roberts (1992) pp. 156–157 (screening as design by the uninformed party)"
---

# Ch. 14 opening · From playing games to designing them

> **Claim.** Until Lecture 8 the game was **given** and we asked how it is played. Mechanism design
> turns the question round: a designer who wants an outcome that depends on information she does
> not have **chooses the rules** — action sets and an outcome function — so that equilibrium play
> both **reveals** the private information and **acts on it**. Auctions, price menus, insurance
> contracts and procurement rules are all answers to this one design problem.
>
> Prev: — · Next: [[L09-02-setup]] · Map: [[L09-00-map]]

**Notation.** $N=\{1,\dots,n\}$ players; $\theta_i$ player $i$'s type (private); $\theta=(\theta_1,\dots,\theta_n)$
the state; $f(\theta)$ the outcome the designer wants in state $\theta$ (the choice rule, note 02);
$\Gamma$ a mechanism (the rules, note 03).

---

## 1 · U — the change of viewpoint (slides frame 4)

Every game of Lectures 1–8 came with its players, actions, information and payoffs fixed. The
Cournot duopolists did not choose to compete in quantities; the bidders in Lecture 7–8's auctions
did not choose the auction format. We solved for equilibria.

In many situations **someone chooses the rules**:

| Who designs | What she designs | What she does not know |
|---|---|---|
| a government | the auction for a spectrum licence | each carrier's value of the licence |
| a firm | a price menu (small/large packages, phone plans, economy/business) | each buyer's willingness to pay |
| a manager | a bonus scheme | each worker's ability |
| a regulator | the price–transfer pairs offered to a utility | the utility's cost |

The common structure (Tadelis p. 288): a **central authority** wants a decision that depends on
**information held by the players**. She cannot simply ask — the players may lie — so she builds a
game whose equilibrium does the asking for her.

> **Game theory in reverse.** Start from the outcome you want, and search for the rules that
> produce it **in equilibrium** (slides frame 5). The solution concept is unchanged — Bayesian
> Nash equilibrium from Lecture 7 — but the unknown is now the game itself.

---

## 2 · C — the designer's two goals (slides frame 5; Tadelis p. 288)

In the equilibrium of the game she designs, the designer wants

1. to **reveal** the relevant private information, and
2. to **act upon it** — choose the outcome her objective prescribes for the revealed types.

Both halves matter. A mechanism that reveals types but then does something that punishes
revelation will not reveal them in equilibrium; a mechanism that does the right thing only if told
the truth must make the truth worth telling. The whole lecture is the precise version of this
sentence: **incentive compatibility** (note 04) is the condition that telling the truth is a best
reply, and the **revelation principle** (note 05) says that checking it is enough.

---

## 3 · U — the examples the slides list (frame 5)

| Example | Players and types | The designed game |
|---|---|---|
| Auctions (Lecture 8; [[../L07/L07-00-map\|L07]] §06–09) | bidders, private values | bids → winner and payment |
| Price menus, quantity discounts | buyers, willingness to pay | a menu of (quantity, price) pairs → each buyer picks one (notes 07–09) |
| Insurance contracts | insurees, risk | deductible vs full cover (M&R p. 156) |
| Procurement | suppliers, costs | bids or a menu of price–quantity pairs |
| Public goods | citizens, valuations | reports → project and contributions (note 06) |
| Online advertising | advertisers, value per click | position auctions (Tadelis p. 288: computer scientists' interest) |

Tadelis (p. 288) dates the field from Hurwicz (1972) and notes the 2007 Nobel Prize shared by
Hurwicz, Maskin and Myerson.

---

## 4 · C — the lecture's two halves

| Part | Question | Notes |
|---|---|---|
| General framework (Tadelis §14.1–14.2) | what can a designer implement, and how do we search over all possible games? | 02–05 |
| Book material beyond the slides (Tadelis §14.3) | when can truth-telling be a **dominant** strategy, and what does it cost? | 06 |
| Screening (slides frames 25–32; MWG §14.C) | a monopolist designs a menu for a buyer of unknown type | 07–09 |
| Wrap-up | screening vs signaling | 10 |

The **running example** of the whole lecture is screening: a monopolist sells $q$ units for a
total price $p$ to a buyer whose value per unit $\theta\in\{\theta_L,\theta_H\}$ is private (frame 19).
Each abstract object of notes 02–05 is shown on it.

> **Screening is mechanism design with one player.** The monopolist is a revenue-maximising
> designer; the buyer is the one player; her type is $\theta$; the "game" is a menu (slides frame 25).

---

## Links

- Next: [[L09-02-setup]] (the formal ingredients).
- What the designer's game is solved with: Bayesian Nash equilibrium, [[../L07/L07-00-map|L07]].
- The informed-moves-first counterpart (signaling): [[../L08/L08-00-map|L08]]; the comparison in
  [[L09-10-screening-vs-signaling]].
- Rules: [[../../rules/07_selecao_adversa|rules/07]] (screening, M&R p. 156).
- Exercises (number and page only): Tadelis 14.1 (p. 299) — the only exercise of Ch. 14; worked in
  `Listas/pratica-lecture-09-solutions.pdf` item 1.
