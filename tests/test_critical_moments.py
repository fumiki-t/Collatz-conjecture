"""Finite identities and adversarial examples for M281–M304 only."""
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import runpy

import pytest

NOTES = Path(__file__).resolve().parents[1] / "research/notes/critical-moments-20261230"


def step(y):
    return y//2 if not y % 2 else (3*y+1)//2


def gaps(y, t):
    bits = []
    for _ in range(t):
        bits.append(y % 2)
        y = step(y)
    return [i for i, v in enumerate(bits) if v]


def test_m281_m282_stopped_integer_inversion():
    for X in (17, 111, 1024):
        for Y in (3, 5, 10, X):
            for x in range(X, 2*X):
                y, H, e = x, [], []
                j = (x & -x).bit_length()-1
                y >>= j
                while y > Y:
                    assert y not in H
                    H.append(y)
                    d = ((3*y+1) & -(3*y+1)).bit_length()-1
                    e.append(d)
                    y = (3*y+1) >> d
                s, B = 0, F(0)
                for i, d in enumerate(reversed(e), 1):
                    s += d
                    B += F(3**(i-1), 2**s)
                    assert (y-B) * F(2**s, 3**i) == H[-i]
                assert (y-B) * F(2**(j+s), 3**len(e)) == x
                assert (s, len(e)) == (sum(e), len(gaps(x, j+s)))
                assert F(2**s, X * 3**len(e)) * F(3**len(e), 2**s) == F(1, X)


def test_m283_m284_partial_ties_and_multiplicity():
    N = 512
    layer = {x: (x, 0, x, None) for x in range(N, 3*N)}
    for s in range(22):
        counts, nxt = Counter(), {}
        for x, (y, q, low, j) in layer.items():
            j0 = s if j is None else j
            if y <= 2*low:
                counts[y, q, j0] += 1
            if y % 2 and j is None:
                j = s
            v = step(y)
            nxt[x] = (v, q+y%2, min(v, low), j)
        for (y, q, j), total in counts.items():
            assert 3**(q+1)*total <= 2*(3+q)*2**(s-j)
        layer = nxt


def test_m286_time_and_chinese_remainder():
    for k in range(1,5):
        for d in range(4):
            n = k+d
            counts = Counter()
            for y in range(1, 27*2**n, 2):
                ones = gaps(y,n)
                if any(1 <= i <= d for i in ones):
                    continue
                tail = tuple(i for i in ones if i>d)
                counts[y % 27, tail] += 1
            assert len(counts) == 27*2**(k-1) and set(counts.values()) == {1}
    cases = 0
    for n in range(3,16):
        for x in range(2,200,2):
            ones = gaps(x,2*n+1)
            if not ones:
                continue
            j, m, d = ones[0], len(ones)-1, 2*n-ones[-1]
            s = 2*n-j-d
            V = F(4,3)**n*F(3**m,2**(j+s))
            assert V == 3**m*F(2**d,3**n)
            assert V != F(2**(d+j),3**n)*3**m
            cases += 1
    assert cases > 1000


def test_m290_m291_cost_of_two_phases():
    # 3^phase before multiplying by ln(3)/2. The threshold is 2.
    for a in (F(5,2), F(21,10), F(29,10)):
        for b in (F(3,2), F(11,10)):
            for bit in (0, 1):
                errors = []
                for g in (a,b):
                    err = (g-2)*bit + max(0,2-g)
                    assert err >= 0
                    errors.append(err)
                assert sum(errors) >= min(a-2,2-b)>0
    for z in range(1,1024,2):
        options = [e for e in range(10,16) if (2**e*z-1)%9 in (3,6)]
        assert len(options) == (0 if z%3 == 0 else 2)


def test_m292_integer_cutoff_and_wrong_finite_signs():
    with (NOTES/"bit_counts.csv").open() as f:
        rows = list(DictReader(f))
    assert len(rows)==68
    signs = set()
    for r in rows:
        i,N,t,count = (int(r[k]) for k in ("index","starts","steps","odd"))
        if r["parameter"]=="k":
            assert N == 2**i
            assert 4**t <= N*N*3**t and N*N*3**(t+1) < 4**(t+1)
            signs.add((count*2>N)-(count*2<N))
        else:
            assert 3**i*N <= 4**i < 3**i*(N+1) and t==2*i
        if N<=10000:
            assert count == sum(t in gaps(x,t+1) for x in range(1,N+1))
    assert signs=={-1,0,1}
    verify = runpy.run_path(str(NOTES/"verify_counts.py"))["verify"]
    for col in ("index","starts","steps"):
        bad = [dict(rows[0], **{col: "0"})]+rows[1:]
        with pytest.raises(ValueError):
            verify(bad)


def test_m298_m301_explicit_inequalities():
    f = runpy.run_path(str(NOTES/"cycles281.py"))
    f["lcm_bound"]()
    f["integral_bounds"]()
    f["packet"]()
    assert f["entropy"]() > 73


def test_m299_endpoint_integrality_by_direct_expansion():
    # The two choices of sign and both parities of n. Work with full
    # coefficients rather than the prime-by-prime minimum in the note.
    for n,h in product((1,2,3,4), (0,1)):
        e = 2*h if n%2 else 1
        poly = [1]
        for a,b,p in [(1,1,27*n),(2,3,52*n),(3,4,4*n),(4,5,10*n),
                      (8,9,43*n+e),(8,11,2*n)]:
            for _ in range(p):
                poly = [-b*poly[0]] + [a*x-b*y for x,y in zip(poly,poly[1:])] + [a*poly[-1]]
        k = 69*n+h
        assert poly[k]*(-1)**(1+h)>0
        for u in [F(1),F(9,8),F(3,2)]:
            for i,c in enumerate(poly):
                assert (c*u**(i-k)).denominator == 1
                assert abs(i-k)<=69*n+1


def test_m302_exact_constants_by_different_counts():
    # Omit even steps by jumping to the next odd integer. The first
    # strict descent may occur partway through a division run.
    steps_max = 0
    for x in range(3, 1<<19, 2):
        y = x
        steps = 0
        while y >= x:
            z = 3*y+1
            d = (z & -z).bit_length()-1
            if z >> d < x:
                d = min(d, (z//x).bit_length())
            steps += d
            y = z>>d
            assert steps<=173
        steps_max = max(steps_max, steps)
    assert steps_max == 173
    S = F(0)
    for a in range(20,513):
        left = 0
        c = 1
        q = 0
        while 100*3**q <= 99*2**(a-1):
            left += c
            c = c*(a-q)//(q+1)
            q += 1
        S += 1-F(left, 2**a)
    assert int(S*10**8) == 431191910
    assert 1000*S<4315


def test_m304_trivial_cycle_endpoint_and_adversarial_inputs():
    # No nontrivial cycle assumed absent. Check the finite family by
    # direct iteration with a large enough cap, including repeated words.
    xs = {2**k-1 for k in range(1,81)} | {8**k-5 for k in range(1,30)}
    words = ["".join(w) for w in product(("110","111"),repeat=5)]
    words += ["11101"*r+"1100"*s for r,s in product(range(6),repeat=2) if r+s]
    for word in words:
        a,b = 1,0
        x = 0
        for i,c in enumerate(word):
            if (a*x+b)//2**i%2 != int(c):
                x += 1<<i
            if c == "1":
                a,b = 3*a,3*b+(1<<i)
        x = x or 2**len(word)
        assert gaps(x,len(word)) == [i for i,c in enumerate(word) if c == "1"]
        xs.add(x)
    for x in xs:
        y, q = x, 0
        for n in range(1,400):
            for _ in range(2):
                q += y%2
                y = step(y)
            if 4**n <= 3**n*x and 3**(n+8)*x < 4**(n+8) and q==n-13:
                assert y in (1,2)
            assert (y%4==3) == (y%2==1 and step(y)%2==1)
