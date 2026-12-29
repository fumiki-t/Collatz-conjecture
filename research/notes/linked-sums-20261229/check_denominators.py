"""M71 finite denominator check using convergents, adapted from M61."""
from fractions import Fraction as F
from math import gcd


def atanh(z, n=1500):
    a = sum(F(2, 2*i+1)*z**(2*i+1) for i in range(n))
    return a, a+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def brackets():
    # Same series and convergents as M56, now with a 21/10 exponent.
    la, lb = atanh(F(1, 3))
    ma, mb = atanh(F(1, 5))
    lo, hi = 1+ma/lb, 1+mb/la
    assert F(41503749, 10**8) < 2-hi-F(1, 2**36) < 2-lo < F(41503751, 10**8)
    x = (lo+hi)/2
    a, b, p, d = 0, 1, 1, 0
    i = 512
    while i < 2048:
        j = x.numerator//x.denominator
        a, b, p, d = p, d, j*p+a, j*d+b
        err = max(abs(p-d*lo), abs(p-d*hi))
        while i < 2048 and d > 2**(i+1) and err*2**(i+1) < F(1, 2):
            assert gcd(p, d) == 1 and 2**(21*i) > (2**(i+1)*d)**10
            i += 1
        x = 1/(x-j)
    return i


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print("first untested binary order", brackets())
