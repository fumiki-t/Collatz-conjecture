"""Exact identities and small arithmetic models for M747–750 only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product


def power(i, j):
    return F(2)**i * F(3)**j


def valuation(n):
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def odd_path(x, n):
    ys, vs = [x], [0]
    for _ in range(n):
        a = 3*ys[-1]+1
        v = valuation(a)
        ys.append(a >> v)
        vs.append(vs[-1]+v)
    return ys, vs


def evaluate(poly):
    return sum(c * power(i, j) for (i, j), c in poly.items())


def test_shifted_difference_endpoints():
    negative = empty = nonempty = 0
    for x in list(range(1, 501, 2)) + [2**i-1 for i in range(10, 46, 3)] + [
            8**m-5 for m in range(1, 11)]:
        y, v = odd_path(x, 42)
        for q, a in [(1, 2), (2, 3), (5, 8), (12, 19), (17, 27)]:
            z = power(v[q]-a, 0)*y[q]-x
            s = defaultdict(int)
            for i in range(21):
                s[v[i+q]-a, -i-1] += 1
                s[v[i], -i-1] -= 1
            lhs = z+evaluate(s)
            rhs = y[21+q]*power(v[21+q]-a, -21)-y[21]*power(v[21], -21)
            assert lhs == rhs
            if lhs:
                assert valuation(lhs.numerator)-valuation(lhs.denominator) >= min(
                    v[21+q]-a, v[21])
            negative += v[q] < a
            empty += not any(s.values())
            nonempty += any(s.values())
    assert min(negative, empty, nonempty) > 0


def test_merge_clear_and_remove():
    # All four sign choices, including cancellation and negative X exponents.
    collisions = removed = 0
    for u, v in product(range(-5, 6), repeat=2):
        points = [(i, -i//2, 1-2*(i % 2), i % 3 != 0) for i in range(-2, 9)]
        original = sum(c*power(i, j) for i, j, c, _ in points)
        z = F(5, 4)
        d = 2**max(0, -u)*3**max(0, -v)
        new = defaultdict(int)
        for i, j, c, move in points:
            if move:
                i, j, c = i-u, j-v, c*power(u, v)
            assert F(c*d).denominator == 1
            collisions += (i, j) in new
            new[i, j] += int(c*d)
        fresh = d*z
        for key in list(new):
            if key[0] <= 0:
                fresh += new.pop(key)*power(*key)
                removed += 1
        assert fresh+evaluate(new) == d*(z+original)
    assert removed and collisions
    # Equal 2-adic orders in different strips can destroy injectivity.
    assert evaluate({(2, -1): 3, (2, 0): -1}) == 0


def det(matrix):
    n = len(matrix)
    result = 0
    for p in permutations(range(n)):
        prod = 1
        for i in range(n):
            prod *= matrix[i][p[i]]
            for j in range(i):
                if p[j] > p[i]:
                    prod = -prod
        result += prod
    return result


def test_polynomial_valued_hankel_minors():
    from itertools import combinations
    for u in [[2+3*i+(-1)**i for i in range(23)],
              [3*2**i-5*(-1)**i+2 for i in range(23)]]:
        s = [u[i:i+3] for i in range(3)]
        z = det(s)
        assert z
        for gap in range(1, 19):
            sj = [u[gap+i:gap+i+3] for i in range(3)]
            mat = [[F(det(s[:j]+[row]+s[j+1:]), z) for j in range(3)]
                   for row in sj]
            for a, b in product(combinations(range(3), 2), repeat=2):
                m = s.copy()
                for i, j in zip(a, b):
                    m[j] = sj[i]
                assert det([[mat[i][j] for j in b] for i in a]) == F(det(m), z)


def test_cancellation_in_specialization():
    # F=1-X Y^-2, U=X(Y-1). The root at t=1 disappears exactly once.
    for n in range(5, 51):
        a = [0]*(7*n)
        for i in range(n, len(a)):
            a[i] = (i == n+1)-(i == n)+a[i-n+2]
        assert a[n:n+n-2] == [-1, 1]+[0]*(n-4)
        for j in range(n+1, len(a)):
            assert sum(a[j-(n-3):j+1]) == 0
