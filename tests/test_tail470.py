"""Exact small histograms for M470--M474. No asymptotic claim is a test."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def test_binary_thresholds():
    assert 2 * 97**23 < 100**23
    for p, q, r, s in ((63, 100, 951, 1000), (309, 500, 24, 25), (3, 5, 39, 40)):
        assert q**(q*s) < 2**(q*r) * (p**p * (q-p)**(q-p))**s
    assert 3**63 < 2**100
    assert 3**309 < 2**490
    assert 3**3 < 2**5
    assert 3**(3*49) < 2**(5*48)


def forward(A, k):
    # Every parity bit string is produced once among these starts.
    rows = []
    p = F()
    for x in range(2**k):
        h = F(1)
        high = h
        t = x
        q = 0
        for _ in range(k):
            bit = t % 2
            t = (3*t+1)//2 if bit else t//2
            h *= F(3 if bit else 1, 2)
            high = max(h, high)
            q += bit
        p += max(F(0), 1-A/high) / 2**k
        if not k:
            continue
        y = x
        a = F(1)
        prior = a
        for _ in range(k-1):
            a *= F(3 if y % 2 else 1, 2)
            y = (3*y+1)//2 if y % 2 else y//2
            prior = max(prior, a)
        top = h*min(1, A/prior)
        if top > A:
            rows.append((3**q, t % 3**q, top))
    return p, rows


def inverse(A, k, a):
    # Inverse parity paths are followed only if the division by 3 is exact.
    states = [(a, F(1), F(3, 2)*A)]
    tops = []
    for _ in range(k):
        tmp = []
        for y, g, b in states:
            for u, h in ((2*y, g/2), (F(2*y-1, 3), 3*g/2)):
                if h <= 1 or u.denominator != 1:
                    continue
                top = min(b, A*h)
                if h > A:
                    tops.append(min(top, h))
                tmp.append((int(u), h, top))
        states = tmp
    return sorted(tops, reverse=True)


def test_first_exit_integrated_histogram():
    for A, k in product((F(1), F(9, 8), F(3, 2), F(2), F(9, 4)), range(1, 6)):
        rows = [row for j in range(1, k+1) for row in forward(A, j)[1]]
        p = forward(A, k)[0]
        tails = Counter()
        for a in range(3**k):
            tops = sorted((t for m, c, t in rows if a % m == c), reverse=True)
            assert tops == inverse(A, k, a)
            for r, top in enumerate(tops, start=1):
                tails[r] += (top-A) / 3**k
        assert sum(tails.values()) == p
        if A == 1:
            assert tails[1] == F(1, 6)
        for r in range(1, len(tails)+2):
            mass = r*tails[r] + sum(v for j, v in tails.items() if j > r)
            direct = sum(j*(tails[j]-tails[j+1]) for j in range(r, len(tails)+1))
            assert mass == direct


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def test_restricted_label_masses():
    # Compare keeping whole labels to keeping only the early exits.
    for N in range(1, 65):
        data = {}
        for x in range(1, N+1):
            y = x
            seen = []
            while y <= N and y not in seen:
                seen.append(y)
                y = step(y)
            data[x] = (y, len(seen)) if y > N else (min(seen[seen.index(y):]), None)
        for X in range(1, N+1):
            k = (X.bit_length()-1)//2
            full = Counter(data[i][0] for i in range(1, X+1))
            early = Counter(y for i in range(1, X+1)
                            for y, j in (data[i],) if j is not None and j <= k)
            late = full - early
            mixed = sum(early[y] for y in late)
            for r in range(1, X+1):
                counted = sum(early[y] for y in full if full[y] >= r)
                alone = sum(v for v in early.values() if v >= r)
                assert 0 <= counted - alone <= mixed
                sizes = [v for v in full.values() if v >= r]
                s = sum(sizes)
                if s:
                    assert s**s >= prod(v**v for v in sizes)
                    assert (s**s == prod(v**v for v in sizes)) == (len(sizes) == 1)


def test_first_split_and_join_example():
    # The size cutoff is ceil((ln 216)^2) = 29 using ln 216 = 3 ln 6.
    # ln 6 = 2 ln 2 + ln(3/2). Bound both series using rational tails.
    def ln_bounds(x):
        v = (x-1)/(x+1)
        lo = 2*sum(v**(2*j+1)/(2*j+1) for j in range(12))
        return lo, lo+2*v**25/(25*(1-v*v))

    a, b = ln_bounds(F(2))
    c, d = ln_bounds(F(3, 2))
    assert 28 < (3*(2*a+c))**2 < (3*(2*b+d))**2 < 29
    paths = {}
    for x in range(1, 217):
        path = [x]
        while path[-1] != 1:
            assert len(path) <= 79
            path.append(step(path[-1]))
        paths[x] = path
    assert max(map(len, paths.values())) == 80
    assert max(max(p) for p in paths.values()) == 4616
    for cap, expected in ((216, [(1, 125), (242, 29)]),
                          (4615, [(1, 160), (4616, 56)]),
                          (4616, [(1, 216)])):
        counts = Counter(next((u for u in p if u > cap), 1)
                         for p in paths.values())
        assert sorted((y, v) for y, v in counts.items() if v >= 29) == expected
        # Separate construction by adding the undirected edges.
        roots = list(range(cap+1))
        def find(y):
            while roots[y] != y:
                y = roots[y]
            return y
        for y in range(1, cap+1):
            z = step(y)
            if z <= cap:
                roots[find(y)] = find(z)
        assert sorted(Counter(find(x) for x in paths).values()) == sorted(counts.values())
        if cap == 4615:
            assert find(2308) == find(1) != find(3077) == find(27)
    assert step(3077) == 4616 and step(4616) == 2308
