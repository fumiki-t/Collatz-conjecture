"""Arithmetic checks on the untilted ternary law. No asymptotic inference."""

from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def next_distribution(prob):
    # Compute B from the low end by the random recurrence (1+3B')/2^e.
    size = 3*len(prob)
    order = 2*len(prob)
    out = [F(0)]*size
    for e in range(1, order+1):
        power = pow(2, -e, size)
        mass = F(1, 2**e)/(1-F(1, 2**order))
        for b, p in enumerate(prob):
            out[((1+3*b)*power) % size] += p*mass
    return out


def test_odd_representatives_and_discount():
    prev = [F(1)]
    for n in range(1, 6):
        q = 3**n
        prob = next_distribution(prev)
        assert sum(prob) == 1
        assert all(prob[b] == 0 for b in range(0, q, 3))
        layers = Counter()
        for y in range(1, 2*q, 2):
            left = q*prob[y % q]/y
            right = F(0)
            # Each congruence for the parent repeats after the order of 2.
            for e in range(1, 2*len(prev)+1):
                num = (y << e)-1
                if num % 3:
                    continue
                v = num//3
                assert v % 2 and (3*v+1) >> e == y
                hn = len(prev)*prev[v % len(prev)]/v
                right += hn*F(3*v, 3*v+1)/(1-F(1, 2**(2*len(prev))))
            assert right == left
            layers[min(F(1), left)] += 1
        # Integral of 2t times the survivor count for a finite table.
        acc = F(0)
        knots = sorted({F(0), F(1), *layers})
        for a, b in zip(knots, knots[1:]):
            acc += (b*b-a*a)*sum(k for z, k in layers.items() if z > a)
        assert acc == sum(t*t*k for t, k in layers.items())
        prev = prob


def test_harmonic_injection():
    for n in range(1, 8):
        starts = set()
        q = 3**n
        for s in range(n, n+9):
            for prefix in combinations(range(1, s), n-1):
                times = prefix+(s,)
                c = sum(3**j*2**(s-i) for j, i in enumerate(times))
                y = c*pow(2, -s, q) % q
                if y % 2 == 0:
                    y += q
                v, rem = divmod((y << s)-c, q)
                assert rem == 0 and 0 < v < 2**(s+1) and v % 2
                assert v not in starts and q*v < 2**s*y
                starts.add(v)
                x = v
                for i, j in zip(reversed((0,)+prefix), reversed(times)):
                    x = 3*x+1
                    assert x & -x == 2**(j-i)
                    x >>= j-i
                assert x == y
