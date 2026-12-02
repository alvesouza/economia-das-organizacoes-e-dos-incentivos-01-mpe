---
tags: [notes, lecture-09, screening, signaling, auctions, wrap-up]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf frames 34–35 ('Screening vs signaling' table, 'Wrap-up'); Milgrom & Roberts (1992) Ch. 5 pp. 156–157 (screening defined; Salop–Salop age–wage profiles); Tadelis (2013) Example 14.3 pp. 298–299 and §14.4 'Summary' p. 299"
---

# Wrap-up · Screening vs signaling, and auctions as mechanisms

> **Claim.** Signaling and screening fight the same enemy — private information — with opposite
> timing. In **signaling** the informed party moves first with a costly action that is cheaper for the
> good type; the solution is a PBE, beliefs matter, and there are many equilibria. In **screening** the
> uninformed party moves first with a menu; the solution is an optimisation under IC and IR, with a
> unique answer. Signaling wastes resources on the signal; screening distorts the low type and pays
> the high type a rent. Auctions are mechanisms too: the second-price auction is the simplest VCG
> mechanism.
>
> Prev: [[L09-09-applications]] · Next: [[L09-11-formulas]] · Map: [[L09-00-map]]

---

## 1 · C — the comparison table (slides frame 34)

| | Signaling (Lectures 7–8) | Screening (Lecture 9) |
|---|---|---|
| Who moves first? | the **informed** party (e.g. the worker chooses education) | the **uninformed** party (e.g. the monopolist offers a menu) |
| Tool | a costly action that is cheaper for the "good" type | a menu of contracts; each type self-selects |
| Solution concept | PBE (beliefs matter; many equilibria) | optimisation s.t. IC and IR (revelation principle) |
| Typical cost | wasteful signal | distortion of the low type, information rent for the high type |

**The two models side by side, with the course's numbers.**

| | Spence signaling ([[../L08/L08-06-spence-job-market\|L08 §06]]) | Monopoly screening (note 08) |
|---|---|---|
| Types | $\theta_L=20$, $\theta_H=50$ (M&R p. 155) | $\theta_L=1$, $\theta_H=2$ (slides frame 27) |
| What sorts | education $e$, cost $c_\theta e$ with $c_H=10<c_L=20$ | quantity $q$; value $\theta q$ rises faster for H |
| Sorting condition | single crossing: $c_H<c_L$ | single crossing: $\theta_H>\theta_L$ (marginal value of $q$) |
| Binding constraint | low type indifferent to mimicking: $e^*=\Delta/c_L=1.5$ | high type indifferent to mimicking: IC$_H$ |
| Efficiency cost | $e^*=1.5$ units of pure waste for H | $q_L$ cut from 1 to $\tfrac23$ ($\alpha_H=\tfrac14$) |
| Multiplicity | continuum of PBE; intuitive criterion selects $e^*$ | unique optimal menu |

> **The same inequality in two costumes.** In both, the device works because one type values the
> sorting variable more **at the margin** (single crossing). In signaling the good type buys the
> costly variable to be believed; in screening the seller prices the variable so each type picks its
> own bundle. In signaling the **low** type's mimicking constraint binds; in screening the **high**
> type's does — because in screening the high type is the one who gains by pretending.

---

## 2 · U — screening in Milgrom & Roberts (pp. 156–157)

M&R define screening as "activities undertaken by the party without private information in order to
separate different types of the informed party along some dimension", typically "by offering a variety
of alternatives, each intended for one of the various types", and stress that the **self-selection
constraints** are crucial (p. 156). Their application (p. 157, after Salop and Salop): a firm that
wants workers who will stay offers **low starting wages and above-market wages later**. The upward
age–wage profile is worth more to workers who expect to stay than to those who expect to quit, so the
contract screens the applicant pool — a menu with one item, accepted only by the right type.

---

## 3 · C — auctions as mechanisms (slides frame 5; Tadelis Example 14.3)

The slides list auctions first among mechanism-design examples (frame 5) and use the second-price
auction to illustrate a mechanism (frame 15). With the tools of this lecture:

| Auction | $A_i$ | $g$ | Equilibrium | As a mechanism |
|---|---|---|---|---|
| Second price | bids $[0,\infty)$ | highest bid wins, pays second-highest bid | bid = value, **weakly dominant** | the Clarke pivot mechanism for one object (note 06 §5.1): truthful in dominant strategies |
| First price | bids $[0,\infty)$ | highest bid wins, pays own bid | $s^*(\theta)=\theta/2$ (two bidders, $U[0,1]$) | an **indirect** mechanism; by the revelation principle, the same outcome comes from a truthful direct mechanism (note 05 §4) |

> **A seller choosing the auction format is a mechanism designer.** Revenue equivalence (L07) and
> optimal reserve prices are answers to "which mechanism maximises expected revenue?" — the screening
> problem with many buyers. The revenue-maximising auction (MWG §23.F) is out of scope; the
> vocabulary is in.

---

## 4 · C — wrap-up (slides frame 35)

- **Mechanism design**: the designer chooses the rules of a Bayesian game so that equilibrium play
  delivers her choice rule $f(\theta)$ (notes 02–03).
- **Revelation principle**: it is enough to look at direct mechanisms in which players tell the truth,
  subject to IC and IR (notes 04–05).
- **Screening**: a menu that separates types; **no distortion at the top**, **downward distortion for
  the low type**, **information rents for the high type** (notes 07–09).

Tadelis's own summary (§14.4, p. 299) adds the fourth bullet this unit covers as book material: the
VCG mechanism implements a Pareto-optimal decision in dominant strategies with quasilinear preferences
(note 06).

---

## Links

- Prev: [[L09-09-applications]] · Next: [[L09-11-formulas]].
- Signaling and PBE: [[../L08/L08-00-map|L08]] (MBA game, Spence, intuitive criterion); the L08
  pitfalls note already flagged the signaling/screening distinction ([[../L08/L08-10-pitfalls|L08 pitfalls §8]]).
- Auctions: [[../L07/L07-00-map|L07]] §06–09.
- Rules: [[../../rules/07_selecao_adversa|rules/07]] (signaling and screening).
