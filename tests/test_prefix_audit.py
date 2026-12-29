"""Finite regression controls for M44–M47. No search code imported."""
from itertools import product


def walk(x, n):
    vals, word = [x], []
    for _ in range(n):
        t = 3*x+1
        e = (t & -t).bit_length()-1
        x = t >> e
        word.append(e)
        vals.append(x)
    return vals, tuple(word)


def test_predecessors():
    table = {(0,2): {(1,3)}, (1,3): {(0,2)}, (0,4): {(0,6)},
             (1,5): {(1,7),(2,7)}, (1,7): {(1,5)},
             (2,7): {(2,9),(3,9)}, (2,9): {(1,3)}}
    for (l,a), expected in table.items():
        found = set()
        for k,c,e,f in product(range(5),range(32),(1,2),range(1,6)):
            if c%2 != int(k>0) or k+f-e != l:
                continue
            if 3*a+1 == (c<<f)+(1<<l):
                found.add((k,c))
        assert found == expected


def test_direct_collisions():
    # Compute actual forward images in increasing source order.
    first = [{} for _ in range(17)]
    counts = [0]*4
    for s in range(1,16384,2):
        vals,w = walk(s,16)
        for n,y in enumerate(vals):
            first[n].setdefault(y,s)
        for n in range(1,9):
            v=w[:n]
            if max(v)>2:
                break
            a,b=1,1
            for e in reversed(v):
                a,b=(a<<e)+b,3*b
                if a>=7*b:
                    break
            else:
                y=vals[n]
                assert first[n][y]==s
                counts[0]+=1
                for h in range(1,9):
                    if s%3**h in (0,1):
                        assert first[n+h].get(y,s)>=s
                        counts[1]+=1
                if v[0]==1 and all(i+j<4 for i,j in zip(v,v[1:])) and s%3!=2:
                    for m in range(n+4):
                        u=first[m].get(y)
                        if u and u<s:
                            assert m>n and walk(u,m-n)[0][-1]==s
                    counts[2]+=1
                    if s%3==0:
                        assert all(first[m].get(y,s)>=s for m in range(n+4))
                        counts[3]+=1
    assert min(counts)>1000


def test_exact_four():
    assert walk(1275,3)[0]==[1275,1913,1435,2153]
    assert walk(1007,7)[0]==[1007,1511,2267,3401,2551,3827,5741,2153]
    for j in range(128):
        s=1275+81*32*j
        u,r=divmod(64*s-33,81)
        assert not r and 0<u<s
        a,w=walk(s,3)
        b,v=walk(u,7)
        assert w==(1,2,1) and v==(1,1,1,2,1,1,3)
        assert set(a)&set(b)=={a[-1]} and b[4]==2*s+1


def test_small_orbits():
    for x,ys,bs in [(1,[],[]),(3,[5],[1]),(5,[],[]),(7,[11,17,13,5],[1,2,4,7])]:
        a,w=walk(x,len(ys)+1)
        assert a[1:]==ys+[1]
        for h,b in enumerate(bs,1):
            assert sum(w[:h])==b
            for k in range(1,h+1):
                assert 2**(b+k)>=3**h or a[h]>=8*2**k


def test_large_crt():
    for w in [(1,2,1)+(1,1,2,1,2)*40,(1,)*150,(1,2)*100]:
        a=c=0
        for e in w:
            c=3*c+2**a
            a+=e
        mod=2**(a+1)
        x=((2**a-c)*pow(3**len(w),-1,mod))%mod
        for b,m in [(60,81),(0,3**100),(1,3**100)]:
            s=x+mod*((b-x)*pow(mod,-1,m)%m)
            vals,v=walk(s,len(w))
            assert v==w and min(vals)==s and s%m==b
            if b==60 and w[:3]==(1,2,1):
                assert walk((64*s-33)//81,len(w)+4)[0][-1]==vals[-1]
