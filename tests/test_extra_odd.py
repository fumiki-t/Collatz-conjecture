"""Small exact regressions for M161--M169. No external input is certified."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def step(x):
    return (3*x+1 if x % 2 else x)//2


def trace(x, t):
    w = []
    for _ in range(t):
        w.append(x % 2)
        x = step(x)
    return x, tuple(w)


def erase(z):
    return 3*z+(z & -z)


def rep(bits):
    x = 0
    for i, bit in enumerate(bits):
        if trace(x, i)[0] % 2 != bit:
            x += 2**i
    return x or 2**len(bits)


def seeds():
    yield from range(1, 80)
    for m in range(1, 10):
        yield 2**m-1
        yield 8**m-5
    for r in range(1, 5):
        for blocks in product(('110', '111'), repeat=r):
            yield rep(tuple(map(int, ''.join(blocks))))
        for s in range(1, 5):
            yield rep(tuple(map(int, '11101'*r+'1100'*s)))


def inverse(y, t):
    paths = {y: 0}
    for _ in range(t):
        prev = {2*v: q for v, q in paths.items()}
        prev.update({(2*v-1)//3: q+1 for v, q in paths.items() if v % 3 == 2})
        paths = prev
    return paths


def test_erase_first_one():
    for x in seeds():
        y, w = trace(x, 36)
        i = w.index(1)
        assert trace(erase(x), 36) == (y, (0,)*(i+1)+w[i+1:])
    for w in range(1, 1025):
        actual = [v for v in range(1, w//3+1) if erase(v) == w]
        possible = [(w-2**f)//3 for f in range(10)
                    if w % 2**(f+1) == 0 and (w-2**f) % 3 == 0]
        assert sorted(possible) == actual
        assert bool(actual) == (w % 12 in [4, 8, 10])


def test_gain_criterion_and_boundary():
    assert 8 % 12 == 8 and inverse(4, 1) == {8: 0}
    for y in range(1, 43):
        for t in range(2, 12):
            paths = inverse(y, t)
            top = max(paths.values())
            assert set(paths.values()) == set(range(top+1))
            for q in range(top+1):
                peers = [z for z, r in paths.items() if r == q]
                assert (q < top) == any(z % 12 in (4, 8, 10) for z in peers)
    assert all(trace(167, i)[0] != trace(1, i)[0] for i in range(43))
    for x, q in [(1, 22), (167, 23)]:
        y, w = trace(x, 43)
        assert (y, sum(w)) == (2, q)
    assert erase(167) == 502


def table(depth):
    # A shortest path need not preserve a unit at its very last step.
    rows = [{0: 0}]
    for n in range(1, depth+1):
        d = 3**(n-1)
        last = rows[-1]
        row = {}
        for y in range(1, 3*d):
            if y % 3 == 0:
                continue
            costs = []
            for e in range(1, 4*n+1):
                v, rem = divmod((y << e)-1, 3)
                if not rem and v % d in last:
                    costs.append(e+last[v % d])
            row[y] = min(costs)
        rows.append(row)
    return rows


def test_full_range_and_direct_forward():
    rows = table(9)
    assert [max(a.values()) for a in rows] == [0, 2, 6, 9, 11, 14, 16, 18, 20, 22]
    for n, row in enumerate(rows[1:], 1):
        limit = max(row.values())
        assert comb(limit, n) >= 2*3**(n-1)
        assert set(row.values()) == set(range(n, limit+1))
        assert all(row[2*y % 3**n] >= l-1 for y, l in row.items())
    # Independent forward enumeration, all parity words up to length 11.
    seen = {}
    for t in range(1, 12):
        for x in range(1, 2**t+1):
            y, w = trace(x, t)
            n = sum(w)
            if 1 <= n <= 4:
                seen.setdefault((n, y % 3**n), t)
    assert seen == {(n, y): v for n in range(1, 5) for y, v in rows[n].items()}


def test_every_requested_count_with_power_terminal():
    rows = table(8)
    for t in range(1, 8):
        threshold = max(n for n, row in enumerate(rows) if max(row.values()) <= t)
        for q in range(threshold, t+1):
            j = next(j for j in range(2*3**q)
                     if rows[q+1][pow(2, j, 3**(q+1))] > t and
                     (q == threshold or rows[q][pow(2, j, 3**q)] == t))
            y = 2**j
            paths = inverse(y, t)
            assert max(paths.values()) == q
            x = next(z for z in paths if paths[z] == q)
            assert q == threshold or x % 2
            for i in range(t+1):
                v, w = trace(x, i)
                assert sum(w) == max(inverse(v, i).values())


def test_entropy_and_six_step_choice():
    assert 100**100 < 61**61*39**39*3**61 and 3**61 < 2**100
    for v in range(1, 100, 2):
        if v % 3:
            y = (3*v+1)//2
            u = 64*v+21
            assert u % 3 == v % 3
            assert trace(u, 7) == (y, (1,)+(0,)*6)


def test_moving_bottom_on_finite_inverse_classes():
    for y in range(1, 60):
        for t in range(1, 12):
            now, nxt = inverse(y, t), inverse(y, t-1)
            top, after = max(now.values()), max(nxt.values())
            a = {v for v, q in now.items() if q == top}
            b = {v for v, q in nxt.items() if q == after}
            e = int(any(v % 3 == 2 for v in b))
            assert top == after+e
            assert (all(v % 2 for v in a) if e else {2*v for v in b} <= a)
            assert F(2**(t-1)*y, 3**after) == F(3**e*2**t*y, 2*3**top)


def test_shifted_integer_intervals():
    for t in range(2, 8):
        for x in range(1, 2**t+1):
            y, w = trace(x, t)
            r = sum(w)
            B = F(y)-F(x*3**r, 2**t)
            assert 0 <= B < 3**r
            for j in range(-1, 2):
                q = r+j
                if q < 0:
                    continue
                X = 7*2**t
                end = F(X)*F(3)**j
                actual = {trace(u, t)[0] for u in range(x, int(end)+1, 2**t)}
                Y = F(X*3**q, 2**t)
                assert Y == end*3**r/2**t
                mod = 3**r
                admissible = {v for v in range(y % mod, int(Y+B)+1, mod)}
                assert actual == {v for v in admissible if B < v <= Y+B}
                assert len(actual ^ {v for v in admissible if 0 < v <= Y}) <= 2
                m = min(q, r, 2)
                assert F(3)**(m-r)/end == F(3)**(m-q)/X


def test_binomial_difference_local_control():
    for n in [9, 16, 45, 128, 251, 512]:
        mass = [comb(n, i) for i in range(n+1)]
        for k in range(4):
            def p(i):
                return mass[i] if 0 <= i <= n else 0
            h = (k+1)*isqrt(n)
            for a in range(-k, n+1):
                delta = sum((-1)**i*comb(k, i)*p(a+i) for i in range(k+1))
                total = sum(p(a+j) for j in range(-h, h+1))
                assert n**(k+1)*delta**2 <= (128*total)**2


def test_three_lifts_and_sharp_finite_delay():
    assert inverse(5, 4) == {80: 0, 26: 1, 24: 1}
    for t in range(1, 9):
        for x in range(1, 2**t):
            y, w = trace(x, t)
            q = sum(w)
            delay = max((v & -v).bit_length()-1
                        for v, j in inverse(y, t).items() if j == q)
            gain = []
            for i in range(6):
                u, bits = trace(x+2**t*i, t)
                assert bits == w and u == y+3**q*i
                gain.append(max(inverse(u, t).values()) > q)
            assert gain[:3] == gain[3:]
            count = sum(gain[:3])
            assert (count == 0) == (delay == 0)
            assert count >= sum(delay >= a for a in (1, 2, 4))
