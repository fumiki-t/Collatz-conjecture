"""M332-M335. Exact finite checks, not verification of any limit."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def factor(x):
    return 1-Q(x % 2, 3*x+1)


def odd_step(x):
    assert x % 2
    y, e = 3*x+1, 0
    while not y % 2:
        y //= 2
        e += 1
    return y, e


@lru_cache(None)
def h(s, n, y):
    if not n:
        return Q(1, y)
    val = h(s, n-1, 2*y)
    if y % 3 == 2:
        val += (1-Q(1, 2*y))**s*h(s, n-1, (2*y-1)//3)
    return val


def test_weighted_recurrence_and_cycle_cut():
    # For an actual pruning check, also mark the known cycle {1, 2}.
    for n in range(1, 10):
        raw, stopped = defaultdict(Q), defaultdict(Q)
        for x in range(1, n*2**n+1):
            y, whole, partial = x, Q(1), Q(1)
            for _ in range(n):
                whole *= factor(y)
                if y not in (1, 2):
                    partial *= factor(y)
                y = step(y)
            if y <= n:
                for s in (1, 2, 4):
                    raw[s, y] += whole**s/x
                    stopped[s, y] += partial**s/x
        for s in (1, 2, 4):
            for y in range(1, n+1):
                assert raw[s, y] == h(s, n, y)
                if y > 2:
                    assert raw[s, y] == stopped[s, y]
            loss = sum((1-factor(y)**s)*stopped[s, y] for y in range(3, n+1))
            uncut = sum((1-factor(y)**s)*raw[s, y] for y in range(1, n+1))
            assert uncut-loss == (1-Q(3, 4)**s)*h(s, n, 1)
            if n <= 3 and s == 1:
                assert uncut == [Q(1, 8), Q(1, 4), Q(31, 240)][n-1]


def test_restricted_haar_and_reverse_products():
    # A finite strip |S_i-2i|<=2 models C=2 in this depth range.
    for m in range(1, 5):
        total, masses = Q(0), defaultdict(Q)
        for word in product(range(1, 7), repeat=m):
            t, b = 0, Q(0)
            for i, e in enumerate(word, 1):
                t += e
                if abs(t-2*i) > 2:
                    break
                b += Q(3**(i-1), 2**t)
            else:
                mod = 3**m
                r = b.numerator*pow(b.denominator, -1, mod) % mod
                assert r % 3
                val = 1/(1+3*b)
                total += val/2**t
                masses[r] += val*mod/2**t
                u = r+(4 if r % 2 else 5)*mod
                x, k = u, Q(1)
                for e in word:
                    x, rem = divmod((2**e)*x-1, 3)
                    assert rem == 0 and x % 2
                    k *= factor(x)
                assert k == 1-b/u
                for j in (0, 1, 3):
                    for s in (1, 2, 5):
                        assert k**s/(x*2**j) == Q(mod, 2**(t+j)*u)*(1-b/u)**(s-1)
        assert sum(masses.values())/3**m == total > 0


def test_side_branches():
    for y in range(1, 2048, 2):
        if y % 3 == 0:
            continue
        us = [(2**e*y-1)//3 for e in range(1, 7)
              if (2**e*y-1) % 3 == 0 and (2**e*y-1) % 9]
        assert len(us) == 2
        for u in us:
            assert u % 3 and y <= 3*u and u <= 22*y
            assert odd_step(u)[0] == y
    # Distinct side branches of the known finite odd path up to 1.
    y, path, branches = 27, [27], set()
    while y != 1:
        y = odd_step(y)[0]
        path.append(y)
    for prev, z in zip(path, path[1:]):
        if z == 1:
            continue
        options = {(2**e*z-1)//3 for e in range(1, 7)
                   if (2**e*z-1) % 3 == 0 and (2**e*z-1) % 9}
        u = min(options-{prev})
        assert u not in branches and u not in path
        branches.add(u)
        assert odd_step(u)[0] == z


def test_cycle_scaling_and_geometric_sum():
    for y in (1, 5, 7, 11):
        for depth in range(1, 8):
            modulus = 3**depth
            e0 = 1 if y % 3 == 2 else 2
            v = 2**e0*y % (3*modulus)
            seen = set()
            for _ in range(modulus):
                assert v % 3 == 1
                seen.add((v-1)//3)
                v = v*4 % (3*modulus)
            assert len(seen) == modulus
        for s in (11, 50, 500, 10**10):
            e = 1
            while 2**e*y < 3*s+1:
                e += 1
            us = [(2**i*y-1)//3 for i in range(e, e+6)
                  if (2**i*y-1) % 3 == 0 and (2**i*y-1) % 9]
            assert len(us) == 2 and all(s <= u <= 128*s for u in us)
            for u in us:
                v = 3*u+1
                for b in (Q(0), Q(1, 8), Q(31, 8)):
                    z = 1+3*b
                    for n in (1, 3, 12):
                        val = sum(factor(u)**i/u*(1-b/u)**(i-1) for i in range(1, n+1))
                        assert val == 3/z*(1-(1-z/v)**n)


def test_jensen_integer_certificate():
    lhs = 2**18*3**(2**16)*prod((18+2**e)**(2**(16-e)) for e in range(1, 17))
    rhs = 4**(2**16)*18**(2**16-1)
    assert lhs < rhs


if __name__ == "__main__":
    test_weighted_recurrence_and_cycle_cut()
    test_restricted_haar_and_reverse_products()
    test_side_branches()
    test_cycle_scaling_and_geometric_sum()
    test_jensen_integer_certificate()
    print("5 finite checks passed. proves_collatz=false")
