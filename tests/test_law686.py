"""M686–688. Check the exact finite identities behind the limits."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def test_irwin_hall_coefficients():
    for p, integral in [(1, F(1)), (2, F(11, 20))]:
        val = 0
        for i in range(3):
            poly = [F(0)]*3
            for j in range(i+1):
                for a in range(3):
                    poly[a] += F((-1)**j*comb(3, j)*comb(2, a)*(-j)**(2-a), 2)
            if i == 1:
                assert sum(c*F(3, 2)**a for a,c in enumerate(poly)) == F(3,4)
            for indices in product(range(3), repeat=p):
                power = 1+sum(indices)
                c = F(1)
                for j in indices:
                    c *= poly[j]
                val += c*F((i+1)**power-i**power, power)
        assert val == integral


def test_exact_weighted_law():
    # All words for small n, then select a circular interval of representatives.
    n = 13
    floor = [(3**i).bit_length()-1 for i in range(n+1)]
    active = [i for i in range(1, n) if floor[i]-floor[i-1] == 2]
    k = len(active)
    period = 1 << (floor[n]+5)
    c = sum(3**(n-1-i) << floor[i] for i in range(n))
    off = ((5 << floor[n])-c)*pow(3**n, -1, period)
    coeff = [(1 << (floor[i]-1))*pow(3**(i+1), -1, period) for i in active]
    rows = []
    # The test interval can be wider than in the proof: three times its
    # length is still strictly less than the period.
    for bits in product((0, 1), repeat=k):
        x = (off+sum(a*b for a,b in zip(coeff, bits))) % period
        if not period//20 <= x < period//5:
            continue
        y = x
        for _ in range(n):
            y = 3*y+1
            y //= y & -y
        assert y % 32 == 5
        rows.append((bits, x, y))
    assert 9 < len(rows) < 48
    count, label_sums, sums = Counter(), {}, Counter()
    for u, v, w in product(rows, repeat=3):
        label = tuple(map(sum, zip(u[0], v[0], w[0])))
        z = (3*off+sum(a*b for a,b in zip(coeff, label))) % period
        assert u[1]+v[1]+w[1] == z
        terminal = u[2]+v[2]+w[2]
        assert label_sums.setdefault(label, terminal) == terminal
        if len({u[1], v[1], w[1]}) == 3:
            count[label] += 1
        if u[1] < v[1] < w[1]:
            sums[terminal] += 1
    assert len(set(label_sums.values())) == len(label_sums)
    assert sum(sums.values()) == comb(len(rows), 3)
    for p in (1, 2, 3):
        prob = moment = F(0)
        for label in product(range(4), repeat=k):
            d = sum(v in (1, 2) for v in label)
            weight = F(3**(d*p), (2+2*3**p)**k)
            prob += weight
            assert count[label] % 6 == 0 and count[label] <= 3**d
            moment += weight * F(count[label], 3**d)**p
        assert prob == 1
        assert moment*(2+2*3**p)**k == sum((6*r)**p for r in sums.values())
