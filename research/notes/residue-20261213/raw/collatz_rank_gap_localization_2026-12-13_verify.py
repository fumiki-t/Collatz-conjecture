"""Exact finite checks for rank-gap localization; not a Collatz proof."""
from fractions import Fraction
from collections import Counter
from random import Random

counts = Counter()
def a(x): return x.bit_length()-1
def U(x):
    u=3*x+1
    e=(u&-u).bit_length()-1
    return u>>e,e

def verify(S):
    S=set(S); assert S and all(x>0 and x%2 for x in S)
    succ={x:U(x) for x in S}; Q={v[0] for v in succ.values()}
    if len(Q)!=len(S): return
    b=len(Q-S); A=max(map(a,S|Q))
    Y=lambda x:x<<(A-a(x))
    X=sorted(S,key=Y); N=len(X)
    V=sum(a(x)!=a(y) for x,y in zip(X,X[1:]))
    F=lambda x:(3*x+1)<<(A-a(x))
    E={x for x,y in zip(X,X[1:]) if a(x)!=a(y)}
    rem=[x for x in X if x not in E]
    assert all(F(x)<F(y) for x,y in zip(rem,rem[1:]))
    P={(x,y) for x,y in zip(X,X[1:]) if a(x)==a(y)}
    edges={}
    for p in P:
        x,y=p; u,e=succ[x]; v,f=succ[y]
        if (u,v) in P and e==f:
            edges[p]=(u,v)
            assert (v-u)*2**e==3*(y-x)
    assert len(set(edges.values()))==len(edges)
    B=len(P)-len(edges)
    assert B<=3*V+1+3*b
    starts=P-set(edges.values()); assert len(starts)==B
    visited=set(); W=Fraction(0); moments=Fraction(0); chains=[]
    for p in starts:
        chain=[]
        while p is not None:
            assert p not in visited
            visited.add(p); chain.append(p); p=edges.get(p)
        n=len(chain); chains.append(chain)
        Erem=0
        for j in range(n-1,-1,-1):
            x,y=chain[j]
            D=y-x
            assert D%(3**j*2**(Erem+1))==0
            assert D>=3**j*2**(n-j) and D<x
            W+=Fraction(D,x); moments+=Fraction(2*3**j,x)
            counts['gap_divisibilities']+=1
            if j: Erem+=succ[chain[j-1][0]][1]
    assert visited==P and W<1 and moments<=W
    # Integral (pre-Jensen) sublevel inequality, no floating point.
    for H in sorted({min(S),max(S),*X[::max(1,N//8)]}):
        ks=[sum(x<=H for x,y in chain) for chain in chains]
        assert 2*sum(2**(len(chain)-k)*(3**k-2**k) for chain,k in zip(chains,ks))<H
        assert sum(3**k-1 for k in ks)<H
        assert sum(ks)<=sum(x<=H for x in S)<=sum(ks)+V+1
        counts['sublevel_checks']+=1
    # Long chains carry exponentially small reciprocal mass.
    for h in (1,2,3,4,8):
        tail=sum((Fraction(1,x) for chain in chains if len(chain)>=h for x,y in chain),Fraction(0))
        assert tail<Fraction(1,2**h)
        counts['tail_checks']+=1
    counts['sets']+=1; counts['regular_edges']+=len(edges)
    counts['chain_count']+=B

for s in range(3,4000,2):
    seq=[]; seen=set(); x=s
    for _ in range(150):
        if x in seen or x==1: break
        seq.append(x);seen.add(x);x=U(x)[0]
    for n in (2,4,8,16,32,64,150):
        if seq: verify(seq[:n])
verify([1])
rng=Random(20261213)
for _ in range(1500):
    S=rng.sample(range(1,20000,2),rng.randint(3,60))
    # Trim collisions to ensure U restricted to S injective.
    S=list({U(x)[0]:x for x in S}.values())
    verify(S)
print(dict(counts))
