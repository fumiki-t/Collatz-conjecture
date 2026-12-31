"""Exact finite regression for M724–728, not an asymptotic verifier."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def lift(word):
    x = 1
    for j, bit in enumerate(word):
        y = x
        for _ in range(j):
            y = step(y)
        if y % 2 != int(bit):
            x += 1 << j
    y = x
    for bit in word:
        assert y % 2 == int(bit)
        y = step(y)
    return x


def test_overlap_reduction_and_shift_average():
    n = 5
    intervals = list(combinations(range(n+1), 2))
    for size in range(1, 6):
        for family in combinations(intervals, size):
            cover = {i for a, b in family for i in range(a, b)}
            keep = list(family)
            for a, b in family:
                rest = [item for item in keep if item != (a, b)]
                if cover == {i for u, v in rest for i in range(u, v)}:
                    keep = rest
            count = [sum(a <= i < b for a, b in keep) for i in range(n)]
            assert max(count) <= 2
            assert sum(count) <= 2*len(cover)
            starts = [max(a, keep[j-1][1] if j else a)
                      for j, (a, b) in enumerate(keep)]
            cut_edges = [i for j, (_, b) in enumerate(keep)
                         for i in range(starts[j], b)]
            assert cut_edges == sorted(cover)
            assert all(s < b for s, (_, b) in zip(starts, keep))
            for k in range(1, 7):
                charged = [j for offset in range(1, k+1)
                           for j in range(offset, len(keep), k)]
                assert sorted(charged) == list(range(1, len(keep)))


def test_single_edge_counterexample():
    for m in list(range(3, 90)) + [220, 1000]:
        n = (7*m)//5
        y = 2**m-1
        assert n > m
        for _ in range(m):
            assert y % 2
            y = step(y)
        assert y == 3**m-1
        assert y >= (2**m-1) << (n-m)
        for _ in range(n-m):
            y = step(y)
            assert y >= 2**m-1


def sample():
    a, b = "11101", "1100"
    words = {a, b}
    words.update(a*i+b*j for i, j in product(range(1, 6), repeat=2))
    words.update("".join(w) for k in range(1, 6)
                 for w in product(("110", "111"), repeat=k))
    xs = {lift(w) for w in words}
    xs.update(2**m-1 for m in range(1, 30))
    xs.update(8**m-5 for m in range(1, 30))
    return xs | set(range(1, 500, 2))


def odd_path(x):
    while x % 2 == 0:
        x //= 2
    ys = [x]
    vs = []
    while x != 1 and len(vs) < 60:
        z = 3*x+1
        d = (z & -z).bit_length()-1
        x = z >> d
        if x in ys:
            break
        vs.append(d)
        ys.append(x)
    return ys, vs


def test_suffix_gain_and_affine_correction():
    for x in sample():
        ys, vs = odd_path(x)
        n = len(vs)
        assert sum(vs) <= 2*n+ys[0].bit_length()-1
        for j in range(1, n+1, 5):
            suffix = F(1)
            maximum = suffix
            asc = 0
            correct = F(1)
            for i in range(j-1, -1, -1):
                d = vs[i]
                for _ in range(d-1):
                    suffix /= 2
                    maximum = max(maximum, suffix)
                suffix *= F(3, 2)
                maximum = max(maximum, suffix)
                asc += (d == 1)
                correct *= F(3*ys[i]+1, 3*ys[i])
                assert maximum <= F(3, 2)**asc
                assert maximum <= F(ys[j], min(ys[i:j+1]))
                assert suffix*correct*ys[i] == ys[j]


def packing(y, both):
    # Optimal disjoint intervals, including endpoints.
    dp = [0]
    for j, z in enumerate(y):
        dp.append(max([dp[-1]]+[dp[i]+1 for i in range(j)
                                if z > 2*y[i] or (both and y[i] > 2*z)]))
    return dp[-1]


def test_disjoint_falls_and_greedy_upcrossings():
    falls = 0
    for x in sample():
        y, v = odd_path(x)
        lo = y[0]
        cuts = 0
        last = 0
        drops = F(1)
        for j in range(1, len(y)+1):
            if j < len(y) and y[j] <= 2*lo:
                lo = min(lo, y[j])
                continue
            drops *= F(y[last], lo)
            for a in range(last, j):
                m = min(y[last:a+1])
                for b in range(a+1, j):
                    if y[a] > 2*y[b]:
                        falls += 1
                        assert F(m, min(y[last:b+1])) >= F(y[a], 2*y[b])
                        assert 2**sum(v[a:b]) > 2*3**(b-a)
            if j+1 >= len(y):
                cuts += j < len(y)
                break
            cuts += 1
            last = j+1
            lo = y[last]
        assert cuts == packing(y, False) <= packing(y, True)
        assert drops <= y[0]*8**cuts
        assert max(y) <= 2*y[0]*8**cuts
    assert falls > 100


def test_approximation_separation():
    for a, q in [(3, 2), (8, 5), (19, 12), (65, 41), (84, 53), (485, 306)]:
        assert gcd(a, q) == 1
        assert 2**(a*q-1) < 3**(q*q) < 2**(a*q+1)
        for t in range(1, q//2+1):
            k = (3**t).bit_length()-1
            assert 2**(2*q*k+1) <= 3**(2*q*t) <= 2**(2*q*(k+1)-1)
