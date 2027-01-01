"""Exact finite controls for M751–754. No guessed asymptotic constants."""
from fractions import Fraction as F
from itertools import product


def build(vals):
    n = sum(vals)
    m = 2**(n+1)
    c = 0
    t = 0
    for v in vals:
        c = 3*c+2**t
        t += v
    x = ((2**n-c)*pow(3, -len(vals), m)) % m + (2**80)*m
    y = [x]
    for v in vals:
        a = 3*y[-1]+1
        assert a % 2**(v+1) == 2**v
        y.append(a >> v)
    return y


def records(y, q, margin):
    f = []
    for j, z in enumerate(y):
        f.append(max([f[-1] if f else min(y)] + [
            y[i] for i in range(max(0, j-q), j) if z > 2*margin*y[i]]))
    return f


def test_record_and_short_forward_propagation():
    # q=2, a=3. 2^eta < min(2^(1/2), 9/8).
    r = F(65, 64)
    visits = resets = end_only = 0
    for vals in product((1, 2, 3), repeat=8):
        y = build(vals)
        f = records(y, 2, r)
        triples = any(y[j] > 2*r*y[i] and y[l]*r < y[i]
                      for i in range(8) for j in range(i+1, min(i+3, 9))
                      for l in range(j+1, 9))
        assert triples == any(z*r < w for z, w in zip(y, f))
        if triples:
            continue
        left = 0
        while left < len(y):
            right = left
            while right < 8 and 16*f[right+1] <= 17*f[left]:
                right += 1
            high = {i for i in range(left, right+1) if y[i] > f[min(right, i+2)]}
            for i in range(left, right):
                if i not in high:
                    assert vals[i] == 1 and i+1 in high
                visits += 1
                if i+2 <= right:
                    delta = 3-sum(vals[i:i+2])
                    assert delta <= int(i not in high)
                    resets += delta == 1
                if i in high:
                    for t in range(i+1, right+1):
                        # (4) before the O(error) term, via the exact slope
                        assert 2**(3*(t-i))*f[i]**2 <= (
                            2**(2+2*sum(vals[i:t]))*f[t]**2)
            end_only += right == left
            left = right+1
    assert min(visits, resets, end_only) > 0


def test_first_hits_interval_cover():
    # Heights on a grid of eighth bits, v=one grid step, arbitrary path.
    count = 0
    for h in product((0, 1, 4, 9, 10, 12), repeat=6):
        f, seen = 0, set()
        tail = []
        for j, value in enumerate(h):
            prev = f
            f = max([f]+[z for z in h[:j] if value-z > 9])
            if value < f-1:
                break
            if prev != f or value not in seen:
                tail = []
            if value in seen:
                tail.append(value)
                assert min(tail) >= f-2
                high = [x for x in tail if x > f+1]
                if len(high) >= 2:
                    assert max(high)-min(high) <= 10
                    count += 1
            seen.add(value)
    assert count > 100


def test_short_backward_rounding():
    # -alpha = -8/5 + beta, 2^(5 beta)=256/243.
    r = F(65, 64)
    assert r < F(256, 243)
    tested = tight = 0
    for vals in product((1, 2, 3, 4), repeat=7):
        y = build(vals)
        for t in range(5, 8):
            if y[t-5] <= 2*r*y[t]:
                assert sum(vals[t-5:t]) <= 8
                assert y[t-5]*243 <= 256*y[t]
                tested += 1
                tight += sum(vals[t-5:t]) == 8
    assert tested > tight > 0


def test_one_peak_without_full_return():
    y = [1095, 1643, 2465, 1849, 1387, 2081, 1561, 1171]
    for a, b in zip(y, y[1:]):
        z = 3*a+1
        assert z//(z & -z) == b
    assert 2*y[0] < 2*y[-1] < max(y) < 2*min(y[1:-1])
    assert not any(y[j] > 2*y[i] and min(y[j:]) < y[i]
                   for i in range(len(y)) for j in range(i+1, len(y)))


def test_required_shortcut_families():
    words = ['11101', '1100', '110'*5, '111'*7]
    words += [''.join(bits) for bits in product(['110', '111'], repeat=5)]
    words += ['11101'*a+'1100'*b for a in range(1, 5) for b in range(1, 6)]
    for word in words:
        x = 0
        for j, bit in enumerate(word):
            z = x
            for _ in range(j):
                z = (3*z+1)//2 if z % 2 else z//2
            if z % 2 != int(bit):
                x += 2**j
        x += 2**len(word)
        for bit in word:
            assert x % 2 == int(bit)
            x = (3*x+1)//2 if x % 2 else x//2
