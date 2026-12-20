"""Numeric checks for Aula/advanced/lecture-02-advanced.tex (best responses, rationalizability, Nash, mixed).

Run: python -I Aula/advanced/checks/lecture-02_check.py   (asserts every number the deck prints)
"""
from fractions import Fraction as Fr
from itertools import product
import numpy as np
from scipy.optimize import linprog


def pure_ne(M):
    """Pure NE of bimatrix M[r][c] = (u1, u2) as (row, col) index pairs."""
    R, C = len(M), len(M[0])
    return [(r, c) for r in range(R) for c in range(C)
            if all(M[r][c][0] >= M[r2][c][0] for r2 in range(R))
            and all(M[r][c][1] >= M[r][c2][1] for c2 in range(C))]


def mixed_dominated(A, k):
    """True if row k of payoff matrix A (own payoffs, rows = own strategies) is strictly dominated
    by a mixture of the other rows: LP max eps s.t. sum_j x_j A[j,c] >= A[k,c] + eps for all c."""
    A = np.asarray(A, float)
    others = [j for j in range(A.shape[0]) if j != k]
    n = len(others)
    # variables x_1..x_n, eps ; minimize -eps
    c = np.zeros(n + 1); c[-1] = -1
    A_ub = np.hstack([-A[others].T, np.ones((A.shape[1], 1))])
    b_ub = -A[k]
    A_eq = np.hstack([np.ones((1, n)), np.zeros((1, 1))])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1], bounds=[(0, 1)] * n + [(None, 1)])
    return res.status == 0 and -res.fun > 1e-9


# ---------- 1. Battle of the sexes ----------
BoS = [[(2, 1), (0, 0)], [(0, 0), (1, 2)]]
assert pure_ne(BoS) == [(0, 0), (1, 1)]
q = Fr(1, 3); p = Fr(2, 3)
assert 2 * q == 1 - q and p == 2 - 2 * p
uA = 2 * q; uC = p
assert uA == Fr(2, 3) and uC == Fr(2, 3)
miss = p * (1 - q) + (1 - p) * q
assert miss == Fr(5, 9)
# own payoff change: Alex's (O,O) payoff 2 -> x moves q = 1/(x+1), p unchanged
for x in (2, 3, 5):
    qx = Fr(1, x + 1)
    assert x * qx == 1 - qx
print("1 BoS: (p,q)=(2/3,1/3), each 2/3, miscoordination 5/9")

# ---------- 2. Gibbons Figs 1.3.1-1.3.2: mixed dominance / mixed beliefs ----------
assert Fr(1, 2) * 3 + Fr(1, 2) * 0 == Fr(3, 2) > 1
for qq in [Fr(k, 100) for k in range(0, 101)]:
    best_pure = max(3 * qq, 3 * (1 - qq))
    assert (2 > best_pure) == (Fr(1, 3) < qq < Fr(2, 3))
assert mixed_dominated([[3, 0], [0, 3], [1, 1]], 2)
assert not mixed_dominated([[3, 0], [0, 3], [2, 2]], 2)
print("2 Gibbons: B=1 dominated by 1/2T+1/2M (3/2>1); B=2 best only for q in (1/3,2/3)")

# ---------- 3. Prop 2 needs finiteness: constructed infinite example ----------
# u1(a,L)=0, u1(a,R)=2, u1(n,.)=1-1/n ; n dominated by n+1, a not dominated (R: 2 > 1-1/n)
for n in range(1, 200):
    assert 1 - Fr(1, n + 1) > 1 - Fr(1, n) and 2 > 1 - Fr(1, n)
assert 1 - Fr(1, 2) > 0          # deviation from (a,L) to n=2 pays 1/2 > 0
print("3 infinite counterexample: unique IESDS survivor (a,L) is not a NE")

# ---------- 4. Cournot: P = 100 - Q, c = 10 ----------
a, c = 100, 10
qm, qcp = Fr(a - c, 2), Fr(a - c)
assert (qm, qcp) == (45, 90)
BR = lambda x: max(Fr(0), qm - x / 2)
qs = Fr(2, 3) * qm
assert qs == 30 and BR(qs) == qs
P = a - 2 * qs; prof = (P - c) * qs
assert (2 * qs, P, prof) == (60, 40, 900)
qc = qm / 2
pc = (a - 2 * qc - c) * qc
dev = BR(qc)
pdev = (a - qc - dev - c) * dev
pcart = (a - qc - dev - c) * qc
assert qc == Fr(45, 2) and pc == Fr(2025, 2) and dev == Fr(135, 4)
assert pdev == Fr(18225, 16) and abs(float(pdev) - 1139.06) < 0.01
assert pcart == Fr(6075, 8) and float(pcart) == 759.375
both = (a - 2 * dev - c) * dev
assert both == pcart                     # both at 33.75 -> 759.375 each, not 900
# IESDS sequence in units of q^m: 1/2, 3/4, 5/8, 11/16 -> 2/3
lo, hi = Fr(0), Fr(1)
bounds = []
for _ in range(6):
    lo, hi = 1 - hi / 2, 1 - lo / 2
    bounds.append((lo, hi))
assert bounds[0] == (Fr(1, 2), 1) and bounds[1] == (Fr(1, 2), Fr(3, 4)) and bounds[2] == (Fr(5, 8), Fr(3, 4))
assert bounds[3] == (Fr(5, 8), Fr(11, 16))
# n firms
for n in range(1, 30):
    qi = 2 * qm / (n + 1); Q = n * qi
    assert Q == 2 * n * qm / (n + 1) and BR(Q - qi) == qi
assert 2 * qm / 3 == 30 and 10 + Fr(90, 101) < 11
print("4 Cournot: 30/60/40/900; cartel 1012.5, deviate 1139.06 vs 759.375; n firms 2qm/(n+1)")

# ---------- 5. Bertrand: p^m = (a+c)/2 ; cent grid constructed example ----------
assert Fr(a + c, 2) == 55
eps = Fr(1, 100)
grid = [c + k * eps for k in range(-3, 6)]


def prof_b(pi, pj):
    D = max(Fr(0), a - pi)
    if pi < pj:
        return (pi - c) * D
    if pi == pj:
        return (pi - c) * D / 2
    return Fr(0)


fine = [c + k * eps for k in range(-3, 4600)]          # prices 9.97 .. 55.99 on the grid


def is_ne(p1, p2):
    return all(prof_b(p1, p2) >= prof_b(x, p2) for x in fine) and all(prof_b(p2, p1) >= prof_b(x, p1) for x in fine)


ne = [(x, y) for x in grid for y in grid if is_ne(x, y)]
assert ne == [(c, c), (c + eps, c + eps)], ne
assert prof_b(c + eps, c + eps) == eps * (a - c - eps) / 2
# (c+2e, c+2e) fails: undercut to c+e pays more
assert prof_b(c + eps, c + 2 * eps) > prof_b(c + 2 * eps, c + 2 * eps)
print("5 Bertrand grid: NE (10,10) and (10.01,10.01) only")

# ---------- 6. Monitoring mini case ----------
def monitor(w, g, v, h):
    M = [[(w - g, v - w - h), (w - g, v - w)], [(0, -h), (w, -w)]]   # rows W,S ; cols M,N
    assert pure_ne(M) == []
    s = Fr(h) / w; m = Fr(g) / w
    # manager indifferent given shirk prob s
    uM = (1 - s) * (v - w - h) + s * (-h); uN = (1 - s) * (v - w) + s * (-w)
    assert uM == uN
    # employee indifferent given monitoring prob m
    assert w - g == (1 - m) * w
    return s, m, w - g, uM


s, m, ue, um = monitor(10, 2, 20, 1)
assert (s, m, ue, um) == (Fr(1, 10), Fr(1, 5), 8, 8)
s, m, _, _ = monitor(10, 2, 20, Fr(1, 2))
assert (s, m) == (Fr(1, 20), Fr(1, 5))
s, m, ue, um = monitor(20, 2, 20, 1)
assert (s, m) == (Fr(1, 20), Fr(1, 10)) and um == -1
print("6 monitoring: s=h/w, m=g/w: (0.1,0.2); h=.5 -> (0.05,0.2); w=20 -> (0.05,0.1)")

# ---------- 7. Graduate: 3-player example, Z best only against correlated beliefs ----------
# player 3 payoffs: X = 8 on (A,A), Y = 8 on (B,B), Z = 5 on (A,A) or (B,B), W = 3 always
worst_gap = 1
for p1 in np.linspace(0, 1, 401):
    for p2 in np.linspace(0, 1, 401):
        x, y = p1 * p2, (1 - p1) * (1 - p2)
        z = 5 * (x + y)
        best_other = max(8 * x, 8 * y, 3)
        worst_gap = min(worst_gap, best_other - z)
assert worst_gap > 0.37                   # Z is never a best reply to independent beliefs
assert 5 > max(4, 4, 3)                   # Z is the unique best reply to 1/2 (A,A) + 1/2 (B,B)
print(f"7 correlated example: Z never BR to independent beliefs (min gap {worst_gap:.3f}); best vs correlated")

# ---------- 8. Real exercises ----------
# Gibbons 1.2 / 1.11
G12 = [[(2, 0), (1, 1), (4, 2)], [(3, 4), (1, 2), (2, 3)], [(1, 3), (0, 2), (3, 0)]]
assert pure_ne(G12) == [(0, 2), (1, 0)]     # (T,R), (M,L)
A1 = np.array([[x[0] for x in r] for r in G12]); A2 = np.array([[r[j][1] for r in G12] for j in range(3)])
assert all(A1[0, j] > A1[2, j] for j in range(3))                     # T >> B
assert all(A2[2, j] > A2[1, j] for j in (0, 1)) and A2[2, 2] < A2[1, 2]  # R >> C only after B removed
p1, q1 = Fr(1, 3), Fr(2, 3)                 # p = Pr(T) on {T,M}, q = Pr(L) on {L,R}
assert 4 * (1 - p1) == 2 * p1 + 3 * (1 - p1) == Fr(8, 3)
assert 2 * q1 + 4 * (1 - q1) == 3 * q1 + 2 * (1 - q1) == Fr(8, 3)
assert q1 * 1 + (1 - q1) * 3 == Fr(5, 3) and p1 * 1 + (1 - p1) * 2 == Fr(5, 3)   # B and C pay 5/3 < 8/3
print("8a Gibbons 1.2/1.11: {T,M}x{L,R}; NE (M,L),(T,R), mixed ((1/3,2/3,0),(2/3,0,1/3)), 8/3 each")

# Tadelis 5.3(a) tie counterexample and (b) p.81 game
T = [[(1, 1), (1, 0)], [(1, 0), (0, 1)]]
assert pure_ne(T) == [(0, 0)]
T81 = [[(7, 7), (4, 2), (1, 8)], [(2, 4), (5, 5), (2, 3)], [(8, 1), (3, 2), (0, 0)]]
assert pure_ne(T81) == [(1, 1)]
B1 = [[x[0] for x in r] for r in T81]; B2 = [[r[j][1] for r in T81] for j in range(3)]
assert not any(mixed_dominated(B1, k) for k in range(3)) and not any(mixed_dominated(B2, k) for k in range(3))
half = lambda A, r, j, k: Fr(A[r][j] + A[r][k], 2)
assert [half(B1, r, 0, 1) for r in range(3)] == [Fr(11, 2), Fr(7, 2), Fr(11, 2)]   # U vs 1/2 L + 1/2 C
assert [half(B2, col, 0, 1) for col in range(3)] == [Fr(11, 2), Fr(7, 2), Fr(11, 2)]  # L vs 1/2 U + 1/2 M
# exhaustive check of (a) on strict ordinal 2x2 games (no ties): unique pure NE => unique IESDS survivor
from itertools import permutations
cnt = 0
for u1 in permutations(range(4)):
    for u2 in permutations(range(4)):
        M = [[(u1[0], u2[0]), (u1[1], u2[1])], [(u1[2], u2[2]), (u1[3], u2[3])]]
        ne_ = pure_ne(M)
        if len(ne_) != 1:
            continue
        S = [[0, 1], [0, 1]]
        changed = True
        while changed:
            changed = False
            for i in (0, 1):
                for sI in list(S[i]):
                    for t in S[i]:
                        if t != sI and all((M[t][o][0] > M[sI][o][0]) if i == 0 else (M[o][t][1] > M[o][sI][1]) for o in S[1 - i]):
                            S[i].remove(sI); changed = True; break
        assert S == [[ne_[0][0]], [ne_[0][1]]]
        cnt += 1
assert cnt > 0
print(f"8b Tadelis 5.3: ties break (a); (a) holds on all {cnt} strict 2x2 games with a unique pure NE; p.81 game: nothing mixed-dominated")

# Gibbons 1.12
G = [[(2, 1), (0, 2)], [(1, 2), (3, 0)]]
assert pure_ne(G) == []
pT, qL = Fr(2, 3), Fr(3, 4)
assert pT * 1 + (1 - pT) * 2 == 2 * pT          # player 2 indifferent: 4/3
assert 2 * qL == qL + 3 * (1 - qL)              # player 1 indifferent: 3/2
assert (2 * qL, 2 * pT) == (Fr(3, 2), Fr(4, 3))
print("8c Gibbons 1.12: p(T)=2/3, q(L)=3/4; payoffs 3/2, 4/3")

# MWG 8.D.6 instance (BoS): D1(q)=3q-1, D2(p)=3p-2
u, l, w_, y = 2, 0, 0, 1
v, m_, x_, z = 1, 0, 0, 2
D1 = lambda qq: qq * (u - w_) + (1 - qq) * (l - y)
D2 = lambda pp: pp * (v - m_) + (1 - pp) * (x_ - z)
assert D1(Fr(1, 3)) == 0 and D2(Fr(2, 3)) == 0
print("8d MWG 8.D.6 on BoS: zeros q0=1/3, p0=2/3")
print("ALL CHECKS PASSED")
