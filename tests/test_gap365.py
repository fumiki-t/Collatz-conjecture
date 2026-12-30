"""Finite lemmas for M365–369.  No inference about all orbits."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import runpy

# d=2,...,150. Units of 10^(-7). The correction for d=1 is exact.
CERTIFICATE = (
    -10000000, -10000000, 0, -10000000, 10000000, -10000000, 0, 0,
    10000000, -10000000, 0, -9121542, 9121542, 10000000, 0, -10000000,
    0, -6700802, 0, 6700802, 10000000, -9374149, -625851, 743988,
    8377553, 878458, 0, -7800074, -11273386, -1457011, 0, 2750780,
    7779691, 10000000, 0, -625851, 4399002, 2049193, 0, -6993070,
    -8829274, -878458, -4355292, 0, 4607899, 0, -153715, 162921,
    -2286139, 2920259, 0, -393566, 1252512, 4239226, -592314, 3153466,
    6824077, -1605108, 0, 0, -1201555, 0, 615666, 0,
    -2750780, 686446, -1519502, 6031493, -6587770, 2175424, 625851, 2756209,
    2765697, 3172905, 883816, -1817921, -1305205, -306793, 74508, -2130970,
    3356420, -3353357, 0, 3291938, -3299198, 0, 743019, -2871384,
    3423024, 195774, 0, 2322125, -1877750, -73359, 211842, 0,
    0, 0, -493091, -878458, -699950, 0, 0, -2064622,
    0, -2692566, 0, 562446, -2965840, -2139846, 407088, 0,
    -2408603, 967532, -4874920, 0, 0, -2654533, 0, 0,
    -4983704, 3806517, -190500, -357368, 2620310, -2671422, -2865598, 4177657,
    -768422, -2284494, 0, 895192, 0, -2618497, 373365, -4001412,
    -1265243, -1860841, 0, 1449936, 0, 0, -7227061, 4005512,
    0, 380069, -2139846, -7706253, 0,
)


def log_bounds(x):
    """Enclose log2(x) for integer x>=1 by atanh, with rational endpoints."""
    def ln(v):
        t = (v - 1) / (v + 1)
        a = 2 * sum(t**j / j for j in range(1, 20, 2))
        return a, a + 2 * t**21 / (21 * (1 - t*t))
    k = x.bit_length() - 1
    l, u = ln(F(x, 2**k))
    a, b = ln(F(2))
    return k + l/b, k + u/a


def check_lcm_certificate(CERTIFICATE):
    assert len(CERTIFICATE) == 149
    a = {i: F(v, 10**7) for i, v in enumerate(CERTIFICATE, 2)}
    a[1] = -sum(v / i for i, v in a.items())
    assert sum(v / i for i, v in a.items()) == 0
    assert sum(v for v in a.values() if v > 0) < 18
    for n in range(1, 2001):
        assert sum((n//i) * v for i, v in a.items()) >= F(99999, 100000)
    C = sum(-v / i * log_bounds(i)[int(v < 0)] for i, v in a.items())
    assert C < F(1495, 1000)
    assert (F(1495, 1000) + F(19*1544, 2001*1000)) / F(99999, 100000) < F(151, 100)
    gain = 69 * F(1544-1511, 1000)
    assert 1 + (481 - gain)/(F(519, 10) + gain) < F(99, 10)


def test_entropy_and_separation():
    lo, hi = log_bounds(3)
    assert F('1.58496') < lo < hi < F('1.585')
    for h, p, c in [(8, F(4, 5), 255), (10, F(5, 6), 271)]:
        z = sum(p**(i*i) for i in range(-h//2, h//2+1))
        assert z**100 < 2**c * p**(25*h)
    for h, u, e, d, b in [
        (10, F('0.08'), F(1,128), F('.41504'), F('2.71')),
        (10, F('0.075'), F('.003'), F('.41504'), F('2.71')),
        (8, F('.085'), F('.001'), F('.41504'), F('2.55')),
        (8, F('.10'), F('.001'), F('.49024'), F('2.55')),
    ]:
        assert h*(u-e)*lo > b*d
        assert F('9.9')*u + (h-1)*e < 1
        assert u > F('8.9')*e


def test_carry_reset():
    # For each interval of initial phases where the next 8 symbols are fixed,
    # exact integer propagation from zero using the largest allowed active set.
    for h, num, off in [(8, 6, -2), (10, 1, 0)]:
        lo, hi = log_bounds(3)
        # Boundaries include all discontinuities at both limiting rotations.
        # Verify that the same ordering holds throughout this enclosure.
        def endpoints(th):
            d = num*th + off
            return {(i, b, k): k + t - i*th
                    for i in range(8)
                    for b, t in enumerate([F(0), d, F('.52'), F('.57'), F(1)])
                    for k in range(5)}
        left, right = endpoints(2-hi), endpoints(2-lo)
        keys = sorted(left, key=left.get)
        for a, b in zip(keys, keys[1:]):
            assert (left[a] == left[b]) == (right[a] == right[b])
            assert right[a] <= right[b]
        th = 2 - lo
        d = num*th + off
        cuts = sorted({x for x in right.values() if 0 <= x <= d})
        for x in cuts + [(a+b)/2 for a,b in zip(cuts,cuts[1:])]:
            states = {0}
            for i in range(8):
                t = (x + i*th) % 1
                opts = range(-h,h+1) if t < d else [0]
                if i == 0:
                    opts = [v for v in opts if v]
                vals = {(2 if t < th else 4)*v + s for v,s in product(states,opts)}
                states = {v//3 for v in vals if v and v % 3 == 0}
                if F('.52') < t < F('.57'):
                    # Reject only if a nonzero prefix could actually continue.
                    ext = states.copy()
                    for k in range(i+1,8):
                        phase = (x+k*th) % 1
                        opts2 = range(-h,h+1) if phase < d else [0]
                        vs = {(2 if phase < th else 4)*v + s for v,s in product(ext,opts2)}
                        ext = {v//3 for v in vs if v % 3 == 0}
                    assert not ext
            assert not states


def test_gap_mod_prime():
    # Check the gap commutator and the modular power identity independently.
    for m in range(1, 64, 2):
        y, v, w, z = m, 0, [], []
        for i in range(44):
            w.append(2**v)
            z.append(y*2**v)
            y = 3*y + 1
            while y%2 == 0:
                y //= 2
                v += 1
        for s in (1,2,3,7):
            g = [z[i+s]-3**s*z[i] for i in range(len(z)-s)]
            assert g == [sum(3**(s-j-1)*w[i+j] for j in range(s)) for i in range(len(g))]
            for p in (3,5,7,11):
                b = pow(8,-1,p)
                lhs = sum(comb(p,j)*(-b)**j*g[2*j] for j in range(p+1))
                assert (lhs-g[0]+b*g[2*p]) % p == 0


def test_small_counterexamples_and_short_runs():
    # With coefficient endpoints and the true values kept separately.
    k = F(1024,243)
    assert 3*F(2048,729)/2 == k
    for x in range(2, 20001):
        n = 1
        while (n+1)**10 <= x:
            n += 1
        y = x
        ratio = F(1)
        peak = ratio
        for j in range(2*n):
            ratio *= F(3 if y%2 else 1,2)
            y = (3*y+1)//2 if y%2 else y//2
            assert y >= ratio*x
            if ratio < 1:
                assert y < x
                break
            peak = max(peak,ratio)
        if x == 3:
            assert ratio == F(9,4) and peak < k-1
        if x == 15:
            assert peak == F(9,4)
    assert F(3,2)**4 > k


def test_scales_and_density():
    lo, hi = log_bounds(3)
    # Entropy of Bin(4, 1/2) is 3 - (6/16) log2(6)
    assert 3 - F(6, 16)*(1+lo) < F('2.04')
    assert 4*F('.189')*lo > F('2.04')*(hi-1)
    assert F('.19') + F('.003') - 1 < -F('.806')
    for u, M, v, lower in [
        (F('.19'), F('8.9')/F('.806'), F('.806'), F('.410')),
        (F('.464'), F('9.9'), 1-F('.464'), F('.036')),
    ]:
        D = (1-1/(u*M))/(1-1/(v*M))
        assert 0 < u < v and (1-D)*M == 1/u - D/v
        assert 1-D > lower
    assert F('.464') < F('.465') < F('.530') < 1-F('.464')
    assert F('.530') < F('.806')
    # For h=4: the allowed initial output and the forced reset.
    for a in (-4, -3, -2, -1, 1, 2, 3, 4):
        if a % 3 == 0:
            vals = {4*(a//3)+b for b in range(-4,5)}
            assert {y for y in vals if y % 9 == 0} == {0}


def test_lcm_certificate():
    check_lcm_certificate(CERTIFICATE)
    verify = runpy.run_path(str(Path(__file__).resolve().parents[1] /
        'research/notes/phase-gaps-20261230/verify_lcm.py'))['verify']
    assert verify(CERTIFICATE)
    for bad in (CERTIFICATE[1:], (0,)*149, (10**9,) + CERTIFICATE[1:],
                (-10**9,) + CERTIFICATE[1:], CERTIFICATE[::-1]):
        assert not verify(bad)
