"""Exact finite checks for M406–410. These do not certify any asymptotic claim."""
from collections import Counter
from fractions import Fraction
from math import comb


def meeting_words(s, j):
    """Write both strings in chronological order, then restore column order."""
    assert s >= 1 and j >= 0
    left, right = [], []

    def add(a, b):
        left.append(a)
        right.append(b)

    def reduce_even(k):
        while not k & 1:
            add(0, 0)
            k //= 2
        return k

    if j == 0:
        add(1, 1)
        j = (3**s - 1) // 2
    while s:
        j = reduce_even(j)
        add(0, 1)
        s -= 1
        j = (j + 3**s) // 2
    j = reduce_even(j)
    add(0, 1)
    left, right = right, left
    k = (3*j+1)//2
    while True:
        k = reduce_even(k)
        add(0, 1)
        k = (k-1)//2
        if k == 0:
            return tuple(right), tuple(left)
        k = reduce_even(k)
        add(1, 0)
        k = (3*k+1)//2


def coefficients(word):
    """Recover the affine numerator from odd positions, independently of the construction."""
    odds = [i for i, odd in enumerate(word) if odd]
    return 3**len(odds), sum((1 << i)*3**q for q, i in enumerate(reversed(odds)))


def valid(s, j, u, v):
    a, c = coefficients(u)
    b, d = coefficients(v)
    return len(u) == len(v) and b == 3**s*a and c == d + a*j


def test_meeting_identity_and_adversarial_lengths():
    samples = [(s, j) for s in range(1, 13) for j in range(1025)]
    for m in range(1, 31):
        for j in (2**m-1, 8**m-5, int('110111'*m, 2),
                  int('11101'*m+'1100'*(31-m), 2)):
            samples.append((m, j))
    for s, j in samples:
        u, v = meeting_words(s, j)
        assert valid(s, j, u, v)
        assert not valid(s, j+1, u, v)
        assert not valid(s, j, (1-u[0],)+u[1:], v)
        assert not valid(s, j, u, v[:-1])


def test_measure_preserving_branches():
    # Discretize the real interval into thirds and the ternary coordinate mod 3^d.
    for a in (0, 1, 4, 13):
        for depth in range(1, 7):
            q = 3**depth
            images = set()
            for z in range(q):
                i = 2*a + (-(z+2*a)) % 3
                images.add((i-2*a, ((z+i)//3) % (q//3)))
            assert images == {(i, r) for i in range(3) for r in range(q//3)}


def test_folded_phase_and_uniform_window():
    # y=T^k x; j(y)-j(x)=k along any nonperiodic segment.
    for x in range(1, 513):
        y, odds, constant = x, 0, 0
        for k in range(1, 25):
            odd = y % 2
            odds += odd
            constant = (1+2*odd)*constant + odd*2**(k-1)
            y = ((1+2*odd)*y+odd)//2
            h = Fraction(y) - Fraction(constant, 2**k)
            assert h*2**k == 3**odds*x
            # Folding log(H)+j(y) is exactly folding log(x)+j(x).
            def fold(q):
                while q >= 3:
                    q /= 3
                return q
            assert fold(h*2**k) == fold(Fraction(x))
    for m in range(1, 7):
        X = 1 << m
        for b in (Fraction(5, 4), Fraction(2), Fraction(3), Fraction(5)):
            for x in range(X, 6*X):
                assert (Fraction(x, X)/((b-1)*x)) == 1/((b-1)*X)


def test_binomial_shift_inequality():
    for n in range(1, 29):
        for h in range(1, 9):
            for l in range(h+1):
                err = sum(abs((comb(n,j) if 0 <= j <= n else 0)*2**h
                              - comb(n+h,j+l)) for j in range(-l,n+h-l+1))
                bound = 2*comb(n,n//2)*sum(comb(h,i)*abs(i-l) for i in range(h+1))
                assert err <= bound


def test_adjacent_total_variation_and_composition():
    def step(x):
        return (3*x+1)//2 if x & 1 else x//2
    for m in range(3, 12):
        X = 1 << m
        for b in (2, 3):
            endpoints = []
            for x in range(X, b*X):
                for _ in range(6*m):
                    x = step(x)
                endpoints.append(x)
            left = Counter(endpoints)
            right = Counter(map(step, endpoints))
            tv = sum(abs(left[y] - right[y]) for y in left.keys() | right.keys())
            assert tv == 2*((b-1)*X - sum((left & right).values()))
            assert sum(right.values()) == (b-1)*X
