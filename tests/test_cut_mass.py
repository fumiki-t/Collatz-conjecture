"""Exact finite checks, not a verification of the limits M195--M213."""
import re
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "research/notes/cut-mass-20261230"


def forward(x, n):
    odd = 0
    for _ in range(n):
        odd += x % 2
        x = (3*x+1 if x % 2 else x)//2
    return x, odd


def parents(y, n, q=0):
    if n == 0:
        yield y, q
        return
    yield from parents(2*y, n-1, q)
    if y % 3 == 2:
        yield from parents((2*y-1)//3, n-1, q+1)


def test_m195_density_identities_pointwise():
    for a in ([1, 2, 3], [2, 7, 5, 1, 5, 4, 1, 2, 8]):
        mu = [F(v, sum(a)) for v in a]
        nu = mu[::-1]
        g = [sum(mu[y-z]*p for z, p in enumerate(nu)) for y in range(len(a))]
        for q in (-3, -1, 2, 4):
            c, C = (sum(p**q for p in row) for row in (mu, g))
            assert c >= C
            for y, z in product(range(len(a)), repeat=2):
                Q = mu[y-z]**q*nu[z]/c
                U = g[y]**q*nu[z]/C
                V = mu[y-z]*nu[z]*g[y]**(q-1)/C
                if q > 1:
                    assert V/Q*(V/U)**(q-1) == c/C
                else:
                    assert U/Q*(U/V)**(-q) == c/C


def law(theta, n):
    a = [F(1)]
    for _ in range(n):
        m = 3*len(a)
        out = [F(0)]*m
        b = 1-theta
        for e in range(1, 2*m//3+1):
            prob = theta*b**(e-1)/(1-b**(2*m//3))
            for z, p in enumerate(a):
                out[(1+3*z)*pow(2, -e, m) % m] += p*prob
        a = out
    return a


def test_m196_198_dilation_mixture_and_power_sums():
    for theta in [F(1, 5), F(1, 4), F(1, 3), F(11, 20)]:
        rows = []
        for n in range(1, 6):
            m = 3**(n-1)
            a = law(theta, n)
            assert sum(a) == 1
            assert all(bool(v) == bool(y % 3) for y, v in enumerate(a))
            l1, l2 = a[1::3], a[2::3]
            for i in range(m):
                assert l1[i] == (1-theta)*l2[2*i % m]
            rows.append([p/sum(l2) for p in l2])
        for q in [-2, -1, 2, 3]:
            c = [sum(p**q for p in row) for row in rows]
            for i in range(5):
                for j in range(5-i):
                    assert c[i+j] <= c[i]*c[j]


def test_m197_recovery_after_reduction():
    seen = set()
    for n in range(1, 6):
        for g in product(range(1, 6), repeat=n):
            t = sum(g)
            u = sum(3**i * 2**sum(g[i+1:]) for i in range(n))
            assert 0 < u < 3**(n+t)
            key = (n, t, u*pow(2, -t, 3**(n+t)) % 3**(n+t))
            assert key not in seen
            seen.add(key)
            for i in range(n-1, 0, -1):
                u -= 3**i
                assert (u & -u) == 2**g[i]
                u >>= g[i]
            assert u == 1


def test_m199_m203_rational_margins():
    assert 2**25 < 3**16 and 4**5*3 < 5**5
    assert 9**3*7**7 == 600362847 < 4**3*5**10

    def log_bounds(x):
        z = (x-1)/(x+1)
        a = sum(2*z**(2*k+1)/(2*k+1) for k in range(16))
        return a, a+2*z**33/(33*(1-z*z))

    assert log_bounds(F(2))[1] < F(".6932")
    lo, hi = log_bounds(F(3))
    assert F("1.0986") < lo < hi < F("1.0987")
    assert log_bounds(F(20, 11))[0] > F(".5978")
    assert log_bounds(F(20, 9))[0] > F(".7985")
    assert F(".6932")/F(".55")/lo < F("1.148")
    assert log_bounds(F("1.148"))[1] < F(".1381")
    assert (F(".5978")+F(".7985")*9/11)/hi-1 > F(".1381")


def test_m200_m201_pruned_and_full():
    values = {}
    for d in range(1, 7):
        table = Counter()
        for y in range(1, 3**(d+1)):
            if y % 3 == 0:
                continue
            seen = set()
            for u, q in parents(y, d):
                assert forward(u, d) == (y, q)
                assert u not in seen
                seen.add(u)
                table[False, q] += 1
                table[True, q] += int(u % 3 != 0)
            if d == 5:
                values[y] = sum(u % 3 != 0 for u in seen)
        for q in range(d+1):
            assert table[True, q] == comb(d, q)*2*3**(d-q)
            assert table[False, q] == comb(d, q)*(3**(d+1-q) if q else 2*3**d)
    # Applegate--Lagarias, Fig. 2.
    assert min(values.values()) == values[7] == 2
    assert max(values.values()) == values[20] == 8


def test_m201_unshortened_unpaired_initial_step():
    for y in range(1, 30):
        for d in range(1, 10):
            s = {y}
            for _ in range(d):
                s = {2*v for v in s} | {(v-1)//3 for v in s if v % 6 == 4}
            paired = {u for q in range(d//2+1)
                      for u, k in parents(y, d-q) if k == q}
            if y % 6 == 4:
                paired |= {u for q in range((d-1)//2+1)
                           for u, k in parents((y-1)//3, d-1-q) if k == q}
            assert paired == s


def test_m202_204_last_gap_repair_and_block_counts():
    for g in product(range(1, 5), repeat=4):
        z = sum(g[1:])-3
        repaired = g[-1]+6*max(0, (10-z+5)//6)
        if z < 10:
            assert 10 <= z+repaired-g[-1] < 16
        for v in range(1, 10):
            if (2**g[-1]*v-1) % 3 == 0:
                assert (2**repaired*v-1)//3 % 3 == (2**g[-1]*v-1)//3 % 3
    for y in range(1, 60):
        for d in range(3, 11):
            for u, q in parents(y, d):
                if u % 2 and u % 3:
                    assert u*3**q < y*2**d


def hit_profile(q, z):
    c = Counter()
    m = 3**q
    for positions in combinations(range(1, q+z+1), q):
        y = sum(3**i*pow(2, -e, m) for i, e in enumerate(positions)) % m
        c[y] += 1
    return c


def test_m205_207_forced_lift_and_copies():
    for H in range(5, 16):
        q = next(i for i in range(H+1) if 3**i > 2**H)
        for b in (1, 2, 3, 7, 27):
            d = int(b % 3 == 2)
            z, M = H-d-q, 3**q
            r = z//2
            y0, count = hit_profile(r, z).most_common(1)[0]
            assert 3**r*count >= comb(r+z, r)
            y = (-1+3**(q-r)*pow(2, r-q, M)*(y0+1)) % M
            assert y % 3 == 2
            target = (pow(2, -d, M)*y-b) % M
            t = 1
            for m in range(1, 2*M//3+1):
                t = 2*t % M
                if t == target:
                    break
            assert t == target
            X = b+2**m
            sources = [u for u, k in parents(2**d*X, H-d) if k == q]
            assert len(sources) >= count
            assert all(u < X and forward(u, H) == (X, q) for u in sources)


def test_m206_offset_mean_before_limit():
    for n in range(1, 10):
        for r in range(5):
            total = F(0)
            for u in range(1, 2**n+1):
                best = F(0)
                for t in range(1, n+1):
                    v, a = forward(u, t)
                    if t-a <= r:
                        best = max(best, F(v*2**t, 3**a)-u)
                assert best < 2**r
                total += best
            assert total/2**n == sum(F(comb(h+a, a), 6*3**a)
                                      for h in range(r+1) for a in range(n-h))


def test_m208_astra_real_interval_replay():
    for j in range(1, 31):
        y, k = forward(1, j)
        P = j+k
        s = y
        L = 0
        for _ in range(P):
            e = next(a for a in range(1, 5) if 2**a*s % 9 in (4, 7))
            s = (2**e*s-1)//3
            L += e
        m = 3**(5*P)
        lower = (2**(128*j)-1+6**j-1)//6**j
        i = lower+(-(s+1)*pow(2, -L, m)-lower) % m
        z = 1+6**j*i
        assert 2**(128*j) <= z < 2**(128*j+1)
        source = 2**(5*P)*((s+2**L*i+1)//m)-1
        assert forward(source, L+5*P) == (forward(z, j)[0], 6*P)
        assert 3**(6*P) > y*2**(L+5*P)


def test_m208_m211_recurrence_in_two_directions():
    for s, theta in [(1, F(1, 2)), (2, F(3, 4))]:
        data = [F(1)]
        for n in range(1, 5):
            m = 3**n
            L = 2*m//3
            data = [sum((F(3, 2**e)**s*data[(2**e*y-1)//3 % (m//3)]
                         for e in range(1, L+1) if 2**e*y % 3 == 1), F(0))
                    / (1-F(1, 2**(s*L))) for y in range(m)]
            assert data == [p*m for p in law(theta, n)]


def test_m209_intersecting_cylinders_and_truncated_sources():
    collisions = 0
    for y, M in [(1, F(1)), (2, F(3, 2)), (4, F(1)), (5, F(2))]:
        for P in (1, 2):
            classes = defaultdict(list)
            for L in range(1, 13):
                for j in range(P+1, L+1):
                    for prefix in combinations(range(1, L), j-1):
                        steps = prefix+(L,)
                        if not 3**j > M*2**L:
                            continue
                        if any(3**k > M*2**e for k, e in enumerate(prefix, 1)):
                            continue
                        residue = sum(3**k*pow(2, -e, 3**j)
                                      for k, e in enumerate(steps)) % 3**j
                        if (residue-y) % 3**P:
                            continue
                        i = ((residue-y)//3**P) % 3**(j-P)
                        classes[j, i].append(steps)
            for (j, i), paths in classes.items():
                for w in paths:
                    for (r, t), longer in classes.items():
                        if r < j or t % 3**(j-P) != i:
                            continue
                        for v in longer:
                            delta = v[j-1]-w[-1]
                            assert delta >= 0 and (delta == 0) == (r == j)
                            collisions += int(v[:P] != w[:P])
                            root = y+3**P*i
                            start = root
                            gain = F(1)
                            for a in range(1, v[j-1]+1):
                                if a in v:
                                    assert start % 3 == 2
                                    start = (2*start-1)//3
                                    gain *= F(3, 2)
                                else:
                                    start *= 2
                                    gain /= 2
                            assert gain == F(3**j, 2**(w[-1]+delta))
                            assert forward(start, v[j-1]) == (root, j)
    assert collisions > 0


def check_table(f, power, cutoff, rate):
    assert len(f) == (27 if power == 2 else 81)
    assert all((v > 0 if k % 3 else v == 0) for k, v in enumerate(f))
    ratios = []
    for y in range(3*len(f)):
        if y % 3 == 0:
            continue
        total = F(0)
        x = y
        for e in range(1, cutoff+1):
            x *= 2
            if x % 3 == 1:
                total += F(3, 2**e)**power * f[(x-1)//3 % len(f)]
        ratios.append(total/f[y % len(f)])
    assert min(ratios) >= rate
    return min(ratios)


def test_m210_211_published_tables_and_tampering():
    tables = re.findall(r"~~~\n([0-9,]+)\n~~~", (HERE/"CUT_JA.md").read_text())
    assert len(tables) == 2
    for text, spec, value in zip(tables, [(2, 6, F(7, 24)), (1, 14, F(153, 200))],
                                 [F(129039, 432128), F(43943, 57344)]):
        f = [int(i) for i in text.split(",")]
        assert check_table(f, *spec) == value
        f[1] *= 10**6
        with pytest.raises(AssertionError):
            check_table(f, *spec)
    assert F(7, 24)**5 > F(1, 2**9)
    assert F(3, 4)**20 > F(1, 2**9)
    assert 3**63 < 2**100 and 3**100 < 2**159
    assert 100**1000 < 2**951*63**630*37**370
    assert 951*12859-12700000+159000 < -300000
    assert all(any(forward(x, j)[0] == 1 for j in range(71))
               for x in range(1, 33))


def test_m212_m213_lattice_and_switch():
    assert forward(1, 2) == (1, 1)
    assert max(F(3**q, 2**t) for t in range(12) for _, q in parents(1, t)) == 1
    assert max(F(3**q, 2**t) for t in range(12) for _, q in parents(2, t)) == F(3, 2)
    for y in range(2, 1000, 3):
        z = (2*y-1)//3
        for k in range(1, 6):
            w = (2**(2*k+1)*y-1)//3
            assert w == 4**k*z+(4**k-1)//3
            assert forward(w, 2*k+1) == (y, 1)


def test_adversarial_families_for_offsets_and_word_counts():
    cases = ["11101", "1100"]
    cases += ["11101"*i+"1100"*j for i, j in product(range(1, 5), repeat=2)]
    cases += ["".join(w) for k in range(1, 5) for w in product(("110", "111"), repeat=k)]
    starts = [(u, m) for m in range(1, 20) for u in (2**m-1, 8**m-5)]
    for w in cases:
        u = 0
        for j, digit in enumerate(w):
            if forward(u, j)[0] % 2 != int(digit):
                u += 2**j
        assert all(forward(u, j)[0] % 2 == int(d) for j, d in enumerate(w))
        starts.append((u, len(w)))
    for u, n in starts:
        for t in range(1, n+1):
            y, q = forward(u, t)
            D = F(2**t*y, 3**q)-u
            assert 0 <= D < 2**(t-q)
            if t <= 9:
                assert (u, q) in set(parents(y, t))



def normalized(g, m):
    a = F(2)
    for e in reversed(g):
        a = (1+3*a)/2**e
    z = (a-2)/3
    return z.numerator*pow(z.denominator, -1, m) % m


def corrected(g):
    return (g[0], g[1]-1, g[2]+1)+g[3:]


def test_m216_217_reserve_and_telescope():
    for B in range(3, 7):
        L = 3**B
        t = B+4*L
        hits = Counter()
        for i in range(1, 4*L+1, 2):
            g = (i, t-i-B+2)+(1,)*(B-2)
            assert g[1] >= 2 and sum(g) == t
            hits[normalized(g, L)] += 1
            assert ((normalized(corrected(g), L**3)-normalized(g, L**3))
                    * 2**sum(g[:2])-1) % L**3 == 0
        assert hits == {i: 2 for i in range(L)}
    for g in product([(1, 2, 2), (7, 4, 1), (3, 2, 3)], repeat=3):
        for flags in product([0, 1], repeat=3):
            w = sum(g, ())
            z = sum((corrected(a) if b else a for a, b in zip(g, flags)), ())
            m = 27**3
            diff = sum(b*27**j*pow(2, -sum(w[:3*j+2]), m)
                       for j, b in enumerate(flags))
            assert (normalized(w, m)+diff-normalized(z, m)) % m == 0


def flows(p, d):
    L = len(p)
    cum = F(0)
    flow = [0]*L
    for k in range(L):
        i = d*k % L
        cum += p[i]-F(1, L)
        flow[i] = cum
    assert cum == 0
    low = min(flow)
    flow = [v-low for v in flow]
    assert all(0 <= a <= b for a, b in zip(flow, p))
    assert all(p[i]-flow[i]+flow[(i-d) % L] == F(1, L) for i in range(L))
    return flow


def test_m217_adaptive_switch_both_ways():
    # Tiny abstract group, including hidden carries and signals about past flags.
    L = 3
    c = F(1, 4*L)
    raw = [F(8, 10), F(1, 10), F(1, 10)]
    reserve = [c*p+(1-c)/L for p in raw]
    # Each digit has two possible lifts with the same residue.
    def options(s):
        for i, p in enumerate(reserve if s else raw):
            for carry in (0, 1):
                yield i+carry*L, p/2

    histories = {(0, 0, 1, (), ()): F(1)}
    used = set()
    for j in range(3):
        groups = defaultdict(list)
        for key, wt in histories.items():
            groups[key[0] % L**j].append((key, wt))
        updated = defaultdict(F)
        for x, group in groups.items():
            total = sum(w for _, w in group)
            p = [F(0)]*L
            for (a, _, u, _, _), mass in group:
                for z, prob in options(False):
                    p[(a//L**j+u*z) % L] += mass*prob/total
            use = sum(abs(v-F(1, L)) for v in p) > F(1, L)
            used.add(use)
            if use:
                p = [(1-c)/L+c*v for v in p]
            for (a, b, u, fl, schedule), mass in group:
                assert (a-x) % L**j == 0
                d = u*(2 if use else 1)
                flow = flows(p, d)
                for z, prob in options(use):
                    val = a+u*L**j*z
                    i = val//L**j % L
                    shift = flow[i]/p[i]
                    for f, prob2 in enumerate([1-shift, shift]):
                        if prob2:
                            updated[val, b+L**j*d*f, u*(2 if use else 1),
                                    fl+(f,), schedule+(use,)] += mass*prob*prob2
        histories = updated
        dist = Counter()
        for (a, b, *_), wt in histories.items():
            dist[(a+b) % L**(j+1)] += wt
        assert dist == {i: F(1, L**(j+1)) for i in range(L**(j+1))}
    assert used == {True, False}


def test_m218_uniform_low_cost_law():
    for B in range(1, 6):
        L = 3**B
        hits = Counter(normalized(g, L)
                       for g in product([1, 3, 5], *([range(1, 7)]*(B-1))))
        assert hits == {i: 2**(B-1) for i in range(L)}


def test_m219_tilted_max_atom_exact_dyadic_example():
    B = 64
    L, T, reserve = 3**B, 4*B, 6*B+15
    N = comb(T-5, B-4)
    a, c = F(1, 2**32), F(1, 4*L)
    floor = a*(1-c)/L
    atom = F(1, N)+5*a/(2*L*2**(B-3))
    assert atom < floor
    # Explicit rational tilt, constant on each of the four components.
    factor = F(129, 128)**(reserve-T)
    Z = 1-2*a+2*a*factor
    assert Z < 1+F(1, 2**14)
    assert (F(1, N)+5*a*factor/(2*L*2**(B-3)))/Z <= F(1, L)


def test_m220_two_gap_completion():
    for l in range(19, 37):
        for v, r in product(range(1, 28), [1, 2]):
            if v % 3 == 0:
                continue
            options = [b for b in range(1, 19) if (2**b-2**l*v+3+9*r) % 27 == 0]
            assert len(options) == 1
            b = options[0]
            u = (2**l*v-2**b-3)//9
            assert u % 3 == r and forward(u, l) == (v, 2)



def test_m217_linear_reserve_full_fibres():
    # Enumerate both values of the prescribed unit digit.
    for B in (4, 5, 6):
        L = 3**B
        T = 6*B+15
        for r in [1, 2]:
            seen = set()
            for x in range(L):
                for targets in product((1, 2), repeat=B-3):
                    v = r+3*x
                    g = []
                    for j, goal in enumerate(targets+(r,)):
                        if j in (0, B-3):
                            length = 20 if not j else T-sum(g)
                            first = 2 if not j else 1
                            e = next(k for k in range(first, first+18)
                                     if (2**length*v-3-9*goal-2**k) % 27 == 0)
                            part = [length-e, e]
                        else:
                            part = [next(k for k in range(1, 7)
                                         if (2**k*v-1) % 9 == 3*goal)]
                        for gap in part:
                            num = 2**gap*v-1
                            assert num % 3 == 0
                            v = num//3
                            assert v % 3
                            g.append(gap)
                        assert v % 3 == goal
                    w = tuple(g)
                    assert len(g) == B and sum(g) == T and g[0]+g[1] == 20
                    assert w not in seen
                    seen.add(w)
                    assert forward(v, T) == (r+3*x, B)
                    # Modular forward evaluation starting at the prescribed digit.
                    a = r
                    for e in reversed(g):
                        a = ((3*a+1)*pow(2, -e, 3*L)) % (3*L)
                    assert a == r+3*x
            assert len(seen) == L*2**(B-3)


def test_m221_exact_count_and_tilt():
    theta = F(3, 4)
    psi = F(1, 2)
    for n in range(1, 7):
        for t in range(n, 16):
            c = Counter()
            for S in combinations(range(1, t), n-1):
                y = sum(3**i * pow(2, -l, 3**n)
                        for i, l in enumerate(S+(t,))) % 3**n
                c[y] += 1
            assert sum(c.values()) == comb(t-1, n-1)
            assert len(c) <= 2*3**(n-1)
            # q=1/2 and 1-theta=(1-psi)^2. Square both sides.
            assert theta**n*(1-theta)**(t-n) == 3**n*(psi**n*(1-psi)**(t-n))**2


def test_m222_m223_octaves_and_first_arrivals():
    # Fixed finite block with two odd inputs and cost 19 works at all units.
    m = 2
    s = 19
    J = 11
    for power in (80, 135, 270, 511):
        for X in (2**power, 3*2**(power-1)):
            for start in (1, 2):
                v = 2**J
                n = start
                assert X*3**(2*n+2) > 2**(J+s*n+19)
                for _ in range(n):
                    path = next((e, s-e) for e in range(1, s)
                                if (2**s*v-2**(s-e)-3) % 27 == 18)
                    v = (2**s*v-2**path[1]-3)//9
                q = 2*n+2
                t = (X*3**q-1).bit_length()
                if 2**t*8 < 9*X*3**q:
                    continue
                length = t-J-n*s
                b = next(i for i in range(1, 19)
                         if (2**length*v-2**i-21) % 27 == 0)
                x = (2**length*v-2**b-3)//9
                assert X <= x < 2*X and x % 6 == 5
                assert forward(x, t) == (1, q)
                assert forward(x, t-J)[0] == 2**J
                break
            else:
                raise AssertionError("octave not reached")
