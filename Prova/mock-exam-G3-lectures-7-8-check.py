"""Checks every result of Prova/mock-exam-G3-lectures-7-8.tex (Lectures 7-8).

Run: python -X utf8 Prova/mock-exam-G3-lectures-7-8-check.py
Aborts with AssertionError on the first mismatch; prints "all checks passed" otherwise.
"""
import itertools
import random
from fractions import Fraction as Fr
from math import sqrt

import sympy as sp

random.seed(3)
close = lambda x, y, tol=1e-9: abs(x - y) < tol

# ---------------- Block 1 ----------------
# Q1a: volunteer with private costs U[0,1], n players, value 1: c* = (1-c*)^(n-1); n=3 -> (3-sqrt5)/2.
cs = (3 - sqrt(5)) / 2
assert close(cs, (1 - cs) ** 2) and close(cs, 0.381966, 1e-6)
assert len({round(x, 6) for x in [cs, 1 / 3, 1 / 2, (sqrt(5) - 1) / 2, 1 / 4]}) == 5
# simulate: threshold best response to others using c*
for c in [0.1, 0.3, 0.38, 0.39, 0.5, 0.9]:
    gain = 1 * (1 - cs) ** 2          # prob nobody else contributes: contributing changes payoff from 0 to 1
    assert (c < gain) == (c < cs + 1e-9) or abs(c - cs) < 1e-2

# Q1b: q ~ U[0,1], seller q, buyer q + D; p* = E[q | q <= p] + D = p/2 + D -> p* = 2D (D < 1/2).
for D in [0.05, 0.2, 0.45]:
    p = 2 * D
    assert close(p / 2 + D, p)

# Q3: first-price procurement, costs U[0,1], n firms: beta(c) = c + (1-c)/n.
c, x, n = sp.symbols('c x n', positive=True)
beta = c + (1 - c) / n
# FOC: beta'(c)(1-c) = (n-1)(beta(c)-c)
assert sp.simplify(sp.diff(beta, c) * (1 - c) - (n - 1) * (beta - c)) == 0
# integral representation for several n
for nn in [2, 3, 4, 7]:
    integ = sp.integrate((nn - 1) * x * (1 - x) ** (nn - 2), (x, c, 1))
    assert sp.simplify(integ / (1 - c) ** (nn - 1) - beta.subs(n, nn)) == 0
# best-response check numerically: no profitable deviation for n=4 on a grid
nn = 4
def payoff(cost, b):
    # rivals bid beta(c_j)=(1+3c_j)/4; win iff all rivals' bids > b, i.e. c_j > (4b-1)/3
    thr = min(max((4 * b - 1) / 3, 0.0), 1.0)
    return (b - cost) * (1 - thr) ** 3
for cost in [0.0, 0.2, 0.4, 0.7, 0.95]:
    star = (1 + 3 * cost) / 4
    best = max(payoff(cost, k / 2000) for k in range(2001))
    assert payoff(cost, star) >= best - 1e-6
assert (1 + 3 * Fr(2, 5)) / 4 == Fr(11, 20)                       # c = 0.4 bids 0.55
# expected price = E[second-lowest cost] = 2/(n+1) in both formats
for nn in [2, 4, 9]:
    Emin = Fr(1, nn + 1)
    Eprice_fp = Emin + (1 - Emin) / nn
    assert Eprice_fp == Fr(2, nn + 1)
assert Fr(2, 5) == Fr(2, 4 + 1) and Fr(2, 3) == Fr(2, 2 + 1)
# GPV inversion for procurement: c = b - (1-G(b))/((n-1) g(b)) with uniform costs
bb = sp.symbols('b', positive=True)
G = (n * bb - 1) / (n - 1); g = sp.diff(G, bb)
assert sp.simplify(bb - (1 - G) / ((n - 1) * g) - (n * bb - 1) / (n - 1)) == 0

# Q4: lemons + warranty signal.
sG, bG, sL, bL, lam, rG, rL = 8, 10, 2, 4, Fr(1, 2), 1, 4
assert lam * bG + (1 - lam) * bL == 7 < sG
xlo, xhi = Fr(bG - bL, rL), Fr(bG - sG, rG)
assert (xlo, xhi) == (Fr(3, 2), 2)
assert bG - rL * xlo == bL and bG - rG * xhi == sG
assert bG - rG * xlo - sG == Fr(1, 2) and lam * Fr(1, 2) == Fr(1, 4)
assert Fr(rG, rL) <= Fr(bG - sG, bG - bL)
assert 7 - 0 < sG                                                   # pooling at x=0 fails for G
assert rG * xlo == Fr(3, 2) and Fr(rG * (bG - bL), rL) == Fr(3, 2)

# ---------------- Block 2 ----------------
# Q5a: binary Spence (slides): pi=10, w=6, cH=2, cL=5, p=0.7. Enumerate pure PBE.
pi_, w_, cH, cL, p_ = 10, 6, 2, 5, Fr(7, 10)
def firm_best(mu):                                   # J iff mu*pi - w >= 0
    v = mu * pi_ - w_
    return {'J', 'NJ'} if v == 0 else ({'J'} if v > 0 else {'NJ'})
found = set()
for sH, sL in itertools.product(['E', 'NE'], repeat=2):
    for resp in itertools.product(['J', 'NJ'], repeat=2):      # (after E, after NE)
        r = dict(zip(['E', 'NE'], resp))
        ok_beliefs = True
        for m in ['E', 'NE']:
            senders = [t for t, s in (('H', sH), ('L', sL)) if s == m]
            if senders:
                mu = (p_ * (sH == m)) / (p_ * (sH == m) + (1 - p_) * (sL == m))
                if r[m] not in firm_best(mu):
                    ok_beliefs = False
            else:   # off path: need some belief in [0,1] that makes r[m] optimal
                if not any(r[m] in firm_best(Fr(k, 100)) for k in range(101)):
                    ok_beliefs = False
        if not ok_beliefs:
            continue
        u = lambda typ, m: (w_ if r[m] == 'J' else 0) - ((cH if typ == 'H' else cL) if m == 'E' else 0)
        if u('H', sH) >= max(u('H', 'E'), u('H', 'NE')) and u('L', sL) >= max(u('L', 'E'), u('L', 'NE')):
            found.add((sH, sL))
assert found == {('E', 'E'), ('NE', 'NE')}, found
# Q5b: continuous Spence pooling range [0, p(thH-thL)/cL].
thH, thL, pp, cHc, cLc = 2.0, 1.0, 0.6, 0.5, 1.0
emax = pp * (thH - thL) / cLc
Wbar = pp * thH + (1 - pp) * thL
assert close(Wbar - cLc * emax, thL) and Wbar - cHc * emax > thL

# Q7: Spence with productive education: wage theta + gamma e, cost c_i e^2/2.
gam, cl, ch, dth = sp.symbols('gamma c_L c_H Delta', positive=True)
e = sp.symbols('e', positive=True)
UL = sp.Symbol('theta_L') + gam ** 2 / (2 * cl)
eq = sp.Eq(sp.Symbol('theta_L') + dth + gam * e - cl * e ** 2 / 2, UL)
roots = sp.solve(eq, e)
ehat = gam / cl + sp.sqrt(2 * dth / cl)
assert any(sp.simplify(r - ehat) == 0 for r in roots)
num = dict(thL=1.0, thH=2.0, g=1.0, cL=2.0, cH=1.0)
eL = num['g'] / num['cL']; eh = num['g'] / num['cL'] + sqrt(2 * (num['thH'] - num['thL']) / num['cL'])
assert close(eL, 0.5) and close(eh, 1.5)
eH = max(num['g'] / num['cH'], eh)
assert close(eH, 1.5)
UH = num['thH'] + num['g'] * eH - num['cH'] * eH ** 2 / 2
ULs = num['thL'] + num['g'] ** 2 / (2 * num['cL'])
assert close(UH, 2.375) and close(ULs, 1.25)
assert close(num['thH'] + num['g'] * eH - num['cL'] * eH ** 2 / 2, ULs)      # L indifferent
assert UH > num['thL'] + num['g'] ** 2 / (2 * num['cH'])                       # H prefers separating (1.5)
fbH = num['thH'] + num['g'] ** 2 / (2 * num['cH'])
assert close(fbH - UH, 0.125)
# H's IC always holds: c_H (ehat - g/c_H)^2/2 <= Delta c_H/c_L < Delta when ehat >= g/c_H (random draws)
for _ in range(2000):
    g_ = random.uniform(0, 2); cH_ = random.uniform(0.1, 2); cL_ = cH_ * random.uniform(1.01, 5)
    th_L = random.uniform(0, 3); D_ = random.uniform(0.01, 3)
    eh_ = g_ / cL_ + sqrt(2 * D_ / cL_); eH_ = max(g_ / cH_, eh_)
    uH = th_L + D_ + g_ * eH_ - cH_ * eH_ ** 2 / 2
    assert uH >= th_L + g_ ** 2 / (2 * cH_) - 1e-12
    # L does not gain by mimicking H
    assert th_L + D_ + g_ * eH_ - cL_ * eH_ ** 2 / 2 <= th_L + g_ ** 2 / (2 * cL_) + 1e-9
# distortion condition ehat > g/c_H iff sqrt(2D/c_L) > g(1/c_H - 1/c_L)
assert sqrt(2 * 1 / 2) > 1 * (1 / 1 - 1 / 2)

# Q8: entry game (W fights profitably): C: F(-1,-1), A(1,1); W: F(-2,2), A(-1,1); O: (0,2).
uE = {('C', 'F'): -1, ('C', 'A'): 1, ('W', 'F'): -2, ('W', 'A'): -1}
uI = {('C', 'F'): -1, ('C', 'A'): 1, ('W', 'F'): 2, ('W', 'A'): 1}
mubar = Fr(2 - 1, (2 - 1) + (1 - (-1)))
assert mubar == Fr(1, 3)
def inc_best(mu):
    f = mu * uI[('C', 'F')] + (1 - mu) * uI[('W', 'F')]
    a = mu * uI[('C', 'A')] + (1 - mu) * uI[('W', 'A')]
    return {'F', 'A'} if f == a else ({'F'} if f > a else {'A'})
assert inc_best(Fr(1, 3)) == {'F', 'A'} and inc_best(Fr(1, 4)) == {'F'} and inc_best(Fr(1, 2)) == {'A'}
for p in [Fr(1, 10), Fr(1, 3), Fr(1, 2), Fr(9, 10)]:
    pbe = set()
    for sC, sW in itertools.product('OE', repeat=2):
        for r in 'FA':
            if sC == 'O' and sW == 'O':
                beliefs = [Fr(k, 300) for k in range(301)]
            else:
                beliefs = [(p * (sC == 'E')) / (p * (sC == 'E') + (1 - p) * (sW == 'E'))]
            if not any(r in inc_best(mu) for mu in beliefs):
                continue
            pay = lambda t, a: 0 if a == 'O' else uE[(t, r)]
            if pay('C', sC) >= max(pay('C', 'O'), pay('C', 'E')) and pay('W', sW) >= max(pay('W', 'O'), pay('W', 'E')):
                pbe.add((sC + sW, r))
    assert pbe == {('OO', 'F'), ('EO', 'A')}, (p, pbe)
# intuitive criterion: in (OO,F) W's equilibrium payoff 0 > max over replies of entering (-1); C's best from E is 1 > 0
assert max(uE[('W', 'F')], uE[('W', 'A')]) < 0 and max(uE[('C', 'F')], uE[('C', 'A')]) > 0
# general threshold mubar = (phiW - aW)/((phiW - aW) + (aC - phiC))
pW, aW, aC, pC = sp.symbols('phi_W a_W a_C phi_C')
mb = (pW - aW) / ((pW - aW) + (aC - pC))
assert sp.simplify(sp.diff(mb, pW) - (aC - pC) / ((pW - aW) + (aC - pC)) ** 2) == 0
assert sp.simplify(sp.diff(mb, aC) + (pW - aW) / ((pW - aW) + (aC - pC)) ** 2) == 0
# incumbent payoffs: (OO,F) gives 2; (EO,A) gives p*1 + (1-p)*2
assert all(p * 1 + (1 - p) * 2 == 2 - p for p in [Fr(1, 4), Fr(1, 2)])

print("all checks passed")
