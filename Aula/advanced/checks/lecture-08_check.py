"""Numeric checks for Aula/advanced/lecture-08-advanced.tex (recap of Lecture 7, auctions).

Run: python -I Aula/advanced/checks/lecture-08_check.py   (asserts every number the deck prints;
Monte Carlo parts use numpy with a fixed seed)
"""
from fractions import Fraction as Fr

import numpy as np
from scipy import integrate, optimize

rng = np.random.default_rng(20261124)

# ---------------------------------------------------------------- recap numbers (Lecture 7)
assert Fr(1, 2) * 10 + Fr(1, 2) * 4 == 7 < 8

# ---------------------------------------------------------------- first-price, two bidders U[0,1]: b = theta/2
for th in (0.2, 0.6, 1.0):
    res = optimize.minimize_scalar(lambda b: -(th - b) * min(2 * b, 1), bounds=(0, 1), method="bounded")
    assert abs(res.x - th / 2) < 1e-4
# a bid above 1/2 wins for sure but pays more than needed
assert all((0.9 - b) * 1 < (0.9 - 0.5) for b in (0.6, 0.8))

# n bidders: b = (n-1) theta / n ; 13 bidders -> 12/13
for n in (2, 3, 13):
    k = (n - 1) / n
    for th in (0.3, 0.9):
        res = optimize.minimize_scalar(lambda b: -(th - b) * min(b / k, 1) ** (n - 1), bounds=(0, 1), method="bounded")
        assert abs(res.x - k * th) < 1e-4
assert Fr(13 - 1, 13) == Fr(12, 13)

# ---------------------------------------------------------------- revenue equivalence, U[0,1]
for n in (2, 3, 5):
    rev_sp = Fr(n - 1, n + 1)                       # E[second-highest]
    rev_fp = Fr(n - 1, n) * Fr(n, n + 1)            # E[b(max)] = (n-1)/n * E[max]
    assert rev_sp == rev_fp
assert Fr(1, 3) == Fr(2 - 1, 2 + 1) and Fr(3 - 1, 3 + 1) == Fr(1, 2) > Fr(5, 12)   # 3rd bidder beats reserve
# constructed: values 0.9, 0.6, 0.3 -> winner pays 0.6; bidder 3 bidding 0.95 pays 0.9, loss 0.6
assert round(0.9 - 0.6, 10) == 0.3 and round(0.3 - 0.9, 10) == -0.6
# per-bidder expected payment theta^2/2 (n=2) in both formats; interim surplus theta^2/2
th = Fr(3, 5)
assert th * (th / 2) == th ** 2 / 2 == th * th - th ** 2 / 2
assert integrate.quad(lambda t: t ** 2 / 2, 0, 1)[0] * 2 - 1 / 3 < 1e-12
# general n: U(theta) = theta^n / n, payment m = (n-1) theta^n / n
n, th = 4, Fr(1, 2)
assert th * th ** (n - 1) - th ** n / n == Fr(n - 1, n) * th ** n
# Monte Carlo: both formats ~ 1/3 with n = 2
v = rng.random((200_000, 2))
sp = v.min(axis=1).mean()
fp = (v.max(axis=1) / 2).mean()
assert abs(sp - 1 / 3) < 3e-3 and abs(fp - 1 / 3) < 3e-3

# ---------------------------------------------------------------- general F via the ODE (F = theta^a)
def b_general(theta, n, F, f):
    """Symmetric first-price BNE bid E[Y1 | Y1 < theta], Y1 = max of n-1 rivals, cdf F^(n-1)."""
    G = lambda x: F(x) ** (n - 1)
    num = integrate.quad(lambda x: x * (n - 1) * F(x) ** (n - 2) * f(x), 0, theta)[0]
    return num / G(theta)


for n, a_ in ((2, 2), (3, 2), (2, 0.5)):
    F = lambda x, a_=a_: x ** a_
    f = lambda x, a_=a_: a_ * x ** (a_ - 1)
    for th in (0.4, 0.8):
        closed = (n - 1) * a_ * th / ((n - 1) * a_ + 1)
        assert abs(b_general(th, n, F, f) - closed) < 1e-6
        # best response check: maximise (th - b) * G(beta^{-1}(b)) with beta linear
        k = (n - 1) * a_ / ((n - 1) * a_ + 1)
        res = optimize.minimize_scalar(lambda b: -(th - b) * min(b / k, 1) ** (a_ * (n - 1)),
                                       bounds=(0, 1), method="bounded")
        assert abs(res.x - closed) < 1e-4
assert Fr(2 * 1, 2 * 1 + 1) == Fr(2, 3)        # n=2, a=2: b = 2 theta / 3 (Gibbons 3.7 with f = 2v)

# ---------------------------------------------------------------- reserve price, n = 2 U[0,1] (Tadelis 13.4)
R = lambda r: Fr(1, 3) + r ** 2 - Fr(4, 3) * r ** 3
assert R(0) == Fr(1, 3) and R(Fr(1, 2)) == Fr(5, 12)
assert all(R(Fr(1, 2)) >= R(Fr(k, 100)) for k in range(101))
assert R(Fr(1, 10)) > R(0)                      # small reserve helps
# Monte Carlo of the rule with r = 1/2
v = rng.random((400_000, 2))
hi, lo = v.max(axis=1), v.min(axis=1)
rev = np.where(lo >= 0.5, lo, np.where(hi >= 0.5, 0.5, 0.0))
assert abs(rev.mean() - 5 / 12) < 3e-3
# virtual value 2 theta - 1 = 0 -> r = 1/2 for any n; revenue n=3 with r=1/2 vs 0
for n in (2, 3):
    ER = lambda r, n=n: integrate.quad(lambda t: (2 * t - 1) * n * t ** (n - 1), r, 1)[0]
    assert abs(ER(0) - (n - 1) / (n + 1)) < 1e-9
    assert ER(0.5) > ER(0)
assert abs(integrate.quad(lambda t: (2 * t - 1) * 2 * t, 0.5, 1)[0] - 5 / 12) < 1e-12

# ---------------------------------------------------------------- risk aversion: u = x^rho, b = (n-1) theta / (n-1+rho)
n, rho = 2, 0.5
k = (n - 1) / (n - 1 + rho)
assert abs(k - 2 / 3) < 1e-12
for th in (0.3, 0.9):
    res = optimize.minimize_scalar(lambda b: -((th - b) ** rho) * min(b / k, 1) ** (n - 1), bounds=(0, th), method="bounded")
    assert abs(res.x - k * th) < 1e-4
assert Fr(2, 3) * Fr(2, 3) == Fr(4, 9) and Fr(4, 9) > Fr(1, 3)     # revenue 4/9 > 1/3

# ---------------------------------------------------------------- oil field (slides frames 51-52; Tadelis 13.2)
P = {("L", "L"): Fr(1, 4), ("L", "H"): Fr(1, 4), ("H", "L"): Fr(1, 4), ("H", "H"): Fr(1, 4)}
V = {("L", "L"): 10, ("L", "H"): 20, ("H", "L"): 20, ("H", "H"): 30}
EvL = sum(P[("L", s)] * V[("L", s)] for s in "LH") / Fr(1, 2)
EvH = sum(P[("H", s)] * V[("H", s)] for s in "LH") / Fr(1, 2)
assert (EvL, EvH) == (15, 25)
assert sum(Fr(1, 4) * 10 + Fr(1, 2) * 20 + Fr(1, 4) * 30 for _ in [0]) == 20
# naive first-price (slides): H bids 25: vs L win pay 25 value 20; vs H tie (1/2) pay 25 value 30
naive_fp_H = Fr(1, 2) * (20 - 25) + Fr(1, 2) * Fr(1, 2) * (30 - 25)
assert naive_fp_H == Fr(-5, 4)
# naive second-price (Tadelis p. 284): L bids 15: vs L tie, pays 15, value 10; vs H loses
naive_sp_L = Fr(1, 2) * Fr(1, 2) * (10 - 15)
assert naive_sp_L == Fr(-5, 4)
# equilibrium of Tadelis 13.8: bids (L,H) -> (10, 30)


def sp_payoff(my, bid, rival_bids):
    tot = Fr(0)
    for s in "LH":
        rb = rival_bids[s]
        val = V[(my, s)]
        if bid > rb:
            tot += Fr(1, 2) * (val - rb)
        elif bid == rb:
            tot += Fr(1, 2) * Fr(1, 2) * (val - rb)
    return tot


eqb = {"L": 10, "H": 30}
assert sp_payoff("L", 10, eqb) == 0 and sp_payoff("H", 30, eqb) == 5
for dev in [Fr(k, 2) for k in range(0, 81)]:
    assert sp_payoff("L", dev, eqb) <= 0 and sp_payoff("H", dev, eqb) <= 5
rev = Fr(1, 4) * 10 + Fr(1, 2) * 10 + Fr(1, 4) * 30
assert sp_payoff("H", 10, eqb) == Fr(5, 2)          # tie at 10 against L
assert rev == 15 and 20 - 2 * Fr(1, 2) * 5 == 15

# ---------------------------------------------------------------- wallet game V = t1 + t2 (Tadelis 13.9, 13.10)
# 13.10 first-price: s = theta, payoff theta^2/2 ; second-price (Milgrom-Weber v(x,x)): s = 2 theta
for th in (0.3, 0.7):
    pay = lambda b: -((th - b) * min(b, 1) + min(b, 1) ** 2 / 2)          # rival bids theta2
    res = optimize.minimize_scalar(pay, bounds=(0, 1), method="bounded")
    assert abs(res.x - th) < 1e-4 and abs(-res.fun - th ** 2 / 2) < 1e-6
# 13.9 private value 0.5 + theta: s = 0.5 + theta/2  (rival bid 0.5 + t/2 < b  <=>  t < 2b - 1)
for th in (0.3, 0.7):
    res = optimize.minimize_scalar(lambda b: -(0.5 + th - b) * min(max(2 * b - 1, 0), 1), bounds=(0.5, 1.5),
                                   method="bounded")
    assert abs(res.x - (0.5 + th / 2)) < 1e-4
assert all(t < 0.5 + t / 2 for t in (0, 0.5, 0.99)) and 1 == 0.5 + 1 / 2
t = rng.random((400_000, 2))
fp_rev = t.max(axis=1).mean()                  # first-price: winner pays own bid = max
sp_rev = (2 * t.min(axis=1)).mean()            # second-price: pays 2 * min
assert abs(fp_rev - 2 / 3) < 3e-3 and abs(sp_rev - 2 / 3) < 3e-3
naive = (t.min(axis=1) - 0.5).mean()           # naive first-price bid 0.5 + theta: profit = min - 0.5
assert abs(naive - (-1 / 6)) < 3e-3

# ---------------------------------------------------------------- GPV inversion on simulated bids (n = 3, U[0,1])
n = 3
th = rng.random(200_000)
bids = (n - 1) / n * th
grid = np.array([0.2, 0.4, 0.5])
G = np.array([(bids <= x).mean() for x in grid])
h = 0.01
g = np.array([((bids > x - h) & (bids <= x + h)).mean() / (2 * h) for x in grid])
theta_hat = grid + G / ((n - 1) * g)
assert np.allclose(theta_hat, n / (n - 1) * grid, atol=0.02), theta_hat
assert np.allclose(grid + grid / 2, 1.5 * grid)   # analytic: theta = b + b/2

print("lecture-08 checks: all assertions passed")
