"""Regression examples only; no accepted certificate or asymptotic inference."""
from fractions import Fraction as F

import pytest


def replay(x, t):
    odds = 0
    for _ in range(t):
        odds += x % 2
        x = (3*x+1)//2 if x % 2 else x//2
    return x, odds


def check(z, lam, exps, end):
    # Recover every intermediate point from the claimed ordinary source.
    x = end
    states = [end]
    for e in reversed(exps):
        assert x % 2 and x % 3
        y = 3*x+1
        assert y & -y == 2**e
        x = y >> e
        states.append(x)
    assert x == z
    length = ones = lost = 0
    costs = []
    cells = set()
    for i, (x, e) in enumerate(zip(reversed(states), exps)):
        r = x - lam*2**length/3**i
        assert r > 0
        if i+1 < len(exps):
            # Check all smaller indices by ordinary forward evaluation.
            legal = []
            for k in range(1, e+1):
                v = (x*2**k-1)//3
                if v % 3 and 3*v+1 == x*2**k and 3**(i+1)*v > lam*2**(length+k):
                    legal.append(k)
            assert legal[-1] == e
            costs.append((e-legal[0])//2)
            ones += e == 1
        ell = sum(r*2**k <= 1 for k in range(1, e+1))
        lost += e-ell
        for u in range(ell):
            v = 0
            while r*2**u*3**v < 1:
                t, j = length+u, i-v
                assert (t, j) not in cells
                cells.add((t, j))
                assert int(lam*2**t*F(3)**(-j))+1 == x*2**u*3**v
                v += 1
        for u in range(6, ell-6):
            t = length+u
            a = lam*2**t/3**i
            n = int(a)+1
            assert n % 64 == 0 and n % 3 and 0 < n-a < F(1, 64)
            assert replay(n, t) == (z, i)
            assert any((2**k*n-1) % 9 in (3, 6) and
                       (2**k*n-1)*3**i <= lam*2**(t+k) for k in range(1, 7))
        length += e
    assert end*3**len(exps) <= lam*2**length
    assert sum(costs) <= ones and lost <= 9*len(exps)
    assert 4**sum(costs)*2**ones <= 3**ones*6**sum(s > 0 for s in costs)
    return costs


def test_two_excursions():
    assert check(13, F(831, 64), [8,1,4,1,1,5,3,1,1], 22135) == [0,0,1,0,0,0,1,0]
    assert check(5, F(39, 8), [5,1,1], 23) == [0,0]


@pytest.mark.parametrize("end,lam", [(22137, F(831, 64)), (22135, F(13))])
def test_bad_trace(end, lam):
    with pytest.raises(AssertionError):
        check(13, lam, [8,1,4,1,1,5,3,1,1], end)


def test_long_edge_and_exact_terminal_boundary():
    # A deliberately large exponent at a dyadic threshold; G5 nonvacuous.
    e = 62
    z = 1
    x = (2**e*z-1)//3
    assert x % 3
    assert check(z, F(3*x, 2**e), [e], x) == []


def test_forced_siblings():
    z = x = 5
    prefix = []
    examples = []
    for j in range(1, 10):
        e = next(k for k in range(2*j+5, 2*j+11) if 2**k*x % 9 in (4, 7))
        examples.append((prefix+[e-6], (2**(e-6)*x-1)//3))
        prefix.append(e)
        x = (2**e*x-1)//3
    lam = F(3**len(prefix)*x, 2**sum(prefix))
    for word, end in examples:
        assert not any(check(z, lam, word, end))
