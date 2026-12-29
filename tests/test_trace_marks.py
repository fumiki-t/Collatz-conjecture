"""Finite checks for M250–M252. No asymptotic bound is tested."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, product
from math import comb


def _inverse(y, gaps):
    for i, e in enumerate(gaps):
        x, remainder = divmod((y << e) - 1, 3)
        if remainder or (i == 0 and y == 1 and x == 1):
            return None
        y = x
    return y


def _residue(gaps, digits):
    modulus = 3 ** digits
    return sum(3**i * pow(2, -s, modulus)
               for i, s in enumerate(accumulate(gaps))) % modulus


def _observed(gaps, mask):
    times = tuple(accumulate(gaps))
    return times[-1], mask, tuple(t for t, on in zip(times, mask) if on)


@lru_cache(None)
def _masked_k(n, digit):
    # Independent bounded gaps with probabilities 4/7, 2/7, 1/7.
    # Contraction does not need the geometric tail.
    rows = defaultdict(lambda: [0, 0, 0])
    for gaps in product((1, 2, 3), repeat=n):
        high, low = divmod(_residue(gaps, digit + 1), 3**digit)
        for mask in product((0, 1), repeat=n - 1):
            weight = 2 ** (3*n - sum(gaps) + mask.count(0))
            rows[_observed(gaps, mask), low][high] += weight
    total = 7**n * 3**(n-1)
    assert sum(map(sum, rows.values())) == total
    return sum(Fraction(3 * sum(x*x for x in row) - sum(row)**2,
                        2 * total * sum(row)) for row in rows.values())


def test_m251_random_observation_contraction():
    strict = False
    for n in range(2, 6):
        for digit in range(6):
            k = _masked_k(n, digit)
            assert 0 <= k <= _masked_k(n - 1, digit) <= 1
            for r in range(1, min(n - 1, digit) + 1):
                rhs = _masked_k(r, digit) * _masked_k(n - r, digit - r)
                assert k <= rhs
                strict |= k < rhs < 1
    assert strict


def test_m251_observed_modulus_projection_and_forced_cuts():
    # Summing the mask-conditioned discrepancy and then forcing two
    # marking sites must cost at most p^{-2}; here p=1/3.
    n, lower = 5, 3
    discrepancies = Counter()
    forced = Counter()
    for gaps in product((1, 2, 3), repeat=n):
        z = _residue(gaps, n)
        assert z % 3**lower == _residue(gaps[:lower], lower)
        for mask in product((0, 1), repeat=n - 1):
            key = _observed(gaps, mask)
            weight = 2 ** (3*n - sum(gaps) + mask.count(0))
            for v in range(z % 3**lower, 3**n, 3**lower):
                delta = weight * ((v == z) * 3**(n - lower) - 1)
                discrepancies[key, v] += delta
                if mask[0] and mask[lower - 1]:
                    assert key[-1][0] == gaps[0]
                    assert sum(gaps[:lower]) in key[-1]
                    forced[key, v] += 9 * delta
    assert 0 < sum(map(abs, forced.values())) <= 9 * sum(map(abs, discrepancies.values()))


def test_m251_prefix_spacing_and_reverse_parities():
    seen = set()
    by_total = defaultdict(list)
    for y in (1, 3, 5, 7, 11, 19):
        for n in range(1, 6):
            for gaps in product(range(1, 6), repeat=n):
                x = _inverse(y, gaps)
                legal = y % 3**n == _residue(gaps, n)
                assert (x is not None) == (legal and (y != 1 or gaps[0] != 2))
                if x is None:
                    continue
                t = sum(gaps)
                assert x * 3**n <= y * 2**t
                assert (y, x) not in seen
                seen.add((y, x))
                by_total[y, n, t].append(x)
                z = x
                parity = []
                for _ in range(t):
                    parity.append(z % 2)
                    z = (z if z % 2 == 0 else 3*z + 1) // 2
                assert z == y
                assert [i for i, bit in enumerate(parity) if bit] == sorted(
                    t - s for s in accumulate(gaps))
                for r in range(n):
                    assert sum(parity[:t - sum(gaps[:r])]) == n - r
    for (y, n, t), values in by_total.items():
        for extra in range(4):
            counts = Counter(v % 3**extra for v in values)
            assert max(counts.values()) <= 1 + (y * 2**t) // 3**(n+extra)


def test_m252_exact_total_projection():
    # For fixed t, geometric factors of all compositions coincide.
    for t in range(3, 14):
        for m in range(1, 4):
            n = m + 2
            for y in (1, 5, 7, 11):
                def counts(k, total):
                    if total < k:
                        return 0
                    if k == 1:
                        return int(_inverse(y, (total,)) is not None)
                    return sum(_inverse(y, row) is not None
                               for row in _compositions(k, total))

                suffix_law = sum(counts(m, a) * comb(t-a-1, n-m-1)
                                 for a in range(m, t-(n-m)+1))
                direct = sum(_inverse(y, gaps[:m]) is not None
                             for gaps in _compositions(n, t))
                assert suffix_law == direct


def _compositions(k, total):
    if total < k:
        return
    if k == 1:
        yield (total,)
        return
    for first in range(1, total-k+2):
        for rest in _compositions(k-1, total-first):
            yield (first,) + rest


def test_m250_separated_hits_with_regular_future():
    # Enumerate reachable deviations rather than a probability measure.
    # On this bounded example |D_n| <= n and we take d=3/4, C=1.
    close_overlap = False
    for n in range(1, 9):
        initial = {sum(row) - 2*n for row in product((1, 2, 3), repeat=n)}
        first = {d for d in initial if 4*abs(d) >= 3*n}
        shifts = {0}
        for k in range(1, 5*n+1):
            shifts = {s+b for s in shifts for b in (-1, 0, 1)
                      if 100 * abs(s+b) <= 100 + k}
            second = {d+s for d in first for s in shifts
                      if 4*abs(d+s) >= 3*(n+k)}
            close_overlap |= k == n and bool(second)
            if k >= 3*n:
                assert not second
    assert close_overlap
