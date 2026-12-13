"""Finite exact-integer checks for rotation-window bounds (not proof)."""
from math import comb
from random import Random


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def h_bound(m, delta, n):
    # log2(1+delta/(3m))+n/(3m ln 2) <= 2(delta+n)/(3m).
    # Thus 2*(delta+n)*2**h < 3*m suffices for arc length < 2**(-h).
    return max([0]+[h for h in range(2,n+1) if (delta+n)*(1<<(h+1)) < 3*m])


def prefixes(m, M, n, low_only=False):
    # For low_only count by number of visits to [3m,infinity),
    # otherwise require entire prefix to stay in [m,M].
    out={}
    for x in range(m,M+1):
        y=x; w=0; high=0
        for _ in range(n):
            w=2*w+(y&1); y=step(y)
            if y<m or (not low_only and y>M):
                break
            high += y>=3*m
        else:
            assert w not in out
            out[w]=high
    return out


def main():
    stats=dict(separation=0,bounded_bands=0,bounded_prefixes=0,masked_bands=0,masked_prefixes=0,mask_thresholds=0,large_sampled_prefixes=0)
    # For all h tested, check an integer sufficient inequality giving
    # |k-l*log2(3)| >= 2**(-h) whenever 1<=k<h and |...|<1.
    for h in range(2,90):
        for k in range(1,h):
            a=1<<k; b=1
            while b<2*a:
                if 2*b>a:
                    assert a!=b
                    assert (1<<h)*abs(a-b)>max(a,b)
                    stats['separation']+=1
                b*=3
    for m in list(range(1,401))+[2**k+off for k in range(9,14) for off in (-1,0,1)]:
        for delta in sorted({0,1,2,int(m**0.5),m//10}):
            M=3*m+delta; n=M.bit_length(); h=h_bound(m,delta,n)
            if h<2: continue
            out=prefixes(m,M,n)
            assert len(out)<=(8*n+5)*2**((n+h-1)//h)
            stats['bounded_bands']+=1; stats['bounded_prefixes']+=len(out)
        n=(3*m).bit_length(); h=h_bound(m,0,n)
        if h<2: continue
        out=prefixes(m,3*m-1,n,True)
        stats['masked_bands']+=1;stats['masked_prefixes']+=len(out)
        for j in range(n+1):
            count=sum(v<=j for v in out.values())
            assert count<=(8*n+5)*2**((n+h-1)//h)*sum(comb(n,k)*2**k for k in range(j+1))
            stats['mask_thresholds']+=1
    # Independent exact check of the parity-prefix injectivity on a few
    # samples of large starts (no search for cycles or counterexamples).
    rng=Random(20261213)
    for k in (32,64,128,256):
        m=1<<k; M=3*m; n=M.bit_length();seen=set()
        for x in rng.sample(range(10000),1000):
            y=m+x; w=0
            for _ in range(n):
                w=2*w+(y&1);y=step(y)
            assert w not in seen;seen.add(w);stats['large_sampled_prefixes']+=1
    for k,v in stats.items(): print(k,v)
    print('all exact finite checks passed; proves_collatz=false')

if __name__=='__main__': main()
