"""Exact finite controls for M308–M313. No asymptotic assertion is tested."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def step(x):
    return (3*x + 1)//2 if x % 2 else x//2


def iterate(x, n):
    for _ in range(n):
        x = step(x)
    return x


def valuation(x, p):
    assert x
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def inverse(y, word):
    for letter in word:
        y = 2*y if letter == "E" else (2*y-1)/3
        assert y.denominator % 3
    return y


def test_minimum_and_multiple_collisions():
    assert inverse(Q(-1, 4), "E") == inverse(Q(-1, 4), "O") == Q(-1, 2)
    for word in ("OEEEEEE", "OEEEEEO", "EEOOOEE", "EEOOOEO"):
        assert inverse(Q(125, 256), word) == Q(-1, 2)


def forward(word):
    a, c = 1, 0
    for j, bit in enumerate(word):
        a, c = 3**bit * a, 3**bit * c + (bit << j)
    return a, c


def test_common_roots_and_order():
    for d in range(1, 9):
        words = list(product((0, 1), repeat=d))
        data = [(bits, *forward(bits)) for bits in words]
        assert len(set((a, c) for _, a, c in data)) == len(data)
        pairs = 0
        via_fibres = 0
        for v, a, c in data:
            bq = Q(c, 2**d)
            for w, b, e in data:
                if b >= a:
                    continue
                # Unique intersection of rational lines, before requiring units.
                u = Q(e-c, a-b)
                y = (a*u+c)/2**d
                assert (b*u+e)/2**d == y
                if u.denominator*y.denominator % 3 == 0:
                    continue
                if y.numerator % 3:
                    l = valuation(y.denominator, 2) - valuation(y.numerator, 2)
                    t = next(i for i in range(d) if w[i] != v[i])
                    delta = sum(v)-sum(w)
                    assert l == d-t+valuation(3**delta-1, 2)
                    assert (3**delta-1) % (y.denominator >> l) == 0
                pairs += int(y.numerator % 3 != 0 and u.numerator % 3 != 0)
            if a == 1:
                continue
            # Independently walk the unit tree rooted at B_q.
            todo = [(bq, 0)]
            for _ in range(d):
                old, todo = todo, []
                for z, count in old:
                    todo.append((2*z, count))
                    r = (2*z-1)/3
                    if r.numerator*r.denominator % 3:
                        todo.append((r, count+1))
            via_fibres += sum(count < sum(v) for _, count in todo)
        assert pairs == via_fibres > 0


def weight(x):
    return Q(3*(x % 3 == 2), 2*x-1) - Q(1, 2*x)


def push(mass, t):
    result = defaultdict(Q)
    for x, value in mass.items():
        result[iterate(x, t)] += value
    return {v: w for v, w in result.items() if w}


def harmonic(t):
    return push({x: Q(1, x) for x in range(1, (1 << t)+1)}, t)


def test_signed_impulses_and_boundary():
    lifted = defaultdict(Q)
    for t in range(10):
        m = 1 << t
        for x in range(m, 2*m):
            lifted[m*iterate(x, t)] += weight(x)
        assert push(lifted, t) == push({x: weight(x) for x in range(1, 2*m)}, t)
        diff = Counter(harmonic(t+1))
        diff.subtract(harmonic(t))
        source = {x: weight(x) for x in range(1, m+1)}
        source.update({x: Q(3, 2*x-1) for x in range(m+1, 3*m+1) if x % 3 == 2})
        assert {x: w for x, w in diff.items() if w} == push(source, t)
        for k in (1, 4, 8):
            counts = Counter(iterate(x, t) % (1 << k) for x in range(1 << (k+t)))
            assert len(counts) == 1 << k and set(counts.values()) == {m}


def test_odd_prefix_reversal_on_actual_inputs():
    for x in list(range(1, 500)) + [a**n-c for a, c in ((2, 1), (8, 5)) for n in range(2, 24)]:
        j = valuation(x, 2)
        y = x >> j
        gaps = []
        for m in range(1, 10):
            gap = valuation(3*y+1, 2)
            y = (3*y+1) >> gap
            gaps.append(gap)
            s = c = 0
            for i, g in enumerate(reversed(gaps)):
                c = c*2**g + 3**i
                s += g
            assert y*2**(s+j) == 3**m*x + c*2**j
            for h in (1, 2, 5):
                r = ((y*2**(s+j)-c*2**j) % 3**(m+h)) // 3**m
                assert r == x % 3**h


def test_output_shift_controls_on_prescribed_parity_words():
    words = ["11101", "1100"]
    words += ["11101"*r+"1100"*s for r in range(1, 4) for s in range(1, 4)]
    words += ["".join(p) for n in range(1, 6) for p in product(("110", "111"), repeat=n)]
    for word in words:
        a, c = forward(tuple(map(int, word)))
        modulus = 1 << len(word)
        x = (-c*pow(a, -1, modulus)) % modulus or modulus
        y = x
        for bit in word:
            assert y % 2 == int(bit)
            y = step(y)
        assert iterate(x+modulus, len(word)) == y + a
