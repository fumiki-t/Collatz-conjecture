"""Small exact checks for M117–M127. No asymptotic or Collatz certification."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd


def test_m117_m119_exact_margins():
    assert 3**650 > 2**1029
    assert 2*F(7, 100)**2/F(6, 5) == F(49, 6000)
    assert 200*F(49, 6000) > 1
    x = F(31, 130)
    assert 1-x*x/2+x**4/24 < F(972, 1000)
    assert F(972, 1000)**50 < F(1, 4)
    assert F(3, 2)*(1-F(4, 9)*(1-F(1, 4))) == 1
    assert 3**1900 > 2**1900 * 2500**98
    assert 2512**120 < 2*2500**120
    assert F(1, 50)+F(49, 50)*F(1, 200) < F(1, 40)


def test_explicit_exponents():
    # H(p) = log2(1/p)+(1-p)log2(p/(1-p)).
    def fine(x):
        k = 10**7
        t = 0
        while x >= 2:
            t += 1
            x /= 2
        def series(y):
            z = (y-1)/(y+1)
            return 2*sum(z**i/i for i in range(1, 25, 2))
        e = F(1, 10**12)
        assert F(2, 25)*F(1, 3)**25/(1-F(1, 9)) < e
        v = series(x)
        u = series(F(2))
        return F(int(k*(v/(u+e)+t)), k), F(int(k*((v+e)/u+t))+1, k)

    al, au = fine(F(3))
    pl, pu = 1/au, 1/al
    assert F(3, 5) < pl <= pu < F(2, 3)
    ll = fine(pl/(1-pl))[0]
    lu = fine(pu/(1-pu))[1]
    rl = fine(al)[0]+(1-pu)*ll
    ru = fine(au)[1]+(1-pl)*lu
    assert F('0.949955') < rl < ru < F('0.949956')
    assert lu/al < F(1, 2)
    assert au-F(2, 3) < F('0.91830')
    assert (F(39, 40)-F('0.91830'))/2520 > F('0.000022')
    assert (F(39, 40)-ru)/2520 > F('0.000009')
    assert F('0.06')*F('0.35')**13 < F(1, 10**7)
    assert (F(39, 40)-F('0.95')-F(1, 112))/2520 > F('0.000006')
    assert F('0.94')/(56*2520)-F(1, 10**7) > F('0.000006')
    assert 1/(F('0.94995')) > F('1.0526869')


def test_m125_m127_margins():
    assert 3**4096 > 2**4096 * 100000**98
    assert 100012**3200 < 2*100000**3200
    assert 2048**8193 == 1 << 90123
    assert 4096*128 < 2048**2
    assert 3*(F(1, 128)+F(1, 4096)) < F(1, 32)
    assert F('0.94')/(56*3)-F(1, 1000) > F(1, 300)
    assert (F(39, 40)-F('0.95')-F(1, 112))/3 > F(1, 300)
    assert 200000 > 90123+10
    assert 32*2**9 < 3**9
    assert 2*F(15, 1)**2/32 >= 14


def shortcut(x, n):
    w = []
    for _ in range(n):
        w.append(x % 2)
        x = (3*x+1)//2 if x % 2 else x//2
    return tuple(w), x


def source(w):
    mod = 2**len(w)
    return -sum((1 << i)*pow(3, -1-sum(w[:i]), mod)
                for i, bit in enumerate(w) if bit) % mod


def centered(h, m, k, d=1):
    mod = 1 << m
    return (h*pow(d*3**k, -1, mod)+mod//2) % mod-mod//2


def trace(h, M, t, b, q, J, d=1):
    z = [centered(h, M-t, b+q+1, d)]
    jumps = []
    marks = 0
    for j in J:
        q += j
        t += 2
        mod = 1 << (M-t)
        z.append(centered(h, M-t, b+q+1, d))
        jump, rem = divmod(3**j*z[-1]-z[-2], mod)
        assert rem == 0 and abs(jump) <= 6
        marks += 13*abs(z[-2]) >= 4*mod
        if 13*abs(z[-2]) < 4*mod and 13*abs(z[-1]) < mod:
            assert jump == 0
        jumps.append(jump)
    assert sum(u != 0 for u in jumps) <= 2*marks+1
    return tuple(jumps), z


def test_exact_input_and_prediction_with_fixed_past():
    for n in range(3, 8):
        for a, d in ((1, 1), (19, 3**4), (45, 5*3**2), (7, 3**13)):
            M = n+3
            actual = {shortcut(a+d*j, M)[0]: j for j in range(1 << n)}
            assert len({w[:n] for w in actual}) == 2**n
            for w in product((0, 1), repeat=M):
                j = (source(w)-a)*pow(d, -1, 2**M) % 2**M
                assert (w in actual) == (j < 2**n)
                if w in actual:
                    assert j == actual[w]
    for past in product((0, 1), repeat=4):
        data = []
        for x in range(71, 71+2**8):
            w, y = shortcut(x, 4)
            if w == past:
                data.append(y)
        assert len(data) == 16
        assert all(b-a == 3**sum(past) for a, b in zip(data, data[1:]))


def test_swaps_and_independent_orientations_by_integer_residues():
    # Verify equality of the whole multisets, not just one coefficient.
    for J in product(range(3), repeat=4):
        base = sum(({0:(0,0), 1:(0,1), 2:(1,1)}[j] for j in J), ())
        pairs = [i for i, j in enumerate(J) if j == 1]
        for b, d in ((0, 1), (5, 7)):
            M = 10
            mod = 2**M
            inv = pow(3**b*d, -1, mod)
            tail = (sum(J) % 2, int(J[0] == 1))
            offsets = []
            real = []
            for flips in product((0, 1), repeat=len(pairs)):
                w = list(base)
                dif = 0
                for i, flip in zip(pairs, flips):
                    if flip:
                        w[2*i:2*i+2] = [1, 0]
                        dif += (1 << (2*i))*centered(1, M-2*i, b+1+sum(J[:i]), d)
                real.append(source(tuple(w)+tail)*inv % mod)
                offsets.append((source(base+tail)*inv+dif) % mod)
            assert sorted(real) == sorted(offsets)


def test_collision_gives_both_divisibilities():
    nonzero = 0
    for J in product(range(3), repeat=3):
        for M, t, b, q, d in [(11, 2, 0, 1, 1), (13, 4, 5, 2, 7), (15, 4, 2, 1, 1)]:
            by_key = {}
            for h in range(-32, 33):
                key, z = trace(h, M, t, b, q, J, d)
                if key in by_key:
                    h0, z0 = by_key[key]
                    v = h-h0
                    dz = z[0]-z0[0]
                    assert dz == 3**sum(J)*(z[-1]-z0[-1])
                    l = b+q+1
                    U = 3**l*d*dz-v
                    assert U % 2**(M-t) == 0
                    assert (U+v) % 3**(l+sum(J)) == 0
                    nonzero += U != 0
                by_key[key] = h, z
    assert nonzero > 0


def test_large_past_can_destroy_one_block():
    # The arithmetic lemma needs an asymptotic size condition on the past.
    for r in (5, 10, 15, 20):
        Q = 4*r//5
        M = 11*r//5
        b = 2**(M-2)-Q-1
        J = [2]*(Q//2)+[0]*(r//5)
        mod = 1 << M
        assert pow(3, -b-1, mod) == 3**Q
        def jumps(h):
            z = h*3**Q
            out = []
            for i, j in enumerate(J):
                assert 2*z < 2**(M-2*i)
                new = z//3**j
                assert (new*pow(3, b+1+sum(J[:i+1]), 2**(M-2*i-2))-h) % 2**(M-2*i-2) == 0
                out.append(3**j*new-z)
                z = new
            return out
        assert jumps(0) == jumps(1) == [0]*len(J)


def test_deterministic_totals_and_sparse_count():
    J = (2, 0, 2)
    assert sum(J) == 4
    assert sum(1 for w in product((0, 1), repeat=6)
               if tuple(w[k]+w[k+1] for k in range(0, 6, 2)) == J) == 1
    for s in range(1, 6):
        assert sum(comb(s, j)*12**j for j in range(s+1)) == 13**s


def test_forward_compression_and_common_time():
    for a in [1, 19, 2**80+19]:
        for n in range(3, 10):
            for t in [n, n+1]:
                groups = {}
                pairs = set()
                for x in range(a, a+2**n):
                    w, z = shortcut(x, t)
                    q = sum(w)
                    assert 0 <= z*2**t-3**q*x <= 3**t-2**t
                    groups.setdefault(q, []).append(z)
                    f, end = shortcut(z, n)
                    pairs.add((end, q+sum(f)))
                assert len(pairs) <= sum(len(set(g)) for g in groups.values())
                for q, g in groups.items():
                    assert (max(g)-min(g))*2**t < 3**q*2**n+3**t


def test_two_determinants_and_primitive_normalization():
    for r in [9, 12, 20]:
        # Build a real common line, then multiply both generators differently.
        R = 2*r+9
        l = 3
        mod = 3**(l+r+2)
        U = 2**R
        v = -U % mod
        x, y = (3*U, 3*v), (2*U, 2*v)
        assert x[0]*y[1]-x[1]*y[0] == 0
        assert tuple(z//gcd(*x) for z in x) == tuple(z//gcd(*y) for z in y)
        # Independent congruence witnesses, not assumed collinear.
        for i, j in product(range(1, 6), repeat=2):
            a, b = (U*i, -U*i+3**(l+r)*j)
            c, d = (U*j//4, -U*j//4+3**(l+r+2)*i)
            assert (a*d-b*c) % (2**(R-2)*3**(l+r)) == 0
        u = 128*r
        assert 4*3**(u+1)*2**(128*u+2*r) < 3**(256*u)
        assert 2**(r+1)*3**(u+1) <= 2**(2*u)


def test_adversarial_families():
    xs = [2**m-1 for m in range(1, 80)]+[8**m-5 for m in range(1, 55)]
    ys = [''.join(t) for t in product(('110', '111'), repeat=4)]
    ys += ['11101'*a+'1100'*b for a,b in product(range(5), repeat=2) if a+b]
    for w in ys:
        x = source(tuple(map(int, w)))
        assert ''.join(map(str, shortcut(x, len(w))[0])) == w
        xs.append(x)
    for x in xs:
        w, end = shortcut(x, 37)
        assert source(w) == x % 2**37
        assert 0 <= 2**37*end-3**sum(w)*x <= 3**37-2**37
        J = [w[i]+w[i+1] for i in range(0, 32, 2)]
        trace(3, 37, 0, 5, 0, J)


def affine_offset(w):
    c = 0
    for i, bit in enumerate(w):
        if bit:
            c = 3*c+2**i
    return c


def test_prescribed_future_after_long_odd_past():
    # Cross-check M130 by directly computing all iterates on the chosen progression.
    for n in range(3, 9):
        for q in range(1, n):
            valid = [w for w in product((0, 1), repeat=n) if sum(w) == q and
                     all(n*sum(w[-j:]) <= j*q for j in range(1, n+1))]
            assert len(valid)*n >= comb(n, q)
            buckets = {}
            for w in valid:
                c = affine_offset(w)
                assert 3*c <= n*max(2**n, 3**q)
                buckets.setdefault((-c)//2**n, []).append(w)
            bucket = max(buckets, key=lambda i: len(buckets[i]))
            A = bucket*2**n
            assert len(buckets[bucket])*n*(n+1)*max(1, F(3**q, 2**n)) >= comb(n, q)
            for v in product((0, 1), repeat=3):
                M = n+len(v)
                mod = 2**M
                b = 2**(M-2)-q
                d = 3**b
                target = 2**n*source(v)+A
                k = ((target*pow(3, -q, mod)+1)*pow(d, -1, mod)) % mod + mod
                a = d*k-1
                assert (3**q*a-target) % mod == 0
                for w in buckets[bucket]:
                    j = -affine_offset(w)-A
                    assert 0 <= j < 2**n
                    assert shortcut(a+d*j, M)[0] == w+v
                if n <= 5:
                    past, y = shortcut(2**b*k-1, b)
                    assert sum(past) == b and y == a


def test_discarding_d_in_the_moving_determinant():
    witnesses = 0
    for d in [1, 7, 81, 3**31]:
        for J in product(range(3), repeat=4):
            M = 14
            pairs = []
            for t in (0, 2, 4):
                q = sum(J[:t//2])
                part = J[t//2:t//2+2]
                by_key = {}
                cols = []
                for h in range(-12, 13):
                    key, z = trace(h, M, t, 0, q, part, d)
                    if key in by_key:
                        old, z0 = by_key[key]
                        Y, v = 3**(q+1)*(z[0]-z0[0]), h-old
                        assert Y and Y % 3**(q+1+sum(part)) == 0
                        assert (d*Y-v) % 2**(M-t) == 0
                        cols.append((Y, v))
                    by_key[key] = h, z
                pairs.append((q, sum(part), cols))
            for t in [0, 2]:
                q, Q, cols = pairs[t//2]
                f, G, next_cols = pairs[t//2+1]
                for (Y, v), (Z, u) in product(cols, next_cols):
                    witnesses += 1
                    assert (Y*u-Z*v) % (2**(M-t-2)*3**min(q+1+Q, f+1+G)) == 0
    assert witnesses > 0


def test_geometric_intervals_and_critical_counterexample():
    # p'=13/20. Use integer powers for alpha*p' K > K+2.
    K = 1000
    assert 3**(13*K) > 2**(20*(K+2))
    r = 20
    L = 0
    for _ in range(10):
        D = K*(L+32*r)
        assert (K+2)*(L+32*r) > D+L+32*r+r+1
        L += 32*r+D
    assert 2*F(1, 20)**2*K > 4
    # A concrete sign control for placing a bucket not aligned with zero.
    w, v = (1, 0, 0), (1, 0, 1)
    n, M = len(w), len(w)+len(v)
    b = 2**(M-2)-1
    A = -2**n
    j = -1-A
    target = 2**n*source(v)
    def start(offset):
        return 2**M + ((target+offset)*pow(3, -1, 2**M)) % 2**M + 3**b*j
    assert shortcut(start(A), M)[0] == w+v
    assert shortcut(start(-A), M)[0] != w+v


def test_rotations_and_conditional_occupancy():
    # The rotation chosen by prefix sums works even on imprimitive words.
    for n in range(2, 11):
        for w in product((0, 1), repeat=n):
            q = sum(w)
            i = min(range(n), key=lambda j: n*sum(w[:j])-j*q)
            u = w[i:]+w[:i]
            assert all(sum(u[-k:])*n <= q*k for k in range(1, n+1))
            assert affine_offset(u) * 3 <= n*max(3**q, 2**n)
        for q in range(1, n):
            for j in range(n+1):
                # t=log 2. Direct hypergeometric expectation vs replacement.
                weight = sum(comb(j, k)*comb(n-j, q-k)*(1 << k)
                             for k in range(min(j, q)+1))
                assert F(weight, comb(n, q)) <= (1+F(q, n))**j


def test_three_power_orbit_and_energy():
    assert F(87, 100)**5 < F(1, 2)
    assert (1-F(13*9, 400))**2 > F(1, 2)
    for m in range(3, 11):
        period = 1 << (m-2)
        orbit = {pow(3, -b, 2**m) for b in range(period)}
        assert len(orbit) == period and pow(3, period, 2**m) == 1
    for J in product(range(3), repeat=3):
        n, r = 6, 3
        mod = 2**(n+r)
        words = [w for w in product((0, 1), repeat=n)
                 if tuple(w[j]+w[j+1] for j in range(0, n, 2)) == J]
        S = {source(w+(0,)*r) for w in words}
        assert len({z % 2**n for z in S}) == 2**J.count(1)
        for v in product((0, 1), repeat=r):
            shift = 2**n*pow(3, -sum(J), mod)*source(v)
            assert {source(w+v) for w in words} == {(z+shift) % mod for z in S}
        for j in range(n+r):
            size = mod >> j
            pairs = sum((x-y) % size == 0 for x, y in product(S, repeat=2))
            assert pairs <= len(S)*2**max(j-r, 0)
