"""Maximum-weight backward decoder, using integer arithmetic only."""
from functools import lru_cache
from itertools import product


@lru_cache(maxsize=None)
def weight(k,c):
    if not -2**k<=c<=3**k:
        return -1
    if k==0:
        return 0 if c==-1 else -1
    best=weight(k-1,c)
    v,rem=divmod(c-2**(k-1),3)
    if not rem:
        other=weight(k-1,v)
        if other>=0:
            best=max(best,1+other)
    return best


def data(g,j):
    c=-1
    for i,ch in enumerate(g):
        if ch=="1":
            c=3*c+2**i
    L=len(g)
    if j is None:
        return L,g.count("1"),c
    k=L+2+3*j
    return k,g.count("1")+1+2*j,3*9**j*(c+5*2**L)-5*2**k


def scan():
    for j,limit in enumerate((14,11,11)):
        for L in range(limit+1):
            for t in product("01",repeat=max(0,L-1)):
                g="0"+"".join(t) if L else ""
                k,h,c=data(g,j)
                d=weight(k,c)-h
                if d>0:
                    yield j,g,d


if __name__=="__main__":
    for item in scan():
        print(*item)
