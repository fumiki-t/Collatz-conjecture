"""Exact finite checks for early exits and the multiplicity correction.

No general convergence claim is tested. Run directly for a small audit table.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import prod


def direct_counts(X, N, k):
    """Start from each ordinary integer, with no word calculation."""
    assert 1 <= X <= N and k >= 0
    hits = Counter()
    for x in range(1, X + 1):
        y = x
        for _ in range(k):
            y = y // 2 if y % 2 == 0 else (3*y + 1) // 2
            if y > N:
                hits[y] += 1
                break
    return hits


def exit_progressions(X, N, k):
    """Return nonempty first-exit rows, without iterating individual starts.

    A row (l, q, x0, y0, count) represents x0+2**l*i and y0+3**q*i.
    At a prefix, the current value is (a*x+b)/d and x=r (mod d).
    The inherited upper bound H enforces *every* preceding cap.
    """
    assert 1 <= X <= N and k >= 0
    stack = [(0, 0, 1, 0, 1, 0, X)]
    while stack:
        length, q, a, b, d, r, H = stack.pop()
        if length == k:
            continue
        assert d == 1 << length and a == 3**q and 0 <= r < d
        assert (a*r + b) % d == 0
        base_parity = ((a*r+b) // d) % 2
        for bit in (0, 1):
            new_r = r + d*(base_parity ^ bit)
            aa, bb, dd = a*(1+2*bit), b*(1+2*bit)+d*bit, 2*d
            assert (aa*new_r + bb) % dd == 0
            last_safe = (dd*N-bb) // aa
            low = max(1, last_safe+1)
            x0 = low + (new_r-low) % dd
            if x0 <= H:
                y0 = (aa*x0+bb) // dd
                count = 1 + (H-x0) // dd
                assert N < y0 <= y0+aa*(count-1) <= (3*N+1)//2
                yield length+1, q+bit, x0, y0, count
            new_H = min(H, last_safe)
            if (new_r or dd) <= new_H:
                stack.append((length+1, q+bit, aa, bb, dd, new_r, new_H))


def affine_counts(X, N, k):
    hits, seen = Counter(), set()
    for length, q, x0, y0, count in exit_progressions(X, N, k):
        for i in range(count):
            x = x0+(1 << length)*i
            assert 1 <= x <= X and x not in seen
            seen.add(x)
            hits[y0+3**q*i] += 1
    assert len(seen) == sum(hits.values())
    return hits


def p_k(A, k):
    """Fair words, keeping exact integer numerators of all maxima over 2**k."""
    assert isinstance(A, (int, Fraction)) and A >= 1 and k >= 0
    denominator = 1 << k
    maxima = Counter()
    for word in range(denominator):
        numerator = denominator
        top = denominator
        for j in range(k):
            numerator = numerator * (3 if (word >> j) & 1 else 1) // 2
            top = max(top, numerator)
        maxima[top] += 1
    return sum((n*(1-Fraction(A)*denominator/top)
                for top, n in maxima.items() if top > A*denominator),
               Fraction(0)) / denominator


def graph_counts(X, N, k):
    """Check the weak component interpretation on the entire capped graph."""
    neighbors = defaultdict(set)
    ends = {}
    for x in range(1, N+1):
        y = (3*x+1)//2 if x % 2 else x//2
        if y <= N:
            neighbors[x].add(y)
            neighbors[y].add(x)
        else:
            ends[x] = y
    seen, counts = set(), Counter()
    for seed in range(1, N+1):
        if seed in seen:
            continue
        component, stack = {seed}, [seed]
        while stack:
            x = stack.pop()
            for z in neighbors[x] - component:
                component.add(z)
                stack.append(z)
        seen.update(component)
        exits = component & ends.keys()
        assert len(exits) <= 1
        if not exits:
            continue
        root = next(iter(exits))
        y = ends[root]
        assert y not in counts
        # Removing the exiting arrow leaves an undirected tree.
        layers, covered = {root}, set()
        for _ in range(k):
            covered.update(layers)
            layers = {z for x in layers for z in neighbors[x]} - covered
            if not layers:
                break
        n = sum(z <= X for z in covered)
        if n:
            counts[y] = n
    assert len(seen) == N
    return counts


def repeated_by_odd_runs(X, N, k):
    """Two different inputs 2**k*h-1 and 3*2**(k-1)*h-1 share each label."""
    assert k >= 2
    lower = (N+1)//3**k
    upper = min((X+1)//(3*2**(k-1)), (N+1)//(2*3**(k-1)))
    return {3**k*h-1 for h in range(lower+1, upper+1)}


def check(X, N, k, *, graph=False):
    hits = direct_counts(X, N, k)
    assert hits == affine_counts(X, N, k)
    if graph:
        assert hits == graph_counts(X, N, k)
    p = p_k(Fraction(N, X), k)
    assert 0 <= p <= 1
    assert abs(Fraction(sum(hits.values()), X) - p) <= (
        2**k + 2*Fraction(3, 2)**k
    ) / X
    if k >= 2:
        repeated = repeated_by_odd_runs(X, N, k)
        assert all(hits[y] >= 2 for y in repeated)
        # This is exp(sum_y n(y) ln n(y)), so no floating-point logs occur.
        correction = prod(n**n for n in hits.values())
        assert correction >= 4**len(repeated)
        if k == 2:
            assert set(y for y, n in hits.items() if n >= 2) == repeated
            assert correction == 4**len(repeated)
    return hits, p


def test_minimal_overlap_and_boundaries():
    assert direct_counts(5, 5, 2) == Counter({8: 2})
    assert list(exit_progressions(5, 5, 2)) == [(1, 1, 5, 8, 1), (2, 2, 3, 8, 1)]
    assert p_k(1, 0) == 0 and p_k(1, 1) == Fraction(1, 6)
    assert p_k(1, 2) == Fraction(2, 9)
    assert p_k(Fraction(9, 4), 2) == 0
    for X in range(1, 5):
        assert max(direct_counts(X, X, 2).values(), default=0) <= 1
    assert check(8, 12, 1, graph=True)[0] == Counter()
    assert check(1, 1, 1, graph=True)[0] == Counter({2: 1})


def test_small_integer_caps():
    for N in range(1, 41):
        for X in range(1, N+1):
            for k in range(7):
                check(X, N, k, graph=True)


def test_large_first_exit_progressions():
    # Cases for which the probability-error bound is much smaller than one.
    for X in (257, 1024, 8191, 16384):
        for N in (X, X+1, 5*X//4, 3*X//2, 2*X, 3*X, 8*X):
            for k in (1, 2, 4, 7, 10):
                check(X, N, k)


def test_strict_crossings_and_first_cap_only():
    # The affine cap can cut through a residue class, including T^j(x)=N.
    # Counts from several lengths can share an exit value.
    for X, N in ((100, 100), (101, 151), (243, 512), (777, 1777)):
        counts, _ = check(X, N, 13, graph=True)
        assert sum(counts.values()) <= X
    counts, _ = check(1024, 1024, 8, graph=True)
    assert max(counts.values()) > 2


def logarithm_bounds(a, n=90):
    w = Fraction(a-1, a+1)
    s = 2 * sum(w**(2*j+1)/(2*j+1) for j in range(n))
    return s, s + 2*w**(2*n+1)/(2*n+1)/(1-w*w)


def overshoot_bounds(d=2048):
    # D[n,q] counts words staying at or below 0. Counts are integers.
    assert (8*Fraction(97, 100)**2 - 4)**2 > 12
    a, b = logarithm_bounds(3)
    c, e = logarithm_bounds(2)
    dlo, dhi = a*3/4-e, b*3/4-c
    surviving = [1]
    powers = [1]
    tilt, expect = 1, 0
    for n in range(1, d+1):
        # E_+ tau = sum_{r>=0} P_+(tau>r).
        expect = 4*expect + tilt
        top = 2**n
        while 3*powers[-1] < top:
            powers.append(powers[-1]*3)
        surviving.append(0)
        for j in range(len(powers)-1, 0, -1):
            surviving[j] += surviving[j-1]
        del surviving[len(powers):]
        tilt = sum(a*b for a, b in zip(surviving, powers))
    prob = Fraction(sum(surviving), 2**d)
    time = Fraction(expect, 4**(d-1))
    tail = Fraction(97, 100)**d*Fraction(100, 3)
    return (prob-tail)/(dhi*(time+tail)), prob/(dlo*time)


def test_gamma_interval():
    lo, hi = overshoot_bounds()
    assert 83183756852216624770 < lo*10**20 <= hi*10**20 < 83183756852216624771


def component_labels(cap):
    """Label directly by the first exit or the least cycle member."""
    answer = {}
    for i in range(1, cap+1):
        y = i
        path = []
        while y <= cap and y not in path:
            path.append(y)
            y = (3*y+1)//2 if y % 2 else y//2
        answer[i] = y if y > cap else min(path[path.index(y):])
    return answer


def test_single_height_entropy_decrements():
    # The ratio is exp(X*(H_old-H_new)). Count only starts <= X.
    old = component_labels(1)
    changed = 0
    for n in range(2, 101):
        new = component_labels(n)
        for X in range(1, n):
            left = Counter(old[x] for x in range(1, X+1))
            right = Counter(new[x] for x in range(1, X+1))
            before = prod(i**i for i in left.values())
            after = prod(i**i for i in right.values())
            if n % 6 == 2 and old[n//2] != old[(2*n-1)//3]:
                a, b = left[old[n//2]], left[old[(2*n-1)//3]]
                assert after*a**a*b**b == before*(a+b)**(a+b)
            else:
                assert after == before
            if after != before:
                changed += 1
                assert after > before
        old = new
    assert changed > 0


if __name__ == "__main__":
    test_gamma_interval()
    test_single_height_entropy_decrements()
    test_minimal_overlap_and_boundaries()
    test_small_integer_caps()
    test_large_first_exit_progressions()
    test_strict_crossings_and_first_cap_only()
    print("X N k exits distinct largest repeated p_k")
    for X, N, k in ((5, 5, 2), (1024, 1024, 2), (1024, 1024, 8),
                    (8191, 12286, 7), (16384, 32768, 10)):
        h, p = check(X, N, k)
        print(X, N, k, sum(h.values()), len(h), max(h.values(), default=0),
              sum(v >= 2 for v in h.values()), p)
