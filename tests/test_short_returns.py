"""Finite stress checks for D10-D13, not a search for exceptional orbits."""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def path(x, length):
    states = [x]
    for _ in range(length):
        x = (3*x+1)//2 if x % 2 else x//2
        states.append(x)
    return states


def bits(xs):
    return "".join(str(x % 2) for x in xs)


def center(word):
    # Closed sum by odd positions, not a simulator of the affine recursion.
    positions = [i for i, v in enumerate(word) if v == "1"]
    num = sum(2**i * 3**j for j, i in enumerate(reversed(positions)))
    return Fraction(num, 2**len(word) - 3**len(positions))


def check_window(xs, b):
    assert len(xs) <= b and len(set(xs)) == len(xs)
    times = defaultdict(list)
    for i, x in enumerate(xs):
        if x % 3:
            times[x % 3**b].append(i)
    largest = 1
    for visits in times.values():
        if len(visits) < 2:
            continue
        largest = max(largest, len(visits))
        i, j = visits[0], visits[-1]
        word = bits(xs[i:j])
        p = next(k for k in range(1, len(word)+1)
                 if word[:k]*(len(word)//k) == word)
        v = center(word[:p])
        assert visits == list(range(i, j+1, p))
        assert all(center(bits(xs[l:r])) == v for l, r in zip(visits, visits[1:]))
        z = v.denominator*xs[i] - v.numerator
        assert z and z % (2**(j-i)*3**b) == 0
        assert abs(z) <= 3**p*(xs[i]+1)
        assert (xs[j]-v)/(xs[i]-v) == Fraction(3**word.count("1"), 2**len(word))
    return largest


def test_mandatory_words_and_two_sided_lifts():
    words = ["1", "101", "11101", "1100", "111011100"]
    words += ["11101"*r+"1100"*s for r, s in product(range(1, 4), repeat=2)]
    words += ["".join(seq) for seq in product(("110", "111"), repeat=3)]
    for w in words:
        v = center(w)
        repeats = 5
        length = len(w)*repeats
        b = length+1
        mod = 3**b * 2**length
        x = mod + v.numerator*pow(v.denominator, -1, mod) % mod
        xs = path(x, length)
        assert bits(xs[:-1]) == w*repeats
        assert check_window(xs, b) >= repeats+1
        assert bits(path(x + mod//2, length)[:-1]) != w*repeats
        assert path(x + mod//3, length)[-1] % 3**b != (x + mod//3) % 3**b


def test_distinct_prefixes_and_nonunit_exception():
    for m in range(2, 18):
        for x in (2**m-1, 8**m-5):
            xs = []
            for y in path(x, 45):
                if y in xs:
                    break
                xs.append(y)
            for b in range(2, 15):
                for j in range(len(xs)):
                    check_window(xs[j:j+b], b)
    assert path(36, 2) == [36, 18, 9]
    assert (36-9) % 27 == 0 and 36 % 27


def test_shell_construction_both_signs():
    # Explicit exponents close to critical; inequalities use only integers.
    for p, q, r in [(8, 5, 2), (19, 12, 7), (65, 41, 9), (84, 53, 25)]:
        w = "1"*q + "0"*(p-q)
        v = center(w)
        b = p*r+1
        mod = 2**(p*r)*3**b
        x = 70*mod + v.numerator*pow(v.denominator, -1, mod) % mod
        xs = path(x, p*r)
        assert check_window(xs, b) >= r+1
        assert all(50*mod <= y <= 100*mod for y in xs[::p])


def test_record_mismatch_arbitrary_deficit():
    assert path(125, 7) == [125, 188, 94, 47, 71, 107, 161, 242]
    for k in (1, 2, 3, 8, 31):
        # Choose inverse edges directly at the positive point.
        d = 10*k
        y = 3**(d+k)-1
        x = 2**d*3**k-1
        length = d
        for step in range(k):
            e = 5 if step == 0 else next(i for i in range(1, 5) if (2**i*x-1) % 9 in (3, 6))
            x = (2**e*x-1)//3
            length += e
        xs = path(x, length)
        assert max(xs[:-1]) < xs[-1] == y
        word = bits(xs[:-1])
        assert word.endswith("0"+"1"*d) and word.count("1") == d+k
