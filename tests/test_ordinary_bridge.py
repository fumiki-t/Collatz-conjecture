"""Local controls for M20–M23. No assumption of an infinite escaping orbit."""

from fractions import Fraction as F
from itertools import product


def run(x, length):
    path = [F(x)]
    for _ in range(length):
        y = path[-1]
        path.append((3*y+1)/2 if y.numerator % 2 else y/2)
    return path


def bits(path):
    return "".join(str(y.numerator % 2) for y in path[:-1])


def test_one_odd_residue_period():
    for b in range(1, 5):
        period = 2*3**b
        for y in (1, 5, 41):
            for length in (period, period+1):
                values = []
                for f in range(period):
                    v, rem = divmod((y << length) - (1 << f), 3)
                    if not rem:
                        values.append(v % 3**b)
                        path = run(v, length)
                        assert path[-1] == y
                        assert bits(path) == "0"*f + "1" + "0"*(length-f-1)
                assert sorted(values) == list(range(3**b))


def test_first_merge_27():
    base = run(27, 45)
    other = run(2325, 52)
    assert (base[1], base[44], base[45]) == (41, 3077, 4616)
    assert other[1] == 3488
    assert other[9:] == base[1:45]
    assert set(other[:9]).isdisjoint(base)
    assert bits(other[:10]) == "1" + "0"*5 + "100"
    assert (4616-3488) % 3 == 0 and (4616-3488) % 9 != 0
    assert bits(other).count("1") == 33
    assert 2**52 < 3**33 < 2**53
    assert 2325 < 3077


def test_binary_pullback():
    words = {"11101"*r + "1100"*s for r in range(4) for s in range(4)}
    words.update(map("".join, product(("110", "111"), repeat=3)))
    paths = [run(x, 4*m) for m in range(1, 10) for x in (2**m-1, 8**m-5)]
    for w in words:
        x = F(3**len(w))
        for bit in reversed(w):
            x = (2*x-1)/3 if bit == "1" else 2*x
        x = x.numerator * pow(x.denominator, -1, 2**len(w)) % 2**len(w)
        path = run(x+2**len(w), len(w))
        assert bits(path) == w
        paths.append(path)
    for path in paths:
        length = len(path)-1
        z = path[-1]
        for delta in (-1, 1, 3):
            u = path[0] + delta*2**length
            if u > 0:
                shifted = run(u, length)
                assert bits(shifted) == bits(path)
                assert shifted[-1] == z + delta*3**bits(path).count("1")


def test_one_odd_finish():
    for s, length in ((7, 5), (27, 45), (31, 5)):
        path = run(s, length)
        k = bits(path).count("1")
        assert bits(path).endswith("1")
        for b in range(1, min(k, 3)+1):
            d = 4*3**b
            seen = set()
            for f in range(d//2):
                v, rem = divmod(2**d-2**f, 3)
                if rem:
                    continue
                u = 3**k*s + 2**length*(v-int(path[-1]))
                seen.add(u % 3**b)
                r = F(u, 3**k)
                assert run(r, length+d)[-1] == 1
                assert bits(run(r, length)) == bits(path)
                assert (r.denominator == 3**k) == (u % 3 != 0)
            assert seen == set(range(3**b))
