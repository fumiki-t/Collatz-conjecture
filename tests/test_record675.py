"""M675–681. Exact finite tests only, using forward paths and no imported tables."""
from collections import Counter, defaultdict
from fractions import Fraction as F


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def path(x):
    p = []
    seen = set()
    while x not in seen:
        seen.add(x)
        p.append(x)
        x = step(x)
    return p


def records(xs):
    p = []
    for x in xs:
        if not p or p[-1] < x:
            p.append(x)
    return p


def test_progression_after_prefix():
    for j in range(1, 6):
        for b in range(1, 2**j+1):
            q = 0
            y = b
            for _ in range(j):
                q += y % 2
                y = step(y)
            residues = set()
            for u in range(3**j):
                v = b+2**j*u
                residues.add(v % 3**j)
                first, second = v, v + 2**j*3**j
                for _ in range(j):
                    first, second = step(first), step(second)
                assert first == y + 3**q*u
                assert second-first == 3**(q+j)
            assert len(residues) == 3**j


def test_common_records_integral():
    # Arbitrary finite probability law. Exact identities at integer cuts,
    # hence on the whole interval [t,t+1).
    law = {x: F(x, 820) for x in range(1, 41)}
    p = {x: records(path(x)) for x in law}
    g, mass = {}, Counter()
    for x in law:
        for w, n in zip(p[x], p[x][1:]):
            assert g.setdefault(w, n) == n
            mass[w] += law[x]
    change = Counter()
    for x in law:
        for y in law:
            shared = set(p[x]) & set(p[y])
            if shared:
                h = min(shared)
                assert sorted(shared) == p[x][p[x].index(h):] == p[y][p[y].index(h):]
                change[h] += law[x]*law[y]
                change[max(shared)] -= law[x]*law[y]
    running = F(0)
    for t in range(1, max(g.values())+2):
        running += change[t]
        assert running == sum(mass[w]**2 for w in g if w <= t < g[w])


def test_nested_branches_and_first_common():
    # Restart v at any interior z below w, and y anywhere up to w.
    by_parent = defaultdict(list)
    paths = {v: path(v) for v in range(1, 1025)}
    for v, trajectory in paths.items():
        r = records(trajectory)
        if len(r) > 1:
            by_parent[r[1]].append(v)
    branches = Counter()
    for n, kids in by_parent.items():
        for v in kids:
            prefix = paths[v][:paths[v].index(n)]
            for w in kids:
                if w >= v:
                    continue
                for z in prefix[1:]:
                    if z > w:
                        continue
                    left = records(paths[z])
                    for y in (w, 2*w//3, w//2):
                        right = records(paths[y])
                        if w not in right:
                            continue
                        h = min(set(left) & set(right))
                        p = left[left.index(n)-1]
                        assert (h == n) == (p != w)
                        if p == w:
                            assert w in prefix and h <= w < v
                        branches[p == w] += 1
    assert branches[True] and branches[False]


def test_early_squares_and_crossing_subtraction():
    # Exercise different thresholds and both v,w in the lower half.
    paths = {x: path(x) for x in range(1, 1025)}
    used = Counter()
    for j in (1, 3, 5):
        q = Counter(v for p in paths.values() for v in records(p[:j+1]))
        for x in (64, 128, 256, 512):
            for k in (1, 2):
                below = Counter()
                both = Counter()
                cross = direct = diagonal = F(0)
                for v in range(x//2, 2*x):
                    p = paths[v]
                    if q[v] < k or len(records(p)) < 2:
                        continue
                    n = records(p)[1]
                    if p.index(n) <= j:
                        continue
                    wt = F(q[v], v)
                    both[n] += wt
                    if v < x:
                        below[n] += wt
                        continue
                    diagonal += wt*wt
                    for w in range(x//2, v):
                        r = records(paths[w])
                        if q[w] < k or len(r) < 2 or r[1] != n or paths[w].index(n) <= j:
                            continue
                        traversed = w in p[:p.index(n)]
                        used[traversed] += 1
                        if traversed:
                            cross += wt*F(q[w], w)
                        else:
                            direct += wt*F(q[w], w)
                assert sum(both[n]**2-below[n]**2 for n in both) == 2*(direct+cross)+diagonal
    assert used[True] and used[False]


def test_higher_moments_use_one_interval_per_group():
    from itertools import combinations_with_replacement
    from math import factorial, prod

    roots = (2, 3, 5, 6, 7, 9, 11, 13)
    law = {x: F(x, sum(roots)) for x in roots}
    traj = {x: records(path(x)) for x in roots}
    g, mass = {}, Counter()
    for z in roots:
        for w, n in zip(traj[z], traj[z][1:]):
            assert g.setdefault(w, n) == n
            mass[w] += law[z]
    for d in (2, 3, 5, 7):
        edges = Counter()
        for group in combinations_with_replacement(roots, d):
            overlap = set.intersection(*(set(traj[z]) for z in group))
            if not overlap:
                continue
            mult = factorial(d) // prod(factorial(c) for c in Counter(group).values())
            prob = mult * prod(law[z] for z in group)
            edges[min(overlap)] += prob
            edges[max(overlap)] -= prob
        current = F(0)
        for v in range(1, max(g.values())+2):
            current += edges[v]
            assert current == sum(mass[w]**d for w in g if w <= v < g[w])
