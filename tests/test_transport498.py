"""Finite forward/inverse checks. No asymptotic decision uses these data."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def walk(x, s):
    q, times, odds = 0, [], []
    for j in range(s + 1):
        if x % 2:
            times.append(j)
            odds.append(x)
            q += j < s
            x = 3*x + 1
        x //= 2
    return q, times, odds


def compositions(n, s):
    for t in combinations(range(1, s), n - 1):
        yield tuple(b-a for a, b in zip((0,)+t, t+(s,)))


def test_affine_and_both_rows():
    # Enumerate from binary starts, then recompute from endpoint congruences.
    rows = Counter()
    for x in range(1, 19*2**9, 2):
        q, times, odds = walk(x, 9)
        for n, (s, y) in enumerate(zip(times, odds)):
            if y >= 19 or n == 0:
                continue
            rows[n, y, s, 0] += F(1, x)
            rows[n, y, s, 1] += F(3**n, 2**s*y)
    direct = Counter()
    for s in range(1, 10):
        for n in range(1, s+1):
            for word in compositions(n, s):
                c, mod = 0, 1
                for e in word:
                    c, mod = 2**e*c + mod, 3*mod
                for y in range(1, 19, 2):
                    x, r = divmod((y << s)-c, mod)
                    if r == 0:
                        assert x > 0 and x % 2
                        direct[n, y, s, 0] += F(1, x)
                        direct[n, y, s, 1] += F(mod, 2**s*y)
    assert direct == rows


def test_sources_and_free_clock():
    # Use a finite seed. Retain all times through 9. Each push has a positive delay.
    def push(row, b):
        out = Counter()
        for (x, s), val in row.items():
            t = 3*x + 1
            g = (t & -t).bit_length()-1
            if s+g <= 9:
                out[t >> g, s+g] += val*(F(3*x, t) if b else 1)
        return out

    def free(row):
        out = Counter()
        for (x, s), val in row.items():
            for g in range(1, 10-s):
                out[x, s+g] += val/2**g
        return out

    def diff(a, b):
        out = a.copy()
        out.subtract(b)
        return out

    h = Counter({(x, 0): F(1, x) for x in range(1, 301, 2)})
    rows = [h, h]
    transported = [Counter(), Counter()]
    beta = h
    prev = Counter()
    for n in range(1, 10):
        d = []
        for b in (0, 1):
            nxt = push(rows[b], b)
            assert free(nxt) == push(free(rows[b]), b)
            d.append(diff(nxt, free(rows[b])))
            rows[b] = nxt
        w = Counter({k: v for k, v in d[1].items() if k[0] < 2*3**n})
        f = diff(w, push(prev, 1))
        g = diff(f, diff(push(beta, 1), push(beta, 0)))
        beta, prev = diff(d[1], w), w
        for b in (0, 1):
            transported[b] = push(transported[b], b)
            transported[b].update(f if b else g)
            assert diff(d[b], beta) == transported[b]


def test_boundary_against_inverse_sums():
    # Use small arbitrary common cuts. The exact equalities do not need n^4.
    for cut in (4, 11, 18):
        for s in range(2, 9):
            stars, jumps = Counter(), Counter()
            for x in range(1, cut << s, 2):
                q, times, odds = walk(x, s)
                if odds[q-1] < cut:
                    stars[q] += F(1 if times[-1] == s else -1, x)
                for n in range(1, len(odds)):
                    jumps[n] += F((int(odds[n] < cut)-int(odds[n-1] < cut))
                                  * (1+int(times[n] == s)), x)
            mass = Counter()
            for y in range(1, cut, 2):
                mass[0, 0] += F(1, y)
                for t in range(1, s+1):
                    for n in range(1, t+1):
                        for word in compositions(n, t):
                            z = y
                            for a in word:
                                z, r = divmod((z << a)-1, 3)
                                if r:
                                    break
                            else:
                                mass[n, t] += F(1, z)

            def cumulative(n, t):
                return sum(mass[n, j] - mass[n-1, j]*(1-F(1, 2**(t-j)))
                           for j in range(t+1))

            for n in range(1, s+1):
                assert 2*cumulative(n, s)-cumulative(n, s-1) == stars[n]+jumps[n]


def test_single_slice_and_cancellation_trap():
    # Independent lifts of the bits below s give the same signs and denominators.
    for s in range(1, 13):
        direct = Counter()
        for x in range(1, 2**s, 2):
            q, times, _ = walk(x, s)
            direct[q] += F(1 if times[-1] == s else -1, x)
        for n in range(1, s+1):
            signed = []
            for choices in combinations(range(1, s), n-1):
                a, b = 1, 0
                for j in range(s):
                    if j == 0 or j in choices:
                        a, b = 3*a, 3*b + (1 << j)
                x = (-b*pow(a, -1, 2**s)) % (2**s)
                signed.append(F(1 if ((a*x+b) >> s) % 2 else -1, x))
            assert len(signed) == comb(s-1, n-1)
            assert sum(signed) == direct[n]
            if (s, n) == (9, 5):
                assert sum(1 if z > 0 else -1 for z in signed) == 0
                assert F(-1119, 1000) < direct[n] < F(-1118, 1000)


def test_cut_at_start_and_crossings():
    # Compare the commutator of M518 with the cut made before all dynamics.
    h = Counter({(x, 0): F(1, x) for x in range(1, 221, 2)})

    def advance(data, damp=False):
        out = Counter()
        for (x, u), v in data.items():
            m = 3*x+1
            e = (m & -m).bit_length()-1
            if u+e > 14:
                continue
            out[m >> e, u+e] += v * (F(3*x, m) if damp else 1)
        return out

    def delta(row, previous):
        d = row.copy()
        for (x, u), v in previous.items():
            for e in range(1, 15-u):
                d[x, u+e] -= v / 2**e
        return Counter({k: v for k, v in d.items() if k[1] <= 14})

    def cut(data, size):
        return Counter({k: v for k, v in data.items() if k[0] < size})

    for size in [2, 11, 31, 62, 180]:
        raw, damped, clipped = h, h, cut(h, size)
        prev, beta, estate = Counter(), h, Counter()
        for n in range(1, 6):
            original = advance(raw)
            discounted = advance(damped, True)
            limited = advance(clipped)
            d = delta(original, raw)
            db = delta(discounted, damped)
            bn = Counter({k: v for k, v in db.items() if k[0] >= 2*3**n})
            g = d.copy()
            g.subtract(bn)
            g.subtract(advance(prev))
            estate = advance(estate)
            estate.update(cut(g, size))
            estate.update(advance(cut(beta, size)))
            estate.subtract(cut(advance(beta), size))
            rhs = cut(bn, size)
            rhs.update(estate)
            assert delta(limited, clipped) == rhs
            prev = d.copy()
            prev.subtract(bn)
            beta = bn
            raw, damped, clipped = original, discounted, limited
