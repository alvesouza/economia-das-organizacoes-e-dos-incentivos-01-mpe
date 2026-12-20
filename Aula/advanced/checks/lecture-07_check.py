"""Numeric checks for Aula/advanced/lecture-07-advanced.tex (lemons, PBE, signaling).

Run: python -I Aula/advanced/checks/lecture-07_check.py   (asserts every number the deck prints)
"""
from fractions import Fraction as Fr
from itertools import product

# ---------------------------------------------------------------- lemons (slides, frames 23-25)
vs = {"H": 8, "L": 2}          # seller's minimum
vb = {"H": 10, "L": 4}         # buyer's maximum
a = Fr(1, 2)
pooled = a * vb["H"] + (1 - a) * vb["L"]
assert pooled == 7 and pooled < vs["H"]
# only lemons trade: price interval [vs_L, vb_L]
assert (vs["L"], vb["L"]) == (2, 4)
first_best = a * (vb["H"] - vs["H"]) + (1 - a) * (vb["L"] - vs["L"])
eq_surplus = (1 - a) * (vb["L"] - vs["L"])
assert first_best == 2 and eq_surplus == 1 and first_best - eq_surplus == 1
# share of good cars that makes pooling survive: a*10 + (1-a)*4 >= 8  <=>  a >= 2/3
a_star = Fr(vs["H"] - vb["L"], vb["H"] - vb["L"])
assert a_star == Fr(2, 3)
a2 = Fr(3, 4)
assert a2 * 10 + (1 - a2) * 4 == Fr(17, 2)          # 8.5 >= 8: both trade at p in [8, 8.5]

# ---------------------------------------------------------------- continuum lemons (constructed)
# quality theta ~ U[0,1]; seller values theta, buyer theta + b. Supply {theta <= p}; E[buyer | supply] = p/2 + b.
b = Fr(1, 4)
p_star = 2 * b
assert p_star == Fr(1, 2) and p_star / 2 + b == p_star
traded = p_star                                    # mass of types that trade
surplus_eq = b * traded
assert surplus_eq == Fr(1, 8) and b * 1 == Fr(1, 4) and b - surplus_eq == Fr(1, 8)
# buyer value 1.5 theta: E[1.5 theta | theta <= p] = 0.75 p < p for all p>0 -> only p = 0
assert all(Fr(3, 4) * p < p for p in (Fr(1, 10), Fr(1, 2), Fr(1)))

# ---------------------------------------------------------------- Tadelis 12.5 (Not All That Glitters)
# type x sells at p iff p >= 3x -> x(p) = p/3 ; owner: E[4x | x <= p/3] - p = 2p/3 - p < 0
for p in (Fr(3, 10), Fr(3, 2), Fr(3)):
    xp = min(p / 3, 1)
    assert 4 * xp / 2 - p < 0
assert 4 * Fr(1, 2) - Fr(7, 2) < 0                 # p > 3: all sell, E[4x] = 2 < p

# ---------------------------------------------------------------- entry game (Tadelis Ch. 15; slides frames 27-36)
# type C: O -> (0,2); E -> x3: F (-1,-1), A (1,1).  type W: O -> (0,2); E -> x4: F (-2,0), A (-1,1)
pay = {("C", "O", "F"): (0, 2), ("C", "O", "A"): (0, 2), ("C", "E", "F"): (-1, -1), ("C", "E", "A"): (1, 1),
       ("W", "O", "F"): (0, 2), ("W", "O", "A"): (0, 2), ("W", "E", "F"): (-2, 0), ("W", "E", "A"): (-1, 1)}


def entry_matrix(p):
    S1 = ["OO", "OE", "EO", "EE"]
    M = {}
    for s, r in product(S1, "FA"):
        u = [p * pay[("C", s[0], r)][k] + (1 - p) * pay[("W", s[1], r)][k] for k in (0, 1)]
        M[(s, r)] = tuple(u)
    return S1, M


S1, M = entry_matrix(Fr(1, 2))
assert M[("OE", "F")] == (-1, 1) and M[("OE", "A")] == (Fr(-1, 2), Fr(3, 2))
assert M[("EO", "F")] == (Fr(-1, 2), Fr(1, 2)) and M[("EO", "A")] == (Fr(1, 2), Fr(3, 2))
assert M[("EE", "F")] == (Fr(-3, 2), Fr(-1, 2)) and M[("EE", "A")] == (0, 1)


def bne(p):
    S1, M = entry_matrix(p)
    return {(s, r) for s in S1 for r in "FA"
            if all(M[(s, r)][0] >= M[(t, r)][0] for t in S1) and all(M[(s, r)][1] >= M[(s, q)][1] for q in "FA")}


for p in (Fr(1, 10), Fr(1, 2), Fr(9, 10)):
    assert bne(p) == {("OO", "F"), ("EO", "A")}, (p, bne(p))
# A beats F at both nodes -> no belief supports F
assert pay[("C", "E", "A")][1] > pay[("C", "E", "F")][1] and pay[("W", "E", "A")][1] > pay[("W", "E", "F")][1]

# ---------------------------------------------------------------- weak PBE vs sequential (constructed)
# Out -> (0,2). In: Nature x or y (1/2 each); 2 chooses F/A. x: F(-1,1) A(1,0); y: F(-1,-1) A(1,1)
u2F = lambda mu: mu * 1 + (1 - mu) * (-1)
u2A = lambda mu: mu * 0 + (1 - mu) * 1
assert u2F(Fr(2, 3)) == u2A(Fr(2, 3))                # F iff mu >= 2/3
assert u2F(Fr(9, 10)) > u2A(Fr(9, 10))               # weak PBE (Out, F) with mu = 0.9
assert u2A(Fr(1, 2)) > u2F(Fr(1, 2))                 # SE belief 1/2 -> A -> In

# ---------------------------------------------------------------- Selten's horse (Tadelis 15.6)
# 1: A -> x3 (3's info set), B -> x2 (player 2). 2: D -> (1,1,1), C -> x4. 3: E/F.
term = {("x3", "E"): (3, 3, 2), ("x3", "F"): (0, 0, 0), ("x4", "E"): (4, 4, 0), ("x4", "F"): (0, 0, 1)}


def horse(s1, s2, s3):
    if s1 == "A":
        return term[("x3", s3)]
    return (1, 1, 1) if s2 == "D" else term[("x4", s3)]


ne = []
for s in product("AB", "CD", "EF"):
    u = horse(*s)
    ok = all(horse(*(s[:i] + (d,) + s[i + 1:]))[i] <= u[i] for i, D in enumerate(("AB", "CD", "EF")) for d in D)
    if ok:
        ne.append("".join(s))
assert sorted(ne) == ["ADE", "BDF"], ne
# (A,D,E): at x2, C -> x4 -> E gives 4 > 1: D not sequentially rational
assert term[("x4", "E")][1] > 1
# (B,D,F): F optimal iff 2*mu <= 1 - mu  <=>  mu <= 1/3
mu = Fr(1, 3)
assert mu * 2 == (1 - mu) * 1
# consistency: mu_k = e1 / (e1 + (1-e1) e2) can converge to any value, e.g. e1 = e2**2 -> 0
for k in (10, 100, 1000):
    e2 = Fr(1, k); e1 = e2 ** 2
    assert e1 / (e1 + (1 - e1) * e2) < Fr(1, 3)

# ---------------------------------------------------------------- Spence, discrete (slides frames 41-48)


def spence_pbe(pH, pi, w, cH, cL):
    """All pure PBE of the slides' game: worker s=(action H, action L) in {E,NE}^2, firm r=(after E, after NE) in {J,NJ}^2.

    Returns list of (s, r, belief interval for the off-path signal or None).
    """
    out = []
    u1 = lambda t, a, r: (w if r == "J" else 0) - (cH if t == "H" else cL) * (a == "E")
    for sH, sL in product(("E", "NE"), repeat=2):
        for rE, rN in product(("J", "NJ"), repeat=2):
            resp = {"E": rE, "NE": rN}
            if u1("H", sH, resp[sH]) < u1("H", other(sH), resp[other(sH)]):
                continue
            if u1("L", sL, resp[sL]) < u1("L", other(sL), resp[other(sL)]):
                continue
            ok, offpath = True, None
            for sig in ("E", "NE"):
                senders = [t for t, a in (("H", sH), ("L", sL)) if a == sig]
                if senders:
                    mu = Fr(pH) if senders == ["H", "L"] else Fr(int(senders == ["H"]))
                    best = "J" if mu * pi - w > 0 else ("NJ" if mu * pi - w < 0 else resp[sig])
                    ok &= best == resp[sig]
                else:   # off path: beliefs mu with mu*pi - w >= 0 for J, <= 0 for NJ
                    offpath = (Fr(w, pi), Fr(1)) if resp[sig] == "J" else (Fr(0), Fr(w, pi))
            if ok:
                out.append(((sH, sL), (rE, rN), offpath))
    return out


def other(a):
    return "NE" if a == "E" else "E"


# constructed set 1: pi=10, w=5, cH=2, cL=6, Pr(H)=0.6
eq1 = spence_pbe(Fr(3, 5), 10, 5, 2, 6)
assert (("E", "NE"), ("J", "NJ"), None) in eq1                # separating: 2 <= 5 <= 6
assert not any(s == ("E", "E") for s, _, _ in eq1)             # pooling on E fails (cL > w)
assert any(s == ("NE", "NE") and r[1] == "J" for s, r, _ in eq1)
assert {(s, r) for s, r, _ in eq1 if s == ("NE", "NE")} == {(("NE", "NE"), ("J", "J")), (("NE", "NE"), ("NJ", "J"))}
assert Fr(3, 5) * (10 - 5) == 3 and Fr(3, 5) * 10 - 5 == 1             # firm: separating 3, pooling-NE 1
# set 2 (hybrid): pi=10, w=5, cH=1, cL=4, Pr(H)=0.3
p, pi, w, cH, cL = Fr(3, 10), 10, 5, 1, 4
sigma = p * (pi - w) / ((1 - p) * w)
assert sigma == Fr(3, 7)
post = p / (p + (1 - p) * sigma)
assert post == Fr(1, 2) == Fr(w, pi)
q = Fr(cL, w)
assert q == Fr(4, 5) and q * w - cL == 0 and q * w - cH == 3
eq2 = spence_pbe(p, pi, w, cH, cL)
assert [(s, r) for s, r, _ in eq2] == [(("NE", "NE"), ("NJ", "NJ"))]    # only pure PBE: nobody hired
assert eq2[0][2] == (0, Fr(1, 2))                                        # off-path belief Pr(H|E) <= 1/2

# ---------------------------------------------------------------- Spence, continuous (constructed, graduate layer)
tL, tH, lam = Fr(1), Fr(2), Fr(4, 5)
e_lo, e_hi = tL * (tH - tL), tH * (tH - tL)
assert (e_lo, e_hi) == (1, 2)
riley_H, riley_L = tH - e_lo / tH, tL
assert riley_H == Fr(3, 2) and riley_L == 1
Et = lam * tH + (1 - lam) * tL
assert Et == Fr(9, 5)
# pooling at e = 0 fails IC: e' with tH - e'/tL < Et (L dominated) and tH - e'/tH > Et (H gains)
lo, hi = (tH - Et) * tL, (tH - Et) * tH
assert (lo, hi) == (Fr(1, 5), Fr(2, 5))
assert tH - Fr(3, 10) / tL < Et and tH - Fr(3, 10) / tH > Et
assert lam * e_lo / tH == Fr(2, 5)                                   # waste per worker 0.4
assert Et > riley_H and Et > riley_L                                 # pooling Pareto-dominates Riley here

# ---------------------------------------------------------------- Munoz-Garcia Ch. 9 Ex. 5 (poker)
# H: Bet-Call (2,-2), Bet-Fold (1,-1); L: Bet-Call (-2,2), Bet-Fold (1,-1); Resign (-1,1)
mu = Fr(3, 4)
assert mu * -2 + (1 - mu) * 2 == -1                                  # player 2 indifferent
sL = Fr(1, 3)
assert Fr(1, 2) / (Fr(1, 2) + Fr(1, 2) * sL) == mu
q = Fr(2, 3)
assert q * -2 + (1 - q) * 1 == -1                                     # low hand indifferent
assert q * 2 + (1 - q) * 1 == Fr(5, 3) > -1                           # high hand bets
# the book's printed indifference mu(-1) + (1-mu)2 = -1 would give mu = 1, not 3/4
assert (Fr(-1) - 2) / (-1 - 2) == 1
# pure profiles fail
assert 1 > -1                      # (Bet,Resign): 2 folds, L deviates to Bet (1 > -1)

# ---------------------------------------------------------------- Tadelis 16.8 (Beer or Quiche)
pW = Fr(1, 10)


def u1(t, food, duel):
    return (1 if (t == "S" and food == "B") or (t == "W" and food == "Q") else 0) + (0 if duel == "D" else 2)


def u2(t, duel):
    return {"S": {"D": 0, "N": 1}, "W": {"D": 2, "N": 1}}[t][duel]


assert 2 * Fr(1, 2) == 1                                              # duel iff mu(W) >= 1/2
S1 = [a + b for a, b in product("BQ", repeat=2)]                      # (surly, wimp)
S2 = [a + b for a, b in product("DN", repeat=2)]                      # (after B, after Q)


def U(s1, s2):
    r = {"B": s2[0], "Q": s2[1]}
    e1 = {"S": u1("S", s1[0], r[s1[0]]), "W": u1("W", s1[1], r[s1[1]])}
    e2 = (1 - pW) * u2("S", r[s1[0]]) + pW * u2("W", r[s1[1]])
    return e1, e2


bne_bq = []
for s1, s2 in product(S1, S2):
    e1, e2 = U(s1, s2)
    ok1 = all(U(t1, s2)[0][typ] <= e1[typ] for t1 in S1 for typ in "SW")
    ok2 = all(U(s1, t2)[1] <= e2 for t2 in S2)
    if ok1 and ok2:
        bne_bq.append((s1, s2))
# BNE: player 2's off-path reply is free, but it must deter: BB needs D after Q, QQ needs D after B
assert ("BB", "ND") in bne_bq and ("QQ", "DN") in bne_bq
assert all(s1 in ("BB", "QQ") for s1, _ in bne_bq)
assert {s for s in bne_bq} == {("BB", "ND"), ("QQ", "DN")}, bne_bq
# intuitive criterion on QQ: W gets 3 (its maximum) so B is equilibrium-dominated for W; S gains with N after B
assert U("QQ", "DN")[0] == {"S": 2, "W": 3} and u1("W", "B", "N") < 3 and u1("S", "B", "N") > 2
# on BB: S gets 3 -> Q dominated for S; W could get 3 > 2 -> belief W after Q allowed -> D
assert U("BB", "ND")[0] == {"S": 3, "W": 2} and u1("S", "Q", "N") <= 3 and u1("W", "Q", "N") > 2

print("lecture-07 checks: all assertions passed")
