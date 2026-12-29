"""Exact regressions, no test of infinite statements or external inputs."""
from fractions import Fraction as F
from itertools import accumulate, product


def step(x):
    return (3*x+1 if x % 2 else x)//2


def trace(x, t):
    values = [x]
    for _ in range(t):
        values.append(step(values[-1]))
    return values, tuple(u % 2 for u in values[:-1])


def test_m134_disclosure_counterexample():
    n, cap = 112036, 128*512
    mod = 2**n
    d = pow(3, -n, mod)
    assert d % 2 and d*pow(3, n, mod) % mod == 1
    # All-ones suffix heights increase. For the second word check N-2 and N.
    assert 3**(n-2) < 2**(n-2+cap)
    assert 2**(n-1+cap) < 3**(n-1) < 2**(n+cap)
    x, y = mod-2, (2*mod-5)//3
    for u, pair in [(x, (0, 1)), (y, (1, 0))]:
        values, w = trace(u, 2)
        assert w == pair and (values[-1]+1) % 2**(n-2) == 0
        i = (u-1)*pow(3, n, mod) % mod
        assert (1+d*i-u) % mod == 0


def window(r, b, h):
    M, q = 11*r//5, 4*r//5
    z = []
    for t in range(0, 6*r//5+1, 2):
        m = 2**(M-t)
        v = h*pow(3, -b-min(t,q)-1, m)
        z.append((v+m//2) % m-m//2)
    record = [F((9 if 2*i < q else 1)*v-u, 2**(M-2*i-2))
              for i,(u,v) in enumerate(zip(z,z[1:]))]
    return z, record


def test_m130_frequency_shift_only():
    for r in range(5, 51, 5):
        q = 4*r//5
        b = 2**(11*r//5-2)-q
        exact = ([3**max(q-t, 0) for t in range(0, 6*r//5+1, 2)], [0]*(3*r//5))
        assert window(r, b-1, 1) == window(r, b, 3) == exact
        assert pow(3, b+q, 2**(11*r//5)) == 1
    assert window(5, 508, 1) == ([27, 3, 43, 11], [0, 3, -1])


def test_m138_conditional_membership():
    assert sum(trace(1, 8)[1]) == 4
    assert 3**5 < 2**8 < 3**6


def test_three_step_envelope():
    rows = []
    for a in range(1, 81):
        if a % 3 == 0:
            continue
        costs = [0]*19
        for i in range(1,20):
            for j in range(1,21-i):
                for l in range(1,22-i-j):
                    numerator = 2**(i+j+l)*a - 2**(j+l) - 3*2**l - 9
                    y = a
                    for e in (i,j,l):
                        y, rem = divmod(2**e*y-1,3)
                        if rem or y % 3 == 0:
                            assert numerator % 81 not in (27,54)
                            break
                    else:
                        assert numerator == 27*y and numerator % 81 in (27,54)
                        costs[i+j+l-3] += 1
        rows.append(list(accumulate(costs)))
    lower = list(map(min,zip(*rows)))
    assert len(rows) == 54
    assert lower == [0]*7+[2,3,4,6,7,10,13,17,21,26,31,37]
    mass = sum((lower[i]-lower[i-1])*F(3,4)**i for i in range(7,19))
    assert mass == F(34688835873,34359738368) > 1


def cut(x, q):
    t = 0
    while q:
        q -= x % 2
        x = step(x)
        t += 1
    return t,x


def representative(bits):
    x = 0
    for i,b in enumerate(bits):
        if trace(x,i+1)[1][-1] != b:
            x += 2**i
    return x or 2**len(bits)


def seeds():
    yield from range(1, 36)
    for m in range(1,10):
        yield 2**m-1
        yield 8**m-5
    for r in range(1,5):
        for blocks in product(('110','111'),repeat=r):
            yield representative(tuple(map(int,''.join(blocks))))
        for s in range(1,5):
            yield representative(tuple(map(int,'11101'*r+'1100'*s)))


def test_canonical_and_signed_layers():
    for x in seeds():
        u = x
        for m in range(1, 14):
            t,y = cut(x,m)
            u = 3*u+2**(t-1)
            assert u == 2**t*y
            assert trace(u,t)[1] == (0,)*t
            assert trace(u,t+6)[0][t:] == trace(x,t+6)[0][t:]
    for z in range(1, 512):
        values,w = trace(z,160)
        a = values.index(1)
        b = sum(w[:a])
        assert (values[160] == 1) == (a % 2 == 0)
        if a % 2 == 0:
            assert 2*(80-sum(w)) == a-2*b


def test_first_join_example():
    x,w = trace(1,9)
    z,v = trace(106,9)
    assert (x[-2], z[-2], x[-1], z[-1]) == (1,4,2,2)
    assert sum(w)-sum(v) == 3 and cut(1,3) == (5,2)
    assert 106 > 64


def inverse(y,lo,hi):
    return [(e,(2**e*y-1)//3) for e in range(lo,hi+1)
            if (2**e*y-1) % 9 in (3,6)]


def connect(bits, h, a, A, v, start):
    k,p = len(bits),sum(bits)
    u = representative(bits)
    u += 2**k*((a-u)*pow(2**k,-1,3**h) % 3**h)
    b = trace(u,k)[0][-1]
    choices = [f for f in range(start,start+2*3**(p+h))
               if (2**A*v-3*b-2**f) % 3**(p+h+1) == 0]
    assert len(choices) == 1 and choices[0] < A
    w = (2**A*v-2**choices[0])//3
    z = u+2**k*((w-b)//3**p)
    assert z > 0 and z % 3**h == a and trace(z,k)[1] == bits
    return z


def test_edge_births():
    for x in seeds():
        for bits,h,a in [((),0,0),((0,1),1,0),((1,0),1,1),((0,0),1,2)]:
            k,p = len(bits),sum(bits)
            m = 42
            seen = set()
            for r in range(3):
                n = p+2+r
                t,y = cut(x,m+n)
                e,v = inverse(y,3,5)[0]
                paths = [(e,v)]
                for _ in range(r):
                    paths = [(l+j,u) for l,w in paths for j,u in inverse(w,2,7)]
                assert len(paths) == 2**r
                for l,v in paths:
                    z = connect(bits,h,a,t-k-l,v,k)
                    assert z not in seen
                    seen.add(z)
                    values,w = trace(z,t)
                    assert sum(w) == n and values[-1] == y and w[-1] == 0
                    assert (2*y-1)*2**(t-1) < z*3**n < y*2**t


def test_ranked_blocks_two_generations():
    def options(y):
        choices = []
        for i,a in inverse(y,1,19):
            for j,b in inverse(a,1,20-i):
                for l,c in inverse(b,1,21-i-j):
                    choices.append((i+j+l,c))
        return sorted(choices)[:37]
    x,m = 2**41-1,41
    seen = set()
    for r in range(3):
        n = 2+3*r
        t,y = cut(x,m+n)
        paths = [inverse(y,3,5)[0]]
        for _ in range(r):
            paths = [(l+j,u) for l,w in paths for j,u in options(w)]
        assert len(paths) == 37**r
        for l,v in paths:
            z = connect((),0,0,t-l,v,0)
            assert z not in seen
            seen.add(z)
            values,w = trace(z,t)
            assert values[-1] == y and sum(w) == n and w[-1] == 0


def test_clock_rotation_exact_cells():
    # Break all cells at j/3; the selector changes at odd integers.
    for X in [8,9,13,32,65,128,255]:
        for i in range(3*X,6*X):
            for u in [F(i,3), F(2*i+1,6)]:
                j = int(u)
                r = 1 if 3*u < 4*X else 2
                v = 3*u/2**r
                n = 4*((j+1)//4)+1
                assert abs(n-u) <= 2 and X <= v < 2*X
                values,w = trace(n,r)
                assert sum(w) == 1 and values[-1] == (3*n+1)//2**r
                assert abs(values[-1]-int(v)) <= 4 and abs(n-j) <= 2


def test_clock_wrap_and_periodic_counted_labels():
    for X in [8,17,64,103]:
        u = F(7*X,6)
        s = 0
        times = []
        for i in range(120):
            assert 2**s*X <= F(7*X,6)*3**i < 2**(s+1)*X
            times.append(s-2*i)
            r = 1 if 3*u < 4*X else 2
            s += r
            u *= F(3,2**r)
        assert max(times.count(j) for j in set(times)) <= 3
    assert 3**3 < 2**5 and 3**2 > 2**3


def test_clock_first_hits_and_layers_by_forward_counts():
    for y in [2,5,8,11]:
        assert step(2*y) == y
        for s in range(3,10):
            for z in range(1,2**s+1):
                values,w = trace(z,s)
                if values[-1] == 2*y:
                    assert y not in values
                    assert z*3**sum(w) <= 2*y*2**s
                if values[-1] == 1 and s % 2 == 0:
                    a = values.index(1)
                    assert a-2*sum(w[:a]) == s-2*sum(w)
