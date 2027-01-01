"""Finite identities for M790–794. No asymptotic test."""

from fractions import Fraction as F
from itertools import product
from math import gcd


def affine(w):
    odd, constant = 0, 0
    for t, bit in enumerate(w):
        if bit:
            odd += 1
            constant = 3 * constant + (1 << t)
    return odd, constant


def test_m790_synthetic_starts_and_all_subwindows():
    # Signed expansions, including cancellations outside the natural nu range.
    examples = different = empty = 0
    for n in range(1, 9):
        for w in product((0, 1), repeat=n):
            q, const = affine(w)
            den = 1 << n
            x = (-const * pow(3**q, -1, den)) % den + (1 << (n + 32))
            path = [x]
            for bit in w:
                v = path[-1]
                assert v % 2 == bit
                path.append((3**bit * v + bit) // 2)
            terms = [(1, i, sum(w[:i + 1])) for i, bit in enumerate(w) if bit]
            terms.extend([(1, 0, -1), (-3, 0, 0), (3, n, q + 1), (-1, n, q)])
            # This pair cancels in the total but not at cut 1.
            terms.extend([(-(1 << n), 0, 0), (1, n, 0)])
            e = n + 6
            assert sum(abs(c) for c, _, _ in terms) <= 1 << e
            assert all(abs(n * v - q * u) <= n * e for _, u, v in terms)
            assert sum(c * (1 << u) * F(3) ** (q - v)
                       for c, u, v in terms) == const
            assert den * path[-1] == 3**q * x + const
            scaled = [(u, c * (1 << u) * F(3) ** (-v)) for c, u, v in terms]
            part = [x + sum(t for u, t in scaled if u < a)
                    for a in range(n + 1)]
            assert part[0] == x and part[-1] != x + sum(t for _, t in scaled)
            for a in range(n + 1):
                factor = F(3 ** (q * a // n + e), 1 << a)
                z = part[a] * factor
                assert z.denominator == 1 and z > 0
                different += z != path[a]
                for b in range(a + 1, n + 1):
                    inside = [t for u, t in scaled if a <= u < b]
                    rhs = part[b] * factor
                    assert z + sum(inside) * factor == rhs
                    assert rhs.numerator % (1 << (b - a)) == 0
                    if not inside:
                        empty += 1
                        assert z.numerator % (1 << (b - a)) == 0
            examples += 1
    assert examples == 510 and different > 510 and empty > 0


def test_m791_rounded_coefficients_and_products():
    for n in range(2, 13):
        for q in range(1, n + 1):
            for m in range(1, min(n, 8)):
                # h=n/m, mu=q/n, so floors of h*l and mu*h*l are exact.
                def weight(j):
                    return F(1 << (n * j // m), 3 ** (q * j // m))

                for j in range(m + 1):
                    for l in range(m + 1):
                        assert 2 * weight(j) * weight(l) / weight(j + l) in (1, 2, 3, 6)
                for t in range(n):
                    l = (2 * t * m + n) // (2 * n)
                    r = t - n * l // m
                    for off in (-3, 0, 3):
                        v = t * q // n + off
                        s = v - q * l // m
                        d = abs(r) + 1
                        dd = (q * d + n - 1) // n + 6
                        assert abs(s) <= dd
                        c = -5
                        coeff = c * (1 << (d + r)) * 3 ** (dd - s)
                        assert coeff * weight(l) == c * (1 << (d + t)) * F(3) ** (dd - v)


def test_m792_and_m793_strict_margins():
    a = F(43529, 10000)
    assert 1 / (a - 1) < F(29825, 100000)
    assert a.numerator**869 < 2**1844 * a.denominator**869
    assert 30**827 < 2**4058
    assert 1 / (2 * F(1844, 869) * F(4058, 827)) > F(4802, 100000)


def test_m794_rational_reference_cuts():
    seen = negative = 0
    for n in range(2, 9):
        for w in product((0, 1), repeat=n):
            q, const = affine(w)
            for split in range(1, n):
                q1, c1 = affine(w[:split])
                q2, c2 = affine(w[split:])
                d1 = (1 << split) - 3**q1
                d2 = (1 << (n - split)) - 3**q2
                d = abs(d1 * d2) // gcd(d1, d2)
                a1 = c1 * (d // d1)
                a2 = c2 * (d // d2)
                b1, b2 = a1, a2
                assert 3**q1 * a1 + d * c1 == (1 << split) * b1
                assert 3**q2 * a2 + d * c2 == (1 << (n - split)) * b2
                assert d * const == (-3**q * a1 + (1 << split) * 3**q2 * (b1 - a2)
                                     + (1 << n) * b2)
                seen += 1
                negative += b1 < a2
    assert seen == 3076 and negative > 0
