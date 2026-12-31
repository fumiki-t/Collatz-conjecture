"""Finite identities in M689–691; no evaluation of a logarithm bound."""
from collections import Counter
from fractions import Fraction
from itertools import product


def floor_alpha(t):
    return (3**t).bit_length()-1


def free(t):
    return t >= 1 and floor_alpha(t)-floor_alpha(t-1) == 2


def center(a, m):
    return (a+m//2) % m-m//2


def test_terminal_average_and_subgroup():
    # Fourier expansion with integral weights (6 + e(x) + e(-x))/8.
    for n in range(12, 45):
        depth = [(j, floor_alpha(n)-floor_alpha(n-j)+6)
                 for j in range(1, 8) if free(n-j)]
        q = 2**depth[-1][1]
        assert pow(3, q//4, q) == 1 and pow(3, q//8, q) != 1
        for h in (1, 2, 3, 6, 256, 1024, q):
            freq = Counter({0: 1})
            for j, d in depth:
                assert (pow(3, -n, q)*3**(j-1)-pow(3, -(n-j)-1, 2**d)) % (2**d) == 0
                f = h*3**(j-1)*(q >> d)
                nxt = Counter()
                for a, w in freq.items():
                    nxt[a] += 6*w
                    nxt[(a+f) % q] += w
                    nxt[(a-f) % q] += w
                freq = nxt
            expected = Fraction(3, 4)**sum(h % (2**d) != 0 for _, d in depth)
            assert sum(freq.values()) == 8**len(depth)
            assert Fraction(freq[0], 8**len(depth)) == expected


def test_no_mark_intervals():
    # For D=alpha-1, gaps are at most two and A_u-A_t <= 4.
    exact = 0
    for n, h in product(range(50, 185), (1, 2, 3, 6, 17)):
        prev = None
        for t in range(1, n//2):
            if not free(t):
                continue
            modulus = 2**(floor_alpha(n)-floor_alpha(t)+6)
            z = center(h*pow(3, -t-1, modulus), modulus)
            assert z and (3**(t+1)*z-h) % modulus == 0
            if 32*abs(z) >= modulus:
                prev = None
                continue
            if prev:
                s, a = prev
                assert 1 <= t-s <= 2 and a == 3**(t-s)*z
                assert (a*3**(s+1)) % 3**(t+1) == 0
                exact += 1
            prev = t, z
    assert exact > 0


def test_endpoints_when_freezing_bits():
    # Enumerate only one end at a time. Check the prescribed transitions
    # using integer iterations, independently of the Fourier expansion.
    for n in (13, 17):
        for end in (0, 1):
            active = [t for t in range(1, n) if free(t) and int(2*t>n) == end]
            period = 2**(floor_alpha(n)+5)
            observed = set()
            for digits in product((0, 1), repeat=len(active)):
                b = [int(free(t) and t < n) for t in range(n+1)]
                for t, e in zip(active, digits):
                    b[t] = e
                powers = [floor_alpha(t)-bit for t, bit in enumerate(b)]
                c = sum(3**(n-1-i)*2**powers[i] for i in range(n))
                x = (5*2**powers[-1]-c)*pow(3, -n, period) % period
                assert x and x not in observed
                observed.add(x)
                for left, right in zip(powers, powers[1:]):
                    d = right-left
                    assert (3*x+1) % (1 << (d+1)) == 1 << d
                    x = (3*x+1) >> d
                assert x % 32 == 5
            assert len(observed) == 2**len(active)
