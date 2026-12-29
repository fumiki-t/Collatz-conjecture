"""Exact local tests for M265--M266. No limiting assertion is inferred."""
from collections import defaultdict
from fractions import Fraction as F


def _ceil_power(z):
    # Exact ceiling of 10^7 z^(19/10).
    def ok(k):
        return k**10 * z.denominator**19 >= 10**70 * z.numerator**19
    a, b = 0, 10**8
    assert ok(b)
    while b > a+1:
        k = (a+b)//2
        if ok(k):
            b = k
        else:
            a = k
    return b


def test_m265_contraction():
    small = sum(_ceil_power(min(F(1),F(30,2**(e+1)+13))) for e in range(2,13))
    zero = sum(_ceil_power(F(3,2**e)) for e in range(1,13))
    fifth = sum(_ceil_power(F(30,5*2**e+13)) for e in range(1,13))
    assert (small,zero,fifth) == (27039453,29514048,29968597)
    for part in (small,zero,fifth):
        assert F(part,3*10**7) + F(12,2**18) < F(1999,2000)
    # 15^(3/2)/(3(2^(3/2)-1)) < 12 since 15^(3/2)<60 and 2^(3/2)>8/3.
    assert 15**3 < 60**2 and 2**3*9 > 8**2


def _next(y):
    z, t = 3*y+1, 0
    while z % 2 == 0:
        z //= 2
        t += 1
    return z, t


def _fail(real, root, n, emax=4):
    # y/c - b/c stays at least one until it first fails.
    if real < 1:
        return True
    if n == 0:
        return False
    for e in range(1,emax+1):
        new,r = divmod((root<<e)-1,3)
        if r == 0 and _fail(((2**e)*real-1)/3,new,n-1,emax):
            return True
    return False


def _cohorts(n,r):
    by_y = defaultdict(list)
    for u in range(1,r+1,2):
        y, t = u,0
        w = F(1,u*u)
        for _ in range(n):
            w /= (1+F(1,3*y))**2
            y, gap = _next(y)
            t += gap
        assert w == F(3**n,2**t*y)**2
        by_y[y].append((u,t,w))
    return by_y


def _scores(n,r,l):
    groups = _cohorts(n,r)
    mass = F(0)
    violations = {}
    for y,people in groups.items():
        mass += sum(w for u,t,w in people)
        hits = set()
        for u,t,w in people:
            for z in range(3**l):
                a,b = u,y+3**n*z
                for _ in range(t):
                    if a % 2:
                        a = (3*a+1)//2
                    else:
                        a //= 2
                assert a == y
                # Independently use the actual forward path from the adjusted integer.
                a = u+2**t*z
                q = 0
                for _ in range(t):
                    q += a%2
                    a = (3*a+1)//2 if a%2 else a//2
                assert a == b and q == n
                if _fail(F(u),u+2**t*z,l):
                    hits.add(z)
        violations[y] = len(hits)
    return mass,violations


def test_m266_grouping_and_monotonicity():
    r, l = 127,3
    old_mass, old_v = _scores(1,r,l)
    many, lost_to_one = False, False
    for n in range(2,8):
        mass, v = _scores(n,r,l)
        assert 0 < mass < old_mass
        assert sum(a for y,a in v.items() if y>1) <= sum(a for y,a in old_v.items() if y>1)
        for z,a in v.items():
            joined = [b for y,b in old_v.items() if _next(y)[0] == z]
            assert max(joined) <= a <= sum(joined)
            many |= a < sum(joined)
            lost_to_one |= z==1 and a>0
        old_mass, old_v = mass,v
    assert many and lost_to_one


def test_m266_halving_and_even_exceptions():
    # Finite witnesses are extended by e -> e+1 at the first inverse gap.
    hits = 0
    for y in (1,2,3,4,5,7):
        for z in range(3**4):
            if _fail(F(2*y),2*z,4,4):
                assert _fail(F(y),z,4,5)
                hits += 1
    assert hits
