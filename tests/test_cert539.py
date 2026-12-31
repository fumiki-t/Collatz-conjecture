"""Exact integer checks for the simple-path reciprocal bound."""
from array import array
from math import comb


def test_prefix_counts():
    bound = [0]*22
    for a in range(22, 513):
        # For increasing j, remove all q satisfying
        # 3**(q+1) + (3/2)**a <= 3 * 2**j.
        tail, q, power = 1 << a, 0, 3
        error = 3**a
        candidates = []
        for j in range(21, a):
            while (power << a) + error <= 3 << (a+j):
                tail -= comb(a, q)
                power *= 3
                q += 1
            candidates.append(bound[j] + 2*tail)
        bound.append(a + min(candidates))
    assert 3*sum(bound[a] << (512-a) for a in range(22, 513)) < 40 << 512
    assert 1000*bound[512] < 1 << 512
    assert 5**5 * 2**3 * 53**5 < 4**5 * 3**3 * 52**5
    # Bound the part of the reciprocal sum beyond 512, including the endpoint.
    from fractions import Fraction as F
    assert (F(1, 1000) + 2*F(514, 1 << 512)
            + 4*53*F(52, 53)**513)/3 < F(1, 100)


def test_small_odd_tails():
    cap, d = 3 << 21, 1 << 20
    costs = array("I", [0])  # Indexed by x//2 on odd positive integers.
    high, at = 0, 1
    for start in range(3, cap, 2):
        x, c = start, 0
        while x >= start:
            c += (d+x-1)//x
            y = 3*x+1
            x = y//(y & -y)
        c += costs[x//2]
        if high < c:
            high, at = c, start
        costs.append(c)
    assert (high, at) == (723388, 993)
    assert 10*high < 7*d
