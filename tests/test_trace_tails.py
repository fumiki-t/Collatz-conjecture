"""Small exact checks for M242--M245. No asymptotics are inferred."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def _paths(y, h):
    yield (), y
    if h:
        for w, z in _paths(2 * y, h - 1):
            yield (0,) + w, z
        if y % 3 == 2:
            for w, z in _paths((2 * y - 1) // 3, h - 1):
                yield (1,) + w, z


def _forward(z, h):
    w = []
    for _ in range(h):
        w.append(z % 2)
        z = (3*z+1)//2 if z % 2 else z//2
    return tuple(reversed(w)), z


def _gain(w):
    return F(3**sum(w), 2**len(w))


def _intercept(w):
    return sum((_gain(w[:i+1])/3 for i, b in enumerate(w) if b), F(0))


def _split(w, p):
    return [i+1 for i, b in enumerate(w) if b][p-1]


def _first_passages(y, p, depth):
    # Enumerate all cut words in a small box and all unconstrained free bits.
    for a, root in _paths(y, 6):
        if not a or a[-1] != 1 or sum(a) != p or _gain(a) > 1:
            continue
        for h in range(1, depth+1):
            for f in product((0,1), repeat=h):
                if _gain(a+f) <= 1 or any(_gain(a+f[:i]) > 1 for i in range(1,h)):
                    continue
                w = a + f
                m = 3**sum(f)
                b = _intercept(w)
                u = (b-y)/(3**p)
                assert u.denominator % 3 != 0
                residue = u.numerator * pow(u.denominator, -1, m) % m
                yield w, residue, sum(f)


def test_m242_separation_and_delayed_overlap():
    p = 1
    words = list(_first_passages(1, p, 8))
    delayed = different = 0
    for w, r, q in words:
        assert _forward(int((1+3**p*r-_intercept(w))/_gain(w)),len(w)) == (w, 1+3**p*r)
        assert F(_gain(w)**2, 3**q) == _gain(w[:_split(w,p)])**2 * F(3**q, 4**(len(w)-_split(w,p)))
        for v, z, k in words:
            if w == v or q < k or r % (3**k) != z:
                continue
            if k == q:
                assert len(w) == len(v)
                assert abs((_intercept(w)-_intercept(v))/_gain(w)) >= 1
            else:
                delayed += 1
                different += w[:_split(w,p)] != v[:_split(v,p)]
                early = w[:_split(w,p+k)]
                delta = len(early)-len(v)
                assert delta >= 1
                assert _gain(early) == _gain(v) / 2**delta
                assert _intercept(early) / _gain(early) <= F(3,2)*2**delta*_intercept(w)/_gain(w)
    assert delayed and different
    # Equal lengths and a shared root, with no restrictions before the cut.
    source = []
    y = 10934
    for positions in [(1, 2, 3, 4, 5, 10, 12, 13, 14), (1, 2, 3, 4, 5, 6, 9, 13, 14)]:
        w = tuple(int(i in positions) for i in range(1,15))
        assert _gain(w[:-1]) < 1 < _gain(w)
        u = (y-_intercept(w))/_gain(w)
        assert u.denominator == 1 and _forward(int(u),14) == (w, y)
        source.append(u)
    assert abs(source[0]-source[1]) >= 1


def test_m243_lifting_and_small_sources():
    n = 0
    for x in (1, 2, 3, 7, 27, 11101, 8**3-5, 2**7-1):
        for j in range(1, 5):
            word, y = _forward(x, j)
            for h in range(1,j+1):
                r = sum(word)+h
                scale = 2**j * 3**h
                z0 = x+((2**(128*j)-x+scale-1)//scale)*scale
                for z in range(z0, z0+6*scale, scale):
                    a, root = _forward(z, j)
                    assert a == word and root == y + 3**r*((z-x)//scale)
                    seen = set()
                    for w, u in _paths(root, 9):
                        assert u not in seen
                        seen.add(u)
                        if sum(w)>r and _gain(w) > 2*_gain(word):
                            m = _split(w,r)
                            b = (y-_intercept(w[:m]))/_gain(w[:m])
                            assert b.denominator == 1 and b > 0
                            assert 2*u < z and _forward(u,len(w)) == (w, root)
                            n += 1
    assert n > 0


def test_m244_coherent_extension():
    # Only the finite algebra. The base need not escape here.
    for x in (1, 3, 27, 2**7-1):
        for h in range(1,4):
            for z in (2**9, 2**9*13):
                prev = set()
                for t in range(6):
                    a,y = _forward(x,t)
                    root = y+3**(sum(a)+h)*(z//2**t)
                    assert root == _forward(x+3**h*z,t)[1]
                    entries = {(u,len(w)-t,sum(w)-sum(a),_gain(w)/_gain(a))
                               for w,u in _paths(root,6+t) if _gain(w)>_gain(a)}
                    assert prev <= entries
                    prev = entries


def test_m245_last_gap_collision_and_unit():
    collision = False
    for y in (1,2,4,5,7,8,11,13):
        for p in (1,2,3):
            for a in range(9):
                groups = defaultdict(list)
                for w, u in _paths(y,9):
                    if not w or not w[-1] or sum(w)!=p:
                        continue
                    b = u + 2**len(w)*a
                    e = 1 if (b+1)%3 else 2
                    v = w[:-1] + (0,)*(2*e) + (1,)
                    t = b*4**e + (4**e-1)//3
                    assert t%3 and _forward(t,len(v)) == (v,y+3**p*a)
                    assert _gain(v)*4**e == _gain(w)
                    assert _intercept(v) <= _intercept(w)
                    groups[v].append(w)
                for v, olds in groups.items():
                    assert len(olds) <= 2
                    assert 512*_gain(v)**2 >= sum(_gain(w)**2 for w in olds)
                    collision |= len(olds)>1
    assert collision
