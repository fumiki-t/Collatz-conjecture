"""Independent finite checks of M509–M511. No asymptotic claim is tested."""

from fractions import Fraction as Q
from math import prod


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def correction(x, k):
    if x % 2 == 0:
        return Q(0)
    return sum(Q(1, i * (3 * x + 1) ** i) for i in range(1, k + 1))


def test_m509_shell_comparisons():
    assert Q(3**3, 2**5) < Q(49, 50) ** 5
    assert Q(5, 4) ** 5 * Q(2, 3) ** 3 < Q(99, 100) ** 5
    assert 1 + 2 * (2 + 49 + 3 + 99) == 307
    assert Q(4 * 307, 9) < 140
    for m in range(1, 11):
        words = set()
        for x in range(1, 2**m + 1):
            y, bits = x, []
            for _ in range(m):
                bits.append(y % 2)
                y = step(y)
            words.add(tuple(bits))
            assert y <= 3 ** sum(bits) + Q(3, 2) ** m - 1
        assert len(words) == 2**m


def test_m509_rational_remainder():
    for x in range(1, 32):
        for k in range(1, 11):
            a = Q(x % 2, 3 * x + 1)
            lo = correction(x, k)
            tail = a ** (k + 1) / ((k + 1) * (1 - a))
            assert lo <= correction(x, 2 * k) <= lo + tail <= Q(4, 3) * a
            assert tail <= Q(4, 3 * 4**k) * lo


def test_m510_first_visit_identity():
    # A finite function with two synthetic cycles, two entrances to the
    # longer cycle and a separate fixed point. This is not a Collatz orbit.
    full_map = (1, 2, 3, 1, 2, 5)
    nodes = range(len(full_map))
    w = [Q(1, i + 1) for i in nodes]
    b = [1 - Q(i + 1, 800) for i in nodes]
    for r in (Q(1, 3), Q(9999, 10000)):
        for j in (1, 2):
            first = [Q(0) for _ in nodes]
            for x in nodes:
                y, mass, seen = x, w[x], set()
                while y not in seen:
                    seen.add(y)
                    first[y] += mass
                    mass *= r * b[y] ** j
                    y = full_map[y]
            all_visits = first[:]
            for cycle in ((1, 2, 3), (5,)):
                ratio = r ** len(cycle) * prod(b[y] for y in cycle) ** j
                for y in cycle:
                    all_visits[y] /= 1 - ratio
            # Unique solution of the one-step mass balance equations.
            balance = w[:]
            for x in nodes:
                balance[full_map[x]] += r * b[x] ** j * all_visits[x]
            assert balance == all_visits


def test_m510_large_and_small_discounts():
    for p in (1, 2, 3, 7, 20, 90):
        for scale in (300, 10000):
            t = [Q(1, scale * (j + 1)) for j in range(p)]
            u = sum(t)
            z = 1 - prod(1 - x for x in t)
            assert u / (1 + u) <= z <= u
            for r in (Q(1, 5), Q(1, 2), Q(19, 20), Q(9999999, 10000000)):
                v, d = p * (1 - r), r ** (-p) - 1
                assert v <= d
                if v < 1:
                    assert d <= v / (1 - v)
                diff = u / (u + v) - (1 - z) * z / (z + d)
                assert 0 <= diff <= 3 * u


def test_m511_two_discounts_and_strip():
    for k in (2, 3, 4):
        bound = 2**k
        obs = range(1, bound + 1)
        src = range(bound + 1, 2 * bound + 1)
        for j in (1, 2):
            h = {x: Q(1, x) for x in src}
            # Track each starting point separately, alongside the recursion.
            raw = [(x, Q(1, x)) for x in src]
            rates = (1 - Q(1, k), 1 - Q(1, k * k))
            sums = {r: [Q(0)] * (bound + 1) for r in rates}
            for m in range(k**3 + 1):
                direct = {}
                for x, mass in raw:
                    direct[x] = direct.get(x, 0) + mass
                assert h == direct
                for r in rates:
                    for y in obs:
                        sums[r][y] += r**m * h.get(y, 0)
                b = {x: 1 - correction(x, k) / k for x in h}
                nxt = {}
                for y in range(1, (3 * max(h) + 1) // 2 + 1):
                    value = h.get(2 * y, 0)
                    if y % 3 == 2:
                        x = (2 * y - 1) // 3
                        if x in h:
                            value += b[x] ** j * h[x]
                    if value:
                        nxt[y] = value
                raw = [(step(x), mass * b[x] ** j) for x, mass in raw]
                h = nxt
            for r in rates:
                assert min(sums[r][y] for y in obs) >= r ** (k + 1) / (2 * bound)
