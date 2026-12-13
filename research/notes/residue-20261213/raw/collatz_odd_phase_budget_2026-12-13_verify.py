from math import comb
from collections import Counter

def oddstep(x):
    y=3*x+1
    e=(y&-y).bit_length()-1
    return y>>e,e

def check():
    counts=Counter()
    # Exact finite version of the high-block bound. The irrational
    # phase/distribution asymptotics are not numerical test targets.
    for m in list(range(1,181))+[257,509,1009,2003,4001,8191,16381,32749]:
        n=(2*m).bit_length()
        h=max(1,n//2)
        while h>1 and n*3**h>=2*m:
            h-=1
        for k in range(1,h):
            # 3**k compared with the neighboring powers of two.
            a=3**k
            b=a.bit_length()-1
            for c in [2**b,2**(b+1)]:
                assert 3**h*abs(a-c)>max(a,c)
                counts['phase_separation']+=1
        words=set(); hist=Counter()
        for x in range(m|1,2*m,2):
            xs=[x]; es=[]
            for _ in range(n):
                y,e=oddstep(xs[-1]);xs.append(y);es.append(e)
                if y<m:break
            if len(es)!=n or min(xs)<m:continue
            assert tuple(es) not in words
            words.add(tuple(es)); counts['distinct_odd_windows']+=1
            mask=[y>=2*m for y in xs]
            j=sum(mask);hist[j]+=1
            a=1
            while a<=n:
                if not mask[a]:a+=1;continue
                b=a
                while b<=n and mask[b]:b+=1
                length=b-a; E=sum(es[a-1:b-1]);
                assert xs[a-1]<2*m<=xs[b-1]
                assert 2**E*m**length<(3*m+1)**length or 2**E*m**length==(3*m+1)**length
                # Integer upper budget (strict in actual path).
                assert E<=2*length
                counts['high_blocks']+=1
                a=b
        running=0
        for j in range(n+1):
            running+=hist[j]
            assert running <= (8*n+5)*2**((n+h-1)//h)*sum(comb(n,k)*4**k for k in range(j+1))
            counts['mask_bounds']+=1
    print(dict(counts));print('total',sum(counts.values()))
if __name__=='__main__':check()
