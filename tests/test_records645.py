"""M645–653. Finite identities only. No assumptions on infinite forward orbits."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def records_module():
    rel = Path("research/notes/threshold-20261231/records.py")
    for root in (Path(__file__).resolve().parents[1], Path.cwd(), Path.cwd() / "repo"):
        if (root / rel).is_file():
            return run_path(str(root / rel))
    raise FileNotFoundError(rel)


def readout(m, k=None, cap=None):
    """In increasing v, the accumulator at g(v) contains only strictly lower w."""
    x = 2 ** m
    k = m if k is None else k
    cap = m ** 3 if cap is None else cap
    g, r, _, _ = records_module()["tables"](3 * x)
    sums = defaultdict(F)
    h = a = total = F(0)
    for v in range(1, 2 * x):
        if r[v] < k:
            continue
        if v >= x and r[v] <= cap:
            h += F(r[v], x)
        n = g[v]
        if n > 3 * x:
            continue
        b = F(r[v], v)
        if v >= x:
            total += b * sums[n]
            if r[v] <= cap:
                a += b * sums[n]
        sums[n] += b
    return h, a, total


def direct(bound):
    """Use running maxima, no parent or union-find reuse."""
    starts = defaultdict(list)
    nxt = {}
    for x in range(1, bound + 1):
        current, peak, seen = x, 0, set()
        while current <= bound and current not in seen:
            if current > peak:
                if peak:
                    assert nxt.setdefault(peak, current) == current
                starts[current].append(x)
                peak = current
            seen.add(current)
            current = step(current)
    return starts, nxt


def test_pair_accumulation():
    extra = big = 0
    for m in (3, 5, 7, 9, 11, 13):
        x = 2 ** m
        starts, nxt = direct(3 * x)
        smaller = defaultdict(list)
        for v, n in nxt.items():
            smaller[n].append(v)
        for k, cap in ((m, m ** 3), (2, 4), (1, m ** 3)):
            h = a = total = raw = F(0)
            for v in range(x, 2 * x):
                rv = len(starts[v])
                if rv < k:
                    continue
                if rv <= cap:
                    h += F(rv, x)
                if v not in nxt:
                    continue
                n = nxt[v]
                for w in smaller[n]:
                    rw = len(starts[w])
                    if w >= v or rw < k:
                        continue
                    assert 2 * w >= n and n <= 3 * x
                    raw += F(rv * rw, n * n)
                    total += F(rv * rw, v * w)
                    if rv <= cap:
                        a += F(rv * rw, v * w)
            assert (h, a, total) == readout(m, k, cap)
            assert total / 4 <= raw <= total
            extra += a < total
            big += a > 0 and k > 1
    assert extra and big


def inverse_symbolic(y, j, i=0, q=0):
    if i and 3 ** q <= 2 ** i:
        return 0
    if i == j:
        return 1
    c = 1 + inverse_symbolic(2 * y, j, i + 1, q)
    if y % 3 == 2:
        c += inverse_symbolic((2 * y - 1) // 3, j, i + 1, q + 1)
    return c


def inverse_direct(y, j):
    level = {y}
    all_nodes = set(level)
    for _ in range(j):
        parents = set()
        for z in level:
            if 2 * z < y:
                parents.add(2 * z)
            if z % 3 == 2:
                parents.add((2 * z - 1) // 3)
        assert not (all_nodes & parents)
        all_nodes.update(parents)
        level = parents
    return len(all_nodes)


def test_early_inverse_words():
    for j in range(1, 10):
        modulus = 3 ** j
        for r in range(modulus):
            y = 2 * modulus + r
            assert inverse_direct(y, j) == inverse_symbolic(r, j)


def test_inverse_passage_probabilities():
    count = 0
    for l in range(6, 16):
        for bits in product((0, 1), repeat=l):
            top = 0
            q = 0
            for j, bit in enumerate(bits, 1):
                q += bit
                if not top:
                    if 3 ** q <= 2 ** j:
                        break
                    if 3 ** q >= 2 ** (j + 3):
                        top, cut = j, q
                elif 3 ** q <= 2 ** (j + 2):
                    if j == l:
                        a = F(3 ** cut, 2 ** top)
                        b = F(3 ** (q - cut), 2 ** (j - top))
                        assert 8 <= a < 16 and 2 < a * b <= 4
                        assert F(3 ** cut, 4 ** top) / (a * a) == F(1, 3 ** cut)
                        assert F(1, 2 ** (j - top)) / b == F(1, 3 ** (q - cut))
                        count += 1
                    break
    assert count > 10


def until(x, n):
    path = [x]
    while path[-1] != n:
        path.append(step(path[-1]))
        assert max(path) <= n and len(path) <= n
    return path


def strict_records(path):
    seen = []
    for z in path:
        if not seen or seen[-1] < z:
            seen.append(z)
    return seen


def test_ordered_restarts():
    # Arbitrary restart times, including y's restart *after* w.
    starts, nxt = direct(384)
    crossed = 0
    for v, n in nxt.items():
        for w, other in nxt.items():
            if n != other or w >= v:
                continue
            for x in starts[v][:3]:
                xp = until(x, n)
                for y in starts[w][:3]:
                    yp = until(y, n)
                    a = xp.index(v)
                    b = yp.index(w)
                    for i in sorted({0, a // 2, a}):
                        for j in sorted({0, b, b + 1, len(yp) - 1}):
                            left = strict_records(xp[i:])
                            right = strict_records(yp[j:])
                            assert left[-2:] == [v, n]
                            assert len(right) == 1 or right[-2] <= w
                            assert min(set(left) & set(right)) == n
                            crossed += b < j < len(yp) - 1
    assert crossed


def test_recenter_in_odd_progression():
    for j in range(1, 7):
        p = [inverse_symbolic(y, j) for y in range(3 ** j)]
        for v0 in range(1, 2 ** j + 1):
            q = 0
            y0 = v0
            for _ in range(j):
                q += y0 & 1
                y0 = step(y0)
            total = 0
            for k in range(3 ** j):
                v = v0 + 2 ** j * k
                y = v
                for _ in range(j):
                    y = step(y)
                assert y == y0 + 3 ** q * k
                total += p[v % len(p)]
            assert total == sum(p)


if __name__ == "__main__":
    for i in (5, 9, 12, 15):
        h, a, total = readout(i)
        print(i, float(h), float(a), float(total))
