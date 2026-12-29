"""Independent integer regressions for M59–M62. No generator imports."""
from fractions import Fraction as Q
from math import gcd, prod


def test_reverse_intervals():
    # Propagate actual phase enclosures for each nonzero reverse carry,
    # with fresh uncertainty in theta at every step. No grid of starts.
    unit = 10**8
    a, b, d = 41503749, 41503751, 39800000
    live = {0: [(0, d)]}
    for step in range(100):
        out = {}
        for y, spans in live.items():
            for left, right in spans:
                for l, h, f, u in [(0,d,2,15), (d,b,2,0), (a,unit,4,0)]:
                    lo, hi = max(l, left), min(h, right)
                    if lo > hi:
                        continue
                    # |3z - f*y| <= u
                    for z in range(-((u-f*y)//3), (u+f*y)//3+1):
                        if z == 0:
                            continue
                        assert hi < 40000000 or lo > 41000000
                        for t in (0, unit):
                            x1, x2 = max(lo+a-t, 0), min(hi+b-t, unit)
                            if x1 <= x2:
                                out.setdefault(z, []).append((x1, x2))
        live = {}
        for y, spans in out.items():
            merged = []
            for l, h in sorted(spans):
                if merged and merged[-1][1] >= l:
                    merged[-1] = merged[-1][0], max(merged[-1][1], h)
                else:
                    merged.append((l,h))
            live[y] = merged
        if not live:
            break
    assert not live and step <= 82


def test_forward_carries():
    for r, d in [(306,127), (453,188)]:
        for x in range(r):
            f = 2 if x < d else 4
            k = 3 if x < r-d else 7
            bound = 3 if (x-d) % r < r-d else 7
            for y in range(-k,k+1):
                for u in range(-6,7) if x < r-d else [0]:
                    if (3*y+u) % f == 0:
                        assert abs((3*y+u)//f) <= bound
                        if d < x < r-d and u == 0:
                            assert y == 0
    # Seven-slot cancellation of M54, reversed in time.
    y = 0
    states = []
    for u, f in zip([-4,-5,0,1,0,1,6], [4,2,4,2,4,4,2]):
        assert (3*y+u) % f == 0
        y = (3*y+u)//f
        states.append(y)
    assert states == [-1,-4,-3,-4,-3,-2,0]


def test_multilap_shift():
    for r, d in [(306,127), (453,188)]:
        p = 2*r-d
        assert gcd(p,r) == 1
        for g in (1,2,5):
            q, B, D = g*r, 17, r//2
            s = [j*p % r for j in range(q)]
            flags = [int(x <= D and (j+j//r) % 3 != 1) for j,x in enumerate(s)]
            def V(i):
                return i*p//r-flags[i % q]
            z = [1+2*i*i for i in range(q)]
            Z = [sum(z[i::r]) for i in range(r)]
            for b in (0,1):
                reps = {s[j]: j for j in range(q) if s[j] <= B and flags[j] == b}
                tot = [0]*r
                for t in range(q):
                    x = (t*p+B) % r
                    k = (t*p+B)//r+b-1
                    assert ((t+1)*p+B)//r+b-1-k == (1 if x<d else 2)
                    for phase, j in reps.items():
                        w = V(j+t)-V(j)-k
                        assert w in (0,1)
                        if x > D+B:
                            assert w == 1
                            tot[x] += z[(j+t)%q]
                for x in range(D+B+1,r):
                    assert tot[x] == sum(Z[((x-B+a)*pow(p,-1,r))%r] for a in reps)


def test_prime_filter():
    # A noncyclotomic example and a repeated root example.
    for P in [(1,-1,-1,1), (-1,-1,0,1)]:
        z = [1,4,-3,7][:len(P)-1]
        for i in range(300):
            z.append(-sum(a*b for a,b in zip(P[:-1], z[i:])))
        for p in (13,17,31):
            v = z
            for j in range(1,4):
                v = [sum(a*v[i+l*p] for l,a in enumerate(P))
                     for i in range(len(v)-(len(P)-1)*p)]
                assert all(y % (p**j) == 0 for y in v)
    for h, W in [(6,2310),(15,6469693230)]:
        assert all(gcd(1+W*j, n)==1 for j in range(2*h) for n in range(2,2*h+1))
        assert prod(range(36-h+1,37)) > 45*prod(range(1,h+1))
        assert 36**h > 45*prod(range(1,h+1))
    assert 31**32 > 2*30**32


def test_constants():
    assert 2635**10000 < 1000**10000 * 2**13979
    assert (1+29*6469693230) < 2**38
    assert 2*29**2*6469693230 < 2**44
    assert (1+11*2310) < 2**15
    assert 2*11**2*2310 < 2**20
    assert (2**(59+11+24))**150 < 2**(2048*7)
    assert Q(8*29,2**33) < Q(1,200)
    assert (1000*2**13)**22 < 2**512


def test_farey_cubic():
    scale = 1 << 4608
    terms = 1050
    def log_pair(z):
        low = sum(2*scale//((2*i+1)*z**(2*i+1)) for i in range(terms))
        assert 3*scale < z**(2*terms+1)
        return low, low+terms+1
    a, b = log_pair(7)
    c, d = log_pair(5)
    lo, hi = Q(a+2*c,b+d), Q(b+2*d,a+c)
    assert Q(41503749,10**8) < 2-hi-Q(1,2**36) < 2-lo < Q(41503751,10**8)
    l,u,h,v = 1,1,2,1
    for i in range(512,2048):
        while u+v < 2**(i+1):
            if (l+h)*lo.denominator < lo.numerator*(u+v):
                l,u = l+h,u+v
            else:
                assert (l+h)*hi.denominator > hi.numerator*(u+v)
                h,v = l+h,u+v
        assert h*u-l*v == 1
        assert Q(h,v)-hi > Q(1,2**(3*i+1))


def test_open_stride_geometry():
    # Rational surrogate for alpha between consecutive convergents.
    # Map both signs of the approximation and both time orientations.
    for p, a, d in [(485,306,665), (1054,665,15601), (24727,15601,31867)]:
        for sign in (-1, 1):
            alpha = Q(p,a) + sign*Q(2,3*a*d)
            theta = 2-alpha
            assert Q(415,1000) < theta < Q(416,1000)
            for direction in (-1,1):
                base, cutoff = Q(1,100), Q(38,100)
                initial = Q(1,200)
                center = Q(405,1000) if direction == -1 else Q(1,2)
                offset = next(i*direction for i in range(2000)
                              if abs((base+i*direction*alpha)%1-center) < Q(1,500))
                x = (base+offset*alpha)%1
                delta = direction*(a*alpha-p)
                for k in range(d//300+1):
                    j = direction*a*k
                    assert (initial+j*alpha)%1 == initial+k*delta
                    assert (base+(offset+j)*alpha)%1 == x+k*delta
                    assert cutoff < initial+x-base+2*k*delta < 1
                    assert (initial+(offset+j)*alpha)%1 == initial+x-base+k*delta
