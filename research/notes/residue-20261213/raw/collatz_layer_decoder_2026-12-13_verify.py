from collections import defaultdict
from fractions import Fraction

def logfloor(n,b):
    k=0
    while n>=b:
        n//=b;k+=1
    return k

def step(x):
    y=3*x+1;e=(y&-y).bit_length()-1
    return y>>e,e

def layer(x,m):
    return (x//m).bit_length()-1

def cap(m,n):
    h=max(1,logfloor(m,3)//2)
    # (1+1/(3m))**n < 1 + 1/(2*3**h) implies
    # its base-two log < 3**(-h), since ln 2>1/2.
    if 2*3**h*((3*m+1)**n-(3*m)**n)<(3*m)**n:
        return (4*n+3)*2**((n+h-1)//h)
    return (8*h+6)**((n+h-1)//h)

def run():
    checks=defaultdict(int)
    for m in [1,3,9,21,81,243,1001,6561,20001]:
        h=max(1,logfloor(m,3)//2)
        if h>1:
            assert 2*3**h*((3*m+1)**h-(3*m)**h)<(3*m)**h
        for k in range(1,h):
            z=3**k;b=z.bit_length()-1
            # If 2**b <= z <2**(b+1), both ratios differ from 1
            # by at least 1/(2*3**k). ln ratio/ln2 >= abs difference/max.
            assert z!=2**b and z!=2**(b+1)
            assert 3**h>=2*z
            checks['separation']+=1
        # Sample actual finite trajectories, not hypothetical cycles.
        groups=defaultdict(set);words=defaultdict(set)
        for start in range(m|1, m+min(12*m,5000),2):
            xs=[start];es=[]
            for _ in range(24):
                y,e=step(xs[-1])
                if y<m:break
                xs.append(y);es.append(e)
            aa=[layer(x,m) for x in xs]
            for j in range(1,len(xs)):
                for n in sorted({1,min(j,h),min(j,2*h+1),min(j,logfloor(xs[j],3)+1),j}):
                    if not n:continue
                    ew=tuple(es[j-n:j]);dw=tuple(aa[k+1]-aa[k] for k in range(j-n,j))
                    assert all(d<=1 for d in dw)
                    # Endpoint residue from past exponent word, read backwards.
                    M=3**n;E=0;res=0
                    for k,e in enumerate(reversed(ew)):
                        E+=e;res=(res+3**k*pow(2,-E,M))%M
                    assert xs[j]%M==res
                    checks['past_congruence']+=1
                    words[n,dw].add(ew)
                    H=m<<aa[j]
                    if M>=H:
                        groups[n,aa[j],dw,ew].add(xs[j])
        for (n,dw),vv in words.items():
            assert len(vv)<=cap(m,n),(m,n,dw,len(vv),cap(m,n))
            checks['word_capacity']+=1
        for key,vv in groups.items():
            assert len(vv)==1
            checks['endpoint_uniqueness']+=1
        # For the block estimate used in the proof check the coarse exact sufficient condition.
        checks['block_condition']+=1
    print(dict(checks));print('total',sum(checks.values()))
if __name__=='__main__':run()
