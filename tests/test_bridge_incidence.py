"""Exact controls for M24–M27; no test of an asymptotic threshold."""

from fractions import Fraction as F
from itertools import combinations, product


def path(x, size):
    w = ""
    for _ in range(size):
        w += str(x % 2)
        x = (3*x+1)//2 if x % 2 else x//2
    return w, x


def test_two_actual_hits():
    y = 33215
    w, z = path(y, 6)
    assert w == "111111" and z == 378350
    seen = set()
    for d in range(2, 7):
        for f in range(d-1):
            v, rem = divmod((y << d)-(1 << f), 3)
            if rem or (v-z) % 729 or 3**7 <= 2**(6+d):
                continue
            u = y + 64*((v-z)//729)
            assert path(u, 6+d) == (w+"0"*f+"1"+"0"*(d-f-1), y)
            seen.add((u, d, f))
    assert seen == {(31103, 5, 0), (15551, 4, 1)}


def v(n, prime):
    assert n
    if n < 0:
        n = -n
    count = 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def words():
    family = {"11101"*r+"1100"*s for r in range(4) for s in range(4)}
    family.update(map("".join, product(("110", "111"), repeat=3)))
    family.update(path(x, 4*m)[0] for m in range(1, 10)
                  for x in (2**m-1, 8**m-5))
    return family


def c(w):
    return sum(2**j * 3**w[j+1:].count("1")
               for j, bit in enumerate(w) if bit == "1")


def test_three_points():
    for w in words():
        pos = [0]+[i+1 for i, bit in enumerate(w) if bit == "1"]
        vals = [c(w[:p])*3**(len(pos)-j) for j, p in enumerate(pos)]
        for i, j in combinations(range(len(vals)), 2):
            diff = vals[j]-vals[i]
            assert diff > 0
            assert v(diff, 2) == pos[i+1]-1
            assert v(diff, 3) == len(pos)-j
        for i, j, k in combinations(range(len(vals)), 3):
            diffs = (vals[j]-vals[i], vals[k]-vals[j], vals[k]-vals[i])
            assert len({x >> v(x, 2) for x in diffs}) == 3


def formal(w, x):
    for bit in w:
        x = (3*x+1)/2 if bit == "1" else x/2
    return x


def test_translated_residual():
    # Arithmetic identity including non-hits and negative U.
    for w in words():
        stops = [i+1 for i, b in enumerate(w) if b == "1"]
        for n in range(1, len(stops)//2+1):
            left = w[:stops[n-1]]
            right = w[stops[n-1]:stops[2*n-1]]
            l, m = len(left), len(right)
            for d, f in ((3, 0), (5, 2), (6, 1)):
                u = d+m-l
                r = (3*c(right)+2**(m+f)-F(2)**u*c(left))/3**n
                for y, z in ((F(11), F(7)), (F(-1, 2), F(2, 9))):
                    err = 2**d*formal(left, y)-3*formal(right, z)-2**f
                    assert F(2)**u*y-3*z-r == F(2**m, 3**n)*err
                    assert F(2)**(-u)*(r-3*F(c(right), 3**n)) == (
                        F(2)**(l+f-d)/3**n - F(c(left), 3**n))


def test_formal_parity_boundary():
    # The two maps are formal; the wrong one cannot restore odd denominator.
    for x in (F(-5), F(0), F(5, 7), F(-8, 3)):
        for length in range(1, 7):
            for bits in product("01", repeat=length):
                y = x
                ok = True
                for bit in bits:
                    ok &= y.numerator % 2 == int(bit)
                    y = formal(bit, y)
                    assert bool(y.denominator % 2) == ok


def test_multi_odd_spread():
    # Every suffix with j ones and e zeros; formal inverse offset at zero.
    for j, e in product(range(5), repeat=2):
        offsets = []
        for positions in combinations(range(j+e), j):
            v = F(0)
            for i in reversed(range(j+e)):
                v = (2*v-1)/3 if i in positions else 2*v
            offsets.append(v)
        assert max(offsets)-min(offsets) == (2**e-1)*(1-F(2, 3)**j)
