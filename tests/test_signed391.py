"""M391–396: check constants, sign changes, local carries and conditioning."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod


def test_rates():
    lo, hi = F("1.58496"), F("1.58497")
    assert 2**158496 < 3**100000 < 2**158497
    th = 2-lo
    # Entries other than D and h are in units of 1/10000.
    rows = [
        (10, th, 99000, 698, 10, 470, 500, 8200, 27080, 22000),
        (8, 6*th-2, 99000, 960, 2, 450, 460, 7800, 25460, 20400),
        (6, hi-1, 51170, 1360, 0, 1000, 1020, 7200, 23350, 18120),
        (4, hi-1, 51170, 1780, 10, 820, 840, 6100, 20340, 15000),
    ]
    for h, D, *p in rows:
        nu, u, e, s, v, z, C, B = (F(x, 10000) for x in p)
        assert s+e < v < u and (nu-1)*e < u
        assert nu*u+v+(h-2)*e < 1
        assert u+2*(nu-1)*v+(h-2)*e < 1
        assert h*(u-e) > B*s+C*(D/lo-s)
        l = h//2
        t = sum(z**(i*i) for i in range(-l, l+1))
        assert t**2000 < 2**int(C*2000)*z**(500*h)
        a = [comb(l,i) for i in range(l+1)]
        q = sum(a)
        assert (F(q**q, prod(x**x for x in a)))**B.denominator <= 2**(B.numerator*q)
    assert 3*F(".271")*lo > F("3.124")*(2*hi-3) + th*F("1.812")
    assert F('3.001')*F('.272')+F('.002') < 1
    assert 3*hi-(18*lo+6*(1+lo))/27 < F('3.124')
    for u, s, nu in [('.427','0','0'),('.415','.0405','9.9'),
                     ('.402','.077','5.117'),('.386','.127','3.001')]:
        e = F('.001') if F(s) else F(0)
        assert (F(s)+e)*F(nu) < F(u)
        assert 2*(F(u)-e)+2*F(s)/3 > F('.852552')
    for M, c in [('9.9','.194'), ('5.117','.450')]:
        assert 1-(1-1/(F('.321')*F(M)))/(1-1/(F('.679')*F(M))) > F(c)


def test_signed_intervals():
    # Two oriented intervals may share endpoints or have opposite orientation.
    for (a,b),(c,d) in permutations(permutations(range(8),2),2):
        vals = [(a<=i<b)-(b<=i<a)-(c<=i<d)+(d<=i<c) for i in range(7)]
        nz = [v for v in vals if v]
        assert nz and sum(x*y < 0 for x,y in zip(nz,nz[1:])) <= 1
        if max(vals) > 0 > min(vals):
            r = [i for i,v in enumerate(vals) if v>0]
            l = [i for i,v in enumerate(vals) if v<0]
            assert abs(F(sum(r),len(r))-F(sum(l),len(l))) >= min(abs(a-b),abs(c-d))


def test_conditional_sampling():
    rows = [[(0,0), (0,1), (1,0)], [(1,0), (1,1), (0,1), (0,0)]]
    samples = list(product(*rows))
    groups = defaultdict(list)
    for a in samples:
        groups[sum(w[0] for w in a)].append(a)
    law = Counter()
    loss = 0
    for g in groups.values():
        for a,b in product(g,repeat=2):
            p = F(1,len(g)*len(samples))
            law[b] += p
            v = sum(w[1] for w in a)-sum(w[1] for w in b)
            loss += p*v*v
    assert set(law.values()) == {F(1,len(samples))}
    assert loss <= F(len(rows),2)


def test_forward_resets():
    # Rational rotations only. Enumerate every possible signed carry transition.
    for b,a in [(53,84),(306,485),(665,1054)]:
        r = 2*b-a
        for h,D in [(3,2*b-3*r-1),(6,b-r-2)]:
            layers = [set([0]) for _ in range(b)]
            for _ in range(18):
                nxt = [set() for _ in range(b)]
                for i,ys in enumerate(layers):
                    f = 2 if i<r else 4
                    for y,u in product(ys,range(-h,h+1) if i<=D else [0]):
                        if (3*y+u)%f == 0:
                            if (h==3 and 45*b < i*100 < 55*b) or (h==6 and D<i<b-r):
                                assert y == 0
                            nxt[(i-r)%b].add((3*y+u)//f)
                layers = nxt
