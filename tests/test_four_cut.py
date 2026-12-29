"""M72. Decode bit by bit rather than using the affine constants."""
from itertools import combinations_with_replacement, product

A, B, C = (1,1,2,1,3), (1,2,2,2,1), (2,1,1,1,3)


def odd_path(x, n):
    vals = [x]
    vs = []
    for _ in range(n):
        v = 0
        x = 3*x+1
        while not x % 2:
            x //= 2
            v += 1
        vals.append(x)
        vs.append(v)
    return vals,tuple(vs)


def residue(w):
    x, y, p = 1, 1, 1
    bits = 1
    for v in w:
        y = (3*y+1)//2
        p *= 3
        for k in range(1,v+1):
            if y % 2 != (k==v):
                x += 1 << bits
                y += p
            bits += 1
            if k<v:
                y //= 2
    assert odd_path(x,len(w))[1] == w
    return x


def test_core():
    for w,b in [(A,251),(B,431),(C,341)]:
        good = [(x,odd_path(x,5)[0][-1]) for x in range(1,512,2)
                if odd_path(x,5)[1] == w]
        assert len(good)==1
        x,y = good[0]
        assert 256*y-243*x == b and residue(w)==x
    assert 251+431 == 2*341


def test_multiple_returns():
    # Use exact nearest integers to t log2(3).
    n=86
    V = [(9**t).bit_length()//2 for t in range(n+1)]
    base = tuple(b-a for a,b in zip(V,V[1:]))
    assert set(base)=={1,2}
    starts = []
    for t in range(n-4):
        if (not starts or t>=starts[-1]+5) and (2**V[t] <= 3**t and
                3**t*100 < 105*2**V[t]):
            assert V[t+5]-V[t]==8
            starts.append(t)
    assert len(starts)>=4
    starts=starts[:4]
    center=1<<(8*n)
    reference=list(base)
    for t in starts:
        reference[t:t+5]=C
    rc=residue(tuple(reference))
    modulus = 1 << (V[n]+1)
    increments = []
    for j,t in enumerate(starts):
        word = reference.copy()
        word[t:t+5] = A
        increments.append(10*4**j*modulus + (residue(tuple(word))-rc)%modulus)

    outside = set(range(n+1))-{t+i for t in starts for i in range(1,5)}
    used = set()
    paths = {}
    for key in product((-1,0,1), repeat=len(starts)):
        word = list(base)
        for t,s in zip(starts,key):
            word[t:t+5] = {-1:B,0:C,1:A}[s]
        x = center+rc+sum(s*d for s,d in zip(key,increments))
        z,v = odd_path(x,n)
        assert v == tuple(word)
        assert len(set(z)) == n+1 and used.isdisjoint(z)
        used.update(z)
        paths[key] = z
    assert 5*max(used) < 21*min(used)
    assert len(used) == (n+1)*3**len(starts)
    seen = {}
    failures = 0
    for s,t in combinations_with_replacement(paths,2):
        key = tuple(a+b for a,b in zip(s,t))
        u = [paths[s][i]+paths[t][i] for i in sorted(outside)]
        assert seen.setdefault(key,u) == u
        if any(a*b == -1 for a,b in zip(s,t)):
            r = max(i for i,(a,b) in enumerate(zip(s,t)) if a*b == -1)
            i = starts[r]+4
            u1,u2 = (3,1) if s[r] == 1 else (1,3)
            assert paths[s][i+1]*(1<<u1) == 3*paths[s][i]+1
            assert paths[t][i+1]*(1<<u2) == 3*paths[t][i]+1
            assert (1<<(3-u1))+(1<<(3-u2))-2 == 3
            failures += 1
    assert len(seen)==5**len(starts)
    assert 2*failures == 9**len(starts)-7**len(starts)
