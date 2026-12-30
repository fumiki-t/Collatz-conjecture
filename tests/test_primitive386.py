"""M386–390. Finite checks only, no asymptotic claim is tested directly."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd, log2


def test_integer_coordinates():
    count = 0
    for x in range(1, 10000, 2):
        y = x
        t = 0
        ys = []
        while t < 120:
            if y & 1:
                ys.append((t, y))
                y = 3 * y + 1
            y //= 2
            t += 1
            if 3 ** len(ys) < 1 << t:
                break
        else:
            continue
        q = len(ys)
        u = gcd(t, q)
        a, b = t // u, q // u
        levels = [i * a // b - v for i, (v, _) in enumerate(ys)]
        if any(h not in (0, 1) for h in levels):
            continue
        es = [2 >> h for h in levels]
        zs = [e * z for e, (_, z) in zip(es, ys)] + [2 * y]
        for i, e in enumerate(es):
            r = 1 << ((i + 1) * a // b - i * a // b)
            assert r * zs[i + 1] == 3 * zs[i] + e
            assert (r * zs[i + 1]) // 3 == zs[i]
            if i + 1 < q and r == 2:
                assert (e, es[i + 1]) != (2, 1)
        for j in range(1, u + 1):
            m = j * b
            tail = 0
            for v in range(1, min(m, 12) + 1):
                p = 3**v
                tail += 3 ** (v - 1) * es[m-v] * pow(2, -((v*a+b-1)//b), 3**12)
                assert (zs[m] - tail) % p == 0
            add = sum(Fraction((1 << (i * a // b)) * es[m-b+i], 3 ** (i+1))
                      for i in range(b))
            assert zs[m] == Fraction(3**b, 1 << a) * (zs[m-b] + add)
        count += 1
    assert count > 3000


def _differences(a, b, terminal):
    gap = terminal
    row = [None] * b
    for i in reversed(range(b)):
        r = 1 << ((i + 1) * a // b - i * a // b)
        gap = (r * gap + 1) // 3
        row[i * a % b] = gap
    return row


def test_equal_terminal_and_failure_example():
    cases = fixed = 0
    for b in range(2, 47):
        for a in range(b + 1, 2 * b):
            if gcd(a, b) != 1:
                continue
            for terminal in range(1, 2 * b):
                row = _differences(a, b, terminal)
                cases += 1
                if row[0] == terminal:
                    fixed += 1
                    assert row[-1] % 4 != 0 or row[0] >= b
                    assert sorted(row) == row
    assert cases > 30000 and fixed > 100
    row = _differences(84, 53, 7)
    assert [row[i] for i in (0, 52, 30, 31)] == [5, 12, 9, 7]


def _mul(p, q):
    out = Counter()
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] += a*b
    return out


def test_backwards_and_cubic_identity():
    for r, k in product((2, 4), range(3, 22)):
        pairs = {(z, (r*z) // 3, (r*z) % 3)
                 for z in range(1, k+1) if (r*z) % 3}
        seen = {}
        for x, y in product(pairs, repeat=2):
            pair = (x[1]+y[1], x[2]+y[2])
            assert seen.setdefault(x[0]+y[0], pair) == pair
    pairs = list(combinations_with_replacement(range(9), 2))
    for (i, j), (k, t) in product(pairs, repeat=2):
        a, b = Counter((i, j)), Counter((k, t))
        p = a.copy()
        p.subtract(b)
        cube = _mul(_mul(p, p), p)
        triple = Counter((3*i, 3*j))
        triple.subtract((3*k, 3*t))
        diff = cube.copy()
        diff.subtract(triple)
        assert all(v % 3 == 0 for v in diff.values())
        quotient = _mul(a, a)
        quotient.update(_mul(a, b))
        quotient.update(_mul(b, b))
        quotient[k+t] -= 3
        rhs = _mul(p, quotient)
        for m in (i, j):
            rhs[m+i+j] -= 3
            rhs[m+k+t] += 3
        assert rhs == triple


def test_three_symbols_and_exponents():
    symbols = ((1, 1), (1, 2), (2, 2))
    counts = Counter((i-j, k-t) for (i, k), (j, t) in product(symbols, repeat=2))
    assert sorted(counts.values()) == [1]*6+[3]
    entropy = -sum((v/9)*log2(v/9) for v in counts.values())
    assert abs(entropy-5*log2(3)/3) < 1e-12
    assert entropy > 2*log2(3)-2/3
    lo, hi = Fraction(158496, 100000), Fraction(158497, 100000)
    assert 2**158496 < 3**100000 < 2**158497
    upper_g = Fraction(3, 2) - (2-hi)*(3-5*hi/3)
    upper_z = 3*upper_g/(8*lo)
    assert upper_z/(1-upper_z) < Fraction(47, 100)


def test_small_gap_transfer():
    p, q = 24727, 15601
    # log(t)=2 atanh((t-1)/(t+1)); enclose the positive tail.
    def log_bounds(t):
        z = Fraction(t-1, t+1)
        lo = sum(2*z**j / j for j in range(1, 61, 2))
        return lo, lo + 2*z**61 / (61*(1-z*z))

    lo2, hi2 = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    assert Fraction(p, q) - Fraction(1, 2*q*q) < lo3 / hi2
    assert hi3 / lo2 < Fraction(p, q)

    order = [(-j*p) % q for j in range(1, q+1)]
    multipliers = [2 if i < 2*q-p else 4 for i in order]

    @lru_cache(None)
    def image(x):
        for r in multipliers:
            x = (r*x+1)//3
        return x

    def twice(x):
        return image(image(x))

    # Split only where the monotone map is not constant on both endpoints.
    todo = [(1, 3241)]
    values = set()
    while todo:
        left, right = todo.pop()
        if twice(left) == twice(right):
            values.add(twice(left))
        else:
            mid = (left+right)//2
            todo.extend([(left, mid), (mid+1, right)])
    assert len(values) == 30 and twice(3241) == 2925
    for x in values:
        assert image(x) == x
        labels = [0]*q
        y = x
        for i, r in zip(order, multipliers):
            y = (r*y+1)//3
            labels[i] = y
        assert labels[0] == x and labels[-1] % 2 == 1
        assert labels[p-q-1] == labels[p-q]
