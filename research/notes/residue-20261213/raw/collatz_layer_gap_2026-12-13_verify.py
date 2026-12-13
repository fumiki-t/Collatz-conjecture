from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def v(n,p):
    assert n>0
    k=0
    while n%p==0:
        n//=p;k+=1
    return k

def oddstep(x):
    y=3*x+1;e=v(y,2)
    return y>>e,e

def layer(x,m):
    a=0
    while x>=2*m:m*=2;a+=1
    return a

counts=defaultdict(int)
# Collect actual odd orbit windows with the same full absolute layer profile.
groups=defaultdict(set)
for x in range(1,8192,2):
    y=x; a=[y.bit_length()-1]; es=[]
    for j in range(16):
        y,e=oddstep(y);es.append(e);a.append(y.bit_length()-1)
        groups[tuple(a)].add((x,tuple(es),y))
        counts['actual_windows']+=1
for a,rows in groups.items():
    n=len(a)-1
    words={e for x,e,y in rows}
    assert len(words)<=n+1
    assert len(rows)<=n+1+(1<<a[-1])//3**n
    ordered=sorted(rows)
    # Cumulative normalizing exponent sums are monotone in source x.
    for (_,es,_),(_,fs,_) in zip(ordered,ordered[1:]):
        D=0
        for e,f in zip(es,fs):
            D+=f-e
            assert D in (0,1)
            counts['cumulative_order']+=1
    counts['profile_capacity']+=1

# Exhaustively generate rational cycles for e in {1,2,3,4}, q<=7.
# These are algebraic controls, not hypothetical positive INTEGER cycles.
seen=set()
for q in range(1,8):
    for e in product(range(1,5),repeat=q):
        if sum(e)==0 or (1<<sum(e))<=3**q:continue
        if any(q%d==0 and e==e[:d]*(q//d) for d in range(1,q)):continue
        if e!=min(e[j:]+e[:j] for j in range(q)):continue
        D=(1<<sum(e))-3**q
        B=0;E=0
        for k in e:B=3*B+(1<<E);E+=k
        x=[F(B,D)]
        for k in e:x.append((3*x[-1]+1)/(1<<k))
        assert x[-1]==x[0]
        x.pop();assert len(set(x))==q
        m=min(x);a=tuple(layer(t,m) for t in x)
        d=next(d for d in range(1,q+1) if q%d==0 and a==a[:d]*(q//d));r=q//d
        assert gcd(sum(e),r)==1
        assert d%gcd(sum(e),q)==0
        G=[None]*q; seam=[False]*q
        for j in range(d):
            ix=sorted(range(j,q,d),key=lambda k:x[k])
            for k,l in zip(ix,ix[1:]):G[k]=x[l]-x[k]
            G[ix[-1]]=2*x[ix[0]]-x[ix[-1]];seam[ix[-1]]=True
            assert all(G[k]>0 for k in ix)
            assert sum(G[k] for k in ix)==x[ix[0]]
            assert x[ix[0]]*D >= 2*3**(r-1)-1
            counts['phase_gap_sum']+=1
        assert sum(seam)==d
        for j in range(q):
            assert G[(j+1)%q]==(3*G[j]+int(seam[j]))/(1<<e[j])
            g=G[j]*D; assert g.denominator==1
            assert (g.numerator%2==1)==seam[j]
            # Age since previous seam is v3 of denominator-cleared gap.
            age=0
            while not seam[(j-age-1)%q]: age+=1
            assert v(g.numerator,3)==age
            counts['gap_recurrence']+=1
        assert (D*G[0]).denominator==1
        assert D*G[0]==sum(3**(q-1-j)*2**sum(e[:j]) for j in range(q) if seam[j])
        counts['sparse_identity']+=1
        counts['rational_cycles']+=1
        if r>1:counts['repeated_profiles']+=1
print(dict(counts))
