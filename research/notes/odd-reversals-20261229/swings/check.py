"""Exact finite checks. Run with python3 without -O. No external dependencies."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import prod

stats=Counter()
def path(x,n):
    y=[x]
    V=[0]
    for i in range(n):
        a=3*y[-1]+1
        v=(a&-a).bit_length()-1
        assert v>=1
        y.append(a>>v)
        V.append(V[-1]+v)
    return y,V

def n_for(Y):
    n=1
    while 3**n<2*Y+1:n+=1
    return n

def compare(P,t):
    P=sorted(P,key=lambda p:p[0][0])
    k=len(P)
    if any(max(y[i] for y,V in P)>=2*min(y[i] for y,V in P) for i in range(t+1)):
        return
    last=None
    for i in range(t+1):
        vals=[V[i]-P[0][1][i] for y,V in P]
        assert vals==sorted(vals) and set(vals)<={0,1}
        lifted=[y[i]<<v for (y,V),v in zip(P,vals)]
        lifted.append(2*P[0][0][i])
        gaps=[b-a for a,b in zip(lifted,lifted[1:])]
        assert min(gaps)>0
        marks=[b-a for a,b in zip(vals,vals[1:]+[1])]
        assert sum(marks)==1
        if last:
            e=P[0][1][i]-P[0][1][i-1]
            assert all(2**e*g==3*q+a for g,q,a in zip(gaps,*last))
        last=gaps,marks
        assert sum(gaps)==P[0][0][i]
        assert P[0][0][i]>=sum(3**min(i,j) for j in range(k))
        stats['gap_rows']+=1
    stats['chains']+=1
    stats['max_k']=max(k,stats['max_k'])
    if t>=k-1:stats['long_chains']+=1

for u in range(1,141,2):
    P=[path(x,6) for x in range(u,2*u,2)]
    for p,q in combinations(P,2):
        for t in (1,2,4):
            compare([p,q],t)
    for t in (1,2,3,5):
        L=[]
        for p in P:
            if all(max([p[0][i]]+[a[0][i] for a in L])<2*min([p[0][i]]+[a[0][i] for a in L]) for i in range(t+1)):
                L.append(p)
        compare(L,t)

def pack(y,up=False):
    a=0; k=0
    for j,x in enumerate(y):
        if j==a:mi=mx=x;continue
        if x>2*mi or (not up and mx>2*x):
            k+=1
            a=j+1
        else:mi=min(mi,x);mx=max(mx,x)
    return k

def packing_dp(y,up):
    f=[0]
    for j,x in enumerate(y):
        f.append(max([f[-1]]+[f[i]+1 for i in range(j) if x>2*y[i] or (not up and y[i]>2*x)]))
    return f[-1]

for u in range(3,8001,2):
    z,V=path(u,65)
    y=z[:z.index(1)+1] if 1 in z else z
    assert len(y)==len(set(y))
    Y=max(y); N=len(y); n=n_for(Y)
    A=pack(y); U=pack(y,True)
    assert Y<2*u*8**U and N<=(2*n+1)*(A+1)
    if u<1000:
        assert A==packing_dp(y,False) and U==packing_dp(y,True)
        stats['packing_dp_checks']+=2
    # Greedy disjoint endpoints with distinct lags
    used=set(); Fg=set()
    for j,x in enumerate(y):
        for i in range(j):
            if i in used or j-i in Fg: continue
            if max(y[i],x)>2*min(y[i],x):
                used.update((i,j)); Fg.add(j-i);break
    assert N<=n+(n+1)*len(used)+(2*len(Fg)+1)*n
    stats['integer_prefixes']+=1

def construct(n,R):
    # Below R use a margin and all choices in that margin.
    X=9*3**n
    b=[(3**i).bit_length()-1 for i in range(n+1)]
    bitpos=[i for i in range(1,n+1) if F(2*3**i,2**b[i])<=R-F(1,1000)]
    seen=set()
    for bits in product((0,1),repeat=len(bitpos)):
        V=b[:]
        for i,r in zip(bitpos,bits):V[i]-=r
        assert all(j>i for i,j in zip(V,V[1:]))
        C=0
        for e in V[:-1]:C=3*C+2**e
        m=2**(V[n]+1)
        x=((2**V[n]-C)*pow(3**n,-1,m))%m
        x+=((X//2+1-x+m-1)//m)*m
        assert X//2<x<=X and x%2 and x not in seen
        y,A=path(x,n)
        assert A==V and max(y)<R*min(y)
        seen.add(x)
    print('n, R, optional positions, distinct starts:',n,R,len(bitpos),len(seen))
for R in (F(9,4),F(8,3),F(3)):
    construct(24,R)
print(dict(stats))
# Real trajectories and the extraction step in 5.5.
def uphill(y,R,D):
    a=0; intervals=[]
    for j in range(1,len(y)):
        for i in range(max(a,j-D),j):
            if y[j]*R.denominator>R.numerator*y[i]:
                intervals.append((i,j));a=j+1
                break
    return intervals

tested=groups=found=0
for u in list(range(3,30000,2))+[2**i-1 for i in range(15,120)]:
    z,V=path(u,160)
    y=z[:z.index(1)+1] if 1 in z else z
    for R in (F(9,4),F(3),F(4)):
        up=uphill(y,R,12)
        if len(up)<2:continue
        tested+=1
        P=max(y[i] for i,j in up)
        # With a known minimum the ratio between extremal starts suffices.
        ratio=F(P,min(y[i] for i,j in up))
        H=2
        while (R/2)**(H-1)<=ratio:H+=1
        end=-1
        for b in range(0,len(up)-H+1,H):
            groups+=1
            for a in range(b,b+H-1):
                i,j=up[a];k=up[a+1][0]
                if 2*y[k]<=R*y[i]:
                    assert end<i<j<k and j-i<=12
                    assert y[j]>2*max(y[i],y[k])
                    assert max(y[i+1:k])>2*max(y[i],y[k])
                    end=k;found+=1;break
            else:raise AssertionError('missing reversal')
assert groups==found and found>0
print('reversal extraction, paths with R, groups, successes:',tested,groups,found)
