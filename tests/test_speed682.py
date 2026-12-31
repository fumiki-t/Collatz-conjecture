"""Finite checks for M682–685. No assumption about infinite trajectories."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def step(v):
    return (3*v+1)//2 if v & 1 else v//2


def direct(v):
    seen = set()
    y = v
    while y <= v:
        if y in seen:
            return None
        seen.add(y)
        y = step(y)
    return y, len(seen)


def test_parent_table():
    # Build the transition table by skipping to the known strict records of
    # smaller starts. For finite parents check times by literal iteration.
    parent = {}
    for v in range(1, 2048):
        y, t = step(v), 1
        while y < v and parent[y]:
            y, cost = parent[y]
            t += cost
        parent[v] = (y, t) if y > v else None
        assert parent[v] == direct(v)
        if parent[v]:
            assert 2*y <= 3*v+1
    sizes = Counter()
    for v in range(1, 2048):
        sizes[v] += 1
        if parent[v]:
            sizes[parent[v][0]] += sizes[v]
    for m in range(1, 6):
        lo = 2**m
        for K, L in product((1, 2, m), (0, 1, 5, 24, 100)):
            parents = [parent[v][0] for v in range(lo, 2*lo) if
                       sizes[v] >= K and parent[v] and parent[v][1] <= L]
            for B in (1, 2):
                result = sum(n for _, n in Counter(parents).most_common(B))
                choices = combinations(range(lo+1, 3*lo+1), B)
                assert result == max(sum(p in subset for p in parents) for subset in choices)


def test_representative_crossings():
    # The value and arrival time inferred from successive maxima must agree
    # with a separate literal first crossing of every integer in the gap.
    count = 0
    for x in range(1, 230):
        y = r = x
        path = [y]
        for j in range(1, 105):
            y = step(y)
            path.append(y)
            if y > r:
                assert len({v.bit_length() for v in (r, y-1)}) <= 2
                assert (y-1).bit_length() <= r.bit_length()+1
                for v in range(r, y):
                    i = next(i for i, z in enumerate(path) if z > v)
                    assert (path[i], i) == (y, j)
                    count += 1
                r = y
    assert count > 10000


def test_deficit_with_rational_square_roots():
    # Test (4) on paths with rational heights H, also with the endpoint
    # strictly below the running maximum. Use integer square comparisons.
    for b in (2, 3):
        c = F(1, 2*b)
        for increments in product((-1, c/2, c, 2*c), repeat=6):
            h = r = F(0)
            last = None
            for i, delta in enumerate(increments, 1):
                h += delta
                if h-r >= c:
                    last = (i, h)
                r = max(r, h)
            if not last or h <= 0:
                continue
            i, z = last
            assert h <= z+c*(6-i)
            for a in (-1, 0, 1, 2):
                if min(z, h)*b*b <= a*a:
                    continue

                def le_root(d, t):
                    if a < 0:
                        return d <= 0 and d*d >= a*a*t
                    return d <= 0 or d*d <= a*a*t

                if le_root(6-b*h, h):
                    assert le_root(i-b*z, z)


def test_record_exponents():
    nu = F(4116201, 1000000)
    assert F(94995, 100000) < F(95, 100) < F(951, 1000)
    assert F(95, 100)*nu/(1+nu) < F(77, 100)
    for a in (1, F(3, 2), 2, 3, 11):
        e = (a-1)*nu/(nu+1)
        assert e <= a-1 and 1+e == a-(a-1)/(nu+1)


def test_scan692_table_and_tamper():
    from pathlib import Path

    source = Path(__file__).resolve().parents[1] / 'research' / 'notes'
    table = (source/'local-sums-20270101'/'times.txt').read_text().splitlines()
    rows = [tuple(map(int, line.split())) for line in table]
    assert [row[0] for row in rows] == list(range(5, 28))

    def check_witness(row):
        m, total, n, delayed, count, overdue, longest, v, end = row
        return (2**m <= v < 2**(m+1) and 0 < total <= 2**m
                and 2**m < n <= 3*2**m and n % 3 == 2
                and 0 <= delayed <= min(count, total) and overdue == 0
                and longest <= 7*m and direct(v) == (end, longest))

    for row in rows:
        assert check_witness(row)
        assert not check_witness(row[:-1]+(row[-1]+1,))
        if row[0] > 13:
            continue
        m = row[0]
        x = 2**m
        hits = [(v, direct(v)) for v in range(x, 2*x)]
        hits = [(v, p[0], p[1]) for v, p in hits if p]
        all_counts = Counter(n for v, n, t in hits if t <= 7*m)
        slow = Counter(n for v, n, t in hits if m < t <= 7*m)
        v, end, longest = max(hits, key=lambda p: p[2])
        n = min(all_counts, key=lambda n: (-all_counts[n], n))
        assert row == (m, all_counts[n], n, max(slow.values()), sum(slow.values()),
                       sum(t > 7*m for v, n, t in hits), longest, v, end)
