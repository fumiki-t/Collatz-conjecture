"""M800–803. Exact comparisons in finite sign and rotation examples."""
from fractions import Fraction as F
from itertools import combinations, product
from bisect import bisect_left


def next_good(hi, hj, sign, gap):
    return (hj-hi)*sign > gap


def test_matching_every_sign_pattern_by_ranks():
    count = 0
    for h in product((0, 1, 3, 5), repeat=6):
        for pattern in product((-1, 1), repeat=3):
            # All lengths up to 3, including equality with the forbidden gap.
            ranks = []
            for j, x in enumerate(h):
                best = 0
                for i, r in enumerate(ranks):
                    if r < 3 and next_good(h[i], x, pattern[r], 1):
                        best = max(best, r+1)
                    # A previous, shorter prefix may also end here.
                    for s in range(min(3, r)):
                        if next_good(h[i], x, pattern[s], 1):
                            best = max(best, s+1)
                ranks.append(best)
                if best == 3:
                    break
            direct = any(all(next_good(h[i], h[t], s, 1)
                             for i, t, s in zip(ids, ids[1:], pattern))
                         for ids in combinations(range(6), 4))
            # The largest-rank-only recurrence is enough for existence:
            # a shorter prefix at i cannot improve on the global maximum.
            assert direct == (max(ranks) == 3)
            if not direct:
                for i, j in combinations(range(6), 2):
                    if ranks[i] == ranks[j]:
                        assert not next_good(h[i], h[j], pattern[ranks[i]], 1)
                count += 1
    assert count > 1000


def test_grid_occupancy_with_correction_and_sign():
    for start in (1, 3, 7, 27, 703, 1095, 2**100-1, 8**66-5):
        y = [start]
        for _ in range(99):
            t = 3*y[-1]+1
            y.append(t//(t & -t))
        for q in (2, 5, 12, 41):
            for sign in (1, -1):
                # Selected heights differ from running maximum by at most
                # 1/q in the downward direction. Test arbitrary subselections.
                h = [F(x**q)**sign for x in y]
                chosen = [0]
                for j, v in enumerate(h[1:], 1):
                    if j % 5 != 0 and 2*v >= max(h[i] for i in chosen):
                        chosen.append(j)
                peak = min(h[i] for i in chosen)
                for l in range(0, len(y), q):
                    r = min(l+q, len(y))
                    hits = [i for i in chosen if l <= i < r]
                    new = max([peak]+[h[i] for i in hits])
                    correction = F(1)
                    for i in range(l, r-1):
                        correction *= F(3*y[i]+1, 3*y[i])**q
                    # #hits <= 1+q(peak advance + gap + local correction)+2
                    assert F(2)**(len(hits)-4) <= new*correction/peak
                    peak = new


def test_consecutive_denominators_and_both_monotone_directions():
    den = (1, 2, 5, 12, 41, 53, 306, 665)
    num = (2, 3, 8, 19, 65, 84, 485, 1054)
    for i in range(len(den)-1):
        a, q, w = num[i], den[i], den[i+1]
        assert abs(a*w-q*num[i+1]) == 1
        assert 2**(a*w-1) < 3**(q*w) < 2**(a*w+1)
    tails = [[], []]
    for n in range(1, 2601):
        t = 3**(n-1)
        point = F(t, 1 << (t.bit_length()-1))
        for seq, value in zip(tails, (point, -point)):
            j = bisect_left(seq, value)
            seq[j:j+1] = [value]
        if n <= 12:
            continue
        val, j = min((F(n, q)+q, i) for i, q in enumerate(den))
        r, q, Q = den[j-1:j+2]
        assert r*q <= n <= q*Q
        u, w, a = (q, Q, num[j]) if q*q <= n else (r, q, num[j-1])
        # Increasing arithmetic classes bound decreasing length and vice versa.
        opposite = tails[int(3**u > 2**a)]
        assert len(opposite) <= 2*u*((n+u*w-1)//(u*w))
        assert min(map(len, tails))*val <= 8*n
