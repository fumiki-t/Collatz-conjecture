"""Small exact regressions for M53–56, independent of check_bounds.py."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def test_eight_positions():
    # Work modulo 3^8 directly, without the staged carry argument.
    hits = []
    for a, b, c, d in product(range(1, 7), *[range(-6, 7)]*3):
        value = 256*a + 192*b + 216*c + 243*d
        if value % 3**8 == 0:
            hits.append((a, b, c, d))
    # After exact pair cancellation the two isolated digits must vanish.
    assert hits == [(3, -4, 0, 0)]
    # Beyond the threshold the seventh slot contributes 729/4.
    assert 256*6 + 192 + 216 - 5*243 - 4*729//4 == 0


def test_rotation_intervals():
    for theta in [Q(415, 1000), Q(41504, 100000)]:
        for x in [0, 5*theta-2]:
            points = [x+i*theta for i in range(8)]
            assert list(map(int, points)) == [0, 0, 0, 1, 1, 2, 2, 2]
            for i in [2, 4, 6, 7]:
                assert points[i] % 1 >= 6*theta-2


def test_multiple_laps_and_convolution():
    # Synthetic exponent cycles. No assumption of integral orbits.
    for r, d, span in [(306, 127, 9), (453, 188, 9), (15601, 6475, 120)]:
        assert gcd(r, d) == 1
        assert Q(415, 1000) < Q(d, r) < Q(41504, 100000)
        p = 2*r-d
        width = 6*d-2*r-span-1
        for g in (1, 2, 3):
            q = r*g
            residues = [(p*i) % r for i in range(q)]
            flags = [int(span < s <= width and (i+i//r)%3 != 0)
                     for i, s in enumerate(residues)]
            def exponent(i):
                return (i*p)//r - flags[i % q]
            # Use repeated coefficients, signed and total zero.
            terms = [(s, (s*pow(p, -1, r)) % r, c)
                     for s, c in [(0, 2), (1, -3), (span, 1)]]
            mean = [sum(2-flags[(s*pow(p, -1, r))%r+j*r] for j in range(g))
                    for s in range(r)]
            actual = [0]*r
            for t in range(1, q+1):
                e = (-p*t+span) % r - span
                k = (-p*t-e)//r
                for s,j,c in terms:
                    delta = exponent(j-t)-exponent(j)-k
                    assert delta in (-1, 0)
                    actual[e] += c*(2+delta)
            def f(i):
                return g if i < 0 else 2*g if i >= r else mean[i]
            prev = 0
            for e in range(-span, r-span):
                assert actual[e] == sum(c*f(s+e) for s,j,c in terms)
                assert actual[e]-prev == sum(c*(f(s+e)-f(s+e-1)) for s,j,c in terms)
                prev = actual[e]
            assert prev == 0


def test_constants():
    assert 14**500 < 5**500 * 2**743
    assert Q(486, 1000)+Q(1, 20000)+Q(1, 256) < Q(49, 100)
    assert Q(101, 100)**250 > 2
    assert 720*(Q(84, 1000)+Q(1, 2**35)) < 64
    assert 3**23 < 3*2**35 <= 3**24
    assert 480000*2**16 < 2**35 and 480000*2**17 < 3**23


def test_independent_farey_brackets():
    # Floor each term independently. ln(2)=ln(4/3)+ln(3/2).
    scale = 1 << 4608
    terms = 1050
    def log_pair(z):
        low = sum(2*scale//((2*i+1)*z**(2*i+1)) for i in range(terms))
        assert 3*scale < z**(2*terms+1)
        return low, low+terms+1
    a, b = log_pair(7)
    c, d = log_pair(5)
    lo, hi = Q(a+2*c, a+c+terms+1), Q(b+2*d, a+c)
    assert Q(158496, 100000) < lo < hi < Q(158497, 100000)
    # Consecutive Farey neighbours bracket every possible real alpha.
    # At denominator < limit the upper neighbour is the closest from above.
    l, u, h, v = 1, 1, 2, 1
    for i in range(16, 2048):
        while u+v < 2**(i+1):
            if (l+h)*lo.denominator < lo.numerator*(u+v):
                l, u = l+h, u+v
            else:
                assert (l+h)*hi.denominator > hi.numerator*(u+v)
                h, v = l+h, u+v
        assert h*u-l*v == 1
        gap = Q(h, v)-hi
        assert gap > min(Q(1, 2**36), Q(1024**6, 2**(6*i+1)))
