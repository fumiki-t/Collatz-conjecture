"""Finite integer checks for M440--444. No assertion of an asymptotic limit."""

from collections import Counter
from functools import lru_cache
from itertools import product


# A leaf is (1, ()), each other node stores (size, children).
LEAF = (1, ())


def join(left, right):
    return left[0] + right[0], (left, right)


@lru_cache(None)
def trees(n):
    if n == 1:
        return (LEAF,)
    return tuple(join(left, right)
                 for i in range(1, n)
                 for left in trees(i)
                 for right in trees(n-i))


def direct(tree):
    """Visit every leaf; count the sibling leaves independently at each fork."""
    if not tree[1]:
        assert tree == LEAF
        return [1]
    left, right = map(direct, tree[1])
    assert tree[0] == len(left) + len(right)
    return ([max(j, len(right)) for j in left]
            + [max(j, len(left)) for j in right])


def cut(tree, initial=1):
    a, b = tree[0], initial
    ds = []
    while tree[1]:
        large, small = sorted(tree[1], key=lambda node: -node[0])
        c, d = large[0], small[0]
        if c <= b:
            break
        ds.append(d)
        tree, a, b = large, c, max(b, d)
    return tuple(ds), a, b


def validate(n, s, record):
    ds, a, b = record
    assert b == max((1, *ds)) and b <= a <= 2*b
    assert n == sum(ds) + a
    gap = n*n-2*s
    assert gap == sum(d*d for d in ds) - b*b + (a-b)**2
    assert gap == b*(n-2*b) - (a-b)*(2*b-a) - sum(d*(b-d) for d in ds)
    if n == 1:
        assert gap == -1
    else:
        assert 0 <= gap <= n*b and 8*gap <= n*n


def test_all_ordered_trees():
    total = 0
    for n in range(1, 12):
        gaps = []
        for tree in trees(n):
            s = sum(direct(tree))
            validate(n, s, cut(tree))
            gaps.append(n*n-2*s)
            total += 1
        if n % 2 == 0:
            assert min(gaps) == 0
        if n % 4 == 0:
            assert 8*max(gaps) == n*n
    assert total == 23714


def test_bad_records_rejected():
    for n, s, record in [(4, 8, ((1, 1), 2, 1)),
                         (4, 7, ((1,), 2, 1)),
                         (4, 7, ((1, 1), 2, 2)),
                         (4, 7, ((2,), 2, 2))]:
        try:
            validate(n, s, record)
        except AssertionError:
            continue
        raise AssertionError("invalid numerical record accepted")


def advance(roots):
    """Rebuild all trees from the two explicit inverse branches."""
    candidate = {v//2 if v % 2 == 0 else 3*(v//2)+2 for v in roots}
    result, interaction = {}, 0
    for y in candidate:
        a = roots.get(2*y)
        b = roots.get((2*y-1)//3) if y % 3 == 2 else None
        if a and b:
            result[y] = join(a, b)
            interaction += a[0]*b[0]
        else:
            assert a or b
            result[y] = a or b
    return result, interaction


def sample(m):
    n = 1 << m
    pos = list(range(n, 2*n))
    roots = dict.fromkeys(pos, LEAF)
    size = [0]*n
    jumps = [0]*n
    entered = [None]*n
    pairs, h = 0, 1
    observation = None
    for t in range(300):
        counts, sums = Counter(pos), Counter()
        times = {1: Counter(), 2: Counter()}
        assert counts == {y: root[0] for y, root in roots.items()}
        for y, c in counts.items():
            if y >= 3:
                h = max(h, c)
        for i, y in enumerate(pos):
            delta = counts[y] - size[i]
            assert delta >= 0
            jumps[i] = max(jumps[i], delta)
            size[i] = counts[y]
            sums[y] += jumps[i]
            if y <= 2:
                if entered[i] is None:
                    entered[i] = t
                times[y][entered[i]] += 1
        for y, c in counts.items():
            record = cut(roots[y])
            validate(c, sums[y], record)
            assert record[2] <= h
            gap = c*c-2*sums[y]
            assert -1 <= gap <= h*c
            if y <= 2:
                assert 0 <= sum(k*k for k in times[y].values()) - gap <= 4*h*h
        collisions = sum(c*c for c in counts.values())
        assert collisions == n + 2*pairs
        assert collisions - h*n <= 2*sum(jumps) <= collisions + n
        if t == 6*m:
            observation = (collisions, sum(jumps),
                           sum(c*c-2*sums[y] for y, c in counts.items() if y >= 3))
        if max(pos) <= 2 and observation is not None:
            return observation, t, sum(jumps)
        roots, new_pairs = advance(roots)
        pairs += new_pairs
        pos = [x//2 if x % 2 == 0 else (3*x+1)//2 for x in pos]
    raise AssertionError("finite run did not reach the known cycle in time")


def weight_leaves(tree, weights):
    if not tree[1]:
        return next(weights), ()
    return join(*(weight_leaves(child, weights) for child in tree[1]))


def leaf_data(tree):
    # Each pair is (individual weight, best jump after time zero).
    if not tree[1]:
        return [(tree[0], 0)]
    left, right = map(leaf_data, tree[1])
    a = sum(w for w, _ in left)
    b = sum(w for w, _ in right)
    return ([(w, max(j, b)) for w, j in left]
            + [(w, max(j, a)) for w, j in right])


def test_unequal_weights_and_leaf_stop():
    total = oversized = 0
    for size in range(1, 7):
        for shape in trees(size):
            for weights in product((1, 2, 5), repeat=size):
                tree = weight_leaves(shape, iter(weights))
                data = leaf_data(tree)
                n, omega = sum(weights), max(weights)
                ds, a, b = cut(tree, initial=0)
                first = sum(w*j for w, j in data)
                full = sum(w*max(w, j) for w, j in data)
                gap = n*n-2*full
                assert n*n-2*first == sum(d*d for d in ds) - b*b + (a-b)**2
                assert n*n >= 2*first
                assert 0 <= full-first <= n*omega
                assert -2*omega*n <= gap <= b*(n-2*b)-sum(d*(b-d) for d in ds)+n*omega
                assert 8*gap <= min(n*n, 8*b*n)+8*n*omega
                if a > 2*b:
                    assert a in weights
                    oversized += bool(ds)
                total += 1
    assert total == 34491
    assert oversized > 0
    assert [z for z in range(1, 5) if (z//2 if z % 2 == 0 else (3*z+1)//2) == 1] == [2]
    assert [z for z in range(1, 5) if (z//2 if z % 2 == 0 else (3*z+1)//2) == 2] == [1, 4]


def test_two_potentials_and_branch_thresholds():
    def r(a, b):
        return max(a-b, 0)

    def g(a, b):
        return 2*a*b + r(a, b)**2

    for b, c, d in product(range(33), repeat=3):
        h = min(b, c, d, max(c+d-b, 0))
        e = max(0, min(c, d)-b)
        for potential, expected in ((r, h+2*e), (g, h*h)):
            assert (potential(c+d, b)
                    - potential(c, max(b, d))
                    - potential(d, max(b, c))) == expected

    def thresholds(tree, b):
        if not tree[1]:
            return [], []
        left, right = tree[1]
        c, d = left[0], right[0]
        intervals = list(range(b+1, min(c, d)+1))
        minima = [min(c, d)]
        for child, sibling in ((left, d), (right, c)):
            a, m = thresholds(child, max(b, sibling))
            intervals.extend(a)
            minima.extend(m)
        return intervals, minima

    for n in range(2, 11):
        for tree in trees(n):
            intervals, minima = thresholds(tree, 0)
            assert sorted(intervals) == list(range(1, max(minima)+1))


def test_finite_collatz():
    for m in range(1, 11):
        observation, t, total = sample(m)
        assert t >= 6*m
        if m == 8:
            assert (t, total) == (90, 15968)
        if m == 10:
            assert (t, total) == (114, 254093)


if __name__ == "__main__":
    test_all_ordered_trees()
    test_bad_records_rejected()
    test_unequal_weights_and_leaf_stop()
    test_two_potentials_and_branch_thresholds()
    test_finite_collatz()
    for m in (6, 8, 10, 12):
        print(m, sample(m))
