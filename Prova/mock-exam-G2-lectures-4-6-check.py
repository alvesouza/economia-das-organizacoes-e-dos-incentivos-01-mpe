"""Checks every result of Prova/mock-exam-G2-lectures-4-6.tex (Lectures 4-6).

Run: python -X utf8 Prova/mock-exam-G2-lectures-4-6-check.py
Aborts with AssertionError on the first mismatch; prints "all checks passed" otherwise.
"""
import random
from fractions import Fraction as Fr
from math import ceil, sqrt

import sympy as sp

random.seed(2)
close = lambda x, y, tol=1e-9: abs(x - y) < tol
d1, d2, d, q = sp.symbols('delta_1 delta_2 delta q', positive=True)

# ---------------- Block 1 ----------------
# Q1a: four-round alternating offers, player 1 proposes in rounds 1 and 3.
x4 = sp.Integer(0)                      # round 4: player 2 proposes, keeps all
x3 = 1 - d2 * (1 - x4)                  # round 3: player 1 offers player 2 its round-4 value
x2 = d1 * x3                            # round 2: player 2 offers player 1 its round-3 value
x1 = 1 - d2 * (1 - x2)
assert sp.expand(x1 - (1 - d2 + d1 * d2 - d1 * d2 ** 2)) == 0
vals = {d1: sp.Rational(9, 10), d2: sp.Rational(8, 10)}
opts = [1 - d2 + d1 * d2 - d1 * d2 ** 2, 1 - d2 + d1 * d2, (1 - d2) / (1 - d1 * d2), d1 * (1 - d2),
        1 - d1 + d1 * d2 - d1 ** 2 * d2]
assert len({o.subs(vals) for o in opts}) == 5

# Q1b: stage 1 PD (C,C)=4, temptation 6; stage 2 coordination (h,h)=5, (l,l)=1, off-diagonal 0.
p = Fr(1, 6)                             # prob of h that makes the other indifferent: 5p = 1-p
assert 5 * p == 1 - p and 5 * p == Fr(5, 6)
v_mixed = 5 * p                          # payoff of the mixed stage-2 equilibrium
assert v_mixed < 1
dmin = Fr(6 - 4) / (5 - v_mixed)
assert dmin == Fr(12, 25)
assert Fr(2, 5 - 1) == Fr(1, 2)          # distractor with the pure stick

# Q2a: ultimatum on a grid: proposer keeps 1 or 1-eps in SPE (accept-all or reject-0 responder).
for eps in [Fr(1, 10), Fr(1, 4)]:
    grid = [k * eps for k in range(int(1 / eps) + 1)]
    # responder strategies at SPE: accept every positive offer; at offer 0 indifferent -> accept or reject
    keep = []
    for accept_zero in (True, False):
        best = max(grid, key=lambda off: (1 - off) if (off > 0 or accept_zero) else 0)
        keep.append(1 - best)
    assert sorted(keep) == [1 - eps, 1]

# Q3: hold-up with Rubinstein split; buyer (player 1) proposes first.
s_sup = d2 * (1 - d1) / (1 - d1 * d2)
theta = sp.symbols('theta', positive=True)
I = sp.symbols('I', positive=True)
Ipriv = sp.solve(sp.diff(s_sup * theta * I - I ** 2 / 2, I), I)[0]
assert sp.simplify(Ipriv - s_sup * theta) == 0
Wf = theta * I - I ** 2 / 2
loss = sp.simplify(Wf.subs(I, theta) - Wf.subs(I, s_sup * theta))
assert sp.simplify(loss - theta ** 2 * (1 - s_sup) ** 2 / 2) == 0
assert sp.simplify(sp.diff(s_sup, d2) - (1 - d1) / (1 - d1 * d2) ** 2) == 0
assert sp.simplify(sp.diff(s_sup, d1) - d2 * (d2 - 1) / (1 - d1 * d2) ** 2) == 0
num = {d1: Fr(9, 10), d2: Fr(8, 10), theta: 10}
s_num = Fr(8, 10) * Fr(1, 10) / (1 - Fr(72, 100))
assert s_num == Fr(2, 7)
I_num = s_num * 10
W = lambda i: 10 * i - Fr(i * i, 2) if isinstance(i, Fr) else 10 * i - i * i / 2
assert I_num == Fr(20, 7) and W(I_num) == Fr(1200, 49) and W(Fr(10)) == 50
assert 50 - W(I_num) == Fr(1250, 49) and close(float(Fr(1250, 49)), 25.5102, 1e-4)
s2 = Fr(1, 10) / (1 - Fr(72, 100))        # supplier proposes first
assert s2 == Fr(5, 14) and s2 * 10 == Fr(25, 7) and W(Fr(25, 7)) == Fr(2875, 98)
assert close(float(Fr(2875, 98)), 29.3367, 1e-4)
assert sp.limit(sp.limit(s_sup.subs(d1, d), d2, d), d, 1) == sp.Rational(1, 2)

# Q4: PD + two-round bargaining over B with proposer rights as reward.
T, R, P, S, B, dd = 5, 3, 1, 0, 10, Fr(1, 5)
prop, resp, coin = (1 - dd) * B, dd * B, Fr(B, 2)
red = {('C', 'C'): (R + coin, R + coin), ('D', 'C'): (T + resp, S + prop),
       ('C', 'D'): (S + prop, T + resp), ('D', 'D'): (P + coin, P + coin)}
assert red[('C', 'C')] == (8, 8) and red[('D', 'C')] == (7, 8) and red[('D', 'D')] == (6, 6)
assert red[('C', 'C')][0] > red[('D', 'C')][0] and red[('C', 'D')][0] > red[('D', 'D')][0]
Bmin = Fr(max(T - R, P - S)) / (Fr(1, 2) - dd)
assert Bmin == Fr(20, 3)
Binf = Fr(max(T - R, P - S)) * 2 * (1 + dd) / (1 - dd)
assert Binf == 6
for _ in range(500):   # dominance iff B(1/2 - delta) > max(T-R, P-S)
    S_, P_, R_, T_ = sorted(random.uniform(-5, 5) for _ in range(4))
    de, Bb = random.uniform(0, 0.49), random.uniform(0, 60)
    vsC = (R_ + Bb / 2) - (T_ + de * Bb); vsD = (S_ + (1 - de) * Bb) - (P_ + Bb / 2)
    assert (vsC > 0 and vsD > 0) == (Bb * (0.5 - de) > max(T_ - R_, P_ - S_))

# ---------------- Block 2 ----------------
# Q5a: cycle (C,C),(C,C),(D,D): average = (R(1+d)+P d^2)/(1+d+d^2)
Rs, Ps = sp.symbols('R P')
avg = (1 - d) * (Rs + Rs * d + Ps * d ** 2) / (1 - d ** 3)
assert sp.simplify(avg - (Rs * (1 + d) + Ps * d ** 2) / (1 + d + d ** 2)) == 0
# Q5b: (4,4) target, deviation 9, stage NE (3,3) and (1,1), no discounting: k >= 5/2 -> 3 final periods.
assert ceil(Fr(9 - 4, 3 - 1)) == 3

# Q6a: tit-for-tat in the PD (4,4),(5,-1),(1,1) is an SPE for no delta (Lecture 6 slides): check every
# one-stage deviation of player 1 in each of the four TFT states (state = last period's profile).
U = {('C', 'C'): 4, ('D', 'C'): 5, ('C', 'D'): -1, ('D', 'D'): 1}
def tft_value(state, de, horizon=4000):
    a1, a2 = state; v, disc = 0.0, 1.0
    for _ in range(horizon):
        a1, a2 = a2, a1                      # each copies the other's last action
        v += disc * U[(a1, a2)]; disc *= de
    return v
def tft_spe(de):
    for st in U:
        presc = st[1]                        # player 1 copies player 2's last action
        other = st[0]                        # player 2 copies player 1's last action
        for act in 'CD':
            if act == presc:
                continue
            on = U[(presc, other)] + de * tft_value((presc, other), de)
            dev = U[(act, other)] + de * tft_value((act, other), de)
            if dev > on + 1e-9:
                return False
    return True
assert not any(tft_spe(i / 100) for i in range(1, 100))

# Q7: partnership with shares alpha, 1-alpha; output y per effort, cost c.
al, y, c = sp.symbols('alpha y c', positive=True)
Ti, Ri, Pi = al * y, 2 * al * y - c, 0
thr = sp.simplify((Ti - Ri) / (Ti - Pi))
assert sp.simplify(thr - (c - al * y) / (al * y)) == 0
alpha_min = sp.solve(sp.Eq((c - al * y) / (al * y), d), al)[0]
assert sp.simplify(alpha_min - c / (y * (1 + d))) == 0
lo = Fr(7, 10 * (1 + Fr(9, 10)))
hi1 = 1 - Fr(7, 10 * (1 + Fr(1, 2)))
hi2 = 1 - Fr(7, 10 * (1 + Fr(3, 10)))
assert lo == Fr(7, 19) and hi1 == Fr(8, 15) and hi2 == Fr(6, 13)
assert close(float(lo), 0.368421, 1e-6) and close(float(hi1), 0.533333, 1e-6) and close(float(hi2), 0.461538, 1e-6)
assert lo <= Fr(1, 2) <= hi1 and not (Fr(1, 2) <= hi2)
assert Fr(3, 10) < lo and hi1 < Fr(7, 10)           # shares keep the stage game a PD (alpha*y < c both)
assert 1 / (1 + Fr(9, 10)) + 1 / (1 + Fr(3, 10)) <= Fr(10, 7)

# Q8: chicken (S,S)=a, winner w, loser l, crash 0.
a_, w_, l_ = 4, 5, 1
pm = Fr(l_, w_ - a_ + l_)                 # prob of Swerve in the mixed NE
assert pm == Fr(1, 2) and a_ * pm + l_ * (1 - pm) == w_ * pm
vm = w_ * pm
assert vm == Fr(5, 2)
dP = Fr(w_ - a_, w_ - l_); dM = Fr(w_ - a_) / (w_ - vm)
assert dP == Fr(1, 4) and dM == Fr(2, 5)
assert min(max(1 + 3 * qq, 5 * qq) for qq in [i / 1000 for i in range(1001)]) == 1   # minmax = l
alt1 = (5 + 0.3) / 1.3; alt2 = (1 + 5 * 0.3) / 1.3
assert close(alt1, 4.076923, 1e-6) and close(alt2, 1.923077, 1e-6)
assert close((5 + Fr(1, 3)) / (1 + Fr(1, 3)), 4)     # alternation leader indifferent at d=1/3
A_, W_, L_ = sp.symbols('a w l', positive=True)
dPs = (W_ - A_) / (W_ - L_)
assert sp.simplify(sp.diff(dPs, W_) - (A_ - L_) / (W_ - L_) ** 2) == 0
vms = W_ * L_ / (W_ - A_ + L_)
assert sp.simplify(vms - L_ - L_ * (A_ - L_) / (W_ - A_ + L_)) == 0

# ---------------- Block 3 ----------------
# Q9a: Cournot grim-trigger cutoff with n firms: (n+1)^2/(n^2+6n+1); n=3 -> 4/7.
n = sp.symbols('n', positive=True)
qm = sp.Rational(1, 2) / n                             # a-c=1, b=1
pic = qm * (1 - n * qm)
qd = (1 - (n - 1) * qm) / 2
pid = qd ** 2
pin = 1 / (n + 1) ** 2
cut = sp.simplify((pid - pic) / (pid - pin))
assert sp.simplify(cut - (n + 1) ** 2 / (n ** 2 + 6 * n + 1)) == 0
assert cut.subs(n, 3) == sp.Rational(4, 7) and cut.subs(n, 2) == sp.Rational(9, 17)
# Q9b: lowest sustainable symmetric output for delta < 9/17.
qq = sp.symbols('q', positive=True)
ic = (1 - 2 * qq) * qq - (1 - d) * (1 - qq) ** 2 / 4 - d / 9
roots = sp.solve(sp.Eq(ic, 0), qq)
assert any(sp.simplify(r - (9 - 5 * d) / (3 * (9 - d))) == 0 for r in roots)
qlow = (9 - 5 * d) / (3 * (9 - d))
assert qlow.subs(d, sp.Rational(9, 17)) == sp.Rational(1, 4) and qlow.subs(d, 0) == sp.Rational(1, 3)
assert sp.simplify(sp.diff(qlow, d) + 36 / (3 * (9 - d) ** 2)) == 0     # = -12/(9-d)^2 < 0
# Q10a: Bertrand n firms cutoff 1-1/n independent of demand (monopoly profit cancels).
PiM = sp.symbols('Pi_M', positive=True)
assert sp.simplify(sp.solve(sp.Eq(PiM / n / (1 - d), PiM), d)[0] - (1 - 1 / n)) == 0

# Q11: reputation with detection probability gamma.
k, pr, g = sp.symbols('k p gamma', positive=True)
honest = (pr - k) / (1 - d)
cheat = pr + d * (1 - g) * (pr - k) / (1 - d)
cond = sp.simplify((honest - cheat) * (1 - d))
assert sp.simplify(cond - (d * g * (pr - k) - (1 - d) * k)) == 0
pmin = sp.solve(sp.Eq(cond, 0), pr)[0]
assert sp.simplify(pmin - k * (1 + (1 - d) / (d * g))) == 0
f = lambda gam: 20 * (1 + Fr(1, 10) / (Fr(9, 10) * gam))
assert close(float(f(Fr(1))), 22.2222, 1e-4) and close(float(f(Fr(1, 4))), 28.8889, 1e-4)
assert close(float(f(Fr(1, 20))), 64.4444, 1e-4)
gmin = Fr(1, 10) / (Fr(9, 10) * (Fr(60, 20) - 1))
assert gmin == Fr(1, 18) and f(gmin) == 60

# Q12: asymmetric Bertrand cartel with side payment.
A, c1, c2 = 100, 10, 30
pm_ = Fr(A + c1, 2); PiM_ = (pm_ - c1) * (A - pm_)
pi1N = (c2 - c1) * (A - c2); D2 = (pm_ - c2) * (A - pm_)
G = PiM_ - pi1N
assert (pm_, PiM_, pi1N, D2, G) == (55, 2025, 1400, 1125, 625)
dfeas = Fr(D2, D2 + G)
assert dfeas == Fr(9, 14) and Fr(A - c1, 2 * (A - c2)) == dfeas
drub = (-G + sqrt(G ** 2 + 4 * D2 ** 2)) / (2 * D2)
assert close(drub, 0.76009, 1e-4) and close(9 * drub ** 2 + 5 * drub - 9, 0, 1e-9)
assert close(float(D2 * (1 - dfeas)), float(G * dfeas)) and close(float(G * dfeas), 401.7857, 1e-3)
assert close(625 * drub / (1 + drub), 1125 * (1 - drub), 1e-6) and close(1125 * (1 - drub), 269.90, 1e-2)
Au, c1s, c2s = sp.symbols('A c_1 c_2', positive=True)
u, dl = Au - c1s, c2s - c1s
Gs = u ** 2 / 4 - dl * (u - dl)
assert sp.simplify(Gs - (u / 2 - dl) ** 2) == 0
D2s = (u / 2 - dl) * (u / 2)
dfs = sp.simplify(D2s / (D2s + Gs))
assert sp.simplify(dfs - (Au - c1s) / (2 * (Au - c2s))) == 0
assert sp.simplify(sp.diff(dfs, c2s) - (Au - c1s) / (2 * (Au - c2s) ** 2)) == 0
assert sp.simplify(sp.diff(dfs, Au) - (c1s - c2s) / (2 * (Au - c2s) ** 2)) == 0
assert sp.simplify(dfs.subs(c2s, c1s)) == sp.Rational(1, 2)

print("all checks passed")
