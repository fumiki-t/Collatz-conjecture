"""Finite integer and rational checks for M475--M479; no limit is tested."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def exit_labels(N):
    # Follow the forward edges, marking a cycle by its least integer.
    result = {}
    for x in range(1, N+1):
        y, path = x, []
        while y <= N and y not in path:
            path.append(y)
            y = step(y)
        result[x] = y if y > N else min(path[path.index(y):])
    return result


def components(N):
    # Incremental unions in the undirected graph, independent of exit labels.
    roots = list(range(N+1))

    def find(x):
        while roots[x] != x:
            x = roots[x]
        return x

    for n in range(2, N+1):
        if n % 2 == 0:
            roots[find(n)] = find(n//2)
        if n % 3 == 2:
            roots[find(n)] = find((2*n-1)//3)
    return {x: find(x) for x in range(1, N+1)}


def test_475_arithmetic_and_prefixes():
    # 0.41 < mu < 0.42 and the conservative height margin in (3).
    assert 2**158 < 3**100 < 2**159
    assert (1+F(1, 410))*(2001-82)/1999 < F(98, 100)
    assert 3**50 < 2**600  # Q/X is small enough for the exceptional orbit.
    for k, h in product(range(1, 7), range(1, 4)):
        Q = 3**h
        # One complete set of n modulo 2**(k+1) Q.
        counts = Counter()
        for y in range(1, (1 << k)*Q+1):
            n = 2*y
            v = y
            word = []
            for _ in range(k):
                word.append(v % 2)
                v = step(v)
            counts[n % Q, tuple(word)] += 1
        assert len(counts) == (1 << k)*Q and set(counts.values()) == {1}


def test_476_finite_maximum_decomposition():
    # The probability of a zero maximum for the remaining tail depends on l.
    c = []
    for k in range(12):
        maxima = Counter()
        for w in product((0, 1), repeat=k):
            p = F(1)
            path = [p]
            for bit in w:
                p *= F(1+2*bit, 2)
                path.append(p)
            assert path.count(max(path)) == 1
            maxima[max(path)] += 1
        c.append(F(maxima[1], 2**k))
        if k:
            assert c[k] == F(sum(t for a, t in old.items() if a < 2), 2**k)
        old = maxima
        for A in (1, F(3, 2), F(9, 4), 2, 5):
            lhs = sum((F(t, 2**k)/a for a, t in maxima.items()
                       if a > 1 and a >= A), F())
            rhs = F()
            for length in range(1, k+1):
                for w in product((0, 1), repeat=length):
                    q = 0
                    for i, bit in enumerate(w, start=1):
                        q += bit
                        if 3**q <= 2**i:
                            break
                    else:
                        if 3**q >= 2**length*A:
                            rhs += c[k-length] / 3**q
            assert lhs == rhs


def reverse_count(a, h, A):
    # On the 3-adic side negative representatives are allowed.
    current = [(a, 1)]
    count = 0
    for i in range(1, h+1):
        new = []
        for x, mult in current:
            if mult > 2**i:
                new.append((2*x, mult))
            if (2*x-1) % 3 == 0 and 3*mult > 2**i:
                new.append(((2*x-1)//3, 3*mult))
        count += sum(g >= A*2**i for x, g in new)
        current = new
    return count


def test_477_prefixes_legal_and_endpoints():
    for h in range(1, 6):
        Q = 3**h
        for n in range(12*Q+2, 14*Q, 6):
            hits = set()
            for x in range(1, n):
                y = x
                for _ in range(h):
                    y = step(y)
                    if y >= n:
                        if y == n:
                            hits.add(x)
                        break
            for A in (F(1), F(3, 2), F(2), F(9, 4)):
                assert n > A.numerator*Q
                assert sum(x*A <= n for x in hits) == reverse_count(n % Q, h, A)


def test_478_both_directions_and_entropy():
    cases = set()
    for N in range(2, 111):
        old, new = components(N-1), components(N)
        before = exit_labels(N-1)
        # Old exit n is precisely the side that came from x_n.
        if N % 6 == 2:
            assert {x for x in old if before[x] == N} == {
                x for x in old if old[x] == old[(2*N-1)//3]
            }
        for X in (1, N//2, N-1):
            left = Counter(old[i] for i in range(1, X+1))
            right = Counter(new[i] for i in range(1, X+1))
            ratio = F(prod(v**v for v in right.values()),
                      prod(v**v for v in left.values()))
            if N % 6 != 2 or old[N//2] == old[(2*N-1)//3]:
                assert ratio == 1
                continue
            a, b = old[(2*N-1)//3], old[N//2]
            k, l = left[a], left[b]
            assert ratio == F((k+l)**(k+l), k**k*l**l)
            for z in range(1, min(32, N)):
                gained = right[new[z]] - left[old[z]]
                if old[z] == b:
                    assert gained == k
                    cases.add("right")
                elif old[z] == a:
                    assert gained == l
                    cases.add("left")
                else:
                    assert gained == 0
                    cases.add("neither")
    assert cases == {"right", "left", "neither"}


def test_479_two_ends_and_missing_mass():
    Q, h = 3**5, 5
    for lo, mid, hi in ((1, F(11, 10), F(3, 2)), (F(3, 2), 2, F(9, 4))):
        for K in (1, 2, 10):
            omitted = tail = total_gap = 0
            for a in range(Q):
                lower, j, upper = (reverse_count(a, h, A) for A in (hi, mid, lo))
                assert lower <= j <= upper
                if not (1 <= lower == upper <= K):
                    omitted += j
                if j > K:
                    tail += j
                total_gap += upper-lower
            assert omitted <= tail + K*total_gap
