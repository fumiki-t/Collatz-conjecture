from fractions import Fraction
from itertools import product


def canonical(r, parity=None):
    e=1
    if parity is None:
        while (1<<e)*r<=1: e+=1
    else:
        if e%2!=parity:e+=1
        while (1<<e)*r<=1:e+=2
    return e


def step(x,e):
    y,rem=divmod((1<<e)*x-1,3)
    assert rem==0 and y>0 and y%2==1 and y%3!=0
    assert (3*y+1)==(1<<e)*x
    return y


def prefix(es,terminal):
    # 3^n x_n=2^E x_0-B, independent affine accumulation
    E=0; B=0
    for j,e in enumerate(es):
        B=(B<<e)+3**j
        E+=e
    m=3**(len(es)+1)
    return (B+terminal*3**len(es))*pow(pow(2,E,m),-1,m)%m,m


def root(es,terminal):
    c,m=prefix(es,terminal)
    k=(c-35)*pow(128,-1,m)%m
    return 5+18*k,9*m


def check(z,es,final=True):
    v=step(z,3); assert v%3==1
    lam=Fraction(3*v,8); assert lam==z-Fraction(1,8)
    x=step(z,5); assert x==4*v+1
    x=step(x,1); assert x==(64*z-5)//9
    r=Fraction(1,3);L=6;i=2
    assert r==x-lam*2**L/3**i
    for e in es:
        assert 0<r<1 and 1<r*2**e<4
        x=step(x,e);r=(r*2**e-1)/3;L+=e;i+=1
        assert r==x-lam*2**L/3**i
    if final:
        assert 0<r<Fraction(1,2)
        y=step(x,1)
        assert y-lam*2**(L+1)/3**(i+1)<0
    return x,r


def known_convergent_root(z,m):
    # m is a power of 3; primitive root construction, search only for finite controls
    mod=3*m;target=(3*z+1)*pow(5,-1,mod)%mod
    val=1;e=0
    while val!=target:
        val=2*val%mod;e+=1
        assert e<2*m
    if e<3:e+=2*m
    zz=step(5,e)
    assert (zz-z)%m==0
    return zz


def main():
    cases=0; crossings=0; all_odd_depths=0; convergent=0
    # arbitrary binary canonical choices; terminal e=1 crossing where last choice is minimal
    for n in range(0,10):
        roots=set(); end_roots=set()
        for bits in product(range(2),repeat=n):
            r=Fraction(1,3);es=[]
            for bit in bits:
                e=canonical(r)+bit;es.append(e);r=(r*2**e-1)/3
                assert 0<r<1
            for terminal in (1,2):
                z,m=root(es,terminal)
                assert z%9==5 and z%2==1 and 0<z<2*m
                x,rr=check(z,es,False);assert x%3==terminal and rr==r
                assert z%m not in roots;roots.add(z%m);cases+=1
            if n==0 or bits[-1]==0:
                for terminal in (1,2):
                    # append crossing and require final unit of either type
                    z,m=root(es+[1],terminal)
                    check(z,es,True)
                    assert z%m not in end_roots;end_roots.add(z%m);crossings+=1
        assert len(roots)==2**(n+1)
        assert len(end_roots)==2**max(1,n)
    old=None
    r=Fraction(1,3);es=[]
    for n in range(1,41):
        e=canonical(r,1);es.append(e);r=(r*2**e-1)/3
        z,m=root(es,2)
        if old:assert z%old[1]==old[0]%old[1]
        old=z,m
        check(z,es,False)
        for j,e in enumerate(es):
            if e>=3:
                x,rj=check(z,es[:j],False)
                y=step(x,e-2)
                assert (rj*2**(e-2)-1)/3<0
                all_odd_depths+=1
        assert sum(e>=3 for e in es)>=(n+1)//2
        if n<=6:
            zz=known_convergent_root(z,m)
            check(zz,es,False)
            for j,e in enumerate(es):
                if e>=3:
                    x,rj=check(zz,es[:j],False)
                    step(x,e-2);assert (rj*2**(e-2)-1)/3<0
                    convergent+=1
    print(dict(canonical_root_classes=cases,terminal_crossing_classes=crossings,all_odd_sibling_checks=all_odd_depths,convergent_root_sibling_checks=convergent))

if __name__=='__main__': main()
