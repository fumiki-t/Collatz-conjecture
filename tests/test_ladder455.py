"""Exact finite examples for M455--M459. Toy cutoffs test identities only."""

from collections import Counter, defaultdict
from fractions import Fraction as F


def step(n):
    return n//2 if n % 2 == 0 else (3*n+1)//2


def run(x, steps):
    p = [x]
    for _ in range(steps):
        p.append(step(p[-1]))
    return p


def ladder(x, levels):
    m = x.bit_length()-1
    rank = m
    path = [x]
    for j in reversed([i for i in levels if i < m]):
        budget = m if len(path) == 1 else rank-1
        stage = run(path[-1], budget)
        loc = next((i for i, a in enumerate(stage) if a <= 2**j), None)
        if loc is None:
            return path, False
        path.extend(stage[1:loc+1])
        rank = j
    return path, True


def discount(n):
    return F(3*n, 3*n+1) if n % 2 else F(1)


def visit(path):
    counts = defaultdict(F)
    k = F(1)
    for v in path:
        counts[v] += k
        k *= discount(v)
    return counts, k


def test_455_periodic_odd_pitfall():
    assert run(4, 4) == [4, 2, 1, 2, 1]
    # For these starts the eventual cycle is verified individually.
    for x in range(2, 2049):
        p = run(x, 150)
        assert 1 in p
        cut = min(i for i, y in enumerate(p) if y in (1, 2))
        for power in range(1, x.bit_length()):
            lim = 1 << power
            z = next(y for y in p if y <= lim)
            if z & (z-1):
                assert any(y <= lim and y % 2 for y in p[:cut])


def test_456_457_first_failure_and_nested_levels():
    # An independently generated whole orbit selects all first passages.
    totals = Counter()
    levels = [3, 5, 8, 10]
    for x in range(4096, 8192):
        p = run(x, 60)
        h, m, r = 0, 12, 12
        for j in levels[::-1]:
            k = next((i for i, v in enumerate(p) if v <= 2**j), 100)
            if k-h > (m if r == m else r-1):
                break
            assert 2**(j-1) < p[k] <= 2**j
            assert p[k] < min(p[:k])
            r, h = j, k
        path, ok = ladder(x, levels)
        assert ok == (r == levels[0])
        assert path == p[:h+1]
        totals[r] += 1
        # Any truncation agreeing to here gives exactly the same answer.
        for j in levels:
            if j < r:
                continue
            u = next(v for v in p if v <= 2**j)
            lower = [a for a in levels if a < j]
            # Here budget is j-1, even if u is exactly 2**j.
            t, a = j, u
            for e in lower[::-1]:
                w = next((v for v in run(a, t-1) if v <= 2**e), 0)
                if not w:
                    break
                t, a = e, w
            assert a == path[-1]
    assert set(totals) == {3, 5, 8, 10, 12}


def test_458_discount_with_repeated_cycles():
    levels = [3, 6, 9]
    saw = set()
    for x in range(2048, 2560):
        prefix, ok = ladder(x, levels)
        z = prefix[-1]
        assert all(v > 2**levels[0] for v in prefix[:-1])
        full = run(x, len(prefix)-1+256)
        part = run(z, 256)
        assert full[len(prefix)-1:] == part
        totals, _ = visit(full)
        later, _ = visit(part)
        _, k = visit(prefix[:-1])
        assert 0 <= 1-k <= sum(1-discount(v) for v in prefix[:-1])
        for y in range(1, 2**levels[0]+1):
            assert totals[y] == k*later[y]
        assert 1 in part
        saw.add(ok)
    assert saw == {True, False}


def test_459_signed_difference_and_cancellation():
    levels = [3, 5]
    def label(n):
        a = next(v for v in run(n, 150) if v <= 32)
        return next((v for v in run(a, 4) if v <= 8), a)

    def boundary(n):
        out = defaultdict(F)
        for x in range(1, 2*n+1):
            if x <= n < step(x):
                out[label(x)] -= F(1, x)
            if step(x) <= n < x:
                out[label(x)] += F(1, x)
        return out

    assert 2**levels[-1] == 32
    for n in [1024, 1301, 2048]:
        low, high = boundary(n), boundary(2*n)
        test = defaultdict(F)
        for y in range(n+1, 2*n+1):
            v = F(1, 2*y)-F(1, y)
            if y % 3 == 2:
                v += F(3, 2*y-1)
            test[label(y)] += v
        for a in set(low) | set(high) | set(test):
            assert high[a]-low[a] == test[a]
        assert sum(abs(t) for t in low.values()) < sum(
            F(1, x) for x in range(1, 2*n+1) if (x <= n) != (step(x) <= n)
        )
