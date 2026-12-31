"""Exact finite checks for M731–734, independent of the wide-band tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def bounds(n, z, ratio):
    # z denotes 2^(phase). b and b+H are the allowed limits on V.
    lo, hi = [], []
    for i in range(n+1):
        t = 3**i / z
        lo.append(((t.numerator-1)//t.denominator).bit_length())
        u = t*ratio
        hi.append((u.numerator//u.denominator).bit_length()-1)
    return lo, hi


def counts(n, z, ratio, sides):
    lo, hi = bounds(n, z, ratio)
    dp = Counter({(0, 0): 1})
    for i in range(1, n+1):
        new = Counter()
        rise = lo[i]-lo[i-1]-1
        for (a, e), mult in dp.items():
            for b in range(max(0 if sides == 1 else -i, a-rise), lo[n]-lo[i]-(n-i)+1):
                new[b, e+int(b < 0 or b > hi[i]-lo[i])] += mult
        dp = new
    return Counter({e: v for (u, e), v in dp.items() if u == 0})


def test_loops_by_direct_strict_partial_sums():
    for z in (F(1), F(3, 2), F(7, 4)):
        for ratio in (F(2), F(11, 4), F(4), F(16, 3), F(7)):
            for n in range(1, 9):
                lo, hi = bounds(n, z, ratio)
                below, both = Counter(), Counter()
                for middle in combinations(range(1, lo[n]), n-1):
                    v = [0, *middle, lo[n]]
                    t = [z*2**b/3**i for i, b in enumerate(v)]
                    out = sum(not 1 <= value <= ratio for value in t)
                    both[out] += 1
                    if min(t) >= 1:
                        below[out] += 1
                    clipped = [min(max(b, l), h) for b, l, h in zip(v, lo, hi)]
                    assert all(b > a for a, b in zip(clipped, clipped[1:]))
                assert below == counts(n, z, ratio, 1)
                assert both == counts(n, z, ratio, 2)
                assert sum(both.values()) == comb(lo[n]-1, n-1)


def test_affine_separation_and_all_lifts():
    for n in range(1, 8):
        modulus = 3**n
        last = (3**n).bit_length()
        codes = set()
        residues = Counter()
        for v in combinations(range(1, last), n-1):
            steps = (*v, last)
            code = sum(3**i << (last-b) for i, b in enumerate(steps))
            assert code not in codes
            codes.add(code)
            r = code*pow(2, -last, modulus) % modulus
            residues[r] += 1
            y = r if r % 2 else r+modulus
            for extra in (0, 1, 3):
                units = 0
                for j in range(3**extra):
                    endpoint = y+2*j*modulus
                    t = endpoint
                    a = 0
                    for b in steps:
                        t, rem = divmod((t << (b-a))-1, 3)
                        assert rem == 0 and t > 0 and t % 2 == 1
                        a = b
                    assert modulus*t == (endpoint << last)-code
                    units += t % 3 != 0
                if extra:
                    assert units == 2*3**(extra-1)
        assert max(residues.values()) <= 1+(max(codes)-min(codes))//modulus


def test_queue_bounds_and_incompatible_forced_choices():
    for z in (F(6, 5), F(13, 10), F(7, 4)):
        for n in range(7, 32):
            lo, hi = bounds(n, z, F(2))
            assert lo == hi
            bits = [b-a-1 for a, b in zip(lo, lo[1:])]
            m = sum(bits)
            pair = sum(a*b for a, b in zip(bits, bits[1:]))
            single = m-2*pair
            assert single >= 0 and m >= 3
            one = counts(n, z, F(2), 1)
            for e in range(n+1):
                assert one[e] <= comb(m+e-1, e)
                if e <= n-6:
                    assert one[e]*(m-2) >= comb(m+e-3, e)
            two = counts(n, z, F(2), 2)
            for x in (F(23, 500), F(1, 2), F(8, 9)):
                s = sum(k*x**e for e, k in two.items())
                assert s*(1-x)**(2*m) <= (1-x*x)**single*((1-x)**2*(1+2*x))**pair


def test_strict_band_threshold():
    # ln t via positive power series after factoring out powers of two.
    def ln(t):
        assert 1 <= t <= 2
        u = (t-1)/(t+1)
        v = 2*sum(u**j/j for j in range(1, 26, 2))
        return v, v+2*u**27/(27*(1-u*u))

    a, b = ln(F(2))

    def log2(t):
        s = 0
        while t < 1:
            t *= 2
            s -= 1
        while t >= 2:
            t /= 2
            s += 1
        l, h = ln(t)
        return l/b+s, h/a+s

    low, high = log2(F(3))
    x = F(23, 500)
    gain = (5-3*low)*log2((1+x)/(1-x))[1]
    gain += (2*high-3)*log2((1+2*x)/(1-x)**2)[1]
    assert (gain-F(5319, 100000)*log2(x)[0])/low < F(197799, 1000000)
    assert F(100002, 100000)*F(1978, 10000)*F(5054324, 1000000) < 1
