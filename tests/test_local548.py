"""Finite identities for first-exit profiles. No sampling or floats."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def form(w):
    q, c, m = 0, 0, F(1)
    cuts = []
    for i, b in enumerate(w):
        if b:
            c = 3*c+(1 << i)
            q += 1
        cuts.append((1 << (i+1), 3**q, c))
        m = max(m, F(3**q, 1 << (i+1)))
    return q, c, m, cuts


def test_prefix_progression_and_exact_floor():
    for h in range(1, 9):
        for w in product((0, 1), repeat=h):
            q, c, _, cuts = form(w)
            a, b = 1 << h, 3**q
            r = (-c*pow(b, -1, a)) % a
            r1 = (b*r+c)//a % b
            for y in (11, 43, 193):
                edge = min([2*y]+[(2*y*s-u+v-1)//v for s, v, u in cuts])
                left = set()
                for x in range(y+(r-y)%a, 2*y, a):
                    z, top = x, x
                    for bit in w:
                        assert z % 2 == bit
                        z = step(z)
                        top = max(z, top)
                    if top < 2*y:
                        left.add(z)
                lo = (b*y+c+a-1)//a
                hi = (b*edge+c+a-1)//a
                assert left == set(range(lo+(r1-lo)%b, hi, b))
                assert F(b, a)/b == F(1, 2**h)


def test_ladder_and_first_step_identities():
    # For all complex beta at once, compare coefficients of powers u**beta.
    for n in range(1, 12):
        lhs = Counter()
        for w in product((0, 1), repeat=n):
            _, _, m, cuts = form(w)
            if m < 2:
                lhs[2/m] += 1
                lhs[1] -= 1
            for j, (s, u, _) in enumerate(cuts, 1):
                if u > s:
                    assert m == F(u, s)*form(w[j:])[2]
                    break
            else:
                assert m == 1
        # 2 E M_n^(-beta) = E min(1,2/M_{n-1})^beta + E (2/3M_{n-1})^beta
        # Directly redo the finite-height formula at n+1 without truncation loss.
        left, right = Counter(), Counter()
        for w in product((0, 1), repeat=n):
            m = form(w)[2]
            nxt0, nxt1 = form((0,)+w)[2], form((1,)+w)[2]
            left[2/m] += 1
            left[(F(2, 3)/m)] += 1
            right[1/nxt0] += 1
            right[1/nxt1] += 1
        left.subtract(right)
        lhs.subtract(left)
        assert all(v == 0 for v in lhs.values())


def test_adversarial_phase_and_shift():
    families = ['11101', '1100']
    families += ['11101'*i+'1100'*j for i,j in product(range(1, 6), repeat=2)]
    families += [''.join(w) for w in product(('110', '111'), repeat=5)]
    pairs = [(2**m-1, m) for m in range(1, 120)]
    pairs += [(8**m-5, 3*m) for m in range(1, 48)]
    for word in families:
        bits = tuple(map(int, word))
        h = len(bits)
        q, c, _, _ = form(bits)
        x = (-c*pow(3**q, -1, 2**h)) % (2**h)
        assert x
        pairs.append((x, h))
    for x, h in pairs:
        z, Q, b = x, F(1), []
        for i in range(h):
            b.append(z % 2)
            if b[-1]:
                Q *= F(3*z+1, 3*z)
            z = step(z)
        q, c, _, _ = form(b)
        assert z * 2**h == x*Q*3**q == x*3**q+c
        if x >= 3 << 24:
            # Finite examples only, no invocation of the path bound.
            assert Q**40 < 2**21


def test_one_frequency_constants():
    from math import factorial
    # Machin's formula and alternating series.
    def arc(a):
        return sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(12))
    approx = 16*arc(5) - 4*arc(239)
    pl, pu = F('3.14159'), F('3.14160')
    assert pl < approx-F(20, 5**25) < approx+F(20, 5**25) < pu
    assert 2**158496 < 3**100000 < 2**158497
    al, au = F('1.58496'), F('1.58497')

    def cos_interval(lo, hi):
        # Taylor through degree 60, plus the radius by Lipschitz.
        m = (lo+hi)/2
        s = sum((-1)**j*m**(2*j)/factorial(2*j) for j in range(31))
        err = (hi-lo)/2+m**61/factorial(61)
        return s-err, s+err

    def cosk(k):
        return cos_interval(2*k*pl/au, 2*k*pu/al)

    l1, h1 = cosk(1)
    assert F(100,9)-F(32,3)*h1 > F('4.28')**2
    assert 1+F(1,9)+F(1,81)-F(2,3)*l1-F(2,9)*cosk(3)[0]+F(2,27)*cosk(2)[1] < F('1.185')**2
    assert cos_interval(pl*(1-1/al), pu*(1-1/au))[0] > F('.398')
    assert pu*F('.082')/al < F('.163')
    ln3 = sum(F(2, (2*i+1)*2**(2*i+1)) for i in range(8))
    assert 1+(2*pu/ln3)**2 < F('5.82')**2
    # Probability of the first strict ascent, with reciprocal-height weight.
    row, d = [1], F(0)
    for n in range(1, 601):
        row = [i+j for i,j in zip([0]+row, row+[0])]
        q = len(row)-1
        if 3**q > 2**n:
            d += F(row.pop(), 3**q)
        assert 3**(len(row)-1) < 2**n
    assert d+30*F(29,30)**601 < F('.518')
    assert F('1.185')+F('.518')-F(4,9) < F('1.26')
    assert F('1.5')*F('.482')*F('4.28')/(F('5.82')*F('1.26')) > F('.42')
    assert (F('.42')*F('.398')-F('.163'))*F('.39') > F('.001')
