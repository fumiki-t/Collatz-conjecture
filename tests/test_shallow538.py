"""Exact telescope in M538 corollary against independent direct T steps."""
from collections import Counter
from fractions import Fraction as F
from math import comb


def test_shallow_entry_telescope():
    max_s, nmax = 11, 6

    def trajectory(x):
        oddtimes = []
        for s in range(max_s+1):
            yield x, len(oddtimes)
            if x % 2:
                oddtimes.append(s)
                x = 3*x+1
            x //= 2

    def chi(r):
        return int(r >= 0) + int(r == 0)

    def smooth(k, r):
        return sum(F(comb(t-1, k-1)*chi(r-t), 1 << t)
                   for t in range(k, r+1))

    for Y in [2, 4, 7, 16, 29]:
        obs, source = Counter(), Counter()
        for x in range(1+2*((Y+1)//2), 1 << max_s, 2):
            seen = False
            for s, (v, n) in enumerate(trajectory(x)):
                if n > nmax:
                    break
                if seen and x < 1 << s and 1 << n >= Y:
                    obs[s, n] += F(2*(v % 2)-1, x)
                if not seen and v % 2 and v <= Y:
                    seen = True
                    assert n > 0
                    source[n, v, s] += F(1, x)
                    for g in range(1, max_s+1-s):
                        source[n+1, v, s+g] -= F(1, x << g)

        theo = Counter()
        for (i, y, t), a in source.items():
            times = [s for s, (v, _) in enumerate(trajectory(y)) if v % 2]
            for n in range(i+1, nmax+1):
                if 1 << n < Y:
                    continue
                k = n-i
                offset = times[k] if k < len(times) else max_s+1
                for s in range(t, max_s+1):
                    theo[s, n] += a * (chi(s-t-offset)-smooth(k, s-t))
        assert obs == theo
