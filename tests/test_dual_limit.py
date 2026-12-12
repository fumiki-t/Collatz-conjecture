"""Small exact regressions; no finite inference about entire rays or algebraicity."""
from fractions import Fraction as F
from itertools import combinations, product

import pytest


def test_greedy_remainders():
    for size in range(1, 7):
        for support in combinations(range(10), size):
            for tail in (0, 1, 7):
                ref = [tail]
                for e in support:
                    ref.append(2**e+3*ref[-1])
                a = ref.pop()
                different = False
                for e in reversed(support):
                    if a % 3 == 0:
                        break
                    g = max(i for i in range(a.bit_length()) if (a-2**i) % 3 == 0)
                    a = (a-2**g)//3
                    different |= e != g
                    bound = ref.pop()
                    assert (a < bound if different else a == bound)


def replay(source, word):
    assert source > 0 and source % 2 and source % 3
    for e in reversed(word):
        y = 3*source+1
        assert (y & -y) == 2**e
        source = y >> e
        assert source % 3
    return source


def test_mixed_exit_and_bad_inputs():
    z = 23
    v = (8*z-1)//3
    assert replay(v, [3]) == z
    # A mixed, not all-odd, recovery tail.
    w = [5, 1, 2, 2]
    x = z
    r = F(1, 8)
    shadows = []
    for e in w:
        x = (2**e*x-1)//3
        r = (2**e*r-1)/3
        shadows.append(r)
    assert shadows == [1, F(1, 3), F(1, 9), F(-5, 27)]
    assert replay(x, w) == z
    for u, word in [(x+2, w), (x, [5, 1, 2, 4])]:
        with pytest.raises(AssertionError):
            replay(u, word)


def test_odd_construction_by_lifting():
    # Determine each next root by direct inverse divisibility among three lifts.
    z, modulus, r = 5, 9, F(1, 3)
    word = [5, 1]
    for _ in range(12):
        e = 1
        while 2**e*r <= 1:
            e += 2
        assert 2**e*r < 4
        roots = []
        for root in (z, z+modulus, z+2*modulus):
            x = root
            for f in word:
                x, rem = divmod(2**f*x-1, 3)
                assert not rem
            if x % 3 == 2:
                roots.append((root, x))
        (z, x), = roots
        modulus *= 3
        odd_z = z if z % 2 else z+modulus
        odd_x = x+(odd_z-z)*2**sum(word)//3**len(word)
        assert replay(odd_x, word) == odd_z
        if len(word) > 2 and word[-1] >= 3:
            sibling = (odd_x-1)//4
            alt = word[:-1]+[word[-1]-2]
            assert replay(sibling, alt) == odd_z
            assert F(3**len(alt)*sibling, 2**sum(alt)) < odd_z-F(1, 8)
        r = (2**e*r-1)/3
        word.append(e)


def test_plateau_and_exit_rule():
    for x in range(5, 251, 2):
        if x % 3 == 0:
            continue
        for e in range(1, 11):
            if 2**e*x % 9 not in (4, 7):
                continue
            y = (2**e*x-1)//3
            shorter = [f for f in range(1, e) if 2**f*x % 9 in (4, 7)]
            assert bool(shorter) == (e >= 5 or (e in (3, 4) and y % 3 == 2))
        u = x
        m = 0
        while 4*u % 3 == 1:
            u = (4*u-1)//3
            m += 1
        if 2*u % 9 in (4, 7):
            assert (x-1) % 3**m == 0 and (x-1) % 3**(m+1)


def test_cancellation_on_arbitrary_bits():
    words = ["".join(w) for w in product(("110", "111"), repeat=4)]
    words += ["11101", "1100", "111011100", "11101"*4+"1100"*3]
    for m in range(3, 9):
        for n in (2**m-1, 8**m-5):
            w = ""
            for _ in range(3*m):
                w += str(n % 2)
                n = (3*n+1)//2 if n % 2 else n//2
            words.append(w[::-1])
    for w in words:
        def num(t):
            return sum(3**w[:l].count("1") * 2**(t-l-1)
                       for l in range(t) if w[l] == "1")

        S = F(num(len(w)), 2**len(w))
        for s, t in combinations(range(1, len(w)+1), 2):
            i, j = w[:t].count("1"), w[:s].count("1")
            X, Y, Z = 2**t, 2**s*3**(i-j), num(t)-3**(i-j)*num(s)
            assert (S*(X-Y)-Z).numerator % 3**i == 0
            for k in range(1, s+1):
                if w[t-k:t] == w[s-k:s]:
                    assert Z % 2**k == 0
