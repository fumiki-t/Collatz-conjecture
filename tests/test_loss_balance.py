"""M325–M327. Finite rational identities, no certification of any limit."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def loss(x):
    return Q(x % 2, 3*x + 1)


@lru_cache(None)
def scaled_g(n, y):
    """The integer 2**n g_n(y)."""
    if n == 0:
        return 1
    return scaled_g(n-1, 2*y) + (3*scaled_g(n-1, (2*y-1)//3) if y % 3 == 2 else 0)


def returns(y, n):
    z = y
    for _ in range(n):
        z = step(z)
        if z == y:
            return True
    return False


def test_weighted_tree_by_forward_counts():
    first = []
    for n in range(1, 12):
        raw = defaultdict(int)
        for x in range(1, n*2**n+1):
            y, q = x, 0
            for _ in range(n):
                q += y % 2
                y = step(y)
            if y <= n:
                raw[y] += 3**q
        assert all(raw[y] == scaled_g(n, y) for y in range(1, n+1))
        first.append(sum(loss(y)*raw[y]/(2**n*y) for y in range(1, n+1)
                         if y == 1 or not returns(y, n)))
    assert first[:3] == [Q(1, 8), Q(1, 4), Q(31, 240)]
    assert first[0] < Q(5, 36) < Q(1, 6) < first[1] and first[2] < Q(5, 36)


def test_survival_and_absolute_loss():
    for l in range(9):
        level = {x: Q(3*(x % 3 == 2)-1, 2*x) for x in range(2**l, 2**(l+1))}
        direct = defaultdict(Q)
        removed, projected = Q(0), Q(0)
        for x, w in level.items():
            y, k, odds = x, Q(1), 0
            for _ in range(17):
                k *= 1-loss(y)
                odds += y % 2
                y = step(y)
            assert k == Q(x*3**odds, 2**17*y)
            direct[y] += w*k
            removed += w*(1-k)
        for _ in range(17):
            new = defaultdict(Q)
            for x, w in level.items():
                projected += w*loss(x)
                new[step(x)] += w*(1-loss(x))
            level = new
        assert direct == level
        assert removed == projected


def test_flux_at_finite_depth_with_correction():
    for n in range(9):
        def h(x):
            return Q(scaled_g(n, x), x*2**n)

        for upper in range(1, 62):
            cut = (2*upper-1)//3
            even = sum(h(x) for x in range(upper+1, 2*upper+1) if x % 2 == 0)
            odd = sum(h(x) for x in range(cut+1, upper+1) if x % 2)
            consumed = sum(loss(x)*h(x) for x in range(1, cut+1))
            change = sum(Q(scaled_g(n+1, x), x*2**(n+1))-h(x)
                         for x in range(1, upper+1))
            assert even-odd == consumed+change
