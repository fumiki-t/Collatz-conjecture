"""M623–634, exact checks of the alphabet and the two numerical thresholds."""
from fractions import Fraction as Q
from itertools import product
from math import comb

H = [(6, '2.148251', '4.257384', '3.918', '4', '0.273878913122'),
     (10, '2.504739', '4.850889', '4.632', '4.3', '0.316544728232')]


def log2_bounds(x):
    x = Q(x)
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2)**e:
        e -= 1
    x /= Q(2)**e
    assert 1 <= x <= 2

    def ln(y):
        # Outward rounding before powering controls denominators.
        a = (y-1)/(y+1)
        v = int((10**18)*a)
        lo, hi = Q(v,10**18), Q(v+1,10**18)
        assert lo <= a <= hi < Q(34,100)
        series = lambda z: sum(2*z**j/j for j in range(1,41,2))
        return series(lo), series(hi)+2*hi**41/(41*(1-hi**2))

    l, r = ln(x)
    a, b = ln(Q(2))
    return e+l/b, e+r/a


def test_local_collision_bounds():
    for h, *params in H:
        d, ell, t, u, v = map(Q,params)
        assert log2_bounds(Q(4**h,comb(2*h,h)))[1] < d
        e3 = sum((comb(h,i)*comb(h-i,j))**2
                 for i in range(h+1) for j in range(h-i+1))
        assert log2_bounds(Q(9**h,e3))[1] < t
        weights = {0:v, 3:Q(1,2)-v,4:Q(1,2)-v,7:v}
        p = [Q(1)]
        for _ in range(2*h-1):
            a = [Q(0)]*(len(p)+7)
            for j, x in enumerate(p):
                for i, w in weights.items():
                    a[i+j] += x*w
            p = a
        g = min(p[7*h-i] for i in weights)
        c = sum(w*p[7*h-i] for i,w in weights.items())
        assert log2_bounds(c**(2*h-1)/g**(2*h))[1] < ell
        T = Q(33,4) if h==6 else Q(21,2)
        bound = (1-Q(9*h,4)/T**2)**2 / (1+16*T/15)
        assert log2_bounds(1/bound)[1] < u
        assert log2_bounds(1+7*h)[1] < 3*u/2
        assert 3 < 2**2 and u >= 4


def test_piecewise_linear_upper_envelope():
    # Alpha verified independently. All comparisons below have strict slack
    # except the algebraic identity on the first pair interval.
    lo, hi = log2_bounds(3)
    assert Q('1.58496249') < lo <= hi < Q('1.58496251')
    for a in (Q('1.58496249'),Q('1.58496251')):
        b,c = a-1,2-a
        for h, *params in H:
            d,ell,t,u,_ = map(Q,params)
            slope = ell-d
            K = lambda x: slope*x + c*(2*d-ell)
            assert slope > u/2 and 2*d > ell
            assert c*d == K(c)
            for x in (2*c,1):
                assert d*x-(x-b)*(2*d-t) < K(x)
            for x in (1,Q('1.2')):
                assert d+(x-1)*(u-d)-(c-x+1)*(2*d-t) < K(x)
            for x in (Q('1.2'),2):
                assert d+(x-1)*(u-d) < K(x)


def test_moment_cutoffs_and_bottleneck():
    for D, limits in [
            ('0.49636', ('0.31318','0.67078','0.77630')),
            ('0.5', ('0.31548','0.67563','0.78169'))]:
        x = Q(D)
        s, y, z = map(Q,limits)
        eps = Q(1,10**6)
        a = Q('1.58496249')
        bds = []
        assert x*Q('1.00001')/a+2*eps < s
        for h, *params in H:
            d,ell,*_ = map(Q,params)
            bds.append(Q('1.00001')*((ell-d)*x+(2*d-ell)*(2-a))/a+2*h*eps)
        assert bds[0] < y < 1-s and bds[1] < z
        if x < Q(1,2):
            assert y/3 + z < 1 and z/4 < 1/Q('5.145')
            assert log2_bounds('2.82129')[1] < 1+x
            assert Q('4.2319') < Q('2.82129')*3/2
            assert Q('2.82126') < Q('4.2319')*2/3
        else:
            assert z/4 < 1/Q('5.11625')
            assert y/3 < Q('0.226') and 1-z > Q('0.218')
            # s=.22 survives both tests, with alpha rounded in the other direction.
            aa = Q('1.58496251')
            assert x/aa > Q('.22')
            for h,*params in H:
                d,ell,*_ = map(Q,params)
                assert ((ell-d)*x+(2*d-ell)*(2-aa))/aa > Q('.66' if h==6 else '.78')


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def seeds():
    yield from range(1,2048,2)
    for m in range(1,41):
        yield 2**m-1
        yield 8**m-5
    words = ['11101'*i+'1100'*j for i in range(7) for j in range(7)]
    words += [''.join(p) for k in range(1,8) for p in product(('110','111'),repeat=k)]
    for w in words:
        x = 1 << len(w)
        y = x
        for i, bit in enumerate(w):
            if y%2 != int(bit):
                x += 1 << i
                y = x
                for _ in range(i):
                    y = step(y)
            assert y%2 == int(bit)
            y = step(y)
        yield x if x%2 else step(x)


def test_normalization_and_reverse_residues():
    for z in seeds():
        while z%2==0:
            z //= 2
        odd = [z]
        v = []
        for _ in range(14):
            k = 3*odd[-1]+1
            r = (k & -k).bit_length()-1
            v.append(r)
            odd.append(k>>r)
        H0 = odd[-1].bit_length()-1
        a = [Q(2)**(H0+1-y.bit_length()) for y in odd]
        labels = [u*y for u,y in zip(a,odd)]
        assert labels[-1].denominator == 1
        total, power = Q(0), 1
        for i,r in enumerate(v):
            g = r+odd[i+1].bit_length()-odd[i].bit_length()
            assert g in (1,2)
            assert 2**g * labels[i+1] == 3*labels[i]+a[i]
            total = 3*total+power*a[i]
            power *= 2**g
        assert power*labels[-1]-total == 3**len(v)*labels[0]
        assert (power*labels[-1]-total).numerator % 3**len(v)==0


def test_two_possible_pair_alphabets():
    for g, expected in [(1,{5,7,10}),(2,{7,10,11,14})]:
        vals = set()
        for i,j in product(range(2),repeat=2):
            if g+i-j >= 1:
                vals.add(3*2**(1-i)+2**g*2**(1-j))
        assert vals == expected


def test_many_short_falls_can_share_one_odd_edge():
    for a in range(2,80):
        z = (2**(2*a)-1)//3
        assert z%2 and step(z)==2**(2*a-1)
        assert (3*z+1) >> (2*a) == 1
