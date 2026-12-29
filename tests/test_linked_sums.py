"""Small exact adversarial regressions for the OPEN M65–M70 notes."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd


def log2_bounds(x):
    # 36-bit absolute enclosures using the series at the reduced mantissa.
    x = Q(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < Q(2)**k:
        k -= 1
    x /= Q(2)**k
    assert 1 <= x < 2

    def ln(z):
        t = (z-1)/(z+1)
        lo = sum(2*t**i/i for i in range(1,33,2))
        return lo, lo+2*t**33/(33*(1-t*t))
    a,b = ln(x)
    c,d = ln(Q(2))
    assert b/c-a/d < Q(1,2**36)
    return k+a/d, k+b/c


def test_exponents():
    lo,hi = log2_bounds(3)
    assert lo > Q(158496,100000) and hi < Q(158497,100000)
    def upper(R):
        delta = log2_bounds(Q(R)/2)[1]
        pair = max(0, delta-hi+1)
        return (Q(3,2)*delta-(Q(11,3)-2*hi)*pair)/(2*lo)
    assert upper(4) < Q(40816,100000) < Q(100,245)
    assert upper(3) < Q(277,1000)
    assert upper(Q(27,8)) < Q(331,1000)
    for h, width, bound in [(8, 2-lo,Q(8328,100000)),(242,2*hi-3,Q(2218,10**6))]:
        H = h-sum(comb(h,j)*log2_bounds(comb(h,j))[0]
                  for j in range(h+1))/2**h
        assert H*width/(h*lo) < bound
    assert Q(8328,100000)*12 < 1 and Q(2218,10**6)*450 < 1


def test_linked_options():
    for a,d in [(485,306),(1054,665),(24727,15601)]:
        assert gcd(a,d)==1
        for cutoff in (1,2*d-a,(a-d),d-1,d):
            linked = []
            for i in range(d):
                s = a*i % d
                t = a*(i+1) % d
                if s < cutoff and t < cutoff and (s+a)//d == 1:
                    linked.append(i)
            assert len(linked) == max(0,cutoff-(a-d))
            assert set(linked).isdisjoint((i+1)%d for i in linked)
    pairs = [(x,y) for x,y in product(range(2),repeat=2) if 1+x-y>=1]
    sums = {(x+u,y+v) for (x,y),(u,v) in combinations_with_replacement(pairs,2)}
    assert len(pairs)==3 and len(sums)==6


def test_power_range_and_triple_obstruction():
    for h in (2,3,8):
        # For two levels a nonzero difference cannot vanish modulo p>h.
        for p in (11,13,17,19):
            for i in range(h+1):
                for j in range(h+1):
                    assert ((i-j)%p == 0) == (i==j)
    # On three levels the two-summand reverse argument can fail.
    assert (4+2-1-2)%3 == 0 and 4+2 != 1+2
    # Two weights at distance two in exponent cannot be treated as adjacent.
    assert (2**2-1)%3 == 0


def test_exact_dilations():
    # Two periodic components with overlapping periods, giving powers of two.
    # The rectangle relation survives every dilation, with equalities
    # switching between different matchings. Nonconstant integer slopes.
    def Z(i):
        return 2**(2*i + int(i%6==0 or i%10==1))
    signs = [(0,1),(6,-1),(10,-1),(16,1)]
    matches = set()
    for n in [1,3,5,7,9,13,15,19]:
        for i in range(64):
            w = [Z(i+n*j)//2**(2*n*j) for j,c in signs]
            assert sum(c*v for (_,c),v in zip(signs,w)) == 0
            matches.add((w[0]==w[1],w[0]==w[2]))
    assert (True,False) in matches and (False,True) in matches


def test_common_roots_and_pairing():
    # Compare Vandermonde tests with direct multisets at complex roots
    # represented by rational Gaussian pairs ±2^k and ±i 2^k.
    def mul(z,w):
        a,b=z
        c,d=w
        return a*c-b*d,a*d+b*c
    data = [(k, (2**k*x,2**k*y)) for k in range(3)
            for x,y in ((1,0),(-1,0),(0,1),(0,-1))]
    def profile(pair):
        z,w = (v for k,v in pair)
        ret = []
        for i in range(1,8):
            if i%2:
                ret.append(tuple(a+b for a,b in zip(z,w)))
            z,w=mul(z,pair[0][1]),mul(w,pair[1][1])
        return tuple(ret)
    seen = {}
    for p in combinations_with_replacement(data,2):
        seen.setdefault(profile(p),[]).append(p)
    for p in combinations(data,2):
        if p[0][0]!=p[1][0]:
            assert seen[profile(p)] == [p]
    assert max(map(len,seen.values())) > 1


def test_odd_windows():
    def decode(word):
        p,b = 1,0
        for i,digit in enumerate(word):
            if digit=='1':
                p,b=3*p,3*b+(1<<i)
        return -b*pow(p,-1,1<<len(word))%(1<<len(word))
    seeds = {2**k-1 for k in range(1,60)} | {8**k-5 for k in range(1,40)}
    seeds |= {decode('11101'*i+'1100'*j) for i in range(7)
              for j in range(7) if i+j}
    seeds |= {decode(''.join('11'+b for b in bits))
              for bits in product('01',repeat=7)}
    count = 0
    for x in seeds:
        z=[1]
        y=[x]
        for _ in range(24):
            w=3*y[-1]+1
            z.append(z[-1]*(w & -w))
            y.append(w//(w & -w))
        for i,j in combinations(range(10,25),2):
            mod=3**10
            code=sum(3**(t-1)*sum(z[k-t]*pow(z[k],-1,mod) for k in (i,j))
                     for t in range(1,11))
            assert (y[i]+y[j]-code)%mod==0
            count+=1
    assert count>15000


def test_peak_decomposition():
    for y in product((1,2,4,8),repeat=7):
        if any(y[j]>2*max(min(y[:j]),min(y[j+1:])) for j in range(1,6)):
            continue
        a=y.index(min(y))
        assert all(y[i]<=2*min(y[:i+1]) for i in range(a))
        assert all(y[i]<=2*min(y[i:]) for i in range(a,7))


def test_farey_exponent():
    # Independent of the convergent generator and log decomposition in M71.
    scale, terms = 1 << 4608, 1050
    def enclosure(d):
        lo = sum(2*scale//((2*i+1)*d**(2*i+1)) for i in range(terms))
        assert 3*scale < d**(2*terms+1)
        return lo, lo+terms+1
    a,b = enclosure(7)
    c,d = enclosure(5)
    lo,hi = Q(a+2*c,b+d),Q(b+2*d,a+c)
    l,u,h,v = 1,1,2,1
    for i in range(512,2048):
        while u+v < 2**(i+1):
            if (l+h)*lo.denominator < lo.numerator*(u+v):
                l,u=l+h,u+v
            else:
                assert (l+h)*hi.denominator > hi.numerator*(u+v)
                h,v=l+h,u+v
        assert h*u-l*v == 1
        gap = Q(h,v)-hi
        assert gap > 0 and (gap.numerator << (1+21*i//10)) > gap.denominator
    x,y=log2_bounds(3)
    assert 1-(2-y)*(x-1)/y < Q(85,100)
    assert (Q(11,6)-Q(21,10)*Q(85,100))*512>19
    assert 2**512>10**(12*12)
