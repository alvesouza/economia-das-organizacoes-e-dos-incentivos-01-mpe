"""Numeric checks for Aula/advanced/lecture-04-advanced.tex (Brexit game, credibility,
subgames and SPE, commitment, start of repeated games). Run: python -I lecture-04_check.py
"""
from fractions import Fraction as Fr
from itertools import product
import random

ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)


# ------------------------------------------------------------------ 1. Brexit (slides 4-10)
PASS = Fr(4, 5)
DEAL = {"F": (19, 13), "N": (23, 9), "U": (27, 5)}  # (UK cost, EU cost), GBP bn
PREP, MIT, HARD_UK, HARD_EU = 5, Fr(25, 2), 35, 18


def accept(prep, d, mit=MIT):
    """Expected payoffs (UK, EU) when the UK presents deal d to Parliament."""
    s = PREP if prep == "P" else 0
    hard = (HARD_UK - mit + PREP) if prep == "P" else HARD_UK
    return (-(PASS * (DEAL[d][0] + s) + (1 - PASS) * hard), -(PASS * DEAL[d][1] + (1 - PASS) * HARD_EU))


def reject(prep, mit=MIT):
    return (-((HARD_UK - mit + PREP) if prep == "P" else HARD_UK), -HARD_EU)


check("prepared hard Brexit cost 27.5", reject("P") == (Fr(-55, 2), -18))
exp_P = {d: accept("P", d) for d in "FNU"}
exp_D = {d: accept("D", d) for d in "FNU"}
check("prepared accept: -24.7/-14, -27.9/-10.8, -31.1/-7.6",
      exp_P == {"F": (Fr(-247, 10), -14), "N": (Fr(-279, 10), Fr(-54, 5)), "U": (Fr(-311, 10), Fr(-38, 5))})
check("unprepared accept: -22.2, -25.4, -28.6",
      [exp_D[d][0] for d in "FNU"] == [Fr(-111, 5), Fr(-127, 5), Fr(-143, 5)])
check("0.8*(-24) + 0.2*(-27.5) = -24.7", Fr(4, 5) * -24 + Fr(1, 5) * Fr(-55, 2) == Fr(-247, 10))

RANK = {"U": 1, "N": 2, "F": 3, "0": 4}
UK = [a + b for a in "PD" for b in "UNF0"]
EU = [a + b for a in "UNF" for b in "UNF"]


def pay(u, e):
    prep, th = u[0], u[1]
    d = e[0] if prep == "P" else e[1]
    return accept(prep, d) if th != "0" and RANK[d] >= RANK[th] else reject(prep)


ne = [(u, e) for u in UK for e in EU
      if pay(u, e)[0] >= max(pay(x, e)[0] for x in UK) and pay(u, e)[1] >= max(pay(u, y)[1] for y in EU)]
check("Brexit strategic form: 9 pure NE", len(ne) == 9)
check("the 9 NE", sorted(ne) == sorted([("PF", "FU"), ("PF", "FN"), ("P0", "UU"), ("P0", "NU"), ("DN", "UN"),
                                         ("DN", "NN"), ("DF", "UF"), ("DF", "NF"), ("DF", "FF")]))
check("(DF,FF) column FU: DF -35 vs DU -28.6", (pay("DF", "FU")[0], pay("DU", "FU")[0]) == (-35, Fr(-143, 5)))
check("(DF,FF) column FF: DF = DU = -22.2", pay("DF", "FF")[0] == pay("DU", "FF")[0] == Fr(-111, 5))


def bi(mit=MIT):
    """Backward induction; returns (UK prep choice, EU offers, payoffs)."""
    res = {}
    for prep in "PD":
        best = None
        for d in "FNU":
            a, r = accept(prep, d, mit), reject(prep, mit)
            assert a[0] != r[0]
            out = a if a[0] > r[0] else r
            if best is None or out[1] > best[1][1]:
                best = (d, out)
        res[prep] = best
    choice = "P" if res["P"][1][0] > res["D"][1][0] else "D"
    return choice, res["P"][0], res["D"][0], res[choice][1]


ch, offP, offD, val = bi()
check("BI: prepare; F if prepared, U if not; payoffs (-24.7,-14)", (ch, offP, offD, val) == ("P", "F", "U", (Fr(-247, 10), -14)))
check("prepared UK rejects N: -27.9 < -27.5", exp_P["N"][0] < reject("P")[0])
check("not preparing gives -28.6", exp_D["U"][0] == Fr(-143, 5))
refund = lambda c: -(PASS * c + (1 - PASS) * Fr(55, 2))
check("refunded preparation: prepared UK accepts c < 27.5, incl. U (27)",
      refund(27) > reject("P")[0] and refund(Fr(55, 2)) == reject("P")[0])
check("subgames in the reduced tree: 1 + 2 + 6 = 9; with Nature nodes 9 + 6 = 15", 1 + 2 + 6 == 9 and 9 + 6 == 15)

# Mitigation thresholds (constructed): prepared UK presents deal c iff c < 35 - M.
regions = {}
for mit in [Fr(7), Fr(17, 2), Fr(19, 2), Fr(10), Fr(25, 2), Fr(14), Fr(17)]:
    regions[mit] = bi(mit)
check("M=7, 8.5: do not prepare, U", all(regions[m][0] == "D" for m in (Fr(7), Fr(17, 2))))
check("M=9.5, 10: prepare, neutral deal", all(regions[m][:2] == ("P", "N") for m in (Fr(19, 2), Fr(10))))
check("M=12.5, 14: prepare, favourable deal", all(regions[m][:2] == ("P", "F") for m in (Fr(25, 2), Fr(14))))
check("M=17: prepare, every deal rejected (hard Brexit, UK -23)", regions[Fr(17)][0] == "P" and regions[Fr(17)][3] == (-23, -18))
check("thresholds: N rejected iff M>12, F iff M>16, U iff M>8",
      (35 - 23, 35 - 19, 35 - 27) == (12, 16, 8))
check("UK cost with neutral deal 30.4 - 0.2M < 28.6 iff M > 9", Fr(304, 10) - Fr(2, 10) * 9 == Fr(286, 10))
check("UK cost with favourable deal 27.2 - 0.2M at M=12.5 is 24.7", Fr(272, 10) - Fr(2, 10) * Fr(25, 2) == Fr(247, 10))

# Secret preparation (Cases/Brexit/brexit-game.pdf, unobservable variant).
sig = (14 - Fr(38, 5)) / (18 - Fr(38, 5))
tau = (Fr(143, 5) - Fr(55, 2)) / (Fr(143, 5) - Fr(55, 2) + Fr(247, 10) - Fr(111, 5))
check("secret: sigma = 8/13, tau = 11/36", (sig, tau) == (Fr(8, 13), Fr(11, 36)))
uUK = Fr(-55, 2) + Fr(14, 5) * tau
check("secret: UK -1199/45 = -26.64, EU -14", uUK == Fr(-1199, 45) and abs(float(uUK) + 26.644) < 1e-3)
check("value of observability 35/18 = 1.94", Fr(-247, 10) - uUK == Fr(35, 18))
check("neutral offer costs EU 198/13 > 14", sig * 18 + (1 - sig) * Fr(54, 5) == Fr(198, 13))
hard = sig * (tau * Fr(1, 5) + (1 - tau)) + (1 - sig) * Fr(1, 5)
check("hard Brexit prob 317/585 = 0.54", hard == Fr(317, 585))
# no pure NE in the reduced secret game
red = {("P", "F"): (Fr(-247, 10), -14), ("P", "N"): (Fr(-55, 2), -18), ("P", "U"): (Fr(-55, 2), -18),
       ("D", "F"): (Fr(-111, 5), -14), ("D", "N"): (Fr(-127, 5), Fr(-54, 5)), ("D", "U"): (Fr(-143, 5), Fr(-38, 5))}
pne = [(a, b) for a in "PD" for b in "FNU"
       if red[a, b][0] >= max(red[x, b][0] for x in "PD") and red[a, b][1] >= max(red[a, y][1] for y in "FNU")]
check("secret game: no pure NE", pne == [])

# ------------------------------------------------------------------ 2. Commitment: Stackelberg vs Cournot
for a_, c_ in [(100, 10), (1, 0), (10, 4)]:
    a_, c_ = Fr(a_), Fr(c_)
    qL = (a_ - c_) / 2; qF = (a_ - c_ - qL) / 2; P = a_ - qL - qF
    assert (P - c_) * qL == (a_ - c_) ** 2 / 8 and (P - c_) * qF == (a_ - c_) ** 2 / 16
    qC = (a_ - c_) / 3
    assert (a_ - 2 * qC - c_) * qC == (a_ - c_) ** 2 / 9
check("leader (a-c)^2/8 > Cournot (a-c)^2/9 > follower (a-c)^2/16", Fr(1, 8) > Fr(1, 9) > Fr(1, 16))
check("a=100,c=10: 1012.5, 900, 506.25", (Fr(90 ** 2, 8), Fr(90 ** 2, 9), Fr(90 ** 2, 16)) == (Fr(2025, 2), 900, Fr(2025, 4)))
# Matching pennies, sequential: leader 0 < 1/2.
mp = {("U", "L"): (1, 0), ("U", "R"): (0, 1), ("D", "L"): (0, 1), ("D", "R"): (1, 0)}
lead = max(min(mp[m, b][0] for b in "LR" if mp[m, b][1] == max(mp[m, x][1] for x in "LR")) for m in "UD")
check("matching pennies: leader gets 0 < 1/2", lead == 0)

# ------------------------------------------------------------------ 3. Repeated games: counting
for T in (1, 2, 3):
    nsets = sum(4 ** t for t in range(T))
    assert nsets == (4 ** T - 1) // 3
check("2x2 stage, T=2: 5 information sets, 32 strategies", ((4 ** 2 - 1) // 3, 2 ** 5) == (5, 32))
check("T=3: 21 information sets, 2^21 = 2097152 strategies", ((4 ** 3 - 1) // 3, 2 ** 21) == (21, 2097152))
d = Fr(9, 10)
check("discounted sum 1 + 0.9*1 + 0.81*1 = 2.71", sum(d ** t for t in range(3)) == Fr(271, 100))

# Two-stage PD (Gibbons 2.12 example): payoffs (L,L)=(1,1),(L,R)=(5,0),(R,L)=(0,5),(R,R)=(4,4).
st = {("L", "L"): (1, 1), ("L", "R"): (5, 0), ("R", "L"): (0, 5), ("R", "R"): (4, 4)}
hist = list(product("LR", "LR"))
S = list(product("LR", repeat=5))  # (stage-1, after LL, LR, RL, RR) from the player's own viewpoint


def total(s1, s2):
    a1, a2 = s1[0], s2[0]
    h = hist.index((a1, a2))
    b1, b2 = s1[1 + h], s2[1 + hist.index((a2, a1))]  # player 2 indexes histories as (own, other)
    return tuple(st[a1, a2][i] + st[b1, b2][i] for i in (0, 1))


ne2 = [(x, y) for x in S for y in S
       if total(x, y)[0] >= max(total(t, y)[0] for t in S) and total(x, y)[1] >= max(total(x, t)[1] for t in S)]
spe2 = [(x, y) for x, y in ne2 if x == ("L",) * 5 and y == ("L",) * 5]
check("two-stage PD: 32 strategies, 16 pure NE, all with payoff (2,2)",
      len(S) == 32 and len(ne2) == 16 and {total(x, y) for x, y in ne2} == {(2, 2)})
check("two-stage PD: unique SPE (L everywhere)", len(spe2) == 1)

# ------------------------------------------------------------------ 4. Tadelis 8.8
E = {"Out": (0, 10), ("In", "W"): (1 - 2, 1), ("In", "A"): (4 - 2, 4)}
check("8.8 payoffs (0,10), (-1,1), (2,4)", (E["Out"], E["In", "W"], E["In", "A"]) == ((0, 10), (-1, 1), (2, 4)))
check("8.8 SPE: A (4>1), In (2>0)", 4 > 1 and 2 > 0)
w_thr = Fr(2, 3)
check("8.8 Out is a best reply iff w >= 2/3", 2 - 3 * w_thr == 0)
check("8.8 commitment penalty b > 3 makes war credible", 1 > 4 - Fr(31, 10))

# ------------------------------------------------------------------ 5. Tadelis 8.6
def cournot(c1, c2):
    q1 = Fr(100 - 2 * c1 + c2, 3); q2 = Fr(100 - 2 * c2 + c1, 3)
    return q1, q2, q1 ** 2, q2 ** 2


q1N, q2N, p1N, p2N = cournot(10, 10)
q1I, q2I, p1I, p2I = cournot(5, 10)
check("8.6 no investment: (30,30), profits 900", (q1N, q2N, p1N) == (30, 30, 900))
check("8.6 investment: (100/3, 85/3), profits 10000/9, 7225/9",
      (q1I, q2I, p1I, p2I) == (Fr(100, 3), Fr(85, 3), Fr(10000, 9), Fr(7225, 9)))
Fstar = p1I - p1N
check("8.6 F* = 1900/9 = 211.1", Fstar == Fr(1900, 9))
direct = Fr(65, 2) ** 2 - 900
check("8.6 decomposition 625/4 + 1975/36", direct == Fr(625, 4) and Fstar - direct == Fr(1975, 36))
check("8.6 flood threat: best profit vs q2=90 without investment is 0",
      max((100 - 90 - Fr(q, 4) - 10) * Fr(q, 4) for q in range(0, 401)) == 0)
check("8.6 flood after investment: best profit 25/4 before F",
      max((100 - 90 - Fr(q, 4) - 5) * Fr(q, 4) for q in range(0, 401)) == Fr(25, 4))
check("8.6 firm 2's best reply to q1=0 is 45, not 90", Fr(90 - 0, 2) == 45)

# ------------------------------------------------------------------ 6. Tadelis 8.4
for a_, c_ in [(100, 10), (10, 1)]:
    a_, c_ = Fr(a_), Fr(c_)
    q1 = (a_ - c_) / 2; qf = (a_ - c_ - q1) / 3; P = a_ - q1 - 2 * qf
    assert (qf, P) == ((a_ - c_) / 6, (a_ + 5 * c_) / 6)
    assert ((P - c_) * q1, (P - c_) * qf) == ((a_ - c_) ** 2 / 12, (a_ - c_) ** 2 / 36)
    qh = (a_ - c_) / 4
    assert (a_ - c_ - 2 * qh) / 2 == qh and (a_ - 3 * qh - c_) * qh == (a_ - c_) ** 2 / 16
    # leader's profit with q1 in (0, a-c), followers (a-c-q1)/3: (a-c-q1)q1/3, max at (a-c)/2
    grid = [Fr(i, 100) * (a_ - c_) for i in range(101)]
    assert max(grid, key=lambda x: (a_ - c_ - x) * x / 3) == (a_ - c_) / 2
check("8.4: q1=(a-c)/2, followers (a-c)/6, P=(a+5c)/6, profits (a-c)^2/12, /36", True)
check("8.4 non-SPE NE: three firms at (a-c)/4, leader (a-c)^2/16", True)

# ------------------------------------------------------------------ 7. MWG 9.B.5 on random games
def spne(phi1, phi2, m1, m2):
    """All pure SPNE (m1*, s2) of the sequential game; s2 is a tuple M1 -> M2."""
    br = [[b for b in range(m2) if phi2[a][b] == max(phi2[a])] for a in range(m1)]
    out = []
    for s2 in product(*br):
        vals = [phi1[a][s2[a]] for a in range(m1)]
        out += [(a, s2) for a in range(m1) if vals[a] == max(vals)]
    return out


rng = random.Random(5)
n_multi = n_noties = 0
for _ in range(3000):
    m1, m2 = rng.choice((2, 3)), rng.choice((2, 3))
    phi1 = [[rng.randint(0, 4) for _ in range(m2)] for _ in range(m1)]
    phi2 = [[rng.randint(0, 4) for _ in range(m2)] for _ in range(m1)]
    sp = spne(phi1, phi2, m1, m2)
    cells = [(a, b) for a in range(m1) for b in range(m2)]
    tie1 = len({phi1[a][b] for a, b in cells}) < len(cells)
    tie2 = len({phi2[a][b] for a, b in cells}) < len(cells)
    if len(sp) > 1:
        n_multi += 1
        assert tie1 or tie2
    if not tie2:
        n_noties += 1
        pne = [phi1[a][b] for a, b in cells
               if phi1[a][b] == max(phi1[x][b] for x in range(m1)) and phi2[a][b] == max(phi2[a])]
        for a, s2 in sp:
            assert all(phi1[a][s2[a]] >= v for v in pne)
check("9.B.5 (c): every game with multiple SPNE has a tie", n_multi > 0)
check("9.B.5 (d): without ties for 2, SPNE payoff >= every pure NE payoff", n_noties > 0)
bos = [[2, 0], [0, 1]], [[1, 0], [-1, 2]]
sp_bos = spne(bos[0], bos[1], 2, 2)
check("9.B.5 (d) example: unique SPNE pays 2; (F,(F,F)) is Nash and pays 1",
      [bos[0][a][s[a]] for a, s in sp_bos] == [2] and bos[0][1][1] == 1)
ex1 = [[0, 1], [0, 1]], [[1, 1], [0, 0]]
check("9.B.5 (e.1): SPNE (U,(L,L)) pays 0 < 1", (0, (0, 0)) in spne(ex1[0], ex1[1], 2, 2) and ex1[0][0][0] == 0)
ex2 = [[1, 0], [0, 1]], [[0, 1], [1, 0]]
check("9.B.5 (e.2): pennies SPNE pay 0 < 1/2",
      {ex2[0][a][s[a]] for a, s in spne(ex2[0], ex2[1], 2, 2)} == {0})
check("9.B.5 (b): m2^m1 strategies for player 2", (3 ** 2, 2 ** 3) == (9, 8))

print(f"lecture-04 checks: {len(ok)} passed")
print(f"  Brexit NE: {sorted(ne)}")
print(f"  secret preparation: sigma=8/13, tau=11/36, UK {float(uUK):.3f}, hard-Brexit prob {float(hard):.3f}")
print(f"  MWG 9.B.5 random games: {n_multi} with multiple SPNE, {n_noties} without ties for player 2")
