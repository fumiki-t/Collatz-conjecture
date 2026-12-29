"""Finite checks for M140--M149. They do not establish the two external inputs."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def run(x, t):
    bits = []
    for _ in range(t):
        bits.append(x % 2)
        x = (x if x % 2 == 0 else 3*x+1)//2
    return tuple(bits), x


def source(w):
    # Undo each bit in a growing ring.
    x = 0
    for j, b in enumerate(reversed(w), 1):
        x = (x*2-b)*pow(3 if b else 1, -1, 1 << j) % (1 << j)
    return x


def coeff(w):
    return sum((1 << i)*3**sum(w[i+1:]) for i, b in enumerate(w) if b)


def test_endpoints_no_wrap_and_sign():
    for h in range(3):
        for t in range(7):
            size = (1 << t)*3**h
            for x in range(1, size+1):
                w, y = run(x, t)
                q = sum(w)
                mod = 3**(q+h)
                assert 1 <= y <= mod
                assert run(x-size, t) == (w, y-mod)
                assert run(x+size, t) == (w, y+mod)
                assert y % mod == (coeff(w)+3**q*(x % 3**h))*pow(2, -t, mod) % mod
    assert run(8, 3) == ((0, 0, 0), 1)
    assert run(0, 3)[1] == 0  # Not the positive representative.


def test_equal_value_does_not_imply_equal_counts():
    assert run(1, 2) == ((1, 0), 1)
    assert run(4, 2) == ((0, 0), 1)
    assert 10**9 < 3**19
    assert 3**5 < 2**9


def test_peer_sets_nested_and_diameter():
    last = {x: {x} for x in range(1, 129)}
    for t in range(1, 15):
        groups = defaultdict(set)
        for x in last:
            w, y = run(x, t)
            groups[sum(w), y].add(x)
        for (q, y), g in groups.items():
            assert (max(g)-min(g))*3**q <= 2**(t-q)*(3**q-2**q)
            assert max(g)*3**q <= 2**t*y
            for x in g:
                assert last[x] <= g
                last[x] = g


def test_reversed_gaps_with_extra_depth():
    # Formula (6) tested for all target residues, not only the units.
    for P in [(), (1,), (0, 1, 0), (1, 0, 0, 1)]:
        k, p = len(P), sum(P)
        for L in range(1, 7):
            for rest in product((0, 1), repeat=L-1):
                W = (1,)+rest
                n = sum(W)
                gaps = []
                end = L
                for i in reversed(range(L)):
                    if W[i]:
                        gaps.append(end-i)
                        end = i
                beta = sum(F(3**i, 2**sum(gaps[:i+1])) for i in range(n))
                assert beta == F(coeff(W), 2**L)
                for a in range(3):
                    mod = 3**(p+n+1)
                    z = (beta + F(3**n, 2**L)*(F(coeff(P)+3**p*a, 2**k))) % mod
                    y = ((z.numerator*pow(z.denominator, -1, mod)-1) % mod)+1
                    x = (2**(k+L)*y-coeff(P+W))//3**(p+n)
                    assert x % 3 == a and run(x, k+L) == (P+W, y)


def counted(P, a, h, L, j):
    t = len(P)+L
    D = (1 << t)*3**h
    g = Counter()
    for x in range(j*D+1, (j+1)*D+1):
        if x % 3**h == a:
            w, y = run(x, t)
            if w[:len(P)] == P:
                g[sum(w), y] += 1
    assert sum(g.values()) == 2**L
    return g


def test_joint_matching_exact_and_translation():
    for L in range(1, 8):
        for i, j in [(0, 0), (1, 2), (2, 1)]:
            P, Q = (1, 0), (1, j % 2)
            a, b = counted(P, i, 1, L, 0), counted(Q, j, 1, L, 0)
            count = sum((a & b).values())
            assert count == sum((counted(P, i, 1, L, 7) & counted(Q, j, 1, L, 7)).values())
            assert 2*(2**L-count) == sum(abs(a[u]-b[u]) for u in a.keys() | b.keys())
            if sum(P) != sum(Q):
                assert 2**L-count >= comb(L, L//2)


def test_binomial_overlap_and_one_bit_bound():
    for n in range(1, 55):
        for d in range(n+3):
            def loss(m):
                return sum(abs(comb(m, i)-(comb(m, i-d) if i >= d else 0))
                           for i in range(m+d+1))//2
            b = loss(n)
            assert b == sum(sorted((comb(n, i) for i in range(n+1)), reverse=True)[:d])
            diff = F(2*b-loss(n+1), 2**(n+1))
            assert diff >= 0 and diff**2 * n**3 <= 9*d*d


def test_higher_ternary_digits_and_odd_prefix_interchangeable():
    for L in range(1, 8):
        for h in range(4):
            g = Counter((sum(w), coeff(w) % 3**(sum(w)+h))
                        for w in product(range(2), repeat=L))
            for P in [(1,)*h, (0, 1)*h, ()]:
                a = h-sum(P)
                direct = counted(P, 3**a-1, a, L, 2)
                assert sorted(g.values()) == sorted(direct.values())


def test_m147_ranks_and_pigeonhole():
    assert 2*F(31, 32)**2 > 1+F(7, 4)/2
    for L in range(1, 12):
        for h in range(4):
            groups = defaultdict(list)
            for w in product(range(2), repeat=L):
                groups[sum(w), coeff(w) % 3**(sum(w)+h)].append(w)
            rank_bad, count_bad = [0]*4, [0]*4
            for (n, _), words in groups.items():
                for r, w in enumerate(sorted(words, key=coeff)):
                    assert r*3**(n+h) <= coeff(w)
                    for u in range(4):
                        rank_bad[u] += len(words) > (1 << u)*(r+1)
                        count_bad[u] += len(words)*(L+1)*3**(n+h)*(1 << u) < 1 << L
            for u in range(4):
                assert max(rank_bad[u], count_bad[u])*(1 << u) <= 1 << L


def test_simultaneous_cuts_and_edge_cases():
    for t in range(1, 10):
        groups = defaultdict(list)
        for x in range(1, 2**t+1):
            w, y = run(x, t)
            groups[sum(w), y].append(x)
        assert groups[t, 3**t-1] == [2**t-1]
        assert groups[0, 1] == [2**t]
        for g in groups.values():
            for x in g:
                prev = len(g)
                for k in range(1, t+1):
                    m = sum((x-z) % 2**k == 0 for z in g)
                    assert 1 <= m <= prev
                    prev = m
                assert prev == 1


def test_mandatory_families():
    rows = ['11101'*i+'1100'*j for i in range(6) for j in range(6)]
    rows += [''.join(s) for n in range(1, 7) for s in product(('110', '111'), repeat=n)]
    paths = [(2**m-1, m) for m in range(1, 60)] + [(8**m-5, 3*m) for m in range(1, 25)]
    paths += [(source(tuple(map(int, s))) or (1 << len(s)), len(s)) for s in rows]
    for x, n in paths:
        w, y = run(x, n)
        assert (y << n) == 3**sum(w)*x + coeff(w)
        assert 1 <= y <= 3**sum(w)
        assert (source(w)-1) % 2**n+1 == x
