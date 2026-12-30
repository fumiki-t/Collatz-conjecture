"""M512–513 の有限恒等式。逃走類の存在や無限極限はテストしない。"""
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def step(v):
    a = 3 * v + 1
    e = (a & -a).bit_length() - 1
    return a >> e, e


def lift(y, gaps):
    for e in gaps:
        a = (y << e) - 1
        if a % 3:
            return None
        y = a // 3
    return y


def words(n, t):
    for cuts in combinations(range(1, t), n - 1):
        yield tuple(b - a for a, b in zip((0,) + cuts, cuts + (t,)))


def rho(n, y):
    """無限の幾何尾を各桁の法で周期ごとにまとめた正確な密度。"""
    if n == 0:
        return F(1)
    r = 2 * 3**(n - 1)
    total = F(0)
    for e in range(1, r + 1):
        z = lift(y, (e,))
        if z is not None:
            total += 3 * rho(n - 1, z) / 2**e
    return total / (1 - F(1, 2**r))


class TestBridge(unittest.TestCase):
    def test_finite_change_of_measure(self):
        # η(v) を共通の到着点までの積とする。共通の尾は比で消える。
        for y in (5, 7, 11, 13, 41):
            for n, m, d in product((1, 2), (1, 2), (1, 2)):
                r = 2 * 3**(n + max(m, d) - 1)
                # n 段を各座標で独立に周期化。テストでは n+max≤3 に絞る。
                if n + max(m, d) > 3:
                    continue
                norm = F(0)
                mean = F(0)
                for g in product(range(1, r + 1), repeat=n):
                    v = lift(y, g)
                    if v is None:
                        continue
                    x, eta = v, F(1)
                    for _ in range(n):
                        eta *= F(3 * x, 3 * x + 1)
                        x, _ = step(x)
                    self.assertEqual(x, y)
                    w = eta / v / (1 - F(1, 2**r))**n
                    sigma = w * rho(d, v)
                    norm += sigma
                    if v % 3:
                        mean += sigma * rho(m, v) / rho(d, v)
                    else:
                        self.assertEqual((rho(d, v), rho(m, v)), (0, 0))
                self.assertEqual(norm, rho(n + d, y) / y)
                self.assertEqual(mean / norm, rho(n + m, y) / rho(n + d, y))

    def test_lag_clock(self):
        # 観測点を一手進めても総手数のずれと段は変わらない。
        base = 27
        y, sj = base, 0
        for j in range(5):
            z, gap = step(y)
            for g in product(range(1, 7), repeat=3):
                v = lift(y, g)
                if v is None:
                    continue
                self.assertEqual(lift(z, (gap,) + g), v)
                s = sum(g) - sj
                self.assertEqual(sum((gap,) + g) - (sj + gap), s)
                x, w = v, F(1, v)
                for _ in range(4):
                    w *= F(3 * x, 3 * x + 1)
                    x, _ = step(x)
                self.assertEqual(x, z)
                x, w0 = base, F(1, base)
                for _ in range(j + 1):
                    w0 *= F(3 * x, 3 * x + 1)
                    x, _ = step(x)
                self.assertEqual(w / w0, F(3)**(3 - j) * F(2)**(-s))
            y, sj = z, sj + gap

    def test_residue_clock_and_sign(self):
        for n in range(1, 5):
            for t in range(n, 13):
                gs = list(words(n, t))
                self.assertEqual(len(gs), comb(t - 1, n - 1))
                for H in (1, 2):
                    M = 3**(n + H)
                    bins = Counter()
                    for g in gs:
                        B, S = 0, 0
                        for i, e in enumerate(g):
                            S += e
                            B += 3**i * pow(2, -S, M)
                        bins[B % M] += 1
                    for y in (5, 7, 9, 41):
                        leaves = [v for g in gs if (v := lift(y, g)) is not None]
                        groups = Counter(v % 3**H for v in leaves)
                        for a in range(3**H):
                            residue = (y - 3**n * pow(2, -t, M) * a) % M
                            self.assertEqual(groups[a], bins[residue])
                        diff = sum(groups[3*a+2] - groups[3*a]
                                   for a in range(3**(H - 1)))
                        self.assertEqual(diff, sum(rho(1, v) - 1 for v in leaves))


if __name__ == '__main__':
    unittest.main()
