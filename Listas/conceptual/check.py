"""Checks the numbers in the conceptual questions (lecture-0N.tex). Run: python Listas/conceptual/check.py"""
from fractions import Fraction as F
from itertools import product
near = lambda a, b, t=1e-3: abs(float(a) - float(b)) < t

# 1.1 (U,L) only survivor; no dominant strategy for 2.  1.2 payments
g = {('U','L'):(2,1),('U','R'):(2,0),('D','L'):(1,0),('D','R'):(1,1)}
assert all(g['U',c][0] > g['D',c][0] for c in 'LR') and g['U','L'][1] > g['U','R'][1] and g['D','R'][1] > g['D','L'][1]
assert [5*(x+1) for x in (0,3,-1,1)] == [5,20,0,10]
# 1.3 pharmacies: survivors by round and best replies
def cust(a, b): return sum(F(1) if abs(k-a) < abs(k-b) else F(1,2) if abs(k-a) == abs(k-b) else 0 for k in range(1,8))
S = set(range(1,8)); seq = []
while True:
    T = {a for a in S if not any(all(cust(x,b) > cust(a,b) for b in S) for x in S)}
    if T == S: break
    S = T; seq.append(sorted(S))
assert seq == [[2,3,4,5,6],[3,4,5],[4]]
assert cust(2,1) == 6 and cust(3,2) == 5 and cust(4,2) == F(9,2)
assert max(range(1,8), key=lambda a: cust(a,1)) == 2 and max(range(1,8), key=lambda a: cust(a,2)) == 3
# 1.4 k and the asymmetric knowledge: A keeps {3,4,5} against B in 2..6
for k, dom in ((F(1,2),'F'),(2,'M')):
    f, m = (-1-k,-4-k), (-2,-5); assert all((x > y) == (dom == 'F') for x, y in zip(f, m))
assert {a for a in range(2,7) if not any(all(cust(x,b) > cust(a,b) for b in range(2,7)) for x in range(2,7))} == {3,4,5}
# 2.1-2.4
q = F(1,4); assert 3*q == 1-q and F(2,3) == 2*(1-F(2,3)) and F(2,3)*F(1,3)*2 == F(4,9)
def bert(p1, p2): return (p1-10)*(100-p1)*(1 if p1 < p2 else F(1,2) if p1 == p2 else 0)
assert [p for p in range(0,101) if all(bert(x,p) <= bert(p,p) for x in range(0,101))] == [10,11]
assert bert(11,11) == F(89,2) and bert(12,12) == 88 and bert(11,12) == 89
br = lambda x: 45-x/2
assert br(22.5) == 33.75 and br(33.75) == 28.125 and br(30) == 30 and near(33.75*(100-67.5-10), 759.375)
# 3.1-3.4 sequential battle of the sexes
bos = {'OO':(2,1),'FF':(1,2),'OF':(0,0),'FO':(0,0)}
def seq_u(a, s): return bos[a + s['OF'.index(a)]]
ne = [(a,s) for a in 'OF' for s in ('OO','OF','FO','FF') if seq_u(a,s)[0] == max(seq_u(x,s)[0] for x in 'OF')
      and seq_u(a,s)[1] == max(seq_u(a,t)[1] for t in ('OO','OF','FO','FF'))]
assert ('F','FF') in ne and ('O','OF') in ne
w, gg, v = 10, 2, 20
for h, p in ((1,F(1,10)),(5,F(1,2)),(F(1,2),F(1,20))):
    qq = F(gg,w); assert w-gg == (1-qq)*w
    assert (1-p)*(v-w-h)+p*(-h) == (1-p)*(v-w)+p*(-w)
# 4.x Brexit
P = {'F':-24.7,'N':-27.9,'U':-31.1}; D = {'F':-22.2,'N':-25.4,'U':-28.6}; E = {'F':-14,'N':-10.8,'U':-7.6}
for d, c in (('F',19),('N',23),('U',27)):
    assert near(.8*-(c+5)+.2*-27.5, P[d]) and near(.8*-c+.2*-35, D[d])
pi, f = 8/13, 11/36
assert near(-14, -18*pi-7.6*(1-pi)) and -10.8*(1-pi)-18*pi < -14 and near(-24.7*f-27.5*(1-f), -22.2*f-28.6*(1-f))
assert near(-27.5+2.8*f, -26.644) and near(4/13, 3.2/10.4) and near(-7.6-10.4*.35, -11.24)
assert [round(.8*-c+.2*-27.5,1) for c in (19,23,27)] == [-20.7,-23.9,-27.1]
# 5.x
assert 4*F(1,10)/F(9,10) < 1 and 1/(1-F(3,4)) == 4 and 5+F(3,10)+F(7,10)*3 == F(74,10)
for d, e in product((F(1,5),F(3,10),F(1,2),F(9,10)),(F(1,20),F(1,5),F(1,2))):
    V = ((1-d)*4+d*e)/(1-d*(1-e)); assert (V >= (1-d)*5+d) == (d*(1-e) >= F(1,4)) and V-1 == 3*(1-d)/(1-d*(1-e))
# 6.x
assert near(.6*3+.4*1, 2.2) and all((2*h+(1-h) > -h+F(3,2)*(1-h)) == (h > F(1,7)) for h in (F(1,10),F(1,7),F(1,5)))
# 7.x
assert 4+6*F(2,3) == 8 and 4+6*F(3,4) == F(17,2) and 10-F(8,10)*5 == 6 and 10-F(8,10)*F(15,2) == 4 and 10-F(1,10)*20 == 8
# 8.x
assert F(1,2)*(-5)+F(1,2)*F(1,2)*5 == F(-5,4) and F(1,2)*F(1,2)+F(1,4)*F(2,3) == F(5,12)
# 9.x: optimal menu for Pr(H)=1/4, choices and profits
qL, pH = F(2,3), F(10,3)
prof = lambda ql: F(1,4)*(4-ql-2)+F(3,4)*(ql-ql*ql/2)           # q_H = 2, p_L = q_L, p_H = 4 - q_L
assert all(prof(qL) >= prof(F(k,60)) for k in range(0,121)) and prof(qL) == F(2,3) and 4-qL == pH
assert 4-pH == 2*qL-qL == F(2,3) and near(1.8*2-10/3, .267) and near(1.8*2/3-2/3, .533) and 1.8*2-3 > .533
assert 4-3*F(2,3) == 2 and F(1)-F(1,2) == F(1,2)
print("conceptual questions: all checks passed")
