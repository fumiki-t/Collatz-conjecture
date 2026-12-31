"""Exact finite checks for M562–565. Does not verify external prime estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def test_lcm_finite_and_constants():
    d = 1
    for n in range(1, 65536):
        d *= n // gcd(n, d)
        if n >= 2400 and n % 69 == 1:
            assert d.bit_length()*10000 <= 14512*n
    lower_ln2 = 2*sum(F(1, (2*i+1)*3**(2*i+1)) for i in range(6))
    assert lower_ln2 > F('0.6931')
    assert 256**2 == 65536
    assert 1+F('.94')/256 < F('1.005') < F('1.4512')*lower_ln2
    assert (F('1.544')-F('1.4512'))*69 > F('6.4')
    for t in [2048,2049]:
        nmax = (t+F('4.5'))/F('58.3')+1
        assert t+F('474.6')*nmax+11 < F('9.397')*t
    assert 1+F('474.6')/F('58.3') < F('9.397')


def test_collisions():
    # Each subset of 3-bit rows. Two prefix bits, one residual bit.
    # Count all ordered pairs of triples with equal prefix sums.
    for mask in range(1, 256):
        rows = [r for i,r in enumerate(product(range(2),repeat=3)) if mask >> i & 1]
        k = len(rows)
        def pairs(h):
            all_sums = Counter(tuple(map(sum,zip(*a))) for a in product(rows,repeat=h))
            groups = Counter()
            for (a,b,c),n in all_sums.items():
                groups[a,b] += n
            matches = sum(n*n for n in groups.values())
            moment = sum(n*m*(c-f)**2 for (a,b,c),n in all_sums.items()
                         for (d,e,f),m in all_sums.items() if (a,b)==(d,e))
            return matches,moment,groups
        m2,_,_ = pairs(2)
        m3,moment,groups = pairs(3)
        assert 2*moment <= 3*m3
        assert 256*m3 >= 25*k**6
        assert m2**3 <= m3**2
        repeat = sum(groups[2*x+u,2*y+v] for (x,y,_),(u,v,_) in product(rows,repeat=2))
        assert repeat <= k*m2


def test_carries():
    # Cases distinguished by whether position +6 is active.
    for active6 in (False, True):
        phase_shifts = (0,0,0,1,1,2,2,2,3,3,4,4,4)
        steps = 12 if active6 else 7
        for theta in (F('.415'), F('.41504')):
            xmax = 5-12*theta if active6 else 3-7*theta
            for j in range(1,steps+1):
                lo = j*theta - phase_shifts[j]
                assert 0 < lo and lo+xmax <= 1
                if j in (3,5,8,10):
                    assert lo+xmax <= theta
                if j in (2,4,7,9,11,12):
                    assert lo > 3-6*theta
        possible = {1,2}
        for j in range(1,steps+1):
            f = 2 if j in (3,5,8,10) else 4
            active = j in (1,3,5,8,10) or (j == 6 and active6)
            us = range(-6,7) if active else (0,)
            possible = {(f*y+u)//3 for y in possible for u in us
                        if (f*y+u)%3 == 0 and f*y+u != 0}
        assert not possible


def test_entropy_gap():
    assert 16**1000 < 5**1000*2**1679
    eta = F(8,11)
    W = sum(eta**(i*i) for i in range(-3,4))
    assert W**200 < 2**467*eta**300
    assert F('1.786')*F('1.679') < 3
    assert F('1.679')*40 > 66
    assert 6*15*10**4 < 2**22
    def gap(t):
        k = F('.99')*t-2
        a = F('.51')*((F('9.397')*t+5)/F('1.58496')+1)+6
        return 6*k + F('.656')*(F('1.786')*k-41)-F('2.335')*a-7-F('.0001')*t
    assert 13 < gap(2048) < gap(2049)
    assert F(729,256)-F(1,2**20) > F('2.847655')


def test_carry_boundary():
    seq = (6,1,0,1,0,1,-3,0,1,0,1,0,1,-3,0,1,0,-5,-4)
    exp = (2,3,4,3,4,3,3,4,3,4,3,4,3,3,4,3,4,1,0)
    floors = []
    for theta in (F('.415'), F('.41504')):
        heights = []
        y = 0
        for j,u in enumerate(seq):
            z = 5+(j-12)*theta
            x = z % 1
            heights.append((z//1, x < theta))
            assert not u or x <= 3-6*theta
            assert 3*exp[j] == (2 if x < theta else 4)*y + u
            y = exp[j]
            assert (x == 0) == (j == 12)
        floors.append(heights)
    assert floors[0] == floors[1]


if __name__ == '__main__':
    test_lcm_finite_and_constants()
    test_collisions()
    test_carries()
    test_entropy_gap()
    test_carry_boundary()
    print('OK: lcm, 255 nonempty row sets, both carry patterns, entropy gap')
