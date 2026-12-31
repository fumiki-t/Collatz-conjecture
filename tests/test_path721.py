"""Exact finite constructions in a preassigned physical band."""
from fractions import Fraction as F
from itertools import chain
from math import isqrt


def ceilings(n):
    integer = [(3**i).bit_length()-1 for i in range(n+1)]
    phases = [F(3**i, 2**a) for i,a in enumerate(integer)]
    cuts = sorted(phases+[F(2)])
    return integer,phases,cuts


def construct(U,n):
    integer,phases,cuts = ceilings(n)
    low,high = max(zip(cuts,cuts[1:]),key=lambda p:p[1]/p[0])
    b = [a+int(f>low) for a,f in zip(integer,phases)]
    # Strictly above the lower quartile in logarithmic coordinates.
    L, R = U**4*low**3*high, U**4*low*high**3
    begin = isqrt(isqrt(L.numerator//L.denominator))+1
    scale = 3**n
    assert (begin+2*scale-1)**4<R
    r = sum(3**(i-1)*pow(2,-b[i],scale) for i in range(1,n+1))%scale
    y = begin+(r-begin)%scale
    if y%2==0:
        y += scale
    assert L<y**4<R
    x = y
    for t in range(1,n+1):
        x,rem = divmod((x << (b[t]-b[t-1]))-1,3)
        assert rem==0 and x%2
    path = [x]
    for _ in range(n):
        z = 3*path[-1]+1
        path.append(z//(z&-z))
    assert path[-1]==y and len(set(path))==n+1
    assert all(U<v<2*U for v in path)
    return path


def test_prescribed_U():
    for n in chain(range(4,65),[81,100,128,192,256]):
        for a in (1500,1789,2400):
            U = a*(n+1)*3**n + n**3 + 1
            construct(U,n)


def test_expanded_parity_languages():
    for n in range(3,35):
        integer,phases,cuts = ceilings(n)
        words = []
        for left in cuts[:-1]:
            b = [a+int(f>left) for a,f in zip(integer,phases)]
            words.append(''.join('1'+'0'*(b[t]-b[t-1]-1) for t in range(n,0,-1)))
        for k in range(1,n+1):
            language = {s[i:i+k] for s in words for i in range(len(s)-k+1)}
            assert len(language)<=2*(k+1)


def test_greedy_coverage():
    # Exhaust all subsets of potential starts. Shared endpoints are allowed.
    for mask in range(2**11):
        starts = [i for i in range(11) if mask>>i&1]
        for length in range(1,13):
            chosen = []
            for i in starts:
                if not chosen or i>=chosen[-1]+length:
                    chosen.append(i)
            assert len(starts)<=len(chosen)*length
