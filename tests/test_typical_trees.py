"""Finite exact checks for M318--M320. General asymptotics are not tested."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import accumulate, product
from math import comb


def log_bound(x):
    """Bounds for ln(x) at rational x >= 1."""
    assert x >= 1
    z = Q(x-1, x+1)
    lo = 2 * sum(z**(2*i+1) / (2*i+1) for i in range(16))
    return lo, lo + 2*z**33/(33*(1-z*z))


def margins():
    u, v = log_bound(2)
    w, z = log_bound(3)
    amin, amax = 3*w/(4*v), 3*z/(4*u)
    half_min, half_max = 2*u/z, 2*v/w
    for cmin, cmax, dmin, dmax, lower, upper in [
        (2*half_min, 2*half_max, 4*half_min-4, 4*half_max-4, 31, 32),
        (half_min, half_max, half_min-1, half_max-1, 29, 30),
    ]:
        high = max(Q(0), cmax-1-dmin)
        low = max(Q(0), cmin-1-dmax)
        assert cmin-1-amax*high-log_bound(cmax)[1] > Q(lower, 1000)
        assert cmax-1-amin*low-log_bound(cmin)[0] < Q(upper, 1000)
        assert (cmax-1)/(32*Q(27, 10)) < Q(18, 1000)


def direct(y, d, a, b):
    """Weighted inverse tree by literal operations, denominator (a+b)^d."""
    state = [(y, 0, 1)]
    for _ in range(d):
        nxt = []
        for z, i, w in state:
            nxt.append((2*z, i, w*b))
            if z % 3 == 2:
                nxt.append(((2*z-1)//3, i+1, 3*a*w))
        state = nxt
    all_words, units = [0]*(d+1), [0]*(d+1)
    for z, i, w in state:
        all_words[i] += w
        if z % 3:
            units[i] += w
    return list(accumulate(all_words)), list(accumulate(units))


def cumulative(d, a, b):
    """Integer-valued cumulative binomial masses, without their denominator."""
    return [list(accumulate(comb(m,k)*a**k*b**(m-k) for k in range(m+1)))
            for m in range(d+1)]


def masses(d, a, b):
    """Build rho from the ternary affine sum using the odd positions."""
    out = defaultdict(Counter)
    out[0, 0, 0][0] = 1
    out[0, 1, 0][0] = 3
    for t in range(1, d+1):
        for bits in product((0, 1), repeat=t-1):
            pos = [k for k, x in enumerate((*bits, 1), 1) if x]
            i = len(pos)
            num = sum(3**j * 2**(t-s) for j, s in enumerate(pos))
            for l in range(i-1, i+2):
                modulus = 3**l
                y = (num*pow(2**t, -1, modulus)) % modulus
                out[i, l, t][y] += modulus * a**i * b**(t-i)
    for (i, l, t), row in list(out.items()):
        if l > 0 and l >= i:
            folded = Counter()
            for y, v in row.items():
                folded[y % 3**(l-1)] += v
            assert folded == {y:3*v for y,v in out[i, l-1, t].items()}
    return out


def check(d, a, b):
    rho = masses(d, a, b)
    cum = cumulative(d, a, b)
    point_count = 0
    for y in range(3**(d+1)):
        all_words, units = direct(y, d, a, b)
        values = [0]*(d+1)
        extra = [0]*(d+1)
        for i in range(d+1):
            for t in range(i, d+1):
                mid = rho[i, i, t][y % 3**i]
                prev = rho[i, i-1, t][y % 3**(i-1)] if i else 0
                next_ = rho[i, i+1, t][y % 3**(i+1)]
                extra[i] += b**(d-t) * (next_ - mid)
                for k in range(i, d+1):
                    values[k] += (mid-prev) * cum[d-t][min(d-t, k-i)]
        assert values == all_words
        assert [2*x-z for x,z in zip(values, accumulate(extra))] == [3*x for x in units]
        point_count += d+1
    return point_count


def main():
    margins()
    points = sum(check(d, a, b) for d in range(7) for a, b in ((1, 3), (1, 2), (1, 1)))
    print("M318 interval endpoints OK. M319 row centering OK.")
    print(f"M320 (10) and (11) both OK on {points} parameter/depth/root/cutoff tuples.")
    print("Finite identities only. proves_collatz=false")


if __name__ == "__main__":
    main()


def test_conditioned_rows_and_weighted_trees():
    margins()
    assert sum(check(d, a, b) for d in range(7)
               for a, b in ((1, 3), (1, 2), (1, 1))) == 63972
