"""Exact finite identities underlying M535–538. No asymptotic assertions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def words(n, t):
    for cuts in combinations(range(1, t), n - 1):
        yield tuple(v - u for u, v in zip((0,) + cuts, cuts + (t,)))


def test_record_increment_under_fixed_sum():
    # W_i - W_j > 0 exactly when 2**(S_i-S_j)>3**(i-j).
    # Keep both coefficients of 1 and log_2 3 separately.
    for t in range(1, 15):
        for n in range(1, t+1):
            a, b = 0, 0
            for g in words(n, t):
                r, h = 0, 0
                for i in range(1, n):
                    r += g[i-1]
                    if 2**(r-sum(g[:h])) > 3**(i-h):
                        h = i
                gap = sum(g[h:])
                if 2**gap > 3**(n-h):
                    a += gap
                    b += n-h
            count = comb(t-1, n-1) if 2**t > 3**n else 0
            assert n*a == t*count and b == count


def forward(x, depth):
    for _ in range(depth):
        z = 3*x+1
        g = (z & -z).bit_length()-1
        x = z >> g
        yield x, g


def test_first_downcrossing_by_inverse_intervals():
    for y in (2, 5, 12, 21):
        times = Counter()
        for x in range(1, y*2**9+1, 2):
            if x <= y:
                continue
            t = 0
            for j, (v, g) in enumerate(forward(x, 9), 1):
                t += g
                if t > 9:
                    break
                if v <= y:
                    times[j, t] += F(1, x)
                    break
        other = Counter()
        for t in range(1, 10):
            for j in range(1, t+1):
                for word in words(j, t):
                    a, b, d, lower = 1, 0, 1, y
                    for g in word:
                        lower = max(lower, (d*y-b)//a)
                        a, b, d = 3*a, 3*b+d, d << g
                    z = ((d-b)*pow(a, -1, 2*d)) % (2*d)
                    while z <= lower:
                        z += 2*d
                    for x in range(z, (d*y-b)//a+1, 2*d):
                        other[j, t] += F(1, x)
        assert times == other


def test_killed_geometric_difference_and_first_exit():
    # A finite seed suffices for checking the linear identities.  No unsigned
    # Counter addition/subtraction, which would discard negative entries.
    def push(data, keep, damp=False):
        out = Counter()
        for (x, t), v in data.items():
            y, g = next(forward(x, 1))
            if t+g <= 14 and keep(y):
                out[y, t+g] += v * (F(3*x, 3*x+1) if damp else 1)
        return out

    def select(data, keep):
        return Counter({k: v for k, v in data.items() if keep(k[0])})

    def q(data):
        out = Counter()
        for (x, t), v in data.items():
            for g in range(1, 15-t):
                out[x, t+g] += v / 2**g
        return out

    def diff(left, right):
        out = left.copy()
        out.subtract(right)
        return out

    def any_site(_):
        return True

    seed = Counter({(x, 0): F(1, x) for x in range(1, 151, 2)})
    for y in (2, 7, 16, 29):
        def high(x):
            return x > y

        def low(x):
            return x <= y

        top = select(seed, high)
        raw, damp, beta = seed, seed, seed
        prev_residual, transported, old_exit = Counter(), Counter(), Counter()
        killed_delta = top
        for n in range(1, 7):
            first = push(top, low)
            assert diff(first, q(old_exit)) == push(killed_delta, low)
            new_raw = push(raw, any_site)
            new_damp = push(damp, any_site, True)
            new_top = push(top, high)
            new_beta = select(diff(new_damp, q(damp)), lambda v: v >= 2*3**n)
            residual = diff(diff(new_raw, q(raw)), new_beta)
            source = diff(residual, push(prev_residual, any_site))
            crossing = push(select(beta, low), high)
            transported = push(transported, high)
            transported.update(select(source, high))
            transported.subtract(crossing)
            killed_delta = diff(new_top, q(top))
            assert diff(killed_delta, select(new_beta, high)) == transported
            top, beta, prev_residual = new_top, new_beta, residual
            raw, damp, old_exit = new_raw, new_damp, first


def test_signed_cutoff_identity_and_start_boundary():
    # Only sum a finite part of each side.  The two signed corrections
    # are checked start by start, including starts larger than 2**s.
    crossings = exits = 0
    for x in range(1, 2200, 2):
        times, odds = [0], [x]
        for v, g in forward(x, 6):
            times.append(times[-1]+g)
            odds.append(v)
        for n in range(2, 7):
            for y in (2, 2**n):
                upper = max(2**(n+1)*y, 40)
                a = min(odds[:n]) > y
                a_next = a and odds[n] > y
                prev, cur = odds[n-1] < upper, odds[n] < upper
                crossings += int(prev != cur)
                exits += int(a and not a_next)
                for s in range(n, 11):
                    chi = (times[n] <= s) + (times[n] == s)
                    sign = int(times[n-1] < s <= times[n])*(2*(s == times[n])-1)
                    k = cur*a_next*chi - prev*a*(times[n-1] < s)
                    assert k == a*prev*sign + (cur-prev)*chi - (a-a_next)*chi
                    assert (prev-(x < 2**s))*sign*(1-a) == 0
    assert crossings > 0 and exits > 0
