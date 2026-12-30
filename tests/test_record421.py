"""M421--M425, finite arithmetic checks only, no asymptotic claims."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb


def step(z):
    return (3*z+1)//2 if z % 2 else z//2


def test_record421_even_end_and_leading_doublings():
    # delta = 1/12, A = 2, l(j) = 2j. Integer comparisons at the
    # fractional threshold, including the last stage where L may dominate.
    low = 127
    kinds = set()
    for m in range(7, 11):
        big = 1 << m
        for start in range(big, 3*big):
            path = [start]
            stages = 0
            while path[-1] > low:
                j = path[-1].bit_length()-1
                cut = max(low**12, 2**(11*j))
                assert cut < path[-1]**12
                for _ in range(2*j):
                    path.append(step(path[-1]))
                    if path[-1]**12 <= cut:
                        break
                else:
                    kinds.add('failure')
                    break
                stages += 1
                end = path[-1]
                assert end < min(path[:-1]) and 2*end > low
                if stages >= 2:
                    kinds.add('multiple')
                if end <= low:
                    kinds.add('last')
                t = len(path)-1
                odd = [i for i in range(t) if path[i] % 2]
                if not odd:
                    assert start == end << t
                    kinds.add('empty')
                    continue
                kinds.add('even' if end % 2 == 0 else 'odd')
                if odd[0]:
                    kinds.add('leading')
                v, prev, shift = end, t, F(0)
                for i, pos in enumerate(reversed(odd), 1):
                    gap = prev-pos
                    num = (v << gap)-1
                    assert num % 3 == 0
                    v = num//3
                    s = t-pos
                    shift += F(3**(i-1), 1 << s)
                    assert v == path[pos]
                    assert end == F(3**i*v, 1 << s) + shift
                    assert 3**i < (1 << s) and 3*shift <= i
                    prev = pos
                assert start == v << odd[0]
                assert 2*shift <= end
                # t in j + I_(n,j) from M423, no approximate logarithms.
                a = big*3**len(odd)
                assert a <= end << t <= 6*a
    assert kinds == {'failure', 'multiple', 'last', 'empty', 'even', 'odd', 'leading'}


def words(k, s):
    for cuts in combinations(range(1, s), k-1):
        yield cuts+(s,)


def numerator(cuts):
    return sum(3**i << (cuts[-1]-d) for i, d in enumerate(cuts))


def test_record422_fixed_sum_separation_and_spacing():
    for s in range(1, 14):
        for k in range(1, min(7, s)+1):
            nums = [numerator(cuts) for cuts in words(k, s)]
            assert len(set(nums)) == comb(s-1, k-1)
            for l in (k, k+1):
                mod = 3**l
                for cap in (1, 2, 5):
                    counts = defaultdict(int)
                    for v in nums:
                        if v <= cap << s:
                            counts[v % mod] += 1
                    for count in counts.values():
                        assert (count-1)*mod <= cap << s


def geom(k, s):
    if not k:
        return F(int(s == 0))
    return F(comb(s-1, k-1), 1 << s) if s >= k else F(0)


def test_record423_diagonal_and_convolution():
    # Compare formula (5) with direct enumeration. The finite toy
    # constraints use beta=7/4, intercept 2 and early cut J=2.
    nmax, smax = 7, 14
    for y in (4, 5, 8, 14, 17, 26, 38):
        f = [[F(0)]*(smax+1) for _ in range(nmax+1)]
        for k in range(1, nmax+1):
            for s in range(k, smax+1):
                for cuts in words(k, s):
                    if any(4*d < 7*i-8 for i, d in enumerate(cuts, 1)):
                        continue
                    if any(numerator(cuts[:i]) > 2 << cuts[i-1]
                           for i in range(1, min(k, 2)+1)):
                        continue
                    if ((y << s)-numerator(cuts)) % (3**k) == 0:
                        f[k][s] += F(3**k, 1 << s)
        initial = 2
        diff = {initial: f[initial]}
        for i in range(initial+1, nmax+1):
            diff[i] = [f[i][s]-sum(f[i-1][d]*geom(1, s-d) for d in range(s))
                       for s in range(smax+1)]
        for k in range(initial, nmax+1):
            for s in range(smax+1):
                assert f[k][s] == sum(
                    diff[i][d]*geom(k-i, s-d)
                    for i in range(initial, k+1) for d in range(s+1))
        for m in (2, 5, 7):
            for j in (0, 1, 3):
                big = 1 << m

                def inside(k, s):
                    a = big*3**k
                    return a <= y << (s+j) <= 6*a

                lhs = sum(f[k][s] for k in range(initial, nmax+1)
                          for s in range(smax+1) if inside(k, s))
                rhs = F(0)
                for i in range(initial, nmax+1):
                    for d, weight in enumerate(diff[i]):
                        if weight:
                            rhs += weight*sum(
                                geom(r, h) for r in range(nmax-i+1)
                                for h in range(smax-d+1) if inside(i+r, d+h))
                assert lhs == rhs
                for s in range(smax+1):
                    assert sum(inside(k, s) for k in range(nmax+1)) <= 2


def test_record424_and_425_exponents():
    # 19/12 < alpha < 233/147. Therefore p > 147/233 > 1/2.
    assert 2**19 < 3**12 and 3**147 < 2**233
    # H_2(147/233) < 19/20, by clearing logarithms.
    assert 233**(233*20) < 2**(233*19)*147**(147*20)*86**(86*20)
    # log2(p/(1-p))/alpha < 1/2 follows from 3(alpha-1)^2 > 1.
    assert 3*F(7, 12)**2 > 1
    delta = F(1, 10**6)
    assert (F(39, 40)-F(19, 20))/2520 - delta/2 > 9*delta
    assert (F(233, 147)-1)*(1+F(1, 2520)) < 1-delta
    # Late-time inequalities in M425.
    amin = 2/(2-F(19, 12))
    amax = 2/(2-F(233, 147))
    assert amin-3 >= F(9, 5)
    assert 6-amax-F(1, 2) > F(1, 4)
    # sqrt(2)-1 > 2/5. Thus M422's long and M423's short
    # geometric tail comparisons are exponentially decreasing.
    assert F(7, 5)**2 < 2
    assert 3*F(5, 2) < 2**10 and (3*F(5, 2))**2 < 2**13
