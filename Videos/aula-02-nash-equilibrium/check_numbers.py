"""Assert every number the narration or the screen states. Run: python -I check_numbers.py"""
from fractions import Fraction as F
from itertools import product


def close(a, b, tol=1e-9):
    return abs(a - b) < tol


def pure_nash(u1, u2, rows, cols):
    """Pure Nash equilibria of a bimatrix game given as dicts keyed by (row, col)."""
    return sorted((r, c) for r, c in product(rows, cols)
                  if all(u1[r, c] >= u1[r2, c] for r2 in rows)
                  and all(u2[r, c] >= u2[r, c2] for c2 in cols))


# --- Prisoner's dilemma (slide 4): player 1 rows, M = mum, F = fink
pd1 = {("M", "M"): -2, ("M", "F"): -5, ("F", "M"): -1, ("F", "F"): -4}
pd2 = {(r, c): pd1[c, r] for r, c in pd1}
assert all(pd1["F", c] > pd1["M", c] for c in "MF")          # F strictly dominates M
assert pure_nash(pd1, pd2, "MF", "MF") == [("F", "F")]
assert pd1["M", "M"] > pd1["F", "F"] and pd2["M", "M"] > pd2["F", "F"]   # Pareto

# --- Battle of the sexes (slide 9): Alex rows, Chris columns
a = {("O", "O"): 2, ("O", "F"): 0, ("F", "O"): 0, ("F", "F"): 1}
c = {("O", "O"): 1, ("O", "F"): 0, ("F", "O"): 0, ("F", "F"): 2}
assert pure_nash(a, c, "OF", "OF") == [("F", "F"), ("O", "O")]
q = F(1, 3)                                    # Chris plays O with q: 2q = 1 - q
assert 2 * q == 1 - q
p = F(2, 3)                                    # Alex plays O with p: p = 2 - 2p
assert p == 2 - 2 * p
assert 2 * q == F(2, 3) and p == F(2, 3)       # each expects 2/3
assert p * (1 - q) + (1 - p) * q == F(5, 9)    # miscoordination
assert p * q == F(2, 9) and (1 - p) * (1 - q) == F(2, 9)
assert 2 * p * q + 1 * (1 - p) * (1 - q) == F(2, 3)

# --- Road game (slide 18)
r1 = {("L", "L"): 1, ("L", "R"): 0, ("R", "L"): 0, ("R", "R"): 1}
assert pure_nash(r1, r1, "LR", "LR") == [("L", "L"), ("R", "R")]

# --- Synergies, Tadelis 5.10 (p. 97), a = 2 chosen here
A = 2
v = lambda ei, ej: (A + ej) * ei - ei ** 2
br = lambda ej: (A + ej) / 2
assert br(2) == 2 and br(0) == 1                  # NE e = a = 2; intercept 1
assert v(2, 2) == 4 and v(3, 3) == 6 and v(3, 2) == 3
assert max(v(x / 100, 2) for x in range(0, 501)) == v(2, 2)

# --- Cournot (slides 20-27): P = 100 - Q, c = 10
a_, b_, c_ = 100, 1, 10
qm = (a_ - c_) / (2 * b_)
qcp = (a_ - c_) / b_
assert qm == 45 and qcp == 90
BR = lambda qj: max(qm - qj / 2, 0)
prof = lambda qi, qj: (a_ - b_ * (qi + qj) - c_) * qi
qs = 30
assert BR(qs) == qs and qs == 2 * qm / 3
assert 2 * qs == 60 and a_ - 2 * qs == 40 and prof(qs, qs) == 900
assert prof(45, 0) == 2025 and prof(22.5, 22.5) == 1012.5
assert BR(22.5) == 33.75 and a_ - 56.25 == 43.75
assert close(prof(33.75, 22.5), 1139.0625) and close(prof(22.5, 33.75), 759.375)
assert prof(22.5, 30) == 843.75 and prof(30, 22.5) == 1125
assert prof(30, 22.5) > prof(22.5, 22.5) and prof(30, 30) > prof(22.5, 30)   # 30 dominates
lo, hi = 0.0, 45.0                             # rationalizability: round 1 leaves [0, 45]
seq = [45.0]
for _ in range(4):
    lo, hi = BR(hi), BR(lo)
    seq += [lo] if len(seq) % 2 else [hi]
assert seq == [45.0, 22.5, 33.75, 28.125, 30.9375]
assert [s / qm for s in seq[1:]] == [0.5, 0.75, 0.625, 0.6875]       # 1/2, 3/4, 5/8, 11/16
for n, qi in [(1, 45), (2, 30), (3, 22.5), (9, 9)]:
    assert 2 * qm / (n + 1) == qi
assert [2 * n * qm / (n + 1) for n in (1, 2, 3, 9)] == [45, 60, 67.5, 81]
assert [a_ - 2 * n * qm / (n + 1) for n in (1, 2, 3, 9)] == [55, 40, 32.5, 19]

# --- Bertrand (slides 29-40): Q = 100 - p, c = 10
pm = (a_ / b_ + c_) / 2
assert pm == 55 and (pm - c_) * (a_ - b_ * pm) == 2025
assert (40 - c_) * (a_ - 40) == 1800 and (40 - c_) * (a_ - 40) / 2 == 900
assert all((x - c_) * (a_ - x) < 1800 for x in [39, 39.9, 39.99])   # sup not attained

# --- Monitoring remote work (slides 53-55)
def monitoring(w, g, v, h):
    u_e = {("W", "M"): w - g, ("W", "N"): w - g, ("S", "M"): 0, ("S", "N"): w}
    u_m = {("W", "M"): v - w - h, ("W", "N"): v - w, ("S", "M"): -h, ("S", "N"): -w}
    return u_e, u_m


ue, um = monitoring(10, 2, 20, 1)
assert [ue["W", "M"], um["W", "M"], ue["W", "N"], um["W", "N"]] == [8, 9, 8, 10]
assert [ue["S", "M"], um["S", "M"], ue["S", "N"], um["S", "N"]] == [0, -1, 10, -10]
assert pure_nash(ue, um, "WS", "MN") == []
m, s = F(2, 10), F(1, 10)                      # m* = g/w, s* = h/w
assert ue["W", "M"] == m * ue["S", "M"] + (1 - m) * ue["S", "N"] == 8
pay_M = (1 - s) * um["W", "M"] + s * um["S", "M"]
pay_N = (1 - s) * um["W", "N"] + s * um["S", "N"]
assert pay_M == pay_N == 8
assert F(1, 2) / 10 == F(5, 100)               # h = 0.5: s* = 0.05; m* unchanged 0.2
assert F(1, 20) == F(5, 100) and F(2, 20) == F(1, 10)   # w = 20: s* = 0.05, m* = 0.1
ue2, um2 = monitoring(10, 2, 20, F(1, 2))
s2 = F(1, 20)
assert (1 - s2) * um2["W", "N"] + s2 * um2["S", "N"] == 9   # firm's payoff rises 8 -> 9
assert ue2["W", "M"] == m * ue2["S", "M"] + (1 - m) * ue2["S", "N"]   # m* still 0.2

print("check_numbers: all assertions pass")
