"""Finite checks for M345. No certification of probability estimates."""

from fractions import Fraction as Q
from itertools import product


def valuation(x, p):
    if not x:
        raise ValueError("the valuation is only used for nonzero coefficients")
    if isinstance(x, Q):
        return valuation(x.numerator, p)-valuation(x.denominator, p)
    k = 0
    while not x % p:
        x //= p
        k += 1
    return k


def residue(x, modulus):
    return x.numerator*pow(x.denominator, -1, modulus) % modulus


def code(x, n):
    word = []
    for _ in range(n):
        bit = x % 2
        word.append(bit)
        x = ((1+2*bit)*x+bit)//2
    return tuple(word)


def affine(word):
    q, c = 0, 0
    for i, bit in enumerate(word):
        c = (1+2*bit)*c+bit*2**i
        q += bit
    return q, c


def start(word):
    q, c = affine(word)
    return -c*pow(3, -q, 2**len(word)) % 2**len(word)


def test_triangularity_and_sparse_offset():
    h, m = 8, 6
    mod, small = 2**h, 2**m
    inputs = [code(x, h) for x in range(mod)]
    assert [start(w) for w in inputs] == list(range(mod))
    for r in range(-4, 5):
        a = pow(3, r, small)+2*small
        for b in (0, 1, 19, 57, 254):
            flips = {}
            for x, w in enumerate(inputs):
                v = inputs[(a*x+b) % mod]
                p, q, total = 0, 0, 0
                for i, (bit, out) in enumerate(zip(w, v)):
                    key = (i, w[:i])
                    assert flips.setdefault(key, bit ^ out) == bit ^ out
                    if bit != out or q-p != -r:
                        total += 2**i*(bit*pow(3, r-p-bit, small)
                                       -out*pow(3, -q-out, small))
                    p += bit
                    q += out
                assert (total-b) % small == 0


def test_reconstruct_small_rational():
    h, length = 13, 6
    mod = 2**h
    # Vary nonempty subsets of mixed matched pairs in the prefix.
    pairs = [(1, 0), (0, 1), (1, 1), (0, 0)]
    count = 0
    for base in product(pairs, repeat=3):
        w = sum(base, ())+(0, 1, 0, 1, 1, 0, 1)
        for mask in range(2**length):
            v = tuple(bit ^ ((mask >> i) & 1) for i, bit in enumerate(w))
            usable = [i for i in range(0, length, 2)
                      if (mask >> i) % 4 == 0 and w[i] != w[i+1]]
            for k in range(1, 2**len(usable)):
                changed = [i for j, i in enumerate(usable) if k >> j & 1]
                t = changed[0]
                def swap(word):
                    out = list(word)
                    for i in changed:
                        out[i], out[i+1] = out[i+1], out[i]
                    return tuple(out)

                p, c = affine(w[:length])
                q, d = affine(v[:length])
                dc = affine(swap(w)[:length])[1]-c
                dd = affine(swap(v)[:length])[1]-d
                assert valuation(dc, 2) == valuation(dd, 2) == t
                a0 = Q(3)**(p-q)*Q(dd, dc)
                assert max(abs(a0.numerator), a0.denominator) <= 3**(2*length)
                dx = start(swap(w))-start(w)
                dy = start(swap(v))-start(v)
                assert valuation(dx, 2) == valuation(dy, 2) == t
                a = residue(Q(dy, dx), 2**(h-t))
                assert residue(a0, 2**(h-t)) == a
                b = (start(v)-a*start(w)) % mod
                assert (start(swap(v))-a*start(swap(w))-b) % mod == 0
                count += 1
    assert count > 1000


def test_orientation_injection_after_reduction():
    for a in (Q(5, 3), Q(7, 9), Q(-3), Q(1, 3), Q(1), Q(3), Q(19)):
        for moves in product((-1, 0, 1), repeat=3):
            w, v = (), ()
            for move in moves:
                w += (1, 0, int(move < 0), 0)
                v += (1, 0, int(move > 0), 0)
            w, v = w+(1, 0), v+(1, 0)
            p, q = sum(w), sum(v)
            slope = a*Q(3)**(q-p)

            def output(left, right):
                return affine(right)[1]-slope*affine(left)[1]

            groups = {True: [], False: []}
            for i in range(0, len(w), 4):
                current = a*Q(3)**(sum(v[:i])-sum(w[:i]))
                delta = 2**i*3**(q-sum(v[:i+2]))*(1-current)
                left = w[:i]+(0, 1)+w[i+2:]
                right = v[:i]+(0, 1)+v[i+2:]
                assert output(left, right)-output(w, v) == delta
                if current != 1:
                    groups[valuation(current, 3) == 0].append(delta)
            for group in groups.values():
                vals = [valuation(term, 3) for term in group]
                assert all(x > y for x, y in zip(vals, vals[1:]))
                sums = {sum(bit*term for bit, term in zip(bits, group))
                        for bits in product((0, 1), repeat=len(group))}
                assert len(sums) == 2**len(group)


if __name__ == "__main__":
    test_triangularity_and_sparse_offset()
    test_reconstruct_small_rational()
    test_orientation_injection_after_reduction()
    print("3 finite checks passed. proves_collatz=false")
