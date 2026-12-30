"""Finite checks for M353--M356. No imports from the research code."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm, prod


def test_exponents_and_entropy_margin():
    u, eps, mu = F(35, 384), F(1, 128), F(1053, 100)
    assert u - eps == F(1, 12)
    assert mu * u < 1 and mu * eps < u
    # B8 = 8 - log_2(product(c**c)) / 256.
    weights = [comb(8, k) for k in range(9)]
    beta = F(2545, 1000)
    target = 256 * (8 - beta)
    assert prod(c**c for c in weights) ** target.denominator > 2**target.numerator
    alpha = F(158496, 100000)
    assert 3**alpha.denominator > 2**alpha.numerator
    assert (2 - alpha) * beta / alpha < F(8, 12)


def apply_binomials(sequence, shifts):
    sequence = list(map(F, sequence))
    for b, a in shifts:
        sequence = [
            y / 2**a - x for x, y in zip(sequence, sequence[b:])
        ]
    return sequence


def test_sparse_filter_alphabet_and_nonzero_period():
    # Small multipliers chosen to test the short-interval algebra only.
    phases = [3**i for i in range(400)]
    w = []
    for i, v in enumerate(phases):
        q = 1 << (v.bit_length() - 1)
        high = (i % 5 in (1, 2, 4)) and 16 * v <= 21 * q
        w.append(q // 2 if high else q)
    shifts = [(12, 19), (41, 65), (53, 84), (106, 168)]
    for count in range(len(shifts) + 1):
        for factors in combinations(shifts, count):
            g = apply_binomials(w, factors)
            for value, origin in zip(g, w):
                assert (2 * value / origin).denominator == 1
                assert abs(value / origin) <= 2 ** (count + 1)

    # Synthetic sum of two distinct slopes. Removing either factor leaves
    # a nonzero solution annihilated by that factor alone.
    first, second = shifts[:2]
    z = [sum(2 ** (a * i // b) for b, a in (first, second)) for i in range(220)]
    assert not any(apply_binomials(z, [first, second]))
    for keep, remove in ((first, second), (second, first)):
        projected = apply_binomials(z, [remove])
        assert any(projected[:keep[0]])
        assert not any(apply_binomials(projected, [keep]))


def test_residue_pairings_and_multiplicity():
    # Separate moduli need not determine an ordered tuple. Verify the
    # multiplicity bound using Chinese remainder matching at length < lcm.
    b, other = 4, 5
    domain = range(lcm(b, other))
    fibres = Counter()
    moments = defaultdict(set)
    for row in combinations(domain, 3):
        first = tuple(sorted(j % b for j in row))
        second = tuple(sorted(j % other for j in row))
        fibres[first, second] += 1
        by_class = tuple(sum(j for j in row if j % b == t) for t in range(b))
        if len(set(first)) == len(row):
            moments[first, by_class].add(row)
    assert 1 < max(fibres.values()) <= 6
    assert max(map(len, moments.values())) == 1
    # If the residues repeat, knowing the first moments need not suffice.
    assert 0 + 12 == 4 + 8 and {i % b for i in (0, 4, 8, 12)} == {0}


def test_smoothing_and_repeated_roots():
    # U_M(Y)(Y-1)=(Y**M-1)/M. At Y=-1 every even M contributes
    # one zero, so a double root survives multiplying the two averages.
    for b, a in ((12, 19), (41, 65), (53, 84)):
        at_three = F(3**b, 2**a)
        for size in (2, 4, 6):
            for argument in (-1, 1, at_three):
                mean = F(sum(argument**k for k in range(size)), size)
                assert size * mean * (argument - 1) == argument**size - 1
                if argument in (-1, 1):
                    assert mean == (argument == 1)
                else:
                    assert 0 < mean <= max(1, argument ** (size - 1))
            assert sum(k * (-1)**(k - 1) for k in range(1, size)) != 0


def test_early_crossing_and_high_excursion_examples():
    # For these x the proposed horizon is exactly two steps. The finite
    # ratio assertion has failures, as it only holds for large x.
    for x in range(2, 100):
        assert x**35 < 2**384
        state, odds = x, 0
        for j in range(1, 3):
            odds += state % 2
            state = (3 * state + 1) // 2 if state % 2 else state // 2
            if 3**odds < 2**j:
                assert state < x
                break
    assert [3, 5, 8] == [3, (3 * 3 + 1) // 2, (3 * 5 + 1) // 2]
    assert F(8, 3) < 3
    for a in range(4, 80):
        state = 2**a - 1
        for _ in range(4):
            assert state % 2 == 1
            state = (3 * state + 1) // 2
        assert state == 81 * 2 ** (a - 4) - 1
        assert state > 4 * (2**a - 1)
