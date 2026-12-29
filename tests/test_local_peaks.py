"""M106–M114: exact regressions for local arguments, no asymptotic certificate."""
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import lru_cache


@lru_cache(None)
def ln_bounds(x):
    x = F(x)
    if x < 1:
        lo, hi = ln_bounds(1/x)
        return -hi, -lo
    k = 0
    while x >= 2:
        x /= 2
        k += 1

    def series(y):
        z = (y-1)/(y+1)
        low = 2*sum(z**j/j for j in range(1, 31, 2))
        return low, low+2*z**31/(31*(1-z*z))

    a, b = series(x)
    c, d = series(F(2))
    return a+k*c, b+k*d


def lg(x):
    # Only used at x >= 1.
    assert x >= 1
    lo, hi = ln_bounds(x)
    return lo/ln_bounds(2)[1], hi/ln_bounds(2)[0]


def test_density_rows():
    rows = [
        ('5.116201', '2', '0.102', '0.06649'), ('3', '2', '0.2', '0.1464'),
        ('3', '2.5', '0.061', '0.0379'), ('3', '2.875', '0.001', '0.00039'),
        ('2', '2', '0.327', '0.2841'), ('2', '3', '0.061', '0.0382'),
        ('2', '3.8', '0.001', '0.00072'), ('1.9', '4', '0.001', '0.00056'),
        ('1.8', '4.25', '0.007', '0.00147'), ('1.75', '4.5', '0.002', '0.00063')]
    al, au = lg(3)
    for row in rows:
        B, R, t, p = map(F, row)
        assert 0 < t <= F(1, 3)
        dl, du = lg(R/2)
        if R <= 4:
            upper = du-(2-au)*max(0, dl-(au-1))
        else:
            upper = 1-(2-au)**2+(2-al)*(du-1)
        assert upper+(au-1)*lg(1/(1-t))[1]+p*lg(1/t)[1] < al/B


def test_weighted_loss_rows():
    roots = [9749, 9505, 9267, 9036, 8809, 8589, 8374, 8164,
             7960, 7761, 7567, 7377, 7193, 7013, 6837, 6666]
    rows = [
        ('5.116201', F(9, 2), 347, 12662, 8406,
         [478,516,556,597,641,687,734,784,836,889,944,1002,1061,1123,1186,1251]),
        ('3', F(27, 8), 738, 14503, 16894,
         [1023,1083,1145,1208,1274,1341,1411,1482,1554,1628,1703,1781,1859,1939,2021,2103]),
        ('2', F(51, 16), 1308, 14955, 19053,
         [1161,1225,1291,1359,1429,1500,1573,1647,1723,1801,1879,1960,2041,2124,2208,2293])]
    for B, beta, loss, q, bound, vals in rows:
        assert len(roots) == len(vals) == 16
        Q = F(q, 10000)
        assert max(3, Q/(Q-1))**(2*beta.denominator) < 2**beta.numerator
        total = 0
        for k, (f, v) in enumerate(zip(roots, vals), 1):
            assert F(f, 10000)**16 <= F(2, 3)**k
            assert lg(F(10000, v))[1] < beta*F(f, 10000)
            total += lg(1+Q*F(v, 10000))[1]
        al, au = lg(3)
        assert (au-1)*total/16 < F(bound, 100000)
        assert F(bound, 100000)+beta*F(loss, 10000)/ln_bounds(2)[0] < al/F(B)


def test_geometric_charges():
    for r in [F(1, 3), F(1, 1000), F(102, 1000)]:
        q = 1/(1-r)
        for e in range(35):
            assert 1+sum(r*q**j for j in range(1, e+1)) == q**e
            for s in [r, r/2, F(0)]:
                for J in (0, 1):
                    assert 1+sum(s*q**j for j in range(1, e+J+1)) <= q**e*(1+J*s*q)


def test_signed_steps_including_impossible_edges():
    r, q = F(1, 5), F(5, 4)
    for D in product(range(-2, 3), repeat=5):
        dp = {0: F(1)}
        for d in D:
            new = {}
            for g, weight in dp.items():
                for f in range(g+d+1):
                    new[f] = new.get(f, 0)+weight*(r if f else 1)
            dp = new
        assert sum(dp.values()) <= q**sum(D)


def test_triple_cost_and_bad_unpaired_shortcut():
    pairs = [(e, f) for e in range(3) for f in range(2) if f <= e]
    assert len(pairs) == 5 and (2, 1) in pairs
    triples = [(d, e, f) for d in range(2) for e, f in pairs if e <= d+1]
    assert len(triples) == 8 and (0, 2, 1) not in triples
    # At R=9/2 every ternary site away from a boundary has a free predecessor.
    for r in range(1, 200, 2):
        phase = F(200+r, 200)
        seen = set()
        for j in range(100):
            if phase < F(9, 8):
                assert F(4, 3) < phase*F(4, 3) < F(3, 2)
                triple = {j-1, j, j+1}
                assert not triple & seen
                seen.update(triple)
            phase *= F(3, 2)
            if phase >= 2:
                phase /= 2


def test_adaptive_minima():
    for y in product([1, 3, 5, 9], repeat=6):
        mid = y.index(min(y))
        for X in (3, 9):
            m = [min(X, min(y[:i+1]) if i <= mid else min(y[i:])) for i in range(len(y))]
            variation = F(1)
            for x, z in zip(m, m[1:]):
                variation *= F(max(x, z), min(x, z))
            assert variation <= X**2
            for i, x in enumerate(y):
                if x <= X and x > 2*m[i]:
                    assert 0 < i < len(y)-1
                    assert x > 2*max(min(y[:i]), min(y[i+1:]))


def test_negative_binomial_and_four_sides():
    for n in range(1, 6):
        for k in range(n, n+7):
            counts = [1]+[0]*k
            for _ in range(n):
                counts = [sum(counts[:j]) for j in range(k+1)]
            assert counts[k] == comb(k-1, n-1)
    for vals in product((1, 2, 3), repeat=6):
        Z = [F(1)]
        for v in vals:
            Z.append(Z[-1]*F(3, 2**v))
        y = [z*F(20+j, 20) for j, z in enumerate(Z)]
        for j, x in enumerate(y):
            for side in (slice(None, j+1), slice(j, None)):
                if x <= 2*min(y[side]):
                    assert Z[j] <= 4*min(Z[side])
                if max(y[side]) <= 2*x:
                    assert max(Z[side]) <= 4*Z[j]


def test_half_window_charging():
    for flags in product((0, 1), repeat=10):
        for w in range(1, 6):
            ids = [i for i in range(w) if flags[i]]
            n = (len(ids)+1)//2
            assert len(ids) <= 2*n
            for i in ids[:n]:
                assert sum(flags[i:i+w]) >= n


def test_balanced_solution_by_affine_iteration():
    for n in range(1, 18):
        for T in range(n, 2*n+1):
            if 2**T <= 3**n:
                continue
            V = [j*T//n for j in range(n+1)]
            z = sum(F(2**V[j], 3**(j+1)) for j in range(n))/(F(2**T, 3**n)-1)
            first = z
            for i in range(n):
                z = (3*z+1)/2**(V[i+1]-V[i])
                assert z >= first
            assert z == first


def walk(x, n):
    assert x > 0 and x % 2
    y, v = [x], [0]
    for _ in range(n):
        x = 3*x+1
        j = 0
        while x % 2 == 0:
            x //= 2
            j += 1
        y.append(x)
        v.append(v[-1]+j)
    return y, v


def test_adversarial_inputs():
    fam = [2**m-1 for m in range(1, 60)]+[8**m-5 for m in range(1, 40)]
    patterns = [''.join(z) for z in product(('110', '111'), repeat=4)]
    patterns += ['11101'*r+'1100'*s for r, s in product(range(5), repeat=2) if r+s]
    for word in patterns:
        n, x = len(word), 0
        for a in reversed(word):
            x = 2*x if a == '0' else (2*x-1)*pow(3, -1, 2**n)
            x %= 2**n
        cur = x
        for a in word:
            assert cur % 2 == int(a)
            cur = (3*cur+1)//2 if cur % 2 else cur//2
        fam.append(x)
    for x in fam:
        y, v = walk(x, 20)
        for i in range(1, 21):
            assert 2**v[i]*y[i] == 3**i*x+sum(3**(i-1-j)*2**v[j] for j in range(i))
            if 3**i > 2**v[i]:
                assert y[i] > x
            mod = 3**i
            residue = sum(3**(i-1-j)*pow(2, v[j]-v[i], mod) for j in range(i))
            assert (y[i]-residue) % mod == 0
            for j in range(i):
                M = max(1, y[j]//(2+(i-j) % 6))
                z = y[j]
                e = 0
                while z >= M*2**(e+1):
                    e += 1
                assert (e > 0) == (z >= 2*M)


def test_overlap_of_adjacent_pairs():
    al, au = lg(3)
    for B, R, t, p in [(F('1.65'), F(5), F('0.001'), F('0.00125')),
                       (F('1.6'), F(16, 3), F('0.002'), F('0.00130')),
                       (F('1.5'), F(16, 3), F('0.015'), F('0.011'))]:
        dl, du = lg(R/4)
        A = 1-(2-au)**2+(2-al)*du-lg(F(16, 15))[0]*max(0, dl-1+2*(2-au))
        assert A+(au-1)*lg(1/(1-t))[1]+p*lg(1/t)[1] < al/B
    # Select the second pair start just past the endpoint.
    u = F(6, 5)
    assert F(9, 8) < u < F(4, 3)
    assert u*F(4, 3) >= F(3, 2)
    for prev in range(1, 31):
        for ones in range(prev//2+1):
            z = F(ones, prev)
            assert (1+z)/(3+2*z) <= F(3, 8)
            assert 3+2*z <= (F(15, 4) if z <= F(3, 8) else 4)


def test_dyadic_clipping_in_two_directions():
    n = 256
    shapes = set()
    for j in range(n):
        den = 3**j
        num = 1 << (den-1).bit_length()
        bits = []
        for _ in range(n-1):
            num *= 3
            den *= 2
            bit = int(num >= 2*den)
            den <<= bit
            assert den <= num < 2*den
            bits.append(bit)
        shapes.add(tuple(bits))

    # At start {-j*a}, floors differ from floor((i-j)*a) by a constant.
    def floor_a(k):
        if k < 0:
            return -floor_a(-k)-1
        return (3**k).bit_length()-1-k

    direct = {tuple(floor_a(k+1)-floor_a(k) for k in range(-j, n-j-1))
              for j in range(n)}
    assert len(shapes) == n and direct == shapes
    al, au = lg(3)
    for h, bound, B, t, p in [
            (3, 1126, '1.4', '0.001', '0.00052'), (4, 1265, '1.25', '0.0005', '0.00023'),
            (6, 1391, '1.13', '0.001', '0.00108'), (8, 1449, '1.09', '0.0005', '0.00042'),
            (10, 1482, '1.065', '0.001', '0.00054')]:
        peak = 0
        for bits in shapes:
            f = [1]*h
            for b in bits:
                f = [sum(f[max(0, k-b):]) for k in range(h)]
            back = [1]*h
            for b in reversed(bits):
                back = [sum(back[:k+b+1]) for k in range(h)]
            assert sum(f) == sum(back)
            peak = max(peak, sum(f))
        assert peak**1000 < 1 << (bound*n)
        A, t, p = F(bound, 1000), F(t), F(p)
        assert A+(au-1)*lg(1/(1-t))[1]+p*lg(1/t)[1] < al/F(B)
