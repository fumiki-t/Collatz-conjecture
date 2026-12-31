"""Finite checks for M737–M740. No asymptotic conclusion is tested here."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, prod


def reference(bits):
    u = sum(bits)
    den = 2**len(bits) - 3**u
    num = sum(a * 2**j * 3**sum(bits[j+1:]) for j, a in enumerate(bits))
    return F(num, den), abs(den)


def test_periodic_phase_and_length():
    for p in range(1, 8):
        for bits in product((0, 1), repeat=p):
            v, den = reference(bits)
            assert den % 2 == 1 and abs(den * v) <= 3**p
            assert (3**bits[0] * v + bits[0]) / 2 == reference(bits[1:] + bits[:1])[0]
            # The first p bits prescribe a single residue class.
            x = int(v * den) * pow(den, -1, 2**p) % 2**p or 2**p
            y = x
            for bit in bits:
                assert y % 2 == bit
                y = (3**bit * y + bit) // 2
            assert (x - v) * den % 2**p == 0
            assert (x - v) * den == 0 or 2**p <= (x+1)*3**p


def test_switch_signed_identity():
    signs = set()
    for bits in product((0, 1), repeat=8):
        n = len(bits)
        for lo, hi in [(0, 0), (1, 4), (4, 4), (5, 6), (7, 8)]:
            panels = (bits[:lo], bits[hi:])
            q = prod(reference(b)[1] for b in panels if b)
            v = [F(0)]*(n+1)
            for offset, panel in zip((0, hi), panels):
                for j in range(len(panel)):
                    v[offset+j] = reference(panel[j:]+panel[:j])[0]
            w, den = reference(bits)
            x = int(w*den) * pow(den, -1, 2**n) % 2**n or 2**n
            y, u = x, 0
            value = q*(x-v[0])
            for j, bit in enumerate(bits):
                assert bit == y % 2
                y = (3**bit*y+bit)//2
                u += bit
                delta = q*(3**bit*v[j]+bit-2*v[j+1])
                assert delta.denominator == 1
                if delta:
                    assert lo-1 <= j < hi or j == n-1
                    signs.add(delta > 0)
                value += delta*F(2**j, 3**u)
            assert value == F(q*y*2**n, 3**u) >= q*x
            assert value.numerator % 2**n == 0
    assert signs == {False, True}


def test_rational_grid():
    seen = set()
    for h, mu in product((F(17, 3), F(49, 11), F(27)), (F(1), F(7, 9), F(2, 3))):
        def weight(j):
            return F(2**floor(h*j), 3**floor(mu*h*j))
        for i, j in product(range(12), repeat=2):
            seen.add(2*weight(i)*weight(j)/weight(i+j))
            for k in range(5):
                assert (4*weight(i)*weight(j)*weight(k)/weight(i+j+k)).denominator == 1
        for i in range(100):
            j = round(i/h)
            for u in range(floor(mu*i), ceil(mu*i)+2):
                r = abs(i-floor(h*j))
                s = ceil(mu*r+3)
                coefficient = 2**r*3**s*F(2**i, 3**u)/weight(j)
                assert coefficient.denominator == 1
    assert seen == {1, 2, 3, 6}


def test_margins():
    assert 3**2966 < 2**4701 and F(4701, 2966) < F(1584963, 10**6)
    assert 30**827 < 2**4058 and 5193**951 < 2**2018*1193**951
    assert F(827*951, 2*4058*2018) > F(4802, 100000)
    for g in [F(54, 100), F(584963, 10**6)]:
        b = (1+g)/15
        assert (1-g-b)/(2*g+b) > (F(29825, 100000) if g == F(54, 100) else F(242, 1000))
        for ell in (F(242, 1000), F(29825, 100000)):
            t = 1+2*b/g-(3+3*b/g)*ell
            r = t+ell
            assert 0 < t < r < 1 and (1+g)*ell < g
            assert r*g+ell*(g+b) == (1-ell)*(g+2*b)
            assert 1+t-(1+g)*r-2*g*ell == 1-g-2*b-(1-3*b)*ell > 0
