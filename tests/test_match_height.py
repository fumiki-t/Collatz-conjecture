"""M98. Exhaust short alignments without optimizing their length."""
from fractions import Fraction as Q
from itertools import product


def track(x, n):
    w = [x]
    while len(w) <= n:
        x = (3*x+1)//2 if x & 1 else x//2
        w.append(x)
    return w


def b(s):
    return max(1, s.bit_length())


def potential(h):
    return sum((Q(1, j) for j in range(1, h)), Q(0))


def envelope(x, y, u):
    return sum(Q(1, b(max(map(abs, x[max(0, t-u):t+1])) +
                      max(map(abs, y[max(0, t-u):t+1]))))
               for t in range(len(x)-1))


def test_all_short_paths():
    n = 4
    for a, z in product(range(-3, 5), repeat=2):
        x, y = track(a, n), track(z, n)
        F = potential(b(abs(a)+abs(z)))
        weights = [envelope(x, y, u) for u in range(n+1)]

        def visit(i, j, skips, cost):
            if i == j == n:
                u = skips//2
                assert skips == 2*u
                assert weights[u] <= cost <= 8*u+2+F
                assert weights[n] <= 4*u+1
                return
            cost += Q(1, b(abs(x[i])+abs(y[j])))
            if i < n:
                visit(i+1, j, skips+1, cost)
            if j < n:
                visit(i, j+1, skips+1, cost)
            if i < n and j < n and x[i] != y[j] and (x[i]-y[j]) % 2 == 0:
                visit(i+1, j+1, skips, cost)
        visit(0, 0, 0, Q(0))


def sync(x, y):
    d = sum(u == v or (u-v) % 2 for u, v in zip(x[:-1], y[:-1]))
    total = sum(Q(1, b(abs(u)+abs(v))) for u, v in zip(x[:-1], y[:-1]))
    assert total <= 4*d+2+potential(b(abs(x[0])+abs(y[0])))


def test_signed_and_merged():
    rows = [track(i, 24) for i in range(-20, 32)]
    for x, y in product(rows, repeat=2):
        sync(x, y)


def test_bit_boundaries():
    for j in range(1, 128):
        for x in (2**j-1, 2**j, 2**j+1):
            for y in (-x, 0, 1):
                s = b(abs(x)+abs(y))
                u = track(x, 1)[1]
                v = track(y, 1)[1]
                assert b(abs(u)+abs(v)) <= s+1
                if not x % 2 and not y % 2:
                    assert b(abs(u)+abs(v)) == s-1


def test_classical_inputs_and_equal_parities():
    fam = [2**m-1 for m in range(1, 50)]+[8**m-5 for m in range(1, 30)]
    patterns = [''.join(z) for z in product(('110', '111'), repeat=4)]
    patterns += ['11101'*r+'1100'*s for r, s in product(range(4), repeat=2) if r+s]
    for w in patterns:
        # Direct inverse lifting by the parity of the next iterate.
        x = 0
        for j, t in enumerate(w):
            if track(x, j)[-1] % 2 != int(t):
                x += 2**j
        n = len(w)
        u = track(x, n)
        v = track(x+2**n, n)
        assert ''.join(str(t % 2) for t in u[:-1]) == w
        assert all((l-r) % 2 == 0 for l, r in zip(u[:-1], v[:-1]))
        assert all(abs(l-r) >= 2**w.count('1') for l, r in zip(u, v))
        fam.append(x)
    for x in fam:
        sync(track(x, 60), track(-1, 60))
