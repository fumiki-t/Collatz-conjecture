"""Finite arithmetic and combinatorial checks for M755–759. No external modules."""

from fractions import Fraction
from itertools import combinations, permutations
from math import gcd
import unittest


def step(z):
    t = 3 * z + 1
    return t // (t & -t)


def floor_alpha(t):
    return (3**t).bit_length() - 1


def ceil_alpha(t):
    return floor_alpha(t) + int(t > 0)


def allowed(r):
    return floor_alpha(r + 1) == 2 + floor_alpha(r)


def residue(r, s):
    """The two congruences in P3, returned as a single class."""
    m = 3 ** (r + 1)
    n = 2 ** (ceil_alpha(s + 1) + 1)
    back = [floor_alpha(i) for i in range(1, r + 1)]
    back.append(1 + floor_alpha(r))
    a = sum(3**i * pow(2, -b, m) for i, b in enumerate(back)) % m
    c = sum(3 ** (s - i) * 2 ** ceil_alpha(i) for i in range(s + 1))
    f = -c * pow(3, -s - 1, n) % n
    return a + m * ((f - a) * pow(m, -1, n) % n), m * n


def direct_peak(center, limit):
    """Try inverse branches and the actual forward orbit, without P2 or P3."""
    if center % 2 == 0:
        return None
    left = [center]
    while len(left) <= limit + 1:
        z = left[-1]
        prev = [(k * z - 1) // 3 for k in (2, 4) if (k * z - 1) % 3 == 0]
        if not prev or prev[0] > center:
            return None
        left.append(prev[0])
        if 2 * prev[0] < center:
            break
    else:
        return None
    right = [center]
    while len(right) <= limit + 1:
        z = step(right[-1])
        if z > center:
            return None
        right.append(z)
        if 2 * z < center:
            break
    else:
        return None
    r = len(left) - 2
    s = len(right) - 2
    if r + s <= limit:
        return r, s, left[::-1] + right[1:]
    return None


def peaks(values, below, threshold):
    result = []
    for j, z in enumerate(values):
        if z < threshold:
            continue
        a = next((t for t in range(j - 1, -1, -1) if below(values[t], z)), -1)
        b = next((t for t in range(j + 1, len(values)) if below(values[t], z)), -1)
        if a >= 0 and b >= 0 and max(values[a:b + 1]) == z:
            result.append((a, j, b))
    return result


def check_packing(test, values, below, threshold):
    """Compare M757 to unrestricted triples by interval scheduling."""
    found = peaks(values, below, threshold)
    for x, y in zip(found, found[1:]):
        test.assertLessEqual(x[2], y[0])
    size = [0] * len(values)
    for b in range(1, len(values)):
        size[b] = size[b - 1]
        for a in range(b - 1):
            z = max(values[a + 1:b])
            if z >= threshold and below(max(values[a], values[b]), z):
                size[b] = max(size[b], size[a] + 1)
    test.assertEqual(size[-1], len(found))
    return found


class TestTwoSidedPeaks(unittest.TestCase):
    def test_crt_in_both_directions(self):
        start = 2**28 + 1787
        stop = start + 2**16
        limit = 7
        classes = {}
        for n in range(limit + 1):
            for r in range(n + 1):
                if not allowed(r):
                    continue
                s = n - r
                a, m = residue(r, s)
                for z in range(start + (a - start) % m, stop, m):
                    self.assertNotIn(z, classes)
                    classes[z] = (r, s)
        self.assertGreater(len(classes), 1000)
        for z in range(start, stop):
            got = direct_peak(z, limit)
            self.assertEqual(None if got is None else got[:2], classes.get(z))

    def test_distinct_classes_even_at_different_lengths(self):
        pairs = [residue(r, n - r) for n in range(25) for r in range(n + 1)
                 if allowed(r)]
        for (a, m), (b, n) in combinations(pairs, 2):
            self.assertNotEqual((a - b) % gcd(m, n), 0)

    def test_splits_and_long_mountains(self):
        for n in (15, 31, 64, 125, 250):
            start = 3 ** (n + 4)
            robust = []
            for r in range(n + 1):
                if not allowed(r):
                    continue
                a, m = residue(r, n - r)
                self.assertLessEqual(m, 36 * 3**n)
                z = start + (a - start) % m
                self.assertLess(z, 2 * start)
                u, v, path = direct_peak(z, n)
                self.assertEqual((u, v), (r, n - r))
                self.assertEqual(len(path), len(set(path)))
                self.assertEqual([step(x) for x in path[:-1]], path[1:])
                self.assertEqual(max(path), z)
                self.assertLess(z, 2 * min(path[1:-1]))
                if 201 * max(path[0], path[-1]) < 100 * z:
                    robust.append(r)
                    self.assertEqual(peaks(path, lambda x, y: 201 * x < 100 * y, 0),
                                     [(0, r + 1, n + 2)])
            self.assertGreater(len(robust), n // 4)

    def test_disjoint_count_and_cut_by_height(self):
        for values in permutations(range(7)):
            def below(h, z):
                # Heights are in half-bit units. Width changes from 3/2 to 1.
                return z - h > 2 + int(z < 4)

            threshold = 3
            found = check_packing(self, values, below, threshold)
            endpoints = [-1] + [p for _, p, _ in found] + [len(values)]
            for a, b in zip(endpoints, endpoints[1:]):
                chunk = values[a + 1:b]
                if not chunk:
                    continue
                pivot = chunk.index(min(chunk))
                for half in (chunk[:pivot + 1], chunk[pivot:][::-1]):
                    ids = [i for i, h in enumerate(half) if threshold <= h <= threshold + 2]
                    if ids:
                        for i in range(min(ids), max(ids) + 1):
                            ref = min(half[:i + 1])
                            self.assertLessEqual(half[i] - ref, 3)
                            self.assertGreaterEqual(ref, threshold - 3)

    def test_charge_to_excess_valuations(self):
        count = 0
        for x in range(3, 2048, 2):
            values = [x]
            excess = [0]
            while values[-1] != 1 and len(values) < 60:
                t = 3 * values[-1] + 1
                values.append(step(values[-1]))
                excess.append(excess[-1] + (t & -t).bit_length() - 2)
            found = check_packing(self, values, lambda a, b: 2 * a < b, 1)
            for _, p, b in found:
                self.assertGreaterEqual(excess[b] - excess[p], 2)
            self.assertGreaterEqual(excess[-1], 2 * len(found))
            count += len(found)
        self.assertGreater(count, 500)

    def test_both_tilts(self):
        # Check 1/(2X) <= sign * log2(3) - a/q <= 1/X via integer powers.
        for sign, a, q, x in ((1, 19, 12, 512), (-1, -27, 17, 256)):
            u = Fraction(3) ** (sign * 2 * x * q) / Fraction(2) ** (2 * x * a)
            self.assertLessEqual(2**q, u)
            self.assertLessEqual(u, 2 ** (2 * q))
            # Gap 1/128 < min(1/q, q/(2X)) leaves no integer equality at q.
            self.assertLess(q, 128)
            self.assertLess(2 * x, 128 * q)
            for t in range(1, q + 1):
                for v in range(t, 4 * q + 1):
                    ratio = Fraction(3**t, 2**v) ** sign
                    if ratio**128 <= 2**129:
                        self.assertLessEqual(t * a - sign * v * q,
                                             0 if t == q else q)


if __name__ == "__main__":
    unittest.main()
