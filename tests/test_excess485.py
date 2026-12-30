"""Finite checks for marked inverse vertices and the excess-count identity."""

from fractions import Fraction as F
from itertools import product


def thresholds(a, A, h):
    """List the largest admissible position of the root for each counted word."""
    rows = [F(1, A)]
    if h:
        rows.extend(min(F(1), v/2) for v in thresholds(2*a, A, h-1))
        if a % 3 == 2:
            rows.extend(min(F(1), 3*v/2) for v in thresholds((2*a-1)//3, A, h-1))
    return rows


def integrated_excess(row, R, lo, hi):
    # If j vertices have entered at a given position, charge (j-R)_+.
    costs = sorted((max(F(0), min(hi, t)-lo) for t in row), reverse=True)
    return sum((v*(max(0, i+1-R)-max(0, i-R))
                for i, v in enumerate(costs)), F(0))


def tree_excess(A, R, h):
    # For 1 < y <= 3/2 only the O child can be admissible.
    acc = F(0)
    for a in range(3**h):
        if a % 3 == 2:
            desc = thresholds((2*a-1)//3, A, h-1)
            acc += integrated_excess([3*v/2 for v in desc], R, 1, F(3, 2))
    return acc / 3**h


def marked_excess(A, R, h):
    # Split by the depth of the marked node from the external root.
    acc = F(0)
    for l in range(1, h+1):
        for bits in product((0, 1), repeat=l):
            g = [F(1)]
            for bit in bits:
                g.append(g[-1]*(1+2*bit)/2)
            lo, hi = 1/g[-1], 1/max(g[:-1])
            if lo >= hi:
                continue
            depth = h-l
            for a in range(3**depth):
                left, right = [], []
                if depth:
                    left = [v/2 for v in thresholds(2*a, A, depth-1)]
                    if a % 3 == 2:
                        right = [3*v/2 for v in thresholds((2*a-1)//3, A, depth-1)]
                full = [F(1, A)] + left + right
                cost = integrated_excess(full, R, lo, hi)
                cost -= integrated_excess(left, R, lo, hi)
                cost -= integrated_excess(right, R, lo, hi)
                assert cost >= 0
                acc += cost / (3**depth * 2**l)
    return acc


def test_marked_excess_finite_depth():
    for h, A, R in product(range(1, 6), (1, F(3, 2), 2), (0, F(1, 2), 1, 2)):
        assert tree_excess(A, R, h) == marked_excess(A, R, h)


def test_pair_interaction_area():
    def Q(t, x, y):
        return max(0, x+y-t)-max(0, x-t)-max(0, y-t)
    for a, b in product(range(10), repeat=2):
        x, y = F(a, 3), F(b, 2)
        knots = sorted({0, x, y, x+y})
        area = F(0)
        for u, v in zip(knots, knots[1:]):
            for r in (u, v):
                assert 0 <= Q(r, x, y) <= Q(r, x+1, y+2)
            area += (v-u)*(Q(u, x, y)+Q(v, x, y))/2
        assert area == x*y
