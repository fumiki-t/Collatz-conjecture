"""Exact finite checks for the exceptional triples note. Run with pytest."""
from fractions import Fraction as F
from itertools import product


def small_search():
    """Track x = x0 mod 2^(1+L), y=(P*x+C)/2^L is odd."""
    stats = [0, 0, 0]
    def visit(P, C, power, lo, hi, x0):
        stats[0] += 1
        modulus = 2*power
        x = lo + ((x0-lo) % modulus)
        if x > hi:
            return
        if x + modulus > hi:
            stats[1] += 1
            y = x
            for t in range(1, 251):
                z = 3*y+1
                y = z // (z & -z)
                if y < x or 50*y > 177*x:
                    stats[2] = max(stats[2], t)
                    return
            raise AssertionError(x)
        P1, C1 = 3*P, 3*C + power
        for v in (1, 2, 3):
            d = power << v
            a = 177*d - 50*P1
            if a <= 0:
                continue
            left = max(lo, (50*C1+a-1)//a)
            right = hi if P1 >= d else min(hi, C1//(d-P1))
            if left <= right:
                child = ((d-C1)*pow(P1,-1,2*d)) % (2*d)
                assert child % modulus == x0
                visit(P1, C1, d, left, right, child)
    visit(1, 0, 1, 3, 2**40, 1)
    return tuple(stats)


def test_small():
    assert small_search() == (664596, 171084, 56)


def test_signed_rows():
    # 6 ordered rows including cancelled common rows if any.
    # Encode w=1 by 1, w=2 by 0. Collapse the two groups of
    # three under permutations. Signs arranged so U_0 = -2.
    from itertools import combinations_with_replacement
    rows = [w for w in product(range(2), repeat=5)
            if w[1] <= w[0] and w[3] <= w[2]]
    groups = []
    for group in combinations_with_replacement(rows,3):
        bits = tuple(map(sum,zip(*group)))
        high = [w for w in group if w[3]]
        curved = any(w[0] for w in high)
        sustained = any(w[4] for w in high)
        if len(high) >= 2 and curved and sustained:
            continue
        if {w[:2] for w in high} >= {(1,0),(1,1)}:
            continue
        groups.append(bits)
    valid = set()
    for p, n in product(set(groups),repeat=2):
        u = tuple(b-a for a,b in zip(p,n))
        if u[0] != -2:
            continue
        y = 0
        for digit, f in zip(u, (2,4,2,4,2)):
            if (3*y-digit)%f:
                break
            y = (3*y-digit)//f
        else:
            valid.add(y)
    assert valid and max(map(abs,valid)) == 3


def test_constants():
    assert 177**125 < 50**125 * 2**228
    assert 84**1000 < 25**1000 * 2**1749
    assert 3**26 < 4*2**40 < 3**27
    assert 11*2**27*1250 < 2*2**40
    assert 11*2**28*1250*4 < 2*3**27
    assert F(11,6)>F(1824,1000)
    assert F(1824,1000)+F(1,6)+F(27,2**41) < 2
    assert F(10**7,200)-2 >= F(10**7,201)
    assert 12*201<2500
    assert 2*200**1250 < 201**1250
    assert 2**33 * 100000**5000 < 100460**5000
    assert F(3,2)*F(201,100)*F(460,100000)+F(1,2**40) < F(142,10000)
    assert F(3,4*6*201**3) > F(142,10000*10**6)


def test_entropy():
    # log bounds by direct integer powers, plus binary entropy H(x) using
    # the exact expression for the rational arguments below.
    assert 2**158496 < 3**100000 < 2**158497
    assert 3**200 < 2**317
    assert 3166**100000 < 1000**100000 * 2**166267
    alpha = F('1.58496')
    p = alpha-1
    for l, e, eta, budget in [('0.585','0.00245','0.01','0.02175'),
                              ('0.66267','0.000001','0','0.000024')]:
        l, e, eta, budget = map(F, (l,e,eta,budget))
        # Upper bounds for G use opposite ends for the two coefficients of p.
        g = max((F('0.90933')*(2*p-l)+F('2.13325')*(l-p))/2,
                (F('1.48032')*(2*F('0.58497')-l)+F('2.44195')*(l-F('0.58497')))/3)
        assert (1-eta)*alpha/F('5.054324') - g > budget
        a, b, B = (int(x*10**6) for x in (e,1-l-e,budget))
        # Use a smaller common denominator if available.
        from math import gcd
        c = gcd(gcd(a,b),B)
        a, b, B = a//c, b//c, B//c
        assert (a+b)**(a+b) < (a**a * b**b) << B
