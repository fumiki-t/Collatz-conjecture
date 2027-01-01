"""M785–789 の離散的な計算を有理数と整数で検査する。漸近主張の認定ではない。"""
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from itertools import product


def path(x, n):
    out = [x]
    for _ in range(n):
        x = (3*x+1)//2 if x % 2 else x//2
        out.append(x)
    return out


def lifted(bits):
    # 入力の上位に余裕を持たせ、指定された偶奇列を実現する。
    x = y = 2**128
    q = 0
    for i, a in enumerate(bits):
        if y % 2 != a:
            x += 2**i
            y += 3**q
        q += a
        y = (3*y+1)//2 if a else y//2
    seq = path(x, len(bits))
    assert tuple(z % 2 for z in seq[:-1]) == tuple(bits)
    return seq


@lru_cache(None)
def floors(j):
    a = 0
    while 3**(a+1) <= 2**j:
        a += 1
    return a


def distance(j):
    # 3^||jp|| を返す。p=log_3 2。
    t = Fraction(2**j, 3**floors(j))
    return min(t, 3/t)


def free_ranges(seq):
    # 閉区間が重ならない往復を右端の早い順に選び、右端だけ除去。
    start = 0
    floor = 0
    for j, y in enumerate(seq):
        if y % 2:
            if y < floor:
                yield start, j
                start = j+1
                floor = 0
            else:
                floor = max([floor] + [x for x in seq[start:j] if x % 2 and 2*x < y])
    if start < len(seq):
        yield start, len(seq)


def exits(seq):
    start = 0
    rising = []
    falling = []
    for j, x in enumerate(seq):
        if x > 64*seq[start] or seq[start] > 64*x:
            (rising if x > seq[start] else falling).append(seq[start])
            assert max(seq[start:j]) <= 4096*min(seq[start:j])
            start = j
    assert max(seq[start:]) <= 4096*min(seq[start:])
    assert all(y > 2*x for x, y in zip(rising, rising[1:]))
    assert 2**(6*len(falling))*min(seq) <= 2**(7*len(rising))*max(seq)
    return len(rising), len(falling)


def test_exits_and_no_return_cut():
    seqs = [path(2**m-1, m+45) for m in (10, 60, 100)]
    seqs += [path(8**m-5, 3*m+32) for m in (11, 43)]
    seqs += [lifted(([1]*22+[0]*17)*3)]
    seqs += [lifted(([1, 1, 1, 0, 1]*i+[1, 1, 0, 0]*j)*4)
             for i, j in product((2, 6), repeat=2)]
    seqs += [lifted(sum(([1, 1, a]*4 for a in b), []))
             for b in product((0, 1), repeat=4)]
    nr = nf = nc = 0
    for seq in seqs:
        ranges = list(free_ranges(seq))
        nc += len(ranges)-1
        for start, end in ranges:
            a, b = exits(seq[start:end])
            nr += a
            nf += b
    assert min(nr, nf, nc) > 0


def log_floor(x):
    # floor(log_2 x), x>0。分子分母のビット長の差を1だけ調整。
    a = x.numerator.bit_length()-x.denominator.bit_length()
    return a-int(Fraction(2)**a > x)


def mechanical(seq):
    z = lo = hi = Fraction(1)
    for y in seq:
        z = z*(3 if y % 2 else 1)/2
        lo, hi = min(lo, z), max(hi, z)
    return hi < 3*lo


def check_slices(seq, q):
    positions = [t for t, y in enumerate(seq) if y % 2]
    odd = [seq[t] for t in positions]
    if not odd:
        return 0
    # 各高さ格子区間の番号と、補正の 4q 倍の床。
    bins = [(y**q).bit_length()-1 for y in odd]
    coeff = [Fraction(y*2**(t-positions[0]), odd[0]*3**i)
             for i, (t, y) in enumerate(zip(positions, odd))]
    correction = [log_floor(x**(4*q)) for x in coeff]
    seen = set()
    old = None
    groups = []
    for i, b in enumerate(bins):
        if b not in seen:
            seen.add(b)
            old = None
            continue
        f = 1+min(bins[i:])
        z = min((u for u in seen if u >= f), default=None)
        key = f, z, correction[i]
        if old != key or len(groups[-1]) == q:
            groups.append([])
        groups[-1].append(i)
        old = key
        assert b == f-1 or (z is not None and z <= b <= z+q)
    kept = 0
    for group in groups:
        j = group[0]
        f = 1+min(bins[j:])
        z = min((b for b in bins[:j] if b >= f), default=None)
        low = [i for i in group if bins[i] < f]
        high = [i for i in group if z is not None and bins[i] >= z+q-1]
        assert len(low) <= 6 and len(high) <= 6
        last = None
        for i in group:
            if i in low or i in high:
                last = None
                continue
            if last is None:
                last = i
            else:
                kept += 1
                assert mechanical(seq[positions[last]:positions[i]])
    return kept


def test_suffix_minima_and_mechanical_slices():
    seqs = [lifted(bits) for bits in product((0, 1), repeat=10)]
    seqs += [lifted([floors(i+1)-floors(i) for i in range(100)])]
    seqs += [path(k, 22) for k in range(3, 101, 2)]
    kept = 0
    for seq in seqs:
        # 最初の反復があればその直前で打ち切る。
        seen = set()
        for i, y in enumerate(seq):
            if y in seen:
                seq = seq[:i]
                break
            seen.add(y)
        for start, end in free_ranges(seq):
            for q in (5, 12):
                kept += check_slices(seq[start:end], q)
    assert kept > 0


def test_forced_cuts_for_both_drift_signs():
    # M778 型の自由点で交互に両端を選ぶ。両符号で強制される切れ目。
    for q, a in ((2, 3), (5, 8), (12, 19), (41, 65)):
        positive = 3**q > 2**a
        n = 5*q
        V = [i*a//q for i in range(n+1)]
        for j in (1, 2, 3, 4):
            upper = (j % 2 == 0) == positive
            V[j*q] -= int(upper)
        bits = []
        for s, t in zip(V, V[1:]):
            assert t-s in (1, 2)
            bits += [1]+[0]*(t-s-1)
        seq = lifted(bits+[1])
        odd = [seq[t] for t in V]
        assert len(set(odd)) == n+1 and max(odd) <= 4*min(odd)
        assert list(free_ranges(odd)) == [(0, n+1)]
        for j in (1, 3):
            start, end = V[j*q], V[(j+1)*q]
            assert not mechanical(seq[start:end+1])


@lru_cache(None)
def ratio_sign(a, b):
    # sign(2^a 3^b −1)
    left = 3**max(0, b) << max(0, a)
    right = 3**max(0, -b) << max(0, -a)
    return (left > right)-(left < right)


def test_interval_gaps_and_rotation_counts():
    # αではなくpの分母。位相 u を 3^u と表し、全変動の絶対誤差も厳密に比較。
    records = [1]
    best = distance(1)
    checked = 0
    for length in range(2, 84):
        if distance(length) < best:
            records.append(length)
            best = distance(length)
        v, prev = records[-1], records[-2]
        a = floors(v)+int(Fraction(2**v, 3**floors(v))**2 > 3)
        assert (a*prev) % v in (1, v-1)
        points = [Fraction(1)] + [Fraction(3**(floors(j)+1), 2**j)
                                  for j in range(1, length+1)]
        cuts = sorted(range(length+1), key=lambda j: points[j])
        edges = set()
        for i, j in zip(cuts, cuts[1:]+cuts[:1]):
            if abs(i-j) == v:
                edges.add(min(i, j))
            else:
                t = j-i
                assert any((t-k*prev) % v == 0 for k in range(-4, 5))
        assert edges == set(range(length+1-v))
        checked += len(cuts)
        order = sorted(points)+[Fraction(3)]
        for u, m in [(Fraction(1), 23), (points[-1], 241), (Fraction(5, 4), 1003)]:
            counts = [0]*(length+1)
            for _ in range(m):
                counts[bisect_right(order, u)-1] += 1
                u *= 2
                if u >= 3:
                    u /= 3
            # 3^{∑|観測数−m|I||} は各比率の大きい向きの積。
            power2, power3 = 0, 0
            for n, i, j in zip(counts, cuts, cuts[1:]+cuts[:1]):
                a = (i-j)*m
                b = (floors(j)+1-(floors(i)+int(i != 0)))*m-n
                sign = ratio_sign(a, b)
                power2 += sign*a
                power3 += sign*b
            assert ratio_sign(power2, power3-4*length) <= 0
    assert checked > 3000
