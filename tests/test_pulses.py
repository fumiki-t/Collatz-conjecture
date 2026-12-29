"""Exact finite identities for M295--M297. No asymptotic conclusion is tested."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache


def _step(x):
    y = 3*x+1
    y //= y & (-y)
    return y


def _weight(x):
    return Q(3*x,3*x+1)**2


def _chi(p,y):
    if p == 1:
        return (-1,0,1)[y%3]
    return (Q(-1),Q(-2,5),Q(7,5))[y%3]


@lru_cache(None)
def _fold(n,y,p,signed):
    # Sum over all inverse n-gap words. The first gap is periodic in residues.
    if not n:
        return _chi(p,y) if signed else Q(1)
    m = 3**(n-1+int(signed))
    period = 2*m
    z = Q(0)
    for e in range(1,period+1):
        u, r = divmod((y<<e)-1,3)
        if r == 0:
            z += Q(3,2**e)**p * _fold(n-1,u%m,p,signed)
    return z/(1-Q(1,2**(p*period)))


def test_m295_m296_one_more_inverse_gap():
    for p in (1,2):
        for n in range(4):
            for y in range(1, 2*3**(n+1), 2):
                jump = _fold(n+1,y,p,False)-_fold(n,y,p,False)
                assert jump == _fold(n,y,p,True)
                assert abs(_fold(n,y,1,True)) <= 2**n
    # The first inverse edge of the 1-cycle has gain 3/4. Its removal
    # gives distinct vertices, and must be handled at N = 0.
    q = [Q(1)]
    for n in range(1,5):
        q.append(_fold(n,1,1,False)-Q(3,4)*_fold(n-1,1,1,False))
    assert q[1]-q[0] == _chi(1,1)-Q(3,4)
    for n in range(1,4):
        assert q[n+1]-q[n] == _fold(n,1,1,True)-Q(3,4)*_fold(n-1,1,1,True)


def _source_mass(n,cutoff):
    w = defaultdict(Q)
    for u in range(1,cutoff+1,2):
        y,t = u,0
        for _ in range(n):
            y = 3*y+1
            while y%2==0:
                t += 1
                y //= 2
        w[y] += Q(3**n,2**t*y)**2
    return w


def test_m295_transport_and_cancellation():
    cutoff = 211
    masses = [_source_mass(n,cutoff) for n in range(12)]
    collisions = 0
    for m,n,r in zip(masses,masses[1:],masses[2:]):
        pos,neg = defaultdict(Q),defaultdict(Q)
        before,loss = Q(0),Q(0)
        for y in set(m)|set(n):
            h = n[y]-m[y]
            a = max(h,0)
            before += a
            loss += (1-_weight(y))*a
            pos[_step(y)] += _weight(y)*a
            neg[_step(y)] += _weight(y)*max(-h,0)
        after,overlap = Q(0),Q(0)
        for z in set(pos)|set(neg)|set(n)|set(r):
            assert r[z]-n[z] == pos[z]-neg[z]
            after += max(r[z]-n[z],0)
            overlap += min(pos[z],neg[z])
        collisions += overlap>0
        assert before-after == loss+overlap
    assert collisions > 0


def test_m296_cycle_entry_and_cutoff():
    cutoff = 511
    remaining = set(range(1,cutoff+1,2))
    endpoints = {u:u for u in remaining}
    old = Q(0)
    for n in range(12):
        hit = sum(Q(1,u) for u,y in endpoints.items() if y==1)
        new = {u for u in remaining if endpoints[u] == 1}
        assert hit-old == sum(Q(1,u) for u in new)
        old = hit
        remaining -= new
        endpoints = {u:_step(y) for u,y in endpoints.items()}
    assert 1 not in remaining and remaining
    # sqrt(6)/(sqrt(2)-1) < 6, verified without floating point.
    assert 72**2*2 < 102**2


def test_m297_exact_maximum_search_for_squares():
    for n in range(4):
        m=3**(n+1)
        vals = [max(0,_fold(n,y,2,True))/y**2 for y in range(1,2*m,2)]
        assert max(vals)>0
        for k in range(1,4):
            shifted = [max(0,_fold(n,y,2,True))/y**2
                       for y in range(1+2*k*m,2*(k+1)*m,2)]
            assert max(shifted) <= max(vals)
