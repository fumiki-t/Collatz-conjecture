"""Finite rational checks. No test here verifies an asymptotic estimate."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache


def _step(x):
    return (3*x+1)//2 if x % 2 else x//2


def test_m321_truncated_renewal_integral():
    # An arbitrary function, so no use of Collatz termination.
    def f(x):
        return (x*x+17*x+71) % 41 - 20

    def total(n):
        return sum(f(x) for x in range(1, n+1))

    def integrand(n):
        return total(int(n))-total(int(n/2))-Q(total(int(3*n/2)), 3)

    for m in (3, 4, 5, 20, 37, 70):
        # Integrate the piecewise constant numerator times dX/X^2.
        points = sorted({Q(j)*scale for j in range(1, 2*m+1)
                         for scale in (1, 2, Q(2, 3)) if j*scale <= m})
        integral = sum(integrand(a)*(1/a-1/b)
                       for a, b in zip(points, points[1:]))
        odd_end = (3*m+1)//2
        defect = sum(Q(f(x)-f(_step(x)), x) for x in range(1, m+1))
        odd = sum(Q(3*f(y), 2*y-1) for y in range(2, odd_end+1, 3))
        subtract = sum(Q(f(y), 2*y) for y in range(1, 3*m//2+1))
        assert integral == defect+odd-subtract-integrand(Q(m))/m


@lru_cache(None)
def _arrival(x, y, odd_only):
    if x <= y:
        return None
    t = q = 0
    while x > y or (odd_only and not x % 2):
        assert t < 1000
        q += x % 2
        x = _step(x)
        t += 1
    return x, t, q


def test_m322_m323_defect_and_two_clock_shifts():
    for y in (1, 2, 5, 11, 32):
        for odd_only in (False, True):
            for p in (2, 7):
                def mass(x, dt=0, dq=0):
                    point = _arrival(x, y, odd_only)
                    if point is None:
                        return Counter()
                    z, t, q = point
                    return Counter({(z, (t+dt) % p, (q+dq) % p): 1})

                left, right, defect = Counter(), Counter(), Counter()
                m = 257
                for x in range(1, m+1):
                    a, b = mass(x), mass(_step(x), 1, x % 2)
                    if a != b:
                        assert 2*y-1 <= 3*x and x <= 2*y
                    left.update(a)
                    defect.update(a)
                    defect.subtract(b)
                for v in range(1, m//2+1):
                    right.update(mass(v, 1, 0))
                for v in range(2, (3*m+1)//2+1, 3):
                    right.update(mass(v, 1, 1))
                right.update(defect)
                assert +right == left and not -right
    # f_Y is cut off below Y. Even there T(x) can be larger than Y.
    assert _arrival(5, 5, False) is None
    assert _arrival(_step(5), 5, False) == (4, 1, 0)


def test_m323_integer_powers():
    exponent = Q(4810, 519)
    assert 2*exponent < 19
    assert Q(1, 40)*(2*exponent+2) + Q(1, 40)*2*exponent < 1
