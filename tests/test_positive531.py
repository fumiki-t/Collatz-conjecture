"""Exact checks for the positive off-centre row. No infinite limit is assumed."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def shortcut(x):
    return (3*x+1)//2 if x % 2 else x//2


def forward(s, cap):
    out = Counter()
    for x in range(1, cap, 2):
        y, n = x, 0
        for _ in range(s):
            n += y % 2
            y = shortcut(y)
        if 3 <= y <= 40:
            out[n, y] += F(1, x)
            assert (y % 4 == 3) == (y % 2 and shortcut(y) % 2)
    return out


def inverse(s, cap):
    out = Counter()
    for z in range(3, 41):
        for d in range(1, s+1):
            y, r = divmod((z << d)-1, 3)
            if r:
                continue
            if d == s:
                if y < cap:
                    out[1, z] += F(1, y)
                continue
            # Enumerate all earlier odd times, then reconstruct their preimages.
            for n in range(2, s-d+2):
                for cuts in combinations(range(1, s-d), n-2):
                    times = (0,) + cuts + (s-d,)
                    v = y
                    for i in range(n-1, 0, -1):
                        v, r = divmod((v << (times[i]-times[i-1]))-1, 3)
                        if r:
                            break
                    else:
                        if v < cap:
                            out[n, z] += F(1, v)
    return out


def test_both_terminal_parities():
    for s in range(1, 11):
        for cap in (16, 101, 571):
            assert inverse(s, cap) == forward(s, cap)


def test_gap_count_clipping():
    for y in range(1, 4096, 2):
        m = 3*y+1
        e = (m & -m).bit_length()-1
        nxt = m >> e
        for bound in (2, 3, 7, 32, 100):
            count = sum(3 <= (m >> d) <= bound for d in range(1, e+1))
            # 2^(2 + h_j - h_{j+1}) avoids approximate logarithms.
            assert 2**count * min(nxt, bound**2) <= 4*min(y, bound**2)


def test_first_arrival_telescoping():
    # Negative integers give a separate finite algebra control with q=2, P=3.
    # This uses neither the positive orbit hypotheses nor their limiting law.
    for start, step, targets, q, p in [(1, 2, {1}, 1, 2), (-1, -2, {-5, -7}, 2, 3)]:
        rows, fresh = Counter(), Counter()
        for i in range(500):
            x = start + step*i
            y, r, t, seen = x, 0, 0, Counter()
            for _ in range(20):
                if y in targets:
                    rows[y, r, t] += F(1, abs(x))
                    for h in range(1, 5):
                        if seen[y] < h:
                            fresh[y, r, t, h] += F(1, abs(x))
                    seen[y] += 1
                y, t, r = shortcut(y), t+1, r+1
                while y % 2 == 0:
                    y, t = y//2, t+1
        assert all(any(k[0] == y for k in rows) for y in targets)
        for (y, r, t), weight in rows.items():
            for h in range(1, 5):
                assert fresh[y, r, t, h] == weight-rows[y, r-h*q, t-h*p]


def test_source_kernel_and_phase():
    # Construct a finite kernel by waiting or moving. Each injection date is used once.
    for v in (3, 5, 7, 27):
        live, projected = Counter(), Counter()
        y, t = v, 0
        for k in range(11):
            updated = Counter()
            for (z, u), w in live.items():
                for gap in range(1, 23-u):
                    updated[z, u+gap] += w * F(1, 2**gap)
            if t <= 22:
                updated[y, t] += 1
            live = updated
            for (z, u), w in live.items():
                m = 3*z+1
                d = 1
                while m % 2 == 0:
                    m //= 2
                    if m >= 3 and u+d <= 22:
                        projected[k, u+d, m] += w
                    d += 1
            t, y = t+1, shortcut(y)
            while y % 2 == 0:
                t, y = t+1, y//2
        direct = Counter()
        z, count = v, 0
        for step in range(1, 23):
            count += z % 2
            z = shortcut(z)
            if z < 3:
                continue
            for s in range(step, 23):
                for k in range(count-1, 11):
                    r, a = k-count+1, s-step
                    if a == r == 0:
                        direct[k, s, z] += 1
                    elif 1 <= r <= a:
                        direct[k, s, z] += F(comb(a-1, r-1), 2**a)
        assert direct == projected
