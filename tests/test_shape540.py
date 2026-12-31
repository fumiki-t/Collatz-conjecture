"""M540. Finite calculation only, using unbounded integers and rationals."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def count_prefixes(h, n, r, limit):
    """Count completed n-tuples by time, checking legality to depth h."""
    assert 0 < h <= n and 0 <= r < 3**h
    states = {(0, r): 1}
    finished = Counter()
    bounds = [3**(j+1) for j in range(n)]
    mod = [3**max(h-j, 0) for j in range(n)]
    for t in range(1, limit+1):
        new = {}
        for (j, v), count in states.items():
            a = (2*v) % mod[j]
            key = (j, a)
            new[key] = new.get(key, 0) + count
            if (1 << t) <= bounds[j] or (j < h and a % 3 != 1):
                continue
            if j+1 == n:
                finished[t] += count
            else:
                key = (j+1, a//3)
                new[key] = new.get(key, 0) + count
        states = new
    return finished


def test_small_prefixes_against_direct_enumeration():
    for n in range(1, 6):
        for h in range(1, n+1):
            direct = Counter()
            for t in range(n, 13):
                for cuts in combinations(range(1, t), n-1):
                    s = (0,) + cuts + (t,)
                    if any(2**s[j] <= 3**j for j in range(1, n+1)):
                        continue
                    # Determine the unique legal residue by working backwards.
                    r = 0
                    for j in range(h, 0, -1):
                        modulus = 3**(h-j+1)
                        r = (3*r+1)*pow(2, s[j-1]-s[j], modulus) % modulus
                    direct[r, t] += 1
            for r in range(3**h):
                actual = count_prefixes(h, n, r, 12)
                assert all(actual[t] == direct[r, t] for t in range(1, 13))


def test_positive_component_certificate():
    h, n, r, limit = 13, 16, 793853, 140
    assert 2**19 < 3**12 and 3**5 < 2**8
    for j in range(1, n+1):
        assert 99*2**((3**j).bit_length()) > 100*3**j
    counts = count_prefixes(h, n, r, limit)
    bound = Fraction()
    for t, b in counts.items():
        loss = Fraction(100*3**n, 99*2**t) * (
            max(0, 2*n-t) + Fraction(8, 3)*(t-Fraction(19*n, 12)+Fraction(3, 5))
        )
        bound += Fraction(3**h*b, 2**t)*(2*n-t-loss)
    tail = 3**h*Fraction(5, 2)**n*Fraction(limit+100, 2**(limit//2))
    assert Fraction(76674, 10**6) < bound < Fraction(76675, 10**6)
    assert tail < Fraction(1, 10**6)
    assert bound-tail > Fraction(3, 40)
    assert Fraction(3, 40*100*3**h) > Fraction(4, 10**10)


if __name__ == "__main__":
    test_small_prefixes_against_direct_enumeration()
    test_positive_component_certificate()
