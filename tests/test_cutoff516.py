"""Exact comparisons for the finite transition used in M516–517."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def row(j, r, l):
    # Fair reverse words at a fixed total length. Compute the residues directly.
    counts = Counter()
    m = 3**l
    for parts in combinations(range(1, r), j-1):
        a = sum(3**i * pow(2, -v, m) for i, v in enumerate(parts + (r,)))
        counts[a % m] += F(m, 2**r)
    return counts


def test_one_step_before_forgetting_a_digit():
    tested = 0
    for j in (1, 2, 3):
        for l in range(j+1):
            for s in range(j+1, 10):
                new = row(j+1, s, l+1)
                old = {g: row(j, s-g, l) for g in range(1, s-j+1)}
                y_max = F(2**11 * 3**(j+1), 2**s)
                for y in range(1, min(2*3**(l+1), int(y_max)), 2):
                    coming = F(0)
                    for g, data in old.items():
                        x, rem = divmod((y << g)-1, 3)
                        if rem:
                            continue
                        x_max = F(2**11 * 3**j, 2**(s-g))
                        assert 0 < x < x_max and x % 2
                        coming += 2*data[x % 3**l]/x_max
                    assert coming == 2*new[y % 3**(l+1)]/y_max
                    tested += 1
    assert tested > 500


def test_centered_sign_on_joint_residues():
    for d in range(1, 8):
        for l in range(5):
            counts = Counter()
            for v in range(1, 2**(d+1)*3**l, 2):
                m = 3*v+1
                gap = (m & -m).bit_length()-1
                counts[v % 3**l] += 2*(gap == d)-(gap >= d)
            assert len(counts) == 3**l and not any(counts.values())
