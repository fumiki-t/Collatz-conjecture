"""M741–746. Finite algebra and strip checks. No asymptotic certification."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def det(rows):
    if not rows:
        return 1
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i*c*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, c in enumerate(rows[0]) if c)


def test_powers_and_divisibility():
    # X^2-aX+b with non-square discriminant, evaluated in its quadratic ring.
    for a, b in [(1, -1), (3, 1), (1, 2)]:
        t, u = 2, a
        for m in range(2, 24):
            t, u = u, a*u-b*t
            if m in (2, 3, 5, 7, 11, 13, 17, 19, 23):
                assert (u-a) % m == (b**m-b) % m == 0
                A, B = a-u, b**m-b
                norm = A*A*b+A*B*a+B*B
                assert norm and norm % (m*m) == 0


def test_shift_minor_row_replacement():
    # Minimal recurrence for the periodic binary sequence 10011.
    bits = [1, 0, 0, 1, 1]*5
    r = 5
    base = [bits[i:i+r] for i in range(r)]
    den = det(base)
    assert den
    for d in range(r):
        other = [bits[d+i:d+i+r] for i in range(r)]
        for k in range(1, r+1):
            for first in combinations(range(r), k):
                for second in combinations(range(r), k):
                    rep = base.copy()
                    for i, j in zip(first, second):
                        rep[j] = other[i]
                    sub = [[int((i+d) % r == j) for j in second] for i in first]
                    assert abs(det(rep)) == abs(den*det(sub))


def lift(v):
    power, const = 1, 0
    for i in v[:-1]:
        power *= 3
        const = 3*const+(1 << i)
    mod = 2 << v[-1]
    y = [mod+(((mod >> 1)-const)*pow(power, -1, mod) % mod)]
    for a, b in zip(v, v[1:]):
        z = 3*y[-1]+1
        assert (z & -z) == 1 << (b-a)
        y.append(z >> (b-a))
    return y


def test_integer_seam_recurrence_and_hankel():
    count = 0
    for a, q in [(3, 2), (8, 5), (19, 12)]:
        A = F(3**q, 2**a)
        for seq in product((0, 1), repeat=8):
            # b=q*w0 gives V0=0 even if the first seam is on the high side.
            d = [seq[0]+(a*i)//q for i in range(7*q+1)]
            v = [x-(seq[i//q] if i % q == 0 else 0) for i, x in enumerate(d)]
            if any(x >= y for x, y in zip(v, v[1:])):
                continue
            y = lift(v)
            C = sum(F(3**(q-1-i), 2**(d[q]-d[i])) for i in range(q))
            ys = [y[i*q] << (1-bit) for i, bit in enumerate(seq)]
            z = [3*x-bit for x, bit in zip(ys, seq)]
            for j in range(7):
                assert ys[j+1] == A*z[j]/3+2*C
                assert z[j+1] == A*z[j]+6*C-seq[j+1]
                assert (z[j]-z[0]) % 2**a == 0
            h = [z[i:i+4] for i in range(4)]
            c = det(h)
            assert c % 2**(3*a) == 0
            for j in (3, 2, 1):
                h[j] = [x-A*w for x, w in zip(h[j], h[j-1])]
                assert all(6*C-u in (0, 1) for u in h[j])
            assert det(h) == c
            count += 1
    assert count > 500


def test_multiplicity_and_stride_difference():
    for d in range(1, 12):
        f = [prod(t-i for i in range(d)) for t in range(121)]
        for stride in [1, 2, 5, 10]:
            data = f
            for _ in range(d):
                data = [u-v for u, v in zip(data[stride:], data)]
            assert set(data) == {stride**d*prod(range(1, d+1))}


def test_short_to_long_and_equality_trap():
    # Exact comparison at a rational tilt a/q below log2(3).
    n = 11
    trap = 0
    admissible = 0
    for a, q in [(3, 2), (19, 12), (11, 7)]:
        assert gcd(a, q) == 1 and 2**a < 3**q
        for word in product((1, 2), repeat=n):
            v = [sum(word[:i]) for i in range(n+1)]
            y = lift(v)
            score = [a*i-q*b for i, b in enumerate(v)]
            short = [(j-i, score[j]-score[i]) for j in range(1, n+1)
                     for i in range(max(0, j-q), j)]
            if max(z for _, z in short) > q:
                continue
            full = max(score[j]-score[i] for i in range(n)
                       for j in range(i+1, n+1))
            if any(t == q and z == q for t, z in short):
                trap += full > q
            else:
                admissible += 1
                assert full <= q
            for i in range(n):
                j = i+q
                if j <= n and score[j]-score[i] == q:
                    assert (y[j] << a) > 2*3**q*y[i]
    assert admissible > 100 and trap > 0
