"""Exact finite identities for M514–515, independent of asymptotic estimates."""

from fractions import Fraction as Q
from itertools import combinations


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def trajectory(x, s):
    values = [x]
    for _ in range(s):
        values.append(step(values[-1]))
    return values


def test_m514_odd_lift_and_ordered_representatives():
    for s in range(2, 11):
        direct, lifted = {}, {}
        visited = set()
        for x in range(1, 2**s, 2):
            values = trajectory(x, s)
            n = sum(v % 2 for v in values[:s])
            positive = bool(values[-1] % 2)
            z = x if positive else x + 2**s
            path = trajectory(z, s)
            odds = [i for i, v in enumerate(path) if v % 2]
            assert len(odds) == n + 1 and odds[-1] == s and odds[0] == 0
            visited.add(tuple(odds[1:-1]))
            # Rational BV function with an endpoint-sensitive jump.
            t = Q(x, 2**s)
            value = (2 * positive - 1) * (t + int(t >= Q(3, 8)))
            direct[n] = direct.get(n, Q(0)) + value / 2**s
            u = Q(z, 2 ** (s + 1))
            a = (2 * u) % 1
            g = (1 if u < Q(1, 2) else -1) * (a + int(a >= Q(3, 8)))
            lifted[n] = lifted.get(n, Q(0)) + g / 2**s
            b = sum(Q(3**i, 2 ** (s - odds[-2 - i])) for i in range(n))
            y = path[-1]
            assert y == Q(3**n * z, 2**s) + b
            residue = b.numerator * pow(b.denominator, -1, 3**n) % 3**n
            representative = residue + (1 - residue % 2) * 3**n
            delta = (Q(representative, 2 * 3**n) - u) % 1
            assert delta == b / (2 * 3**n) <= Q(1, 2 ** (n + 1))
        assert direct == lifted
        assert visited == {
            subset for k in range(s) for subset in combinations(range(1, s), k)
        }


def test_m514_alternating_strips_and_long_gaps():
    for s in range(2, 10):
        for x in range(1, 2**s, 2):
            path = trajectory(x, s)
            positions = [i for i, v in enumerate(path[:s]) if v % 2]
            n, r = len(positions), positions[-1]
            sign = 2 * (path[-1] % 2) - 1
            if s - r > 2 * n:
                assert x * 3**n >= 2 ** (s - 1)
            total = Q(0)
            for j in range(1, 6):
                z = x + j * 2**s
                other = trajectory(z, s)
                assert sum(v % 2 for v in other[:s]) == n
                total += Q(2 * (other[-1] % 2) - 1, z)
            t = Q(x, 2**s)
            assert total == sign * sum((-1) ** j / (j + t) for j in range(1, 6)) / 2**s


def test_m515_boundary_jump_against_direct_enumeration():
    # M504 and M505 with n = 2. The cutoff is the original 2 n^4 3^n.
    n = 2
    cutoff = 2 * n**4 * 3**n
    prev = Q(0)
    for s in range(n, 7):
        current, jump = Q(0), Q(0)
        # Both endpoint cutoffs have become zero beyond this bound.
        for x in range(1, 6 * n**4 * 2**s, 2):
            path = trajectory(x, s)
            odds = [i for i, v in enumerate(path) if v % 2]
            if len(odds) <= n:
                continue
            t = odds[n]
            diff = int(path[t] < cutoff) - int(path[odds[n - 1]] < cutoff)
            current += Q(diff * (1 + int(s == t)), x)
            jump += Q(diff * (2 * int(s == t) - int(s == t + 1)), x)
        assert current - prev == jump
        prev = current
