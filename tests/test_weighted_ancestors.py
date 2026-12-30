"""M324 finite checks on both leaf laws and exact binomial differences."""

from collections import Counter
from math import comb, perm


def inverse(y, d):
    """Compute 2^d times A_d, A_d^*, and the signed unscaled correction."""
    ternary = Counter()
    weighted = Counter()
    units = Counter()
    correction = Counter()
    layer = [(y, 0, 0)]
    for _ in range(d):
        nxt = []
        for v, j, c in layer:
            nxt.append((2*v, j, 2*c))
            if v % 3 == 2:
                nxt.append(((2*v-1)//3, j+1, 2*c+3**j))
        layer = nxt
    for x, j, c in layer:
        # Direct trajectory recovers the starting point and the odd count.
        v, q = x, 0
        for _ in range(d):
            q += v % 2
            v = (3*v+1)//2 if v % 2 else v//2
        assert (v, q) == (y, j)
        assert x * 3**j == 2**d*y-c
        ternary[j] += 3**j*(1-3*int((2**d*y-c) % 3**(j+1) == 0))
        weighted[j] += 3**j
        units[j] += 3**j * int(x % 3 != 0)
        correction[j] += 3**j * (3*int(x % 3 == 2)-1)
    for j in range(d+1):
        assert 3*units[j]-2*weighted[j] == ternary[j]
    return weighted, units, correction


def tree_checks():
    count = 0
    for y in range(1, 101):
        rows = [inverse(y, d) for d in range(16)]
        for d in range(15):
            row, units, corr = rows[d]
            nxt = rows[d+1][0]
            for k in range(d+2):
                assert nxt[k] - row[k] - row[k-1] == corr[k-1]
            # The non-unit terminal condition is tested via the extra ternary digit.
            disallowed = Counter()
            for k in range(d+1):
                if row[k]:
                    assert 0 <= units[k] <= row[k]
                    disallowed[k] = row[k] - units[k]
            if y % 3 == 0:
                assert row == Counter({0: 1}) and not any(units.values())
            if d == 0:
                assert disallowed[0] == int(y % 3 == 0)
            count += 1
    return count


def binomial_checks():
    count = 0
    for d in range(41):
        for r in range(d+1):
            for j in range(r+1):
                delta = []
                positive = []
                weights = []
                for k in range(d+1):
                    short = 2**r*comb(d-r, k-j) if k >= j else 0
                    long = comb(d, k)
                    delta.append(short-long)
                    w_num = 2**r * perm(k, j) * perm(d-k, r-j)
                    assert short * perm(d, r) == w_num * long
                    weights.append(w_num)
                    if w_num > perm(d, r):
                        positive.append(k)
                if positive:
                    assert positive == list(range(positive[0], positive[-1]+1))
                assert sum(map(abs, delta)) == 2*sum(delta[k] for k in positive)
                for k in range(d):
                    if weights[k] and weights[k+1]:
                        u, v = weights[k+1]-weights[k], j*(d+1)-r*(k+1)
                        assert (u > 0)-(u < 0) == (v > 0)-(v < 0)
                count += 1
    return count


if __name__ == "__main__":
    print("M324 tree and recursion checks", tree_checks())
    print("M324 exact binomial differences", binomial_checks())
    print("Finite checks only. proves_collatz=false")


def test_fixed_root_identities():
    assert tree_checks() == 1500
    assert binomial_checks() == 12341
