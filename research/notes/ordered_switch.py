"""Exact, sufficient (not optimal) ordered-switch bounds from the audit."""
from fractions import Fraction as F
from research.notes.general_repeat_audit import affine


def cycle(w):
    if not w or set(w)-set("01"):
        raise ValueError("expected nonempty parity word")
    p,b,k=affine(w)
    if p<=k:
        raise ValueError("nonexpanding")
    return F(p,k),F(b,p-k)


def eta(d):
    return F(1,(3*d)**d*4**(d*(64*(d+1)+55)))


def classify(w,v,z):
    c,alpha=cycle(w)
    e,beta=cycle(z)
    p,b,k=affine(v)
    return F(b-p*alpha,k)+beta


def index(z,v,gap):
    """First index certified by a rational polynomial bound on the product."""
    if gap<=0:
        raise ValueError("nonpositive gap")
    c,alpha=cycle(z)
    H,d=alpha.numerator,alpha.denominator
    q=z.count("1")
    bound=max(F(1),(F(1,d)+F(3**len(v)-2**len(v),2**len(v)))/gap)
    if d==1:
        p,scale,base,factor = 1,2*q,c**6,(H*bound)**6
    else:
        p,scale,base,factor = d,q,c,H*bound*(3*d)**d
    def ok(j):
        return (base**(j-1)>factor*(scale*j+1)**p
                and base*(scale*j+1)**p >= (scale*(j+1)+1)**p)
    hi=1
    while not ok(hi):
        hi*=2
    lo=0
    while hi-lo>1:
        mid=(lo+hi)//2
        if ok(mid):
            hi=mid
        else:
            lo=mid
    return hi


def incoming(w,v,z,m,B,R,D):
    if min(m,B)<0 or min(R,D)<1:
        raise ValueError("invalid domain")
    gap=classify(w,v,z)
    if gap<=0:
        return False
    c,alpha=cycle(w)
    d=alpha.denominator
    E=F(3**v.count("1"),2**len(v))*c**m*(R+alpha)
    return E>=F(3,2)**len(v)*D and (
        E>=gap*F(3,2)**B*D if d==1 else
        eta(d)*E>=3*d*gap*(1+d*F(3,2)**B*D))
