"""Rational endpoint checks for M663–671. No numerical quadrature for the theorem."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def log_bounds(x):
    x = F(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    x /= F(2)**k
    assert 1 <= x < 2

    def natural(y):
        z = (y-1)/(y+1)
        assert 0 <= z <= F(1, 3)
        p = 2*sum(z**j/j for j in range(1, 28, 2))
        return p, p + 3*z**29/29

    lo, hi = natural(x)
    a, b = natural(F(2))
    den = 10**13
    return k+F(int(lo/b*den), den), k+F(int(hi/a*den)+1, den)


def test_large_values_cutoffs():
    # A_i difference at scale d is a constant times d/q^i.
    radius, lam, v = F(18, 5), F(7, 25), F(1, 10)
    assert radius-5 == -5*lam
    assert -3*lam < radius-4 < 0 and lam-1 < -v
    assert 4-4*lam < 3
    assert log_bounds(2)[0] == 1 and (F(7,10))**2 < F(1,2)
    assert 2-2*lam == F(36,25) < F(3,2)
    assert 3-3*lam == F(54,25)
    # Normalized number of n' after dividing by q.
    mid = max(-lam, 2-2*lam-2)
    far = max(-2*lam, 3-3*lam-3)
    for v0 in (F(0), v):
        assert mid+4*v0 <= 2*v0
        assert far+(3-3*lam-2)+6*v0 <= 2*v0
        assert radius-4+22*v0 <= 18*v0
    assert radius-3 == 6*v
    for p in (16, F(17), 18):
        beta = F(p+18, 10)
        assert -3*lam < beta-4 < 0 and beta-5 <= -5*lam
        assert beta-4+(22-p)*v == beta-3-(p-12)*v == 0


H = {6: (F('2.148251'), F('4.257384')),
     9: (F('2.430738'), F('4.73475')),
     10: (F('2.504739'), F('4.850889'))}


def test_ninefold_alphabets():
    h = 9
    d, ell = H[h]
    assert log_bounds(F(4**h, comb(2*h,h)))[1] < d
    v = F('0.306971897951')
    law = {0:v, 3:F(1,2)-v, 4:F(1,2)-v, 7:v}
    a = {0: F(1)}
    for _ in range(2*h-1):
        b = Counter()
        for i, x in a.items():
            for j, y in law.items():
                b[i+j] += x*y
        a = b
    g = min(a[7*h-i] for i in law)
    mean = sum(y*a[7*h-i] for i, y in law.items())
    assert log_bounds(mean**(2*h-1)/g**(2*h))[1] < ell
    v3 = sum((comb(h,i)*comb(h-i,j))**2
             for i in range(h+1) for j in range(h+1-i))
    t, u = F('4.49'), F('4.3')
    assert log_bounds(F(9**h, v3))[1] < t
    assert log_bounds((1+F(160,15))/(1-F(9*h,400))**2)[1] < u
    assert log_bounds(1+7*h)[1] < 3*u/2
    for alpha in log_bounds(3):
        c = 2-alpha
        K = lambda x: d*x-(2*d-ell)*(x-c)
        assert ell-d > u/2 and 2*d > ell
        for x in (2*c, F(1)):
            assert d*x-(x-alpha+1)*(2*d-t) < K(x)
        for x in (F(1), F('1.2')):
            assert d+(x-1)*(u-d)-(c-x+1)*(2*d-t) < K(x)
        assert d+F(1,5)*(u-d) < K(F('1.2'))


def costs(D, tau):
    a = log_bounds(3)[0]
    d, eta = F('1.00001'), F('0.000001')
    def E(x):
        return x*(log_bounds((1+x)/x)[1]+F('5.45')) if x else 0
    out = [d*(D+E(tau))/a+2*eta]
    for h, (e,l) in H.items():
        assert l > e and 2*e > l
        k = min(e*D, (l-e)*D+(2*e-l)*(2-a))
        out.append(d*(k+E(h*tau))/a+4*h*eta)
    return out


def check_chain(bounds):
    a,b,c,d = bounds
    assert min(1-a-b, 1-b/3-c, 1-5*c/18-d, 1/F('5.054324')-d/4) > F(1,10**5)


def test_half_bit_and_variable_bands():
    check_chain(costs(F('0.5037'),0))
    caps = list(map(F, ['0.31781','0.68056','0.76545','0.78719']))
    check_chain(caps)
    assert all(x<y for x,y in zip(costs(F('0.5037'),0),caps))
    assert log_bounds('2.83568')[1] < F('1.5037')
    assert F('4.2535') < F('2.83568')*3/2
    assert F('0.22')*18/5 > caps[2] and 1-F('0.22') > caps[2]
    # At D = 0.5 even the loss-free 12th and 20th tests allow 0.22.
    a = log_bounds(3)[1]
    for h, t in [(6,3),(10,4)]:
        e,l = H[h]
        assert ((l-e)/2+(2*e-l)*(2-a))/a > min(t*F('.22'),F('.78'))


def test_sixteen_tail_claims():
    rows = [('2.8356',1),('2.835',5),('2.834',12),('2.83',40),
            (None,50),('2.821',110),('2.8',310),('2.78',500),
            ('2.76',700),('2.72',1150),('2.68',1650),('2.5',4300),
            ('2.466',4800),('2.4',6000),('2.2',9900),('2',14000)]
    assert 1/F('1.45') < F(2,3)+F(2,81)  # lower bound for ln 2
    for R,w in rows:
        D = log_bounds(R)[1]-1 if R else F(1,2)
        a = log_bounds(3)[1]
        assert D <= F('0.5037') < 2*(2-a)
        assert 2*a+1+D < 5
        omega = F(w,10**6)
        tau = F('1.005')*omega/(1-2*omega)
        assert 1-2*omega-omega/tau > 0
        check_chain(costs(D,tau))


def test_sorting_and_reconstruction():
    # Synthetic rows in increasing order. Re-sort at every time independently.
    intervals = [(0,0),(1,2),(3,4),(4,5),(6,7),(8,8)]
    rows = [(0,)+a+(8,) for a in product(range(1,8), repeat=4)
            if 0<a[0]<a[1]<a[2]<a[3]<8]
    corrections = {}
    crossed = 0
    for group in product(rows,repeat=3):
        columns = list(zip(*group))
        ranked = [sorted(col) for col in columns]
        assert all(all(a < b for a,b in zip(s,t)) for s,t in zip(ranked,ranked[1:]))
        if list(zip(*ranked)) != sorted(group):
            crossed += 1
        code, values = [], []
        for col, ranks, (lo,hi) in zip(columns,ranked,intervals):
            code.append(tuple(x for x in ranks if x<lo or x>hi))
            # Common scale 2^8. Outliers replaced by the lower endpoint.
            values.append(sum((1<<(8-x))-(1<<(8-lo)) for x in col if x<lo or x>hi))
        assert corrections.setdefault(tuple(code),values) == values
    assert crossed > 0
    for b in range(1,50):
        assert comb(2*b+1,b) <= 4**b


def test_actual_dyadic_residues():
    def parity_seed(w):
        r = 0
        for i,e in enumerate(w):
            y = r
            for _ in range(i):
                y = (3*y+1)//2 if y%2 else y//2
            if y%2 != int(e):
                r += 2**i
        return r+2**len(w)

    starts = [2**m-1 for m in range(1,50)]+[8**m-5 for m in range(1,35)]
    starts += [parity_seed('11101'*r+'1100'*s) for r,s in product(range(7),repeat=2)]
    starts += [parity_seed(''.join(w)) for k in range(1,7)
               for w in product(('110','111'),repeat=k)]
    for x in starts:
        while x%2 == 0:
            x //= 2
        y, v = [x], []
        for _ in range(12):
            u = 3*y[-1]+1
            v.append((u&-u).bit_length()-1)
            y.append(u>>v[-1])
        for n in range(1,len(y)):
            mod = 3**n
            assert y[n]%mod == sum(3**(i-1)*pow(2,-sum(v[n-i:n]),mod)
                                    for i in range(1,n+1))%mod
