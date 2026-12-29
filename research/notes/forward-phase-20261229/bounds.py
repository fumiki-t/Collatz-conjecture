"""Outward integer enclosures for M62. Run with assertions enabled."""
from fractions import Fraction as F
from math import gcd


def reverse():
    scale = 10**8
    cutoff = 39800000
    longest = 0
    for left in range(0, cutoff, 10000):
        states = {0}
        for i in range(100):
            low = left+i*41503749
            high = left+10000+i*41503751
            moves = set()
            for k in range(low//scale, high//scale+1):
                x, y = max(0, low-k*scale), min(scale, high-k*scale)
                if x <= cutoff:
                    moves.add((2, 15))
                if y > cutoff and x <= 41503751:
                    moves.add((2, 0))
                if y >= 41503749:
                    moves.add((4, 0))
            states = {(f*v+u)//3 for v in states for f, h in moves
                      for u in range(-h, h+1) if (f*v+u) % 3 == 0} - {0}
            if not states:
                longest = max(longest, i)
                break
            for k in range(low//scale, high//scale+1):
                assert high < k*scale+40000000 or low > k*scale+41000000
        else:
            raise AssertionError(left)
    return longest


def atanh(z, n=1500):
    a = sum(F(2, 2*i+1)*z**(2*i+1) for i in range(n))
    return a, a+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def brackets():
    # Same series and convergents as M56, now with a cubic inequality.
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
            assert gcd(p, d) == 1 and 2**(3*i) > 2**(i+1)*d
            i += 1
        x = 1/(x-j)
    return i


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print("maximum nonzero length upper bound", reverse())
    print("first untested binary order", brackets())
