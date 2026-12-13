#!/usr/bin/env python3
"""Finite arithmetic checks for the universal-residue/ancestor-cloud note.
No search for nonconvergent integers or nontrivial cycles.
Python integer arithmetic; numpy only for the independent finite block tables.
"""
from collections import Counter
from itertools import product, combinations
from math import gcd, comb
from random import Random

C = Counter()

def order2(m):
    if m == 1:
        return 1
    x, d = 2 % m, 1
    while x != 1:
        x = x * 2 % m
        d += 1
    return d

def valuation3(a):
    s = 0
    while a % 3 == 0:
        a //= 3
        s += 1
    return s

def log2_mod_3pow(x, n):
    """Unique exponent 0 <= k < 2*3**(n-1), 2**k == x mod 3**n."""
    assert n >= 1 and x % 3
    k = 0 if x % 3 == 1 else 1
    p, mod = 2, 3
    for _ in range(1, n):
        mod *= 3
        choices = [k+j*p for j in range(3) if pow(2, k+j*p, mod) == x % mod]
        assert len(choices) == 1
        k = choices[0]
        p *= 3
        C['ternary_lifts'] += 1
    assert 0 <= k < p and pow(2, k, mod) == x % mod
    return k

def positive_multiple_crt(k, p, d):
    g = gcd(p, d)
    assert k % g == 0
    a = d // g
    t = 0 if a == 1 else (-k//g) * pow(p//g, -1, a) % a
    e = k + p*t
    if e == 0:
        e = p*a
    assert 1 <= e <= p*a and e % d == 0 and e % p == k
    return e

def data(m):
    assert gcd(m, 6) == 1
    d = order2(m)
    r = 1 + valuation3(d)
    p = m - 1
    return d, r, p, r+2+2*p

def Bmod(suffix, mod):
    """B_j for inverse exponents e_2,...,e_j (B_1=1)."""
    B = 1 % mod
    j = 1
    for e in suffix:
        B = (pow(2,e,mod)*B + pow(3,j,mod)) % mod
        j += 1
    return B

def bound(q, b, m, K):
    d,r,p,Q = data(m)
    assert q >= Q
    return r-1 + 2*3**(r-1) + K*(q-Q) + 3*p + 2*d*3**(q+b-1)

def choose_pairs(b0, wanted, m):
    if m == 1:
        return []
    p = m-1
    inv3 = pow(3,-1,m)
    g = 8*inv3*inv3 % m
    # baseline (2,1), additive term 5/3; switched (1,2) adds 2/3
    b = b0
    for _ in range(p):
        b = (g*b + 5*inv3) % m
    diff = (wanted-b) % m
    states = {0: 0}
    for i in range(p):
        w = 2*inv3*pow(g,p-1-i,m) % m
        assert gcd(w,m) == 1
        old = len(states)
        for v, mask in list(states.items()):
            states.setdefault((v+w)%m, mask | (1<<i))
        assert len(states) >= min(m,old+1)
        C['subset_sum_steps'] += 1
    assert len(states) == m
    mask = states[diff]
    ans = []
    for i in range(p):
        ans.extend((1,2) if (mask>>i)&1 else (2,1))
    assert sum(ans) == 3*p
    return ans

def construct_odd_mod(z, c, q, L, b, m, free, K):
    """Fixed q,L; final source odd; residue c modulo 3**b*m."""
    assert z > 0 and z % 3
    d,r,p,Q = data(m)
    assert len(free) == q-Q and all(1 <= e <= K for e in free)
    Smax = bound(q,b,m,K)
    assert L >= Smax + 2*q + 1
    mod3 = 3**(q+b)
    mod = mod3*m
    target = (z*pow(2,L,mod) - pow(3,q,mod)*c) % mod
    assert target % 3
    # First r terms, e_2=...=e_r=1. Adjust next exponent modulo 3^r.
    suf = [1]*(r-1)
    modr = 3**r
    Br = Bmod(suf,modr)
    assert Br % 3
    total_after = sum(free) + 3*p
    ratio = (target-pow(3,q-1,modr))*pow(Br,-1,modr)*pow(pow(2,total_after,modr),-1,modr) % modr
    ea = log2_mod_3pow(ratio,r)
    if ea == 0:
        ea = 2*3**(r-1)
    suf += [ea] + list(free)
    # Select reserved pair orders using only the modulus coprime to 6.
    if m != 1:
        j = len(suf)+1
        b0 = Bmod(suf,m)*pow(pow(3,j-1,m),-1,m)%m
        wantedB = (target-pow(3,q-1,m))%m
        wanted = wantedB*pow(pow(3,q-2,m),-1,m)%m
        suf += choose_pairs(b0,wanted,m)
    assert len(suf) == q-2
    BJ = Bmod(suf,mod)
    assert (BJ-target+pow(3,q-1,modr)) % modr == 0
    assert (BJ-target+pow(3,q-1,m)) % m == 0
    ratio3 = (target-pow(3,q-1,mod3))*pow(BJ,-1,mod3) % mod3
    k = log2_mod_3pow(ratio3,q+b)
    P = 2*3**(q+b-1)
    last = positive_multiple_crt(k,P,d)
    suf.append(last)
    assert Bmod(suf,mod) == target
    S = sum(suf)
    assert S <= Smax
    e = (L-S,*suf)
    assert len(e)==q and min(e)>=1 and sum(e)==L
    assert e[0] >= 2*q+1  # suffices for ordinary positivity
    C['odd_mod_constructions'] += 1
    return e

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def prefix(c,k):
    y=c; A=0; p=0; bits=[]
    for t in range(k):
        bit=y&1
        A=(3*A+(1<<t)) if bit else A
        p+=bit; bits.append(bit); y=T(y)
    assert (3**p*c+A)==(y<<k)
    return y,A,p,tuple(bits)

def construct(z,c,k,b,m,q,K,free):
    M=2**k*3**b*m
    c %= M
    cy,A,p,bits=prefix(c,k)
    Q= data(m)[3]
    qt=q-p
    assert qt>=Q and len(free)==qt-Q
    Smax=bound(qt,b+p,m,K)
    Lt=Smax+2*q+3
    e=construct_odd_mod(z,cy,qt,Lt,b+p,m,free,K)
    L=Lt+k
    # Complete affine congruence modulo 3^q*M, without materializing 2^L.
    mod=3**q*M
    Bt=Bmod(e[1:],mod)
    B=(pow(2,k,mod)*Bt+pow(3,qt,mod)*A)%mod
    assert (pow(2,L,mod)*z-B-3**q*c)%mod==0
    C['full_mod_constructions']+=1
    return e,L,bits

def exact_replay(z,c,k,b,m,q,e,L,bits):
    """Exact grouped shortcut replay; don't loop over huge even runs."""
    y=z
    for j,ei in enumerate(e):
        v=(y<<ei)-1
        assert v%3==0
        x=v//3
        assert x>0 and x&1 and 3*x+1==y<<ei
        if j: # after first inverse edge, every target is odd
            assert y&1
        y=x
        C['exact_inverse_edges']+=1
    _,A,p,_=prefix(c%(2**k*3**b*m),k)
    num=(y<<k)-A
    assert num%3**p==0
    x=num//3**p
    assert x>0 and x%(2**k*3**b*m)==c%(2**k*3**b*m)
    x0=x
    for bit in bits:
        assert x&1==bit
        x=T(x)
    assert x==y
    for ei in reversed(e):
        assert x&1
        v=3*x+1
        assert v%(1<<ei)==0
        x=v>>ei
    assert x==z and len(e)+sum(bits)==q and sum(e)+k==L
    C['exact_full_paths']+=1
    return x0

def residue_tests():
    rng=Random(20261213)
    for m in [1,5,7,11,13,17,25,35,49,77,121]:
        Q=data(m)[3]
        for _ in range(12):
            z=rng.randrange(1,1000)
            while z%3==0: z+=1
            k=rng.randrange(4); b=rng.randrange(3)
            c=rng.randrange(2**k*3**b*m)
            q=Q+k+rng.randrange(4); K=3
            _,_,p,_=prefix(c,k)
            f=q-p-Q
            free=tuple(rng.randrange(1,K+1) for _ in range(f))
            e,L,bits=construct(z,c,k,b,m,q,K,free)
            if L <= 400_000:
                exact_replay(z,c,k,b,m,q,e,L,bits)
    # Distinct free choices under precisely the same q,L and residue.
    for m,k,b,z,c,f,K in [(1,0,0,5,0,4,3),(1,2,1,7,9,3,3),(5,0,0,5,3,1,2)]:
        Q=data(m)[3]
        _,_,p,_=prefix(c,k)
        q=Q+p+f
        seen=set(); common_L=None
        for free in product(range(1,K+1),repeat=f):
            e,L,bits=construct(z,c,k,b,m,q,K,free)
            assert common_L in (None,L)
            common_L=L
            assert e not in seen
            seen.add(e)
            if L<=1_600_000:
                exact_replay(z,c,k,b,m,q,e,L,bits)
        assert len(seen)==K**f
        C['distinct_free_labels']+=len(seen)

def simple_block_tests():
    for y in range(1,1500):
        if y%3==0: continue
        leaves=[]
        for d in range(6):
            num=64*y-(1<<d)
            if num%3==0 and (num//3)%3:
                x=num//3
                t=x; q=0
                for _ in range(6): q+=t&1; t=T(t)
                assert (t,q)==(y,1)
                assert 0 < 64*y-3*x <= 32
                leaves.append(x)
        assert len(set(leaves))==2
        C['six_step_blocks']+=1
    # Fixed labels; all leaves in beta*y-(beta-1) < x < beta*y.
    for root in (1,2,5,7,41):
        leaves={root}
        for r in range(1,9):
            new=set()
            for y in leaves:
                for d in range(6):
                    num=64*y-(1<<d)
                    if num%3==0 and (num//3)%3:
                        x=num//3
                        assert x not in new
                        new.add(x)
            leaves=new
            assert len(leaves)==2**r
            for x in leaves:
                assert 64**r*root-64**r+3**r < 3**r*x < 64**r*root
                C['simple_cloud_leaves']+=1

def near_critical_obstruction_tests():
    # All full shortcut words of q odd inputs and coefficient beta<2.
    # Root 1 and congruent roots share the exact mod-3**q integrality test.
    for q in range(3,9):
        L=q
        while 2**L < 2*3**q:
            for positions in combinations(range(L),q):
                B=sum(3**(q-1-j)*2**t for j,t in enumerate(positions))
                assert (2**L-B)%3**q != 0
                C['near_critical_root1_words']+=1
            L+=1
    # Explicit increasing 3-adic precision in a fixed basin of each root.
    for z in (1,2,5,7,11,23,41):
        for b in range(1,9):
            mod=3**(b+1); P=2*3**b
            l=log2_mod_3pow(4*pow(z,-1,mod)%mod,b+1)
            if l==0: l=P
            l+=P
            assert P<l<=2*P
            y=((z<<l)-1)//3
            assert y>0 and y&1 and y%3**b==1
            assert 3*y+1==z<<l
            C['increasing_precision_roots']+=1


def table_tests():
    import numpy as np
    Q=12; TMAX=58
    assert comb(TMAX,Q) < 2**63
    mods=[3**(q+1) for q in range(Q+1)]
    ys=[np.arange(m,dtype=np.int64) for m in mods]
    even=[2*y%m for y,m in zip(ys,mods)]
    legal=[y[(2*y)%3==1] for y in ys]
    odd=[((2*z-1)//3)%(m//3) for z,m in zip(legal,mods)]
    unit=[y%3!=0 for y in ys]
    I=[np.array([0,1,1],dtype=np.int64)] + [np.zeros(m,dtype=np.int64) for m in mods[1:]]
    F=[np.array([1,0,0],dtype=np.int64)] + [np.zeros(m,dtype=np.int64) for m in mods[1:]]
    Jmins=[]; Fmins={}
    # Independent affine-correction forward DP F versus inverse-count DP I.
    # Appending bit 0: B unchanged; bit 1: B -> 3B+2^L.
    for L in range(1,TMAX+1):
        Ic=[I[0].copy()]; Fc=[F[0].copy()]
        for q in range(1,Q+1):
            a=I[q][even[q]].copy(); a[legal[q]]+=I[q-1][odd[q]]; Ic.append(a)
            ff=F[q].copy()
            dst=(3*ys[q-1]+pow(2,L-1,mods[q]))%mods[q]
            ff[dst]+=F[q-1]
            Fc.append(ff)
            C['table_cells_per_method']+=mods[q]
            if q==Q:
                yy=ys[q]
                v=(pow(2,L,mods[q])*yy)%mods[q]
                check=ff[(v-3**q)%mods[q]]+ff[(v-2*3**q)%mods[q]]
                assert np.array_equal(a,check)
                assert int(a.sum())==2*comb(L,q) if L>=q else int(a.sum())==0
                jarr=a-I[q]
                assert np.all(jarr>=0)
                Jmins.append(int(jarr[unit[q]].min()))
                Fmins[L]=int(a[unit[q]].min())
                C['full_top_row_comparisons']+=mods[q]
        I,F=Ic,Fc
    wanted=[1,5,11,22,43,81,138,228,357,562,836,1239,1794,2588,3665,5097,7027,9542,12966,17376,23117,30501,39913,51886,67016,86044,109808,139335,175803,220821]
    assert Jmins[:28]==[0]*28 and Jmins[28:]==wanted
    assert Fmins[29]==2 and Fmins[41]==5603
    # Exact lower weights for sigma=17/25.  No float in the decision.
    D=2**80
    s=0
    for L,a in enumerate(Jmins,1):
        if not a: continue
        lo,hi=0,D+1
        rhs=D**25 * 3**(12*17)
        mul=2**(L*17)
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**25*mul<=rhs: lo=mid
            else: hi=mid
        assert lo**25*mul<=rhs<(lo+1)**25*mul
        s+=a*lo
        C['exact_weight_bounds']+=1
    assert 20*s>21*D # > 1.05
    print('J_min(12,L), L=29..58:',wanted)
    print('weighted lower numerator:',s,'denominator:',D)
    print('F_min(12,29), F_min(12,41):',Fmins[29],Fmins[41])

if __name__=='__main__':
    residue_tests()
    simple_block_tests()
    near_critical_obstruction_tests()
    table_tests()
    for k,v in C.items(): print(k,v)
    print('all checks passed')
