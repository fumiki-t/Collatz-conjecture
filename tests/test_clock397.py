"""Finite identities and short Collatz examples for M397–405."""
from collections import Counter
from fractions import Fraction as F
from math import comb


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def push(c):
    d = Counter()
    for x, w in c.items():
        d[step(x)] += w
    return d


def test_counts_and_composition():
    expected = (2,3,6,11,20,36,65,125,226,442,913,1679)
    for m, maximum in enumerate(expected,5):
        X = 1 << m
        c = Counter(range(X,3*X))
        for _ in range(6*m):
            c = push(c)
        assert sum(c.values()) == 2*X
        assert max(w for y,w in c.items() if y>=3) == maximum
        # Independent implementation via two short jumps of length 3m.
        def jump(x):
            for _ in range(3*m):
                x = (x + (2*x+1)*(x&1)) >> 1
            return x
        j = Counter(jump(x) for x in range(X,3*X))
        b = Counter()
        for y,w in j.items():
            b[jump(y)] += w
        assert b == c


def test_harmonic_laws():
    for m in range(2,8):
        X = 1 << m
        c = Counter({x:F(1,x) for x in range(X,3*X)})
        d = c.copy()
        for _ in range(m):
            d = push(d)
        def variation(a,b):
            return sum(abs(a[x]-b[x]) for x in a.keys()|b.keys())/2
        for _ in range(6*m):
            prev = variation(c,d)
            c,d = push(c),push(d)
            assert variation(c,d) <= prev
        assert variation(c,d) == sum(c.values())-sum((c&d).values())


def test_log_partition_and_prefix():
    # log_2 x = k-alpha*n+log_2 H; avoid real logs in the grid test.
    for den in (1,2,7,45):
        for h in range(1,22):
            for l in range(0,15):
                a = F(h*2**l,den)
                assert sum(1 <= a/3**n < 3 for n in range(-6,16) if n>=0) + sum(
                    1 <= a*3**(-n) < 3 for n in range(-6,0)) == 1
    for x in range(1,513):
        y=x
        q=0
        for k in range(1,13):
            q += y&1
            y=step(y)
            H = F(x*3**q,1<<k)
            assert F(3**q,1<<k)/H == F(1,x)
            assert H<=y


def test_binomial_shift_norms():
    for n in range(1,80):
        a = Counter({j:2*comb(n,j) for j in range(n+1)})
        b = Counter({j:comb(n+1,j) for j in range(n+2)})
        loss = sum(abs(a[j]-b[j])+abs(a[j]-b[j+1]) for j in range(-1,n+2))
        assert loss == 2*max(a.values())


def test_stopped_walk_support():
    # A path with r upwards and j total steps has multiplicative change 3^r/2^j.
    for m in range(2,50,2):
        alive = Counter({0:F(1)})
        finished = F()
        for j in range(1,3*m+1):
            nxt = Counter()
            hits = Counter()
            for r,w in alive.items():
                for s in (r,r+1):
                    ratio = F((1<<(m//2))*3**s,1<<j)
                    if ratio <= 1:
                        assert ratio > F(1,2)
                        hits[s] += w/2
                    else:
                        nxt[s] += w/2
            assert len(hits) <= 1
            assert sum(hits.values()) <= F(comb(j,j//2),1<<j)
            finished += sum(hits.values())
            alive = nxt
        assert sum(alive.values())+finished == 1
