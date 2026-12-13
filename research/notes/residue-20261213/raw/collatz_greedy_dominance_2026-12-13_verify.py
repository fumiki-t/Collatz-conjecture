"""Finite checks for greedy dominance, not a Collatz proof."""
from fractions import Fraction
from itertools import combinations
from random import Random


def greedy_step(a):
    if a <= 0 or a % 3 == 0:
        return None
    k = a.bit_length() - 1
    if pow(2, k, 3) != a % 3:
        k -= 1
    assert k >= 0
    return k, (a - (1 << k)) // 3


def check_chain(ts, tail=0):
    # Independent reference residuals by direct suffix sums.
    p = len(ts)
    B = [sum(3**(i-j) * (1 << ts[i]) for i in range(j,p)) + 3**(p-j)*tail
         for j in range(p+1)]
    a = B[0]
    count = 0
    for j in range(p):
        step = greedy_step(a)
        if step is None:
            break
        g, a = step
        assert 0 <= a <= B[j+1], (ts, tail, j, a, B[j+1])
        count += 1
    return count


def paths(z, depth, cap):
    # Tuple: exponents, odd vertex, cumulative exponent, normalized coordinate.
    stack=[((), z, 0, Fraction(z))]
    while stack:
        es,x,L,f=stack.pop()
        yield es,x,L,f
        if len(es)==depth:
            continue
        for e in range(1,cap+1):
            n=(x<<e)-1
            if n%3 or (n//3)%3==0:
                continue
            y=n//3
            assert y>0 and y%2==1 and (3*y+1)==x<<e
            stack.append((es+(e,),y,L+e,f-Fraction(3**len(es),1<<(L+e))))


def check_frontiers():
    refs=tests=deep=0
    for z in (5,7,11,13,17,19):
        pool=list(paths(z,6,8))
        for es,x,L,lam in pool:
            p=len(es)
            if not 1<=p<=3: continue
            refs+=1
            for cs,y,M,f in pool:
                q=len(cs)
                if q==0 or q<=p: continue
                parent_f=f+Fraction(3**(q-1),1<<M)
                if not f<=lam<parent_f: continue
                r=Fraction(z)-lam
                R=0
                for e in cs[:-1]:
                    R+= e==1 and r>=1
                    r=(2**e*r-1)/3
                    assert r>0
                assert R>=1,(z,es,cs)
                tests+=1
                if q>=p+2:deep+=1
    return refs,tests,deep

if __name__=='__main__':
    chains=steps=0
    for mask in range(1<<18):
        ts=tuple(i for i in range(18,0,-1) if mask>>(i-1)&1)+(0,)
        steps+=check_chain(ts);chains+=1
    rng=Random(20261213)
    for _ in range(20000):
        p=rng.randint(1,32)
        ts=tuple(sorted(rng.sample(range(0,200),p),reverse=True))
        steps+=check_chain(ts,rng.randrange(0,100));chains+=1
    refs,tests,deep=check_frontiers()
    print(f'chain comparisons={chains}, greedy updates={steps}')
    print(f'reference paths={refs}, deeper crossings={tests}, depth excess >=2={deep}')
    print('all finite checks passed; proves_collatz=false')
