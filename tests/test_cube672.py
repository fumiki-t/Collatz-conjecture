"""M672–674. Independent odd iteration checks the residue construction."""
from bisect import bisect_left
from collections import Counter
from itertools import combinations


def cube(n, lo, hi):
    # D = log2(3) - 1. Use the jumps of the floor to avoid rounding.
    floors = [(3**t).bit_length() - 1 for t in range(n + 1)]
    active = [t for t in range(1, n) if floors[t] - floors[t-1] == 2]
    period = 1 << (floors[-1] + 5)
    constant = sum((1 << floors[i])*3**(n-i-1) for i in range(n))
    offset = ((5 << floors[-1]) - constant)*pow(3**n, -1, period) % period
    terms = [(1 << (floors[t]-1))*pow(3**(t+1), -1, period) % period for t in active]

    def residues(part):
        r = [0]
        for term in part:
            r.extend([(x + term) % period for x in r])
        return r

    assert 0 < lo < hi <= period
    split = len(terms)//2
    right = sorted((x, j) for j, x in enumerate(residues(terms[split:])))
    result = {}
    for i, u in enumerate(residues(terms[:split])):
        for wrap in range(3):
            c = offset + u - wrap*period
            left_idx = bisect_left(right, (lo - c,))
            right_idx = bisect_left(right, (hi - c,))
            for v, j in right[left_idx:right_idx]:
                mask = (j << split) + i
                b = [0]*(n+1)
                for idx, t in enumerate(active):
                    b[t] = (mask >> idx) & 1
                assert c + v not in result
                result[c + v] = b
    return result


def trace(x, n):
    values, exponents = [x], [0]
    for _ in range(n+1):
        z = 3*values[-1]+1
        v = (z & -z).bit_length()-1
        values.append(z >> v)
        exponents.append(exponents[-1]+v)
    return values, exponents


def test_short_residue_lists():
    for n in range(1, 10):
        lo, hi = 1, 1 << ((3**n).bit_length()+4)
        family = cube(n, lo, hi)
        direct = {}
        for x in range(lo, hi, 2):
            values, exps = trace(x, n)
            if values[n] % 32 != 5:
                continue
            b = [(3**t).bit_length()-1-exps[t] for t in range(n+1)]
            if b[-1] or not all(v in (0, 1) for v in b):
                continue
            if all(not b[t] or 2*3**t < 3 << exps[t]+b[t] for t in range(1, n)):
                direct[x] = b
        assert family == direct


def test_common_band_triples():
    n = 37
    lo, hi = (3**n+34)//35, (2*3**n+68)//69
    family = cube(n, lo, hi)
    assert len(family) == 41
    observed = set()
    words = []
    for x, b in family.items():
        assert lo <= x < hi
        values, exps = trace(x, n)
        assert exps[-1] - exps[-2] == 4
        assert all(1 <= v-u <= 3 for u, v in zip(exps[:n], exps[1:]))
        for t, y in enumerate(values[:-1]):
            assert (3**t).bit_length()-1-exps[t] == b[t]
            assert y > 0 and y % 2
            observed.add(y)
        words.append((x, values[n], b, [y << v for y, v in zip(values[:-1], exps)]))
    m = min(observed)
    assert len(observed) == 1558 and m == min(family)
    assert 100*max(observed) < 297*m
    assert 3**(n-1) < 21*m <= 3**n
    by_label, by_sum, count = {}, {}, Counter()
    disjoint = False
    first = {}
    for u, v, w in combinations(words, 3):
        label = tuple(map(sum, zip(u[2], v[2], w[2])))
        terminal = u[1]+v[1]+w[1]
        weighted = tuple(map(sum, zip(u[3], v[3], w[3])))
        assert by_label.setdefault(label, terminal) == terminal
        assert weighted[0] == u[0]+v[0]+w[0]
        assert by_sum.setdefault(terminal, (label, weighted)) == (label, weighted)
        count[terminal] += 1
        starts = {u[0], v[0], w[0]}
        disjoint |= first.setdefault(terminal, starts).isdisjoint(starts)
    assert disjoint and sum(count.values()) == 10660
    assert len(count) == 10007 and max(count.values()) == 4
