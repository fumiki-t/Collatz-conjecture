"""Arithmetic checks on the untilted ternary law. No asymptotic inference."""

from fractions import Fraction as F
from itertools import combinations
from collections import Counter


def next_distribution(prob):
    # Compute B from the low end by the random recurrence (1+3B')/2^e.
    size = 3*len(prob)
    order = 2*len(prob)
    out = [F(0)]*size
    for e in range(1, order+1):
        power = pow(2, -e, size)
        mass = F(1, 2**e)/(1-F(1, 2**order))
        for b, p in enumerate(prob):
            out[((1+3*b)*power) % size] += p*mass
    return out


def test_odd_representatives_and_discount():
    prev = [F(1)]
    for n in range(1, 6):
        q = 3**n
        prob = next_distribution(prev)
        assert sum(prob) == 1
        assert all(prob[b] == 0 for b in range(0, q, 3))
        layers = Counter()
        for y in range(1, 2*q, 2):
            left = q*prob[y % q]/y
            right = F(0)
            # Each congruence for the parent repeats after the order of 2.
            for e in range(1, 2*len(prev)+1):
                num = (y << e)-1
                if num % 3:
                    continue
                v = num//3
                assert v % 2 and (3*v+1) >> e == y
                hn = len(prev)*prev[v % len(prev)]/v
                right += hn*F(3*v, 3*v+1)/(1-F(1, 2**(2*len(prev))))
            assert right == left
            layers[min(F(1), left)] += 1
        # Integral of 2t times the survivor count for a finite table.
        acc = F(0)
        knots = sorted({F(0), F(1), *layers})
        for a, b in zip(knots, knots[1:]):
            acc += (b*b-a*a)*sum(k for z, k in layers.items() if z > a)
        assert acc == sum(t*t*k for t, k in layers.items())
        prev = prob


def test_harmonic_injection():
    for n in range(1, 8):
        starts = set()
        q = 3**n
        for s in range(n, n+9):
            for prefix in combinations(range(1, s), n-1):
                times = prefix+(s,)
                c = sum(3**j*2**(s-i) for j, i in enumerate(times))
                y = c*pow(2, -s, q) % q
                if y % 2 == 0:
                    y += q
                v, rem = divmod((y << s)-c, q)
                assert rem == 0 and 0 < v < 2**(s+1) and v % 2
                assert v not in starts and q*v < 2**s*y
                starts.add(v)
                x = v
                for i, j in zip(reversed((0,)+prefix), reversed(times)):
                    x = 3*x+1
                    assert x & -x == 2**(j-i)
                    x >>= j-i
                assert x == y


def lower_layer(old, n, scale):
    # Approximate scale*rho_n from below. The error bound is separate.
    m = 3*len(old)
    out = [-1]*m
    for a in range(m):
        if out[a] >= 0:
            continue
        orbit = [a]
        z = (2*a) % m
        while z != a:
            orbit.append(z)
            z = 2*z % m
        # Initialise the recursion at a by unfolding 96 steps.
        h = 0
        for i in reversed(range(96)):
            b = orbit[i % len(orbit)]
            term = 3*old[((2*b-1)//3) % len(old)] if b % 3 == 2 else 0
            h = (h+term)//2
        for b in reversed(orbit):
            term = 3*old[((2*b-1)//3) % len(old)] if b % 3 == 2 else 0
            h = (h+term)//2
            out[b] = h
    assert scale*3**n < 2**96 and min(out) >= 0
    return out


def certify(nmax=12):
    scale = 2**64
    old, err = [scale], 0
    for n in range(1, nmax+1):
        new = lower_layer(old, n, scale)
        bound = 3*err+3
        assert sum(new) <= scale*len(new) <= sum(new)+bound*len(new)
        winner, top, runner = 0, -10*scale, -10*scale
        for x in range(1, 2*len(new), 2):
            diff = new[x % len(new)]-old[x % len(old)]
            lo = (diff-err)//x
            hi = -(-(diff+bound)//x)
            if lo > top:
                runner = max(runner, top_hi if winner else -10*scale)
                winner, top, top_hi = x, lo, hi
            else:
                runner = max(runner, hi)
        assert top > max(0, runner)
        decimal = (top*10**8+scale//2)//scale
        assert (decimal-1)*scale < top*10**8
        assert top_hi*10**8 < (decimal+1)*scale
        yield n, winner, decimal
        old, err = new, bound


def test_max_increment():
    rows = list(certify())
    assert [x for _, x, _ in rows] == [5, 1, 13, 5, 1, 161, 121, 91, 137, 103, 155, 233]
    assert [d for _, _, d in rows] == [
        20000000, 14285714, 6360474, 9291410, 3667409, 2645875,
        2628050, 2636314, 2611757, 2628720, 2557386, 2550653]
    for n, x, _ in rows[5:]:
        z = x
        for _ in range(n):
            z = 3*z+1
            z //= z & -z
            assert z != x
        if n < len(rows):
            w = 3*x+1
            assert w//(w & -w) == rows[n][1]
