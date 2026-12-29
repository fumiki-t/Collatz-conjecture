"""Finite identities for M224--M232. No inference of asymptotic truth."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def inverse(y, length):
    """All legal ordered paths, in literal integer reverse steps."""
    yield (), y
    if length:
        for word, v in inverse(2 * y, length - 1):
            yield (0,) + word, v
        if y % 3 == 2:
            for word, v in inverse((2 * y - 1) // 3, length - 1):
                yield (1,) + word, v


def gains(a):
    g = F(1)
    yield g
    for i in a:
        g *= F(3**i, 2)
        yield g


def test_m225_common_representative_and_spacing():
    groups_seen = 0
    for d in (1, 2, 3):
        threshold = 2**d
        for z in range(1, 82):
            groups = defaultdict(list)
            for u in range(1, 6 * threshold + 1):
                y = u + 2**d * z
                for a, w in inverse(y, 8):
                    if not a:
                        continue
                    g = list(gains(a))
                    if max(g[:-1]) < threshold <= g[-1]:
                        assert 0 <= y / g[-1] - w <= F(len(a), 3)
                        assert min(list(gains(a[::-1]))[1:]) > 1
                        groups[len(a), sum(a)].append(w)
            for (length, _), sources in groups.items():
                assert len(set(sources)) == len(sources) <= 7 + F(length, 3)
                groups_seen += len(sources) > 1
    assert groups_seen > 0


def test_m225_first_passage_fibres():
    # Directly condition on a *single* path and exhaust two more digits.
    seen = 0
    for d in (0, 1, 2):
        for v in (1, 4, 8):
            for z in range(9):
                for a, _ in inverse(2 + v * (z + 81), 6):
                    g = list(gains(a))
                    if g[-1] < 2**d or max(g[:-1], default=0) >= 2**d:
                        continue
                    q = sum(a)
                    roots = []
                    for i in range(9):
                        y = 2 + v * (z + 81 + i * 3**q)
                        for bit in a:
                            if bit:
                                assert y % 3 == 2
                                y = (2 * y - 1) // 3
                            else:
                                y *= 2
                        roots.append(y % 9)
                    assert sorted(roots) == list(range(9))
                    seen += d > 0
    assert seen > 0


def test_m226_integer_copies_and_period():
    for h in range(1, 7):
        period = 2 * 3**(h - 1)
        for b in (1, 2, 3):
            law = Counter()
            for m in range(2 * h + 3, 2 * h + 3 + period):
                y = b + 2**m
                paths = dict(inverse(y, h))
                assert len(set(paths.values())) == len(paths)
                assert {a for a, v in paths.items() if v < y} == {
                    a for a in paths if 3**sum(a) > 2**len(a)
                }
                law[y % (3**h)] += 1
                for word, v in paths.items():
                    for bit in reversed(word):
                        assert v % 2 == bit
                        v = step(v)
                    assert v == y
            assert set(law.values()) == {1}
            assert sorted(law) == [i for i in range(3**h) if (i - b) % 3]


def test_m226_two_part_jensen():
    for e in (0, 1):
        t1, q1, t2, q2 = 5, 4, 4, 2
        mod = 3**(q1 + q2)
        # e=0 needs y=2 mod 3 and e=1 needs y=1 mod 3.
        avoid = 2 if e else 1
        counts = []
        for y in range(1, mod + 1):
            if y % 3 == avoid:
                continue
            counts.append(sum(
                len(a) == t1 + t2 and a[:e+1] == (0,) * e + (1,)
                and sum(a[:t1]) == q1 and sum(a[t1:]) == q2 and v < y
                for a, v in inverse(y, t1 + t2)
            ))
        for s in (1, 2, 3, 5):
            lhs = F(sum(c**s for c in counts), len(counts))
            rhs = (comb(t1-e-1, q1-1) * F(3, 2 * 3**q1)
                   * F(comb(t2, q2), 3**q2)**s)
            assert lhs >= rhs
            if s == 1:
                assert lhs == rhs


def test_m227_and_m232_change_of_measure_at_first_hit():
    for h in range(4, 10):
        for b in (F(3, 2), F(2)):
            direct = F()
            tilted = F()
            for n in range(1, h+1):
                for word in product((0, 1), repeat=n):
                    g = list(gains(word))
                    if max(g) <= b or g[-1] < 1:
                        continue
                    l = next(i for i, u in enumerate(g) if u > b)
                    direct += F(1, 3**sum(word))
                    p = F(3**sum(word[:l]), 4**l) * F(1, 2**(n-l))
                    tilted += p / (g[l] * g[-1])
            assert direct == tilted > 0


def energy(p):
    return (3 * sum(x*x for x in p) - 1) / 2


def test_m229_one_digit_product():
    points = [(F(i,6), F(j,6), F(6-i-j,6))
              for i in range(7) for j in range(7-i)]
    for p, q in product(points, repeat=2):
        for unit in (1, 2):
            r = [sum(p[i]*q[(k-unit*i) % 3] for i in range(3)) for k in range(3)]
            assert energy(r) == energy(p)*energy(q)


def project(mass, mod):
    out = defaultdict(F)
    for k, x in mass.items():
        out[k % mod] += x
    return out


def conditional_j(mass, l):
    low = project(mass, 3**l)
    high = project(mass, 3**(l+1))
    return sum(m * energy([high[i+j*3**l] / m for j in range(3)])
               for i, m in low.items() if m)


def test_m229_geometric_law_and_nontrivial_conditioning():
    mass = {0: F(1)}
    j = []
    for n in range(1, 6):
        mod = 3**n
        period = 2 * mod // 3
        nxt = defaultdict(F)
        for e in range(1, period+1):
            a = pow(2, -e, mod)
            p = F(2**(period-e), 2**period-1)
            for u, weight in mass.items():
                nxt[a * (1+3*u) % mod] += weight*p
        assert sum(nxt.values()) == 1
        assert project(nxt, mod // 3) == mass
        mass = nxt
        j.append(conditional_j(mass, n-1))
    assert all(a >= b for a,b in zip(j,j[1:]))
    strict = False
    for l in range(2, 5):
        mod = 3**(l+1)
        k_upper = F(1)
        for t in range(2, 42):
            law = defaultdict(F)
            for e in range(1,t):
                law[(pow(2,-e,mod)+3*pow(2,-t,mod)) % mod] += F(1,t-1)
            k_upper -= F(t-1, 2**t)*(1-conditional_j(law,l))
        assert j[l] <= k_upper*j[l-2]
        strict |= k_upper < 1
    assert strict


def test_m230_first_hit_digit_overlap_and_weights():
    stopped = defaultdict(list)
    for n in range(1, 10):
        for t in range(n, 15):
            if not 2 * 2**t < 3**n <= 3 * 2**t:
                continue
            for initial in combinations(range(1, t), n-1):
                if any(3**i > 2 * 2**a for i,a in enumerate(initial, 1)):
                    continue
                num = sum(3**i * 2**(t-a) for i,a in enumerate(initial + (t,)))
                key = num * pow(2, -t, 3**n) % 3**n
                stopped[n,key].append((t,F(num,3**n)))
    overlap = False
    for n,key in stopped:
        weights = F()
        lengths = [i for i in range(1,n+1) if (i,key % 3**i) in stopped]
        overlap |= len(lengths)>1
        for i in lengths:
            row = stopped[i,key % 3**i]
            assert len({t for t,v in row}) == 1
            a = sorted(v for t,v in row)
            assert all((v-u).denominator == 1 and v-u >= 1 for u,v in zip(a,a[1:]))
            weights += sum(1 / ((1+v)*(1+i-min(lengths)))**2 for v in a)
        assert weights < 4
    assert overlap
