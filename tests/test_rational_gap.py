"""Finite arithmetic controls only; no simulated nonperiodic classes."""

from fractions import Fraction as F
from itertools import product

B = F(3, 2)


def backward(w, y):
    x = F(y)
    for bit in reversed(w):
        x = (2*x-1)/3 if bit == "1" else 2*x
    return x


def replay(x, w):
    for bit in w:
        assert x.denominator % 2 and x.numerator % 2 == int(bit)
        x = (3*x+1)/2 if bit == "1" else x/2
    return x


def test_arbitrary_order_and_clearing():
    words = {"11101"*r+"1100"*s for r in range(5) for s in range(5)}
    words.update(map("".join, product(("110", "111"), repeat=4)))
    for m in range(1, 10):
        for x in (2**m-1, 8**m-5):
            w = ""
            for _ in range(4*m):
                w += str(x % 2)
                x = (3*x+1)//2 if x % 2 else x//2
            words.add(w)
    for w in words:
        q, e = w.count("1"), w.count("0")
        r = backward(w, 3**q+7)
        z = 2**e*(3**q+7)
        assert r > 0 and replay(r, w)*2**e == z
        assert z+1 >= B**q*(r+1)
        fixed = (z+1)/B**q-1
        assert 3**q % fixed.denominator == 0
        assert replay(fixed, "1"*q+"0"*e) == 3**q+7


def test_plateau_transport_and_boundary():
    for k in range(1, 16):
        for z in range(1, 512):
            if z+1 <= B**k:
                continue
            # Independently undo any number of final doublings and one odd.
            exists = False
            for f in range(z.bit_length()):
                if z % 2**f:
                    continue
                v = backward("1", z//2**f)
                if v.denominator == 1 and 2**f*v+1 > B**(k-1):
                    exists = True
            assert exists == (z % 3 == 2 or (z % 6 == 4 and z+1-B**k > F(1, 2)))
    # Even f=1 is needed here: a check for 2 mod 3 alone fails.
    assert backward("01", 2) == 2 and 4 % 3 == 1


def test_overshoot_by_all_words():
    for length in range(1, 11):
        hits = set()
        for bits in product("01", repeat=length):
            w = "".join(bits)
            q = w.count("1")
            c = F(3**q, 2**length)
            for y in range(1, int(c)+1):
                r = backward(w, y)
                if r > 0 and c > y:
                    hits.add((q, y))
                    assert replay(r, w) == y and r < 1
                    assert w.lstrip("1").count("1") <= 1
        expected = {(q, y) for q in range(1, length+1)
                    for y in range(1, int(B**length)+1)
                    if y*2**(length-q) == 3**q//2**q}
        assert hits == expected


def test_below_and_above():
    assert backward("1", 1) == F(1, 3)
    assert backward("11", 2) == F(1, 3)
    r = backward("11110", 3)
    assert 0 < r < 1 and r.denominator == 3**4
    assert 1 < B**4/2 < 3 and replay(r, "11110") == 3
