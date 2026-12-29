"""Exact finite checks for M260--M261, including the finite sum used in the proof."""
from fractions import Fraction as F


def test_m260_convex_bound():
    endpoint = sum(3*F(1,4**i)/(F(1,2)+F(13,5*2**(i+1)))**2 for i in range(1,5))
    assert endpoint+F(4,4**4) < 1
    assert F(50,3) / (F(5,2)+F(5,2))**2 == F(2,3)


def _first_one(u):
    t, q = 0, 0
    while u != 1:
        assert t < 10000
        if u % 2:
            u = 3*u+1
            q += 1
        u //= 2
        t += 1
    return t, q


def _ceil(a,b):
    return (a+b-1)//b


_SCALE = 10**9


def _upper(q,r,z,j):
    # B(q/r, z, j) in units of 1/_SCALE. Only j==0 is rounded.
    if q < r:
        return _SCALE
    if j == 0:
        return min(_ceil(2*_SCALE,3),_ceil(200*_SCALE*r*r,3*(2*q+5*r)**2))
    if z % 3 == 0:
        return 0
    low = 1 if z % 3 == 2 else 2
    count = 0
    for e in range(low,12,2):
        entry, rem = divmod((z << e)-1, 3)
        assert rem == 0
        count += _upper((q << e)-r,3*r,entry,j-1)
    return min(_SCALE,count)


def test_m261_finite_sum_and_omitted_terms():
    total = 0
    small = []
    for u in range(3,4096,2):
        t, k = _first_one(u)
        z = (u+35*pow(2,t-2*k,81)) % 81
        term = _upper(99*u,100,z,4)
        if u < 15:
            small.append(term)
        total += term
    assert small == [84167239,106928248,3817062,576363,4669004,3332743]
    assert total == 667620678
    assert F(3,2)**3-1+F(3,2)**3/2**12 < F(12,5)
    assert 3*(F(99,100)-F(1,6)) >= F(12,5)
    cap = F(50,3)
    omitted = 81*cap*36/4**11
    large = 81*cap*F(100,99)**2/(2*4094)
    assert F(total,_SCALE)+omitted+large < F(848,1000)


def test_m261_phase_and_residue():
    # Check (7) directly by perturbing the root before reversing its actual path.
    for u in range(1,200,2):
        t,k = _first_one(u)
        for y in (1,2):
            n = k + 2
            length = t + 2*(n-k) - (y==2)
            x, bits = u, []
            for _ in range(length):
                bits.append(x%2)
                x = (3*x+1)//2 if x%2 else x//2
            assert x == y and sum(bits) == n
            center = 2*n - (y==2)
            for j in range(3):
                d = (35+81*j)*pow(2,-center,243) % 243
                root = y+3**n*d
                for b in reversed(bits):
                    if b:
                        root,r = divmod(2*root-1,3)
                        assert r == 0
                    else:
                        root *= 2
                assert root % 243 == (u+pow(2,t-2*k,243)*(35+81*j)) % 243
