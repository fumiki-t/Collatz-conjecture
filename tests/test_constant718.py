"""Exact arithmetic for the two-sided leading coefficient and the least lifts.
No logarithms or other test modules are used.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def cells(n):
    powers = [3**t for t in range(n+1)]
    floors = [u.bit_length()-1 for u in powers]
    phases = [F(u, 2**k) for u, k in zip(powers, floors)]
    order = sorted(range(1,n+1), key=phases.__getitem__)
    cuts = [F(1)]+[phases[t] for t in order]+[F(2)]
    assert len(set(cuts)) == n+2
    for i, (a,b) in enumerate(zip(cuts,cuts[1:])):
        # z' is the midpoint on the log scale. Keep 2^(2 z') rational.
        square = a*b
        base = tuple(k+int(u*u>square) for k,u in zip(floors,phases))
        yield base, square, i, order


def candidates(n,d,r):
    for base, square, i, order in cells(n):
        forbidden = set(order[max(0,i-2*d):i+2*d])
        positions = []
        for t in range(7,n-1):
            if t in forbidden:
                continue
            if base[t+1]-base[t] == 2:
                positions.append((t,1))
            if r==2 and base[t]-base[t-1] == 2:
                positions.append((t,-1))
        assert len(positions) >= r*(base[-1]-n)-2*(9+4*d)
        for changes in combinations(positions,d):
            if any(v[0]-u[0]<3 for u,v in zip(changes,changes[1:])):
                continue
            V = list(base)
            for t,sgn in changes:
                V[t] += sgn
            yield V,square,changes


def lift(V):
    # Choose the unique odd lift among 1,3,...,2*3^n-1 by solving
    # the full forward affine relation with independent integer coefficients.
    a,b,q = 1,0,1
    for j in range(len(V)-1,0,-1):
        a,b,q = 3*a,3*b+q,q << (V[j]-V[j-1])
    residue = b*pow(q,-1,a)%a
    end = residue if residue%2 else residue+a
    start, rem = divmod(q*end-b,a)
    assert rem == 0 and start%2 and start>0 and 0<end<2*a
    return start,end


def check(V,square,changes):
    x,y = lift(V)
    orbit = [x]
    for j in range(len(V)-1,0,-1):
        v = 3*orbit[-1]+1
        assert v & -v == (1 << (V[j]-V[j-1]))
        orbit.append(v//(v&-v))
    assert orbit[-1]==y
    if len(set(orbit)) != len(orbit):
        return False
    bad = []
    for t,x in enumerate(reversed(orbit)):
        lhs = x*x*square.numerator
        rhs = y*y*square.denominator
        if lhs<rhs or lhs>4*rhs:
            bad.append((t,1 if lhs>4*rhs else -1))
    return tuple(bad) == changes


def test_three_site():
    # Compare all admissible discrepancies once the first is +2.
    checked = 0
    for i,j,k,l in product(range(1,4),repeat=4):
        u = [0,i,i+k]
        v = [2,2+j,2+j+l]
        if sum(abs(x-y) for x,y in zip(u,v))>3:
            continue
        checked += 1
        a,b = (sum(3**t*pow(2,-s,27) for t,s in enumerate(w)) for w in (u,v))
        assert (a-b)%27 != 0
    assert checked>0
    # The second digit alone does not suffice.
    assert (1+3*pow(2,-2,9)-pow(2,-2,9)-3*pow(2,-3,9))%9==0


def test_two_sided_lifts():
    for n, d in [(18,1),(24,2),(33,3),(48,2)]:
        seen = set()
        examples = 0
        for V,square,changes in candidates(n,d,2):
            _,y = lift(V)
            assert y not in seen
            seen.add(y)
            assert check(V,square,changes)
            examples += any(s<0 for _,s in changes)
        assert examples>0
        assert len(seen)=={18:184,24:1717,33:27760,48:35292}[n]


def test_unchanged():
    for n in (1,2):
        assert lift([2*t for t in range(n+1)]) == (1,1)
    for n in range(3,81):
        assert sum(check(V,s,c) for V,s,c in candidates(n,0,1)) == n+1


def test_leading_term_count():
    # A separate small check of the series used to overcount intervals.
    for n in range(1,10):
        for d in range(1,6):
            counts = [0]*(d+1)
            for sizes in product(range(d+1),repeat=d):
                used = sum(i*k for i,k in enumerate(sizes,1))
                if used>d:
                    continue
                ways = 1
                for i,k in enumerate(sizes,1):
                    ways *= comb(n,k)*(4**i)**k
                counts[used] += ways
            coeff = [F(1)]
            for k in range(1,d+1):
                coeff.append(sum(i*n*4**i*coeff[k-i] for i in range(1,k+1))/k)
            assert all(a<=b for a,b in zip(counts,coeff))
