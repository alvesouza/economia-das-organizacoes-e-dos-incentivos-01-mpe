"""Numeric checks for Aula/advanced/lecture-06-advanced.tex (folk theorem, bargaining, Bayesian games).

Run: python -I lecture-06_check.py   (asserts every number the deck prints; prints OK lines)
"""
from fractions import Fraction as Fr
import math
import sympy as sp

d = sp.symbols('delta', positive=True)
R = sp.Rational

# ---------- 1. Tit-for-tat: knife edge and the general condition ----------
def tft(c, s, t, dd):
    """TFT is an SPE iff delta = (t-c)/(c-s) = (dd-s)/(t-dd); returns the two thresholds."""
    return Fr(t - c, c - s), Fr(dd - s, t - dd)


assert tft(4, -1, 5, 1) == (Fr(1, 5), Fr(1, 2))         # slides' PD: never
assert tft(2, -1, 3, 0) == (Fr(1, 3), Fr(1, 3))         # knife edge
knife = [sp.solve(sp.Eq(2, (3 - d) / (1 + d)), d), sp.solve(sp.Eq((3 * d - 1) / (1 + d), 0), d),
         sp.solve(sp.Eq(0, -(1 - d) + d * (3 - d) / (1 + d)), d)]
assert knife == [[R(1, 3)]] * 3
# general rows, symbolic
c, s, t, D_ = sp.symbols('c s t dd')
row_mm = sp.solve(sp.Eq(c * (1 + d), t + d * s), d)[0]
row_fm = sp.solve(sp.Eq(s + d * t, D_ * (1 + d)), d)[0]
assert sp.simplify(row_mm - (t - c) / (c - s)) == 0 and sp.simplify(row_fm - (D_ - s) / (t - D_)) == 0
ff = sp.simplify(((1 - d) * s + d * (t + d * s) / (1 + d)) * (1 + d) - (s + d * t))
assert ff == 0
print("OK TFT: knife edge 1/3 (x4); general delta = (t-c)/(c-s) = (d-s)/(t-d); PD 1/5 vs 1/2")

# ---------- 2. Folk theorem in the PD ----------
def area(pts):
    """Shoelace area of a polygon given in order."""
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                   for i in range(len(pts)))) / 2


lam = Fr(2, 5)
assert (-1 + 5 * lam, 5 - lam) == (1, Fr(23, 5))
fir = [(1, 1), (Fr(23, 5), 1), (4, 4), (1, Fr(23, 5))]
assert area(fir) == Fr(54, 5)
# (1,1) is a vertex: weights on the other three would need a negative weight
a_, b_ = sp.symbols('a b')
sol = sp.solve([4 * a_ + 4 * b_ - 1, a_ + 2 * b_ - 1], [a_, b_])
assert sol[a_] == R(-1, 2) and sol[b_] == R(3, 4)
mm = min(max({('M', 'm'): 4, ('M', 'f'): -1, ('F', 'm'): 5, ('F', 'f'): 1}[x, y] for x in 'MF')
         for y in 'mf')
assert mm == 1
# constructed: public randomization, (F,m) w.p. lam, (M,m) w.p. 1-lam
lam = Fr(1, 2)
v1, v2 = 4 + lam, 4 - 5 * lam
assert (v1, v2) == (Fr(9, 2), Fr(3, 2)) and 4 - 5 * Fr(3, 5) == 1
th = {'P1 at Mm': Fr(1, 1) / (1 + v1 - 1), 'P2 at Mm': Fr(1) / (1 + v2 - 1),
      'P2 at Fm': Fr(2) / (2 + v2 - 1)}
assert th == {'P1 at Mm': Fr(2, 9), 'P2 at Mm': Fr(2, 3), 'P2 at Fm': Fr(4, 5)}
# direct IC check on a grid
for k in range(1, 1000):
    x = Fr(k, 1000)
    ok = ((1 - x) * 4 + x * v1 >= (1 - x) * 5 + x * 1 and (1 - x) * 4 + x * v2 >= (1 - x) * 5 + x
          and (1 - x) * (-1) + x * v2 >= (1 - x) * 1 + x)
    assert ok == (x >= Fr(4, 5))
for lm in (Fr(1, 10), Fr(3, 10), Fr(1, 2), Fr(59, 100)):
    w2 = 4 - 5 * lm
    assert Fr(2) / (w2 + 1) < 1
assert Fr(2) / ((4 - 5 * Fr(3, 5)) + 1) == 1
print("OK folk: FIR corners (1,1),(23/5,1),(4,4),(1,23/5), area 54/5; (4.5,1.5) needs delta >= 4/5 "
      "(2/9, 2/3, 4/5); threshold -> 1 as lambda -> 3/5")

# ---------- 3. Ultimatum game on a grid ----------
step = Fr(1, 100)
grid = [k * step for k in range(101)]
spe = []
for accept_zero in (True, False):
    acc = lambda x1: x1 < 1 or accept_zero          # responder's share is 1 - x1
    best = max(grid, key=lambda x1: x1 if acc(x1) else 0)
    spe.append(best)
assert spe == [1, Fr(99, 100)]
print("OK ultimatum grid 0.01: two SPE, x1 = 1 and x1 = 0.99")

# ---------- 4. Finite alternating offers ----------
assert (1 - Fr(9, 10), Fr(9, 10)) == (Fr(1, 10), Fr(9, 10))
dl = Fr(9, 10)
x = [Fr(0)]
for k in range(1, 7):
    x.append(1 - dl * x[-1])
closed = [(1 - (-dl) ** k) / (1 + dl) for k in range(1, 7)]
assert x[1:] == closed
assert [float(v) for v in x[1:]] == [1.0, 0.1, 0.91, 0.181, 0.8371, 0.24661]
assert round(float(1 / (1 + dl)), 4) == 0.5263
k_ = sp.symbols('k', integer=True, positive=True)
assert sp.simplify(1 - d * (1 - (-d) ** (k_ - 1)) / (1 + d) - (1 - (-d) ** k_) / (1 + d)) == 0
# asymmetric: two-step recursion converges to (1 - d2)/(1 - d1 d2)
d1, d2 = Fr(9, 10), Fr(8, 10)
xs = Fr(1)
for _ in range(400):
    xs = 1 - d2 * (1 - d1 * xs)
assert abs(xs - Fr(5, 7)) < Fr(1, 10 ** 12) and (1 - d2) / (1 - d1 * d2) == Fr(5, 7)
assert d2 * (1 - d1) / (1 - d1 * d2) == Fr(2, 7)
print("OK alternating offers: (0.1, 0.9); x^s = (1-(-d)^s)/(1+d): 1, .1, .91, .181, .8371, .24661 "
      "-> .5263; (0.9,0.8) -> 5/7, 2/7")

# ---------- 5. Rubinstein: Shaked-Sutton bounds and frequent offers ----------
D1, D2, M1 = sp.symbols('d1 d2 M1', positive=True)
assert sp.simplify(sp.solve(sp.Eq(M1, 1 - D2 * (1 - D1 * M1)), M1)[0] - (1 - D2) / (1 - D1 * D2)) == 0
assert sp.simplify((1 - d) / (1 - d * d) - 1 / (1 + d)) == 0
r1, r2 = 0.05, 0.10
share = lambda Dt: (1 - math.exp(-r2 * Dt)) / (1 - math.exp(-(r1 + r2) * Dt))
assert round(share(1), 4) == 0.6832 and round(share(0.1), 4) == 0.6683
assert abs(share(1e-6) - 2 / 3) < 1e-6
Dl, a1, a2 = sp.symbols('Delta r1 r2', positive=True)
lim = sp.limit((1 - sp.exp(-a2 * Dl)) / (1 - sp.exp(-(a1 + a2) * Dl)), Dl, 0)
assert sp.simplify(lim - a2 / (a1 + a2)) == 0
print("OK Rubinstein: M1 = m1 = (1-d2)/(1-d1 d2); r = (.05,.10): .6832 (Delta 1), .6683 (0.1) -> 2/3")

# ---------- 6. Nash bargaining ----------
xx = sp.symbols('x')
nbs = sp.solve(sp.diff((xx - R(1, 5)) * (1 - xx - R(1, 10)), xx), xx)
assert nbs == [R(11, 20)]
al = R(2, 3)
assert sp.solve(sp.diff(al * sp.log(xx) + (1 - al) * sp.log(1 - xx), xx), xx) == [al]
print("OK NBS: d = (0.2, 0.1) -> x1 = 0.55; weights 2/3 -> 2/3")

# ---------- 7. Munich ----------
p = Fr(6, 10)
UC, UN = p * 3 + (1 - p) * 1, p * 2 + (1 - p) * 2
assert (UC, UN) == (Fr(11, 5), 2)
pp = sp.symbols('p')
assert sp.solve(sp.Eq(3 * pp + (1 - pp), 2), pp) == [R(1, 2)]
# Hitler's best replies: friendly (3,4 | 2,1), belligerent (4,2 | 3,1)
assert 4 > 3 and 2 > 1 and 4 > 2 and 3 > 1
print("OK Munich: U(C) = 2.2, U(N) = 2; concede iff Pr(friendly) >= 1/2")

# ---------- 8. Outsourcing ----------
assert sp.solve(sp.Eq(4 * pp - 2, -pp), pp) == [R(2, 5)]
val = lambda q: max(4 * q - 2, -q)
assert val(Fr(3, 10)) == Fr(-3, 10) and val(Fr(1, 2)) == 0 and val(Fr(1, 2)) - val(Fr(3, 10)) == Fr(3, 10)
print("OK outsourcing: hire iff p >= 2/5; certification 0.3 -> 0.5 worth 0.3")

# ---------- 9. Cournot with private costs (homework form) ----------
th = {8: Fr(1, 2), 12: Fr(1, 2)}
Eth = sum(k * v for k, v in th.items())
q = {k: Fr(k, 2) - (2 * Eth - Eth) / 6 for k in th}
Eq_ = sum(q[k] * v for k, v in th.items())
assert Eth == 10 and q == {8: Fr(7, 3), 12: Fr(13, 3)} and Eq_ == Fr(10, 3)
for k in th:
    assert q[k] == (k - Eq_) / 2                         # best reply to E[q_j]
T1, T2, E1, E2 = sp.symbols('theta1 theta2 E1 E2')
Eq1, Eq2 = sp.symbols('Eq1 Eq2')
solE = sp.solve([sp.Eq(Eq1, (E1 - Eq2) / 2), sp.Eq(Eq2, (E2 - Eq1) / 2)], [Eq1, Eq2])
assert sp.simplify(solE[Eq1] - (2 * E1 - E2) / 3) == 0
assert sp.simplify((T1 - solE[Eq2]) / 2 - (T1 / 2 - (2 * E2 - E1) / 6)) == 0
print("OK Cournot private costs: q = theta/2 - (2E[theta_j] - E[theta_i])/6; {8,12}: 7/3, 13/3, mean 10/3")

# ---------- 10. Real exercise: Munoz-Garcia Ch. 6 Ex. 9 ----------
G = {('U', 'L'): (9, 9), ('U', 'R'): (1, 10), ('D', 'L'): (10, 1), ('D', 'R'): (7, 7)}
assert all(G['D', y][0] > G['U', y][0] for y in 'LR') and all(G[x, 'R'][1] > G[x, 'L'][1] for x in 'UD')
w = (Fr(3, 7), Fr(2, 7), Fr(2, 7))
pts = [(9, 9), (1, 10), (10, 1)]
assert tuple(sum(wi * pt[j] for wi, pt in zip(w, pts)) for j in range(2)) == (7, 7)
assert 10 - Fr(7 - 1, 8) == Fr(37, 4)
assert area([(7, 7), (Fr(37, 4), 7), (9, 9), (7, Fr(37, 4))]) == Fr(9, 2)
assert sp.solve(sp.Eq(9, 10 * (1 - d) + 7 * d), d) == [R(1, 3)]
print("OK MG 6.9: NE (D,R) 7 = minmax; (7,7) = 3/7,2/7,2/7 mix; FIR corner 37/4, area 9/2; delta >= 1/3")

# ---------- 11. Real exercise: Tadelis 11.5 ----------
x1 = 1 - D2 * (1 - D1)
assert sp.expand(x1 - D1 ** 2 - (1 - D1) * (1 + D1 - D2)) == 0
ed = sp.expand(x1.subs({D1: d, D2: d}) - (1 - x1.subs({D1: d, D2: d})))
assert sp.expand(ed - ((1 - d) ** 2 + d ** 2)) == 0
assert ed.subs(d, R(1, 2)) == R(1, 2) and x1.subs({D1: R(1, 2), D2: R(1, 2)}) == R(3, 4)
assert 1 - Fr(1) / (2 * Fr(9, 10)) == Fr(4, 9) and Fr(9, 10) * (1 - Fr(2, 10)) == Fr(72, 100)
assert 1 - Fr(7, 10) * (1 - Fr(9, 10)) == Fr(93, 100)
print("OK Tadelis 11.5: v1 = 1 - d2(1-d1); equal-delta edge (1-d)^2+d^2 >= 1/2; cutoff 4/9; v2 = 0.72")

# ---------- 12. Real exercise: Gibbons 2.20 ----------
ss = 1 / (1 + d)
assert sp.simplify(1 - ss - d * ss) == 0 and sp.simplify(1 - d * ss - ss) == 0
for dv in (R(1, 2), R(3, 4), R(9, 10)):
    assert dv ** 2 / (1 + dv) < 1 / (1 + dv)
assert sp.solve(sp.Eq(xx, 1 - d * (1 - d * xx)), xx) == [1 / (1 + d)]
print("OK Gibbons 2.20: s* = 1/(1+delta), 1 - s* = delta s*, rejected offer gives delta^2 s* < s*")

# ---------- 13. Real exercise: Tadelis 12.2 ----------
a, b, cL, cH, mu = Fr(10), Fr(1), Fr(1), Fr(3), Fr(2, 5)
cbar = mu * cL + (1 - mu) * cH
qbar = (a - cbar) / (3 * b)
qL = (2 * a - 3 * cL + cbar) / (6 * b); qH = (2 * a - 3 * cH + cbar) / (6 * b)
assert (cbar, qbar, qL, qH) == (Fr(11, 5), Fr(13, 5), Fr(16, 5), Fr(11, 5))
assert mu * qL + (1 - mu) * qH == qbar
assert qL == (a - cL - b * qbar) / (2 * b) and qH == (a - cH - b * qbar) / (2 * b)
assert (a - 1) / 3 == 3 and (a - 3) / 3 == Fr(7, 3)
A, B, CL, CH, MU = sp.symbols('a b c_L c_H mu', positive=True)
qlL, qlH = sp.symbols('qL qH')
cb = MU * CL + (1 - MU) * CH
solq = sp.solve([sp.Eq(qlL, (A - CL - B * (MU * qlL + (1 - MU) * qlH)) / (2 * B)),
                 sp.Eq(qlH, (A - CH - B * (MU * qlL + (1 - MU) * qlH)) / (2 * B))], [qlL, qlH])
assert sp.simplify(solq[qlL] - ((A - CL) / (3 * B) + (1 - MU) * (CH - CL) / (6 * B))) == 0
assert sp.simplify(solq[qlH] - ((A - CH) / (3 * B) - MU * (CH - CL) / (6 * B))) == 0
print("OK Tadelis 12.2: cbar 11/5, qbar 13/5, q(cL) 16/5, q(cH) 11/5 (complete info 3, 7/3)")
print("ALL CHECKS PASSED (lecture 06)")
