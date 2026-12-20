"""Numeric checks for Aula/advanced/lecture-09-advanced.tex (mechanism design and screening).

Run: python -I lecture-09_check.py   (asserts every number the deck prints; prints OK lines)
"""
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

# ---------- 1. Two-type screening, slides' example: c = q^2/2, thL = 1, thH = 2 ----------
thL, thH = Fr(1), Fr(2)
D = thH - thL
cost = lambda q: q * q / 2


def menu(aH):
    """Closed-form optimal menu (IR_L, IC_H binding; corner q_L = 0 when aH >= thL/thH)."""
    aL = 1 - aH
    qH = thH                                   # c'(qH) = qH = thH
    qL = max(Fr(0), thL - aH / aL * D)          # c'(qL) = qL = thL - (aH/aL) D
    pL = thL * qL
    pH = thH * qH - D * qL
    profit = aH * (pH - cost(qH)) + aL * (pL - cost(qL))
    ci = aH * thH**2 / 2 + aL * thL**2 / 2      # complete information profit
    return qL, qH, pL, pH, D * qL, profit, ci


# complete information benchmark (1,1), (2,4); high type gains 1 by taking (1,1)
assert (thL * thL, thH * thH) == (1, 4) and thH * 1 - 1 == 1
table = {Fr(1, 10): (Fr(8, 9), Fr(28, 9), Fr(5, 9), Fr(13, 20)),
         Fr(1, 4): (Fr(2, 3), Fr(10, 3), Fr(2, 3), Fr(7, 8)),
         Fr(1, 3): (Fr(1, 2), Fr(7, 2), Fr(3, 4), Fr(1)),
         Fr(1, 2): (Fr(0), Fr(4), Fr(1), Fr(5, 4)),
         Fr(2, 3): (Fr(0), Fr(4), Fr(4, 3), Fr(3, 2))}
for aH, (qL, pH, prof, ci) in table.items():
    m = menu(aH)
    assert (m[0], m[3], m[5], m[6]) == (qL, pH, prof, ci), (aH, m)
    assert m[4] == qL                           # rent = (thH - thL) qL with D = 1
    # constraints: IR_L, IC_H bind; IR_H, IC_L hold
    qLm, qHm, pLm, pHm = m[:4]
    assert thL * qLm - pLm == 0
    assert thH * qHm - pHm == thH * qLm - pLm
    assert thH * qHm - pHm >= 0 and thL * qLm - pLm >= thL * qHm - pHm
print("OK two-type table", {str(k): [str(x) for x in v] for k, v in table.items()})

# alpha_H = 1/4: decomposition of the 5/24 gap, slack of IC_L, undistorted menu
qL, qH, pL, pH, rent, prof, ci = menu(Fr(1, 4))
assert ci - prof == Fr(5, 24)
assert Fr(1, 4) * rent == Fr(1, 6)                                 # expected rent (transfer)
dwl = (thL * 1 - cost(Fr(1))) - (thL * qL - cost(qL))
assert dwl == Fr(1, 18) and Fr(3, 4) * dwl == Fr(1, 24)            # deadweight loss
assert (thL * qL - pL) - (thL * qH - pH) == Fr(4, 3)              # IC_L slack by 4/3
undist = Fr(1, 4) * (thH * 2 - D * 1 - cost(Fr(2))) + Fr(3, 4) * (thL * 1 - cost(Fr(1)))
assert undist == Fr(5, 8) and prof - undist == Fr(1, 24)
print("OK alpha_H=1/4: gap 5/24 = rent 1/6 + DWL 1/24; undistorted menu 5/8")

# exclusion threshold aH >= thL/thH = 1/2 and profit at the corner = aH * thH^2/2
assert menu(Fr(1, 2))[0] == 0 and menu(Fr(49, 100))[0] > 0
assert all(menu(a)[5] == a * thH**2 / 2 for a in (Fr(1, 2), Fr(2, 3)))

# brute force on a 1/12 grid (no binding constraint assumed), alpha_H = 1/4
g = np.arange(0, 37) / 12.0          # q in [0, 3]
pg = np.arange(0, 73) / 12.0         # p in [0, 6]
QL, QH, PL, PH = np.meshgrid(g, g, pg, pg, indexing="ij", sparse=True)
ok = ((1 * QL - PL >= -1e-12) & (2 * QH - PH >= -1e-12)
      & (1 * QL - PL >= 1 * QH - PH - 1e-12) & (2 * QH - PH >= 2 * QL - PL - 1e-12))
val = np.where(ok, 0.25 * (PH - QH**2 / 2) + 0.75 * (PL - QL**2 / 2), -np.inf)
i = np.unravel_index(np.argmax(val), val.shape)
assert abs(val[i] - 2 / 3) < 1e-12 and np.allclose([g[i[0]], g[i[1]], pg[i[2]], pg[i[3]]],
                                                    [2 / 3, 2, 2 / 3, 10 / 3])
print("OK brute force: menu (2/3, 2/3), (2, 10/3), profit 2/3")

# ---------- 2. Continuum of types: theta ~ U[0,1], c = q^2/2 ----------
t, s, q = sp.symbols("theta s q", nonnegative=True)
virt = t - (1 - t) / 1                        # theta - (1-F)/f
assert sp.simplify(virt - (2 * t - 1)) == 0
qs = 2 * t - 1                                # served for theta >= 1/2
U = sp.integrate(2 * s - 1, (s, sp.Rational(1, 2), t))
assert sp.expand(U - (t - sp.Rational(1, 2))**2) == 0
T = sp.expand(t * qs - U)
assert sp.simplify(T - (t**2 - sp.Rational(1, 4))) == 0
Tq = sp.expand(T.subs(t, (1 + q) / 2))
assert sp.simplify(Tq - (q / 2 + q**2 / 4)) == 0
profit_c = sp.integrate(T - qs**2 / 2, (t, sp.Rational(1, 2), 1))
ci_c = sp.integrate(t**2 / 2, (t, 0, 1))
assert profit_c == sp.Rational(1, 12) and ci_c == sp.Rational(1, 6)
# IC check on a grid: type theta facing tariff T(q) = q/2 + q^2/4 picks q = max(0, 2 theta - 1)
qq = np.linspace(0, 1, 2001)
for th in np.linspace(0, 1, 41):
    best = qq[np.argmax(th * qq - (qq / 2 + qq**2 / 4))]
    assert abs(best - max(0.0, 2 * th - 1)) < 1e-3
print("OK continuum: q = 2theta-1 (theta>=1/2), T(q) = q/2 + q^2/4, profit 1/12 vs 1/6")

# ---------- 3. Myerson optimal auction: 2 bidders U[0,1] ----------
m = sp.symbols("m")
rev_opt = sp.integrate((2 * m - 1) * 2 * m, (m, sp.Rational(1, 2), 1))   # E[max psi^+]
rev_spa = sp.integrate(2 * m * (1 - m) * 1, (m, 0, 1))                    # E[min] = 1/3
assert rev_opt == sp.Rational(5, 12) and rev_spa == sp.Rational(1, 3)
rng = np.random.default_rng(0)
v = rng.random((400000, 2))
hi, lo = v.max(1), v.min(1)
r = 0.5
rev_sim = np.where(hi < r, 0.0, np.maximum(lo, r)).mean()   # second price with reserve 1/2
assert abs(rev_sim - 5 / 12) < 3e-3
print("OK Myerson: reserve 1/2, revenue 5/12 vs 1/3; simulated", round(rev_sim, 4))

# ---------- 4. Clarke pivot, public project (6, -3, -2) ----------
vals = [6, -3, -2]
build = sum(vals) >= 0
taxes = []
for i in range(3):
    others = [vals[j] for j in range(3) if j != i]
    with_i = sum(others) if build else 0
    without_i = sum(others) if sum(others) >= 0 else 0
    taxes.append(with_i - without_i)
assert build and taxes == [-5, 0, 0] and sum(taxes) == -5
# player 1's payoff vs report r: built iff r - 5 >= 0, then pays 5
pay = lambda rep: (6 - 5) if rep - 5 >= 0 else 0
assert pay(6) == 1 and pay(4.9) == 0 and max(pay(x / 10) for x in range(-100, 200)) == 1
print("OK pivot: taxes (-5, 0, 0), budget surplus 5")

# ---------- 5. Real exercises ----------
# Tadelis 14.1: ranks (lower = better)
r2p = {"C": 0, "B": 1, "A": 2}
r2pp = {"B": 0, "A": 1, "C": 2}


def truthful(fp, fpp):
    return r2p[fp] <= r2p[fpp] and r2pp[fpp] <= r2pp[fp]


assert not truthful("B", "A") and truthful("C", "A") and truthful("B", "B")
print("OK Tadelis 14.1: (a) no, (b) yes, (c) yes (weakly)")

# Cabral 6.11 (millions of consumers, dollars; unit cost 100)
H, c0 = 0.8, 100
for L, a, b in ((1.5, 345, 445), (0.3, 280, 265)):
    single = max(H * (450 - c0), (H + L) * (250 - c0))
    pb = 450 - (325 - 250)                      # IC_H binds: 450 - pb = 325 - 250
    two = H * (pb - c0) + L * (250 - c0)
    assert round(single) == a and round(two) == b and pb == 375
assert round(1.1 * 150) == 165                  # (c): price 250 to all 1.1M
print("OK Cabral 6.11: 345 / 445 ; 280 / 265 (drop wired)")

# Cabral 6.15
p, p1 = sp.symbols("p p1")
CS1 = (1 - p) ** 2 / 2
lin = sp.Rational(1, 2) * p * (3 * (1 - p))
assert sp.solve(sp.diff(lin, p), p) == [sp.Rational(1, 2)] and lin.subs(p, sp.Rational(1, 2)) == sp.Rational(3, 8)
tpt = CS1 + sp.Rational(3, 2) * p * (1 - p)
pstar = sp.solve(sp.diff(tpt, p), p)[0]
assert pstar == sp.Rational(1, 4) and CS1.subs(p, pstar) == sp.Rational(9, 32) and tpt.subs(p, pstar) == sp.Rational(9, 16)
f1 = (1 - p1) ** 2 / 2
f2 = 1 - (1 - p1) ** 2 + f1                     # IC_2 binds with p2 = 0
menu_pi = sp.Rational(1, 2) * (f1 + p1 * (1 - p1) + f2)
p1s = sp.solve(sp.diff(menu_pi, p1), p1)[0]
assert p1s == sp.Rational(1, 2) and f1.subs(p1, p1s) == sp.Rational(1, 8)
assert f2.subs(p1, p1s) == sp.Rational(7, 8) and menu_pi.subs(p1, p1s) == sp.Rational(5, 8)
TS = lambda k, pm: sp.Rational(k, 2) * (1 - pm**2)
ts = [sp.Rational(1, 2) * (TS(1, a) + TS(2, b)) for a, b in
      ((sp.Rational(1, 2),) * 2, (sp.Rational(1, 4),) * 2, (sp.Rational(1, 2), 0))]
assert ts == [sp.Rational(9, 16), sp.Rational(45, 64), sp.Rational(11, 16)] and ts[2] < ts[1]
assert sp.Rational(1, 2) * 1 < sp.Rational(9, 16)                     # serving only type 2 in (b)
print("OK Cabral 6.15: 3/8; 9/32, 1/4, 9/16; 1/8, 1/2, 7/8, 0, 5/8; TS 9/16, 45/64, 11/16")

# MWG 23.B.2
th2, rep, th1 = sp.symbols("theta2 r theta1", nonnegative=True)
Ub = sp.integrate(th2 - (th1 + rep) / 2, (th1, 0, rep))
assert sp.expand(Ub - (th2 * rep - sp.Rational(3, 4) * rep**2)) == 0
rs = sp.solve(sp.diff(Ub, rep), rep)[0]
assert sp.simplify(rs - sp.Rational(2, 3) * th2) == 0
assert sp.simplify(Ub.subs(rep, th2) - th2**2 / 4) == 0 and sp.simplify(Ub.subs(rep, rs) - th2**2 / 3) == 0
print("OK MWG 23.B.2: report 2/3 theta2; payoffs theta2^2/4 (truth) vs theta2^2/3")
# complete-information two-part tariff: F = theta q - c(q); entry fee 1/2 (L) and 2 (H)
assert (thL * 1 - cost(Fr(1)), thH * 2 - cost(Fr(2))) == (Fr(1, 2), 2)
assert cost(Fr(1)) + Fr(1, 2) == 1 and cost(Fr(2)) + 2 == 4

# MWG 23.B.4 double auction (named on the budget-balance frame): linear BNE
x, b1, b2, t1, t2 = sp.symbols("x b1 b2 t1 t2")
S = sp.integrate(((b1 + x) / 2 - t1) * sp.Rational(3, 2), (x, b1, sp.Rational(3, 4)))   # buyer bid ~ U[1/12, 3/4]
B = sp.integrate((t2 - (x + b2) / 2) * sp.Rational(3, 2), (x, sp.Rational(1, 4), b2))   # seller bid ~ U[1/4, 11/12]
assert sp.simplify(sp.solve(sp.diff(S, b1), b1)[0] - (sp.Rational(2, 3) * t1 + sp.Rational(1, 4))) == 0
assert sp.simplify(sp.solve(sp.diff(B, b2), b2)[0] - (sp.Rational(2, 3) * t2 + sp.Rational(1, 12))) == 0
# trade iff b2 > b1  <=>  theta2 > theta1 + 1/4
assert sp.simplify((sp.Rational(2, 3) * t2 + sp.Rational(1, 12)) - (sp.Rational(2, 3) * t1 + sp.Rational(1, 4))
                   - sp.Rational(2, 3) * (t2 - t1 - sp.Rational(1, 4))) == 0
print("OK double auction: b1 = 2/3 th1 + 1/4, b2 = 2/3 th2 + 1/12, trade iff th2 > th1 + 1/4")
print("ALL CHECKS PASSED")
