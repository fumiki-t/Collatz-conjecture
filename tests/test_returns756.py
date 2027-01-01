"""Integer checks of return versus non-return in M756, from starting integers."""

from fractions import Fraction
import unittest


def fa(t):
    return (3**t).bit_length() - 1


def phase(t):
    # Exactly 2^{ fractional part of t log2(3) }.
    return Fraction(3**t, 2**fa(t))


def direct_path(r, s, k):
    """Construct the first odd value directly, without solving the peak CRT."""
    first = [fa(t + 1) - fa(t) for t in range(r)]
    last = [fa(t + 1) - fa(t) + int(t == 0) for t in range(s + 1)]
    last[-1] += 1 + k
    vals = [1] + first[::-1] + last
    modulus = 2 ** (1 + sum(vals))
    inv = pow(3, -1, modulus)
    x = 1
    for v in reversed(vals):
        x = ((2**v * x - 1) * inv) % modulus
    x += modulus * (2**20 * len(vals))
    path = [x]
    for v in vals:
        t = 3 * path[-1] + 1
        assert (t & -t) == 2**v
        path.append(t // (t & -t))
    return path


class TestFirstLowReturn(unittest.TestCase):
    def check_case(self, r, s):
        a, b, d = phase(r + 1), phase(s + 1), phase(r + s + 2)
        self.assertLess(a, Fraction(3, 2))
        self.assertNotEqual(d, a)
        self.assertNotEqual(a * b, 2)
        self.assertEqual(a * b, 2 * d if a > d else d)
        centers = []
        for k in (0, 1, 3):
            path = direct_path(r, s, k)
            z = path[r + 1]
            self.assertEqual(max(path), z)
            self.assertLess(2 * max(path[0], path[-1]), z)
            self.assertGreater(2 * min(path[1:-1]), z)
            self.assertNotEqual(path[-1], path[0])
            self.assertEqual(path[-1] > path[0], k == 0 and a > d)
            self.assertGreater(Fraction(path[-1], path[0]), a * b / 2**(1 + k))
            centers.append(z)
        m = 3 ** (r + 1) * 2 ** (fa(s + 1) + 2)
        self.assertEqual((centers[0] - centers[1]) % (2 * m), m)
        self.assertEqual((centers[1] - centers[2]) % (2 * m), 0)

    def test_all_splits_through_48(self):
        for n in range(1, 49):
            for r in range(n + 1):
                if fa(r + 1) == fa(r) + 2:
                    self.check_case(r, n - r)

    def test_near_critical_boundaries(self):
        # For the sum A+B, test both sides of 1. For A vs delta,
        # use s+1=306,665 so that B is close to either endpoint.
        self.assertLess(phase(306), 2)
        self.assertGreater(phase(306), Fraction(1997, 1000))
        self.assertGreater(phase(665), 1)
        self.assertLess(phase(665), Fraction(10001, 10000))
        for q in (12, 41, 53, 306, 665):
            for s in (q - 3, q - 2, q - 1):
                self.check_case(1, s)


if __name__ == "__main__":
    unittest.main()
