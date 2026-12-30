"""Finite checks of M361–M364. No asymptotic statement is verified by these tests."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def val2(x):
    n, d = abs(x.numerator), x.denominator
    assert n
    return (n & -n).bit_length() - (d & -d).bit_length()


def word(x, length, w=1):
    """The integral map giving the parity of x/w for odd w."""
    states, bits = [x], []
    for _ in range(length):
        bit = x % 2
        bits.append(bit)
        x = (3**bit * x + w * bit) // 2
        states.append(x)
    return tuple(bits), states


def affine(bits):
    z = q = 0
    for j, bit in enumerate(bits):
        z = z * 3**bit + bit * 2**j
        q += bit
    return q, z


def test_local_coefficient_and_lag():
    # Synthetic endpoint divisibilities, with both signs and nontrivial w.
    # These need not arise from collisions at the proof's very large scales.
    n, t, b, r = 10, 2, 8, 2
    cases, lags, negative = 0, set(), 0
    residues, centered, offsets, pref = {}, {}, {}, {}
    for s, w in [(1, 1), (3, 5), (-5, 3), (7, 1)]:
        a0 = 29
        d = (s * pow(w, -1, 2**(n+32))) % 2**(n+32)
        for i in range(2**n):
            bits, xs = word(w*a0 + s*i, n + 32, w)
            assert bits == word(a0 + d*i, n + 32)[0]
            negative += xs[0] < 0
            qt, ct = affine(bits[:t])
            qb, cb = affine(bits[:b])
            qn, _ = affine(bits[:n])
            tail_q, tail_c = affine(bits[b:n])
            assert tail_q == qn - qb
            key = s, w, bits[:t], bits[b:n], qb
            U = 3**(qb+1) * 5
            v = (s * U * pow(w, -1, 2**(n-t))) % 2**(n-t)
            if s * U == w * v:
                v += 2**(n-t)
            common = gcd(U, v)
            U, v = U//common, v//common
            if 3**r * U % 3**qb:
                continue
            a = 3**r * U // 3**qb
            m = 3**r * (s * U - w * v) // 2**(n-t)
            assert m * 2**(n-t) == 3**r * (s*U-w*v)
            z = Q(a * xs[b], 2**(n-b)) - Q(m * xs[t], s * 3**qt)
            assert residues.setdefault(key, z % 1) == z % 1
            variance = Q(3**r * w * v * i, 2**n)
            variance += Q(w*3**r*U, 3) * sum(
                Q(2**j * bits[j], 2**n * 3**sum(bits[:j]))
                for j in range(t, b))
            assert centered.setdefault(key, z - variance) == z - variance
            A = Q(m * 3**tail_q, s * a * 3**qt)
            assert A == (1 - Q(w*v, s*U)) * Q(3**(qn-qt), 2**(n-t))
            B = Q(3**tail_q, a*w)*z + Q(tail_c, 2**(n-b))
            assert xs[n] == A * xs[t] + w * B
            e = val2(A)
            assert 0 <= e < 32 and e == val2(s*U-w*v) - (n-t)
            assert B.denominator % 2
            key2 = key, z
            assert pref.setdefault(key2, bits[n:n+e]) == bits[n:n+e]
            assert word(B.numerator, e, B.denominator)[0] == bits[n:n+e]
            f, c = affine(bits[n:n+e])
            slope = A * Q(3**f, 2**e)
            assert val2(slope) == 0
            intercept = (3**f * B + c) / 2**e
            assert offsets.setdefault(key2, intercept) == intercept
            assert xs[n+e] == slope * xs[t] + w * intercept
            lags.add(e)
            cases += 1
    assert cases > 3000 and negative > 500 and max(lags) > 1
    assert len(residues) < len(offsets) < cases


def test_records_and_endpoint_ratios():
    # Actual pairs of equal records, using small windows only.
    n, r, t, length = 12, 6, 2, 4
    seen = 0
    for s, w in [(1, 1), (3, 5), (-5, 3), (7, 1)]:
        d = s * pow(w, -1, 2**(n+r)) % 2**(n+r)
        for qt, j1, j2 in product(range(t+1), range(3), range(3)):
            table = {}
            for h in range(-2**(r-3), 2**(r-3)+1):
                zs = []
                for i, qi in [(t,qt), (t+2,qt+j1), (t+4,qt+j1+j2)]:
                    size = 2**(n+r-i)
                    z = h * pow(d*3**(qi+1), -1, size) % size
                    zs.append(z - size if 2*z >= size else z)
                rec = tuple(Q(3**j*zs[k+1]-zs[k],2**(n+r-t-2*k-2))
                            for k, j in enumerate([j1,j2]))
                assert all(u.denominator == 1 for u in rec)
                if rec in table:
                    old_h, prev = table[rec]
                    v0 = h - old_h
                    z0 = zs[0] - prev[0]
                    assert z0 == 3**(j1+j2) * (zs[2] - prev[2])
                    F = Q(3**(qt+1) * z0, v0)
                    assert F.numerator % 2 and F.denominator % 2
                    if s*F != w:
                        assert val2(s*F-w) >= n-t
                    assert (3**r * F.numerator) % 3**(qt+j1+j2) == 0
                    seen += 1
                table[rec] = h, zs
    assert seen > 100


def test_short_window_orientation():
    # The pair changes in the 3-adic uniqueness argument.
    for bits in product((0, 1), repeat=8):
        for mask in [0, 1, 16, 137, 240]:
            out = tuple(u ^ ((mask >> j) & 1) for j, u in enumerate(bits))
            p, c = affine(bits)
            q, d = affine(out)
            for j in range(0, 8, 2):
                if bits[j] == bits[j+1] or (mask >> j) & 3:
                    continue
                inp2 = bits[:j] + bits[j:j+2][::-1] + bits[j+2:]
                out2 = out[:j] + out[j:j+2][::-1] + out[j+2:]
                _, c2 = affine(inp2)
                _, d2 = affine(out2)
                A = Q(5, 9)
                delta = sum(out[:j]) - sum(bits[:j])
                scale = Q(3)**(q-sum(out[:j+2]))
                lhs = d2-d - A * Q(3)**(q-p) * (c2-c)
                rhs = (bits[j]-bits[j+1]) * 2**j * scale * (1 - A*Q(3)**delta)
                assert lhs == rhs != 0


def test_constants_with_rational_bounds():
    # Bounds per r, using r >= 2^13 log(2n) and D <= (r+1)/2^16.
    inv_r = Q(1, 2**13)
    d_max = (1+inv_r)/2**16
    assert Q(3*101, 8) + 4 < 50
    assert Q(200, 2**19) / Q(7,10) > 10*d_max + 3*inv_r
    assert Q(15*158,100) > 19 + 3*inv_r
    assert Q(15*158,100) > 2*8 + 3 + 3*inv_r
    assert Q(1,512) > 10*d_max
    for h, delta in [(2**28-2**19, Q(1,16)), (2**47-2**19, Q(1,1024))]:
        assert d_max + Q(1,256) + 2**19 < delta*h/20
        assert 2*(delta/5)**2*h > 30 + 10*d_max + 5*inv_r
    assert 2*(2**16*(2**28+2**9) + 2**19) + 2**20 + 8 < Q(27,100)*(2**47-2**19)
    assert Q(27,100) + Q(8,5)*(Q(1,4)+Q(1,1024)) < Q(7,10)
    assert Q(6,100)*Q(35,100)**68 < Q(1,2**100)
    assert 8*2**101 * (16*2**101)**68 < 2**8000
    assert 80000 < 2**(100-69)


if __name__ == "__main__":
    test_local_coefficient_and_lag()
    test_records_and_endpoint_ratios()
    test_short_window_orientation()
    test_constants_with_rational_bounds()
    print("4 finite checks passed")
