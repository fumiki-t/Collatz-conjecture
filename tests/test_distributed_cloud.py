"""Exact finite controls only. No sampled Fourier magnitudes or asymptotic inference."""
from collections import Counter
from fractions import Fraction
from itertools import product

import pytest


def test_character_cancellation_after_differencing():
    # Check vanishing by balanced triples, without complex arithmetic.
    for d in (1, 2):
        period = 2*3**(2*d-1)
        step = 2*3**(d-1)
        for m in range(2*d+1, 4*d+1):
            r = (m-1)//d - 1
            mod = 3**m
            failures = 0
            size = 3**d
            # Difference t has size-|t| ordered pairs of lifts.
            for ds in product(range(1-size, size), repeat=r):
                factor, mass = 1, 1
                for t in ds:
                    mass *= size-abs(t)
                    factor *= pow(2, step*max(0,t), mod)-pow(2, step*max(0,-t), mod)
                counts = Counter(factor*pow(2, x, mod) % mod for x in range(period))
                if any(counts[(u+mod//3) % mod] != counts[u] for u in counts):
                    failures += mass
            assert failures*2**d <= 2**r*size**(2*r)


def replay(x, L):
    bits = []
    for i in range(L):
        assert x > 0
        if x % 2:
            bits.append(i)
            x = (3*x+1)//2
        else:
            x //= 2
    return x, bits


def test_small_window_coverage_and_replay():
    # Small diagnostic below the sufficient threshold: no claim of sharpness.
    q, b = 3, 1
    mod = 3**(q+b)
    W = 18
    words = {}
    for j, k in product(range(1,W+1), range(W+1,2*W+1)):
        B = (1<<k) + 3*(1<<j) + 9
        words[B % mod] = (B, [0,j,k])
    assert set(words) == {u for u in range(mod) if u % 3}
    for z,c,L in product((1,2,5,7), range(3), (37,38,47)):
        B, indices = words[((z<<L)-3**q*c) % mod]
        n = ((z<<L)-B)//3**q
        assert n%3 == c and replay(n,L) == (z,indices)
        assert replay(n+2,L) != (z,indices)


def test_d1_parameters_nonzero_differences():
    # r=1,2,3 occur; arithmetic only, not an enumeration at those moduli.
    for q,b,d in [(15,2,8), (48,2,14), (98,2,21)]:
        N = q+b
        R = (N+d-1)//d-2
        assert R > 0 and (q-1)*(d-R) > 2**R*(2*N+1)
        for m in range(2*d+1,N+1):
            r = (m-1)//d-1
            assert 1 <= r <= R and d < m-r*d <= 2*d


def lift_record(x, length):
    path = [x]
    for _ in range(length):
        path.append(replay(path[-1],1)[0])
    y = path[-1]
    assert y > max(path[:-1])
    q = sum(n%2 for n in path[:-1])
    a = (y-1) % 3**q + 1
    u = x - ((y-a)//3**q << length)
    assert replay(u,length) == (a,[i for i,n in enumerate(path[:-1]) if n%2])
    states = [replay(u,j)[0] for j in range(length)]
    assert max(states) < a and len(set(states)) == length
    assert a >= length+1 and length**30 < 32**30*a**29
    return a < y


def test_record_transfers():
    starts = [27,31,703] + [x for m in range(2,10) for x in (2**m-1,8**m-5)]
    words = ["11101","1100","11101"*2+"1100"*3]
    words.extend("".join(w) for w in product(("110","111"),repeat=3))
    for word in words:
        x = 0
        for j,b in enumerate(word):
            if replay(x,j)[0]%2 != int(b):
                x += 2**j
        starts.append(x)
    nontrivial = 0
    for x in starts:
        path = [x]
        for _ in range(24):
            y = replay(path[-1],1)[0]
            if y > max(path):
                for j,n in enumerate(path):
                    nontrivial += lift_record(n,len(path)-j)
            path.append(y)
    assert nontrivial > 0
    with pytest.raises(AssertionError):
        lift_record(2,1)


def test_positive_even_denominator_record_limit():
    # Lift the same 3-adic congruence to different ordinary record paths.
    for k in (1, 2, 5, 10, 20):
        word = "1"*k+"001111"
        q = k+4
        mod = 3**q
        a = 179*pow(64,-1,mod) % mod
        y = a + mod
        x = y
        for bit in word[::-1]:
            if bit == "1":
                x, rem = divmod(2*x-1,3)
                assert rem == 0
            else:
                x *= 2
            assert 0 < x < y
        assert replay(x,len(word)) == (y,[i for i,b in enumerate(word) if b == "1"])


def test_odd_denominator_finite_exclusion():
    for a in (Fraction(1), Fraction(5,7), Fraction(11,5)):
        layer = {(a,0)}
        for j in range(1, 25):
            layer = {(v,q+e) for u,q in layer for e in (0,1)
                     if 2**j <= 3**(q+e)
                     for v in [(2*u-e)/3**e] if v.denominator%3}
            if not layer:
                break
        assert not layer
