"""Checks every number and claim in the Lecture 9 solutions (block 9, items 81-90):
sol-tadelis-14-1, sol-mwg-23-b-3, sol-cabral-6-10, sol-cabral-6-11, sol-cabral-6-14,
sol-mwg-23-b-2, sol-munoz-garcia-9-8, sol-cabral-6-15, sol-mwg-14-c-7, sol-mwg-23-b-4.
Exact arithmetic (sympy, fractions); optima found by enumeration or solved, not typed in.

Run: python check_I_L09.py -> one line per item and "all I (L09) checks passed", or an
AssertionError on the first wrong claim.
"""
import random
from fractions import Fraction as F
from itertools import product

import sympy as sp

# ------------------------------------------------------------------------- tadelis-14-1
rank = {"t'": "CBA", "t''": "BAC"}            # best first


def truthful_dominant(f):
    """Brother 2's truth-telling is dominant iff no type prefers the other type's outcome."""
    return all(rank[t].index(f[t]) <= rank[t].index(f[o]) for t, o in (("t'", "t''"), ("t''", "t'")))


assert not truthful_dominant({"t'": "B", "t''": "A"})      # (a): type t'' gets B > A by lying
assert truthful_dominant({"t'": "C", "t''": "A"})          # (b)
assert truthful_dominant({"t'": "B", "t''": "B"})          # (c): constant rule
print("tadelis-14-1: (a) no (t'' lies), (b) yes, (c) yes (weakly)")

# ------------------------------------------------------------------------ mwg-23-b-3
grid = [F(k, 20) for k in range(21)]


def u_spa(i, bids, theta):
    """Bidder i's payoff in a 3-bidder second-price auction; ties to the lowest index."""
    top = max(bids)
    win = bids.index(top)
    return theta - sorted(bids)[-2] if win == i else 0


for theta, others in product(grid, product(grid, repeat=2)):
    for i in (0, 1, 2):
        def prof(b):
            bids = list(others)
            bids.insert(i, b)
            return u_spa(i, bids, theta)
        assert all(prof(theta) >= prof(b) for b in grid)        # truth weakly dominant
print("mwg-23-b-3: truthful bid never worse than any grid bid (3 bidders, every position, ties)")

# ------------------------------------------------------------------------ cabral-6-10 (millions, $)


def best_menu(vals, cost=0, mass=(1, 1)):
    """Enumerate menus: each type buys the version that maximizes its surplus (ties: firm's
    preferred), prices on a $1 grid up to the top value; returns (profit, menu)."""
    best = (0, None)
    vs = sorted({v for row in vals for v in row})
    cands = sorted({0} | set(vs) | {a - b + c for a in vs for b in vs for c in vs if a - b + c > 0})
    nver = len(vals[0])
    for prices in product(cands, repeat=nver):
        prof = 0
        for row, m in zip(vals, mass):
            opts = [(row[k] - prices[k], prices[k] - cost, k) for k in range(nver)]
            opts.append((0, 0, None))
            s = max(o[0] for o in opts)
            if s < 0:
                continue
            pick = max((o for o in opts if o[0] == s), key=lambda o: o[1])
            prof += m * pick[1]
        if prof > best[0]:
            best = (prof, prices)
    return best


# professionals, students; versions (full, scaled-down)
assert best_menu([(400, 0), (100, 50)]) == (450, (400, 50))
# (full, intermediate)
p, menu = best_menu([(400, 200), (100, 75)])
assert p == 400 and menu[0] == 400                         # sell the full version only
assert 275 + 75 == 350 < 400                               # separating menu with intermediate
print("cabral-6-10: (a) full $400, scaled $50, profit $450M; (b) intermediate useless: full only at "
      "$400, $400M < $450M")

# ------------------------------------------------------------------------ cabral-6-11 (thousands)
assert best_menu([(450,), (250,)], cost=100, mass=(800, 1500)) == (345000, (250,))
assert best_menu([(450, 325), (250, 250)], cost=100, mass=(800, 1500)) == (445000, (375, 250))
assert best_menu([(450,), (250,)], cost=100, mass=(800, 300)) == (280000, (450,))
p, menu = best_menu([(450, 325), (250, 250)], cost=100, mass=(800, 300))
assert p == 280000                                         # two-version menu only gives 265000
assert 800 * 275 + 300 * 150 == 265000
print("cabral-6-11: (a) $250, $345M; (b) $375/$250, $445M; (c) $450 bluetooth only, $280M "
      "(menu $265M)")

# ------------------------------------------------------------------------ cabral-6-14
def blackink(a_s):
    """Profit per (professional, student) pair when students get speed a_s at $100 a_s and
    professionals get a = 1 at the highest price both their IR (400) and IC allow."""
    p_h = min(400, 400 - (800 * (a_s - F(1, 2)) - 100 * a_s))
    return p_h + 100 * a_s


prof = {x: blackink(x) for x in [F(k, 700) for k in range(701)]}
assert max(prof.values()) == F(3200, 7) and max(prof, key=prof.get) == F(4, 7)
assert 800 * (F(4, 7) - F(1, 2)) - 100 * F(4, 7) == 0      # professionals indifferent at a_s = 4/7
assert blackink(F(1, 2)) == 450 and blackink(1) == 200     # a_s = 1 means one version at $100
assert max(200, 400) == 400 < F(3200, 7)     # one version: $100 to all or $400 to professionals
print("cabral-6-14: two versions, a=1 at $400 and a=4/7 at $400/7; profit $3200/7 M = $457.14M")

# ------------------------------------------------------------------------ mwg-23-b-2
t2, r = sp.symbols("theta2 r", positive=True)
U = sp.integrate(t2 - (sp.Symbol("x") + r) / 2, (sp.Symbol("x"), 0, r))
assert sp.simplify(U - (t2 * r - sp.Rational(3, 4) * r**2)) == 0
rstar = sp.solve(sp.diff(U, r), r)[0]
assert sp.simplify(rstar - sp.Rational(2, 3) * t2) == 0
assert sp.simplify(U.subs(r, t2) - t2**2 / 4) == 0 and sp.simplify(U.subs(r, rstar) - t2**2 / 3) == 0
print("mwg-23-b-2: buyer reports 2/3 theta2; U = theta2^2/3 > theta2^2/4 from truth")

# ------------------------------------------------------------------------ munoz-garcia-9-8


def airline(v, tB, tT, lam, c):
    """(K, profit of the best menu serving both types, profit serving business only)."""
    K = lam - (1 - lam) * (tT - tB) / tB
    both = v / tT - c if K > 0 else -lam * c + (1 - lam) * (v / tB - c)
    only_b = (1 - lam) * (v / tB - c)
    return K, both, only_b


v, tB, tT = F(1), F(9, 10), F(1)
K, both, onlyb = airline(v, tB, tT, F(1, 5), F(3, 5))
assert K > 0 and both == F(2, 5) and onlyb == F(4, 5) * (F(10, 9) - F(3, 5)) and onlyb > both
assert F(3, 5) < v / tT                                   # book's rule would say "serve everyone"
cstar = (v * (1 / tT - (1 - F(1, 5)) / tB)) / F(1, 5)
assert cstar == F(5, 9)                                    # pooling beats business-only iff c <= 5/9
# brute-force LP on a grid for one parameter set (both served; w_B = 0 imposed, as proved)
lam, c = F(1, 5), F(1, 10)
best = None
ps = [F(k, 40) for k in range(0, 61)]
ws = [F(k, 40) for k in range(0, 41)]
for pT in ps:
    for wT in ws:
        if v - tT * pT - wT < 0:
            continue
        for pB in ps:
            wB = 0
            if v - tB * pB - wB < 0 or v - tB * pB - wB < v - tB * pT - wT or \
               v - tT * pT - wT < v - tT * pB - wB:
                continue
            val = lam * (pT - c) + (1 - lam) * (pB - c)
            if best is None or val > best[0]:
                best = (val, pB, wB, pT, wT)
assert best == (1 - c, 1, 0, 1, 0)                         # pooling at v/theta_T = 1, no waiting
print("munoz-garcia-9-8: K = lam - (1-lam)(tT-tB)/tB; K>0 pooling p=v/tT; else business only; "
      "counterexample c=3/5 to the book's c < v/tT rule (threshold 5/9)")

# ------------------------------------------------------------------------ cabral-6-15
p, p1 = sp.symbols("p p1", nonnegative=True)
D1, D2 = 1 - p, 2 * (1 - p)
lin = p * (D1 + D2) / 2
pa = sp.solve(sp.diff(lin, p), p)[0]
assert pa == sp.Rational(1, 2) and lin.subs(p, pa) == sp.Rational(3, 8)
CS1, CS2 = (1 - p)**2 / 2, (1 - p)**2
two = CS1 + p * (D1 + D2) / 2
pb = sp.solve(sp.diff(two, p), p)[0]
assert pb == sp.Rational(1, 4) and CS1.subs(p, pb) == sp.Rational(9, 32)
assert two.subs(p, pb) == sp.Rational(9, 16) and sp.Rational(9, 16) > CS2.subs(p, 0) / 2
f1 = CS1.subs(p, p1)
f2 = CS2.subs(p, 0) - (CS2.subs(p, p1) - f1)
menu = (f1 + p1 * (1 - p1) + f2) / 2
pc = sp.solve(sp.diff(menu, p1), p1)[0]
assert pc == sp.Rational(1, 2) and f1.subs(p1, pc) == sp.Rational(1, 8)
assert f2.subs(p1, pc) == sp.Rational(7, 8) and menu.subs(p1, pc) == sp.Rational(5, 8)
TS = lambda k, q: k * (1 - q**2) / 2                       # total surplus, demand k(1-p), price q
ts_a = (TS(1, F(1, 2)) + TS(2, F(1, 2))) / 2
ts_b = (TS(1, F(1, 4)) + TS(2, F(1, 4))) / 2
ts_c = (TS(1, F(1, 2)) + TS(2, F(0))) / 2
assert (ts_a, ts_b, ts_c) == (F(9, 16), F(45, 64), F(11, 16))
assert ts_a < ts_b and ts_c < ts_b                         # (d) fails from (b) to (c)
print("cabral-6-15: 3/8, 9/16, 5/8 confirmed; total surplus 9/16, 45/64, 11/16 -> falls (b)->(c)")

# ------------------------------------------------------------------------ mwg-14-c-7
tL, tH, lam, c, p, x = sp.symbols("theta_L theta_H lambda c p x", positive=True)
vfun = (1 - (1 - x)**2) / 2
xd = sp.solve(sp.Eq(sp.Symbol("th") * sp.diff(vfun, x), p), x)[0]       # demand x = 1 - p/th
assert sp.simplify(xd - (1 - p / sp.Symbol("th"))) == 0
A = lam / tL + (1 - lam) / tH
dem = 1 - p * A                                                       # lam x_L + (1-lam) x_H
pa = sp.solve(sp.diff((p - c) * dem, p), p)[0]
assert sp.simplify(pa - (1 + c * A) / (2 * A)) == 0
assert sp.simplify(((p - c) * dem).subs(p, pa) - (1 - c * A)**2 / (4 * A)) == 0
th = sp.Symbol("th", positive=True)
pb = sp.solve(sp.diff((p - c) * (1 - p / th), p), p)[0]
assert sp.simplify(pb - (th + c) / 2) == 0
CS = lambda t: (t - p)**2 / (2 * t)
assert sp.simplify(CS(th) - (th * vfun.subs(x, 1 - p / th) - p * (1 - p / th))) == 0
Pi_c = CS(tL) + (p - c) * dem
pc = sp.solve(sp.diff(Pi_c, p), p)[0]
den = A - (1 - lam) * (1 / tL - 1 / tH)
assert sp.simplify(pc - c * A / den) == 0
assert sp.simplify(sp.diff(Pi_c, p, 2) + den) == 0                    # concave iff den > 0
tt = tL - (1 - lam) / lam * (tH - tL)
assert sp.simplify(sp.factor(tL * den - A * tt)
                   - (1 - lam) * (tH - tL) * (lam * tH + (1 - 2 * lam) * tL) / (lam * tH * tL)) == 0
# numerical illustration used in the solution: theta_L=1, theta_H=3/2, lambda=3/4, c=1/4
R = sp.Rational
num = {tL: 1, tH: R(3, 2), lam: R(3, 4), c: R(1, 4)}
pa_n, pc_n, tt_n = (sp.simplify(e.subs(num)) for e in (pa, pc, tt))
assert (pa_n, pc_n, tt_n) == (R(59, 88), R(11, 40), R(5, 6))
xs = {
    "a": (1 - pa_n, 1 - pa_n / R(3, 2)),
    "b": (1 - R(5, 8), 1 - R(7, 8) / R(3, 2)),
    "c": (1 - pc_n, 1 - pc_n / R(3, 2)),
    "d": (1 - R(1, 4) / tt_n, 1 - R(1, 4) / R(3, 2)),
}
assert xs == {"a": (R(29, 88), R(73, 132)), "b": (R(3, 8), R(5, 12)),
              "c": (R(29, 40), R(49, 60)), "d": (R(7, 10), R(5, 6))}
assert xs["b"][1] < xs["a"][1] < xs["c"][1] < xs["d"][1]                # H: b < a < c < d
assert xs["a"][0] < xs["b"][0] < xs["d"][0] < xs["c"][0] < 1 - R(1, 4)  # L: a < b < d < c < eff.
vv = lambda q: (1 - (1 - q)**2) / 2
TL = 1 * vv(xs["d"][0]); TH = R(3, 2) * vv(xs["d"][1]) - R(1, 2) * vv(xs["d"][0])
assert (TL, TH) == (R(91, 200), R(301, 600))
prof_d = R(3, 4) * (TL - R(1, 4) * xs["d"][0]) + R(1, 4) * (TH - R(1, 4) * xs["d"][1])
prof_c = sp.simplify(Pi_c.subs(num).subs(p, pc_n))
prof_a = sp.simplify(((p - c) * dem).subs(num).subs(p, pa_n))
assert prof_d == R(17, 60) and prof_c == R(1081, 3840) and prof_a == R(1369, 8448)
assert prof_d > prof_c > prof_a
assert R(1, 4) * R(5, 4)**2 / (4 * R(3, 2)) < prof_a                   # (a) serving H only: 25/384
assert R(1, 4) * R(5, 4)**2 / (2 * R(3, 2)) < prof_c                   # (c) H only: 25/192
# both-classes threshold limits in (a)
Pi_both = (1 - c * A)**2 / (4 * A)
Pi_H = (1 - lam) * (tH - c)**2 / (4 * tH)
assert sp.simplify(sp.limit(Pi_both, lam, 1) - (tL - c)**2 / (4 * tL)) == 0
assert sp.limit(Pi_H, lam, 1) == 0
assert sp.simplify(Pi_both.subs(tL, tH) - (tH - c)**2 / (4 * tH)) == 0
# x_L^d <= x_L^c and x_H ordering b < a < c < d, random parameter scan (fixed seed)
random.seed(9)
n = 0
for _ in range(20000):
    a_L = random.uniform(0.1, 5); a_H = a_L * random.uniform(1.01, 3)
    l_ = random.uniform(0.01, 0.99); c_ = random.uniform(0, a_L)
    Av = l_ / a_L + (1 - l_) / a_H; dv = Av - (1 - l_) * (1 / a_L - 1 / a_H)
    ttv = a_L - (1 - l_) / l_ * (a_H - a_L)
    pav = 1 / (2 * Av) + c_ / 2
    if dv <= 0 or ttv <= c_ or pav >= a_L:
        continue
    pcv = c_ * Av / dv
    if pcv >= a_L:
        continue
    n += 1
    assert 1 - c_ / ttv <= 1 - pcv / a_L + 1e-12
    assert (a_H + c_) / 2 > pav > pcv > c_
assert n > 1000
print(f"mwg-14-c-7: formulas (a)-(d) confirmed; example x's; orderings on {n} random cases")

# ------------------------------------------------------------------------ mwg-23-b-4
th1, th2, b1, b2, s, al1, al2 = sp.symbols("theta1 theta2 b1 b2 s alpha1 alpha2")
be = sp.Rational(2, 3)
# seller's best reply to b2 = al2 + be*th2 (b2 uniform on [al2, al2+be])
U1 = sp.integrate(((b1 + s) / 2 - th1) / be, (s, b1, al2 + be))
br1 = sp.solve(sp.diff(U1, b1), b1)[0]
U2 = sp.integrate((th2 - (s + b2) / 2) / be, (s, al1, b2))
br2 = sp.solve(sp.diff(U2, b2), b2)[0]
sol = sp.solve([sp.Eq(br1, al1 + be * th1), sp.Eq(br2, al2 + be * th2)], [al1, al2], dict=True)
# identities in theta require matching slopes too
assert sp.simplify(sp.diff(br1, th1) - be) == 0 and sp.simplify(sp.diff(br2, th2) - be) == 0
sol = sp.solve([sp.Eq(br1.subs(th1, 0), al1), sp.Eq(br2.subs(th2, 0), al2)], [al1, al2])
assert sol == {al1: sp.Rational(1, 4), al2: sp.Rational(1, 12)}
assert sp.diff(U1, b1, 2) < 0 and sp.diff(U2, b2, 2) < 0
# trade iff b2 > b1 iff th2 > th1 + 1/4; price
bb1 = sp.Rational(1, 4) + be * th1
bb2 = sp.Rational(1, 12) + be * th2
assert sp.simplify((bb2 - bb1) - be * (th2 - th1 - sp.Rational(1, 4))) == 0
assert sp.simplify((bb1 + bb2) / 2 - ((th1 + th2) / 3 + sp.Rational(1, 6))) == 0
# (b) truth-telling in the direct mechanism
r1, r2 = sp.symbols("r1 r2")
V1 = sp.integrate((r1 + s) / 3 + sp.Rational(1, 6) - th1, (s, r1 + sp.Rational(1, 4), 1))
assert sp.solve(sp.diff(V1, r1), r1) == [th1] and sp.diff(V1, r1, 2) == -1
V2 = sp.integrate(th2 - (s + r2) / 3 - sp.Rational(1, 6), (s, 0, r2 - sp.Rational(1, 4)))
assert sp.solve(sp.diff(V2, r2), r2) == [th2] and sp.diff(V2, r2, 2) == -1
# lost trades: probability of 0 < th2 - th1 <= 1/4 is 1/2 - 9/32 = 7/32
assert F(1, 2) - F(3, 4)**2 / 2 == F(7, 32)
print("mwg-23-b-4: b1 = 1/4 + 2/3 th1, b2 = 1/12 + 2/3 th2; trade iff th2 > th1 + 1/4; "
      "price (th1+th2)/3 + 1/6; truthful in the direct mechanism; lost-trade prob 7/32")

print("all I (L09) checks passed")
