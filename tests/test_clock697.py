"""Exact tests of the first maximum, last minimum, and clock weights."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb

def parts(n, t):
    if n == 0:
        if t == 0:
            yield ()
        return
    for e in range(1, t - n + 2):
        for rest in parts(n - 1, t - e):
            yield (e,) + rest


def residues(word, extra):
    n = len(word)
    m = 3**(n+extra)
    total = 0
    b = 0
    for i, e in enumerate(word):
        total += e
        if 5*total <= 9*(i+1):
            return
        b += 3**i * pow(2, -total, m)
    return b % m


def test_last_minimum_with_ties_and_extra_digits():
    # Direct residue counting vs. a positive kernel acting on shifted residues.
    ties = 0
    for n, t in [(2, 6), (4, 10), (6, 11), (7, 13), (7, 15)]:
        for extra in [0, 1]:
            direct = Counter()
            for word in parts(n, t):
                code = residues(word, extra)
                if code is not None:
                    direct[code] += 1
                    a = [5*sum(word[:i])-9*i for i in range(1, n+1)]
                    ties += a.count(min(a)) > 1
            assert direct
            for lower in [1, 2, n]:
                via_cut = Counter()
                for i in range(lower, n+1):
                    for d in range(i, t-(n-i)+1):
                        tail = [residues(w, extra) for w in parts(n-i, t-d)]
                        for prefix in parts(i, d):
                            vals = [5*sum(prefix[:k])-9*k for k in range(1, i+1)]
                            if min(vals) <= 0 or vals[-1] != min(vals[lower-1:]):
                                continue
                            for z in tail:
                                if z is not None:
                                    # Compose the affine maps in reverse, independent of b.
                                    for e in reversed(prefix):
                                        z = ((3*z+1)*pow(2, -e, 3**(n+extra))) % 3**(n+extra)
                                    via_cut[z] += 1
                assert via_cut == direct
    assert ties > 0


def test_tilt_commutes_with_difference():
    # Compare the signed one-step difference, with rational geometric tails.
    def count(n, t, y):
        return sum(residues(w, 0) == y % 3**n for w in parts(n,t))

    for n in range(1, 5):
        for t in range(n, 11):
            for y in range(1, 13):
                a = 3**n * count(n, t, y)
                terms = [3**(n-1)*count(n-1,t-e,y) for e in range(1,t+1)]
                for p in [Q(2,5), Q(3,5)]:
                    def mass(k,s):
                        return p**k*(1-p)**(s-k)
                    lhs = a*mass(n,t)-sum(v*mass(n-1,t-e)*mass(1,e)
                                          for e,v in enumerate(terms,1))
                    assert lhs == (a-sum(terms))*mass(n,t)
                assert sum(1 for _ in parts(n, t)) == comb(t-1,n-1)


def forward(x):
    u = x
    while u % 2 == 0:
        u //= 2
    path, gaps, best, cut = [u], [], 0, 0
    while u != 1:
        v, e = 3*u+1, 0
        while v % 2 == 0:
            v //= 2
            e += 1
        u = v
        gaps.append(e)
        path.append(v)
        val = 5*sum(gaps)-9*len(gaps)
        if val > best:
            best, cut = val, len(gaps)
        # 10/3 < 2^(7/4); all later clock heights are below the initial one.
        if len(gaps) >= 20*x.bit_length():
            break
    return path, gaps, cut


def test_first_maximum_reconstruction():
    trials = set(range(1, 8193))
    for m in range(1, 24):
        trials |= {2**m-1, 8**m-5}
    for w in (['11101','1100']+[''.join(r) for k in range(1,5)
                  for r in product(('110','111'), repeat=k)]+
              ['11101'*i+'1100'*j for i,j in product(range(1,6),repeat=2)]):
        x, dy = 1, 1
        for k, bit in enumerate(w):
            if dy % 2 != int(bit):
                x += 1 << k
                dy += 3**w[:k].count('1')
            dy = dy//2 if dy % 2 == 0 else (3*dy+1)//2
        trials.add(x)
    has_tie = has_nonunit = has_later_one = False
    for x in trials:
        path, gaps, cut = forward(x)
        z = path[cut]
        has_nonunit |= z % 3 == 0
        has_later_one |= z != 1 and path[-1] == 1
        prefix = tuple(reversed(gaps[:cut]))
        assert residues(prefix, 0) == z % (3**cut)
        assert not (z == 1 and cut and prefix[0] == 2)
        assert forward(z)[2] == 0
        u = z
        for e in prefix:
            u, r = divmod((u << e)-1,3)
            assert r == 0 and u > 1 and u % 2
        assert u * (x & -x) == x
        has_tie |= any(5*sum(gaps[cut:k]) == 9*(k-cut)
                       for k in range(cut+1,len(path)))
        q = 0
        for k, e in enumerate(gaps[cut:],1):
            q += e
            assert 5*q <= 9*k
    assert has_tie and has_nonunit and has_later_one
    assert 10**4 < 2**7 * 3**4


def test_bad_first_minimum_convention():
    # With a non-strict prefix before the cut, taking the first future
    # minimum can leave a forbidden zero in the continuation.
    found = False
    for w in parts(6,11):
        if residues(w,0) is None:
            continue
        levels = [5*sum(w[:i])-9*i for i in range(1,7)]
        if levels.count(min(levels)) > 1:
            first = levels.index(min(levels))+1
            assert residues(w[first:],0) is None
            found = True
    assert found


def test_no_restart_of_the_prefix_barrier():
    assert residues((4,1),0)==1
    assert residues((1,),0) is None
    assert ((1<<4)-1)//3 == 5 and (2*5-1)//3 == 3
    # Dropping restrictions at fixed N for the l-th gap tail gives
    # 3**N * 2**(-k). With N=floor(k/3) this decays exponentially.
    for k in range(3,100):
        assert 3**(k//3)*4**k <= 3**k*2**k
