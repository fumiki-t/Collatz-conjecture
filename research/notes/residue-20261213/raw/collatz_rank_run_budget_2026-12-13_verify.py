"""Exact finite certificate for the rank-run budget note.
The external log-form bound EXT17 is a premise, not a tested theorem.
No search over initial ordinary integers is used for the exclusion of V<=3.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random

C = Counter()

# Rational enclosure of ln(a), via the absolutely convergent atanh series.
def ln_bounds(a, n=90):
    x = Fraction(a-1, a+1)
    lo = 2*sum((x**(2*j+1)/ (2*j+1) for j in range(n)), Fraction(0))
    hi = lo + 2*x**(2*n+1)/((2*n+1)*(1-x*x))
    return lo, hi

l2,u2 = ln_bounds(2)
l3,u3 = ln_bounds(3)
alpha_lo,alpha_hi = l3/u2,u3/l2
p,b = 8573543875303,5409303924479
assert gcd(p,b)==1
assert max(abs(Fraction(p,b)-alpha_lo),abs(Fraction(p,b)-alpha_hi)) < Fraction(1,b*b)
assert b>2*500_000_000_000
assert l2>Fraction(1,2) and l3>1
K0=1_564_920_000
# For q>=60, 16q 3^(-q/6)<1/2 and is decreasing; derivative of log <= 1/60-ln3/6<0.
assert 2*16*60<3**10
# For q>=Q, q ln3/6 > K0 ln(12q)+ln(32q).
# At Q, use ln(12Q)<30, ln(32Q)<31 (e> 8/3), and slope bound.
Q=500_000_000_000
assert 12*Q*3**30 < 8**30
assert 32*Q*3**31 < 8**31
assert Fraction(Q,6)>30*K0+31
assert Fraction(K0+1,Q)<Fraction(1,6)
# For 250<=q<Q, upper 32q 3^(-q/6) <1/(4b), and lower from alpha approximation.
assert 32*250*4*b<3**41
C['rational_analytic_certificates']+=1

# All q<250 and L in (q,2q]; necessary gap-sum constraint.
def f(n): return 3**n-2**n

def balanced_sum(q,s):
    u,r=divmod(q,s)
    return (s-r)*f(u)+r*f(u+1)

candidates=[]
for q in range(2,250):
    z=balanced_sum(q,min(q,6))
    for L in range(q+1,2*q+1):
        D=2**L-3**q
        C['scalar_pairs']+=1
        if D>0 and 3*z*D<16*q*2**L:
            candidates.append((q,L,D))
C['scalar_survivors']=len(candidates)

# Reconstruct every possible layer profile with <=4 runs.  R<=3 and
# every intermediate layer occurs.  For R=3 there is at most one inversion,
# between an adjacent low-layer end and a high-layer start, with d=3,b=1.
def profiles(q):
    for r in range(1,min(4,q)+1):
        for R in range(min(r-1,3)+1):
            for labels in product(range(R+1),repeat=r):
                if set(labels)!=set(range(R+1)):continue
                if any(a==b for a,b in zip(labels,labels[1:])):continue
                for cuts in combinations(range(1,q),r-1):
                    ends=(0,)+cuts+(q,)
                    cs=tuple(2**(R-labels[j]) for j in range(r) for _ in range(ends[j+1]-ends[j]))
                    swap=None
                    if R==3:
                        # Only a lowest-layer run immediately followed by highest can invert.
                        for j in range(r-1):
                            if labels[j]==0 and labels[j+1]==3:
                                swap=ends[j+1]-1
                    yield cs,swap

# For q,L,pi the orbit is fully determined. Precompute the affine weights
# for the order from index zero; independent of the layer profile.
def schedule(q,L,swap):
    h=L-q
    pi=list(range(q))
    if swap is not None:
        pi[swap],pi[swap+1]=pi[swap+1],pi[swap]
    sig=[(j+h)%q for j in pi]
    ks=[1+int(j>=q-h) for j in pi]
    i=0;E=0;weights=[0]*q;order=[]
    for t in range(q):
        if weights[i]:return None
        weights[i]=3**(q-1-t)*2**E
        order.append(i);E+=ks[i];i=sig[i]
    assert i==0 and E==L
    return pi,sig,ks,weights,order

for q,L,D in candidates:
    sched={None:schedule(q,L,None)}
    if q>=4:
        sched.update({j:schedule(q,L,j) for j in range(q-1)})
    for cs,swap in profiles(q):
        C['rank_profiles']+=1
        for w in ((None,) if swap is None else (None,swap)):
            C['rank_permutations']+=1
            sc=sched[w]
            if sc is None:
                C['nonprimitive_permutations']+=1
                continue
            pi,sig,ks,weights,order=sc
            B=sum(c*t for c,t in zip(cs,weights))
            if B%D:
                C['noninteger_fixed_value']+=1
                continue
            Y=B//D
            ys=[None]*q
            valid=True
            for i in order:
                if Y<=0 or (Y&-Y)!=cs[i]:
                    valid=False;break
                ys[i]=Y
                F=3*Y+cs[i]
                if F%2**ks[i]:
                    valid=False;break
                Y=F//2**ks[i]
            if not valid:
                C['dyadic_layer_rejections']+=1
                continue
            assert Y==ys[0]
            A=ys[0].bit_length()-1
            if not (all(y.bit_length()-1==A for y in ys) and all(a<b for a,b in zip(ys,ys[1:]))):
                C['normalization_order_rejections']+=1
                continue
            Fs=[3*y+c for y,c in zip(ys,cs)]
            fs_order=sorted(range(q),key=lambda i:Fs[i])
            if (len(set(Fs))!=q or any(pi[i]!=r for r,i in enumerate(fs_order)) or
                    any(F.bit_length()-1-A!=k for F,k in zip(Fs,ks))):
                C['affine_rank_rejections']+=1
                continue
            raise AssertionError(('surviving primitive cycle',q,L,cs,w,ys))

# Independently test run-end inversion and compressed correction bound
# on non-cyclic integer sets with distinct successors. This is not part
# of the finite rank-pattern exclusion above.
def U(x):
    a=3*x+1
    return a//(a&-a)

def check_set(S):
    if len({U(x) for x in S})!=len(S):return
    A=max(x.bit_length()-1 for x in S)
    arr=sorted((x<<(A-(x.bit_length()-1)),1<<(A-(x.bit_length()-1))) for x in S)
    ys,cs=map(list,zip(*arr));q=len(ys)
    fs=[3*y+c for y,c in arr]
    assert len(set(fs))==q
    order=sorted(range(q),key=lambda i:fs[i]);pi=[0]*q
    for j,i in enumerate(order):pi[i]=j
    ends={i for i in range(q-1) if cs[i]!=cs[i+1]}
    V=len(ends)
    assert all(i in ends for i in range(q) for j in range(i+1,q) if pi[i]>pi[j])
    unmarked=[i for i in range(q) if i not in ends]
    assert [i for i in order if i not in ends]==unmarked
    ds=[]
    for i in range(q):
        j=(i+1)%q
        l=pi[i];j2=order[(l+1)%q]
        G=(ys[j]<<(i==q-1))-ys[i]
        HF=(fs[j2]<<(l==q-1))-fs[i]
        ds.append(HF-3*G)
    assert sum(d!=0 for d in ds)<=3*V+1
    C['rank_run_sets']+=1
    C['rank_run_gap_checks']+=q

rng=Random(20261213)
for i in range(3000):
    check_set(rng.sample(range(1,65536,2),rng.randint(1,25)))
# Strongly structured sets, many consecutive mantissa neighbors.
for R in range(1,9):
    for a in range(3,10):
        for _ in range(15):
            S=set()
            for k in range(R+1):
                j=a+k
                x=rng.randrange(2**(j-1),2**j)*2+1
                S.update(range(x,min(2**(j+1),x+2*rng.randint(1,6)),2))
            check_set(sorted(S))
# Exact positive homogeneous blocks.  Use actual integer trajectories
# with prescribed 2^k/3 evolution, not hypothetical ordinary cycles.
for n in range(16):
    for _ in range(100):
        ks=[rng.choice((1,2)) for j in range(n)]
        G=2**sum(ks)*rng.randint(1,11)
        path=[G]
        for k in ks:
            assert (3*G)%2**k==0
            G=3*G//2**k;path.append(G)
        assert sum(path)>=f(n+1)
        C['homogeneous_block_checks']+=1

print(dict(C))
print('scalar survivors:',candidates)
print('all checks passed; conditional on EXT17, no primitive integer cycle with V<=3')
