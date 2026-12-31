"""M575–589. Finite regression tests. Forward traces independent of the tables."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import runpy

NOTES = Path(__file__).resolve().parents[1] / "research/notes/threshold-20261231"
MODULE = runpy.run_path(str(NOTES / "records.py"))


def step(x):
    return x // 2 if not x % 2 else 3 * (x // 2) + 2


def independent(limit):
    cnt, first, area, higher = Counter(), {}, Counter(), {}
    maxima = Counter()
    for start in range(1, limit + 1):
        z, peak, seen = start, 0, set()
        while z <= limit and z not in seen:
            if z > peak:
                first.setdefault(z, start)
                cnt[z] += 1
                if peak:
                    area[z] += z - peak
                    assert higher.setdefault(peak, z) == z
                peak = z
            seen.add(z)
            z = step(z)
        maxima[peak] += 1
        assert higher.setdefault(peak, limit + 1) == limit + 1
    return cnt, first, area, higher, maxima


def test_direct_partition():
    for limit in [*range(1, 135), 255, 511, 1024, 4097, 8193]:
        g, r, a, i = MODULE["tables"](limit)
        cnt, first, area, higher, peaks = independent(limit)
        inc = 0
        for z in range(1, limit + 1):
            assert (g[z], r[z], a[z], i[z]) == (higher[z], cnt[z], first[z], area[z])
            assert peaks[z] == (r[z] if g[z] > limit else 0)
            assert 0 <= 3 * i[z] <= (z + 1) * (r[z] - 1)
            if g[z] <= limit:
                assert z < g[z] and 2 * g[z] <= 3 * z + 1
            else:
                inc += r[z] ** 2
        assert sum(i) == sum(z * c for z, c in peaks.items()) - limit*(limit+1)//2
        assert inc == sum(c * c for c in peaks.values())
        cutoff = limit.bit_length() - 1
        mass = sum(Fraction(c, z) for z, c in peaks.items()
                   if c > cutoff and 3*z >= 2*limit)
        assert MODULE["readout"](limit, cutoff) == (
            mass, inc, sum(cnt[z]*area[z] for z in cnt))


def test_adversarial_records():
    limit = 2**17
    g, r, a, area = MODULE["tables"](limit)
    assert (r[8], a[8], area[8]) == (4, 3, 8)
    assert g[4] == limit+1 and g[6] == g[5] == 8
    seeds = {2**m - 1 for m in range(1, 18)} | {8**m - 5 for m in range(1, 6)}
    words = {''.join(bits) for m in range(1, 6)
             for bits in product(("110", "111"), repeat=m)}
    words |= {"11101"*s + "1100"*t for s, t in product(range(4), repeat=2)
              if 0 < 5*s + 4*t <= 17}
    for word in words:
        # Lift one parity bit at a time, then verify the actual itinerary.
        start = 0
        for j, bit in enumerate(word):
            y = start
            for _ in range(j):
                y = step(y)
            if y % 2 != int(bit):
                start += 1 << j
        z = start
        for bit in word:
            assert z % 2 == int(bit)
            z = step(z)
        seeds.add(start)
    for x in seeds:
        z = step(x)
        seen = {x}
        while z < x and z not in seen:
            seen.add(z)
            z = step(z)
        assert g[x] == (z if x < z <= limit else limit + 1)
    # Inverse closure alone is insufficient for local proportionality in M581.
    s = {3 << j for j in range(16)}
    assert all(y in s for y in range(1, limit + 1) if step(y) in s)
    assert 3 in s and step(3) not in s


def test_crossing_area():
    limit = 1400
    g, r, _, area = MODULE["tables"](limit)
    for start in range(1, limit//4 + 1):
        y, peaks = start, [start]
        seen = set()
        while y <= limit and y not in seen:
            if y > peaks[-1]:
                peaks.append(y)
            seen.add(y)
            y = step(y)
        if y <= limit:
            continue
        assert 3*peaks[-1] >= 2*limit+1
        delta = 0
        for v, n in zip(peaks, peaks[1:]):
            if n > limit//2:
                assert g[v] == n and area[n] >= (n-v)*r[v]
                delta += n-v
        assert 6*delta >= limit


def test_two_sided_entry():
    # (5) and the construction behind (6), in finite instances only.
    count = 0
    for y in [1, 2, 5, 7, 11, 17, 31, 41]:
        v = 32*y
        for m in range(1, 7):
            for gaps in product(range(1, 5), repeat=m):
                z, ok = v, True
                t = 0
                for e in gaps:
                    t += e
                    z, rem = divmod((z << e) - 1, 3)
                    if rem or z <= 2*y:
                        ok = False
                        break
                if not ok or 4*z*3**m <= 3*(v << t):
                    continue
                d = 6
                if any(1 << (sum(gaps[-j:])+d-2) < 3**j for j in range(1, m+1)):
                    continue
                H = 5*(v << (t+d))//(4*3**m)
                x = z << d
                assert H < 2*x <= 2*H
                for _ in range(d+t+5):
                    assert 2*y <= x <= H
                    x = step(x)
                assert x == y
                count += 1
    assert count > 100
