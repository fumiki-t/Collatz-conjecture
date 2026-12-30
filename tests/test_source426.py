"""M426--434. Exact finite tests, separate from every asymptotic claim."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb


def step(x):
    return (x >> 1) if x % 2 == 0 else (3*x+1)//2


def follow(x, t):
    for _ in range(t):
        x = step(x)
    return x


def weight(ratio):
    # A signed, nonconstant test on a subinterval of the factor-three shell.
    return (2*ratio - 3) if 1 <= ratio < F(5, 2) else F(0)


def source(a):
    return {x: weight(x/a)/x for x in range(1, int(3*a)+1) if weight(x/a)}


def residual(a):
    row = {}
    for y in range(1, int(5*a)+3):
        odd = 3*F(1, 2*y-1)*weight((2*y-1)/(3*a)) if y % 3 == 2 else F(0)
        row[y] = odd - weight(2*y/(3*a))/(2*y)
    return row


def add(out, data, t, scale):
    for x, p in data.items():
        if p:
            out[follow(x, t)] += scale*p


def test_dyadic_maximal_partition():
    for j in range(1, 13):
        n = 2**j
        h = j
        values = [follow(x, h) for x in range(n, 2*n)]
        # A distinct interval, chosen after seeing the endpoint.
        chosen = {v: (n + v % n, n + (7*v+4) % n) for v in values}
        width = 2**(j//3)
        partial = defaultdict(set)
        for x, v in zip(range(n, 2*n), values):
            a, b = sorted(chosen[v])
            if a <= x <= b:
                low = (x//width)*width
                if low < a or low+width-1 > b:
                    partial[v].add(x)
        assert all(len(x) <= 2*width for x in partial.values())
        assert sum(map(len, partial.values())) <= 2*width*len(chosen)


def test_exact_finite_expansion():
    for a in (F(1, 5), F(1, 2), F(2, 3), F(7, 4), F(16)):
        t = 7
        exact = Counter()
        add(exact, source(a), t, 1)
        partial = Counter()
        for n in range(t+1):
            approx = partial.copy()
            for q in range(n+1):
                multiplier = F(comb(n, q), 2**n)
                u = a*3**q/2**n
                add(approx, source(u), t-n, multiplier)
                if n < t:
                    add(partial, residual(u), t-n-1, multiplier)
            assert all(approx[x] == exact[x] for x in set(exact) | set(approx))


def periodic(ratio):
    while ratio >= 3:
        ratio /= 3
    while ratio < 1:
        ratio *= 3
    return weight(ratio)


def test_periodized_residual_and_lift():
    for s in range(-4, 5):
        for x in range(1, 180):
            v = F(2)**s
            qsum = F(0)
            for q in range(-15, 16):
                a = F(3)**(q+1)/v
                if x % 3 == 2:
                    qsum += F(3, 2*x-1)*weight((2*x-1)/a)
                qsum -= weight(2*x/a)/(2*x)
            want = -periodic(2*x*v)/(2*x)
            if x % 3 == 2:
                want += F(3, 2*x-1)*periodic((2*x-1)*v)
            assert qsum == want
            j = x.bit_length()-1
            lift = (1 << j) * follow(x, j)
            assert lift <= 2*6**j
            assert all(follow(lift, t) == follow(x, t) for t in (j, j+1, j+5))


def test_exact_flux_for_partial_shell():
    # Use the actual clock until first arrival at 1. Periodize the two edge
    # exceptions by a label with period 2, keeping its two values separate.
    def phase(x):
        y = x
        for r in range(1000):
            if y == 1:
                return r % 2
            y = step(y)
        raise AssertionError("finite test did not reach 1")

    for limit in (1, 4, 31, 67, 170):
        for t in [F(1), F(4, 3)]:
            direct, via_parent = F(0), F(0)
            for x in range(1, 2*limit+1):
                direct += F(int(step(x) <= limit)-int(x <= limit), x)*periodic(x*t*2**phase(x))
            for y in range(1, limit+1):
                opposite = 1-phase(y)
                via_parent += periodic(2*y*t*2**opposite)/(2*y)
                via_parent -= periodic(y*t*2**phase(y))/y
                if y % 3 == 2:
                    via_parent += F(3, 2*y-1)*periodic((2*y-1)*t*2**opposite)
            assert via_parent == direct


def test_exact_top_bits_variation():
    for m in range(1, 9):
        n = 1 << m
        ys = [follow(x, 6*m) for x in range(n, 2*n)]
        totals = Counter(ys)
        previous = F(0)
        for k in range(m+1):
            bins = 1 << k
            counts = Counter((i*bins//n, y) for i, y in enumerate(ys))
            v = F(sum(abs(bins*counts[b, y]-totals[y])
                      for b in range(bins) for y in totals), 2*bins*n)
            # Direct variation by the positive part, omitting zero joint cells.
            direct = sum(max(F(0), F(c, n)-F(totals[y], n*bins))
                         for (_, y), c in counts.items())
            assert direct == v and previous <= v <= 1
            if k == 0:
                assert v == 0
            if k == m:
                assert v == 1-sum(F(c, n)**2 for c in totals.values())
            previous = v
