"""Numeric checks for Aula/advanced/lecture-03-advanced.tex (mixed strategies closed,
extensive form, Kuhn, backward induction, SPE). Run: python -I lecture-03_check.py
Every number the deck asserts is checked here with exact fractions where possible.
"""
from fractions import Fraction as Fr
from itertools import product
import random

ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)


# ------------------------------------------------------------------ 1. Edgeworth (slides 4-6)
# Q(p) = 100 - p, capacity 60, c = 5, efficient rationing (residual 40 - p).
def profit(pi, pj, c=5, k=60):
    d = lambda p: max(100 - p, 0)
    if pi < pj:
        return (pi - c) * min(d(pi), k)
    if pi == pj:
        return (pi - c) * min(d(pi) / 2, k)
    return (pi - c) * max(min(d(pi) - min(d(pj), k), k), 0)


check("case 1: deviation to 6 earns 34", profit(6, 5) == 34)
check("case 2: (10,10) earns 225", profit(10, 10) == 225)
check("case 2: undercut to 9.5 earns 270", profit(9.5, 10) == 270)

# Mixed equilibrium of the slides' example (constructed extension).
c, k = Fr(5), Fr(60)
p_hi = Fr(45, 2)                          # argmax (p-5)(40-p)
pi_star = (p_hi - c) * (40 - p_hi)        # 17.5^2
p_lo = c + pi_star / k
check("p_hi = 22.5", p_hi == Fr(45, 2))
check("equilibrium profit 306.25", pi_star == Fr(1225, 4))
check("p_lo = 5 + 306.25/60 = 10.104...", p_lo == Fr(485, 48) and abs(float(p_lo) - 10.1042) < 1e-4)


def F(p):
    p = Fr(p)
    if p <= p_lo:
        return Fr(0)
    if p >= p_hi:
        return Fr(1)
    return (k - pi_star / (p - c)) / (20 + p)


def payoff_vs_F(p):
    p = Fr(p)
    Fp = F(p)
    return (p - c) * (k * (1 - Fp) + max(40 - p, 0) * Fp)


check("F(p_lo)=0, F(p_hi)=1", F(p_lo) == 0 and F(p_hi) == 1)
grid = [p_lo + (p_hi - p_lo) * Fr(i, 200) for i in range(201)]
check("F increasing on the support", all(F(a) < F(b) for a, b in zip(grid[1:-1], grid[2:])))
check("indifference on the support", all(payoff_vs_F(p) == pi_star for p in grid))
outside = [Fr(i, 10) for i in range(50, 1001)]
check("no profitable price outside the support", all(payoff_vs_F(p) <= pi_star for p in outside))
check("F(12) = 65/128, F(15) = 47/56", (F(12), F(15)) == (Fr(65, 128), Fr(47, 56)))

# Appendix (inelastic demand 1, reservation value 1, capacity qbar in (1/2, 1)).
qb = Fr(2, 3)
plo_app = (1 - qb) / qb
Fapp = lambda p: (qb * p - (1 - qb)) / ((2 * qb - 1) * p)
check("appendix p_lo = 1/2 at qbar = 2/3", plo_app == Fr(1, 2))
check("appendix F(p) = 2 - 1/p", all(Fapp(Fr(i, 10)) == 2 - 1 / Fr(i, 10) for i in range(5, 11)))
check("appendix F(1) = 1", Fapp(Fr(1)) == 1)
check("appendix indifference payoff 1 - qbar = 1/3",
      all((1 - Fapp(p)) * qb * p + Fapp(p) * (1 - qb) * p == 1 - qb for p in [Fr(1, 2), Fr(3, 5), Fr(4, 5), Fr(1)]))

# ------------------------------------------------------------------ 2. Battle of the sexes mixed
uA = {("O", "O"): 2, ("O", "F"): 0, ("F", "O"): 0, ("F", "F"): 1}
uC = {("O", "O"): 1, ("O", "F"): 0, ("F", "O"): 0, ("F", "F"): 2}
p, q = Fr(2, 3), Fr(1, 3)  # p = Pr(Alex O), q = Pr(Chris O)
check("Alex indifferent at q = 1/3", 2 * q == 1 - q)
check("Chris indifferent at p = 2/3", p == 2 - 2 * p)
EA = sum(uA[a, b] * (p if a == "O" else 1 - p) * (q if b == "O" else 1 - q) for a in "OF" for b in "OF")
EC = sum(uC[a, b] * (p if a == "O" else 1 - p) * (q if b == "O" else 1 - q) for a in "OF" for b in "OF")
check("mixed BoS payoffs 2/3 each", EA == Fr(2, 3) and EC == Fr(2, 3))
check("miscoordination prob 5/9", p * (1 - q) + (1 - p) * q == Fr(5, 9))

# ------------------------------------------------------------------ 3. Work or shirk (slides 41-42)
def wos(w, g, v, h):
    E = {("W", "M"): w - g, ("W", "N"): w - g, ("S", "M"): 0, ("S", "N"): w}
    M = {("W", "M"): v - w - h, ("W", "N"): v - w, ("S", "M"): -h, ("S", "N"): -w}
    pure = [(a, b) for a in "WS" for b in "MN"
            if E[a, b] >= max(E[x, b] for x in "WS") and M[a, b] >= max(M[a, y] for y in "MN")]
    ps, qm = Fr(h) / w, Fr(g) / w
    indE = (1 - qm) * 0 + 0 == 0 and E["W", "M"] == qm * E["S", "M"] + (1 - qm) * E["S", "N"]
    uM = lambda act: (1 - ps) * M["W", act] + ps * M["S", act]
    return pure, ps, qm, indE and uM("M") == uM("N")


pure, ps, qm, ind = wos(10, 2, 20, 1)
check("work or shirk: no pure NE", pure == [])
check("work or shirk: p* = 0.1, q* = 0.2", (ps, qm) == (Fr(1, 10), Fr(1, 5)) and ind)
_, ps2, qm2, ind2 = wos(10, 2, 20, Fr(1, 2))
check("h = 0.5: shirking 0.05, monitoring 0.2", (ps2, qm2) == (Fr(1, 20), Fr(1, 5)) and ind2)
_, ps3, qm3, ind3 = wos(20, 2, 20, 1)
check("w = 20: shirking 0.05, monitoring 0.1", (ps3, qm3) == (Fr(1, 20), Fr(1, 10)) and ind3)

# ------------------------------------------------------------------ 4. Sequential BoS
S2 = ["OO", "OF", "FO", "FF"]  # Chris: action after O, action after F
def seq_bos(a, s):
    b = s[0] if a == "O" else s[1]
    return uA[a, b], uC[a, b]


ne = [(a, s) for a in "OF" for s in S2
      if seq_bos(a, s)[0] >= max(seq_bos(x, s)[0] for x in "OF")
      and seq_bos(a, s)[1] >= max(seq_bos(a, t)[1] for t in S2)]
check("sequential BoS pure NE = (O,OO),(O,OF),(F,FF)", ne == [("O", "OO"), ("O", "OF"), ("F", "FF")])
# Mixed: Alex F against a*OF + (1-a)*FF is a best reply iff 2a <= 1.
check("Alex plays F iff a <= 1/2", all((2 * Fr(i, 10) <= 1) == (i <= 5) for i in range(11)))

# ------------------------------------------------------------------ 5. Strategy counts
check("dims for (2,3,4): mixed 23, behavioral 6", (2 * 3 * 4 - 1, (2 - 1) + (3 - 1) + (4 - 1)) == (23, 6))

# ------------------------------------------------------------------ 6. Kuhn, constructed example
# P1: U/D at root; after U, P2 picks a/b; after (U,a) P1 picks l/r.
sig = {"Ul": Fr(3, 10), "Ur": Fr(1, 10), "Dl": Fr(2, 10), "Dr": Fr(4, 10)}
bU = sig["Ul"] + sig["Ur"]
bl = sig["Ul"] / bU
check("behavioral: beta(U) = 0.4, beta(l|Ua) = 0.75", (bU, bl) == (Fr(2, 5), Fr(3, 4)))
for s2 in "ab":
    mix, beh = {}, {}
    for s1, pr in sig.items():
        z = "D" if s1[0] == "D" else ("U" + s2 + (s1[1] if s2 == "a" else ""))
        mix[z] = mix.get(z, 0) + pr
    beh = {"D": 1 - bU}
    if s2 == "a":
        beh.update({"Ual": bU * bl, "Uar": bU * (1 - bl)})
    else:
        beh["Ub"] = bU
    check(f"realization equivalence vs {s2}", mix == beh)

# Tadelis 7.10: product construction (b),(c) on random behavioral strategies.
random.seed(3)
for _ in range(200):
    lam, om = Fr(random.randint(0, 20), 20), Fr(random.randint(0, 20), 20)
    al, ta, xi = (Fr(random.randint(0, 20), 20) for _ in range(3))
    # player 1 (b): against each pure s2 = (r, ma, mb)
    for r, ma, mb in product("ab", "tz", "xy"):
        s1mix = {(l, m): (lam if l == "L" else 1 - lam) * (om if m == "W" else 1 - om)
                 for l in "LR" for m in "WE"}
        dist_m = {}
        for (l, m), pr in s1mix.items():
            z = (r, l if r == "a" else m)
            dist_m[z] = dist_m.get(z, 0) + pr
        dist_b = {(r, "L"): lam, (r, "R"): 1 - lam} if r == "a" else {(r, "W"): om, (r, "E"): 1 - om}
        assert {k_: v for k_, v in dist_m.items() if v} == {k_: v for k_, v in dist_b.items() if v}
    # player 2 (c): against each pure s1 = (l, m)
    for l, m in product("LR", "WE"):
        mix2 = {}
        for r, ma, mb in product("ab", "tz", "xy"):
            pr = (al if r == "a" else 1 - al) * (ta if ma == "t" else 1 - ta) * (xi if mb == "x" else 1 - xi)
            z = ("a", l, ma) if r == "a" else ("b", m, mb)
            mix2[z] = mix2.get(z, 0) + pr
        beh2 = {("a", l, "t"): al * ta, ("a", l, "z"): al * (1 - ta),
                ("b", m, "x"): (1 - al) * xi, ("b", m, "y"): (1 - al) * (1 - xi)}
        assert mix2 == beh2
check("Tadelis 7.10 (b),(c): product mixed strategies are realization-equivalent", True)
# (d) 1/2 (a,t) + 1/2 (b,z) has no behavioral equivalent: alpha*tau = 1/2, alpha(1-tau) = 0,
# (1-alpha)(1-tau) = 1/2 has no solution.
sols = [(a_, t_) for a_ in (Fr(i, 200) for i in range(201)) for t_ in (Fr(j, 200) for j in range(201))
        if a_ * t_ == Fr(1, 2) and a_ * (1 - t_) == 0 and (1 - a_) * (1 - t_) == Fr(1, 2)]
check("Tadelis 7.10 (d): no behavioral equivalent on a 201x201 grid", sols == [])
check("7.10 (d): sigma_2 earns 1/2 vs LW, 1 vs RE", (Fr(1, 2) * 1 + Fr(1, 2) * 0, Fr(1, 2) * 0 + Fr(1, 2) * 2) == (Fr(1, 2), 1))
check("7.10 (a): |S1| = 4, |S2| = 8", (len(list(product("LR", "WE"))), len(list(product("ab", "tz", "xy")))) == (4, 8))

# Absent-minded driver (Tadelis p. 142): exit prob p, payoff 4p(1-p) + (1-p)^2.
amd = lambda x: 4 * x * (1 - x) + (1 - x) ** 2
best = max((Fr(i, 300) for i in range(301)), key=amd)
check("absent-minded driver: p* = 1/3, value 4/3 > 1", best == Fr(1, 3) and amd(best) == Fr(4, 3))

# ------------------------------------------------------------------ 7. Ties, multiple SPE (constructed)
# P1: R -> (2,2); L -> P2 chooses x (3,1) or y (0,1).
z_thr = Fr(2, 3)
check("tie example: P1 plays L iff 3z > 2, z* = 2/3", 3 * z_thr == 2)

# ------------------------------------------------------------------ 8. Stackelberg vs Cournot
a_, c_ = 100, 10
q1s = Fr(a_ - c_, 2); q2s = (a_ - c_ - q1s) / 2
P = a_ - q1s - q2s
check("Stackelberg q1=45, q2=22.5, P=32.5", (q1s, q2s, P) == (45, Fr(45, 2), Fr(65, 2)))
check("Stackelberg profits 1012.5 and 506.25", ((P - c_) * q1s, (P - c_) * q2s) == (Fr(2025, 2), Fr(2025, 4)))
qc = Fr(a_ - c_, 3)
check("Cournot 30 each, P=40, profit 900", (qc, a_ - 2 * qc, (a_ - 2 * qc - c_) * qc) == (30, 40, 900))
check("monopoly 45, P=55, profit 2025", (Fr(90, 2), a_ - 45, (a_ - 45 - c_) * 45) == (45, 55, 2025))
check("CS: Cournot 1800, Stackelberg 2278.125", (Fr(60 ** 2, 2), (q1s + q2s) ** 2 / 2) == (1800, Fr(18225, 8)))
check("monopoly CS 1012.5", Fr(45 ** 2, 2) == Fr(2025, 2))
check("leader gains 112.5, follower loses 393.75", ((P - c_) * q1s - 900, 900 - (P - c_) * q2s) == (Fr(225, 2), Fr(1575, 4)))
check("q2 = 30 constant: leader's best reply is 30", Fr(90 - 30, 2) == 30)
check("Tadelis remark: best reply to q1=20 is 35 (book prints 40)", Fr(90 - 20, 2) == 35)

# ------------------------------------------------------------------ 9. MAD / Cuban missile crisis
S1 = ["IR", "ID", "ER", "ED"]; S2m = ["Br", "Bd", "Nr", "Nd"]
def mad(s1, s2):
    if s1[0] == "I":
        return (0, 0)
    if s2[0] == "B":
        return (10, -10)
    return (-5, -5) if (s1[1], s2[1]) == ("R", "r") else (-100, -100)


ne_mad = [(x, y) for x in S1 for y in S2m
          if mad(x, y)[0] >= max(mad(t, y)[0] for t in S1) and mad(x, y)[1] >= max(mad(x, t)[1] for t in S2m)]
check("MAD: six pure NE", sorted(ne_mad) == sorted([("IR", "Nr"), ("IR", "Nd"), ("ID", "Nr"), ("ID", "Nd"), ("ED", "Br"), ("ED", "Bd")]))
# SPE: war-stage NE (R,r) -> N, then I: (IR, Nr); (D,d) -> B, then E: (ED, Bd).
check("MAD SPE case 1: N (-5 > -10), I (0 > -5)", -5 > -10 and 0 > -5)
check("MAD SPE case 2: B (-10 > -100), E (10 > 0)", -10 > -100 and 10 > 0)
# Tadelis 8.2(a): war stage has no NE with non-degenerate mixing.
war = lambda pR, qr: (pR * qr * -5 + (1 - pR * qr) * -100)  # symmetric payoff to each
mixed_ne = []
G = [Fr(i, 40) for i in range(41)]
for pR in G:
    for qr in G:
        u1R, u1D = qr * -5 + (1 - qr) * -100, -100
        u2r, u2d = pR * -5 + (1 - pR) * -100, -100
        br1 = (pR == 1 and u1R >= u1D) or (pR == 0 and u1D >= u1R) or (0 < pR < 1 and u1R == u1D)
        br2 = (qr == 1 and u2r >= u2d) or (qr == 0 and u2d >= u2r) or (0 < qr < 1 and u2r == u2d)
        if br1 and br2:
            mixed_ne.append((pR, qr))
check("Tadelis 8.2(a): war-stage NE are only (R,r) and (D,d)", mixed_ne == [(0, 0), (1, 1)])
check("u1(R) - u1(D) = 95q", all(q_ * -5 + (1 - q_) * -100 + 100 == 95 * q_ for q_ in G))

# ------------------------------------------------------------------ 10. Voluntary BoS (Tadelis Fig. 8.2)
S1v = ["YO", "YF", "NO", "NF"]
def vbos(s1, s2):
    if s1[0] == "N":
        return (Fr(3, 2), Fr(3, 2))
    return uA[s1[1], s2.upper()], uC[s1[1], s2.upper()]


ne_v = [(x, y) for x in S1v for y in "of"
        if vbos(x, y)[0] >= max(vbos(t, y)[0] for t in S1v) and vbos(x, y)[1] >= max(vbos(x, t)[1] for t in "of")]
check("voluntary BoS pure NE: (YO,o),(NO,f),(NF,f)", ne_v == [("YO", "o"), ("NO", "f"), ("NF", "f")])
check("mixed SPE: subgame value 2/3 < 1.5 so N", Fr(2, 3) < Fr(3, 2))

# ------------------------------------------------------------------ 11. Tadelis 7.4 centipede
pots = [Fr(6) * Fr(3, 2) ** k_ for k_ in range(5)]
check("pots 6, 9, 13.5, 20.25, 30.375", pots == [6, 9, Fr(27, 2), Fr(81, 4), Fr(243, 8)])
term = [(Fr(2, 3) * pots[0], Fr(1, 3) * pots[0]), (Fr(1, 3) * pots[1], Fr(2, 3) * pots[1]),
        (Fr(2, 3) * pots[2], Fr(1, 3) * pots[2]), (Fr(1, 3) * pots[3], Fr(2, 3) * pots[3]),
        (Fr(2, 3) * pots[4], Fr(1, 3) * pots[4])]
check("centipede payoffs", term == [(4, 2), (3, 6), (9, Fr(9, 2)), (Fr(27, 4), Fr(27, 2)), (Fr(81, 4), Fr(81, 8))])


def cent_outcome(s1, s2, tm):
    moves = [s1[0], s2[0], s1[1], s2[1]]
    for i, m in enumerate(moves):
        if m == "G":
            return tm[i]
    return tm[4]


def cent_ne(tm):
    S = ["GG", "GS", "SG", "SS"]
    return [(x, y) for x in S for y in S
            if cent_outcome(x, y, tm)[0] >= max(cent_outcome(t, y, tm)[0] for t in S)
            and cent_outcome(x, y, tm)[1] >= max(cent_outcome(x, t, tm)[1] for t in S)]


ne_c = cent_ne(term)
check("7.4(d): four pure NE, all outcome (4,2)",
      sorted(ne_c) == sorted([(x, y) for x in ("GG", "GS") for y in ("GG", "GS")])
      and {cent_outcome(x, y, term) for x, y in ne_c} == {(4, 2)})
g1 = 1 - 1 / (Fr(9) - 3)
M0 = max(Fr(9), Fr(27, 4) * 0 + Fr(81, 4))
g0 = 1 - 1 / (M0 - 3)
check("7.4(d) mixed: g >= 5/6 (h=1), g >= 65/69 (h=0)", (g1, g0) == (Fr(5, 6), Fr(65, 69)))
term_e = term[:4] + [(pots[4] / 2, pots[4] / 2)]
ne_e = cent_ne(term_e)
check("7.4(e): equal split 243/16 each", term_e[4] == (Fr(243, 16), Fr(243, 16)))
check("7.4(e): NE outcomes {(4,2), (243/16, 243/16)}",
      {cent_outcome(x, y, term_e) for x, y in ne_e} == {(4, 2), (Fr(243, 16), Fr(243, 16))}
      and ("SS", "SS") in ne_e)

# ------------------------------------------------------------------ 12. MWG 9.B.4 on random trees
def rand_tree(depth, rng, zero_sum):
    if depth == 0 or rng.random() < 0.2:
        v = rng.randint(-1, 1)
        return ("T", (v, -v) if zero_sum else (v, rng.randint(-1, 1)))
    return ("D", rng.randint(0, 1), [rand_tree(depth - 1, rng, zero_sum) for _ in range(rng.randint(2, 3))])


def spe_payoffs(node):
    """Set of payoff vectors over all pure SPE of the subtree."""
    if node[0] == "T":
        return {node[1]}
    _, i, kids = node
    out = set()
    for choice in product(*[sorted(spe_payoffs(k_)) for k_ in kids]):
        m = max(v[i] for v in choice)
        out |= {v for v in choice if v[i] == m}
    return out


rng = random.Random(11)
multi_nonzero = 0
for _ in range(300):
    t = rand_tree(3, rng, True)
    assert len(spe_payoffs(t)) == 1
    if len(spe_payoffs(rand_tree(3, rng, False))) > 1:
        multi_nonzero += 1
check("MWG 9.B.4: unique SPE payoff in 300 random zero-sum trees", True)
check("non-zero-sum random trees often have several SPE payoffs", multi_nonzero > 30)

print(f"lecture-03 checks: {len(ok)} passed")
print(f"  mixed eq. of the slides' example: p in [{float(p_lo):.4f}, {float(p_hi)}], profit {float(pi_star)}")
print(f"  non-zero-sum trees with several SPE payoffs: {multi_nonzero}/300")
