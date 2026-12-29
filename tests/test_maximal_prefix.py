"""Finite regressions for M171--M180. No proof of any limiting statement."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def step(x):
    return (3*x+1 if x % 2 else x)//2


def trace(x, t):
    bits = []
    for _ in range(t):
        bits.append(x % 2)
        x = step(x)
    return x, tuple(bits)


def words(t):
    return product((0, 1), repeat=t)


def coeff(w):
    return F(3**sum(w), 2**len(w))


def offset(w):
    q = 0
    D = F(0)
    for i, bit in enumerate(w):
        if bit:
            q += 1
            D += F(2**i, 3**q)
    return D


def image(w, a):
    for bit in w:
        a = F(3*a+1 if bit else a, 2)
    return a


def test_m171_cut_lattice():
    for t in range(1, 6):
        for k in range(-min(t, 3), 3):
            for v in words(t+k):
                hist = []
                for w in words(t):
                    if sum(w) != sum(v):
                        continue
                    d = F(2)**k*offset(w)-offset(v)
                    z = (image(w, 5)-image(v, 0))/coeff(v)
                    assert z == F(2)**k*5+d
                    assert (z.denominator % 3 != 0) == (
                        (d/F(2)**min(k, 0)).denominator == 1)
                    if z.denominator % 3:
                        hist.append(offset(w))
                        a = (0, 1, 1)
                        assert d == F(2)**k*offset(w+a)-offset(v+a)
                assert len(hist) == len(set(hist))
                assert all((b-hist[0]).denominator == 1 for b in hist)


def test_m172_same_count_both_signs():
    p = F(4, 5)
    for k in (-3, -1, 0, 2, 4):
        for t in range(4, 8):
            B = 3
            count = F()
            large = F()
            for v in words(t+k):
                q = sum(v)
                if offset(v) > F(2)**k:
                    large += p**q*(1-p)**(t+k-q)
                for w in words(t):
                    if sum(w) == q and offset(w) <= B:
                        d = F(2)**k*offset(w)-offset(v)
                        if d.denominator % 3:
                            count += p**q*(1-p)**(t-q)
            assert count <= (B+1)*(1-p)**(-k)
            if k >= 0:
                assert count <= 2**k+1+(B+1)*(1-p)**(-k)*large


def test_m173_prefix_free_reverse_and_first_crossing():
    for L in (F(1), F(3, 2), F(2), F(3)):
        first = set()
        for w in words(10):
            c = F(1)
            for j in range(11):
                if c >= L:
                    first.add(w[:j])
                    break
                if j < 10:
                    c *= F(3 if w[j] else 1, 2)
        assert sum(coeff(v)**2/3**sum(v) for v in first) <= 1
        assert sum(F(1, 3**sum(v)) for v in first) <= 1/L**2


def test_m174_exchange_and_rejoin():
    for t in range(6):
        for w in words(t):
            a = F(7)
            for v in words(4):
                b = (image(w, a)-image(v, 0))/coeff(v)
                if b.denominator % 3 == 0:
                    continue
                tail = (1, 0, 1)
                assert image(w+tail, a) == image(v+tail, b)
                assert coeff(v+tail)/coeff(w+tail) == coeff(v)/coeff(w)


def test_m175_return_after_arbitrary_delay():
    # All maps on four points, including excursions out of I and cycles.
    for T in product(range(4), repeat=4):
        for mask in range(1, 16):
            I = {i for i in range(4) if mask >> i & 1}
            J = I
            for L in range(1, 6):
                J = {T[v] for v in J}
                union = set()
                cover = set()
                for x in J:
                    z = x
                    found = False
                    for _ in range(4):
                        if z in I:
                            union.add(z)
                            if not found:
                                y = z
                                for _ in range(L):
                                    cover.add(y)
                                    y = T[y]
                                found = True
                        z = T[z]
                assert union <= cover and len(cover) <= L*len(J)
    # Disjoint length-2L chains into a common sink. I contains the
    # first point of each chain and its last L points.
    for L in (2, 7, 13):
        T = {0: 0}
        I = set()
        for i in range(10):
            a = 1+2*L*i
            T.update({z: z+1 for z in range(a, a+2*L-1)})
            T[a+2*L-1] = 0
            I.add(a)
            I.update(range(a+L, a+2*L))
        J = I
        for _ in range(L):
            J = {T[v] for v in J}
        assert len(J) == 11
        cover = set()
        for _ in range(L):
            cover |= I & J
            J = {T[v] for v in J}
        assert len(cover) == 10*L


def test_m176_entropy_constants_and_word_counts():
    assert 3**100 < 2**159
    assert 100**100 < 61**61*39**39*3**61
    assert F(61, 100)*F(159, 100) < F(97, 100)
    assert 128*F(3, 100) > 1+F(159, 100)+F(59, 100)
    for n in range(1, 10):
        for base in [1, 61, 2**25+117]:
            classes = {}
            for x in range(base, base+2**n):
                y, w = trace(x, n)
                classes.setdefault(sum(w), set()).add(y)
            assert all(len(Y) <= 3*3**q for q, Y in classes.items())


def test_m177_truncation_positive_inputs():
    for x in range(1, 44):
        for t in range(1, 6):
            y, w = trace(x, t)
            for k in range(3):
                z = x+2**t*3**k
                Y, W = trace(z, t)
                assert W == w and Y-y == 3**(sum(w)+k)
                for r in range(5):
                    for v in words(r):
                        if sum(v) > sum(w)+k:
                            continue
                        u = (y-image(v, 0))/coeff(v)
                        U = (Y-image(v, 0))/coeff(v)
                        assert (u.denominator == 1) == (U.denominator == 1)
                        if u.denominator == 1:
                            assert u > 0 and trace(int(u), r) == (y, v)
                            assert U > 0 and trace(int(U), r) == (Y, v)


def test_m177_residue_rounding():
    for X in [127, 128, 412, 2047]:
        for t in range(1, X.bit_length()-1):
            m = 1
            while 2**t*m*3 <= X:
                m *= 3
            counts = Counter((x % 2**t, x % m) for x in range(X, 2*X))
            assert len(counts) == 2**t*m
            assert max(counts.values()) <= min(counts.values())+1


def best_sources(bound):
    # Positive finite controls. We hit 1 for each start checked.
    best = {}
    for u in range(1, bound):
        z, c = u, F(1)
        for _ in range(1000):
            best[z] = max(best.get(z, 0), c)
            if z == 1:
                best[2] = max(best.get(2, 0), c*F(3, 2))
                break
            c *= F(3 if z % 2 else 1, 2)
            z = step(z)
        else:
            raise AssertionError("finite control did not reach 1")
    return best


def test_m178_all_competitors_small_examples():
    best = best_sources(1024)
    certified = []
    for x in range(512, 1024):
        y, w = trace(x, 16)
        if y < 1024*coeff(w) and best[y] == coeff(w):
            certified.append(x)
    assert certified == [639, 667, 703, 763, 871, 927]
    for x, t in [(7, 6), (703, 80)]:
        y, w = trace(x, t)
        assert y < 1024*coeff(w) and best[y] == coeff(w)
        assert best[step(y)] > coeff(trace(x, t+1)[1])


def representative(w):
    a = 0
    for i, b in enumerate(w):
        if trace(a, i)[0] % 2 != b:
            a += 2**i
    return a or 2**len(w)


def test_m179_m180_same_integer_lifts():
    xs = [7, 703, 1, 167]
    for m in range(1, 10):
        xs.extend([2**m-1, 8**m-5])
    for r in range(1, 5):
        for blocks in product(('110', '111'), repeat=r):
            xs.append(representative(tuple(map(int, ''.join(blocks)))))
        for s in range(1, 5):
            xs.append(representative(tuple(map(int, '11101'*r+'1100'*s))))
    for x in xs:
        for j in range(1, 13):
            y, w = trace(x, j)
            z = x+6**j
            Y, W = trace(z, j)
            assert W == w and Y == y+3**(sum(w)+j)
    for x in [7, 703]:
        t = 7 if x == 7 else 81
        for j in [t, t+1, t+7]:
            y, w = trace(x+6**j, t)
            assert y >= 1 and coeff(w) < 1
