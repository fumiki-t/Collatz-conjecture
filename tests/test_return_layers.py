"""Independent M62 boundary calculation and finite checks for M73 onward."""
from fractions import Fraction as Q
from itertools import product

D = Q(398, 1000)
LEFT, RIGHT = Q(2, 5), Q(41, 100)
THETA = Q(33203, 80000)


def cells():
    # A threshold line gives starting x = b + k theta + j.
    lo, hi = THETA - Q(1, 10**8), THETA + Q(1, 10**8)
    lines = set()
    for i in range(83):
        for b, k in [(0, -i), (D, -i), (LEFT, -i), (RIGHT, -i), (0, 1-i)]:
            a, z = sorted((b+k*lo, b+k*hi))
            # Exactly the integers j with a+j <= D and z+j >= 0.
            for j in range(-(z//1), (D-a)//1 + 1):
                assert 0 <= a+j <= z+j <= D
                lines.add((b+j, k))
    order = sorted(lines, key=lambda p: p[0]+p[1]*lo)
    for t in (lo, hi):
        xs = [b+k*t for b, k in order]
        assert xs[0] == 0 and xs[-1] == D
        assert all(x < y for x, y in zip(xs, xs[1:]))
    xs = [b+k*THETA for b, k in order]
    return xs, [(x+y)/2 for x, y in zip(xs, xs[1:])]


def reverse(x, steps):
    live = {0}
    last = closed = peak = 0
    for i in range(steps):
        y = (x+i*THETA) % 1
        f = 2 if y < THETA else 4
        radius = 15 if y <= D else 0
        out = set()
        for v in live:
            a = f*v
            # Integers w with |fw_old - 3w| <= radius.
            out.update(range(-((radius-a)//3), (a+radius)//3 + 1))
        if 0 in out:
            closed = i
        live = out - {0}
        if not live:
            break
        assert not LEFT <= y <= RIGHT
        last = i+1
        peak = max(peak, max(map(abs, live)))
    return last, closed, peak, live


def test_reverse_maxima():
    pts, gaps = cells()
    assert (len(pts), len(gaps)) == (134, 133)
    rows = [reverse(x, 83) for x in pts+gaps]
    assert not any(r[-1] for r in rows)
    assert [max(r[i] for r in rows) for i in range(3)] == [82, 69, 32]


def test_truncation_is_essential():
    x = Q(60833, 160000)
    assert reverse(x, 82) == (82, 69, 32, {-32, -16, 16, 32})
    assert reverse(x, 83)[3] == set()


def orbit(x, steps):
    path = [x]
    for _ in range(steps):
        x = (3*x+1)//2 if x % 2 else x//2
        path.append(x)
    return path


def test_shell_words_and_minimum_charges():
    for n in range(1, 13):
        words = set()
        for x in range(2**n, 2**(n+1)):
            path = orbit(x, n)
            w = tuple(y % 2 for y in path[:-1])
            assert w not in words
            words.add(w)
            r, low = Q(1), Q(1)
            c = Q(0)
            for a, y in zip(w, path[1:]):
                if a:
                    c += 1/(3*r)
                r *= Q(3**a, 2)
                assert y == r*(x+c)
                low = min(low, r)
            assert min(path) >= x*low
            if low**2 > Q(1, 2**n):
                assert min(path) < 3*2**n*low
        assert len(words) == 2**n


def test_visit_cover_and_cyclic_charge():
    for n in range(1, 10):
        for flags in product((0, 1), repeat=n):
            pts = [i for i, bit in enumerate(flags) if bit]
            k = len(pts)
            if not k:
                continue
            for j in (1, 3, 8, 13):
                for m in (1, 2, 4, 11):
                    count = sum(i+j < n and sum(flags[i:i+j+1]) >= m for i in pts)
                    assert k <= j + m*((n+j-1)//j) + count
                    gaps = [pts[(t+m) % k]+n*((t+m)//k)-x for t, x in enumerate(pts)]
                    assert sum(gaps) == m*n
                    assert sum(v > j for v in gaps)*j <= m*n


def endpoints(w, n, q, s):
    # Recover both boundary contributions with only n, q and 2s bits.
    a, b = w[:s], w[-s:]
    start = Q(3**q, 2**n)
    left = sum(start * Q(2**t, 3**(1+sum(a[:t]))) for t in range(s) if a[t])
    right = sum(Q(3**sum(b[t+1:]), 2**(s-t)) for t in range(s) if b[t])
    return start, left+right


def test_edge_approximation():
    exact = fails = 0
    for n in range(3, 11):
        for x in range(2**n, 2**(n+1)):
            path = orbit(x, n)
            w = [y % 2 for y in path[:-1]]
            for s in range(1, n//2+1):
                r, b = endpoints(w, n, sum(w), s)
                pred = r*x+b
                bound = sum(Q(path[n], 3*path[t]) for t in range(s, n-s) if w[t])
                assert 0 <= path[n]-pred <= bound
                if bound < 1:
                    assert -(-pred//1) == path[n]
                    exact += 1
                elif -(-pred//1) != path[n]:
                    fails += 1
    assert exact and fails  # positivity alone does not justify rounding


def test_unrounded_composition():
    # Closely spaced artificial high excursions, with a legal starting integer.
    n, s = 64, 8
    block = [1]*40+[0]*24
    w = block*4
    # Decode a single positive source by bit lifting.
    x = 0
    a = 0
    for i, bit in enumerate(w):
        if a % 2 != bit:
            x += 2**i
            a += 3**sum(w[:i])
        a = (3*a+1)//2 if bit else a//2
    path = orbit(x, len(w))
    assert [y % 2 for y in path[:-1]] == w
    r, b = endpoints(block, n, sum(block), s)
    pred = Q(x)
    for j in range(1, 5):
        pred = r*pred+b
        assert 0 < path[j*n]-pred < 1
        assert -(-pred//1) == path[j*n]


def test_slope_count_bins():
    for b in (2, 4, 8, 16, 32, 64, 128):
        for u in (Q(1, 2), Q(1, 5), Q(1, 17)):
            # e = p'-r log2(3), check e < u by integer powering.
            slopes = set()
            for r in range(b//2+1, b+1):
                num = (3**r).bit_length()
                if 2**(u.denominator*num) < 3**(u.denominator*r)*2**u.numerator:
                    slopes.add(Q(num, r))
            assert len(slopes) <= 1+2*b*u


def test_small_area_dichotomy():
    # A rational strip with large common factors and with non-collinear examples.
    examples = set()
    for a, b in [(15999, 10000), (8, 5), (19, 12), (65, 41), (84, 53)]:
        for qmax in (4, 11, 48, 97, 200):
            for u in [Q(1, 100), Q(1, 16), Q(1, 4), Q(1, 2)]:
                pts = [(q, a*q//b+1) for q in range(1, qmax+1)
                       if 0 < (a*q//b+1)*b-a*q < b*u]
                slopes = {Q(y, x) for x, y in pts}
                if len(slopes) > 1:
                    assert len(pts) <= 1+2*qmax*u
                    examples.add('area')
                elif len(pts) > 1+2*qmax*u:
                    examples.add('line')
    assert examples == {'line', 'area'}


def test_adversarial_edge_reconstruction():
    inputs = [(2**m-1, 2*m+3) for m in range(1, 37)]
    inputs += [(8**m-5, 3*m+1) for m in range(1, 17)]
    words = ['11101'*r+'1100'*s for r, s in product(range(1, 6), repeat=2)]
    words += [''.join(parts) for parts in product(('110', '111'), repeat=5)]
    for word in words:
        n = len(word)
        # Invert the affine congruence, using an extra whole period.
        c = 0
        for t, bit in enumerate(word):
            if bit == '1':
                c = 3*c+2**t
        x = (-c*pow(3**word.count('1'), -1, 2**n)) % 2**n + 2**n
        assert ''.join(str(y % 2) for y in orbit(x, n)[:-1]) == word
        inputs.append((x, n))
    for x, n in inputs:
        path = orbit(x, n)
        w = [v % 2 for v in path[:-1]]
        for s in range(1, n//2+1):
            r, b = endpoints(w, n, sum(w), s)
            delta = path[n]-r*x-b
            assert 0 <= delta <= sum(Q(path[n], 3*path[t]) for t in range(s, n-s) if w[t])
