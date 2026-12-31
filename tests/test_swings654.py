"""Finite checks for M654–660. No general asymptotic theorem is tested here."""
from fractions import Fraction as F
from itertools import product


def shortcut(x):
    return (3*x+1)//2 if x % 2 else x//2


def test_thresholds():
    # 0.7915*log_3(3.9287/3) < 0.19435 < 1/5.145
    assert F(39287, 30000)**15830 < 3**3887
    assert 3887*5145 < 20000*1000
    assert 2*39287-3*26190 == 4
    # k integral, K <= k^2, k<=m. Test the finite signed-product divisibility.
    for m in range(3, 80):
        for k in range(1, m+1):
            assert k*m <= m*m
            assert F(k**2+2, k**3) <= F(3, k)


def test_swapped_pairs():
    # Compute the inverse modulo 2^B by forward enumeration of actual starts.
    # Inspect all nonadjacent choices with one bit per pair.
    for b in range(2, 11):
        residues = {}
        for x in range(1, 2**b+1):
            z = x
            word = []
            for _ in range(b):
                word.append(z % 2)
                z = shortcut(z)
            assert tuple(word) not in residues
            residues[tuple(word)] = x % 2**b
        for mask in product(range(2), repeat=b-1):
            positions = [j for j, a in enumerate(mask) if a]
            if any(v == u+1 for u, v in zip(positions, positions[1:])):
                continue
            starts = []
            for bits in product(range(2), repeat=len(positions)):
                row = [1]*b
                for j, bit in zip(positions, bits):
                    row[j:j+2] = bit, 1-bit
                starts.append((bits, residues[tuple(row)]))
            seen = {}
            for bits, x in starts:
                for other, y in starts:
                    diff = tuple(a-bb for a, bb in zip(bits, other))
                    assert seen.setdefault((x-y) % 2**b, diff) == diff
            assert len(seen) == 3**len(positions)


def test_both_orientations_and_odd_rises():
    counts = [0, 0]
    for x in range(1, 4097):
        path = [x]
        for _ in range(18):
            path.append(shortcut(path[-1]))
        for seq, forward in ((path, True), (path[::-1], False)):
            a, b = F(1), F(0)
            for z, w in zip(seq, seq[1:]):
                e = (z if forward else w) % 2
                if forward:
                    a, b = 3**e*a/2, (3**e*b+e)/2
                else:
                    a, b = 2*a/3**e, (2*b-e)/3**e
                assert a*seq[0]+b == w
                assert max(z, w) <= 2*min(z, w)
        for start, z in enumerate(path):
            for end in range(start+1, len(path)):
                if 10000*path[end] <= 39287*z:
                    continue
                odds = [u for u in path[start:end] if u % 2]
                assert odds and odds[0] <= z
                assert 2*path[end] <= 3*odds[-1]+1
                if odds[0] > 2500:
                    assert 1000*odds[-1] > 2619*odds[0]
                counts[int(odds[0] > 2500)] += 1
    assert min(counts) > 0


def test_entropy_constant():
    c = F('0.7914')
    K = F('1.44269')
    ln2hi = sum(F(2, j*3**j) for j in range(1, 21, 2))+F(3,3**21)
    assert K*ln2hi < 1
    assert c+(1-c)/2**16 < F('0.7915')
    h = F(0)

    def B(t):
        return 1-K*sum(t**j/(2*j*(2*j-1)) for j in range(1,9))

    for k in range(1000):
        beta = 1-F(k,1000)
        def value(t):
            return h+beta*(B(t*t)+(1-t)/2)+c*(1+t)/2-2*c
        def slope(t):
            return (c-beta)/2-beta*K*sum(t**(2*j-1)/(2*j-1) for j in range(1,9))
        left, right = F(0), F(1)
        if value(left) < 0:
            if slope(left) <= 0:
                raise AssertionError("unexpected earlier termination")
            for _ in range(16):
                mid = (left+right)/2
                if value(mid)<0 and slope(mid)>=0:
                    left = mid
                else:
                    right = mid
            v, d = value(right), slope(right)
            v_max = max(v+d*(t-right) for t in (left, F(1)))
            if v_max < 0:
                assert k == 843
                assert left == F(58453,65536) and right == F(58454,65536)
                assert v_max < F(-39, 100_000_000)
                return
        h += B(left)/1000
    raise AssertionError
