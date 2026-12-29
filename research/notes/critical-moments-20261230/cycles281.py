"""Exact finite inequalities for M298-M301. Python 3, no floating point."""
from math import gcd, prod
from fractions import Fraction as F

def lcm_bound():
    pos = (1,10,14,21,30)
    neg = (2,3,5,7,20,42,420)
    def weight(i):
        return sum(i//d for d in pos) - sum(i//d for d in neg)
    assert weight(420) == 0
    assert all(weight(i) >= (1 <= i <= 5) for i in range(420))
    # -sum a_d log_2(d)/d < 1.283
    val = F(prod(d**(420//d) for d in neg),prod(d**(420//d) for d in pos))
    assert val**1000 < 2**(1283*420)
    # log_2 n <= 17 at 100000, 1/ln(2) < 2
    assert 100000 < 2**17
    assert F(1283,1000)+F(12*19,100000) < F(1544,1000)*F(5,6)
    value = 1
    for n in range(1,100001):
        value *= n//gcd(value,n)
        assert 1000*value.bit_length() <= 1544*n

fac = [(1,1,27),(2,3,52),(3,4,4),(4,5,10),(8,9,43),(8,11,2)]
def integral_bounds():
    def derivative(x):
        return sum(h*a/(a*x-b) for a,b,h in fac)-69/x
    roots = sorted(F(b,a) for a,b,h in fac)
    assert roots[0]==1 and roots[-1]==F(3,2)
    g = F(1544,1000)*69 + F(519,10)
    for l,r in zip(roots,roots[1:]):
        for _ in range(24):
            x = (l+r)/2
            s = derivative(x)
            if s >= 0:
                l = x
            if s <= 0:
                r = x
        upper = prod(max(abs(a*l-b),abs(a*r-b))**h for a,b,h in fac)/l**69
        assert upper**g.denominator * 2**g.numerator < 1
    z = F(5,4)
    c = prod((a*z+b)**h for a,b,h in fac)/z**69
    clos = F(481)-F(1544,1000)*69
    assert c**clos.denominator < 2**clos.numerator
    assert (19**2/z)**125 * 2**193 < 2**1250
    assert 3**125 * 2**193 < 2**(3*125+62)
    for n in (1,2,3,4):
        for h in (0,1):
            e = 2*h if n%2 else 1
            assert 0 <= e-h <= 1 and (n+e)%2==1
            assert (-1)**(69*n+e-h) == (-1)**(1+h)
    def val(x, p):
        i = 0
        while x%p == 0:
            x //= p
            i += 1
        return i
    for u,res in [(F(1),(0,0)), (F(9,8),(0,0)), (F(3,2),(38,26))]:
        assert (8*u).denominator==1 and (9/u).denominator==1
        for p,want in zip((2,3),res):
            v = val(u.numerator,p)-val(u.denominator,p)
            assert sum(h*min(val(a,p)+v,val(b,p)) for a,b,h in fac)-69*v==want
    def diag(T):
        n = (T+F(9,2))/F(519,10)+1
        return F(1053,100)*T-(T+481*n+11)
    assert diag(2048)>0 and diag(2049)>diag(2048)

def packet():
    # The lower and upper endpoints cover theta in (0.415,0.41504).
    for t in (F(415,1000),F(41504,100000)):
        d = 6*t-2
        assert 0 < d-t < t < d < 1-t
        for y in (0,d-t):
            x = [(y+i*t)%1 for i in range(8)]
            assert x[0] < t <= x[1] <= d < x[2]
            assert y < x[3] < t and y < x[5] < t
            assert x[4] > d and x[6] >= d and x[7] > d
    assert [u for u in range(-8,9) if u and u%3==0]==[-6,-3,3,6]
    assert {v//3 for y in (1,2) for u in range(-8,9)
            if (v:=4*y+u)%9==0}=={0,3}
    assert {(8+u)//3 for u in range(-8,9) if (8+u)%9==0}=={0,3}
    assert {(8+u)//3 for u in range(-8,9) if (8+u)%27==0}=={0}

def entropy():
    assert F(2048,729) < 3
    assert 6*F(41504,100000)-2 == F(49024,100000)
    assert 3**100000 > 2**158496
    # H(Bin(4,1/2)) < 2.04
    assert 2**(4*16*25-51*16) < (4**8*6**6)**25
    Z = sum(F(4,5)**(i*i) for i in range(-4,5))
    assert (Z*F(5,4)**2)**20 < 2**51
    assert 2*24**2 < 2**12
    assert (12+16)*10000 < 2**24
    # q/(2m) + 3/m < r^(-1/64)/24
    assert 24*(2**13+3)*2**32 < 2**1024
    def gap(T):
        K = F(63,64)*T-3
        s = K-25
        n = (F(1053,100)*T+5)/F(158496,100000)+1
        cap = F(49024,100000)*n+6
        return 8*K+F(51,100)*s-12-F(T,1000)-F(255,100)*cap
    assert gap(2048)>0 and gap(2049)>gap(2048)
    return gap(2048)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    lcm_bound()
    integral_bounds()
    packet()
    print("M298-M301 finite checks passed. Entropy gap at 2048 exceeds",int(entropy()),"bits.")
