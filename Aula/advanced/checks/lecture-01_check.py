"""Numeric checks for Aula/advanced/lecture-01-advanced.tex (dominance, IESDS, Pareto, pharmacies).

Run: python -I Aula/advanced/checks/lecture-01_check.py   (asserts every number the deck prints)
"""
from fractions import Fraction as Fr
from itertools import product


def strictly_dominated(u, i, si, S):
    """True if pure si of player i (0/1) is strictly dominated by a pure strategy in S[i] against S[1-i].

    u(i, s1, s2) -> payoff of player i; S = (S1, S2) current surviving sets.
    """
    prof = (lambda a, b: (a, b)) if i == 0 else (lambda a, b: (b, a))
    return any(all(u(i, *prof(t, o)) > u(i, *prof(si, o)) for o in S[1 - i])
               for t in S[i] if t != si)


def iesds(u, S):
    """Maximal simultaneous IESDS (pure dominators); returns list of rounds' surviving sets."""
    S = (list(S[0]), list(S[1]))
    rounds = [S]
    while True:
        new = tuple([s for s in S[i] if not strictly_dominated(u, i, s, S)] for i in (0, 1))
        if new == S:
            return rounds
        S = new
        rounds.append(S)


def matrix_u(M, rows, cols):
    return lambda i, r, c: M[rows.index(r)][cols.index(c)][i]


def pure_ne(M, rows, cols):
    u = matrix_u(M, rows, cols)
    return [(r, c) for r in rows for c in cols
            if all(u(0, r, c) >= u(0, r2, c) for r2 in rows) and all(u(1, r, c) >= u(1, r, c2) for c2 in cols)]


# ---------- 1. Grade game: selfish payoffs (slide 12) and the constructed guilt/envy version ----------
G = [[(0, 0), (3, -1)], [(-1, 3), (1, 1)]]          # rows/cols alpha, beta
ug = matrix_u(G, "ab", "ab")
assert strictly_dominated(ug, 0, "b", (list("ab"), list("ab")))   # alpha strictly dominates beta
assert pure_ne(G, "ab", "ab") == [("a", "a")]


def grade_theta(th):
    return [[(0, 0), (3 - th, -1 - th)], [(-1 - th, 3 - th), (1, 1)]]


assert pure_ne(grade_theta(1), "ab", "ab") == [("a", "a")]                    # theta < 2: PD
assert pure_ne(grade_theta(3), "ab", "ab") == [("a", "a"), ("b", "b")]        # theta > 2: coordination
assert pure_ne(grade_theta(2), "ab", "ab") == [("a", "a"), ("b", "b")]        # knife edge, beta weakly BR
print("1 grade game: alpha dominant; theta>2 turns it into a coordination game (threshold 2)")

# strategies when Pair observes your letter: 2^2 = 4
assert len(list(product("ab", repeat=2))) == 4

# ---------- 2. Prisoner's dilemma (slide 24) and Pareto ----------
PD = [[(-2, -2), (-5, -1)], [(-1, -5), (-4, -4)]]    # rows/cols M, F
upd = matrix_u(PD, "MF", "MF")
assert strictly_dominated(upd, 0, "M", (list("MF"), list("MF")))
assert strictly_dominated(upd, 1, "M", (list("MF"), list("MF")))
cells = {(r, c): PD["MF".index(r)]["MF".index(c)] for r in "MF" for c in "MF"}


def pareto_dominates(a, b):
    return all(x >= y for x, y in zip(a, b)) and any(x > y for x, y in zip(a, b))


pareto_opt = [s for s in cells if not any(pareto_dominates(cells[t], cells[s]) for t in cells)]
assert sorted(pareto_opt) == [("F", "M"), ("M", "F"), ("M", "M")]
print("2 PD: (F,F) DSE, the only non-Pareto-optimal profile")

# ---------- 3. Partnership (slide 4): effort dominant iff c < y/n; all-E Pareto better iff c < y ----------
def partnership(n, y, c, k_others, effort):
    return y * (k_others + effort) / n - c * effort


for n, y, c in [(2, 6, 2.5), (3, 6, 2.5)]:
    dom = all(partnership(n, y, c, k, 1) > partnership(n, y, c, k, 0) for k in range(n))
    assert dom == (c < y / n)
assert 6 / 3 < 2.5 < 6                                # dilemma band at n=3
print("3 partnership: dilemma band y/n < c < y, e.g. y=6, c=2.5, n=3")

# ---------- 4. Example 3 (slide 27 = Tadelis p. 64) ----------
E3 = [[(4, 3), (5, 1), (6, 2)], [(2, 1), (8, 4), (3, 6)], [(3, 0), (9, 6), (2, 8)]]
ue = matrix_u(E3, "UMD", "LCR")
r = iesds(ue, ("UMD", "LCR"))
assert [tuple(map("".join, x)) for x in r] == [("UMD", "LCR"), ("UMD", "LR"), ("U", "LR"), ("U", "L")]
assert not strictly_dominated(ue, 0, "M", (list("UMD"), list("LCR")))   # M, D not dominated in full game
assert not strictly_dominated(ue, 0, "D", (list("UMD"), list("LCR")))
print("4 Example 3: C out, then M and D, then R -> (U,L) in 3 rounds")

# ---------- 5. Weak dominance order dependence: MWG Fig. 8.B.3 ----------
W = [[(5, 1), (4, 0)], [(6, 0), (3, 1)], [(6, 4), (4, 4)]]
# remove U first -> rows M,D: R weakly beats L (1>0, 4=4) -> D beats M at R (4>3) -> (D,R)
assert W[1][1][1] > W[1][0][1] and W[2][1][1] == W[2][0][1] and W[2][1][0] > W[1][1][0]
# remove M first -> rows U,D: L weakly beats R (1>0, 4=4) -> D beats U at L (6>5) -> (D,L)
assert W[0][0][1] > W[0][1][1] and W[2][0][1] == W[2][1][1] and W[2][0][0] > W[0][0][0]
print("5 MWG Fig 8.B.3: weak elimination ends at (D,R), (D,L) or D x {L,R}")

# ---------- 6. Cournot IESDS (Tadelis p. 65; a-c=90, b=1, q^m = 45) ----------
qm = Fr(45)
BR = lambda q: max(Fr(0), qm - q / 2)
lo, hi = Fr(0), Fr(90)
seq = []
for k in range(1, 8):
    lo, hi = BR(hi), BR(lo)                 # simultaneous update of both bounds
    seq.append((lo, hi))
assert seq[0] == (0, 45) and seq[1] == (Fr(45, 2), 45) and seq[2] == (Fr(45, 2), Fr(135, 4))
for k, (l, h) in enumerate(seq[1:], start=2):
    assert h - l == Fr(45, 2 ** (k - 1))     # width halves
assert abs(float((seq[-1][0] + seq[-1][1]) / 2) - 30) < 0.5
print("6 Cournot IESDS: [0,45] -> [22.5,45] -> [22.5,33.75]; width 45/2^(k-1) -> {30}")

# three firms: after round 1 Q_-i in [0, 90] so BR covers [0, 45]: no further elimination
assert BR(Fr(0)) == 45 and max(Fr(0), qm - Fr(90) / 2) == 0
print("6b three firms: IESDS stops at [0,45]^3")

# ---------- 7. Pharmacy mini case: 7 blocks ----------
def u_line(n):
    def u(i, a, b):
        sa, sb = (a, b) if i == 0 else (b, a)
        tot = Fr(0)
        for j in range(1, n + 1):
            da, db = abs(j - sa), abs(j - sb)
            tot += 1 if da < db else (Fr(1, 2) if da == db else 0)
        return tot
    return u


u7 = u_line(7)
for a in range(1, 8):
    for b in range(1, 8):
        f = Fr(a + b - 1, 2) if a < b else (Fr(7, 2) if a == b else 7 - Fr(a + b - 1, 2))
        assert u7(0, a, b) == f
assert u7(0, 2, 5) == 3
row1 = [u7(0, 1, b) for b in range(1, 8)]
row2 = [u7(0, 2, b) for b in range(1, 8)]
assert row1 == [Fr(7, 2), 1, Fr(3, 2), 2, Fr(5, 2), 3, Fr(7, 2)]
assert row2 == [6, Fr(7, 2), 2, Fr(5, 2), 3, Fr(7, 2), 4]
assert u7(0, 4, 1) == 5                       # block 4 vs rival at 1: 5 < 6, so 4 is not dominant
r = iesds(u7, (range(1, 8), range(1, 8)))
assert [x[0] for x in r] == [list(range(1, 8)), [2, 3, 4, 5, 6], [3, 4, 5], [4]]


def walk(x, y, n=7):
    return sum(min(abs(j - x), abs(j - y)) for j in range(1, n + 1))


assert walk(4, 4) == 12 and walk(2, 5) == 6
best = min(walk(x, y) for x in range(1, 8) for y in range(1, 8))
assert best == 6
assert sorted({tuple(sorted((x, y))) for x in range(1, 8) for y in range(1, 8) if walk(x, y) == 6}) == [(2, 5), (2, 6), (3, 6)]
print("7 pharmacies: (4,4) in 3 rounds; walking 12 vs 6 at {2,5},{2,6},{3,6}")

# constructed generalisation: n blocks -> median block(s)
for n in range(3, 16):
    surv = iesds(u_line(n), (range(1, n + 1), range(1, n + 1)))[-1][0]
    exp = [(n + 1) // 2] if n % 2 else [n // 2, n // 2 + 1]
    assert surv == exp, (n, surv)
    if n % 2:
        assert len(iesds(u_line(n), (range(1, n + 1), range(1, n + 1)))) - 1 == (n - 1) // 2
print("7b n blocks: survivors = median block(s); (n-1)/2 rounds for n odd")

# ---------- 8. Real exercises ----------
# Tadelis 4.5
T45 = [[(6, 8), (2, 6), (8, 2)], [(8, 2), (4, 4), (9, 5)], [(8, 10), (4, 6), (6, 7)]]
r = iesds(matrix_u(T45, "UMD", "LCR"), ("UMD", "LCR"))
assert [tuple(map("".join, x)) for x in r] == [("UMD", "LCR"), ("MD", "LCR"), ("MD", "LR")]
assert pure_ne(T45, "UMD", "LCR") == [("M", "R"), ("D", "L")]
print("8a Tadelis 4.5: {M,D} x {L,R}; pure NE (M,R), (D,L)")

# Tadelis 4.10: 5 towers x 25 people, even split on ties
def u_pop(i, a, b):
    return 25 * u_line(5)(i, a, b)


assert u_pop(0, 2, 3) == 50 and u_pop(1, 2, 3) == 75
r = iesds(u_pop, (range(1, 6), range(1, 6)))
assert [x[0] for x in r] == [[1, 2, 3, 4, 5], [2, 3, 4], [3]]
assert [u_pop(0, 2, b) - u_pop(0, 1, b) for b in range(1, 6)] == [Fr(75, 2), Fr(75, 2), Fr(25, 2), Fr(25, 2), Fr(25, 2)]
assert u_pop(0, 3, 3) == Fr(125, 2)
print("8b Tadelis 4.10: towers 1,5 out; then 2,4; {3} rationalizable")

# MWG 8.B.4: order independence on random finite games (pure dominators), random vs maximal order
import random
random.seed(1)


def random_order_iesds(u, S):
    S = [list(S[0]), list(S[1])]
    while True:
        cand = [(i, s) for i in (0, 1) for s in S[i] if strictly_dominated(u, i, s, S)]
        if not cand:
            return S
        i, s = random.choice(cand)
        S[i].remove(s)


for _ in range(400):
    m = random.randint(2, 4)
    M = [[(random.randint(0, 4), random.randint(0, 4)) for _ in range(m)] for _ in range(m)]
    u = matrix_u(M, list(range(m)), list(range(m)))
    full = iesds(u, (range(m), range(m)))[-1]
    for _ in range(3):
        assert random_order_iesds(u, (range(m), range(m))) == [list(full[0]), list(full[1])]
print("8c MWG 8.B.4: random one-at-a-time orders = maximal order on 400 random games")
print("ALL CHECKS PASSED")
