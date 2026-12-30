"""M416--M420 finite identities only. b here is a rational test function."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def keep(x):
    return F(3*x, 3*x+1) if x % 2 else F(1)


def delta(x):
    # Ceiling of (9/40000) log2(x) from the bit length of x^9 - 1.
    exponent = ((x**9 - 1).bit_length() + 39999)//40000
    return F(1, 2 << exponent)


def children(y):
    yield 2*y
    if y % 3 == 2:
        yield (2*y-1)//3


def b(x):
    return F(x % 9 + 1, x*(x+1)) if x % 3 else F(0)


@lru_cache(None)
def c(n, y):
    if n == 0:
        return b(y)
    return min(b(y), sum(keep(x)*(1-delta(x))*c(n-1, x) for x in children(y)))


def all_cut_values(n, y):
    # Enumerate cuts, using the affine slope at each inverse edge,
    # without keep(), and enumerate children by testing the forward map.
    out = [y*b(y)]
    if n:
        branches = []
        for x in range(1, 2*y+1):
            if step(x) == y:
                slope = F(3 if x % 2 else 1, 2)
                branches.append([slope*(1-delta(x))*z for z in all_cut_values(n-1, x)])
        out.extend(map(sum, product(*branches)))
    return out


def test_weight416_exponents():
    tau = F(9, 40000)
    omega = 4*tau
    eta = F(1, 100000)
    assert 3**5 < 2**8
    assert omega * (2-eta-F(8, 5)) > 2*eta
    assert 4400*tau == F(99, 100)
    assert 4400*(F(1, 100)-omega) == F(1001, 25) > 40
    assert F(200000, 4500) > 40
    assert F(99, 100)*tau > F(1, 4500)
    assert omega + F(99, 100) + F(1, 4500) < 1
    assert 5000*tau == 1 + F(1, 8)
    assert F(41, 36) > 1 + F(1, 8)
    for j in [0, 1, 4444, 4445, 8888, 8889, 40000]:
        assert delta(2**j) == F(1, 2**(1+(9*j+39999)//40000))


def test_weight416_cuts_and_nonnegative_differences():
    found_negative = False
    for y in range(1, 100):
        old = None
        for n in range(5):
            assert y*c(n, y) == min(all_cut_values(n, y))
            assert 0 <= c(n+1, y) <= c(n, y)
            p = sum(c(n, x) for x in children(y))
            q = sum(keep(x)*c(n, x) for x in children(y))
            extra = sum(keep(x)*delta(x)*c(n, x) for x in children(y))
            assert p-c(n+1, y) >= q-c(n+1, y) >= extra >= 0
            assert q-c(n+1, y) == max(0, q-extra-b(y)) + extra
            current = (p-c(n+1, y), q-c(n+1, y))
            if old:
                assert 0 <= old[1]-current[1] <= old[0]-current[0]
            old = current
            found_negative |= q < c(n, y)
            d = lambda i, z: b(z)-c(i, z)
            defect = b(y)-sum(keep(x)*(1-delta(x))*b(x) for x in children(y))
            assert d(n+1, y) <= max(0, defect) + sum(
                keep(x)*(1-delta(x))*d(n, x) for x in children(y))
    assert found_negative


def test_weight416_killed_occupation():
    for start in range(1, 100):
        x = start
        left = F(1)
        lost = F(0)
        count = defaultdict(F)
        for _ in range(32):
            lost += left*delta(x)
            count[x] += left
            left *= keep(x)*(1-delta(x))
            assert left + lost <= 1
            x = step(x)
        for cap in (1, 2, 8, 47, 100):
            assert sum(v for z, v in count.items() if z <= cap)*delta(cap) <= 1


def test_weight416_inverse_choices():
    for z in range(1, 1000):
        if z % 3 == 0:
            continue
        options = []
        for d in range(1, 7):
            v, rem = divmod(2**d*z-1, 3)
            if rem == 0 and v % 3:
                assert v % 2 == 1 and z <= 3*v <= 64*z
                x = v
                for i in range(d):
                    assert x % 2 == (i == 0)
                    x = step(x)
                assert x == z
                options.append((d, v))
        assert len(options) == 2
        assert options[0][1] != options[1][1]


def test_weight416_forward_backward_telescope():
    # Check the finite analogue of W(D-QD) at every output, including
    # the terminal Q^(N+1)D term and contributions that revisit 1 and 2.
    def push(f):
        out = defaultdict(F)
        for x, value in f.items():
            out[step(x)] += keep(x)*value
        return out

    d = {x: b(x)-c(4, x) for x in range(1, 128)}
    qd = push(d)
    diff = {x: d.get(x, 0)-qd.get(x, 0) for x in set(d) | set(qd)}
    for n in (0, 1, 2, 20):
        result = defaultdict(F)
        for x, mass in diff.items():
            for _ in range(n+1):
                result[x] += mass
                mass *= keep(x)
                x = step(x)
        term = d
        for _ in range(n+1):
            term = push(term)
        for y in set(d) | set(term) | set(result):
            assert result[y] == d.get(y, 0) - term.get(y, 0)
