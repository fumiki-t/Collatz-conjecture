"""Exact finite checks only. Does not import a proof generator."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict


def edges(x, max_e):
    for e in range(1, max_e+1):
        a=(1<<e)*x
        if a%9 in (4,7):
            yield e,(a-1)//3


def base(x,r):
    if r>=1:
        return 2
    e=2 if x%3==1 else 1
    while (1<<e)*r<1:
        e+=2
    assert 1<=(1<<e)*r<4
    return e


def pot(r):
    return max(F(1),(r+1)/2)


def forward(x):
    n=3*x+1
    e=(n&-n).bit_length()-1
    return n>>e,e


def ref_paths(z, depth=3, max_e=8):
    stack=[(z,0,())]
    while stack:
        x,L,w=stack.pop()
        if w:
            yield F(3**len(w)*x,1<<L),(x,len(w),L)
        if len(w)<depth:
            for e,y in edges(x,max_e):
                stack.append((y,L+e,w+(e,)))


def reconstruct(z,lam,q,code):
    x,r=z,F(z)-lam
    events={a:(kind,t) for a,kind,t in code}
    word=[]
    for i in range(q-1):
        b=base(x,r)
        kind,t=events.get(i,('default',0))
        if kind=='default': e=b
        elif kind=='entry':
            assert r<1
            e=b+2*t
        elif kind=='recover':
            assert r>=1 and t==0
            e=1
        else:
            assert kind=='high' and r>=1
            e=2+t
        a=(1<<e)*x
        assert a%9 in (4,7)
        x=(a-1)//3
        r=((1<<e)*r-1)/3
        assert r>0
        word.append(e)
    return tuple(word)


def run():
    checks=defaultdict(int)
    witnessed_two=False
    for z in (1,5,7,11,13):
        refs=dict(ref_paths(z))
        thresholds=dict(refs)
        for h in (F(1,3),F(1,7),F(1,16),F(3,5),F(7,8),F(z,2)):
            if 0<h<z:
                thresholds.setdefault(z-h,None)
        for lam,ref in thresholds.items():
            if not 0<lam<z: continue
            h=F(z)-lam
            assert h>0
            seen_codes={}
            counts=defaultdict(set)
            totals=defaultdict(set)
            # node x,r,L,path,recovery,entries,high-excess,sum-extra-entry,
            # product of lower factors, exact cumulative positive ratios, code
            stack=[(z,h,0,(),0,0,0,0,F(1),F(1),())]
            while stack:
                x,r,L,w,R,J,H,S,prod,up,code=stack.pop()
                j=len(w)
                assert r==x-lam*F(1<<L,3**j)>0
                checks['prefixes']+=1
                if ref is not None:
                    v,p,P=ref
                    if j>p and L>=P and r<1:
                        d=3**(j-p); U=v*(1<<(L-P)); c=d*x-U
                        assert x==(U+d-1)//d and 1<=c<d and c%3 and r==F(c,d)
                        b=base(x,r)
                        assert d<(1<<b)*c<4*d
                        cp=(1<<b)*c-d
                        assert 1<=cp<3*d and cp%3
                        if ((1<<b)*x)%9 in (4,7):
                            y=((1<<b)*x-1)//3
                            assert y==((U<<b)+3*d-1)//(3*d)
                        checks['source_carries']+=1
                if j>=7: continue
                b=base(x,r)
                for e,y in edges(x,10):
                    s=((1<<e)*r-1)/3
                    R1=R+int(r>=1 and e==1)
                    J1,H1,S1,prod1,up1,code1=J,H,S,prod,up,code
                    ratio=pot(s)/pot(r)
                    if e==1:
                        assert ratio==max(F(1),pot(r)*F(2,3))/pot(r)
                        if r>=1:code1=code+((j,'recover',0),)
                    else:
                        assert ratio>=1
                        up1*=ratio
                        if r>=1:
                            g=F((1<<e)+2,6)
                            assert ratio>=g>=F(5,3)**(e-2)
                            prod1*=g; H1+=e-2
                            if e>2:code1=code+((j,'high',e-2),)
                    if r<1 and s>0:
                        assert e>=b and (e-b)%2==0
                        if e==b:
                            assert s<1
                        else:
                            t=(e-b)//2
                            assert s>=1 and t>=1
                            g=F((1<<(2*t))+2,6)
                            assert ratio>=g>=F(5,3)**(2*(t-1))
                            prod1*=g; J1+=1; S1+=t-1
                            code1=code+((j,'entry',t),)
                    w1=w+(e,); L1=L+e
                    checks['edges']+=1
                    if s>0:
                        stack.append((y,s,L1,w1,R1,J1,H1,S1,prod1,up1,code1))
                        continue
                    # Literal forward replay independent of inverse enumeration.
                    n=y; fw=[]
                    for _ in w1:
                        n,ee=forward(n); fw.append(ee)
                    assert n==z and tuple(reversed(fw))==w1
                    assert F(3**len(w1)*y,1<<L1)<=lam<F(3**j*x,1<<L)
                    assert pot(h)*prod1<=pot(h)*up1<=F(3,2)**R1
                    assert F(5,3)**(H1+2*S1)<=F(3,2)**R1
                    assert J1<=R1 and H1+2*S1<=R1
                    assert H1+2*(J1+S1)<=3*R1
                    assert len(code1)<=3*R1
                    assert sum(t for _,_,t in code1)<=2*R1
                    assert reconstruct(z,lam,len(w1),code1)==w1[:-1]
                    key=(len(w1),code1)
                    if key in seen_codes: assert seen_codes[key]==w1[:-1]
                    seen_codes[key]=w1[:-1]
                    counts[len(w1),R1].add(w1[:-1]); totals[len(w1),R1].add(w1)
                    if J1>=2:witnessed_two=True
                    checks['crossings']+=1
            for q in range(1,8):
                for cap in range(0,q+1):
                    ps=set().union(*(counts[q,r] for r in range(cap+1)))
                    ws=set().union(*(totals[q,r] for r in range(cap+1)))
                    A=2**(10*cap)*sum(comb(q-1,k) for k in range(min(3*cap,q-1)+1))
                    assert len(ps)<=A
                    # 1+floor(log2(K*3^(q-1))) is a slightly stronger integer bound.
                    bound=(h.denominator*3**(q-1)).bit_length()
                    assert len(ws)<=bound*A
                    checks['count_cells']+=1
    assert witnessed_two
    print(dict(checks))
    print('multi-excursion witness verified in finite corpus; all checks passed')

if __name__=='__main__':run()
