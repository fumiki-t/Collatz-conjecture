"""M711–M714. Rational checks of the costs, plus small independent enumerations."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from math import comb


@lru_cache(None)
def log_bounds(x):
    """Rational enclosure of log base 2.  Round only outwards."""
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    x /= F(2)**k
    assert 1 <= x < 2
    den = 10**14

    def ln(y):
        z = (y-1)/(y+1)
        assert 0 <= z <= F(1,3)
        p = 2*sum(z**j/j for j in range(1, 30, 2))
        return p, p+3*z**31/31

    lo, hi = ln(x)
    a, b = ln(F(2))
    return k+F(int(lo/b*den),den), k+F(int(hi/a*den)+1,den)


A, B = log_bounds(3)
GAMMA = F('1.00002')
MU = F('5.054324')
CUTOFF = 16
DENSITY = {
    6: (F('2.148251'), F('4.257384')),
    9: (F('2.430738'), F('4.73475')),
    10: (F('2.504739'), F('4.850889')),
}
RADIUS = {1:1, 6:3, 9:F(18,5), 10:4}


def c(b):
    k = int(b*A)
    assert k == int(b*B)
    return (B-1)*comb(k,b)-comb(k,b+1)


def f(z):
    # upper bound for -log_2(1-z), with a small denominator
    scale = 10**14
    v = scale*z
    y = F(-(-v.numerator//v.denominator),scale)
    return -log_bounds(1-y)[0]


def cost(h, sides, w):
    x = F(w*h,10**6)
    if h == 1:
        z = x/(x+sides*(B-1))
        assert 0 < z < F(1,3)
        return sides*(B-1)*f(z)-x*log_bounds(z)[0]
    # A rational trial point suffices.  No claim about its optimality.
    lo, hi = 0, 300000
    while hi-lo > 1:
        mid = (lo+hi)//2
        z = F(mid,10**6)
        deriv = sides*sum(c(b)*b*z**b/(1-z**b) for b in range(1,9))
        if deriv <= x:
            lo = mid
        else:
            hi = mid
    z = F(hi,10**6)
    assert 0 < z < F(1,3)
    g = sum(c(b)*f(z**b) for b in range(1,CUTOFF+1))
    g += 3*(3*z)**(CUTOFF+1)/(1-3*z)
    return sides*g-x*log_bounds(z)[0]


def costs(R,w,sides,tests):
    D = log_bounds(R)[1]-1 if R else F(1,2)
    assert D <= F('0.5037') and D < 2*(2-B)
    out = []
    for h in tests:
        K = D
        if h > 1:
            e,ell = DENSITY[h]
            assert 0 < ell-e < e
            K = min(e*D,(ell-e)*D+(2*e-ell)*(2-A))
        out.append(GAMMA*(K+cost(h,sides,w))/A)
    return out


def slack(R,w,sides,tests):
    values = costs(R,w,sides,tests)
    u = values[0]
    gaps = []
    for h,k in zip(tests[1:],values[1:]):
        gaps.append(1-u-k)
        u = k/RADIUS[h]
    gaps.append(1/MU-u)
    return min(gaps)


FULL, SHORT, UNIT = (1,6,9,10), (1,6,10), (1,)
ROWS = [
    ('2.8356', 2, 2, FULL),
    ('2.835', 7, 7, FULL),
    ('2.834', 16, 17, FULL),
    ('2.83', 57, 63, FULL),
    (None, 75, 83, FULL),
    ('2.821', 165, 185, FULL),
    ('2.8', 460, 525, FULL),
    ('2.78', 780, 910, FULL),
    ('2.76', 1140, 1330, FULL),
    ('2.72', 1930, 2300, FULL),
    ('2.68', 2800, 3400, FULL),
    ('2.5', 8200, 10400, SHORT),
    ('2.466', 9400, 12000, SHORT),
    ('2.4', 12000, 15400, SHORT),
    ('2.2', 25100, 30700, UNIT),
    ('2', 52700, 67600, UNIT),
    ('2.821', 3, 3, SHORT),
    ('2.8', 265, 300, SHORT),
    ('2.72', 1750, 2070, SHORT),
    ('2.68', 2660, 3200, SHORT),
    ('2.466', 970, 1080, UNIT),
    ('2.4', 5500, 6300, UNIT),
]


def test_bound_table():
    for R,w2,w1,tests in ROWS:
        for sides,w in ((1,w1),(2,w2)):
            if tests == UNIT and R in ('2','2.2'):
                assert costs(R,w,sides,tests)[0] < F('0.1978')
            assert slack(R,w,sides,tests) > F(1,10**7), (R,w,sides,tests)


def test_cyclic_profile_average():
    # Count paths on each interval of starting phases, using a nearby
    # rational rotation so all arithmetic in this test is exact.
    a = F(84,53)
    for b in range(1,10):
        k = int(b*a)
        exact = sum(max(0,min(j*a-x for j,x in enumerate(xs,1)))
                    for xs in combinations(range(1,k+1),b))
        assert exact == (a-1)*comb(k,b)-comb(k,b+1)


def test_upper_and_lower_profiles():
    a = F(19,12)
    for phase in range(12):
        L = [(19*t-phase+11)//12 for t in range(6)]
        U = [(19*t-phase+17)//12 for t in range(6)]
        assert L[0] == 0
        rows = []
        for t in range(1,6):
            base = L[t-1]
            u = base-((t-1)*a-F(phase,12))
            assert 0 <= u < 1
            for b in range(1,6-t+1):
                for xs in combinations(range(1,2*b+1),b):
                    assert all(x+base<L[t+j-1] for j,x in enumerate(xs,1)) == (
                        min(j*a-x for j,x in enumerate(xs,1))>u)
            base = U[t]
            u = t*a-F(phase,12)+F(17,12)-base
            assert 0 <= u < 1
            for b in range(1,t+1):
                for xs in combinations(range(1,2*b+1),b):
                    assert all(base-x>U[t-j] for j,x in enumerate(xs,1)) == (
                        min(j*a-x for j,x in enumerate(xs,1))>u)
        for y in range(L[-1],U[-1]+1):
            rows.extend((0,)+x+(y,) for x in combinations(range(1,y),4))
        memo = {}
        for pack in combinations_with_replacement(rows,2):
            items = []
            correct = [0]*6
            for row in pack:
                for t,v in enumerate(row):
                    if v<L[t] or v>U[t]:
                        correct[t] += (1<<(10-v))-(1<<(10-L[t]))
                for sign in (1,-1):
                    run = []
                    for t in (range(6) if sign==1 else range(5,-1,-1)):
                        flag = row[t]<L[t] if sign==1 else row[t]>U[t]
                        if flag:
                            if not run:
                                start=t
                                base = L[t-1] if sign==1 else U[t+1]
                            run.append(sign*(row[t]-base))
                        elif run:
                            assert 0 < run[0] and sorted(set(run)) == run
                            items.append((sign,start,tuple(run)))
                            run=[]
                    assert not run
            assert memo.setdefault(tuple(sorted(items)),correct) == correct


def test_potential():
    for z in (F(1,13),F(1,5),F(2,7)):
        a = 1/(1-z)
        for i in range(32):
            assert sum((z if j else 1)*a**j for j in range(i+1)) == a**i


def test_window_trimming():
    for n in range(3,10):
        for mask in product((0,1),repeat=n+1):
            good = [i for i,v in enumerate(mask) if not v]
            k = len(good)//2
            if not k:
                continue
            for i,j in product(good[:k], good[-k:]):
                delta = n-(j-i)
                assert i < j and not mask[i] and not mask[j]
                assert sum(mask[i:j+1]) <= sum(mask)-delta+2*(k-1)


if __name__ == '__main__':
    for row in ROWS:
        R,w2,w1,t = row
        print(R,w2,w1,t,*('%g'%float(slack(R,w,s,t)) for s,w in ((2,w2),(1,w1))))
    test_bound_table()
    test_cyclic_profile_average()
    test_upper_and_lower_profiles()
    test_potential()
    test_window_trimming()
