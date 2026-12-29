"""Small exact identities used in M253--M255. No asymptotics are inferred."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod


def _image(g):
    b, c = F(0), F(1)
    for gap in g:
        c *= F(3, 2**gap)
        b += c / 3
    return b, c


def _residue(a, m):
    return (a.numerator * pow(a.denominator, -1, m)) % m


def _reverse(y, g):
    for e in g:
        y, r = divmod(2**e * y - 1, 3)
        if r:
            return None
    return y


@lru_cache(None)
def _mass(y, n):
    # First gap mod ord_{3^n}(2), sum the remaining geometric series.
    if n == 0:
        return F(1)
    m = 3**(n - 1)
    d = 2 * m
    total = 0
    for e in range(1, d+1):
        s = _reverse(y, (e,))
        if s is not None:
            total += F(9, 4**e) * _mass(s % m, n - 1)
    return total / (1 - F(1, 4**d))


def test_m253_count_at_s_one():
    for n in range(1, 5):
        a = [_mass(y, n) for y in range(3**n)]
        assert sum(a) == 3**n
        assert all((v == 0) == (y%3 == 0) for y, v in enumerate(a))
        for g in product(range(1, 5), repeat=n):
            b, c = _image(g)
            y = _residue(b, 3**n)
            assert a[y] >= c*c
            assert _reverse(y, g) == (y-b)/c
        for r in (1, 2, 3):
            # G = log(r), v = 4/3. Cube to remove fractional powers.
            count = sum((v*r)**3 * 2**(8*n) >= 3**(6*n) for v in a)
            assert 27**n * count**3 <= 256**n * r**3


def _representatives(k, t):
    groups = {}
    for ends in combinations(range(1, t), k-1):
        g = tuple(b-a for a, b in zip((0,)+ends, ends+(t,)))
        groups.setdefault(_residue(_image(g)[0], 3**k), g)
    return list(groups.values())


def test_m254_no_collisions_between_blocks():
    blocks = [_representatives(*kt) for kt in ((3, 5), (4, 7), (3, 5))]
    counts = {}
    for seq in product(*blocks):
        g = sum(seq, ())
        b, c = _image(g)
        for i in range(1, len(seq)+1):
            h = sum(seq[:i], ())
            r = _residue(b, 3**len(h))
            assert r == _residue(_image(h)[0], 3**len(h))
            assert counts.setdefault((i,r), h) == h
        for t in (1, 2, 3, 17):
            y = _residue(b+c*t, 3**len(g))
            assert _reverse(y,g) is not None
    assert sum(i == len(blocks) for i,r in counts) == prod(map(len, blocks))


def test_m255_competing_prefixes():
    seen = 0
    for y in (1,2,5,7,11,25):
        words = [(a,_reverse(y,a)) for a in product(range(1,8),repeat=2)
                 if _reverse(y,a) is not None]
        for a0,s0 in words:
            b0,c0 = _image(a0)
            for a,s in words:
                b,c = _image(a)
                assert (y-b)/c == s
                R = min(F(y,1)/c,s)
                roots = []
                for t in range(9):
                    target = b0+c0*t
                    entry = (target-b)/c
                    assert entry == s + (c0/c)*(t-s0)
                    roots.append(_residue(entry,9))
                assert sorted(roots) == list(range(9))
                for v in product(range(1,5),repeat=2):
                    dv,cv = _image(v)
                    if all(2*i*i*_image(v[:i])[1] <= R for i in (1,2)):
                        assert dv+cv <= R
                        d,g = _image(a+v)
                        assert d+g <= y
                        assert roots.count(_residue(dv,9)) == 1
                        seen += a0 != a
    assert seen > 0
