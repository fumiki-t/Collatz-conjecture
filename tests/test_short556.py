"""Integer checks for shortening an initial part of a trajectory (M556)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def valid(k, a, bits, base):
    q = 0
    for j, b in enumerate(bits, 1):
        q += b
        if 10001*(3*(k+1) << a)*3**q < 10000*(3 << (base+2+j)):
            return False
    return True


def labels(bits):
    # Image of an initial unit class after this prefix, modulo 3**(q+1).
    c, q = 0, 0
    for i, b in enumerate(bits):
        if b:
            q += 1
            c = 3*c + (1 << i)
            z = 3**q
            yield i+1, q, tuple((c+r*z)*pow(2, -1-i, 3*z) % (3*z) for r in (1, 2))


def table(k, a, base):
    blocked = set()
    for p in range(2, 11):
        for mid in product((0, 1), repeat=p-2):
            bits = (1,)+mid+(1,)
            _, q, pair = list(labels(bits))[-1]
            for j in range(p+1, 12):
                if a+p-j >= base and valid(k, a+p-j, bits, base):
                    blocked.update((j, q, z) for z in pair)
    counts = Counter()
    for mid in product((0, 1), repeat=10):
        bits = (1,)+mid
        if valid(k, a, bits, base):
            keep = {0, 1}
            for j, q, pair in labels(bits):
                keep = {r for r in keep if (j, q, pair[r]) not in blocked}
            counts[sum(bits)] += len(keep)
    return counts


def evaluate(base):
    total = F(0)
    for k in range(4, 8):
        numerator = 0
        for a in range(base, 513):
            if a <= base+11:
                cnt = table(k, a, base)
            n, part = a-12, 0
            for r in range(a-1, 0, -1):
                p = 3**(r+1)
                rem = sum(max(0, 10000*p - (2599 << (a-1))*(s+3*(k <= 5))) for s in (6, 2))
                if not rem:
                    break
                num = sum(v*comb(n, r-q) for q, v in cnt.items() if q <= r)
                part += num * rem * 3**(512-r-1)
            numerator += part << (512-a)
        total += F(numerator, 3*k*10000*6**512)
    return total


def test_positive_residual():
    total = evaluate(22)
    assert F(699, 1000) < total < F(700, 1000)
    # The normalized strip depends on FINAL length a, not its worst case.
    strip = sum(F((2 << 10)+2, (3*k) << a) for k in range(4, 8) for a in range(22, 513))
    assert strip < F(1, 1000)
    assert sum((F(2, 2048)+F(2*491, 2**22))/(3*k) for k in range(4, 8)) < F(1, 1000)
    assert F(704, 1000) + F(26, 100)*(F(1334, 1000)*F(108, 100)+F(2, 3 << 24)) < F(108, 100)
    assert (F(108, 100)+F(1, 3 << 24))/3 < F(21, 40)*2*(F(1, 3)+F(1, 81))
    assert 3**40 > 2**63  # even a gap of 1/20 remains


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def test_labels_by_direct_forward_iteration():
    for n in range(1, 12):
        counts = Counter()
        for x in range(1, 3 << n, 2):
            if x % 3 == 0:
                continue
            y, bits = x, []
            for j in range(1, n+1):
                bits.append(y % 2)
                y = step(y)
            counts[tuple(bits), x % 3] += 1
            if bits[-1]:
                _, q, pair = list(labels(bits))[-1]
                assert y % (3**(q+1)) == pair[x % 3-1]
        assert len(counts) == 2**n and set(counts.values()) == {1}


def test_multiple_shortening_preserves_target():
    lengths = Counter()
    # Independent brute-force search over shorter inputs in a small example.
    for x in range(1, 3 << 11, 2):
        if x % 3 == 0:
            continue
        y, a, n, v = x, 11, 0, x
        for _ in range(a):
            v = step(v)
        while True:
            u, q = y, 0
            chosen = None
            for j in range(1, a+1):
                old, u = u, step(u)
                q += old % 2
                if old % 2 == 0:
                    continue
                for p in range(2, j):
                    for mid in product((0, 1), repeat=p-2):
                        w = (1,) + mid + (1,)
                        if sum(w) != q:
                            continue
                        b = u
                        for bit in reversed(w):
                            if bit and b % 3 != 2:
                                b = 0
                                break
                            b = (2*b-1)//3 if bit else 2*b
                        if b > 0 and b % 3:
                            chosen = b, a+p-j
                            break
                    if chosen:
                        break
                if chosen:
                    break
            if chosen is None:
                break
            y, a = chosen
            n += 1
        z = y
        for _ in range(a):
            z = step(z)
        assert z == v
        lengths[n] += 1
    assert lengths[0] and lengths[1] and lengths[2]


def test_high_cut():
    # No convergence check below this cut is made here.
    total = evaluate(67)
    assert F(105, 1000) < total < F(106, 1000)
    assert F(110, 1000)+F(26, 100)*(F(1334, 1000)*F(169, 1000)+F(2, 3 << 69)) < F(169, 1000)
    assert (F(169, 1000)+F(1, 3 << 69))/3 < F(82, 1000)*2*(F(1, 3)+F(1, 81))
