"""M91–M97, finite regressions only. No numerical test of asymptotics."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def orbit(x, n):
    out = [x]
    for _ in range(n):
        x = (3*x+1)//2 if x % 2 else x//2
        out.append(x)
    return out


def aligned(x, y):
    n, m = len(x)-1, len(y)-1
    dp = [[(0, 0, ()) for _ in range(m+1)] for _ in range(n+1)]
    for i in reversed(range(n)):
        for j in reversed(range(m)):
            best = max(dp[i+1][j], dp[i][j+1])
            if x[i] != y[j] and (x[i]-y[j]) % 2 == 0:
                u, v, t = dp[i+1][j+1]
                best = max(best, (u+1, v-i-j, ((i, j),)+t))
            dp[i][j] = best
    return dp[0][0][-1]


def runs(pairs):
    spans = []
    for i, j in pairs:
        if spans and spans[-1][2:] == [i, j]:
            spans[-1][2:] = [i+1, j+1]
        else:
            spans.append([i, j, i+1, j+1])
    return spans


def test_alignment_vs_exhaustion():
    n = 5
    for a, b in product(range(-3, 10), repeat=2):
        x, y = orbit(a, n), orbit(b, n)
        p = aligned(x, y)
        choices = ((len(u), -sum(u)-sum(v))
                   for k in range(n+1)
                   for u in combinations(range(n), k)
                   for v in combinations(range(n), k)
                   if all(x[i] != y[j] and x[i] % 2 == y[j] % 2
                          for i, j in zip(u, v)))
        assert (len(p), -sum(i+j for i, j in p)) == max(choices)


def test_merger_and_diagonal():
    x, y = orbit(1, 30), orbit(4, 30)
    assert x[1:] == y[1:] and aligned(x, y) == ((1, 0),)
    x = orbit(27, 48)
    assert len(set(x)) == len(x)
    assert all(i != j for i, j in aligned(x, x))
    assert len(aligned(x, [-1]*49)) == sum(z % 2 for z in x[:-1])


def odd_counts(x):
    q = [0]
    for t in x[:-1]:
        q.append(q[-1]+t % 2)
    return q


def v2(z):
    assert z
    return (abs(z) & -abs(z)).bit_length()-1


def inspect(x, y):
    q, r = odd_counts(x), odd_counts(y)
    Q = max(q[-1], r[-1])

    def point(i, j):
        return 2**i*3**(Q-q[i])*x[i], 2**j*3**(Q-r[j])*y[j]

    p = aligned(x, y)
    s = runs(p)
    E = len(x)+len(y)-2-2*len(p)
    prev = variation = 0
    values, slopes = [], []
    for i, j, t, u in s:
        d, e = i-j, r[j]-q[i]
        a, b = prev or (0, 0)
        variation += abs(a-d)+abs(b-e)
        prev = d, e
        lam = F(2)**d * F(3)**e
        assert lam == F(2)**(t-u)*F(3)**(r[u]-q[t])
        l, h = point(i, j)
        D = l-lam*h
        assert D == 2**t*3**(Q-q[t])*(x[t]-y[u])
        assert D.denominator == 1 and D
        assert v2(D.numerator) >= t
        if t < len(x)-1 and u < len(y)-1:
            assert v2(D.numerator) == t
        values.append(D)
        slopes.append(lam)
    assert variation <= 2*E
    return s, values, slopes, point


def test_end_valuations_and_offsets():
    for a, b in product(range(-5, 36), repeat=2):
        inspect(orbit(a, 13), orbit(b, 15))


def rules(slopes):
    for i, z in enumerate(slopes):
        if i and z == slopes[i-1]:
            yield i-1, F(1), F(0)
        else:
            j = next((l for l in reversed(range(i-1))
                      if slopes[l] != slopes[i-1]), None)
            if j is None:
                yield None, F(0), F(0)
            else:
                b = (z-slopes[i-1])/(slopes[j]-slopes[i-1])
                yield j, b, 1-b


def test_interval_charges():
    for word in product(range(3), repeat=7):
        visits = [0]*15
        for i, (j, _, _) in enumerate(rules(list(map(F, word)))):
            for t in range(0 if j is None else 2*j+2, 2*i+1):
                visits[t] += 1
        assert max(visits[::2]) <= 2 and max(visits[1::2]) <= 1
        assert sum(visits) <= 2*15-7


def test_combinations_recomputed_by_increments():
    seen = set()
    for a, b in product(range(20, 33), repeat=2):
        s, D, z, point = inspect(orbit(a, 32), orbit(b, 31))
        if a % 2:
            s, D, z = s[::2], D[::2], z[::2]
        for i, (j, h, k) in enumerate(rules(z)):
            if j is None:
                continue
            seen.add((j == i-1, bool(k)))
            x, y = point(*s[i][:2])
            total = 0
            for l, scale in [(j, h), (i-1, k)]:
                u, v = point(*s[l][2:])
                total += scale*((x-u)-z[l]*(y-v))
            assert D[i]-h*D[j]-k*D[i-1] == total
    assert (False, True) in seen and (True, False) in seen


def norm(z, p):
    if not z:
        return F(0)
    n = F(z)
    def part(t):
        r = 1
        while t % p == 0:
            t //= p
            r *= p
        return r
    return F(part(n.denominator), part(n.numerator))


def test_simultaneous_shear():
    for v in product((-81, -8, 3, 4, 25, 54), repeat=3):
        j = max(range(3), key=lambda i: norm(v[i], 3))
        r = max(range(3), key=lambda i: abs(v[i]))
        w = list(v)
        if j != r:
            w[j] += 3*v[r]*(1 if v[j]*v[r] >= 0 else -1)
        w[(j+1) % 3] += (2**5 + F(1, 3**5))*w[j]
        assert max(map(abs, w)) >= (2**5-1)*max(map(abs, v))
        for p, factor in [(2, 1), (3, 3**5)]:
            assert max(norm(x, p) for x in w) == factor*max(norm(x, p) for x in v)


def address(w):
    m = 2**len(w)
    q = odd_counts(w+(0,))
    return -sum(2**i*pow(3, -q[i+1], m) for i, bit in enumerate(w) if bit) % m


def test_resonant_coefficient_and_rotations():
    for m in range(2, 15, 2):
        q = next(j for j in range(m+1) if 3**j >= 2**m)
        def event(w):
            return all(3**sum(w[:i]) >= 2**i for i in range(0, m+1, 2))
        count = 0
        for s in combinations(range(m), q):
            w = tuple(int(i in s) for i in range(m))
            assert any(event(w[i:]+w[:i]) for i in range(0, m, 2))
            if event(w):
                count += 1
                C = sum(bit*2**i*3**(q-sum(w[:i+1])) for i, bit in enumerate(w))
                assert (3**q*address(w+(0,)*7)+C) % 2**(m+7) == 0
                assert C < 2**(m+7)//4
        assert count*(m//2) >= comb(m, q)


def test_finite_horizon_clipping():
    # D+alpha*d = r - log2(z0). Verify by powers, including tau beyond r.
    for r in range(5, 11):
        l = (r-2)//2*2
        for d in range(1, r):
            if 3**d > 2**(r-1):
                continue
            for s in range(l+1):
                if s < d:
                    assert F(3**d*2**l, 2**r*3**s) >= F(3**(d-s), 8)
            for tau in range(r+1):
                if F(2**tau, 2**r) < F(1, 8):
                    assert tau+3 < r


def test_arbitrary_progressions():
    n, k = 8, 3
    for a, d in [(5, 1), (149, 3**50), (2**61, 2**79-5)]:
        for j in range(2**n):
            w = tuple(t % 2 for t in orbit(a+d*j, n+k)[:-1])
            mod = 2**(n+k)
            lifts = [(address(w[:n]+v)-a)*pow(d, -1, mod) % mod
                     for v in product((0, 1), repeat=k)]
            assert [t for t in lifts if t < 2**n] == [j]
            assert lifts[int(''.join(map(str, w[n:])), 2)] == j


def test_adversarial():
    fam = [2**m-1 for m in range(1, 40)]+[8**m-5 for m in range(1, 20)]
    patterns = [''.join(z) for z in product(('110', '111'), repeat=4)]
    patterns += ['11101'*r+'1100'*s for r, s in product(range(5), repeat=2) if r+s]
    for w in patterns:
        x = address(tuple(map(int, w))) or 2**len(w)
        assert ''.join(str(z % 2) for z in orbit(x, len(w))[:-1]) == w
        fam.append(x)
    for x in fam:
        row = orbit(x, 32)
        inspect(row, row)
        inspect(row, orbit(-1, 32))
