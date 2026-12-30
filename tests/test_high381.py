"""M381–M385. Finite identities only. No assumptions about infinite trajectories."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def path(x, length):
    values = [x]
    for _ in range(length):
        x = step(x)
        values.append(x)
    return values


def geom_count(k, total):
    if not k:
        return int(total == 0)
    return comb(total - 1, k - 1) if total >= k else 0


def test_high381_root_and_final_low_odd():
    # Predetermined non-periodic odd unit. No assumption on those missing it.
    z = 5
    seen = 0
    noninitial_crossings = 0
    for x in range(1, 2049):
        v = [x]
        while v[-1] not in (z, 1, 2) and len(v) < 512:
            v.append(step(v[-1]))
        if v[-1] != z:
            continue
        seen += 1
        odd = [i for i, y in enumerate(v) if y & 1]
        j, tau_z = odd[0], len(v) - 1
        assert x == v[j] * (1 << j)
        rev = [v[i] for i in reversed(odd)]
        sums = [tau_z - i for i in reversed(odd)]
        h = Fraction(z)
        for k, y in enumerate(rev[1:], 1):
            e = sums[k] - sums[k - 1]
            assert (rev[k - 1] << e) == 3 * y + 1
            h -= Fraction(3 ** (k - 1), 1 << sums[k])
            assert h == Fraction(y * 3**k, 1 << sums[k])
        assert x * 3 ** (len(odd) - 1) == (1 << tau_z) * h
        for cutoff in (5, 8, 16, 32, 128):
            tau = next(i for i, y in enumerate(v) if y & 1 and y <= cutoff)
            idx = max(i for i, y in enumerate(rev) if y <= cutoff)
            assert tau_z - tau == sums[idx]
            noninitial_crossings += int(any(y > cutoff for y in rev[:idx]))
    assert seen > 1000 and noninitial_crossings > 20


def test_high382_prefix_telescope():
    # Record integer numerators at the common denominator 2^total.
    root, length, prefix, cutoff = 5, 6, 2, 24
    levels = [Counter() for _ in range(length + 1)]

    def visit(y, word, total):
        depth = len(word)
        if depth >= prefix:
            levels[depth][word[:prefix], total] += 3**depth
        if depth == length:
            return
        for gap in range(1, cutoff - total + 1):
            num = (y << gap) - 1
            if num % 3 or abs(total + gap - 2 * (depth + 1)) > 10:
                continue
            visit(num // 3, word + (gap,), total + gap)

    visit(root, (), 0)
    assert len(levels[length]) > 15

    def add_free(tab, extra):
        out = Counter()
        for (w, s), mass in tab.items():
            for t in range(s, cutoff + 1):
                out[w, t] += mass * geom_count(extra, t - s)
        return out

    for ell in (2, 3, 4):
        total = add_free(levels[ell], length - ell)
        for i in range(ell + 1, length + 1):
            delta = levels[i].copy()
            delta.subtract(add_free(levels[i - 1], 1))
            assert any(x < 0 for x in delta.values())
            total.update(add_free(delta, length - i))
        assert all(total[key] == levels[length][key] for key in total.keys() | levels[length].keys())


def test_high382_conditional_compositions_and_tilt():
    # Exact bridge law. Hypergeometric counts give a positive tilt for s > 2N.
    for n in range(3, 16):
        for s in (2 * n + 1, 3 * n, 4 * n):
            for ell in range(1, n):
                weight = [
                    geom_count(ell, u) * geom_count(n - ell, s - u)
                    for u in range(s + 1)
                ]
                assert sum(weight) == geom_count(n, s)
                assert n * sum(u * m for u, m in enumerate(weight)) == ell * s * sum(weight)
                # The likelihood ratio pi_(n-ell)(s-u)/pi_n(s) near u=2ell.
                def likelihood(u):
                    return Fraction((1 << u) * geom_count(n - ell, s - u), geom_count(n, s))
                assert likelihood(2 * ell + 1) > likelihood(2 * ell)


def test_high383_shared_translation_sign():
    root = 27
    actual = path(root, 180)
    # Give the same eventual class a different starting time.
    rep = path(actual[7], 180)
    for leading in range(10):
        start = root << leading
        xs = path(start, 180)
        tau_root = leading
        for predicted in range(0, 25):
            shift = predicted - tau_root - 7
            for h in range(18, 120):
                assert xs[predicted + h] == rep[h + shift]
    assert actual[20] != rep[20 + 7]


def test_high384_histogram_and_tent_constants():
    for m in range(1, 81):
        for p in range(1, m + 1):
            d = Fraction(p, m)
            count = (2 * m + p - 1) // p
            assert Fraction(1, count) <= d / 2
            radius = Fraction(1, 2 * count)
            assert radius * d / 2 >= d * d / 24


def test_high385_records_for_all_short_words():
    # theta = 1/5.  D_i is 2^(5 f_i) before the common power of two.
    positive_n = 0
    lost_one = 0
    for n in range(1, 13):
        for bits in product((0, 1), repeat=n):
            qs = [0]
            for b in bits:
                qs.append(qs[-1] + b)
            d = [3 ** (5 * q) << (6 * (n - i)) for i, q in enumerate(qs)]
            if d[-1] <= d[0]:
                continue
            positive_n += 1
            floor = d[0]
            records = [max(floor, min(d[i:])) for i in range(n + 1)]
            good = []
            misses = 0
            for i, (l, r) in enumerate(zip(records, records[1:])):
                assert l <= r and r * (1 << 6) <= l * 3**5
                if l == r:
                    continue
                if d[i] < floor:
                    misses += 1
                    continue
                good.append(i)
                for t in range(i + 1, n + 1):
                    assert 3 ** (5 * (qs[t] - qs[i])) > 1 << (6 * (t - i))
            assert misses <= 1
            lost_one += misses
            assert d[-1] * (1 << (6 * (len(good) + 1))) <= d[0] * 3 ** (5 * (len(good) + 1))
    assert positive_n > 100 and lost_one > 0
    # 0.464 (log_2 3 - 1) < 0.272 by raising to the 58th power.
    assert 3**58 < 2**92


def test_high385_time_window_coverage():
    # Equation (22), by direct paths and by aggregation at the start of the window.
    expected = (0, 0, 0, 0, 0, 2, 21, 65, 116, 215, 481)
    for m, count in enumerate(expected, 2):
        limit = 1 << m
        r = max(i for i in range(m + 1) if i**3 <= m**2)
        visits = Counter()
        for x in range(1, limit + 1):
            values = path(x, 6 * m + r)
            visits.update({y for y in values[6 * m - r:] if 3 <= y <= limit})
        entries = Counter(range(1, limit + 1))
        for _ in range(6 * m - r):
            nxt = Counter()
            for y, mass in entries.items():
                nxt[step(y)] += mass
            entries = nxt
        grouped = Counter()
        for y, mass in entries.items():
            for z in set(path(y, 2 * r)):
                if 3 <= z <= limit:
                    grouped[z] += mass
        assert grouped == visits
        assert max(visits.values(), default=0) == count
    assert 2**158 < 3**100 < 2**159
    assert (6 - Fraction(200, 41)) > 0
    assert (6 - Fraction(200, 42)) * Fraction(59, 100) < 1


def test_high385_disjoint_visit_intervals():
    # Within a segment shorter than J, two targets cannot both have disjoint J-orbits.
    for width in (4, 8, 16):
        values = path(27, 3 * width + 2)
        for i in range(width):
            for j in range(i + 1, width + 1):
                assert values[j] in values[i:i + width + 1]
                assert set(path(values[i], width)) & set(path(values[j], width))
