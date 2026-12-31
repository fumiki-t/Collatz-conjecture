"""Finite checks for moving bands and actual positive-integer realizations."""
from fractions import Fraction as F
from itertools import combinations, product


def bounds(x):
    """Enclose log base 2 by rational intervals using the series at (x-1)/(x+1)."""
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    x /= F(2)**k

    def natural(a):
        z = (a-1)/(a+1)
        assert 0 <= z <= F(1,3)
        value = 2*sum(z**t/t for t in range(1,40,2))
        return value, value+3*z**41/41
    u, v = natural(x)
    l, r = natural(F(2))
    return k+u/r,k+v/l


def test_exponents():
    al, ah = bounds(3)
    for word, w, ceiling in [('3.8',650,499964),('3.83',90,499982),('3.836',3,499996)]:
        d = bounds(F(word)/2)[1]
        p, w = ah-1, F(w,10**6)
        assert p < d < 1
        x = w/(w+2*F('0.584962501'))
        assert 0 < x < F(1,3)
        cost = d-(2-ah)*(d-p)-2*p*bounds(1-x)[0]-w*bounds(x)[0]
        assert cost*10**6 < ceiling*al


def test_project_and_jump():
    # Arbitrary boundaries, including large positive and negative jumps.
    for l, r, a, b in product(range(-2,4),repeat=4):
        if a >= b:
            continue
        for h, s in product((0,1),repeat=2):
            left, right = min(l+h,max(l,a)), min(r+s,max(r,b))
            assert max(0,r-b) <= max(0,l-a)+max(0,r-l-1)
            assert max(0,a-l-h) <= max(0,b-r-s)+max(0,r+s-l-h-1)
            assert left+max(0,a-l-h)-max(0,l-a) == a
            if r==l+1 and h==s==1:
                assert right > left


def test_realized_octave_endpoints():
    # Work with 2^z itself. The interval lies strictly in (2^(1/4),2^(1/3)).
    n = 96
    scale = 3**n
    low, high = F(119,100), F(5,4)
    assert low**4>2 and high**3<2
    integral = [(3**t).bit_length()-1 for t in range(n+1)]
    phase = [F(3**t,2**integral[t]) for t in range(n+1)]
    cuts = sorted([low, high]+[p for p in phase if low < p < high])
    positions = [t for t in range(1,n)
                 if phase[t]**5 > 16 and phase[t]**10 < 512]
    assert len(positions)==9 and len(cuts)==8
    # Use one common translated interval; all numbers are exact.
    start = 2*scale*(1<<400)
    for d in range(4):
        endpoints = set()
        checked = 0
        for a,b in zip(cuts,cuts[1:]):
            z = (a+b)/2
            for chosen in combinations(positions,d):
                V = [k+int(u>z)+int(t in chosen)
                     for t,(k,u) in enumerate(zip(integral,phase))]
                assert V[0]==0 and all(i<j for i,j in zip(V,V[1:]))
                r = sum(3**(t-1)*pow(2,-V[t],scale) for t in range(1,n+1))%scale
                y = start+r+(scale if r%2==0 else 0)
                assert start<=y<start+2*scale and y not in endpoints
                endpoints.add(y)
                v = y
                for t in range(1,n+1):
                    v, rem = divmod(v<<(V[t]-V[t-1]),3)
                    assert rem==1 and v%2==1
                # Independent forward iteration without using the input exponents.
                actual, outliers = [v], []
                for i in range(n):
                    w = 3*actual[-1]+1
                    actual.append(w//(w&-w))
                assert len(set(actual))==n+1 and actual[-1]==y
                for t,value in enumerate(reversed(actual)):
                    assert value*z>y
                    if value*z>2*y:
                        outliers.append(t)
                assert tuple(outliers)==chosen
                checked += 1
        assert len(endpoints)==checked
