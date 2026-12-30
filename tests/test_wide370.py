"""Finite, independent arithmetic tests for the two-term argument."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import lcm


def test_constants():
    for u, eta, sigma in ((474, 0, 0), (464, 1, 42)):
        assert u + eta < 1000
        assert 1053 * (eta + sigma) < 100 * u
        lower = 4 * (u - eta) + sigma
        assert 3**lower > 2**3000  # (2(u-eta)+sigma/2)*log2(3) > 3/2
    assert 3**474 < 2**1000  # N(3)=1 for the first row


def test_two_residue_orientations():
    for b, c in ((3, 5), (4, 6), (7, 8), (9, 12)):
        length = lcm(b, c)
        fibres = Counter()
        for i, j in permutations(range(length), 2):
            if (i - j) % b and (i - j) % c:
                key = (tuple(sorted((i % b, j % b))),
                       tuple(sorted((i % c, j % c))))
                fibres[key] += 1
        assert 0 < max(fibres.values()) <= 4
        if b == 3:
            assert max(fibres.values()) == 4
    # Coincident indices with coefficients of magnitude two are retained.
    for i, j, k, t in product(range(5), repeat=4):
        if i == j or k == t or (i, j) == (k, t):
            continue
        signed = Counter((i, t))
        signed.subtract((j, k))
        support = [a for a, v in signed.items() if v]
        assert support and abs(signed[min(support)]) in (1, 2)
        assert sum(max(0, v) for v in signed.values()) <= 2
        assert sum(signed.values()) == 0


def test_matched_prefix_sampling():
    # Deliberately choose unequal class sizes and unequal bit probabilities.
    rows = [int(format(j, '06b')[::-1], 2) ^ (j >> 1) for j in range(39)]
    length = len(rows)
    for s in range(6):
        groups = defaultdict(list)
        for i, value in enumerate(rows):
            groups[value % (2**s)].append(i)
        pairs = {}
        for group in groups.values():
            for i, j in product(group, repeat=2):
                pairs[i, j] = F(1, length * len(group))
        assert sum(pairs.values()) == 1
        for v in range(length):
            assert sum(p for (i, _), p in pairs.items() if i == v) == F(1, length)
            assert sum(p for (_, j), p in pairs.items() if j == v) == F(1, length)
        assert sum(p for (i, j), p in pairs.items() if i == j) == F(len(groups), length)
        for b in (3, 7, 19):
            collision = sum(p for (i, j), p in pairs.items() if (i-j) % b == 0)
            assert collision <= (2**s) * (F(length - 1, b) + 1) / length
        for t in range(6):
            mismatch = sum(p for (i, j), p in pairs.items()
                           if ((rows[i] ^ rows[j]) >> t) & 1)
            assert mismatch <= (0 if t < s else F(1, 2))


def test_odd_histories_modulo_three():
    # Directly unfold backward histories without using floating-point phases.
    checks = 0
    for start in range(1, 400, 2):
        odds, steps = [start], [0]
        while len(odds) < 15:
            z = 3 * odds[-1] + 1
            v = (z & -z).bit_length() - 1
            odds.append(z >> v)
            steps.append(steps[-1] + v)
        n = 7
        modulus = 3**n
        for i, j in combinations(range(n, len(odds)), 2):
            difference = 0
            for t in range(1, n+1):
                a = pow(2, steps[i-t] - steps[i], modulus)
                b = pow(2, steps[j-t] - steps[j], modulus)
                difference += 3**(t-1) * (a - b)
            assert (odds[i] - odds[j] - difference) % modulus == 0
            checks += 1
    assert checks == 5600
