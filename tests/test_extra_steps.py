"""Forward checks independent of the reverse search, M48–M51."""
from fractions import Fraction as Q

S = 1228842166951
U = 851438725631
T = 6936850
W = (1, 1, 2, 1, 2, 1, 2, 1)
V = (1, 2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 1, 7, 3)


def walk(x, n):
    values, word = [x], []
    for _ in range(n):
        x = 3*x + 1
        e = 0
        while x % 2 == 0:
            x //= 2
            e += 1
        values.append(x)
        word.append(e)
    return values, tuple(word)


def test_forward_minimum():
    assert S == 1 + 3**11*T
    ys, w = walk(S, 8)
    assert w == W
    for n in range(9):
        hits = []
        # L >= H by M44. Every witness satisfies u < 8*2^L/3^H.
        for length in range(11, 23):
            u = 1
            while u*3**11 < 8*2**length:
                path, word = walk(u + T*2**length, 11+n)
                if path[-1] == ys[n] and sum(word) == length+sum(W[:n]):
                    hits.append((length, u, word))
                u += 2
            if hits:
                break
        assert hits == ([(22, 1, (2,)*11+W[:n])] if n < 8 else [(21, 27, V)])
        r = 8 if n < 8 else 7
        assert Q(3, 2)**(r-1) <= Q(2**length, 3**11) < Q(3, 2)**r


def test_first_join_and_congruence():
    a, w = walk(S, 8)
    b, v = walk(U, 26)
    assert U < S and a[-1] == b[-1] == 3936735086609
    assert set(a).intersection(b) == {a[-1]}
    assert w == W and v == (1,)*7+V and b[7] == 27+T*2**21
    for t in (T, T+2**12, T+2**12*3**7):
        s = 1 + t*3**11
        assert walk(s, 8)[1] == W
        y = 27 + t*2**21
        if t == T+2**12:
            assert (y+1) % 3**7 != 0
        else:
            u = (y+1)*2**7//3**7-1
            assert 0 < u < s and walk(u, 26)[0][-1] == walk(s, 8)[0][-1]


def test_relaxed_screen():
    threshold = Q(3, 2)**8
    seeds = [x for x in range(1, 501, 2) if x < 8*threshold]
    assert 8*threshold < 501 and len(seeds) == 103
    hits = set()
    for seed in seeds:
        values, word = walk(seed, 120)
        ratio = Q(1)
        for h, e in enumerate(word, 1):
            ratio *= Q(2**e, 3)
            power = 1
            while ratio*power < threshold:
                if values[h] < 8*power:
                    hits.add((h, seed))
                power *= 2
        assert values[-1] == 1 and ratio >= threshold
    assert max(h for h, _ in hits) == 42 and (42, 129) in hits


def test_shortcut_cut():
    # Compare the virtual continuation with the actual shortcut prefix.
    for s, v, u, h, n in [(S, V, 27, 11, 8), (1275, (2,1,1,3), 1, 1, 3)]:
        b = s % 3**h
        t = s // 3**h
        ys, w = walk(s, n)
        length = sum(v)-sum(w)
        x, y = u, u+t*2**length
        actual, exponents = walk(y, h+n)
        assert exponents == v and actual[-1] == ys[-1]
        q = 0
        for i in range(length):
            assert x % 2 == y % 2
            q += x % 2
            x = (3*x+1)//2 if x % 2 else x//2
            y = (3*y+1)//2 if y % 2 else y//2
        assert h <= q <= h+n and x < 8*3**(q-h)
        assert y-x == 3**q*t
        z = Q(b)
        for e in w:
            z = (3*z+1)/2**e
        assert 3**(h+n-q)*x <= z*2**sum(w)


def test_largest_admissible_power():
    # Recheck r=20 via the largest affordable power, with a fixed final time.
    r = 20
    last = (0, 0)
    count = 0
    for u in range(1, 30000, 2):
        if u*2**r >= 8*3**r:
            break
        count += 1
        x, a, b = u, 2**r, 3**r
        for h in range(1, 201):
            x = 3*x+1
            b *= 3
            while x % 2 == 0:
                a *= 2
                x //= 2
            if a < b:
                p = 1 << (((b-1)//a).bit_length()-1)
                if x < 8*p:
                    last = max(last, (h, u))
        assert x == 1 and a >= b
    assert u*2**r >= 8*3**r
    assert count == 13301 and last == (100, 17673)
    assert 3200*2**r < 3**r
