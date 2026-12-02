"""Checks every number and equilibrium claim in the ten Lecture 8 (auctions) solutions, items 71-80:
sol-tadelis-13-1, sol-munoz-garcia-8-4, sol-tadelis-13-2, sol-munoz-garcia-8-1, sol-gibbons-3-6,
sol-tadelis-13-9, sol-tadelis-13-3, sol-tadelis-13-8, sol-tadelis-13-6, sol-tadelis-13-10.
Exact arithmetic (fractions, sympy). Dominance and Nash claims are checked by enumeration on bid
grids; first-order conditions symbolically, global maxima on a grid of bids.

Run: python check_H_L08.py  -> one line per item and "all H L08 checks passed",
or an AssertionError on the first wrong claim.
"""
from fractions import Fraction as F
from itertools import product

import sympy as sp

GRID = [F(k, 4) for k in range(0, 25)]          # bids and values 0, 1/4, ..., 6


def spa(v, b, r, u=lambda z: z):
    """Second-price payoff of a bidder with value v and bid b against highest rival bid r
    (fair coin at a tie); u is the utility of money with u(0) = 0."""
    if b > r:
        return u(v - r)
    if b == r:
        return F(1, 2) * u(v - r)
    return u(F(0))


# ============================================================ 71. Tadelis 13.1
for v, b in product(GRID, GRID):
    if b > v:
        assert all(spa(v, v, r) >= spa(v, b, r) for r in GRID)
        assert any(spa(v, v, r) > spa(v, b, r) for r in GRID)          # strictly in v < r < b
        assert all(spa(v, v, r) > spa(v, b, r) for r in GRID if v < r < b)
print("Tadelis 13.1: b = v weakly dominates every b > v (strictly when v < r < b)")

# ============================================================ 72. Munoz-Garcia Ch. 8 Ex. 4
utils = {"linear": lambda z: z, "concave": lambda z: z / (1 + abs(z)),
         "convex": lambda z: z * abs(z)}                                # all strictly increasing, u(0)=0
for name, u in utils.items():
    for v, b in product(GRID, GRID):
        if b != v:
            assert all(spa(v, v, r, u) >= spa(v, b, r, u) for r in GRID)
            assert any(spa(v, v, r, u) > spa(v, b, r, u) for r in GRID)
# N only changes the law of r = max rival bid: any law on the grid keeps b = v optimal
for N in (2, 3, 5):
    for seed in range(40):
        w = [F((7 * seed + 3 * k * N) % 11 + 1) for k in range(len(GRID))]
        law = [x / sum(w) for x in w]
        for v in GRID[::4]:
            ev = lambda b: sum(p * spa(v, b, r) for p, r in zip(law, GRID))
            assert ev(v) == max(ev(b) for b in GRID)
print("MG 8.4: b = v weakly dominant for linear, concave and convex u; optimal under any law of rivals")

# ============================================================ 73. Tadelis 13.2
vals = (3, 2, 1)
bids = range(5)


def pay3(i, prof):
    """Complete-information second-price payoff of bidder i; ties split equally."""
    top = max(prof)
    winners = [j for j in range(3) if prof[j] == top]
    if i not in winners:
        return F(0)
    price = sorted(prof)[-2]
    return F(vals[i] - price, len(winners))


def nash(prof):
    return all(pay3(i, prof) >= pay3(i, prof[:i] + (d,) + prof[i + 1:]) for i in range(3) for d in bids)


ne = [p for p in product(bids, repeat=3) if nash(p)]
assert (3, 2, 1) in ne and (0, 3, 0) in ne and (0, 0, 3) in ne
assert len(ne) == 55, len(ne)
winners = {[j for j in range(3) if p[j] == max(p)][0] for p in ne if list(p).count(max(p)) == 1}
assert winners == {0, 1, 2}                                            # every bidder wins in some NE
for i in range(3):                                                     # truthful bid weakly dominant
    for rest in product(bids, repeat=2):
        own = lambda b: pay3(i, rest[:i] + (b,) + rest[i:])
        assert own(vals[i]) == max(own(b) for b in bids)
print(f"Tadelis 13.2: truthful weakly dominant; {len(ne)} pure NE on {{0..4}}^3 for v = (3,2,1), "
      "incl. (0,3,0) and (0,0,3); every bidder wins in some NE")

# ============================================================ 74. Munoz-Garcia Ch. 8 Ex. 1
x, v, a, th, t, y = sp.symbols("x v alpha theta t y", positive=True)
EU = x / a * (v - x)
xs = sp.solve(sp.diff(EU, x), x)
assert xs == [v / 2] and sp.diff(EU, x, 2) == -2 / a
alpha = sp.Rational(1, 2)
assert sp.simplify(EU.subs({a: alpha, x: v / 2}) - v**2 / 2) == 0
assert sp.Rational(1, 2) * sp.Rational(2, 3) == sp.Rational(1, 3)       # FPA: E[max]/2
v1, v2 = sp.symbols("v1 v2", positive=True)
spa_rev = 2 * sp.integrate(sp.integrate(v2, (v2, 0, v1)), (v1, 0, 1))  # E[min], twice the v2<v1 half
fpa_rev = 2 * sp.integrate(sp.integrate(v1 / 2, (v2, 0, v1)), (v1, 0, 1))
assert spa_rev == sp.Rational(1, 3) == fpa_rev
# global check of the best reply b = v/2 against b_j = v_j/2 on a fine grid (win prob min(2x, 1))
for vv in (F(1, 5), F(2, 3), F(9, 10), F(1)):
    eu = lambda xx: min(2 * xx, F(1)) * (vv - xx)
    best = max((F(k, 600) for k in range(601)), key=eu)
    assert best == vv / 2 and eu(best) == vv**2 / 2
print("MG 8.1: FOC x = v/2, alpha = 1/2, EU = v^2/2; revenue 1/3 in both formats")

# ============================================================ 75. Gibbons 3.6
for n in range(2, 8):
    k = sp.Rational(n - 1, n)
    EUn = (x / k) ** (n - 1) * (v - x)
    crit = [s for s in sp.solve(sp.diff(EUn, x), x) if s != 0]
    assert crit == [k * v], (n, crit)
    rev = k * sp.integrate(y * n * y ** (n - 1), (y, 0, 1))                # k * E[max]
    second = sp.integrate(y * n * (n - 1) * y ** (n - 2) * (1 - y), (y, 0, 1))
    assert rev == sp.Rational(n - 1, n + 1) == second
    vv = F(7, 10)
    kk = F(n - 1, n)
    eu = lambda xx: (min(xx / kk, F(1)) ** (n - 1)) * (vv - xx)
    best = max((F(j, 1200) for j in range(1201)), key=eu)
    assert best == kk * vv
print("Gibbons 3.6: best reply (n-1)v/n for n = 2..7 (grid incl. bids above k); revenue (n-1)/(n+1)")

# ============================================================ 76. Tadelis 13.9
b = sp.symbols("b", positive=True)
EU9 = (x - a) / b * (sp.Rational(1, 2) + th - x)
xstar = sp.solve(sp.diff(EU9, x), x)[0]
assert sp.simplify(xstar - (sp.Rational(1, 2) + th + a) / 2) == 0
sol = sp.solve(sp.Poly(sp.expand(xstar - (a + b * th)), th).coeffs(), [a, b], dict=True)
assert sol == [{a: sp.Rational(1, 2), b: sp.Rational(1, 2)}]
pay9 = EU9.subs({a: sp.Rational(1, 2), b: sp.Rational(1, 2)}).subs(x, sp.Rational(1, 2) + th / 2)
assert sp.simplify(pay9 - th**2 / 2) == 0
for tt in (F(1, 5), F(1, 2), F(9, 10), F(1)):
    eu = lambda xx: min(max(2 * (xx - F(1, 2)), F(0)), F(1)) * (F(1, 2) + tt - xx)
    best = max((F(j, 800) for j in range(1201)), key=eu)
    assert best == F(1, 2) + tt / 2 and eu(best) == tt**2 / 2
print("Tadelis 13.9: s(theta) = 1/2 + theta/2, payoff theta^2/2")

# ============================================================ 77. Tadelis 13.3
V3 = (0, 1, 2)


def revenue(r):
    """Expected revenue of the second-price auction with reserve r, truthful bids."""
    tot = F(0)
    for v1_, v2_ in product(V3, V3):
        inn = sorted(z for z in (v1_, v2_) if z >= r)
        if len(inn) == 2:
            tot += inn[0]
        elif len(inn) == 1:
            tot += r
    return tot / 9


assert revenue(F(0)) == F(5, 9) and revenue(F(1)) == 1 and revenue(F(2)) == F(10, 9)
rs = [F(k, 100) for k in range(0, 301)]
for r in rs:
    if 0 < r <= 1:
        assert revenue(r) == F(5, 9) + F(4, 9) * r
    elif 1 < r <= 2:
        assert revenue(r) == (4 * r + 2) / 9
    elif r > 2:
        assert revenue(r) == 0
assert max(rs, key=revenue) == 2 and max(map(revenue, rs)) == F(10, 9)
assert revenue(F(1)) - revenue(F(0)) == F(4, 9)


def spa_res(vv, bb, rr, res):
    """Payoff with reserve res: wins iff bb >= res and bb beats the rival bid rr (coin at a tie)."""
    if bb < res:
        return F(0)
    price = max(res, rr) if rr >= res else res
    if rr < res or bb > rr:
        return vv - price
    if bb == rr:
        return F(1, 2) * (vv - price)
    return F(0)


for res in (F(1, 2), F(1), F(3, 2), F(2)):
    for vv in GRID[:13]:
        for rr in GRID[:13]:
            assert spa_res(vv, vv, rr, res) == max(spa_res(vv, bb, rr, res) for bb in GRID[:13])
print("Tadelis 13.3: revenue 5/9 (r=0), 1 (r=1), 10/9 (r=2, optimal); 5/9 + 4r/9 and (4r+2)/9; "
      "truthful still weakly dominant")

# ============================================================ 78. Tadelis 13.8 (oil field)
# Signal pairs (theta1, theta2), each 1/4; common value v.
VAL = {("L", "L"): 10, ("L", "H"): 20, ("H", "L"): 20, ("H", "H"): 30}
assert sum(F(1, 4) * VAL[p] for p in VAL) == 20                        # E[v] = 20
assert F(1, 2) * 10 + F(1, 2) * 20 == 15 and F(1, 2) * 20 + F(1, 2) * 30 == 25
assert F(1, 2) * (F(1, 2) * (10 - 15)) + F(1, 2) * 0 == F(-5, 4)        # book: -1.25


def oil_payoff(sig, bid, rival):
    """Interim payoff of a type-sig firm bidding `bid` when the rival uses rival = {L: bL, H: bH}."""
    tot = F(0)
    for rs_ in "LH":                                                    # rival's signal, prob 1/2
        rb, val = rival[rs_], VAL[(sig, rs_)]
        if bid > rb:
            tot += F(1, 2) * (val - rb)
        elif bid == rb:
            tot += F(1, 2) * F(1, 2) * (val - rb)
    return tot


prof_grid = range(0, 41)                                                # candidate bids 0..40
dev_grid = [F(k, 2) for k in range(0, 83)]                             # deviations 0, 1/2, ..., 41
sym = []
for bL, bH in product(prof_grid, repeat=2):
    s = {"L": F(bL), "H": F(bH)}
    if all(oil_payoff(g, s[g], s) >= max(oil_payoff(g, d, s) for d in dev_grid) for g in "LH"):
        sym.append((bL, bH))
assert sym == [(10, 30)], sym
s = {"L": F(10), "H": F(30)}
assert oil_payoff("L", F(10), s) == 0 and oil_payoff("H", F(30), s) == 5
assert {d for d in dev_grid if oil_payoff("L", d, s) == 0} == {d for d in dev_grid if d < 30}
assert {d for d in dev_grid if oil_payoff("H", d, s) == 5} == {d for d in dev_grid if d > 10}
assert oil_payoff("L", F(30), s) == F(-5, 2) and oil_payoff("L", F(31), s) == -5
assert oil_payoff("H", F(10), s) == F(5, 2)
price = {("L", "L"): 10, ("L", "H"): 10, ("H", "L"): 10, ("H", "H"): 30}
rev = sum(F(1, 4) * price[p] for p in price)
bidders = 2 * (F(1, 2) * 0 + F(1, 2) * 5)
assert rev == 15 and bidders == 5 and rev + bidders == 20
# naive bids 15/25 are not a BNE (L loses 1.25 by bidding 15)
naive = {"L": F(15), "H": F(25)}
assert oil_payoff("L", F(15), naive) == F(-5, 4) and oil_payoff("L", F(0), naive) == 0
# an asymmetric BNE: firm 1 always bids 30, firm 2 always bids 0 (revenue 0)
one = {"L": F(30), "H": F(30)}
zero = {"L": F(0), "H": F(0)}
for g in "LH":
    assert oil_payoff(g, F(0), one) == max(oil_payoff(g, d, one) for d in dev_grid)
    assert oil_payoff(g, F(30), zero) == max(oil_payoff(g, d, zero) for d in dev_grid)
print("Tadelis 13.8: unique symmetric pure BNE on the grid s(L) = 10, s(H) = 30; payoffs 0 and 5; "
      "revenue 15 + bidders 5 = E[v] 20; naive 15 loses 1.25; asymmetric (30, 0) BNE")

# ============================================================ 79. Tadelis 13.6 (third price)
for n in range(3, 9):
    k = sp.Rational(n - 1, n - 2)
    # E[Y2 | Y1 = y] for n-1 rival values: max of n-2 uniforms on [0, y]
    EY2 = sp.integrate(t * (n - 2) * t ** (n - 3) / y ** (n - 2), (t, 0, y))
    assert sp.simplify(EY2 - sp.Rational(n - 2, n - 1) * y) == 0
    assert sp.simplify(k * EY2 - y) == 0
    U = sp.integrate((th - y) * (n - 1) * y ** (n - 2), (y, 0, x))      # x = b/k <= 1
    assert sp.expand(U - (th * x ** (n - 1) - sp.Rational(n - 1, n) * x**n)) == 0
    dU = sp.factor(sp.diff(U, x))
    assert sp.simplify(dU - (n - 1) * x ** (n - 2) * (th - x)) == 0
    assert sp.simplify(U.subs(x, th) - th**n / n) == 0                  # interim payoff theta^n/n
    # order statistics of n U[0,1] values: E[3rd highest] = (n-2)/(n+1)
    third = sp.integrate(y * sp.binomial(n, 3) * 3 * y ** (n - 3) * (1 - y) ** 2, (y, 0, 1))
    assert third == sp.Rational(n - 2, n + 1)
    assert k * third == sp.Rational(n - 1, n + 1)
    fpa = sp.Rational(n - 1, n) * sp.Rational(n, n + 1)
    spa2 = sp.integrate(y * n * (n - 1) * y ** (n - 2) * (1 - y), (y, 0, 1))
    assert fpa == spa2 == k * third
    spa_U = sp.integrate((th - y) * (n - 1) * y ** (n - 2), (y, 0, th))
    assert sp.simplify(spa_U - th**n / n) == 0                          # same interim payoff as SPA
    # global best reply on a grid: bids up to 1.5k, x = min(b/k, 1)
    for tt in (F(1, 4), F(3, 5), F(1)):
        kk = F(n - 1, n - 2)
        Ux = lambda xx: tt * xx ** (n - 1) - F(n - 1, n) * xx**n
        best = max((F(j, 400) * kk for j in range(601)), key=lambda bb: Ux(min(bb / kk, F(1))))
        assert best == kk * tt
# n = 3 directly: two rivals bid 2*y; i wins iff both y < x and pays 2*min(y1, y2)
y1, y2 = sp.symbols("y1 y2", positive=True)
U3 = 2 * sp.integrate(sp.integrate(th - 2 * y2, (y2, 0, y1)), (y1, 0, x))
assert sp.expand(U3 - (th * x**2 - sp.Rational(2, 3) * x**3)) == 0
assert sp.Rational(2, 1) * sp.Rational(1, 4) == sp.Rational(1, 2)       # n = 3: k = 2, E[min of 3] = 1/4
print("Tadelis 13.6: k E[Y2|Y1=y] = y; U = theta x^(n-1) - (n-1)x^n/n; best reply b = (n-1)theta/(n-2); "
      "revenue (n-1)/(n+1) = FPA = SPA for n = 3..8; interim payoff theta^n/n")

# ============================================================ 80. Tadelis 13.10
a, b = sp.symbols("a b", real=True)                                      # a = 0 must be allowed
EU10 = t * (th + t / 2 - a - b * t)
tstar = sp.solve(sp.diff(EU10, t), t)[0]
assert sp.simplify(tstar - (th - a) / (2 * b - 1)) == 0
assert sp.diff(EU10, t, 2) == 1 - 2 * b
sol10 = sp.solve([sp.Eq(2 * b - 1, 1), sp.Eq(a, 0)], [a, b], dict=True)
assert sol10 == [{a: 0, b: 1}]
direct = sp.integrate(th + y - x, (y, 0, x))                             # rival bids own signal
assert sp.solve(sp.diff(direct, x), x) == [th]
assert sp.simplify(direct.subs(x, th) - th**2 / 2) == 0
assert sp.simplify((sp.Rational(1, 2) + th / 2) - th - (1 - th) / 2) == 0
for tt in (F(1, 10), F(2, 5), F(4, 5)):
    eu = lambda xx: min(xx, F(1)) * tt + min(xx, F(1)) ** 2 / 2 - min(xx, F(1)) * xx
    best = max((F(j, 500) for j in range(751)), key=eu)
    assert best == tt and eu(best) == tt**2 / 2
print("Tadelis 13.10: s(theta) = theta (a = 0, b = 1), payoff theta^2/2; below 1/2 + theta/2 by (1-theta)/2")

print("all H L08 checks passed")
