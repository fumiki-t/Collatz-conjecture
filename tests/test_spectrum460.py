"""Finite identities in M460--M464. Only integer and rational arithmetic."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def path(x, t):
    yield x
    for _ in range(t):
        x = step(x)
        yield x


def cut(y, b):
    for j, v in enumerate(path(y, b-1)):
        if j and v == y:
            return j
    return b


def radius(m):
    # Strict lower bound from integer powers with denominator m.
    alpha = F((3**m).bit_length()-1, m)
    s2 = 2*m*alpha**2/(2-alpha)**3
    return 1+isqrt((s2.numerator-1)//s2.denominator)


def test_460_separated_preimages():
    for start in range(1, 121):
        a = list(path(start, 125))
        for b in [1, 2, 3, 5, 20]:
            times = {}
            for i, y in enumerate(a):
                if y in times:
                    assert i-times[y] >= cut(y, b)
                times[y] = i


def test_461_inverse_sum_synthetic_periods():
    # T on an abstract orbit with a transient of length t and period p.
    for t, p, b in product(range(8), range(1, 11), range(1, 14)):
        z = [i if i < t else t+(i-t) % p for i in range(3*b)]
        for j in range(b+1):
            assert sum(F(1, b if y < t else min(b, p))
                       for y in set(z[j:j+b])) <= 2


def observe(m):
    X = 2**m
    b = radius(m)
    by_endpoint, labels = defaultdict(F), []
    for x in range(X, 3*X):
        y = list(path(x, 6*m))[-1]
        labels.append((y, F(1, x)))
        by_endpoint[y] += F(1, x)
    total = sum(by_endpoint.values())
    depth = {y: cut(y, b) for y in by_endpoint}
    collision = sum(depth[y]*mass**2 for y, mass in by_endpoint.items())
    weighted = sum(w*depth[y]*by_endpoint[y] for y, w in labels)
    assert weighted == collision
    return collision / total**2


def test_462_collision():
    for m in range(2, 10):
        assert observe(m) > 0
    # At finite m the limiting upper bound need not hold.
    assert observe(2) > 1


def test_464_exponents():
    # w=11/20. Check beta>0, H_2(w)>alpha*w and
    # (1-u)*beta-u*6*(1-H_2(w))>11/25000 by clearing logs.
    assert 3**66 > 2**100
    assert 20**20 > 3**11 * 11**11 * 9**9
    # Multiply by 25*20 and use 6*21*(20 log(20)-11 log(11)-9 log(9)).
    a = 3**(4*66) * 20**(20*126)
    d = (11**11 * 9**9)**126 * 2**(4*100 + 126*20)
    assert a**50 > d**50 * 2**11


def test_464_gaps():
    # Two fixed blocks with (length, odd count)=(6,3).
    # Reverse iteration chooses 0 (doubling) or 1 (odd preimage).
    def branches(y):
        for w in product([0, 1], repeat=6):
            if sum(w) != 3:
                continue
            v, b, i = y, 0, 0
            for j, digit in enumerate(w, 1):
                if not digit:
                    v *= 2
                    continue
                if (2*v-1) % 3:
                    break
                v = (2*v-1)//3
                b += F(3**i, 2**j)
                i += 1
            else:
                if v % 3:
                    assert v == (y-b)*F(64, 27)
                    yield v, b
    checked = 0
    for y in range(99, 351):
        seen = set()
        for v, b in branches(y):
            for x, c in branches(v):
                assert x not in seen
                seen.add(x)
                assert x == F(64, 27)**2*(y-b-F(27, 64)*c)
                assert list(path(x, 12))[-1] == y
                checked += 1
    assert checked > 10
