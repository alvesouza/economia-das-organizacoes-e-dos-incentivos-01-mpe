"""Asserts every number stated in script.md or drawn in the scenes. Run: python check_numbers.py"""
from fractions import Fraction as F


def nash(U, R, C):
    """Pure Nash equilibria of a finite game U[r, c] = (u1, u2), by checking every unilateral deviation."""
    return [(r, c) for r in R for c in C
            if all(U[r, c][0] >= U[s, c][0] for s in R) and all(U[r, c][1] >= U[r, s][1] for s in C)]


# Battle of the sexes: simultaneous, with the phone, voluntary ------------------------------------
BOS = {("O", "o"): (2, 1), ("O", "f"): (0, 0), ("F", "o"): (0, 0), ("F", "f"): (1, 2)}
assert nash(BOS, "OF", "of") == [("O", "o"), ("F", "f")]
p, q = F(2, 3), F(1, 3)                                    # Alex plays O with p, Chris plays o with q
assert 2 * q == 1 - q == p == 2 * (1 - p) == F(2, 3)       # both indifferent, both expect 2/3

LETTERS = ["oo", "of", "fo", "ff"]                         # answer to a call from the opera, the stadium
SEQ = {(a, s): BOS[a, s["OF".index(a)]] for a in "OF" for s in LETTERS}
assert len(LETTERS) == 2 * 2 and 2 * 3 * 4 == 24
assert nash(SEQ, "OF", LETTERS) == [("O", "oo"), ("O", "of"), ("F", "ff")]
rational = [s for s in LETTERS if all(BOS[a, s[i]][1] == max(BOS[a, x][1] for x in "of") for i, a in enumerate("OF"))]
assert rational == ["of"]                                  # the only letter that is best in both places
assert max("OF", key=lambda a: SEQ[a, "of"][0]) == "O" and SEQ["O", "of"] == (2, 1)
half = F(1, 2)
assert all(half * half == F(1, 4) for _ in LETTERS)        # a fair coin at each node = 1/4 on each letter

PLANS = ["YO", "YF", "NO", "NF"]
OUT = (F(3, 2), F(3, 2))
VOL = {(r, c): OUT if r[0] == "N" else BOS[r[1], c] for r in PLANS for c in "of"}
assert nash(VOL, PLANS, "of") == [("YO", "o"), ("NO", "f"), ("NF", "f")]
spe = [("Y" if BOS[s][0] > OUT[0] else "N") + s[0] + s[1] for s in nash(BOS, "OF", "of")]
assert spe == ["YOo", "NFf"] and F(2, 3) < OUT[0]          # and staying out against the mixed stage

# Firms with a capacity of 60: demand 100 - p, unit cost 5 -----------------------------------------


def profit(mine, other):
    if mine < other:
        return (mine - 5) * min(100 - mine, 60)
    if mine == other:
        return (mine - 5) * min((100 - mine) / F(2), 60)
    return 0 if other >= 40 else (mine - 5) * max(40 - mine, 0)


assert profit(F(6), F(5)) == 34 and 100 - 6 - 60 == 34 and profit(F(5), F(5)) == 0
assert profit(F(10), F(10)) == 225 and profit(F(19, 2), F(10)) == 270
assert profit(F(20), F(15)) == 300
eps = F(1, 1000)
grid = [F(k, 2) for k in range(10, 201)]                   # the whole square, 5 to 100
for a in grid:
    for b in grid:                                         # the deviation the narration names, case by case
        lo, hi = min(a, b), max(a, b)
        if a == b == 5:
            mover, new, now = "either", F(6), 0
        elif a == b:
            mover, new, now = "either", a - eps, profit(a, b)
        elif lo >= 40:
            mover, new, now = "dearer", lo - eps, profit(hi, lo)
        else:
            mover, new, now = "cheaper", min(lo + eps, (lo + hi) / 2), profit(lo, hi)
        rival = hi if mover == "cheaper" else lo
        assert profit(new, rival) > now, (a, b, mover)
best = max(((x - 5) * (40 - x), x) for x in (F(k, 100) for k in range(500, 4001)))
assert best == (F(1225, 4), F(45, 2)) and 40 - best[1] == F(35, 2)      # 306.25 at a price of 22.5
assert round(float(5 + best[0] / 60), 1) == 10.1                        # below this, leave the race


def cdf(price):
    return 3 - 2 / price


assert cdf(F(2, 3)) == 0 and cdf(F(1)) == 1
assert {(1 - cdf(x)) * F(3, 5) * x + cdf(x) * F(2, 5) * x for x in (F(2, 3), F(3, 4), F(9, 10), F(1))} == {F(2, 5)}

# Quantities: P = 100 - Q, unit cost 10 ------------------------------------------------------------


def pay(mine, other):
    return (90 - mine - other) * mine


def reply(other):
    return (90 - other) / F(2)


step = [F(k, 4) for k in range(361)]
assert reply(F(30)) == 30 and pay(30, 30) == 900
lead = max(step, key=lambda x: pay(x, reply(x)))
follow = reply(lead)
assert (lead, follow, 100 - lead - follow) == (45, F(45, 2), F(65, 2))
assert all(pay(x, reply(x)) == (45 - x / 2) * x for x in step)          # the line in the derivation
assert pay(lead, follow) == F(2025, 2) and pay(follow, lead) == F(2025, 4)      # 1,012.5 and 506.25
assert reply(follow) == F(135, 4) and round(float(pay(reply(follow), follow))) == 1139
assert reply(F(45)) == F(45, 2) != 30                                   # "thirty whatever you do" is a bluff


def market(a, b):
    total = a + b
    surplus = total * total / F(2)
    return total, 100 - total, surplus, surplus + pay(a, b) + pay(b, a)


assert market(F(30), F(30)) == (60, 40, 1800, 3600)
assert [float(x) for x in market(lead, follow)] == [67.5, 32.5, 2278.125, 3796.875]
assert market(F(45), F(45)) == (90, 10, 4050, 4050)
assert pay(lead, follow) - 900 == F(225, 2) and float(900 - pay(follow, lead)) == 393.75

# October 1962 (Tadelis, pp. 163-166) --------------------------------------------------------------
WAR = {(a, b): (-5, -5) if a + b == "Rr" else (-100, -100) for a in "RD" for b in "rd"}
US, SU = ["IR", "ID", "ER", "ED"], ["Br", "Bd", "Nr", "Nd"]
CUBA = {(r, c): (0, 0) if r[0] == "I" else (10, -10) if c[0] == "B" else WAR[r[1], c[1]] for r in US for c in SU}
six = nash(CUBA, US, SU)
assert set(six) == {("IR", "Nr"), ("IR", "Nd"), ("ID", "Nr"), ("ID", "Nd"), ("ED", "Br"), ("ED", "Bd")}
assert nash(WAR, "RD", "rd") == [("R", "r"), ("D", "d")] and len(CUBA) == 16
found = []
for a, b in nash(WAR, "RD", "rd"):
    soviet = "N" if WAR[a, b][1] > -10 else "B"
    value = WAR[a, b] if soviet == "N" else (10, -10)
    found.append((("E" if value[0] > 0 else "I") + a, soviet + b))
assert found == [("IR", "Nr"), ("ED", "Bd")] and set(found) <= set(six) and len(set(six) - set(found)) == 4

# The same two firms every month (Lecture 5) -------------------------------------------------------
cartel = pay(F(45, 2), F(45, 2))
gain = pay(reply(F(45, 2)), F(45, 2)) - cartel
light, heavy = cartel - pay(30, 30), cartel - pay(F(75, 2), F(75, 2))
assert cartel == F(2025, 2) and round(float(gain)) == 127 and light == F(225, 2) and heavy == 450
assert light < gain < heavy and heavy == 4 * light                      # one light month is never enough
assert gain / (gain + light) == F(9, 17) and gain / heavy == F(9, 32)   # thresholds: for ever, one heavy month

print("all numbers in script.md check out")
