"""Finite checks of the barrier identities and periodicity argument, M559–561."""
from itertools import product


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def hit(x, b):
    visited = set()
    while x < b:
        if x in visited:
            return None, None
        visited.add(x)
        x = step(x)
    return len(visited), x


def test_simultaneous_higher_barriers():
    observed = 0
    late = 0
    for m in range(1, 11):
        Y = 1 << m
        for x in range(Y, 2*Y):
            t, z = hit(x, 2*Y)
            if t is None:
                continue
            late += int(t >= m)
            for b in (2*Y, 2*Y+1, 2*Y+2, 4*Y, 8*Y, 64*Y):
                s, endpoint = hit(x, b)
                delay = None if s is None else s-t
                assert (delay, endpoint) == hit(z, b)
                observed += 1
    assert observed > 1000 and late > 20


def test_even_target_vs_adjacent_times_and_reverse_tree():
    # The tree is stopped at its first outward edge, not at a parity count.
    for Y in range(2, 128):
        exact = set()
        for x in range(Y, 2*Y):
            t, z = hit(x, 2*Y)
            s, _ = hit(x, 2*Y+1)
            assert (z == 2*Y) == (t is not None and (s is None or t < s))
            if z == 2*Y:
                exact.add(x)
        frontier, seen = [2*Y], set()
        while frontier:
            w = frontier.pop()
            assert w not in seen
            seen.add(w)
            if w < Y:
                frontier.append(2*w)
            if w % 3 == 2:
                frontier.append((2*w-1)//3)
        assert {w for w in seen if Y <= w < 2*Y} == exact
        assert bool(exact) == (Y % 3 == 1)


def test_overlapping_short_period_windows():
    # Both directions: if p, q windows coincide on p+q sites, the two
    # infinite periodic extensions agree on the whole period p*q.
    for N in range(1, 6):
        words = [bits for h in range(1, N+1) for bits in product((0, 1), repeat=h)]
        for a, b in product(words, repeat=2):
            p, q = len(a), len(b)
            if all(a[(i+1) % p] == b[i % q] for i in range(3*N-1)):
                assert all(a[(i+1) % p] == b[i % q] for i in range(p*q))


def test_two_step_threshold_near_a_record():
    for x in range(2, 85):
        top = v = x
        for _ in range(90):
            v = step(v)
            if v > top:
                Y = top//2
                left = hit(x, 2*Y)[1]
                right = hit(x, 2*Y+2)[1]
                assert left <= top < v <= right
                top = v


def _hit(x, level):
    seen = set()
    while x < level and x not in seen:
        seen.add(x)
        x = (3*x+1)//2 if x % 2 else x//2
    if x < level:
        return None, level
    return len(seen), x


def test_late_exit_variation_and_shift():
    shifts = 0
    for X in (8, 16, 31, 64, 127):
        K = (X.bit_length()-1)//2
        data = {
            y: {x: _hit(x, 2*y) for x in range(y, 2*y)}
            for y in range(X, 3*X+1)
        }
        late = {
            y: {x: (h, z) for x, (h, z) in row.items() if h is not None and h >= K}
            for y, row in data.items()
        }
        total_max = 0
        for x in range(X, 4*X):
            I = [y for y in range(X, 2*X+1) if x in late[y]]
            if not I:
                continue
            assert I == list(range(min(I), max(I)+1))
            f = [0]+[late[y][x][1]-2*y for y in I]+[0]
            assert sum(abs(b-a) for a, b in zip(f, f[1:])) <= 4*len(I)+2*max(f)
            total_max += max(f)
            Y = I[max(range(len(I)), key=lambda j: f[j+1])]
            h, z = late[Y][x]
            for y in range(Y, z//2+1):
                if x < y:
                    assert late[y][2*x] == (h+1, z)
                    shifts += 1
                else:
                    assert late[y][x] == (h, z)
        assert total_max <= 4*sum(map(len, late.values()))
        for y in range(X, 2*X):
            changed = 0
            for x in range(y+1, 2*y):
                h, z = data[y][x]
                hh, zz = data[y+1][x]
                assert z <= zz
                if h is not None and h < K:
                    if (hh, zz) != (h, z):
                        assert z in (2*y, 2*y+1)
                        changed += 1
                else:
                    assert hh is None or hh >= K
            assert changed <= 2*(2**K-1)
    assert shifts > 0


def test_best_denominator_separation():
    # With p nearest to q*log_2(3), the multiplicative error 2^||q alpha||
    # can be compared exactly with 2^(1/(2Q)) by taking powers.
    from fractions import Fraction
    errors = []
    records = []
    for q in range(1, 161):
        a = 3**q
        p = a.bit_length()-1
        if a*a > 2**(2*p+1):
            p += 1
        error = Fraction(max(a, 2**p), min(a, 2**p))
        if not errors or error < min(errors):
            records.append(q)
            assert all(e**(2*q) > 2 for e in errors)
        errors.append(error)
    assert records == [1, 2, 5, 12, 41, 53]
