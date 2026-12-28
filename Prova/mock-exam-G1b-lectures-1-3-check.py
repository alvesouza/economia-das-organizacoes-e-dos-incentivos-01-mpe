"""Checks every answer of mock-exam-G1b-lectures-1-3.tex. Run: python <this file>; aborts on a mismatch."""
from fractions import Fraction as Fr
from itertools import product


def iesds(S1, S2, u):
    """Rounds of simultaneous strict elimination by pure strategies; u(a, b) -> (u1, u2)."""
    rounds = [(list(S1), list(S2))]
    while True:
        A, B = rounds[-1]
        A2 = [a for a in A if not any(all(u(x, b)[0] > u(a, b)[0] for b in B) for x in A)]
        B2 = [b for b in B if not any(all(u(a, y)[1] > u(a, b)[1] for a in A) for y in B)]
        if (A2, B2) == (A, B):
            return rounds
        rounds.append((A2, B2))


def nash(S1, S2, u):
    return [(a, b) for a, b in product(S1, S2)
            if all(u(x, b)[0] <= u(a, b)[0] for x in S1) and all(u(a, y)[1] <= u(a, b)[1] for y in S2)]


def dominates(p, q):
    return all(x >= y for x, y in zip(p, q)) and p != q


def pareto(S1, S2, u):
    P = list(product(S1, S2))
    return [s for s in P if not any(dominates(u(*t), u(*s)) for t in P)]


# Q1a location, uneven blocks
cust = {1: 10, 2: 20, 3: 10, 4: 20, 5: 40}
def loc(a, b):
    x = sum(Fr(n) if abs(k - a) < abs(k - b) else Fr(n, 2) if abs(k - a) == abs(k - b) else Fr(0) for k, n in cust.items())
    return x, 100 - x
R = iesds(cust, cust, loc)
print("Q1a rounds", [r[0] for r in R])
print("   table", [[str(loc(a, b)[0]) for b in cust] for a in cust])
assert R[-1] == ([4], [4])

# Q1b
pd = {('N', 'N'): (5, 5), ('N', 'D'): (1, 8), ('D', 'N'): (8, 1), ('D', 'D'): (2, 2)}
f = lambda a, b: pd[a, b]
assert set(pareto('ND', 'ND', f)) == {('N', 'N'), ('N', 'D'), ('D', 'N')} and iesds('ND', 'ND', f)[1] == (['D'], ['D'])

# Q2 contest
X = (10, 20, 30)
def ad(a, b, t=0):
    return 120 * Fr(a, a + b) - (1 + t) * a, 120 * Fr(b, a + b) - (1 + t) * b
assert [[ad(a, b)[0] for b in X] for a in X] == [[50, 30, 20], [60, 40, 28], [60, 42, 30]]
assert [r[0] for r in iesds(X, X, ad)] == [[10, 20, 30], [20, 30], [30]]
assert {s for s in product(X, X) if dominates(ad(*s), ad(30, 30))} == {(10, 10), (20, 20), (10, 20), (20, 10)}
assert set(pareto(X, X, ad)) == {(10, 10), (10, 20), (20, 10)}
dom10 = lambda t: all(ad(10, b, t)[0] > ad(x, b, t)[0] for b in X for x in (20, 30))
assert not dom10(1) and dom10(Fr(1001, 1000)) and dom10(5)
assert ad(10, 10, Fr(3, 2)) == (35, 35) and ad(10, 10, 2)[0] == 30

# Q3a merger: P = 140 - Q, c = 20
cour = lambda n: (Fr(120, n + 1), Fr(120, n + 1) ** 2)
assert cour(3) == (30, 900) and cour(2) == (40, 1600)
# Q3b entry: 6 alone, -2 both
p = Fr(6, 8); assert p * -2 + (1 - p) * 6 == 0 and 2 * p * (1 - p) == Fr(3, 8)
assert 2 * Fr(1, 3) * Fr(2, 3) == Fr(4, 9)

# Q4 inspection (plant, agency)
def insp(F, c=4, k=2, D=10):
    return {('C', 'I'): (-c, -k), ('C', 'N'): (-c, 0), ('V', 'I'): (-F, -k), ('V', 'N'): (0, -D)}
assert nash('CV', 'IN', lambda a, b: insp(16)[a, b]) == []
for F, y in ((16, Fr(1, 4)), (32, Fr(1, 8))):
    g, v = insp(F), Fr(1, 5)
    assert y * g['V', 'I'][0] + (1 - y) * g['V', 'N'][0] == -4
    assert v * g['V', 'I'][1] + (1 - v) * g['C', 'I'][1] == v * g['V', 'N'][1] + (1 - v) * g['C', 'N'][1] == -2
assert Fr(1, 5) * Fr(3, 4) == Fr(3, 20) and Fr(1, 5) * Fr(7, 8) == Fr(7, 40)
assert nash('CV', 'IN', lambda a, b: insp(3)[a, b]) == [('V', 'I')]

# Q5a, Q5b
assert 2 * 2 ** 6 == 128 and 3 ** 2 == 9
def rent(a, s):
    r = s[0] if a == 'H' else s[1]
    return (0, 0) if r == 'R' else {'H': (6, 1), 'L': (3, 4)}[a]
assert nash('HL', ['AA', 'AR', 'RA', 'RR'], rent) == [('H', 'AA'), ('H', 'AR'), ('L', 'RA')]

# Q6 union-firm
def strike(s):
    S1 = [''.join(x) for x in product('HL', 'SG', 'SG')]      # demand, after H refused, after L refused
    S2 = [''.join(x) for x in product('AR', 'AR')]            # reply to H, reply to L
    def u(a, b):
        i = 'HL'.index(a[0])
        if b[i] == 'A': return ((8, 2), (5, 5))[i]
        return (s, 0) if a[1 + i] == 'S' else (3, 7)
    return S1, S2, u
def spe(s):
    S1, S2, u = strike(s)
    ok = []
    for a, b in nash(S1, S2, u):
        good = all((s >= 3) if a[1 + i] == 'S' else (s <= 3) for i in (0, 1))
        for i in (0, 1):
            ref = 0 if a[1 + i] == 'S' else 7
            acc = (2, 5)[i]
            good &= (acc >= ref) if b[i] == 'A' else (ref >= acc)
        if good: ok.append((a, b))
    return ok
assert set(spe(1)) == {('HGG', 'RR'), ('LGG', 'RR')} and spe(4) == [('HSS', 'AA')]
S1, S2, u = strike(1)
assert (len(S1), len(S2)) == (8, 4) and ('HSS', 'AA') in nash(S1, S2, u)
S1, S2, u = strike(3)
assert {u(*x) for x in spe(3)} == {(8, 2), (5, 5), (3, 7)}

# Q7a, Q7b
g = {('U', 'L'): (6, 0), ('U', 'R'): (2, 3), ('D', 'L'): (4, 4), ('D', 'R'): (1, 1)}
assert nash('UD', 'LR', lambda a, b: g[a, b]) == [('U', 'R')]
assert max((g[a, max('LR', key=lambda b: g[a, b][1])], a) for a in 'UD') == ((4, 4), 'D')
assert (20 - 10) * (100 - 20) == 800 and (55 - 10) * 45 == 2025 and 2025 - 40 ** 2 == 425
assert max(range(10, 21), key=lambda q: (q - 10) * (100 - q)) == 20

# Q8 adoption, then Cournot: P = 100 - Q, c = 40 or 25
def q8(ci, cj): return Fr(100 - 2 * ci + cj, 3)
c = {'A': 25, 'N': 40}
def adopt(F): return lambda a, b: tuple(q8(c[x], c[y]) ** 2 - F * (x == 'A') for x, y in ((a, b), (b, a)))
pi = adopt(0)
assert (pi('N', 'N')[0], pi('A', 'A')[0], pi('A', 'N')[0], pi('N', 'A')[0]) == (400, 625, 900, 225)
assert [q8(c[a], c[b]) for a, b in ('NN', 'AA', 'AN', 'NA')] == [20, 25, 30, 15]
assert iesds('AN', 'AN', adopt(300))[-1] == (['A'], ['A']) and dominates(adopt(300)('N', 'N'), adopt(300)('A', 'A'))
assert adopt(300)('A', 'N') == (600, 225) and set(pareto('AN', 'AN', adopt(300))) == {('N', 'N'), ('A', 'N'), ('N', 'A')}
ts = lambda a, b, F: Fr(q8(c[a], c[b]) + q8(c[b], c[a])) ** 2 / 2 + sum(adopt(F)(a, b))
assert ts('N', 'N', 300) == 1600 and ts('A', 'A', 300) == 1900
assert nash('AN', 'AN', adopt(450)) == [('A', 'N'), ('N', 'A')] and nash('AN', 'AN', adopt(501)) == [('N', 'N')]
assert set(nash('AN', 'AN', adopt(400))) == {('A', 'A'), ('A', 'N'), ('N', 'A')}
assert set(nash('AN', 'AN', adopt(500))) == {('N', 'N'), ('A', 'N'), ('N', 'A')}
h, G = Fr(1, 2), adopt(450)
assert h * G('A', 'A')[0] + h * G('A', 'N')[0] == h * G('N', 'A')[0] + h * G('N', 'N')[0] == Fr(625, 2)
print("all checks passed")
