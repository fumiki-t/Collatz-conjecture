from math import gcd
from random import Random
from collections import Counter

C=Counter()
def U(x):
    n=3*x+1
    e=(n&-n).bit_length()-1
    return n>>e,e

def a(x): return x.bit_length()-1

def norm(x,A): return x<<(A-a(x))

def cycles(p):
    seen=set();c=0
    for i in range(len(p)):
        if i in seen:continue
        c+=1
        while i not in seen:
            seen.add(i);i=p[i]
    return c

# All odd pairs below 1024. Order and inversion/collision criterion.
A=10
xx=sorted(range(1,1024,2),key=lambda x:norm(x,A))
for j,x in enumerate(xx):
    y=norm(x,A);c=1<<(A-a(x));F=3*y+c
    for z in xx[j+1:]:
        w=norm(z,A);d=1<<(A-a(z));G=3*w+d
        h=a(z)-a(x);b=z-(x<<h) if h>=0 else None
        inv=h>=3 and b is not None and 0<3*b<(1<<h)-1
        tie=h>=1 and b is not None and 0<3*b==(1<<h)-1
        assert (F>G)==inv
        assert (F==G)==tie
        assert (F==G)==(U(x)[0]==U(z)[0])
        C['pair_tests']+=1

def check(S):
    N=len(S)
    if N<1:return
    out={x:U(x)[0] for x in S}
    if len(set(out.values()))<N:return
    A=max(a(x) for x in list(S)+list(out.values()))
    H=1<<A
    xs=sorted(S,key=lambda x:norm(x,A))
    ys=[norm(x,A) for x in xs];cs=[1<<(A-a(x)) for x in xs]
    Fs=[3*y+c for y,c in zip(ys,cs)]
    ks=[F.bit_length()-1-A for F in Fs]
    assert all(k in (1,2) for k in ks)
    assert all(F==(norm(out[x],A)<<k) for F,x,k in zip(Fs,xs,ks))
    h=ks.count(2);g=gcd(h,N)
    order=sorted(range(N),key=lambda i:Fs[i]);pi=[0]*N
    for rank,i in enumerate(order):pi[i]=rank
    out_order=sorted(range(N),key=lambda i:norm(out[xs[i]],A));sig=[0]*N
    for rank,i in enumerate(out_order):sig[i]=rank
    assert sig==[(i+h)%N for i in pi]
    # Inversion graph and prefix components; check lower bound on permutation cycle count.
    par=list(range(N))
    def root(i):
        while par[i]!=i:
            par[i]=par[par[i]];i=par[i]
        return i
    edges=0
    for i in range(N):
        for j in range(i+1,N):
            if pi[i]>pi[j]:
                par[root(i)]=root(j);edges+=1
                d=a(xs[j])-a(xs[i]);assert d>=3
                assert 0<3*(xs[j]-(xs[i]<<d))<(1<<d)-1
    comps=len({root(i) for i in range(N)})
    assert all(root(i)==root(pi[i]) for i in range(N))
    assert cycles(sig)>=g-(N-comps)
    assert N-comps<=edges
    # Prefix roots form disjoint rank intervals; pi preserves them.
    bs=[bin(x)[2:] for x in xs]
    roots=[min((s for s in bs if t.startswith(s)),key=len) for t in bs]
    assert all(roots[i]==roots[pi[i]] for i in range(N))
    assert N-comps<=N-len(set(roots))
    # General correction including rank defects, no order assumption.
    fs=[Fs[i] for i in order]
    vs=[norm(out[xs[i]],A) for i in out_order]
    Moved=sum(pi[i]!=i for i in range(N))
    delta_all=[];xi_all=[]
    for i in range(N):
        j=(i+1)%N;s=int(i==N-1)
        old=(ys[j]<<s)-ys[i];delta=(cs[j]<<s)-cs[i]
        l=pi[i];ll=(l+1)%N;w=int(l==N-1)
        newF=(fs[ll]<<w)-fs[l]
        k=sig[i];kk=(k+1)%N;t=int(k==N-1)
        newG=(vs[kk]<<t)-vs[k]
        xi=newF-((Fs[j]<<s)-Fs[i])
        assert (newG<<ks[i])==newF==3*old+delta+xi
        if pi[i]==i and pi[j]==j:assert xi==0
        delta_all.append(delta);xi_all.append(xi)
        C['general_gap_checks']+=1
    assert sum(xi_all)==fs[0]-Fs[0]
    assert sum(xi!=0 for xi in xi_all)<=2*Moved
    assert sum(delta+xi!=0 for delta,xi in zip(delta_all,xi_all))<=sum(delta!=0 for delta in delta_all)+2*Moved
    C['rank_sets']+=1
    C['rank_inversions']+=edges
    if edges==0:
        C['ordered_sets']+=1
        # Full circular gap recurrence for a finite set and its image.
        zs=sorted(out.values(),key=lambda x:norm(x,A))
        vs=[norm(z,A) for z in zs]
        Delta=[]
        for i in range(N):
            j=(i+1)%N;s=int(i==N-1)
            G=(ys[j]<<s)-ys[i];delta=(cs[j]<<s)-cs[i];Delta.append(delta)
            k=sig[i];l=(k+1)%N;t=int(k==N-1)
            Gnew=(vs[l]<<t)-vs[k]
            assert (Gnew<<ks[i])==3*G+delta
            C['gap_checks']+=1
        assert sum(Delta)==cs[0]
        if sum(d!=0 for d in Delta)==1:
            assert next(d for d in Delta if d)==cs[0]
            C['single_correction_sets']+=1

rng=Random(20261213)
for _ in range(2500):
    S=set(rng.sample(range(1,16384,2),rng.randint(1,24)))
    check(S)
for s in range(1,4096,2):
    S=set();x=s
    for _ in range(24):
        if x in S or U(x)[0] in S:break
        S.add(x);x=U(x)[0]
    check(S)
# Deliberately prefix-free and single-correction rank profiles, not cycles.
for a0 in range(3,12):
    for _ in range(100):
        hi=rng.sample(range(1<<a0,(3<< (a0-1)),2) if (1<<a0)%2 else range((1<<a0)+1,3<<(a0-1),2),1)
        # higher layer at smaller mantissa than lower layer
        low=rng.sample(range((3<<(a0-2))+1,1<<a0,2),1)
        check(set(hi+low))
check({1})
print(dict(C))
