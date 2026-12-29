"""Exact identities for M305–M307. No limiting result is inferred."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def signal(t, x):
    for _ in range(t):
        x = x//2 if x % 2 == 0 else x+x//2+1
    return 1 if x % 2 else -1


def test_m305_half_mass_for_fixed_time():
    for s in range(1,40):
        # Count all compositions by number of parts via a separate DP.
        counts = [1]
        for _ in range(1,s):
            counts = [a+b for a,b in zip([0]+counts, counts+[0])]
        assert all(c == comb(s-1, i) for i,c in enumerate(counts))
        assert sum(Q(c,2**s) for c in counts) == Q(1,2)


def test_m306_inverting_weighted_means():
    for t in range(1,9):
        weights = [Q(h**2+t*t, 2*t*t) for h in range(t)]
        coeff = [Q(i,t)*(weights[i]-weights[i-1]) for i in range(1,t)]
        assert all(c>=0 for c in coeff)
        assert sum(coeff)==weights[-1]-sum(weights)/t
        for bits in product((-1,1),repeat=t):
            means = [Q(sum(bits[:j]),j) for j in range(1,t+1)]
            assert sum(c*b for c,b in zip(weights,bits))/t == (
                weights[-1]*means[-1]-sum(c*a for c,a in zip(coeff,means))
            )


def test_m307_lifting_and_recurrence():
    for t in range(9):
        m = 2**t
        for x in range(1,2*m+1):
            assert signal(t,x+m)==-signal(t,x)
        # Expand the polynomial on each arithmetic progression separately.
        coeff = {}
        for y in range(1,6*m+1):
            coeff[2*y] = signal(t,y)
            if y % 3 == 2:
                coeff[(2*y-1)//3] = signal(t,y)
        for a in range(1,4*m+1):
            assert coeff[a] == signal(t+1,a)


def test_m307_partial_sum_with_two_different_cutoffs():
    for t in range(9):
        for N in (2,11,57,128,351):
            direct = sum(Q(signal(t+1,x),x) for x in range(1,N+1))
            even = sum(Q(signal(t,y),2*y) for y in range(1,N//2+1))
            odd = sum(Q(3*signal(t,y),2*y-1)
                      for y in range(2,(3*N+1)//2+1,3))
            assert direct == even+odd
        m=2**t
        initial = sum(Q(signal(t,x),x) for x in range(1,m+1))
        tail = sum(Q(signal(t,x),x) for x in range(m+1,8*m+1))
        assert abs(tail) <= sum(Q(1,m+i) for i in range(1,m+1)) < 1
        assert abs(initial) <= sum(Q(1,x) for x in range(1,m+1))


def test_m307_balanced_words_with_linear_growth():
    def fake(t,x):
        return 1-2*(((x-1)>>t)&1)
    for s in range(1,11):
        words = {tuple(fake(t,x) for t in range(s)) for x in range(1,2**s+1)}
        assert len(words)==2**s
        assert all(fake(s,x+2**s)==-fake(s,x) for x in range(1,2**s+1))
        assert sum(Q(fake(s,x),x) for x in range(1,2**s+1)) > Q(s,2)
    assert fake(1,1)!=signal(1,1)


def test_m307_a_pointwise_sign_obstruction_at_two_times():
    r = Q(19,20)
    tail = r**257/(1-r)
    for t,lo,hi in ((15,106,107),(16,426,427)):
        v = sum(signal(t,x)*r**x for x in range(1,257))
        assert Q(lo,1000)<v-tail and v+tail<Q(hi,1000)
