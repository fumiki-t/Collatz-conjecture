"""Exact finite inequalities for the positive primitive cycle note. Python 3."""
from fractions import Fraction as F
from math import comb


def upper_farey():
    # ln(4/3), ln(3/2) from 2*atanh(1/z) with outward fixed-point rounding
    bits, terms = 4608, 1050
    scale = 1 << bits
    def enclosure(z):
        low = sum(2*scale // ((2*i+1)*z**(2*i+1)) for i in range(terms))
        assert 3*scale < z**(2*terms+1)
        return low, low + terms + 1
    a, b = enclosure(7)
    c, d = enclosure(5)
    lo, hi = F(a+2*c, b+d), F(b+2*d, a+c)
    assert F(158496, 100000) < lo < hi < F(158497, 100000)
    # Every denominator in [v, u+v) has upper approximation >= h/v.
    l, u, h, v = 1, 1, 2, 1
    count, first = 0, None
    while v < 2**2048:
        assert h*u - l*v == 1
        assert l*lo.denominator < u*lo.numerator
        diff = h*hi.denominator - v*hi.numerator
        assert diff > 0
        # At all denominators >= v and < u+v, m < v*hi.denominator/(2*diff).
        if 2**41 * diff < v * hi.denominator:
            assert v >= 10**7 and 2 * diff * v**2 > 10**6 * hi.denominator
            if first is None:
                first = v
        if (l+h)*lo.denominator < (u+v)*lo.numerator:
            l, u = l+h, u+v
        else:
            h, v = l+h, u+v
        count += 1
    return count, first


def small():
    # A node represents odd y = (3**k x + C) / 2**L.
    visits = singles = max_time = 0
    def rec(L, P, C, lo, hi):
        nonlocal visits, singles, max_time
        visits += 1
        den = 1 << L
        mod = 2*den
        x = lo + ((den-C)*pow(P, -1, mod) - lo) % mod
        if x > hi:
            return
        if x+mod > hi:
            singles += 1
            y = x
            for i in range(1, 251):
                z = 3*y+1
                y = z // (z & -z)
                if y < x or 25*y > 84*x:
                    max_time = max(max_time, i)
                    return
            raise AssertionError(x)
        p, c = 3*P, 3*C + den
        for v in (1, 2, 3):
            b = den << v
            a = 84*b - 25*p
            if a <= 0:
                continue
            lower = max(lo, (25*c+a-1)//a)
            upper = hi if b <= p else min(hi, c//(b-p))
            if lower <= upper:
                rec(L+v, p, c, lower, upper)
    rec(0, 1, 0, 3, 2**40)
    return visits, singles, max_time


def constants():
    assert 84**1000 < 25**1000 * 2**1749
    assert 3**26 < 4*2**40 < 3**27
    assert 7000*2**27 < 2**40 and 7000*2**28*4 < 3**27
    assert F(749,1000)+F(1,2000)+F(1,200)<2-3*F(41504,100000)
    assert 2**6 * 200**1000 < 201**1000
    assert F(10**7, 200)-2 >= F(10**7, 201)
    assert F(3,2)*F(21,10)*F(1,200)+F(1,2**40) < F(16,1000)
    assert 6 * 201**3 * 16 < 10**9
    # Entropy for five draws and a difference of two conditional draws
    assert 2**(5*32*5 - 11*32) <         (1 * (5**5) * (10**10) * (10**10) * (5**5) * 1)**5
    Z = sum(F(9,11)**(i*i) for i in range(-5,6))
    assert Z**100 * F(11,9)**250 < 2**271
    assert 25*2**3*10000 < 2**25
    def gap(T):
        K = F(63,64)*T-3
        s = F(63,64)*T-26
        n = (28+F(143,10)*T)/F(158496,100000)+1
        cap = F(41504,100000)*n+1
        return 10*K-F(11,5)*s-15-F(T,1000)-F(271,100)*(cap-s)
    assert gap(2048)>0 and gap(2049)>gap(2048)
    # Three sparse 3-adic packet possibilities, including the 10.
    assert [x for x in range(-10,11) if (8+x)%9==0] == [-8,1,10]
    assert [(x,y) for x in (-8,1,10) for y in range(-10,11)
            if 8*(8+x)+9*y==0] == [(-8,0),(1,-8)]
    assert comb(5,2)==10


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    constants()
    print("Farey updates and first large denominator", upper_farey())
    print("small search nodes, singleton checks, maximum steps", small())
