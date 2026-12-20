"""Small exact controls for M29-M34, not acceptance of asymptotics."""

from fractions import Fraction as F
from itertools import combinations, product


def walk(x, n):
    w = ""
    u = F(x)
    for _ in range(n):
        bit = u.numerator % 2
        w += str(bit)
        u = ((3*u+1) if bit else u)/2
    return w, u


def value(w, x):
    u = F(x)
    for bit in w:
        u = (3*u+1)/2 if bit == "1" else u/2
    return u


def seed(n):
    return (-65 * pow(17, -1, 2**(6*n)*3**(4*n))) % (2**(6*n)*3**(4*n))


def test_full_progression_and_missing_precision():
    for n in range(1, 10):
        y = seed(n)
        assert y % 3 == 2 and walk((2*y-1)//3, 1)[1] == y
        for j in range(1, n+1):
            w = "111100"*j
            v = F(y)
            for bit in reversed(w):
                v = (2*v-1)/3 if bit == "1" else 2*v
            assert v.denominator == 1 and 0 < v < y
            assert walk(v, len(w)) == (w, y)
            assert walk(y, len(w))[0] == w
            bad = y + 2**(6*n) * 3**(4*j-1)
            assert walk(bad, len(w))[0] == w
            assert (64**j*bad - value(w, 0)*64**j) % 81**j


def test_reconstruct_signed_cycle():
    y = seed(12)
    rows = []
    for j in range(1, 13):
        n, m = 4*(j-1), 6*(j-1)
        w = walk(y, 6*j-3)[0][3:]
        c = value(w, 0)*2**m
        rows.append((F(2**(3+m), 3**n), (2**m+3*c)/3**n))
    for (x, r), (xx, rr) in combinations(rows, 2):
        Y = (rr-r)/(xx-x)
        Z = (x*Y-r)/3
        assert Y == F(-65, 17)
        assert walk(Y, 3) == ("111", Z)
        assert walk(Z, 3) == ("100", Y)
        assert (y-Y).numerator % 3**48 == 0


def test_moving_budget_identity():
    ws = {"11101"*r+"1100"*s for r in range(4) for s in range(4)}
    ws.update(map("".join, product(("110", "111"), repeat=3)))
    ws.update(walk(x, 4*m)[0] for m in range(1, 10)
              for x in (2**m-1, 8**m-5))
    for w in ws:
        m, n = len(w), w.count("1")
        c = value(w, 0)*2**m
        for d, f in ((3, 0), (7, 2)):
            x = F(2**(d+m), 3**n)
            r = (2**(m+f)+3*c)/3**n
            for y, z in ((F(41), F(4616)), (F(-1, 4), F(7, 5))):
                err = 2**d*y-2**f-3*value(w, z)
                assert x*y-3*z-r == err*F(2**m, 3**n)


def test_short_gap_powers_and_wrong_parity():
    for steps in range(1, 9):
        for d in range(1, steps+1):
            pairs = {}
            for i, j in product(range(1, 13), repeat=2):
                b = 3**d*2**i-2**(steps+j)
                pairs[b] = pairs.get(b, 0)+1
            assert max(pairs.values()) <= 2
    for s in (F(-3, 5), F(0), F(2, 7)):
        bad = value(str(1-s.numerator % 2), s)
        for tail in ("01", "110", "11101", "1100"):
            assert value(tail, bad).denominator % 2**(1+len(tail)) == 0
