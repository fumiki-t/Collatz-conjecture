"""Exact finite checks for M435--439. No extrapolation from finite orbits."""

from collections import Counter, defaultdict
from fractions import Fraction as F


def step(x):
    return x // 2 if x % 2 == 0 else (3*x+1)//2


def first_visit(y):
    steps = 0
    while y > 2:
        y = step(y)
        steps += 1
        if steps > 2000:
            raise AssertionError("finite orbit was not verified")
    return steps


def sweep(m):
    """X rows followed to the trivial cycle. Tail counts repeat up to relabelling."""
    n = 1 << m
    y = list(range(n, 2*n))
    at = list(map(first_visit, y))
    threshold = sum(m*i**3 < n**3 for i in range(n+1))
    assert m*(threshold-1)**3 < n**3 <= m*threshold**3
    crossing = [-1]*n
    jumps, mass, times = [0]*n, [0]*n, [-1]*n
    ties = [False]*n
    for t in range(max(at)+1):
        counts = Counter(y)
        for i, v in enumerate(y):
            now = counts[v]
            assert now >= mass[i]
            if crossing[i] == -1 and now >= threshold:
                crossing[i] = t
            if now - mass[i] > jumps[i]:
                jumps[i] = now - mass[i]
                times[i] = t
                ties[i] = False
            elif now - mass[i] == jumps[i]:
                ties[i] = True
            assert (v <= 2) == (at[i] <= t)
            mass[i] = now
        y = list(map(step, y))
    return (n, max(at), sum(k == h for k, h in zip(crossing, at)),
            sum((not tied) and k == h for k, h, tied in zip(times, at, ties)),
            sum(jumps))


def test_mass_and_jumps_against_pairwise_first_meeting():
    for m in range(2, 7):
        n = 1 << m
        paths = []
        for x in range(n, 2*n):
            row = [x]
            for _ in range(256):
                row.append(step(row[-1]))
            assert row[-1] <= 2
            paths.append(row)
        results = []
        for row in paths:
            hits = Counter()
            for other in paths:
                for t, (x, y) in enumerate(zip(row, other)):
                    if x == y:
                        hits[t] += 1
                        break
            j = max(hits.values())
            total, k = 0, -1
            for t in sorted(hits):
                total += hits[t]
                if total**3*m >= n**3:
                    k = t
                    break
            entrance = next(t for t, v in enumerate(row) if v in (1, 2))
            results.append((entrance, k == entrance, hits[entrance] == j
                            and list(hits.values()).count(j) == 1, j))
        assert sweep(m) == (n, max(r[0] for r in results),
                            *(sum(r[i] for r in results) for i in (1, 2, 3)))


def test_laminar_maximal_bound_and_posterior():
    m = 8
    n, h = 1 << m, 8
    y = list(range(n, 2*n))
    exception = {i for i in range(n) if i % 29 == 0}
    high = set()
    # Test an arbitrary fixed exceptional set on the same paths at all times.
    for _ in range(190):
        by_y = defaultdict(list)
        for i, v in enumerate(y):
            by_y[v].append(i)
        direct = 0
        averaged = F()
        for row in by_y.values():
            counts = Counter(h*i//n for i in row)
            num = sum(abs(h*counts[b]-len(row)) for b in range(h))
            posterior = F(num, 2*h*len(row))
            assert 0 <= posterior <= 1
            averaged += F(len(row), n)*posterior
            direct += num
            if 4*len(exception.intersection(row)) > len(row):
                high.update(row)
        assert averaged == F(direct, 2*h*n)
        y = list(map(step, y))
    assert len(high) <= 4*len(exception)


def test_increasing_phase_sets():
    # The odd and even times for one cycle point are separate chains.
    y = list(range(256, 512))
    history = defaultdict(set)
    for t in range(256):
        for v in (1, 2):
            row = {i for i, u in enumerate(y) if u == v}
            assert history[v, t % 2] <= row
            history[v, t % 2] = row
        y = list(map(step, y))
    assert sum(len(s) for s in history.values()) == 2*len(y)


if __name__ == "__main__":
    for m in (8, 10, 12, 14, 16):
        print(m, *sweep(m))
