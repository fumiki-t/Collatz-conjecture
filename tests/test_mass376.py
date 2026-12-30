"""Finite checks of M376--M380. No claim about the infinite estimates."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


def test_mass376_exponents():
    # 2^(37/80) < 689/500 < 2^(5/4) - 1.
    assert (2**37) * 500**80 < 689**80
    assert 1189**4 < (2**5) * 500**4
    assert 3**100 < 2**161
    assert 3**5 < 2**8
    assert 3**62 < 2**99
    assert 100**100 < (2**99) * (62**62) * (38**38)
    assert F(7, 4) * F(23, 25) == F(161, 100)
    assert F(1, 40) * F(2, 25) * F(5, 8) == F(1, 800)
    omega = F(9, 10000)
    tau = omega / 4
    assert omega + tau < F(1, 800)
    assert tau * F(99, 100) > F(1, 4500)
    assert omega + F(99, 100) + F(1, 4500) < 1
    assert tau * 5000 == F(9, 8)


def positive_gap_sums(n, total):
    if n == 0:
        if total == 0:
            yield ()
        return
    if total >= n:
        for cut in combinations(range(1, total), n - 1):
            yield cut + (total,)


def gap_numerator(sums):
    return sum(3**i << (sums[-1] - s) for i, s in enumerate(sums))


def height4(sums):
    return max((7 * i - 4 * s for i, s in enumerate(sums, 1)), default=0)


@lru_cache(None)
def gap_counts(n, total, h4):
    # Density f_n^H(z,t) is this count times 3^n 2^(-t).
    if total < 0 or h4 < 0:
        return Counter()
    mod = 3**n
    inv = pow(2, -total, mod)
    return Counter(
        gap_numerator(sums) * inv % mod
        for sums in positive_gap_sums(n, total)
        if height4(sums) <= h4
    )


def test_mass376_numerator_and_first_bit():
    for n in range(1, 6):
        mod = 3**n
        for t in range(n, 14):
            nums = [gap_numerator(s) for s in positive_gap_sums(n, t)]
            assert len(set(nums)) == len(nums)
            for h4 in (3, 4, 6, 10, 13):
                whole = gap_counts(n, t, h4)
                even = gap_counts(n, t - 1, h4 + 4)
                odd = gap_counts(n - 1, t - 1, h4 - 3)
                for z in range(mod):
                    rhs = even[2*z % mod]
                    if z % 3 == 2:
                        rhs += odd[(2*z - 1) // 3 % (mod // 3)]
                    assert whole[z] == rhs


def test_mass377_first_hit_width():
    seen = set()
    for n in range(1, 7):
        mod = 3**n
        for t in range(n, 14):
            for h4 in range(0, 10, 2):
                actual = gap_counts(n, t, h4 + 4) - gap_counts(n, t, h4)
                split = Counter()
                for i in range(1, n + 1):
                    for d in range(i, t - (n-i) + 1):
                        slack4 = h4 + 4 - (7*i - 4*d)
                        if not 0 <= slack4 < 4:
                            continue
                        for first in positive_gap_sums(i, d):
                            if height4(first[:-1]) > h4:
                                continue
                            c = gap_numerator(first)
                            suffix = gap_counts(n-i, t-d, slack4)
                            for r, count in suffix.items():
                                z = (c + 3**i*r) * pow(2, -d, mod) % mod
                                split[z] += count
                                if i < n:
                                    seen.add(slack4)
                assert split == actual
    assert seen == {1, 2, 3}  # A single gap raises 4L by at most three.


def step(x):
    return (3*x + 1)//2 if x % 2 else x//2


def keep(x):
    return F(3*x, 3*x+1) if x % 2 else F(1)


def all_visits(v):
    # Resolve the first repeated point independently for these small v.
    pos, weights = [], []
    coeff = F(1)
    for _ in range(1000):
        if v in pos:
            i = pos.index(v)
            assert set(pos[i:]) == {1, 2}
            ratio = coeff / weights[i]
            assert ratio == F(3, 4)
            return dict(zip(pos, weights[:i] + [w / (1-ratio) for w in weights[i:]]))
        pos.append(v)
        weights.append(coeff)
        coeff *= keep(v)
        v = step(v)
    raise AssertionError("explicit test cap exceeded")


def test_mass378_to_mass380_compact_source():
    # For finitely supported b the flux at infinity vanishes. This tests
    # the signs, boundary terms and repeated visits without any limit law.
    b = {x: F(2 + x % 7, 3*x) for x in range(1, 98)}
    a, aq = defaultdict(F), defaultdict(F)
    for x, bx in b.items():
        a[x] -= bx
        a[step(x)] += bx
        aq[x] -= bx
        aq[step(x)] += keep(x)*bx
    visits = {v: all_visits(v) for v in a}
    labels = set().union(*(visits[v].keys() for v in visits))
    assert sum(a.values()) == 0
    for y in labels:
        assert sum(a[v] for v in a if y in visits[v]) == (
            -b.get(y, 0) if y > 2 else 0
        )
        assert sum(aq[v] * visits[v].get(y, 0) for v in aq) == -b.get(y, 0)
    for row in visits.values():
        total = F()
        for y in sorted(row):
            total += row[y]
            assert total <= 4*y

    for low in (2, 7, 24):
        core = set().union(*(visits[v].keys() for v in range(1, low+1)))
        assert all(step(v) in core for v in core)
        for cut in (11, 25, 50, 100):
            inside = sum(a[v] for v in a if v in core and v <= cut)
            hits = sum(b[v] for v in b if v not in core and step(v) in core and step(v) <= cut)
            boundary = sum(
                b[v]*((step(v) <= cut) - (v <= cut)) for v in b if v in core
            )
            assert inside == hits + boundary


def test_mass379_includes_all_doubles_of_periodic_points():
    # On this finite sample the cycle is {1,2}. Its multiples by powers
    # of two are exactly the powers of two. Enumerate the actual orbits.
    rows = {x: tuple(all_visits(x)) for x in range(1, 201)}
    low = 13
    core = set().union(*(rows[x] for x in range(1, low+1)))
    in_d = lambda v: v & (v - 1) == 0
    core.update(v for row in rows.values() for v in row if in_d(v))
    odd_edge, even_edge = 0, 0
    for row in rows.values():
        i = next(j for j, x in enumerate(row) if x in core)
        if i == 0:
            continue
        u, y = row[i-1], row[i]
        if in_d(y):
            assert u % 2 and u <= y and u > 2
            odd_edge += 1
        else:
            z = y // (y & -y)
            assert z % 2 and 2 < z <= y
            if u % 2 == 0:
                even_edge += 1
        pre_cycle = row[:next(j for j, x in enumerate(row) if x in (1, 2))]
        assert min(x for x in pre_cycle if x % 2) <= y
    assert odd_edge and even_edge
