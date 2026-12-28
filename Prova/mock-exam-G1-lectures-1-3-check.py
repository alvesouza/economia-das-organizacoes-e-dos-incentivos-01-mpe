"""Checks every result of Prova/mock-exam-G1-lectures-1-3.tex (Lectures 1-3).

Run: python -X utf8 Prova/mock-exam-G1-lectures-1-3-check.py
Aborts with AssertionError on the first mismatch; prints "all checks passed" otherwise.
"""
import itertools
import random
from fractions import Fraction as Fr
from math import comb

import sympy as sp

random.seed(1)
close = lambda x, y, tol=1e-9: abs(x - y) < tol


def iesds(u1, u2, rows, cols):
    """Pure-strategy IESDS (strict dominance by another pure strategy), all players each round."""
    R, C = list(rows), list(cols)
    while True:
        dR = [r for r in R if any(all(u1[(s, c)] > u1[(r, c)] for c in C) for s in R if s != r)]
        dC = [c for c in C if any(all(u2[(r, d)] > u2[(r, c)] for r in R) for d in C if d != c)]
        if not dR and not dC:
            return R, C
        R = [r for r in R if r not in dR]
        C = [c for c in C if c not in dC]


def pure_ne(u1, u2, rows, cols):
    return [(r, c) for r in rows for c in cols
            if all(u1[(r, c)] >= u1[(s, c)] for s in rows) and all(u2[(r, c)] >= u2[(r, d)] for d in cols)]


# ---------------- Block 1 ----------------
# Q1a: PD with fine f paid to the other player by each defector. C strictly dominant iff f > max(T-R, P-S).
for _ in range(2000):
    S_, P_, R_, T_ = sorted(random.uniform(-10, 10) for _ in range(4))
    f = random.uniform(0, 25)
    u = {('C', 'C'): R_, ('C', 'D'): S_ + f, ('D', 'C'): T_ - f, ('D', 'D'): P_}
    dom = u[('C', 'C')] > u[('D', 'C')] and u[('C', 'D')] > u[('D', 'D')]
    assert dom == (f > max(T_ - R_, P_ - S_))
    # distractors differ from the key on some draw
# Distractors differ from the key: T=5,R=4,P=2,S=-2 -> key max(1,4)=4; A: T-R=1;
# C: max(T-R,(P-S)/2)=2; D: (T-R)+(P-S)=5; E: T-S=7.
T_, R_, P_, S_ = 5, 4, 2, -2
key = max(T_ - R_, P_ - S_)
assert key == 4 and len({key, T_ - R_, max(T_ - R_, (P_ - S_) / 2), (T_ - R_) + (P_ - S_), T_ - S_}) == 5

# Q1b: 3x3 game with parameter x.
def game1b(x):
    rows, cols = ['T', 'M', 'B'], ['L', 'C', 'R']
    u1 = {('T', 'L'): 3, ('T', 'C'): 1, ('T', 'R'): 0, ('M', 'L'): 1, ('M', 'C'): 2, ('M', 'R'): 0,
          ('B', 'L'): 0, ('B', 'C'): 1, ('B', 'R'): 4}
    u2 = {('T', 'L'): 2, ('T', 'C'): 3, ('T', 'R'): 1, ('M', 'L'): x, ('M', 'C'): 1, ('M', 'R'): 0,
          ('B', 'L'): 1, ('B', 'C'): 2, ('B', 'R'): 1}
    return u1, u2, rows, cols

for x in [-3, 0, 0.5, 0.99]:
    assert iesds(*game1b(x)) == (['M'], ['C']), x
for x in [1, 1.5, 2, 3, 10]:
    assert iesds(*game1b(x)) == (['T', 'M'], ['L', 'C']), x
# T/F 2c counterexample: x<1 unique survivor (M,C) but M is not dominant for player 1 (T beats M vs L).
u1, u2, *_ = game1b(0)
assert u1[('T', 'L')] > u1[('M', 'L')]

# Q3: consortium. u_i(T)-u_i(N) = d-k (+ F(n-1)/n with redistributed fines).
n, k, d, F = sp.symbols('n k d F', positive=True)
m_others = sp.symbols('m', nonnegative=True)
uN = -d * (m_others + 1) - F + F * (m_others + 1) / n
uT = -k - d * m_others + F * m_others / n
diff = sp.simplify(uT - uN)
assert sp.simplify(diff - (d - k + F * (n - 1) / n)) == 0
Fstar = sp.solve(sp.Eq(diff, 0), F)[0]
assert sp.simplify(Fstar - n * (k - d) / (n - 1)) == 0
assert Fr(5 * (10 - 3), 4) == Fr(35, 4)  # 8.75
assert sp.diff(Fstar, k).equals(n / (n - 1)) and sp.diff(Fstar, d).equals(-n / (n - 1))
assert sp.simplify(sp.diff(Fstar, n) + (k - d) / (n - 1) ** 2) == 0
assert sp.limit(Fstar, n, sp.oo) == k - d

# Q3b: Pareto optimal profiles when d<k<nd are exactly those with m < k/d dumpers (brute force).
def pareto_optimal_counts(nn, kk, dd):
    profs = list(itertools.product([0, 1], repeat=nn))  # 1 = dump
    pay = lambda s: [-(dd * sum(s)) - (0 if s[i] else kk) for i in range(nn)]
    P = {s: pay(s) for s in profs}
    po = set()
    for s in profs:
        dominated = any(all(a >= b for a, b in zip(P[t], P[s])) and any(a > b for a, b in zip(P[t], P[s]))
                        for t in profs)
        if not dominated:
            po.add(sum(s))
    return po

assert pareto_optimal_counts(5, 10, 3) == {0, 1, 2, 3}
for _ in range(40):
    nn = random.randint(2, 6)
    dd = random.uniform(0.5, 3)
    kk = random.uniform(dd * 1.05, nn * dd * 0.95)
    po = pareto_optimal_counts(nn, kk, dd)
    assert po == {m for m in range(nn + 1) if dd * m < kk}, (nn, kk, dd, po)

# Q4b: order of elimination of weakly dominated strategies matters.
v1 = {('T', 'L'): 3, ('T', 'R'): 1, ('M', 'L'): 3, ('M', 'R'): 5, ('B', 'L'): 1, ('B', 'R'): 5}
v2 = {('T', 'L'): 2, ('T', 'R'): 1, ('M', 'L'): 2, ('M', 'R'): 2, ('B', 'L'): 1, ('B', 'R'): 2}
weak = lambda u, s, t, opp: all(u(s, o) >= u(t, o) for o in opp) and any(u(s, o) > u(t, o) for o in opp)
row, col = (lambda r, c: v1[(r, c)]), (lambda c, r: v2[(r, c)])
assert weak(row, 'M', 'T', 'LR') and weak(row, 'M', 'B', 'LR')
assert weak(col, 'R', 'L', 'MB') and {(v1[(r, 'R')], v2[(r, 'R')]) for r in 'MB'} == {(5, 2)}
assert weak(col, 'L', 'R', 'TM') and {(v1[(r, 'L')], v2[(r, 'L')]) for r in 'TM'} == {(3, 2)}
# Q4c: partnership, value 4 per unit of effort shared equally, cost c.  Q4d: ten rounds against grim play.
part = lambda e, o, c: 2 * (e + o) - c * e
assert [part(e, o, 3) for e, o in ((1, 1), (1, 0), (0, 1), (0, 0))] == [1, -1, 2, 0]
assert [part(e, o, 1) for e, o in ((1, 1), (1, 0), (0, 1), (0, 0))] == [3, 1, 2, 0]
assert 9 * part(1, 1, 3) + part(0, 1, 3) == 11 and part(0, 1, 3) + 9 * part(0, 0, 3) == 2

# ---------------- Block 2 ----------------
# Q5a: Bertrand, c1 < c2, ties to firm 1. Pure NE = {(p,p): c1 <= p <= c2}. Grid check.
c1, c2 = 2.0, 5.0
Q = lambda p: max(0.0, 20 - p)               # p^m(c1) = 11 > c2
grid = [round(0.25 * i, 2) for i in range(0, 61)]
def prof(p1, p2):
    if p1 <= p2:
        return (p1 - c1) * Q(p1), 0.0
    return 0.0, (p2 - c2) * Q(p2)
ne = [(p1, p2) for p1 in grid for p2 in grid
      if prof(p1, p2)[0] >= max(prof(x, p2)[0] for x in grid) - 1e-12
      and prof(p1, p2)[1] >= max(prof(p1, x)[1] for x in grid) - 1e-12]
# On a price grid with tick 0.25 firm 2 cannot undercut c2+tick profitably, so the grid set runs one
# tick past c2; as the tick shrinks this converges to the continuous answer [c1, c2].
assert ne == [(p, p) for p in grid if c1 <= p <= c2 + 0.25], ne

# Q5b: generalized RPS, win w, loss -1. Unique NE uniform, value (w-1)/3. Support enumeration.
def rps_ne(w):
    A = [[0, -1, w], [w, 0, -1], [-1, w, 0]]        # row payoff; symmetric game: column's payoff at (row j, col i) is A[i][j]
    eqs, free = [], []
    for k1 in range(1, 4):
        for S1 in itertools.combinations(range(3), k1):
            for k2 in range(1, 4):
                for S2 in itertools.combinations(range(3), k2):
                    # column mix y on S2 makes row indifferent on S1; row mix x on S1 makes column indiff on S2
                    y = sp.symbols('y0:3'); x = sp.symbols('x0:3'); v, z = sp.symbols('v z')
                    e = [sp.Eq(sum(A[i][j] * y[j] for j in S2), v) for i in S1]
                    e += [sp.Eq(sum(A[i][j] * x[j] for j in S1), z) for i in S2]
                    e += [sp.Eq(sum(y[j] for j in S2), 1), sp.Eq(sum(x[j] for j in S1), 1)]
                    unk = [y[j] for j in S2] + [x[j] for j in S1] + [v, z]
                    sol = sp.solve(e, unk, dict=True)
                    for s in sol:
                        X = [sp.sympify(s.get(x[j], 0)) for j in range(3)]
                        Y = [sp.sympify(s.get(y[j], 0)) for j in range(3)]
                        if len(s) < len(unk) or not all(val.is_number for val in X + Y):
                            free.append((S1, S2))     # underdetermined system: would signal a continuum
                            continue
                        if min(X + Y) < 0:
                            continue
                        rowpay = [sum(A[i][j] * Y[j] for j in range(3)) for i in range(3)]
                        colpay = [sum(A[i][j] * X[j] for j in range(3)) for i in range(3)]
                        if max(rowpay) <= s[v] + 1e-12 and max(colpay) <= s[z] + 1e-12:
                            eqs.append((tuple(X), tuple(Y), s[v]))
    assert not free, free
    return set(eqs)

for w in [sp.Rational(1, 2), sp.Integer(1), sp.Integer(2), sp.Integer(5)]:
    eqs = rps_ne(w)
    third = sp.Rational(1, 3)
    assert eqs == {((third,) * 3, (third,) * 3, (w - 1) / 3)}, (w, eqs)

# Q6c: (B, 1/2 L + 1/2 R) is a NE although B is not a best response to L or R.
u1 = {('T', 'L'): 3, ('T', 'R'): 0, ('M', 'L'): 0, ('M', 'R'): 3, ('B', 'L'): 2, ('B', 'R'): 2}
u2 = {('T', 'L'): 1, ('T', 'R'): 0, ('M', 'L'): 0, ('M', 'R'): 1, ('B', 'L'): 1, ('B', 'R'): 1}
assert u1[('B', 'L')] < u1[('T', 'L')] and u1[('B', 'R')] < u1[('M', 'R')]
assert 2 > 0.5 * 3 and u2[('B', 'L')] == u2[('B', 'R')]

# Q7: penalty kicks.
AL, aL, AR, aR = sp.symbols('A_L a_L A_R a_R', positive=True)
x_, y_ = sp.symbols('x y')
xs = sp.solve(sp.Eq(x_ * aL + (1 - x_) * AR, x_ * AL + (1 - x_) * aR), x_)[0]
ys = sp.solve(sp.Eq(y_ * aL + (1 - y_) * AL, y_ * AR + (1 - y_) * aR), y_)[0]
D = (AL - aL) + (AR - aR)
V = sp.simplify(ys * aL + (1 - ys) * AL)
assert sp.simplify(xs - (AR - aR) / D) == 0
assert sp.simplify(ys - (AL - aR) / D) == 0
assert sp.simplify(V - (AL * AR - aL * aR) / D) == 0
expected = {
    (xs, AL): -(AR - aR), (xs, aL): (AR - aR), (xs, AR): (AL - aL), (xs, aR): -(AL - aL),
    (ys, AL): (AR - aL), (ys, aL): (AL - aR), (ys, AR): -(AL - aR), (ys, aR): -(AR - aL),
    (V, AL): (AR - aR) * (AR - aL), (V, aL): (AR - aR) * (AL - aR),
    (V, AR): (AL - aL) * (AL - aR), (V, aR): (AL - aL) * (AR - aL),
}
for (f, var), num in expected.items():
    assert sp.simplify(sp.diff(f, var) - num / D ** 2) == 0, (f, var)
base = {AL: sp.Rational(95, 100), aL: sp.Rational(60, 100), AR: sp.Rational(90, 100), aR: sp.Rational(50, 100)}
assert (xs.subs(base), ys.subs(base), V.subs(base)) == (sp.Rational(8, 15), sp.Rational(3, 5), sp.Rational(37, 50))
new = dict(base); new[aL] = sp.Rational(70, 100)
assert (xs.subs(new), ys.subs(new), V.subs(new)) == (sp.Rational(8, 13), sp.Rational(9, 13), sp.Rational(101, 130))
assert close(float(sp.Rational(8, 13)), 0.6153846, 1e-6) and close(float(sp.Rational(101, 130)), 0.7769231, 1e-6)

# Q8c: P = 100 - Q, c = 10, sequential outputs.
fol = lambda x: Fr(90 - x) / 2
prof = lambda x, y: (90 - x - y) * x
assert max(range(0, 91), key=lambda x: prof(x, fol(x))) == 45 and fol(45) == Fr(45, 2)
assert prof(45, fol(45)) == Fr(2025, 2) and prof(fol(45), 45) == Fr(2025, 4)
assert prof(30, 30) == 900 and prof(45, 30) == 675 and 100 - 45 - fol(45) == Fr(65, 2)
# Q8d: monitoring game, effort cost 2, monitoring cost 1, value v of work, wage w.
for w, qm, ps in ((10, Fr(1, 5), Fr(1, 10)), (20, Fr(1, 10), Fr(1, 20))):
    assert w - 2 == (1 - qm) * w
    for v in (25, 40):
        assert (1 - ps) * (v - w) - 1 == (1 - ps) * (v - w) + ps * (-w)

# ---------------- Block 3 ----------------
# Q9b: bonus game. SPE (Low; no, no); 45% bonus after High makes High a best response; High is not dominated.
bon = {('H', 1): (3, 3), ('H', 0): (0, 5), ('L', 1): (5, 0), ('L', 0): (1, 1)}
last = {e: max((0, 1), key=lambda b: bon[(e, b)][1]) for e in 'HL'}
assert last == {'H': 0, 'L': 0} and bon[('L', 0)][0] > bon[('H', 0)][0]
assert Fr(45, 100) * 3 == Fr(27, 20) > bon[('L', 0)][0] and bon[('H', 1)][0] > bon[('L', 0)][0]

# Q11: entry deterrence with sunk capacity.
M, Dd, F0, g, K, DE, Lo = 10, 4, 1, 5, 3, 2, 1
assert F0 < Dd < F0 + g and K < M - Dd           # observable: invest and deter
assert M - K == 7 and M - K - Dd == 3
assert F0 + g - K < Dd                             # unobservable, K=3: no investment, entry
K1 = 1
assert F0 + g - K1 > Dd
beta = Fr(DE, DE + Lo); eps = Fr(K1, F0 + g - Dd)
assert beta == Fr(2, 3) and eps == Fr(1, 2)
assert beta * (-Lo) + (1 - beta) * DE == 0
assert eps * Dd + (1 - eps) * M == eps * (F0 + g - K1) + (1 - eps) * (M - K1) == 7

# Q12: endogenous timing.
a2, c2s, b2 = 100, 10, 1
S2 = Fr((a2 - c2s) ** 2, b2)
piC, piL, piF = S2 / 9, S2 / 8, S2 / 16
assert (piC, piL, piF) == (900, Fr(2025, 2), Fr(2025, 4))
assert S2 / 72 == Fr(225, 2) and S2 * 7 / 144 == Fr(1575, 4)
assert piC - piF == S2 * 7 / 144 and piL - piC == S2 / 72
e = 200
pE = sp.Rational(14, 45)
lhs = pE * (piC - e) + (1 - pE) * (piL - e)
rhs = pE * piF + (1 - pE) * piC
assert sp.simplify(lhs - rhs) == 0
# symbolic Stackelberg / Cournot profits
aa, bb, cc, q1 = sp.symbols('a b c q1', positive=True)
q2r = (aa - cc - bb * q1) / (2 * bb)
lead = sp.solve(sp.diff((aa - bb * (q1 + q2r) - cc) * q1, q1), q1)[0]
assert sp.simplify(lead - (aa - cc) / (2 * bb)) == 0
assert sp.simplify((aa - bb * (lead + q2r.subs(q1, lead)) - cc) * lead - (aa - cc) ** 2 / (8 * bb)) == 0
assert sp.simplify((aa - bb * (lead + q2r.subs(q1, lead)) - cc) * q2r.subs(q1, lead) - (aa - cc) ** 2 / (16 * bb)) == 0

# Q12d: closed form p* = (eps - S/72)/(5S/144).
assert sp.Rational(200 - Fr(225, 2)) / (5 * sp.Rational(8100) / 144) == pE

print("all checks passed")
