"""Independent bracket for M556 using ordinary trajectories and reverse search.
No repository imports, binomial counts, modular inverses or affine constants.
"""
from fractions import Fraction as F


def data():
    rows=[]
    for x in range(1, 3*2**11):
        if not x%2 or not x%3:
            continue
        y=x; word=[]; alts=[]
        for j in range(1,12):
            word.append(y%2)
            y=(3*y+1)//2 if y%2 else y//2
            if not word[-1] or j<3:
                continue
            stack=[((2*y-1)//3,(1,),sum(word)-1)]
            while stack:
                b,v,missing=stack.pop()
                if missing == 0:
                    if len(v)>=2 and (b%2) and (b%3):
                        alts.append((j,v))
                    continue
                if len(v)+missing >= j:
                    continue
                stack.append((b*2,(0,)+v,missing))
                if b%3==2:
                    stack.append(((2*b-1)//3,(1,)+v,missing-1))
        rows.append((tuple(word),alts))
    assert len(rows)==2048
    return rows

def threshold(k,w,base):
    # Smallest effective length (>=base) for which all partial valuations pass.
    t=base
    lhs=10001*3*(k+1)
    rhs=10000*(3 << (base+2))
    for b in w:
        if b:
            lhs*=3
        rhs*=2
        while lhs*2**t < rhs:
            t+=1
    return t

def bounds(base):
    data0=data()
    lo=0; hi=0; unit=2**72
    for k in (4,5,6,7):
        groups=[]
        for w,alts in data0:
            start=threshold(k,w,base)
            end=min((threshold(k,v,base)+j-len(v) for j,v in alts),default=513)
            assert start<=base+11 and (end<=base+11 or end==513)
            if start<end:
                groups.append((sum(w),start,end))
        prev=None
        for a in range(base,513):
            if a<=base+11:
                hist=[0]*12
                for q,start,end in groups:
                    if start<=a<end:
                        hist[q]+=1
                for i in range(a-12):
                    hist=[x+y for x,y in zip([0]+hist,hist+[0])]
            else:
                hist=[x+y for x,y in zip([0]+prev,prev+[0])]
            prev=hist
            assert len(hist)==a
            for r,c in enumerate(hist):
                if not c:
                    continue
                for b in (0,1):
                    # build D directly from its two positive rational costs
                    den=10000*3**(r+b)
                    num=den-2599*2**a
                    if k<=5:
                        num-=2599*2**(a-1)*3**b
                    if num>0:
                        divisor=den*3*k*2**a
                        div,rem=divmod(unit*num*c,divisor)
                        lo+=div
                        hi+=div+bool(rem)
    if base == 22:
        assert 699*unit < lo*1000 < hi*1000 < 700*unit
    else:
        assert 105*unit < lo*1000 < hi*1000 < 106*unit
    fixed=sum(F(2*2**10+2,3*k*2**a)
              for k in range(4,8) for a in range(base,513))
    assert fixed < F(1,1000)


def test_separate_brackets():
    bounds(22)
    bounds(67)
    # Fails if we incorrectly pay the same maximal strip at every length.
    bad=sum(F(2*2**a,2048*3*k*2**a)+F(2,3*k*2**a)
            for k in range(4,8) for a in range(22,513))
    assert bad > F(1,10)
