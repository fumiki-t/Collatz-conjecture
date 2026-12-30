"""M357–M360 の有限恒等式。密度の極限や無限軌道の主張は検査しない。"""
from collections import Counter
from fractions import Fraction
from itertools import product


def step(t):
    return (3 * t + 1) // 2 if t % 2 else t // 2


def visits(t):
    seen = set()
    while t not in seen:
        seen.add(t)
        yield t
        t = step(t)


def first_odd(t, bound):
    return next((v for v in visits(t) if v <= bound and v % 2), None)


def test_cone_and_returns():
    for size in (8, 31, 91, 215):
        domain = set(range(1, size + 1))
        first_return = {}
        for v in domain:
            z = step(v)
            while z > size:
                z = step(z)
            first_return[v] = z
        image = returns = domain
        rays = [set(visits(v)) for v in (5, 23, 27, 411, 401, 1233)]
        for k in range(1, 18):
            image = {step(v) for v in image}
            returns = {first_return[v] for v in returns}
            cover = set()
            for v in image:
                z = v
                for _ in range(k + 1):
                    while z > size:
                        z = step(z)
                    cover.add(z)
                    z = step(z)
            assert returns <= cover
            assert len(cover) <= (k + 1) * len(image)
            union = set()
            for r, ray in enumerate(rays, 1):
                union.update(ray)
                assert len(union & domain) <= len(image) + k * r
                assert len((ray & domain) - returns) <= k


def test_odd_entry_and_finite_crt():
    # 実数のしきい値条件を整数積で評価し、個々の語の 1/z 和を照合。
    y, low, n = 1600, 101, 5
    parity_words = set()
    for z in range(1, 2 ** n, 2):
        v, word = z, []
        for _ in range(n):
            word.append(v % 2)
            v = step(v)
        parity_words.add(tuple(word))
    assert len(parity_words) == 2 ** (n - 1)
    nonempty = 0
    for gaps in product(range(1, 5), repeat=3):
        modulus = 3 ** len(gaps)
        residues, s, cut = 0, 0, low
        for i, gap in enumerate(gaps, 1):
            s += gap
            residues += 3 ** (i - 1) * pow(2 ** s, -1, modulus)
            cut = max(cut, 3 ** i * y // 2 ** s + 1)
        masses = Counter()
        for z in range(cut, y + 1):
            if z % 2 == 0 or (z - residues) % modulus:
                continue
            v, word = z, []
            for _ in range(n):
                word.append(v % 2)
                v = step(v)
            masses[tuple(word)] += Fraction(1, z)
        nonempty += int(bool(masses))
        # 公差 2^n 3^l の各剰余での調和和の差は先頭項以下。
        totals = [masses[w] for w in parity_words]
        assert max(totals) - min(totals) <= Fraction(1, cut)
    assert nonempty > 10


def test_first_odd_chain():
    for x in range(1, 1401):
        path = list(visits(x))
        for size in (5, 20, 100):
            z = first_odd(x, size)
            earlier = [v for v in path[:path.index(z)] if v <= size]
            assert all(v % z == 0 and (v // z).bit_count() == 1 for v in earlier)
            assert sum(earlier) < 2 * size


def loss(u):
    return Fraction(1, 3 * u + 1) if u % 2 else Fraction(0)


def densities(sources):
    # 有限始点からの到達確率と、減衰を付けた訪問回数の期待値。
    m, h = Counter(), Counter()
    for x in sources:
        path = list(visits(x))
        start = path.index(step(path[-1]))
        cycle_factor = Fraction(1)
        for v in path[start:]:
            cycle_factor *= 1 - loss(v)
        mass = Fraction(1, len(sources))
        weight = mass
        for i, u in enumerate(path):
            m[u] += mass
            h[u] += weight if i < start else weight / (1 - cycle_factor)
            weight *= 1 - loss(u)
    return m, h


def test_entrance_and_flux():
    sources = list(range(301, 383))
    m, h = densities(sources)
    assert sum(loss(u) * h[u] for u in h) == 1
    for bound in (2, 7, 13):
        a = set().union(*(set(visits(j)) for j in range(1, bound + 1)))
        b = set(m) - a
        assert not set(sources) & a
        entry = {u for u in b if step(u) in a}
        assert sum(m[u] for u in entry) == 1
        for u in entry:
            assert m[u] - h[u] == sum(
                loss(w) * h[w] for w in b if u in set(visits(step(w)))
            )
        for size in (6, 10, 25, 47, 90):
            def delta(f):
                return sum(f[u] * ((u <= size) - (step(u) <= size)) for u in b)

            inside = {u for u in entry if step(u) <= size}
            assert -delta(m) == sum(m[u] for u in inside)
            assert -delta(h) == sum(h[u] for u in inside) + sum(
                loss(u) * h[u] for u in b if step(u) in b and step(u) <= size
            )
