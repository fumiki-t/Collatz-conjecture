"""Independent finite identities for M566 and M567."""
from fractions import Fraction


def _scaled_step(x):
    return x // 2 if x % 2 == 0 else (3*x+1) // 2


def _scaled_first(x, b):
    seen = set()
    while x < b:
        if x in seen:
            return None, b
        seen.add(x)
        x = _scaled_step(x)
    return len(seen), x


def test_late_restart_after_doubling():
    at_K = started_above = div = 0
    for X, M, K in [(32, 2, 4), (128, 2, 5), (512, 3, 6), (2048, 3, 7)]:
        fibers = {}
        for x in range(X, 4*X):
            path = [x]
            for _ in range(K):
                path.append(_scaled_step(path[-1]))
            if max(path[M:K]) >= 2*X:
                continue
            v, d = path[M], 0
            while v < X:
                v *= 2
                d += 1
            assert X <= v < 2*X and d <= M
            fibers[v] = fibers.get(v, 0) + 1
            started_above += int(x >= 2*X)
            div += int(d > 0)
            for b in (2*X, 2*X+1, 3*X, 5*X):
                t, z = _scaled_first(v, b)
                g, w = _scaled_first(path[K], b)
                assert z == w
                assert t == (None if g is None else d+K-M+g)
                if path[K] >= b:
                    assert (t, z) == (d+K-M, path[K])
                    at_K += 1
        assert max(fibers.values()) <= (M+1)*2**M
    assert min(at_K, started_above, div) > 0


def test_log_increments_before_taking_logs():
    # The product P[y] is 2**(y*G(y)), so no floating point is needed.
    for X in (4, 15, 32, 73):
        values, P = {}, {}
        for y in range(X, 2*X+1):
            values[y] = {}
            P[y] = Fraction(1)
            for x in range(y, 2*y):
                z = _scaled_first(x, 2*y)[1]
                assert 2*y <= z < 3*y
                values[y][x] = z
                P[y] *= Fraction(z, 2*y)
        growth = {}
        for y in range(X, 2*X):
            row, nxt = values[y], values[y+1]
            common = Fraction(1)
            for x in range(y+1, 2*y):
                ratio = Fraction(nxt[x], row[x])
                assert ratio >= 1
                growth[x] = growth.get(x, Fraction(1))*ratio
                common *= ratio
            boundary = Fraction(2*y, row[y])
            for x in (2*y, 2*y+1):
                boundary *= Fraction(nxt[x], 2*y+2)
            assert P[y+1]/P[y] == common*Fraction(y, y+1)**(y-1)*boundary
        assert max(growth.values()) <= 3
