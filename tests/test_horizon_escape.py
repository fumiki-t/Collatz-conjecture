"""M82–M90. Small exact regressions, no asymptotic inference."""
from fractions import Fraction as Q
from itertools import permutations, product


def shortcut(x):
    return (3*x+1)//2 if x % 2 else x//2


def bits(x, n):
    out = []
    for _ in range(n):
        out.append(x % 2)
        x = shortcut(x)
    return tuple(out)


def address(w):
    q = x = 0
    m = 2**len(w)
    for t, a in enumerate(w):
        if a:
            q += 1
            x -= pow(3, -q, m)*2**t
    return x % m


def residue_phase(h, q, l):
    modulus = 2**l
    z = (h*pow(3, -q-1, modulus)+modulus//2) % modulus-modulus//2
    return Q(z, modulus)


def test_words_extensions_and_orientation():
    for n in range(2, 12):
        for x in range(2**n):
            w = bits(x, n)
            assert x == address(w)
            for t in range(0, n-1, 2):
                if w[t:t+2] != (1, 0):
                    continue
                y = address(w[:t]+(0, 1)+w[t+2:])
                for h in (-7, 1, 4):
                    assert (Q(h*(x-y), 2**n)-residue_phase(h, sum(w[:t]), n-t)) % 1 == 0
            v = bits(x+2**n, n+3)
            assert v[:n] == w and address(v) == x+2**n
            assert sum(address(w+u) in range(2**n, 2**(n+1))
                       for u in product(range(2), repeat=3)) == 1


def val(x, p):
    assert x
    d = 0
    while not x % p:
        x //= p
        d += 1
    return d


def test_crossing_with_both_signs_and_even_frequencies():
    seen = set()
    for m in (12, 19, 28, 45):
        for h in (-13, -8, -1, 1, 4, 9):
            for q in range(1, 20):
                c = residue_phase(h, q, m)
                z = int(c*2**m)
                d = val(z, 3)
                z0 = z//3**d
                for t in range(2, min(10, m), 2):
                    for r in range(t+1):
                        k = max(0, r-d)
                        real = c*Q(2**t, 3**r)
                        u = 0 if not k else (z0*pow(2, t-m, 3**k)) % 3**k
                        assert (real-Q(u, 3**k)-residue_phase(h, q+r, m-t)) % 1 == 0
                        if k and d:
                            seen.add((z > 0, abs(real) >= 1, h % 2))
    assert len(seen) == 8


def test_geometric_clock_and_units():
    for a in range(1, 8):
        m = 2*3**(a-1)
        units = {pow(2, j, 3**a) for j in range(m)}
        assert units == {i for i in range(3**a) if i % 3}
        for k in range(2, a+1):
            for z in range(1, 3**(k-1), 3):
                for j in (1, 4, 15):
                    vals = [Q((2**j*(z+t*3**(k-1))) % 3**k, 3**k) for t in range(3)]
                    assert max(min(v, 1-v) for v in vals) >= Q(1, 4)


def test_first_hit_reversal_and_overshoot():
    for w in product(range(2), repeat=12):
        for scale in (2, 5, 16):
            clock = [Q(2**j, 3**sum(w[:j])) for j in range(0, len(w)+1, 2)]
            first = next((j for j, x in enumerate(clock) if x >= scale), None)
            if first is not None:
                assert scale <= clock[first] < 4*scale
                assert all(clock[first]/x > 1 for x in clock[:first])
                r = sum(w[:2*first])
                assert len([t for t in range(0, 14, 2)
                            if scale <= Q(2**t, 3**r) < 4*scale]) == 1


def test_fixed_weight_image_width():
    for n in range(3, 11):
        for a in (1, 2**n-3, 10**51+7):
            spans = {}
            for x in range(a, a+2**n):
                y = x
                q = 0
                for _ in range(n+2):
                    q += y % 2
                    y = shortcut(y)
                spans.setdefault(q, []).append(y)
            for q, row in spans.items():
                assert (max(row)-min(row))*2**(n+2) <= 3**q*(2**n-1)+3**(n+2)-2**(n+2)


def affine(w):
    a, b = 1, 0
    for i, bit in enumerate(w):
        if bit:
            a *= 3
            b = 3*b + 2**i
    return a, b, 2**len(w)


def shadow(p):
    a, b, d = affine(p)
    return Q(b, d-a)


def step_rational(y):
    assert y.denominator % 2
    return (3*y+1)/2 if y.numerator % 2 else y/2


def test_shadow_rotation_and_gap_valuation():
    for n in range(1, 6):
        for p in product(range(2), repeat=n):
            y = shadow(p)
            for j in range(12):
                assert y == shadow(p[j % n:]+p[:j % n])
                assert y.numerator % 2 == p[j % n]
                y = step_rational(y)
            for length in range(6):
                for w in product(range(2), repeat=length):
                    a, b, d = affine(w)
                    z = (a*y+b)/d
                    if z.denominator % 2:
                        v = y
                        for bit in w:
                            assert v.numerator % 2 == bit
                            v = step_rational(v)
                        assert v == z
                    else:
                        assert val((a*y+b).numerator, 2) < length


def test_gap_telescope_and_zero_terms():
    groups = [("11101", "1100"), ("1", "0"), ("110", "111"), ("10", "10")]
    skipped = 0
    for left, right in groups:
        for gap in ("", "0", "01", "1101"):
            p, r, g = [tuple(map(int, s)) for s in (left, right, gap)]
            w = p*3+g+r*3
            x = address(w)+2**len(w)
            y = x
            for bit in w:
                assert bit == y % 2
                y = shortcut(y)
            a, b, d = affine(g)
            z0 = 3**sum(w)*(x-shadow(p))
            z1 = 2**(3*len(p))*3**(3*sum(r))*(a*shadow(p)+b-d*shadow(r))
            assert z0+z1 == 2**len(w)*(y-shadow(r))
            if z1:
                assert val(z1.numerator, 2) >= 3*len(p)
            else:
                skipped += 1
    assert skipped > 0


def test_separated_valuations():
    for m in range(2, 7):
        mat = [[(j+1)*(2*m)**i for j in range(m)] for i in range(m)]
        costs = []
        for perm in permutations(range(m)):
            costs.append(sum(mat[i][j] for i, j in enumerate(perm)))
        assert costs.count(min(costs)) == 1
        assert min(costs) == sum((m-i)*(2*m)**i for i in range(m))


def test_adversarial_inputs():
    samples = [2**m-1 for m in range(2, 40)]+[8**m-5 for m in range(1, 20)]
    words = ['11101'*r+'1100'*s for r, s in product(range(1, 6), repeat=2)]
    words += [''.join(ps) for ps in product(('110', '111'), repeat=6)]
    for s in words:
        w = tuple(map(int, s))
        x = address(w)+2**len(w)
        assert bits(x, len(w)) == w
        samples.append(x)
    for x in samples:
        y = x
        w = bits(x, 128)
        for bit in w:
            y = shortcut(y)
        assert y+1 <= (x+1)*Q(3, 2)**128*Q(4, 9)**w.count(0)


def test_mark_can_immediately_disappear():
    assert residue_phase(1, 254, 12) == Q(1027, 4096)
    assert residue_phase(1, 255, 10) == Q(1, 1024)


def test_independent_boundary_decoding():
    # Compute the full finite census in two ways, including translations.
    for n in (6, 8, 10):
        for offset in (1, 2**n+121, 3**25):
            direct = {}
            lifted = {}
            for x in range(offset, offset+2**n):
                w = bits(x, n+3)
                key = (w[:2], w[n-2:n], sum(w[:n]), w[n:])
                direct[key] = direct.get(key, 0)+1
            for u in product((0, 1), repeat=n+3):
                if (address(u)-offset) % 2**(n+3) < 2**n:
                    key = (u[:2], u[n-2:n], sum(u[:n]), u[n:])
                    lifted[key] = lifted.get(key, 0)+1
            assert direct == lifted


def test_fixed_boundaries_census():
    from itertools import combinations
    for n, q, expected in (
        (12, 8, [4, 5, 3, 3, 4, 1, 4, 4]),
        (16, 10, [64, 60, 62, 61, 65, 61, 64, 58]),
        (20, 13, [544, 553, 520, 555, 554, 547, 548, 547]),
    ):
        row = [0]*8
        for pos in combinations(range(2, n-2), q-2):
            w = tuple(int(i in (*pos, 0, n-1)) for i in range(n))
            # Construct the starting point from a single affine constant.
            a, b, d = affine(w)
            x = d+((-b*pow(a, -1, d)) % d)
            v = bits(x, n+3)
            assert v[:n] == w
            row[4*v[-3]+2*v[-2]+v[-1]] += 1
        assert row == expected
