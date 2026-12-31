"""M635-M638. Deterministic rational checks, no floating point arithmetic."""
from fractions import Fraction as F
from math import factorial, isqrt
from functools import cache

R = 10**18
S = 2**17


@cache
def natural(x):
    assert 1 <= x <= 2
    w = (x - 1) / (x + 1)
    s = 2 * sum((w**i / i for i in range(1, 55, 2)), F(0))
    assert 3 * w**55 < F(1, R)
    return F(int(R*s), R)


@cache
def lg(x):
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    assert abs(k) < 500
    return k + natural(x / F(2)**k) / natural(F(2))


def H(x):
    return -x * lg(x) - (1-x)*lg(1-x)


def Hp(x):
    return lg((1-x)/x)


def sqrt_up(x):
    return F(isqrt(int(x * R**2)) + 1, R)


def test_integral():
    assert (2**10 * 1225**13 * 1200**14 * 1176**14) % (58800**27) == 0
    for a in (1225,1200,1176):
        assert 58800 % a == 840**2 % a == 0
    for low, high in [(0,25),(25,49)]:
        x,y=F(low),F(high)
        for _ in range(40):
            v=(x+y)/2
            if 13/v+14/(v-25)+14/(v-49)+27/(1225-v)>0:
                x=v
            else:
                y=v
        p = y**13 * max(abs(x-25),abs(y-25))**14 * (49-x)**14 / (1225-y)**27
        assert p**100*2**10478 < 1
    v=F(2591,10000)
    x=1225*((1+v)/(1-v))**2
    assert (x-25)/70 < 64
    p=x**13*(x-25)**14*(x-49)**14/(x-1225)**27
    assert p**100 < 2**18118


def test_removal():
    N=27*S
    assert 94**2 < F(299,100)**2*1800
    assert N > 1800**2 and N < 2**22
    assert 12**6 < N and 89**10 < N**3 and 216**14 < N**5
    assert F('1.03')+F(2,12)+F(2,89)+F(44,216)<F('1.5')
    def floors(a,b):
        w=2/(a+b)
        for v in (26,14,27):
            k=int(v*w)
            assert k*b <= v <= (k+1)*a
        return int(26*w),int(14*w),int(27*w)

    gain=F(0)
    for i in range(1,12):
        l,h=F(27,2*i),min(F(14,i),F(26,2*i-1))
        assert floors(l,h) == (2*i-1,i,2*i-1)
        assert 1<l<h<=14
        if i>1:
            assert h<F(27,2*i-2)
        gain+=(h-l)-F('.94')*(sqrt_up(h/S)+sqrt_up(l/S))-F('0.00000002')*(h+l)-F(64,S)
    assert N < sum((F(16**j, factorial(j)) for j in range(40)), F(0))
    gain-=F('1.5')*sqrt_up(F(27,S))
    assert gain>F('1.271')
    upper=F(28*S+1,S)*(1+F('0.00000002'))+F('.94')*sqrt_up(F(28*S+1,S*S))
    assert 10+(upper-F('1.271'))/F('.693147') < F('48.60')
    cuts=sorted({F(k,i) for k in (26,14,27) for i in range(1,1001) if F(k,i)>=F(27,1000)})
    total=F(0)
    for l,h in zip(cuts,cuts[1:]):
        a,b,d=floors(l,h)
        if a%2 and a//2+b==d:
            total+=h-l
    assert total>F('1.525')
    assert 10+(28-F('1.525'))/F('.693147') < F('48.20')
    for c,mu in [(F('48.60'),F('5.091')),(F('48.20'),F('5.054324'))]:
        T=2**23
        low=(T+25)/(F('104.78')-c)
        assert low>S
        assert (low+2)*(F('181.18')+c)+14 < (mu-1)*T


def test_code():
    # Each lg (on a fixed input) differs from the true log2 by less than
    # 10^-16 since natural() has absolute error < 2/R. All comparisons
    # using logs below have slack exceeding 10^-10.
    alpha=lg(3)
    assert F('1.58496249')<alpha<F('1.58496251')
    c=2-alpha
    y=F('.34591')
    A,B=F('.29317'),F('.46594')
    d0=F('.00001')
    gam=H(F(1,4))-F(1,2)
    assert c<F('.416') and lg(3*(1-y))<F('.98')
    t=y/(2*(1-y))
    assert lg(t)>-2 and lg(3*(1-y))+y*lg(t)>0
    assert c+H(F('.1'))+F('.001')*alpha<F('.89')
    assert alpha*(1+y)<F('2.13323')
    assert 2*alpha-H(y)+(alpha-1)*y<F('2.44192')
    assert lg(9*((1-y)**2+F(3,2)*y**2))<F('2.451')
    assert F('.001')+(1-H(F(1,4)))*F('.163')<F('.033')
    assert F('.08645')+A*(F('.26')-F('.33376'))-B*F('.16')*y>F('.039')
    assert F('.08645')+A*(F('.34')-F('.33376'))+B*F('.001')<F('.089')
    assert (A**2+B**2*F('.16'))/(F('.039')*F('.961'))<F('3.3')
    assert F('7.2')*F('.837')*F('.213')*F('.787')>1
    assert (F('8.9')-F('.7')-F('7.2'))*(4-F('.7')-F('7.2')*F('.108')**2)>(F('7.2')*F('.108'))**2
    for q,r,uf,ug in [(F('.26'),F('.074'),F('.862'),F('1.471')),
                      (F('.33376'),F('.08645'),F('.90926'),F('1.48027'))]:
        d=2*r*(1-r)+d0
        z=(q-d/2)/(1-d)
        assert c+H(q)-H(r)<uf
        assert 2*c-q+2*H(q)+(gam-1)*d-(1-d)*H(z)<ug
        if q==F('.26'):
            for x in (F('.1'),F('.26')):
                assert (1-x)**2*(x-d/2)-2*x*x*(1-x-d/2)>0
        else:
            G=gam-1-lg(z*(1-z))/2
            V=[Hp(q)-A*Hp(r),alpha-B*Hp(r),-1+2*Hp(q)-Hp(z)+G*A*(2-4*r),alpha-1-Hp(y)+G*B*(2-4*r)]
            assert max(map(abs,V))<F('.0001')


def test_cycle():
    alpha=lg(3)
    for t,v,mu in [(F('3.15'),F('.65536'),F('5.091')),(F('3.166'),F('.66267'),F('5.054324'))]:
        assert lg(t)-1+F(1,10**9)+F(1,2**20)<v-F(2,10**6)
        N=12*10**6
        assert (2**23-21)>N*v
        assert (v-F(2,10**6)+F(1,2**100))/(1-F(1,2**20))<v
        for p in (F('.58496249'),F('.58496251')):
            assert (2*p-v)*N-2>6*10**6
            assert (v-p)*N+1<F('.16')*((2*p-v)*N-2)
            assert F('.416')*p+F('.564')*(v-p)<F('.29')
            for j,a,b in [(2,F('.90933'),F('2.13325')),(3,F('1.48032'),F('2.44195'))]:
                assert j*alpha/mu-a*(2*p-v)-b*(v-p)>F('.00009')


if __name__=='__main__':
    for f in (test_integral,test_removal,test_code,test_cycle):
        f()
        print(f.__name__,'OK')
