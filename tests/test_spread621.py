"""Integer and rational checks for M621–622. No orbit search is used in the bounds."""
from fractions import Fraction as F
from itertools import product
from math import comb


def alpha_bounds():
    def bounds(z):
        n = 24
        a = sum(F(2,(2*i+1)*z**(2*i+1)) for i in range(n))
        return a, a+F(2,(2*n+1)*z**(2*n+1))*F(z*z,z*z-1)
    a, b = bounds(5)  # ln(3/2)
    c, d = bounds(7)  # ln(4/3)
    assert a+c > 1/F('1.45')
    return 1+a/(b+d), 1+b/(a+c)


def test_small_denominators():
    lower, upper = alpha_bounds()
    assert F('1.58496249') < lower < upper < F('1.58496251')
    a, b = lower.numerator, lower.denominator
    h, k = upper.numerator, upper.denominator
    for r in range(1,32768):
        p = r*a//b + 1
        power = 26 if r < 8192 else 33
        assert (p*k-r*h) * (1 << power) > k*r


def test_constants():
    lo, hi = alpha_bounds()
    s = 65534
    c = F('1.58496')
    assert F('2.4')**10000 < 2**12631
    assert F('2.466')**5000 < 2**6511
    assert 300**100 < 2**823 and 6250**100 < 2**1261
    assert 12**100 < 2**359 and 100**100 > 2**664
    assert F('0.925')**100 > F(1,2**12)
    assert (1+1/(4*F('2.466')))**100 > 2**11
    assert 1-lo+1 < F('.41504')
    assert F('.3022')+F('.11')+F('.0001') < 2-hi
    for w, j, i, arc, cost, inv, log_inv, eps in [
            ('.2631',9,14,'.26467','.039',300,'8.23',F(3,1000)),
            ('.3022',33,52,'.30377','.0026',6250,'12.61',F(1,7000))]:
        assert (1+F(w))*1024 < 1334
        assert F(w)+F('0.000001')+F(1,1024) < j*lo-i < j*hi-i < F(arc)
        assert (F(log_inv)+F('1.45')+2)/inv < F(cost)
        assert F(cost)+F(arc) < F('.30652')
        assert 1-F(1,100)-2*eps-inv*eps > F(1,16)
    assert 100*(s/c+1) < 2**int(s/F('5.145'))
    assert s/c+1 < F(2*s,3)
    assert 10**6*s < 2**(s//3)
    assert 1/F('5.145') > F('.30652')/c
    assert s/F('5.145') > 4+11+33+F('.30652')*(s/c+1)+15
    assert (F('.41504')+F('.039'))/c < F(1,3)
    assert 4+F('3.59')+1+F('.45404')*(37/c+1) < F(40,3)+F('6.64')
    for ceiling, n, exp in ((32,19,13),(40,24,15)):
        assert (ceiling-3)/c <= n
        assert F('.12')+F('3.59')+1+F('.41504')*n < exp
    for b in (1,2,3):
        assert hi*(b+1)+F('1.3023') < 2*b+2+(b<3)
        assert comb(2*b+1,b) <= 4**b


def test_window_word():
    # Verify uniqueness of the terminal residue even with interior excursions.
    for n in range(1,7):
        words = {}
        for start in range(1,1024,2):
            z = start
            v = []
            for _ in range(n):
                a = 3*z+1
                e = (a & -a).bit_length()-1
                z = a >> e
                v.append(e)
            assert words.setdefault(tuple(v),z%(2*3**n)) == z%(2*3**n)
    for r in range(2,40):
        for step, l in product(range(r), (-1,9,33)):
            a = step*l%r
            for i in range(r):
                assert r*(i<a) == a+(i-l*step)%r-i
