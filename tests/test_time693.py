"""Finite checks of the unit condition, repeated first entry and parent transfer.
No estimate of the asymptotic constants is used.
"""

from collections import Counter
from fractions import Fraction
from itertools import product


def step(v):
    return (3*v+1)//2 if v % 2 else v//2


def test_unit_congruence_in_reverse():
    # The extra digit v_0 + 3^q is sufficient but is not necessary for a unit.
    total = 0
    for q in range(1, 5):
        modulus = 3**(q+1)
        for gaps in product(range(1, 6), repeat=q):
            total_depth = 0
            correction = 0
            for k, gap in enumerate(gaps):
                total_depth += gap
                correction += 3**k * pow(2, -total_depth, modulus)
            seed = (correction - 3**q) % modulus + 100*modulus
            assert seed % 3
            # Build inverse path and check it in ordinary integers.
            v = seed
            for gap in gaps:
                v, rem = divmod(2**gap*v-1, 3)
                assert rem == 0 and v > 0 and v % 2
            assert v % 3 == -2**total_depth % 3
            for _ in range(total_depth):
                v = step(v)
            assert v == seed
            total += 1
    assert total == 780


def backward(targets, high, time_limit):
    # Each value remembers its target, depth, and maximum after the start.
    out = {}
    for root in targets:
        layer = [(root, 0)]
        for depth in range(1, time_limit+1):
            new = []
            for u, mx in layer:
                choices = [2*u]
                if u % 3 == 2:
                    choices.append((2*u-1)//3)
                for v in choices:
                    if 2*root <= v < high:
                        if high//2 < v and v > max(mx, u) and v % 3:
                            assert v not in out
                            out[v] = (root, depth)
                        new.append((v, max(mx, u)))
            layer = new
    return out


def forward(targets, low, high, time_limit):
    out = {}
    for v in range(high//2+1, high):
        if not v % 3:
            continue
        least = u = v
        for depth in range(1, time_limit+1):
            least = min(least, u)
            u = step(u)
            if u >= v:
                break
            if u <= low:
                if u in targets and least >= 2*u:
                    out[v] = (u, depth)
                break
    return out


def test_nested_levels():
    for y, counts in ((1, [1, 5, 18]), (2, [3, 5, 19]),
                      (5, [5, 10, 22]), (29, [2, 11, 34])):
        low = y
        endpoints = {y: 0}
        for count in counts:
            high = 16*low
            # Time <= 12 <= beta*h-2 sqrt(h) for every h >= 4.
            rows = backward(endpoints, high, 12)
            assert rows == forward(endpoints, low, high, 12)
            assert len(rows) == count
            endpoints = {v: depth+endpoints[z] for v, (z, depth) in rows.items()}
            low = high
        for v, full_depth in endpoints.items():
            u = v
            for i in range(full_depth):
                assert 2*y <= u and (not i or u < v)
                u = step(u)
            assert u == y


def test_parent_from_a_moving_root():
    total = 0
    for root, widths in ((31, (3, 3)), (31, (4, 3)), (41, (3, 3)),
                         (47, (3, 3)), (55, (3, 3))):
        high = 1 << root.bit_length()
        endpoints = {root: 0}
        for width in widths:
            high <<= width
            rows = backward(endpoints, high, 4*width)
            assert rows == forward(endpoints, high >> width, high, 4*width)
            endpoints = {v: depth+endpoints[z] for v, (z, depth) in rows.items()}
        assert endpoints
        orbit = [root]
        while orbit[-1] <= high and len(orbit) < 100:
            orbit.append(step(orbit[-1]))
        assert orbit[-1] > high
        j = len(orbit)-1
        deadline = max(endpoints.values())+j
        grouped = Counter()
        for v, delay in endpoints.items():
            assert high//2 < v < high
            crossing = next(i for i, w in enumerate(orbit) if w > v)
            u = v
            for _ in range(delay+crossing):
                assert u <= v
                u = step(u)
            assert v < u == orbit[crossing]
            grouped[u] += 1
            total += 1
        whole = Counter()
        for v in range(high//2, high):
            u = v
            for _ in range(deadline):
                u = step(u)
                if u > v:
                    whole[u] += 1
                    break
        assert not grouped-whole
        assert max(whole.values()) >= Fraction(len(endpoints), j)
    assert total == 15


def test_last_large_jump():
    # Use exact power comparisons for the cut delta=1/(2b).
    tested = 0
    for y in range(1, 350):
        for b in (2, 3, 5):
            u = mx = y
            i = r = None
            for j in range(1, 91):
                u = step(u)
                if u**(2*b) >= 2*mx**(2*b):
                    i, r = j, u
                mx = max(mx, u)
                if i is not None:
                    assert mx**(2*b) <= r**(2*b)*2**(j-i)
                    tested += 1
    assert tested == 63850
