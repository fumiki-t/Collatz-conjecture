"""Finite checks for M597–M603. Run directly, without -O."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

FAC = [(1, 8), (1, 9), (1, 10), (1, 11), (1, 12), (2, 21), (3, 32), (7, 72)]
H = [418, 616, 102, 54, 714, 24, 57, 15]
L = 1000


def test_integral():
    def order(n, p):
        s = 0
        while n % p == 0:
            n //= p
            s += 1
        return s

    assert sum(H) == 2 * L
    assert H[0] * 9 > L
    for p, v in product((2, 3), (8, 9, 12)):
        assert sum(
            h * min(order(a * v, p), order(b, p)) for h, (a, b) in zip(H, FAC)
        ) >= L * order(v, p)
    roots = sorted(F(b, a) for a, b in FAC)
    for l, r in zip(roots, roots[1:]):
        for _ in range(24):
            x = (l + r) / 2
            if sum(h * a / (a*x - b) for h, (a, b) in zip(H, FAC)) > L / x:
                l = x
            else:
                r = x
        upper = prod(
            max(abs(a*l - b), abs(a*r - b)) ** h for h, (a, b) in zip(H, FAC)
        ) / l**L
        assert upper * 2**2320 < 1
    assert prod((10*a+b)**h for h, (a, b) in zip(H, FAC)) < 2**5476 * 10**L
    assert prod(max(1, abs(8*a - b), abs(12*a - b))**2 for a, b in FAC) < 2**60
    assert prod((10*a+b)**2 for a, b in FAC) < 2**95
    d = F('1.4512')
    g, c = F('2.32') - d, F('5.476') + d
    assert g == F('.8688') and c == F('6.9272')
    assert 16*d + 60 < 85 and 16*d + 95 < 130
    assert 1 + c/g < F('8.99')
    T = 65536
    assert T + c*((T+90)/g+2) + 131 < F('8.99')*T


def log_floor(z, scale, n):
    # 2 atanh(1/z), n terms. Use binary splitting.
    def split(l, r):
        if l+1 == r:
            return 1, 2*l+1
        m = (l+r)//2
        a, b = split(l, m)
        c, d = split(m, r)
        return a*d*pow(z, 2*(r-m)) + c*b, b*d
    a, b = split(0, n)
    assert scale < z**(2*n)
    return (2*a*scale)//(b*pow(z, 2*n-1))


def test_convergents():
    bits = 2*65536+300
    s = 1 << bits
    a, b = (log_floor(z, s, bits//4+1) for z in (5, 7))
    lo = ((2*a+b)*s)//(a+b+8)
    hi = ((2*a+b+12)*s)//(a+b)+1
    assert 0 < hi-lo <= 64
    assert F('1.58496249') < F(lo, s) < F(hi, s) < F('1.58496251')
    num, den = s, lo % s
    assert lo//s == 1
    prev, d = 0, 1
    count = gap = 0
    while d.bit_length() <= 65540:
        count += 1
        f, e = divmod(num, den)
        num, den = den, e
        prev, d = d, prev + f*d
        gap = max(gap, d.bit_length()-prev.bit_length())
    assert (count, gap, d.bit_length()) == (38476, 16, 65541)


def test_constants():
    t = F(453, 1000)
    g = (20+30*t)/64
    w = 1+2*t
    assert g**5000 * 2**(3*1551) > 1
    assert (w/g)**5000 < 2**(6*1551)
    assert F('2.962')**5000 < 2**7833
    assert F('.5668') < 317 * F('.41503748') - 131
    assert 317 * F('.41503751') - 131 < F('.5669')
    assert 1 + 11*2310 < 2**15
    assert 2*121*2310 < 2**20
    assert F('.58496') - F('.5668') > F('.017')
    assert F('.017') > F(1, 128)
    T = 65536
    c = F('.3102')
    assert c * F('.5669') * F('8.99')/F('1.58496') < F('.998')
    assert T-48 > 5 + c * (F('.5669')*((F('8.99')*T+5)/F('1.58496')+1)+317) + 15
    assert 88**11 * 4096 * 2**14 * 1000**11 < 17**11 * 2**(T//2)
    alpha = F('1.58496249')
    kappa = (3-3*alpha/4)/(3+alpha/(2*(3-alpha)))
    bound = alpha/(kappa*F('5.116201'))
    assert bound > F('.60889')
    assert F('3.0501')**100000 < 2**160889


def test_weighted_rows():
    # Integer numerators for the weights g(0), g(1), g(-1).
    for k in range(1, 5):
        for rows in combinations(range(4), k):
            total = dup = 0
            for c in product(rows, repeat=6):
                score = 1
                for j in (1, 2):
                    v = sum(bool(x & j) for x in c[:3]) - sum(bool(x & j) for x in c[3:])
                    score *= (1000, 453, 0, 0)[abs(v)]
                total += score
                if c[0] == c[1]:
                    dup += score
            e = F(total, 1000**2*k**6)
            assert e >= F(3359, 6400)**2
            assert (F(dup, 1000**2*k**6)*k)**3 <= e**2


def test_three_rows():
    # Verify conditioning, second moment and recovery for all three-bit subsets.
    for k in range(1, 9):
        for rows in combinations(range(8), k):
            good = len({tuple(sum((v >> j) & 1 for v in c) for j in range(3))
                        for c in combinations(rows, 3)}) == len(list(combinations(rows, 3)))
            for s in range(4):
                count = bad = 0
                sq = [0]*3
                seen = {}
                for x, y, z, u in product(rows, repeat=4):
                    v = tuple(((x >> j) & 1)+((y >> j) & 1)-((z >> j) & 1) for j in range(3))
                    if any(v[j] != ((u >> j) & 1) for j in range(s)):
                        continue
                    count += 1
                    for j in range(s, 3):
                        sq[j] += (2*v[j]-1)**2
                    if len({x, y, z, u}) != 4:
                        bad += 1
                    elif good:
                        fx, fy = (x ^ z).bit_length()-1, (y ^ z).bit_length()-1
                        key = u, v[s:], fx, fy, (z >> fx) & 1, (z >> fy) & 1
                        value = (min(x, y), max(x, y), z)
                        assert seen.setdefault(key, value) == value
                assert count * 8**s >= k**4 * 3**s
                assert bad**2 <= 36 * k**2 * count
                assert max(sq) <= 3*count


if __name__ == '__main__':
    assert __debug__
    test_integral()
    test_convergents()
    test_constants()
    test_weighted_rows()
    test_three_rows()
    print('M597-M603 finite checks passed')
