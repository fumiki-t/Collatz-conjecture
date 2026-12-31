"""Rational bounds for M620, and small exhaustive checks of the common-bit rule."""
from fractions import Fraction as F
from math import gcd


def test_block_bounds():
    p = F('0.41503748')
    q = F('0.41503751')
    assert gcd(276, 665) == 1
    for t in [p,q]:
        assert abs(665*t - 276) < F('0.000076')
        assert F('0.5879') < 23 - 54*t < F('0.588')
    assert F(1,665) + 2*F('0.000076') < F(1,512) - F(1,2**32)
    assert F('3.36')**1000 < 2**1749
    assert F('3.001')**2000 < 2**3171
    assert F('.5855') + F(2,10**6) + F(1,512) < F('.5879')
    assert F('.749') + F(1,10**6) + F(1,512) < 2-3*q
    assert F('.194')*F('5.145') < 1
    assert F(99,100*665) - F('.0002') > F('.001')
    assert F(11+2,2000) == F('.0065')
    S = 65534
    g, h = F('1.41504'), F('1.81128')
    A = 3+F('1.413')*(h-g)
    C = F('.588')*h+F('.0195')
    alpha = F('1.58496')
    assert A*F('.194') - C/alpha - F('.001') > 0
    assert A*(F('.194')*S-10)-41*(h-g)-C*(S/alpha+5)-54*h-F('.001')*S > 190
    assert F('.194')*S-10 > F('.001')*S+F('.0195')*(S/alpha+5)
    assert 2**int(F('.194')*S) > 100*(S/alpha+5+665)
    assert 2*(16+1)+4+4*S*6*F(1,2**28) < F('.001')*S


def test_overlap_and_shift():
    for r in range(7, 84, 3):
        B = r // 7
        for x in range(r):
            for c in range(-r, r+1, 3):
                d = r+r//2
                # All quantities here are in units of 1/r.
                bits = {v for v in (0,1) for z in range(B+1)
                        if c <= x+z-B+r*(1-v) <= c+d}
                if len(bits)==2:
                    assert c <= x <= c+d-r+B
        t = 3*r//7
        length = (-54*t)%r
        for start in range(r):
            x = start
            hits = 0
            for j in range(3*r+1):
                assert r*int(x<length) == length + (x+54*t)%r - x
                hits += int(x<length)
                x = (x+t)%r
            assert abs(hits*r - (3*r+1)*length) <= 54*r
