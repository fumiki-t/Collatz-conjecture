"""Exact finite regressions for M133–M139, not an asymptotic certificate."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd


def trace(x, n):
    w = []
    for _ in range(n):
        w.append(x % 2)
        x = (x + (2*x+1)*(x % 2)) // 2
    return tuple(w), x


def inverse(w):
    x = 0
    for i, bit in enumerate(reversed(w), 1):
        x = (2*x-bit)*pow(1+2*bit, -1, 2**i) % (2**i)
    return x


def affine(w):
    a, b = 1, 0
    for j, bit in enumerate(w):
        a, b = (1+2*bit)*a, (1+2*bit)*b + (bit << j)
    return a, b


def test_m133_frequency_margins():
    assert 4108**64 < 4096**64 * F(5, 4)
    assert F(5, 4)**32 * 2**3 < 2**16
    assert 3**2 > 2**3 and 3**5 < 2**8
    assert 2**3 + 2**45 < 3**64 // 4
    assert 37+1+128//2 < 128
    assert F(3, 5) < F(5, 8)


def test_odd_remainder_and_translation():
    for n in range(3, 10):
        for d in (1, 5, 3**5, (1 << (n+4))-3):
            for a in (1, 19):
                data = Counter()
                ref = Counter()
                for i in range(2**n):
                    path, _ = trace(a+d*i, n+3)
                    w = path[:n]
                    sums = tuple(sum(w[t:t+2]) for t in range(0, n, 2))
                    data[sums, path[n:]] += 1
                for w in product(range(2), repeat=n):
                    sums = tuple(sum(w[t:t+2]) for t in range(0, n, 2))
                    for v in product(range(2), repeat=3):
                        idx = (inverse(w+v)-a)*pow(d, -1, 2**(n+3)) % 2**(n+3)
                        if idx < 2**n:
                            ref[sums, v] += 1
                assert ref == data
                assert all(sum(data[s, u] for u in product(range(2), repeat=3))
                           == 2**s[:n//2].count(1) for s, _ in data)


def records(w, d, h, k, j, length):
    n = len(w)
    N = n - n % 2
    out = []
    for t in range(N-j, N-j+length+1, 2):
        mod = 2**(n+k-t)
        z = (h*pow(d*3**(sum(w[:t])+1), -1, mod)+mod//2) % mod-mod//2
        if out:
            u = 3**sum(w[t-2:t])*z-out[-1]
            assert u % mod == 0
            out[-1] = u//mod
        out.append(z)
    return tuple(out[:-1])


def test_first_failure_both_parities():
    # k=5 is used only for the local congruence test, with 128*k-bit windows.
    k, N = 5, 800
    for tail in ((), (1,)):
        w = (1, 0, 1, 1, 0, 0, 1, 0)*100 + tail
        for s in (702, 703, N+10):
            d = ((1+2**s)*pow(3, -1, 2**(N+20))) % 2**(N+20)
            d = d*pow(3, -sum(w[:N]), 2**(N+20)) % 2**(N+20)
            def unique(j):
                return len({records(w, d, h, k, j, 128*k)
                            for h in range(-4, 5)}) == 9
            assert not unique(640)
            j = s+2-s%2
            if j <= N:
                assert unique(j)
            else:
                assert not unique(N)


def test_first_height_crossing_with_perfect_congruence():
    N, k = 1200, 5
    w = (1,)*560 + (1, 0, 1, 0, 1, 1, 0, 1)*80
    d = pow(3, -1-sum(w), 2**(N+k))
    j = next(l for l in range(640, N+1, 2)
             if 3**sum(w[-l:]) > 2**(l+6*k))
    assert j > 640 and sum(w[N-j:N-j+640]) >= 320
    assert len({records(w, d, h, k, j, 640) for h in range(-4, 5)}) == 9


def test_m135_stopped_change_of_measure():
    # Rational stand-in for cosine attenuation. Compare normalized laws.
    # The tilt is based on the observed prefix of each pair sequence.
    n, L = 6, 2
    old = [F(1, 9), F(4, 9), F(4, 9)]
    new = [F(1, 7), F(2, 7), F(4, 7)]
    norm = F(7, 9)
    left, right, enlarged = F(0), F(0), F(0)
    for seq in product(range(3), repeat=n):
        m = q = mixes = 0
        base = tilted = F(1)
        for i, j in enumerate(seq):
            use = (q+i) % 3 != 1 and m < L
            base *= old[j]
            tilted *= new[j] if use else old[j]
            m += use
            mixes += use and j == 1
            q += j
        if q == 7:
            right += tilted
            if m == L:
                left += base/2**mixes
        if abs(q-7) <= 2*L:
            enlarged += base
    assert 0 < left <= norm**L*right <= norm**L*enlarged


def test_m136_small_ratio_packing_and_reduction():
    N, k = 100, 3
    for d in (1, pow(3, -91, 2**N), pow(3, -205, 2**N)):
        exps = []
        for q in range(240):
            for b in range(1, 2**k+1):
                a = (b*pow(d*3**(q+1), -1, 2**N) + 2**(N-1)) % 2**N-2**(N-1)
                if 0 < abs(a) <= 2**12 and gcd(a, b) == 1:
                    exps.append((q, a, b))
        assert exps
        for i, a, b in exps:
            for j, u, v in exps:
                if 0 < j-i <= N//4:
                    assert 3**(j-i)*u*b == a*v
                    assert 3**(j-i) <= 2**(12+k)


def test_m137_suffix_rotations_and_ceiling():
    for n in range(1, 12):
        for w in product(range(2), repeat=n):
            q = sum(w)
            ratios = [F(3**sum(w[-j:]), 2**j) for j in range(1, n+1)]
            assert F(affine(w)[1], 2**n) == sum(
                r/3 for r, bit in zip(ratios, reversed(w)) if bit)
            count = 0
            balanced = 0
            for i in range(n):
                z = w[i:]+w[:i]
                count += all(3**sum(z[-j:]) <= 2**j for j in range(1, n+1))
                balanced += all(n*sum(z[-j:]) <= j*q for j in range(1, n+1))
            assert balanced and 3**q*2**count >= 2**n


def test_bucket_assignment_and_sign_tampering():
    n, r, q = 12, 5, 6
    words = [w for w in product(range(2), repeat=n) if sum(w) == q]
    bins = Counter((-affine(w)[1]) // (1 << n) for w in words)
    assert sum(bins.values()) == comb(n, q)
    A = bins.most_common(1)[0][0] << n
    mod = 2**(n+r)
    d = pow(3, mod//4-q, mod)
    for v in product(range(2), repeat=r):
        a = ((inverse(v) << n)+A)*pow(3, -q, mod) % mod + mod
        bad = ((inverse(v) << n)-A)*pow(3, -q, mod) % mod + mod
        idx = set()
        for w in words:
            i = -affine(w)[1]-A
            if 0 <= i < 2**n:
                idx.add(i)
                assert trace(a+d*i, n+r)[0] == w+v
                assert trace(bad+d*i, n+r)[0] != w+v
        assert len(idx) == bins[A >> n]


def test_m138_fixed_source_adversarial_prefixes():
    seeds = {2**m-1 for m in range(1, 45)} | {8**m-5 for m in range(1, 23)}
    strings = ['11101'*r+'1100'*s for r in range(7) for s in range(7)]
    strings += [''.join(t) for j in range(1, 7)
                for t in product(('110', '111'), repeat=j)]
    for s in strings:
        w = tuple(map(int, s))
        seeds.add(inverse(w)+2**len(w))
    for x in seeds:
        counts = []
        for t in range(36):
            w, y = trace(x, t)
            if y & 1:
                counts.append(sum(w))
            for i in (1, 7, 15):
                assert trace(x+(i << t), t) == (w, y+3**sum(w)*i)
        assert counts == list(range(len(counts)))
