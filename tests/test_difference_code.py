"""M99–M105: exact local and adversarial checks, not a proof of asymptotics."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from collections import Counter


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


def test_constants_and_integer_exponents():
    a, b = F(158496, 100000), F(158497, 100000)
    c, d = F(280735, 100000), F(280736, 100000)
    assert 2**158496 < 3**100000 < 2**158497
    assert 2**280735 < 7**100000 < 2**280736
    assert ((2-a)*d+(2*b-3)*b)/(a+c) < F('0.3266')
    assert 3*(F(3,2)-(2-b)*(3-5*b/3))/(8*a) < F('0.319707')
    k = F('0.31971')
    K = k+F(1, 80)
    assert 1/a+F(1, 80) < F('0.647')
    assert K+F('0.647') < 1
    assert 1-3*K == F('0.00337')
    assert K*F('3.005') < 1
    assert K*F('3.001') < 1 and K*F('1.501') < F(1, 2)
    assert k*F('3.127') < 1
    assert k+F('0.647') < 1-F(1, 50) and (1-3*k)/2 > F(1, 50)


def test_reverse_congruence():
    for x in range(1, 1000, 2):
        y, v = walk(x, 12)
        for n in range(1, 13):
            m = 3**n
            acc = sum(3**(t-1)*pow(2, v[n-t]-v[n], m) for t in range(1, n+1))
            assert (acc-y[n]) % m == 0


def test_pair_alphabet_and_difference_count():
    alphabet = [(0, 0), (0, 1), (1, 1)]
    diff = Counter((a-c, b-d) for (a, b), (c, d) in product(alphabet, repeat=2))
    assert diff[0, 0] == 3 and len(diff) == 7
    # Compute entropy times nine as log_2(9^9 / prod(count^count)).
    from math import prod
    ratio = F(9**9, prod(n**n for n in diff.values()))
    assert ratio == 3**15
    assert ratio > F(3**18, 2**6)  # Former 9(2 log_2(3) - 2/3).
    # Every subset of two pairs. Keep only codes with injective differences.
    words = [u+v for u, v in product(alphabet, repeat=2)]
    for mask in range(1, 2**len(words)):
        C = [w for i, w in enumerate(words) if (mask >> i) & 1]
        pairs = [(w, z) for w in C for z in C if w != z]
        if len({tuple(i-j for i, j in zip(w, z)) for w, z in pairs}) != len(pairs):
            continue
        cells = Counter(w[:2] for w in C)
        count = sum(j*(j-1) for j in cells.values())
        assert F(len(C)**2, 3)-len(C) <= count <= 7
        same = sum(F(1, len(C)*cells[w[:2]]) for w in C)
        assert same == F(len(cells), len(C))
        zero = sum(F(1, len(C)*cells[w[:2]]) for w in C for z in C
                   if w[:2] == z[:2] and w[2:] == z[2:])
        assert zero >= F(1, 3)


def test_ceiling_increments():
    for shift in range(-10, 11):
        # ceil(t log2(3)+shift/8) using only powers.
        seq = [((3**(8*t)-1).bit_length()+shift+7)//8 for t in range(1, 130)]
        steps = [b-a for a, b in zip(seq, seq[1:])]
        assert set(steps) == {1, 2}
        assert all(a+b >= 3 for a, b in zip(steps, steps[1:]))
        assert steps.count(1) == 2*len(steps)-seq[-1]+seq[0]


def test_actual_nonunique_sums_and_transport():
    for start, I in [(73, (6, 8, 3, 11)), (71, (6, 7, 3, 5))]:
        y, v = walk(start, max(I))
        assert len(set(y)) == len(y) and max(y) < 4*min(y)
        assert y[I[0]]+y[I[1]] == y[I[2]]+y[I[3]]
        for t in range(min(I)+1):
            D = [v[i]-v[i-t] for i in I]
            assert max(D)-min(D) <= 1
            for f in ([1]*len(y), y):
                terms = [F(f[i-t], 2**h) for i, h in zip(I, D)]
                assert terms[0]+terms[1] == terms[2]+terms[3]


def test_cube_modulus_and_factor():
    for a, b, c in product(range(-4, 5), repeat=3):
        d = a+b-c
        assert a**3+b**3-c**3-d**3 == 3*(a+b)*(a-c)*(a-d)
    for u, v, w, x in product([1, 2], repeat=4):
        r = u+v-w-x
        assert (r % 3 == 0) == (r == 0)
    # A third option defeats the signed bound.
    assert (4+2-1-2) == 3


def apply_filter(y, coeff):
    return [sum(c*b for c, b in zip(coeff, y[i:]))
            for i in range(len(y)-len(coeff)+1)]


def test_positive_filter_and_dilation():
    for a, b in [(2, 4), (4, 2), (2, 2), (4, 4)]:
        for d, e in [(1, 1), (2, 3), (3, 5)]:
            w = [a**i+b**i if a != b else (i+7)*a**i for i in range(100)]
            z = [v-3*u for u, v in zip(w, w[1:])]
            for coeff in [[1, 0, 4], [2]]:
                def G(t):
                    t = apply_filter(t, coeff)
                    for x, l in [(a, d), (b, e)]:
                        t = apply_filter(t, [x**j for j in reversed(range(l))])
                    return t
                W, Z = G(w), G(z)
                assert Z == [v-3*u for u, v in zip(W, W[1:])]
                for h in (1, 2, 7, 23):
                    assert W[2*h]-(a**h+b**h)*W[h]+(a*b)**h*W[0] == 0


def test_double_root_needs_alphabet():
    # Positive exponential times a linear factor does not imply a pure power.
    w = [(5+j)*4**j for j in range(300)]
    z = [v-3*u for u, v in zip(w, w[1:])]
    for d, e in [(2, 3), (4, 6), (3, 5)]:
        p = lcm(d, e)
        assert p <= d*e
        seq = [F(z[j*p], 4**(j*p)) for j in range(17)]
        assert len(set(seq)) == 17
        assert all(a+c == 2*b for a, b, c in zip(seq, seq[1:], seq[2:]))
    for vals in combinations([F(1, 2), F(1), F(2), F(4)], 3):
        assert len({v+8*u for v, u in product(vals, repeat=2)}) <= 9


def test_selected_denominators():
    for P, Q in [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306)]:
        assert gcd(P, Q) == 1
        assert 2**(P*Q-1) <= 3**(Q*Q) <= 2**(P*Q+1)
        for r in range(1, Q//2+1):
            near = (3**r).bit_length()-1
            for u in (near, near+1):
                assert abs(P*r-Q*u) >= 1
                assert abs(P*r-Q*u)*Q-r >= F(Q, 2)


def has_peak(y):
    return any(y[j] > 3*max(min(y[:j]), min(y[j+1:])) for j in range(1, len(y)-1))


def test_peak_decomposition():
    for y in product((1, 2, 4, 9), repeat=6):
        if not has_peak(y):
            a = y.index(min(y))
            assert all(y[j] <= 3*min(y[:j+1]) for j in range(a+1))
            assert all(y[j] <= 3*min(y[j:]) for j in range(a, len(y)))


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
