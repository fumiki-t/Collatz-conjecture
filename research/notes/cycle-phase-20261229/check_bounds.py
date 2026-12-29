from fractions import Fraction as F
from math import gcd
def atanh(z,n=1500):
    a=sum(F(2,2*i+1)*z**(2*i+1) for i in range(n))
    return a,a+2*z**(2*n+1)/((2*n+1)*(1-z*z))
la,lb=atanh(F(1,3))
ma,mb=atanh(F(1,5))
lo,hi=1+ma/lb,1+mb/la
assert F(69,100)<la and F(158496,100000)<lo<hi<F(158497,100000)
def err(p,d):return max(abs(p-d*lo),abs(p-d*hi))
assert gcd(301994,190537)==1 and 2**17*err(301994,190537)<F(1,50)
assert F(49,50*190537)>F(2**17,3*2**35*la)
def cf(x):
    a,b,p,d=0,1,1,0
    while x:
        j=x.numerator//x.denominator
        a,b,p,d=p,d,j*p+a,j*d+b
        yield p,d
        if x==j:break
        x=1/(x-j)
C=1024
k=17
rat=cf((lo+hi)/2)
for p,d in rat:
    if d<=2**(k+1) or err(p,d)*2**(k+1)>=F(1,2):continue
    assert gcd(p,d)==1
    while k<2048 and d>2**(k+1) and err(p,d)*2**(k+1)<F(1,2):
        assert (2**k)**6 > C**6 * 2**(k+1)*d, (k,d)
        k+=1
    if k==2048:break
print('First untested binary order',k)
assert k==2048
