"""Exact finite identities for M518 and M521–M530. No asymptotic claims."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb


def step(x):
    y = 3*x+1
    e = (y & -y).bit_length()-1
    return y >> e, e


def pi(j, t):
    if j == 0:
        return F(t == 0)
    return F(comb(t-1, j-1), 1 << t) if t >= j else F(0)


def test_cut_at_three_needs_correction():
    # x<3, n=1, s=4.  The only odd start under the cutoff is 1.
    data = [(x, *step(x)) for x in range(1, 1 << 5, 2)]
    direct = inside = crossing = 0
    for x, y, e in data:
        chi = (e <= 4)+(e == 4)
        # Q chi at s=4 equals 1. It is subtracted at the unshifted start.
        direct += F((x < 3)*(chi-1), x)
        inside += F((y < 3)*chi-(x < 3), x)
        crossing += F(((x < 3)-(y < 3))*chi, x)
    assert (direct, inside, crossing) == (0, F(2, 5), -F(2, 5))


def backwards(v, cap):
    for e in range(1, cap+1):
        u, rem = divmod((v << e)-1, 3)
        if rem == 0:
            yield u, e


def first(v, r, t, floor):
    if not r:
        return F(t == 0, v)
    return sum(first(x, r-1, t-e, floor)
               for x, e in backwards(v, t-r+1) if x > floor)


def test_boundary_sources_and_first_hit():
    # A separate artificial signed beta tests the operator identity, including
    # j=0, repeated v, the killed boundary, and the initial H.
    def beta(k, w, u):
        if k == 0:
            return F(u == 0, w)
        return F((-1)**(w//2+k), w+k) if u == k and w >= 2*3**k else F(0)

    @lru_cache(None)
    def g(k, w, u):
        return (sum(beta(k, x, u-e) for x, e in backwards(w, u))
                - beta(k+1, w, u) - (pi(1, u)/w if k == 0 else 0))

    def paths(w, j, cap, floor):
        if j == 0:
            yield w, cap
        else:
            for x, e in backwards(w, cap-j+1):
                if x > floor:
                    yield from paths(x, j-1, cap-e, floor)

    for v in range(1, 24, 2):
        for r in range(5):
            for t in range(r, 10):
                ans = sum(pi(r-k, t-u)*beta(k, v, u)
                          for k in range(r+1) for u in range(t+1))
                for k in range(r):
                    for j in range(r-k):
                        for w, cap in paths(v, j, t, v):
                            for u in range(cap+1):
                                correction = sum(beta(k, x, u-e)
                                                 for x, e in backwards(w, u)
                                                 if x <= v)
                                ans += (g(k, w, u)-correction)*pi(r-k-j-1, cap-u)
                assert ans == first(v, r, t, v)


def test_record_split_forward_vs_backward():
    # A shortcut walk collects all h in parallel. Reverse enumeration starts
    # at v, chooses the first record, then imposes the balanced prefix.
    hit = Counter()
    for n in range(1, 9):
        direct, inv = Counter(), Counter()
        for x in range(1, 1 << (2*n-1), 2):
            y, z = x, []
            for t in range(2*n):
                if y % 2:
                    z.append((y, 2*len(z)-t))
                    if len(z) == n+1:
                        v, r = min((b, i) for i, (b, _) in enumerate(z))
                        h = z[n][1]
                        if (h > 0 and x < 1 << t and z[r][1] == 0
                                and all(b < h for _, b in z[r:n])):
                            direct[h, v, y] += 1/(x*pi(r, 2*r))
                            hit[r == 0] += 1
                        break
                    y = 3*y+1
                y //= 2
        for v in range(1, 1 << (2*n-1), 2):
            y, high, h = v, 0, 0
            for k in range(1, n+1):
                y, e = step(y)
                h += 2-e
                if y < v:
                    break
                if h <= high:
                    continue
                high = h
                r = n-k

                def prefix(w, j, t):
                    if j == 0:
                        return F(t == 0 and w < 1 << (2*n-h), w)
                    return sum(prefix(x, j-1, t-a)
                               for x, a in backwards(w, t-j+1) if x > v)

                weight = prefix(v, r, 2*r)
                if weight:
                    inv[h, v, y] += weight/pi(r, 2*r)
        assert direct == inv
    assert hit[True] and hit[False]


def test_record_spacing_and_critical_clocks():
    for v in range(1, 800, 2):
        y, z, high, records, ts = v, 0, 0, [], []
        for j in range(60):
            ts.append(y)
            if z > high:
                assert z == high+1
                records.append(j)
                high = z
            y, e = step(y)
            z += 2-e
        for d in (1, 3, 8):
            eligible = [j for j, y in enumerate(ts) if y == min(ts[:j+d+1])
                        and ts.index(y) == j and j+d < len(ts)]
            assert all(b-a > d for a, b in zip(eligible, eligible[1:]))
        last = F(0)
        for n in range(1, 50):
            h = 2*n-((3**n).bit_length()-1)
            b = max(F(0), 1-F(records[h-1], n)) if h <= high else F(0)
            assert b-last <= F(1, n)
            last = b
