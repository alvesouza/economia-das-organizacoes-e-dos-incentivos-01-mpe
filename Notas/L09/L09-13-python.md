---
tags: [notes, lecture-09, python, mechanism-design, screening, vcg, self-checks]
date: 2026-12-02
status: taught
source: "Slides Aula/Lecture09.pdf (frames 22, 26–32); Tadelis (2013) Ch. 14, pp. 293–299 (Prop. 14.1, Example 14.3, pivotal mechanism p. 298); Cabral (2017) §6.2 pp. 131–132 (iMac example), §6.3 p. 138 (NPNG gym); real-list answers asserted in Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py"
---

# Lecture 9 · Computation in Python

> Every routine the lecture needs — the optimal screening menu in closed form, an **independent**
> brute-force solver that does not assume which constraints bind, the complete-information
> benchmark, exclusion, a first-price auction wrapped as a direct mechanism (the revelation
> principle at work), a general VCG/Clarke solver with a dominant-strategy test, and the
> application numbers — each with `assert` self-checks. Run the blocks in order (they share
> names); the last line prints `L09 reference implementation: all checks pass.` Python + numpy +
> scipy only.
>
> Prev: [[L09-12-pitfalls]] · Map: [[L09-00-map]] · Formulas: [[L09-11-formulas]]

**How it is verified.** `python Notas/L09/check_L09.py` extracts and executes every `python` block
of this note in order, then runs the real list's own checker
(`Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py`, items Tadelis 14.1 … MWG 23.B.4),
so every number printed in the unit is asserted somewhere. The companions' checks are separate:
`python Notas/L09/companions/check_companions.py`.

**Reuse.** The versioning enumerator `best_menu`, the BlackInk optimum and the Cabral 6.15 menus
already live in `check_I_L09.py`; they are cited, not rewritten. Nothing in `Notas/L01–L08` solves
a screening or VCG problem, so the routines below are new.

**Labelled illustration.** The slides fix $c(q)=q^2/2$, $\theta_L=1$, $\theta_H=2$ but no
probability; the cases $\alpha_H=\tfrac14$ and $\alpha_H=\tfrac12$ are this unit's illustration.

---

## 1 · The optimal menu in closed form → [[L09-08-screening-private-info]] §3–5

With $c(q)=kq^2/2$, the slides' FOCs (frame 31) give $q_H^*=\theta_H/k$ and
$q_L^*=\max\{0,\ [\theta_L-\tfrac{\alpha_H}{\alpha_L}(\theta_H-\theta_L)]/k\}$; prices from the two binding
constraints.

```python
from fractions import Fraction as Fr
import pathlib

import numpy as np
from scipy.optimize import linprog

ROOT = next(p for p in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents] if (p / "Listas").is_dir())


def optimal_menu(tL, tH, aH, k=1):
    """Two-type screening (slides frames 28-31) with c(q) = k q^2 / 2.

    tL < tH: per-unit values; aH in (0,1): Pr(high); k > 0: cost curvature.
    Returns quantities, prices, the high type's rent, profit, the complete-information profit,
    total surplus and whether the low type is excluded (q_L = 0). Exact if inputs are Fractions.
    """
    aL = 1 - aH
    virtual = tL - aH / aL * (tH - tL)            # low type's "virtual value" in the FOC
    qH, qL = tH / k, max(0, virtual / k)
    pL = tL * qL                                   # IR_L binds
    pH = tH * qH - (tH - tL) * qL                  # IC_H binds
    c = lambda q: k * q * q / 2
    profit = aH * (pH - c(qH)) + aL * (pL - c(qL))
    full = aH * tH ** 2 / (2 * k) + aL * tL ** 2 / (2 * k)
    surplus = aH * (tH * qH - c(qH)) + aL * (tL * qL - c(qL))
    return dict(qL=qL, pL=pL, qH=qH, pH=pH, rent=(tH - tL) * qL, profit=profit, full=full,
                surplus=surplus, excluded=qL == 0)


m = optimal_menu(Fr(1), Fr(2), Fr(1, 4))
assert (m["qL"], m["pL"], m["qH"], m["pH"]) == (Fr(2, 3), Fr(2, 3), 2, Fr(10, 3))
assert m["rent"] == Fr(2, 3) and m["profit"] == Fr(2, 3) and m["full"] == Fr(7, 8)
assert m["surplus"] == Fr(5, 6) and m["full"] - m["surplus"] == Fr(1, 24)      # deadweight loss
assert m["surplus"] - m["profit"] == Fr(1, 4) * m["rent"]                       # buyers keep aH * rent
print("alpha_H = 1/4: menu (2/3, 2/3), (2, 10/3); rent 2/3; profit 2/3 vs 7/8; DWL 1/24")
```

---

## 2 · The constraints, checked one by one → [[L09-04-direct-mechanisms-ic-ir]] §3, [[L09-08-screening-private-info]] §2

`slack` returns the four constraints' slacks (≥ 0 means satisfied, 0 means binding).

```python
def slack(menu, tL, tH):
    """Slacks of IR_L, IR_H, IC_L, IC_H for a menu {(qL,pL),(qH,pH)} (slides frame 28)."""
    qL, pL, qH, pH = menu["qL"], menu["pL"], menu["qH"], menu["pH"]
    return {"IR_L": tL * qL - pL, "IR_H": tH * qH - pH,
            "IC_L": (tL * qL - pL) - (tL * qH - pH), "IC_H": (tH * qH - pH) - (tH * qL - pL)}


s = slack(m, 1, 2)
assert s["IR_L"] == 0 and s["IC_H"] == 0                    # the two binding constraints
assert s["IR_H"] == Fr(2, 3) and s["IC_L"] == Fr(4, 3)      # slack: rent, and L dislikes H's item
full_info = {"qL": 1, "pL": 1, "qH": 2, "pH": 4}            # slides frame 27
assert slack(full_info, 1, 2)["IC_H"] == -1                 # H gains 1 by taking (1,1): not IC
# monotonicity (frame 29): adding the two ICs gives tH (qH - qL) >= pH - pL >= tL (qH - qL)
assert 2 * (m["qH"] - m["qL"]) >= m["pH"] - m["pL"] >= 1 * (m["qH"] - m["qL"])
```

---

## 3 · An independent solver: nothing assumed about which constraints bind → [[L09-08-screening-private-info]] §2

For each quantity pair on a grid, the best prices solve a linear program with **all four**
constraints; the grid maximum must reproduce §1. This checks the slides' Proposition (frame 30)
rather than using it.

```python
def brute_force(tL, tH, aH, k=1, step=1 / 15, qmax=3):
    """Max expected profit over a (qL, qH) grid; prices by LP with IR_L, IR_H, IC_L, IC_H."""
    aL, best = 1 - aH, (-np.inf, None)
    grid = np.arange(0, qmax + 1e-9, step)
    for qL in grid:
        for qH in grid:
            # variables (pL, pH); maximise aL pL + aH pH  <=>  minimise the negative
            A = [[1, 0], [0, 1], [1, -1], [-1, 1]]
            b = [tL * qL, tH * qH, tL * qL - tL * qH, tH * qH - tH * qL]
            r = linprog([-aL, -aH], A_ub=A, b_ub=b, bounds=[(None, None)] * 2, method="highs")
            if r.status != 0:
                continue                                # infeasible: qH < qL violates monotonicity
            val = -r.fun - aL * k * qL ** 2 / 2 - aH * k * qH ** 2 / 2
            if val > best[0] + 1e-12:
                best = (val, (qL, qH, *r.x))
    return best


val, (qL_, qH_, pL_, pH_) = brute_force(1, 2, 0.25)
assert abs(val - 2 / 3) < 1e-9 and abs(qL_ - 2 / 3) < 1e-9 and abs(qH_ - 2) < 1e-9
assert abs(pL_ - 2 / 3) < 1e-9 and abs(pH_ - 10 / 3) < 1e-9
val, (qL_, qH_, pL_, pH_) = brute_force(1, 2, 0.5)
assert abs(val - 1) < 1e-9 and qL_ == 0 and abs(qH_ - 2) < 1e-9 and abs(pH_ - 4) < 1e-9
print("brute force (LP over all four constraints) reproduces the closed form at alpha_H = 1/4 and 1/2")
```

---

## 4 · Complete information and the two-part tariff → [[L09-07-screening-benchmark]] §2–4

```python
def complete_info(t, k=1):
    """Personalised take-it-or-leave-it offer (frame 26): theta = c'(q) = k q, p = theta q.
    Also returns the two-part tariff's personalised fee F = theta q - c(q) (frame 27)."""
    q = t / k
    return dict(q=q, p=t * q, F=t * q - k * q * q / 2)


L, H = complete_info(Fr(1)), complete_info(Fr(2))
assert (L["q"], L["p"], H["q"], H["p"]) == (1, 1, 2, 4)
assert (L["F"], H["F"]) == (Fr(1, 2), 2)                 # tariff: pay c(q) = q^2/2, plus F
assert L["F"] + 1 * 1 / Fr(2) == L["p"] and H["F"] + Fr(4, 2) == H["p"]   # F + c(q) = p
assert 2 * L["q"] - L["p"] == 1                           # H's utility from L's offer (frame 27)
```

---

## 5 · Exclusion and the four properties on random parameters → [[L09-08-screening-private-info]] §5–6

The low type is excluded iff $\theta_L\le\tfrac{\alpha_H}{\alpha_L}(\theta_H-\theta_L)$, i.e.
$\alpha_H\ge\theta_L/\theta_H$.

```python
m2 = optimal_menu(Fr(1), Fr(2), Fr(1, 2))
assert m2["excluded"] and (m2["qH"], m2["pH"], m2["profit"], m2["full"]) == (2, 4, 1, Fr(5, 4))
assert optimal_menu(Fr(1), Fr(2), Fr(49, 100))["qL"] > 0      # just below 1/2: still served

rng = np.random.default_rng(9)
for _ in range(5000):
    tL = rng.uniform(0.2, 3); tH = tL + rng.uniform(0.05, 3); aH = rng.uniform(0.01, 0.99)
    k = rng.uniform(0.3, 3)
    mm = optimal_menu(tL, tH, aH, k)
    assert (mm["qL"] == 0) == (aH >= tL / tH - 1e-12) or abs(aH - tL / tH) < 1e-9
    assert abs(k * mm["qH"] - tH) < 1e-12                       # no distortion at the top
    assert k * mm["qL"] < tL                                    # c'(qL) < theta_L
    assert abs((tL * mm["qL"] - mm["pL"])) < 1e-12              # L's surplus fully extracted
    assert mm["rent"] >= 0 and (mm["rent"] > 0) == (mm["qL"] > 0)
    assert mm["qH"] >= mm["qL"] and mm["profit"] <= mm["full"] + 1e-12
    assert all(v >= -1e-9 for v in slack(mm, tL, tH).values())
print("5000 random (theta_L, theta_H, alpha_H, k): four properties, IC/IR, exclusion rule hold")
```

---

## 6 · The revelation principle at work: a first-price auction made direct → [[L09-05-revelation-principle]] §4

Two bidders, values i.i.d. $U[0,1]$; the first-price auction's symmetric BNE is $s^*(\theta)=\theta/2$
(the auction lecture, [[../L07/L07-00-map|L07]]). The designer's direct mechanism asks for
$\hat\theta$, bids $s^*(\hat\theta)=\hat\theta/2$ on the bidder's behalf, and charges it if it wins.
Against a truthful rival, reporting $\hat\theta$ wins with probability $\hat\theta$, so the expected
payoff is $\hat\theta\,(\theta-\hat\theta/2)$, maximised at $\hat\theta=\theta$.

```python
def direct_fpa_payoff(report, theta):
    """Expected payoff from reporting `report` in the direct mechanism built from the first-price
    auction (2 bidders, U[0,1], rival truthful): win w.p. report, pay s*(report) = report/2."""
    return report * (theta - report / 2)


grid = np.linspace(0, 1, 10001)
for theta in (0.1, 0.35, 0.6, 0.85, 1.0):
    assert abs(grid[np.argmax(direct_fpa_payoff(grid, theta))] - theta) < 1e-4
# and the outcome is the same as in the auction: winner = highest value, pays half her value
print("direct mechanism built from the first-price auction: truth-telling is the best reply")
```

---

## 7 · VCG and the Clarke pivot → [[L09-06-dominant-strategies-vcg]] §3–5

A general solver for a finite set of alternatives. `u[j][x]` is player $j$'s reported money value
of alternative $x$; the decision maximises the reported sum (ties: first maximiser); Clarke's
transfer is $m_i=\sum_{j\ne i}u_j(x^*)-\sum_{j\ne i}u_j(x_{-i}^*)$ (Tadelis p. 298).

```python
def vcg_clarke(u):
    """First-best decision and Clarke pivotal transfers for reported values u[j][x]."""
    n, X = len(u), range(len(u[0]))
    best = lambda players: max(X, key=lambda x: sum(u[j][x] for j in players))
    x_star = best(range(n))
    m = []
    for i in range(n):
        others = [j for j in range(n) if j != i]
        x_wo = best(others)
        m.append(sum(u[j][x_star] for j in others) - sum(u[j][x_wo] for j in others))
    return x_star, m


# public project, alternatives (0 = not build, 1 = build), net values (6, -3, -2): illustrative
x, m = vcg_clarke([[0, 6], [0, -3], [0, -2]])
assert x == 1 and m == [-5, 0, 0] and sum(m) == -5           # only player 1 is pivotal; budget surplus 5
# Tadelis Example 14.3: one object; alternative x = who gets it; values (0.7, 0.4, 0.2)
vals = [0.7, 0.4, 0.2]
x, m = vcg_clarke([[v if x == j else 0 for x in range(3)] for j, v in enumerate(vals)])
assert x == 0 and m == [-0.4, 0, 0]                          # the second-price auction


def dominant_truth(values, grid):
    """True iff, for every player and every profile of others' reports on the grid, reporting the
    true value is a best reply (binary project, Clarke transfers)."""
    from itertools import product
    n = len(values)
    for i in range(n):
        for rest in product(grid, repeat=n - 1):
            def pay(r):
                rep = list(rest); rep.insert(i, r)
                x, m = vcg_clarke([[0, t] for t in rep])
                return (values[i] if x == 1 else 0) + m[i]
            if max(pay(r) for r in grid) > pay(values[i]) + 1e-12:
                return False
    return True


g = [-6, -4, -3, -2, -1, 0, 1, 2, 3, 5, 6]
assert dominant_truth([6, -3, -2], g)                        # Prop. 14.3 on a grid
print("VCG/Clarke: project taxes (-5, 0, 0); one object = second price; truth dominant on the grid")
```

---

## 8 · Applications: versioning and two-part tariffs → [[L09-09-applications]]

```python
# Cabral pp. 131-132 (iMac): 1m high types value full 1500 / stripped 800; 2m low types 600 / 500; cost 300
def imac(cost, pS):
    """Profit ($bn) of selling stripped at pS to low types and full at the highest IC price."""
    pF = min(1500, 1500 - (800 - pS))                         # IC_H: 1500 - pF >= 800 - pS
    return ((pF - cost) * 1 + (pS - cost) * 2) / 1000, pF


assert ((1500 - 300) * 1) / 1000 == 1.2                      # full version only
assert imac(300, 500) == (1.3, 1200)                         # the book's menu
# "What if production cost were $400?" (p. 132, answered here): menu 1.0 < full only 1.1
assert imac(400, 500)[0] == 1.0 and (1500 - 400) / 1000 == 1.1
# Cabral p. 138 (NPNG gym): q = 15 - 2.5 p, MC = 0
p_lin = 3; q_lin = 15 - 2.5 * p_lin
assert q_lin == 7.5 and p_lin * q_lin == 22.5                 # linear price
assert 0.5 * 15 * 6 == 45                                     # two-part: p = 0, f = CS(0) = 45
# versioning test (1) of note 09: serve both iff N_L (v_L - c) >= N_H (v_H^low - v_L^low)
assert 2 * (500 - 300) >= 1 * (800 - 500) and not 2 * (500 - 400) >= 1 * (800 - 500)
# SoS in note-08 language (Cabral 6.11, list numbers): rent 75; 445 vs 280 after exclusion
assert 450 - (325 - 250) == 375 and 0.8 * 275 + 1.5 * 150 == 445 and 0.3 * 150 < 0.8 * 75
# BlackInk: at a = 4/7 the student version is worth its price to a professional (zero rent)
assert 800 * (Fr(4, 7) - Fr(1, 2)) == 100 * Fr(4, 7) == Fr(400, 7)
# Cabral 6.15(c): IR_1 and IC_2 bind, rent 1/8, profit 5/8; average prices (quantity discount)
CS1 = lambda p: (1 - p) ** 2 / 2
CS2 = lambda p: (1 - p) ** 2
assert CS1(Fr(1, 2)) == Fr(1, 8) and CS2(0) - Fr(7, 8) == CS2(Fr(1, 2)) - Fr(1, 8) == Fr(1, 8)
assert (Fr(1, 8) + Fr(1, 2) * Fr(1, 2) + Fr(7, 8)) / 2 == Fr(5, 8)
assert Fr(7, 8) / 2 == Fr(7, 16) and (Fr(1, 8) + Fr(1, 4)) / Fr(1, 2) == Fr(3, 4)
# slides' model at alpha_H = 1/4: average prices 1 and 5/3, increment price theta_H = 2
m4 = optimal_menu(Fr(1), Fr(2), Fr(1, 4))
assert m4["pL"] / m4["qL"] == 1 and m4["pH"] / m4["qH"] == Fr(5, 3)
assert (m4["pH"] - m4["pL"]) / (m4["qH"] - m4["qL"]) == 2
# note 05's numbers for the direct first-price mechanism at theta = 0.6
assert abs(direct_fpa_payoff(0.6, 0.6) - 0.18) < 1e-12
assert abs(direct_fpa_payoff(0.5, 0.6) - 0.175) < 1e-12 and abs(direct_fpa_payoff(0.7, 0.6) - 0.175) < 1e-12
# exclusion gap (note 08 section 6): beyond alpha_H*, profit = full - alpha_L theta_L^2 / 2
m3 = optimal_menu(Fr(1), Fr(2), Fr(3, 4))
assert m3["full"] - m3["profit"] == Fr(1, 4) * Fr(1, 2)
```

The real-list numbers used in [[L09-09-applications]] — SpokenWord \$450M (Cabral 6.10), SoS
\$445M and \$280M after exclusion (6.11), BlackInk $a=4/7$ and \$3200/7M (6.14), Cabral 6.15's
profits $\tfrac38,\tfrac9{16},\tfrac58$ and surpluses $\tfrac9{16},\tfrac{45}{64},\tfrac{11}{16}$, the
Muñoz-Garcia 9.8 threshold $5/9$ — are asserted by the list's checker, which `check_L09.py` runs.

```python
print("L09 reference implementation: all checks pass.")
```

---

## Links

- Figures: `figures/make_figures.py` (run `python Notas/L09/figures/make_figures.py`), whose asserts
  re-check the plotted numbers.
- Companions and their checks: [[L09-00-map]] §Interactive companions.
- The real list's checker: `Listas/lista-reais-lectures-01-05-solutions/check_I_L09.py`.
- Rules: [[../../rules/game-theory|rules/game-theory]] (verify an equilibrium by checking every
  deviation — what `brute_force` and `dominant_truth` do).
