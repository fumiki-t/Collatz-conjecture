"""Arithmetic regressions for G7-G9, not proof by enumeration."""
from fractions import Fraction as F
from itertools import product

import pytest


def forward(n, length):
    states = [n]
    for _ in range(length):
        n = n//2 if n % 2 == 0 else (3*n+1)//2
        states.append(n)
    return states


def check(n, length, lam, expected):
    xs = forward(n, length)[::-1]
    word = "".join(str(x % 2) for x in xs[1:])
    assert word == expected
    q = word.count("1")
    A, B = lam.numerator, lam.denominator
    assert 0 < lam < xs[0]
    assert F(3**q * n, 2**length) <= lam
    k = (B*3**q-1).bit_length()
    seen = {}
    bad = 0
    for t, y in enumerate(xs[:-1]):
        i = word[:t].count("1")
        c = y*B*3**i - A*2**t
        assert c > 0
        if c >= B*3**i:
            bad += 1
            continue
        if t < k or i < 3:
            continue
        assert A % 3  # the nonvacuous decoding fixture has a=0
        window = word[t-k:t][::-1]
        # Invert the observed parities via successive 2-adic corrections.
        u = 0
        for j, bit in enumerate(window):
            if forward(u, j)[-1] % 2 != int(bit):
                u += 2**j
        candidates = [(j, B*3**j*u % 2**k) for j in range(1, q+1)]
        assert [(j, v) for j, v in candidates if v % 3 and v < B*3**j] == [(i, c)]
        assert window not in seen
        seen[window] = (t, i)
    assert bad <= 2*q
    return len(seen)


def test_replay_and_tamper():
    word = "".join("0"*(e-1)+"1" for e in
                   [1,2,4,2,7,3,3,3,4,4,6,3,2,6,3,2,4,5,3,4,1])
    c = 1
    m = 1
    for bit in word:
        c *= 2
        if bit == "1":
            c -= m
            m *= 3
    lam = -c*pow(2, -len(word), m) % m
    if lam % 2:
        lam += m
    n = (c + (lam << len(word)))//m
    assert check(n, len(word), F(lam), word) >= 25
    for x, threshold in [(n+2, lam), (n, lam+1), (n, lam-1)]:
        with pytest.raises(AssertionError):
            check(x, len(word), F(threshold), word)


def test_short_collision():
    a, m = 74351755, 3**17
    pair = [(a << t)//m + 1 for t in (21, 428)]
    assert [m*x-(a << t) for x, t in zip(pair, (21, 428))] == [468352, 1516928]
    assert all(x % 3 and x % 64 == 0 for x in pair)
    w, v = [[x % 2 for x in forward(n, 20)] for n in pair]
    assert w[:20] == v[:20] and w[20] != v[20]


def test_adversarial_traces():
    # Use the exact endpoint threshold; the G8 length may exceed this trace.
    def exercise(n, length):
        xs = forward(n, length)
        bits = "".join(str(x % 2) for x in xs[:-1])
        assert bits[0] == "1"
        check(n, length, F(n*3**bits.count("1"), 2**length), bits[::-1])

    for h in (2, 3, 4, 5, 6, 8):
        for n in (2**h-1, 8**h-5):
            exercise(n, 3*h)
    words = ["".join(w) for w in product(("110", "111"), repeat=3)]
    words += ["11101", "1100", "111011100", "11101"*3+"1100"*2]
    for word in words:
        n = 0
        for j, bit in enumerate(word):
            if forward(n, j)[-1] % 2 != int(bit):
                n += 2**j
        if n % 3 == 0:
            n += 2**len(word)
        exercise(n, len(word))
