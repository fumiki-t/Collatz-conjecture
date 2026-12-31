"""Independent bracket for M594 using ordinary trajectories and reverse search.
No repository imports, binomial counts, modular inverses or affine constants.
"""
from fractions import Fraction as F

t = 14


def data():
    rows=[]
    for x in range(1, 3*2**t):
        if not x%2 or not x%3:
            continue
        y=x; word=[]; alts=[]
        for j in range(1,t+1):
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
    assert len(rows)==2**t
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
            assert start<=base+t and (end<=base+t or end==513)
            if start<end:
                groups.append((sum(w),start,end))
        prev=None
        for a in range(base,513):
            if a<=base+t:
                hist=[0]*(t+1)
                for q,start,end in groups:
                    if start<=a<end:
                        hist[q]+=1
                for i in range(a-1-t):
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
    assert F('0.66633065') < F(lo,unit) < F(hi,unit) < F('0.66633066')


def test_fourteen_step_reverse():
    bounds(22)
