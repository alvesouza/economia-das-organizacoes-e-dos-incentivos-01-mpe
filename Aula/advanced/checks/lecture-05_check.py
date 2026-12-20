"""Numeric checks for Aula/advanced/lecture-05-advanced.tex (repeated games).

Run: python -I lecture-05_check.py   (asserts every number the deck prints; prints OK lines)
"""
from fractions import Fraction as Fr
from itertools import product
import math
import sympy as sp

# ---------- stage games ----------
PD = {('M', 'm'): (4, 4), ('M', 'f'): (-1, 5), ('F', 'm'): (5, -1), ('F', 'f'): (1, 1)}
G3 = {('M', 'm'): (4, 4), ('M', 'f'): (-1, 5), ('M', 'r'): (0, 0),
      ('F', 'm'): (5, -1), ('F', 'f'): (1, 1), ('F', 'r'): (0, 0),
      ('R', 'm'): (0, 0), ('R', 'f'): (0, 0), ('R', 'r'): (3, 3)}


def pure_ne(g):
    """All pure Nash equilibria of a bimatrix game given as {(row, col): (u1, u2)}."""
    rows = sorted({a for a, _ in g}); cols = sorted({b for _, b in g})
    return sorted((a, b) for a in rows for b in cols
                  if all(g[a, b][0] >= g[x, b][0] for x in rows)
                  and all(g[a, b][1] >= g[a, y][1] for y in cols))


# ---------- 1. Finite repetition ----------
assert pure_ne(PD) == [('F', 'f')]
hist = lambda T: sum(4 ** (t - 1) for t in range(1, T + 1))
assert hist(2) == 5 and 2 ** hist(2) == 32
assert hist(3) == 21 and 2 ** hist(3) == 2_097_152
print("OK finite PD: unique NE (F,f); T=2: 5 histories, 32 strategies; T=3: 21, 2^21 = 2097152")

# ---------- 2. Carrot and stick (3x3 game, T = 2) ----------
assert pure_ne(G3) == [('F', 'f'), ('R', 'r')]
assert 4 + 3 == 7 and 5 + 1 == 6 and 0 + 1 < 7          # deviations F and R against m
d = sp.symbols('delta', positive=True)
assert sp.solve(sp.Eq(4 + 3 * d, 5 + d), d) == [sp.Rational(1, 2)]
# mixed stage NE on {F,R} x {f,r}: q = Pr(f) solves q*1 = 3(1-q)
q = Fr(3, 4)
assert q * 1 == 3 * (1 - q) == Fr(3, 4) and -q < Fr(3, 4)      # M earns -q against it
assert sp.solve(sp.Eq(4 + 3 * d, 5 + sp.Rational(3, 4) * d), d) == [sp.Rational(4, 9)]
# T-period version: (M,m) in t < T, (R,r) in T, (F,f) forever after a deviation (no discounting)
for T in range(2, 12):
    for t in range(1, T):
        follow = 4 * (T - t) + 3
        dev = 5 + 1 * (T - t)
        assert follow - dev == 3 * (T - t) - 2 >= 1
    assert Fr(4 * (T - 1) + 3, T) == 4 - Fr(1, T)
assert Fr(4 * 1 + 3, 2) == Fr(7, 2)
print("OK carrot-stick: NE (F,f),(R,r); 7 > 6; delta >= 1/2; mixed stick 3/4 -> delta >= 4/9; "
      "T-period average 4 - 1/T")

# ---------- 3. Discounting ----------
assert Fr(9, 10) / Fr(11, 10) == Fr(9, 11) and Fr(9, 11) > Fr(1, 4)
print("OK delta = p/(1+r) = 0.9/1.1 = 9/11")

# ---------- 4. Grim trigger ----------
assert sp.solve(sp.Eq(4, (1 - d) * 5 + d * 1), d) == [sp.Rational(1, 4)]
g, l = 5 - 4, 4 - 1
assert Fr(g, g + l) == Fr(1, 4)
# minmax of PD = 1 = NE payoff
mm1 = min(max(PD[a, b][0] for a in 'MF') for b in 'mf')
assert mm1 == 1
print("OK grim trigger: delta* = g/(g+l) = 1/4; minmax 1")

# ---------- 5. Tit-for-tat (PD: c=4, s=-1, t=5, d=1) ----------
c, s, t, dd = 4, -1, 5, 1


def tft_conditions(c, s, t, dd):
    """Thresholds (lower, upper) from the four one-stage checks of TFT."""
    return Fr(t - c, c - s), Fr(dd - s, t - dd)


echo_expr = (1 - d) * sum((t if k % 2 == 0 else s) * d ** k for k in range(200))
assert abs(float(echo_expr.subs(d, sp.Rational(1, 2))) - float((t - sp.Rational(1, 2)) /
           (1 + sp.Rational(1, 2)))) < 1e-12               # (5 - delta)/(1 + delta)
D = sp.Rational
checks = {
    'Mm': sp.solve(sp.Eq(4, (5 - d) / (1 + d)), d),
    'Mf': sp.solve(sp.Eq((5 - d) / (1 + d), 4), d),
    'Fm': sp.solve(sp.Eq((5 * d - 1) / (1 + d), 1), d),
    'Ff': sp.solve(sp.Eq(1, -(1 - d) + d * (5 - d) / (1 + d)), d),
}
assert checks == {'Mm': [D(1, 5)], 'Mf': [D(1, 5)], 'Fm': [D(1, 2)], 'Ff': [D(1, 2)]}
assert tft_conditions(4, -1, 5, 1) == (Fr(1, 5), Fr(1, 2))
# brute force on a grid: no delta satisfies all four
for k in range(1, 1000):
    x = Fr(k, 1000)
    ok = (4 >= (5 - x) / (1 + x)) and ((5 - x) / (1 + x) >= 4) and \
         ((5 * x - 1) / (1 + x) >= 1) and (1 >= -(1 - x) + x * (5 - x) / (1 + x))
    assert not ok
print("OK tit-for-tat: echo (5-delta)/(1+delta); thresholds 1/5, 1/5, 1/2, 1/2: never an SPE")

# ---------- 6. Homework: tacit collusion, a=100, b=1, c=10 ----------
a, b, mc = Fr(100), Fr(1), Fr(10)
qN = (a - mc) / (3 * b); piN = (a - mc - 2 * b * qN) * qN
qM = (a - mc) / (4 * b); piM = (a - mc - 2 * b * qM) * qM
qd = (a - mc - b * qM) / (2 * b); pid = (a - mc - b * (qd + qM)) * qd
assert (qN, piN, qM, piM, qd, pid) == (30, 900, Fr(45, 2), Fr(2025, 2), Fr(135, 4),
                                        Fr(72900, 64))
assert float(piM) == 1012.5 and float(pid) == 1139.0625 and 100 - qd - qM == Fr(175, 4)
dstar = (pid - piM) / (pid - piN)
assert dstar == Fr(9, 17) and round(float(dstar), 4) == 0.5294
A, B, C = sp.symbols('a b c', positive=True)
qN_, qM_ = (A - C) / (3 * B), (A - C) / (4 * B)
qd_ = (A - C - B * qM_) / (2 * B)
pN_ = sp.factor((A - C - 2 * B * qN_) * qN_); pM_ = sp.factor((A - C - 2 * B * qM_) * qM_)
pd_ = sp.factor((A - C - B * (qd_ + qM_)) * qd_)
assert sp.simplify(pN_ - (A - C) ** 2 / (9 * B)) == 0
assert sp.simplify(pM_ - (A - C) ** 2 / (8 * B)) == 0
assert sp.simplify(pd_ - 9 * (A - C) ** 2 / (64 * B)) == 0
assert sp.simplify((pd_ - pM_) / (pd_ - pN_)) == sp.Rational(9, 17)
# n firms: delta*(n) = (n+1)^2/(n^2+6n+1); Bertrand 1 - 1/n
n = sp.symbols('n', positive=True)
piNn = (A - C) ** 2 / (B * (n + 1) ** 2)
piMn = (A - C) ** 2 / (4 * B * n)
qdn = (A - C - B * (n - 1) * (A - C) / (2 * B * n)) / (2 * B)
pidn = B * qdn ** 2
assert sp.simplify((pidn - piMn) / (pidn - piNn) - (n + 1) ** 2 / (n ** 2 + 6 * n + 1)) == 0
f = lambda k: Fr((k + 1) ** 2, k * k + 6 * k + 1)
assert f(2) == Fr(9, 17) and f(3) == Fr(4, 7) and f(5) == Fr(9, 14) and f(10) == Fr(121, 161)
assert sp.limit((n + 1) ** 2 / (n ** 2 + 6 * n + 1), n, sp.oo) == 1
assert [1 - Fr(1, k) for k in (2, 3, 5, 10)] == [Fr(1, 2), Fr(2, 3), Fr(4, 5), Fr(9, 10)]
print("OK collusion: 30/900, 22.5/1012.5, 33.75/1139.0625, delta* = 9/17 for any (a,b,c); "
      "n firms (n+1)^2/(n^2+6n+1): 9/17, 4/7, 9/14, 121/161; Bertrand 1 - 1/n")

# ---------- 7. Real exercise: Gibbons 2.11 ----------
G211 = {('T', 'L'): (3, 1), ('T', 'C'): (0, 0), ('T', 'R'): (5, 0),
        ('M', 'L'): (2, 1), ('M', 'C'): (1, 2), ('M', 'R'): (3, 1),
        ('B', 'L'): (1, 2), ('B', 'C'): (0, 1), ('B', 'R'): (4, 4)}
assert pure_ne(G211) == [('M', 'C'), ('T', 'L')]
assert 4 + 3 == 7 > 5 + 1 == 6 and 3 + 1 < 7 and 4 + 1 == 5 > 2 + 2 and 1 + 2 < 5
assert sp.solve(sp.Eq(4 + 3 * d, 5 + d), d) == [sp.Rational(1, 2)]
outs = list(G211)
count = 0
for cont in product([('T', 'L'), ('M', 'C')], repeat=9):
    m = dict(zip(outs, cont))
    v1 = 4 + G211[m['B', 'R']][0]; v2 = 4 + G211[m['B', 'R']][1]
    if all(G211[r, 'R'][0] + G211[m[r, 'R']][0] <= v1 for r in 'TMB') and \
       all(G211['B', k][1] + G211[m['B', k]][1] <= v2 for k in 'LCR'):
        count += 1
assert count == 128
print("OK Gibbons 2.11: NE (T,L),(M,C); 7 > 6, 5 > 4; 128 of 512 continuation maps")

# ---------- 8. Real exercise: Tadelis 10.2 ----------
assert Fr(5 - 4, 5 - 0) == Fr(1, 5) and Fr(8 - 6, 8 - 0) == Fr(1, 4) and Fr(7 - 6, 7) == Fr(1, 7)
print("OK Tadelis 10.2: 1/5 and 1/4 (wrong deviation M gives 1/7)")

# ---------- 9. Real exercise: Tadelis 10.3 ----------
assert sp.solve(sp.Eq(3 * d, 1), d) == [sp.Rational(1, 3)]
cubic = sp.expand(4 - (5 * (1 - d) + (d + d ** 2) * (1 - d) + 4 * d ** 3))
assert sp.expand(-cubic - (3 * d ** 3 - 4 * d + 1)) == 0
assert sp.expand((d - 1) * (3 * d ** 2 + 3 * d - 1) - (3 * d ** 3 - 4 * d + 1)) == 0
d2 = (math.sqrt(21) - 3) / 6
assert abs(d2 - 0.263763) < 1e-6 and 1 / 3 > d2 > 1 / 4
assert round(1 / 3 - d2, 3) == 0.070 and round(d2 - 0.25, 3) == 0.014
print("OK Tadelis 10.3: delta_1 = 1/3, delta_2 = (sqrt21-3)/6 = 0.2638, grim 1/4")

# ---------- 10. Real exercise: Tadelis 10.8 ----------
# Cournot p = 200 - Q, zero cost
qn = Fr(200, 3); pin = (200 - 2 * qn) * qn
assert pin == Fr(40000, 9) and round(float(pin), 1) == 4444.4
qm = Fr(50); pim = (200 - 2 * qm) * qm
qdv = (200 - qm) / 2; pidv = (200 - qdv - qm) * qdv
assert (pim, qdv, pidv) == (5000, 75, 5625) and 200 - qdv - qm == 75
assert (pidv - pim) / (pidv - pin) == Fr(9, 17)
# Bertrand: monopoly price 100, profit 10000, split 5000; deviation sup 10000
assert max(range(201), key=lambda p: p * (200 - p)) == 100 and 100 * 100 == 10000
assert sp.solve(sp.Eq(5000 / (1 - d), 10000), d) == [sp.Rational(1, 2)]
two = sp.solve(sp.Eq(5000 * (1 + d + d ** 2), 10000), d)
assert two == [-sp.Rational(1, 2) + sp.sqrt(5) / 2]
assert round(float(two[0]), 3) == 0.618
assert Fr(1, 2) < Fr(9, 17)
print("OK Tadelis 10.8: Cournot 200/3, 40000/9, 5000, 5625 -> 9/17; Bertrand 1/2; "
      "two-period punishment (sqrt5-1)/2 = 0.618")
print("ALL CHECKS PASSED (lecture 05)")
