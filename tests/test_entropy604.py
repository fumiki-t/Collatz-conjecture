"""Finite checks for M604–M606. Run without -O. No third-party packages."""
from fractions import Fraction as F
from math import comb, lcm


def test_lcm():
    d = 1
    for i in range(1, 65536):
        d = lcm(d, i)
        if i >= 30000:
            assert d.bit_length()*10000 <= 14481*i
    log2lo = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(10))
    assert 1+F('0.94')/256 < F('1.4481')*log2lo


def test_integral_estimates():
    for l, r in [(F(0), F(25)), (F(25), F(49))]:
        for _ in range(24):
            t = (l+r)/2
            if 1/t + 1/(t-25) + 1/(t-49) + 2/(1225-t) > 0:
                l = t
            else:
                r = t
        hi = r*max(abs(l-25), abs(r-25))*(49-l)/(1225-r)**2
        assert hi**500 * 2**3987 < 1
    z = F(4, 15)
    t = (35*(1+z)/(1-z))**2
    hi = t*(t-49)*(t-25)/(t-1225)**2
    assert (1-z)**2 < 70**3*z
    assert hi**200 < 2**2597
    assert 2**5*3*35**3 < 2**23
    assert 23+F('1.4481') < 25
    assert 1+2*F('1.4481')-F('7.974') < F('-4.077')
    assert 1+2*F('1.4481')+F('12.985') < F('16.883')
    T = 65536
    assert 2*(T+40)/F('4.077') > 30000
    assert 1 + F('16.883')/F('4.077') < F('5.145')
    assert T+F('16.883')*((T+40)/F('4.077')+2)+26 < F('5.145')*T


def test_partial_fractions():
    def mul(p, q):
        s = [0]*(len(p)+len(q)-1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                s[i+j] += a*b
        return s

    for k in range(1, 16, 2):
        n = 2*k+1
        poly = [1]
        for c in (1176, 1200, 1225):
            for _ in range(k):
                poly = mul(poly, [c, -70, 1])
        principal = mul(poly, [F(comb(n+i, i), 70**(n+i+1)) for i in range(n+1)])
        e = 2**(k+5)*3*35**3
        for j in range(n+1):
            for x in (28, 30, 35, 40, 42):
                assert (e * principal[n-j] / x**j).denominator == 1
        assert principal[n] < 0
        # Coefficient after the Mobius substitution, computed independently.
        transformed = [1]
        for x in (28, 30, 35):
            for _ in range(k):
                transformed = mul(transformed, [x*(70-x), -x*x-(70-x)**2, x*(70-x)])
        series = [(-1)**i*comb(2*k-3+i, i) if k>1 else int(i==0) for i in range(n+1)]
        assert F(mul(transformed, series)[n], 70**(2*n+1)) == principal[n]


def test_width():
    T = 65536
    assert F('3.0408')**50000 < 2**80223
    assert F('.60446') + F(1, 2**16)+F(1, 10**6) < F('.6045')
    assert F('.6045') < 6 - 13*F('.41503751')
    assert 6 - 13*F('.41503748') < F('.60452')
    g, h = F('1.41504'), F('1.81128')
    assert g*F('1.413') < 2
    assert 4*6*F(1,2**28) < F('.00001')
    # Absorb all logarithmic and constant overhead in 0.001 T.
    assert 2*(16+1)+4 < F('.00099')*T
    assert F('.001')*T < T-16
    A = 3+(h-g)*F('1.413')
    slope = A - h*F('.60452')*F('5.145')/F('1.58496') - F('.001')
    assert slope > 0
    amax = F('.60452')*((F('5.145')*T+5)/F('1.58496')+1)+13
    assert A*(T-16) - (h-g)*41 - h*amax - F('.001')*T > 180


if __name__ == '__main__':
    assert __debug__
    test_lcm()
    test_integral_estimates()
    test_partial_fractions()
    test_width()
    print('M604-M606 finite checks passed')
