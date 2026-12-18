"""Exact checks of M7--M11 identities only, not asymptotic verification."""
from fractions import Fraction as F
from itertools import product

PRIMES = (2, 3, 5, 7)


def vp(x, p):
    x = F(x)
    assert x
    a, b = x.numerator, x.denominator
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def smooth(x, primes=PRIMES):
    z = F(1)
    for p in primes:
        z *= F(p)**vp(x, p)
    return z


def path(x, k):
    xs = [x]
    for _ in range(k):
        x = (3*x+1)//2 if x % 2 else x//2
        xs.append(x)
    return xs


def word(xs):
    return "".join(str(x % 2) for x in xs[:-1])


def corr(w):
    return sum(2**i * 3**w[i+1:].count("1") for i, b in enumerate(w) if b == "1")


def affine(w, x):
    for b in w:
        x = (3*x+1)/2 if b == "1" else x/2
    return x


def lift(w):
    x = 0
    for i, b in enumerate(w):
        if path(x, i)[-1] % 2 != int(b):
            x += 2**i
    return 2**len(w) + x


def test_shifted_product_and_exit_collision():
    words = ["11101"*r+"1100"*s for r, s in product(range(3), repeat=2) if r+s]
    words += ["".join(blocks) for blocks in product(("110", "111"), repeat=3)]
    anchors = [F(-1), F(5, 2), F(-17, 7)]
    D = 14
    for w in words:
        xs = path(lift(w), len(w))
        assert word(xs) == w
        Y = []
        exact = F(D**3)
        times = [0, len(w)//2, len(w)]
        for i, (t, u) in enumerate(zip(times, anchors)):
            z = xs[t]*u.denominator-u.numerator
            a = D*2**t*3**w[t:].count("1")*(xs[t]-u)
            assert a.denominator == 1
            assert vp(a, 2) == vp(D, 2)+t+vp(xs[t]-u, 2)
            Y.append(a)
            exact /= smooth(D//u.denominator)*smooth(z)
            exact *= abs(xs[0]-u if not i else affine(w[times[i-1]:t], anchors[i-1])-u)
        measured = abs(Y[0]*(Y[1]-Y[0])*(Y[2]-Y[1]))
        for y in Y:
            measured /= smooth(y)
        assert measured == exact
    for n in range(4, 32):
        xs = path(2**n-1, n)
        assert {t+vp(x+1, 2) for t, x in enumerate(xs)} == {n}
        assert all(smooth(x+1) == x+1 for x in xs)


def test_shifted_endpoint_and_cycle_exception():
    for m in range(2, 10):
        for x in (8**m-5, 2**m-1, 1, 27):
            xs = path(x, 2*m)
            w = word(xs)
            for a, b in [(F(-1), F(11, 3)), (F(0), F(1)), (F(0), F(0))]:
                D = a.denominator*b.denominator
                X = D*3**w.count("1")*(x-a)
                R = D*(corr(w)+3**w.count("1")*a-2**len(w)*b)
                assert X+R == D*2**len(w)*(xs[-1]-b)
                if x == b == 1:
                    assert X == -R == 3**m and smooth(R) == abs(R)


def test_signed_shifted_predictors_and_degree_cuts():
    words = ["11101", "11011", "11000", "11010"]
    w = "".join(words)
    xs = path(lift(w), len(w))
    assert word(xs) == w and min(xs) > 2**5
    C = [corr(block) for block in words]
    assert C[1]-C[0] == 2**2*3
    # C1 = C0 + 12. C2, C3 use previous values and S-unit denominators.
    pieces = [[F(C[0])]]
    pieces.append(pieces[0]+[F(12)])
    pieces.append([F(C[2])-F(C[1], 5), *[v/5 for v in pieces[1]]])
    pieces.append([F(C[3])-F(C[0], 2)+F(C[2], 3),
                   F(C[0], 2), *[-v/3 for v in pieces[2]]])
    assert [sum(row) for row in pieces] == C
    init = xs[0]*3**w.count("1")
    terms = [2**(5*i)*3**w[5*(i+1):].count("1")*u
             for i, row in enumerate(pieces) for u in row if u]
    assert all((abs(y)/smooth(y)).denominator == 1 for y in terms)
    assert sum(terms)+init == 2**len(w)*xs[-1]
    assert sum(map(abs, terms)) < init
    for a, b in ((2, 1), (7, 0), (3, 6)):
        M = 2**a*3**b*5
        for cut in range(a+1, a+len(w)+1):
            total = M*init + sum(M*y for y in terms if vp(M*y, 2) < cut)
            assert total > 0 and vp(total, 2) >= cut
    assert sum(terms)+init+1 != 2**len(w)*xs[-1]


def test_whole_expression_cancellation():
    for q in (1, 3, 17, 101):
        xs = path(1, 2*q)
        assert corr(word(xs)) == 2**(2*q) - 3**q
        assert 3**q + (-3**q) == 0
        assert abs(-3**q)+2**(2*q) > 3**q


def test_free_end_choices_with_fixed_weight():
    for k in range(1, 8):
        for u in ("11101", "1100", "110111110"):
            for p in PRIMES:
                modulus = p
                while modulus <= 3**k:
                    modulus *= p
                seen = set()
                for letters in product("01", repeat=k):
                    v = "".join(letters)
                    w = v+u if p == 2 else u+v
                    key = (v.count("1"), corr(w) % modulus)
                    assert key not in seen
                    seen.add(key)
                    assert corr(u+v) == 3**v.count("1")*corr(u)+2**len(u)*corr(v)


def test_true_anchor_exception():
    for x in (1, 3, 7, 27, 703):
        xs = path(x, 60)
        w = word(xs)
        z = corr(w)+3**w.count("1")*x
        assert z == 2**len(w)*xs[-1]
        assert z/smooth(z) <= xs[-1]
        assert xs[-1]*2**len(w) <= (x+1)*3**len(w)


def test_local_source_detector_and_bad_prime_capacity():
    successes = failures = 0
    L, N = 5, 192
    J = N//3-1-4*L
    assert J > 0
    for source in (1, 3, 27, 703, 2**220-1):
        w = word(path(source, N+L))
        for a in (source, source+1, source+2**(J-1), source+2**(N+L)):
            hits = 0
            heavy = {5: 0, 7: 0}
            for t in range(N, N+L+1):
                if w[t-1] == "0":
                    continue
                r = 3**w[:t].count("1")*a+corr(w[:t])
                assert r > 2**(t-1) and r % 3
                for p in heavy:
                    heavy[p] += p**vp(r, p) > 3**L
                hits += (r/smooth(r))**3 <= 2**(2*t)
            assert max(heavy.values()) <= 1
            if hits >= 3:
                successes += 1
                assert word(path(a, J)) == w[:J]
            else:
                failures += 1
    assert successes and failures


def test_sparse_scale_lifts_do_not_fix_the_source():
    a = 1
    for size in (7, 17, 43, 101):
        b = a+2**size
        assert word(path(a, size)) == word(path(b, size))
        assert word(path(a, size+1)) != word(path(b, size+1))
        a = b
