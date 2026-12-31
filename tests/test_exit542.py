"""Finite checks for the unsigned exit criterion and its source inequality."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb


def T(x):
    return (3*x+1)//2 if x & 1 else x//2


def direct(x, Y):
    seen = set()
    while x not in seen and x < 2*Y:
        seen.add(x)
        x = T(x)
    if x in seen:
        return None
    return len(seen), x


def odd_clock(x, Y):
    t = 0
    while x % 2 == 0:
        t += 1
        x //= 2
    seen = set()
    while 3*x+1 < 4*Y:
        if x in seen:
            return None
        seen.add(x)
        w = 3*x+1
        a = (w & -w).bit_length()-1
        x, t = w >> a, t+a
    return t+1, (3*x+1)//2


def reverse_table(Y):
    rows = Counter()
    for z in range(2*Y, 3*Y):
        frontier = {z}
        for s in range(1, 2*Y):
            pred = set()
            for v in frontier:
                if v < Y:
                    pred.add(2*v)
                if v % 3 == 2:
                    pred.add((2*v-1)//3)
            if not pred:
                break
            rows[s, z] = sum(x >= Y for x in pred)
            frontier = pred
    return rows


def test_stopping_times_and_reverse_frontier():
    for Y in range(2, 161):
        data = Counter()
        for x in range(Y, 2*Y):
            out = direct(x, Y)
            assert out == odd_clock(x, Y)
            if out:
                data[out] += 1
        assert data == reverse_table(Y)
    assert direct(3, 3) == (2, 8)
    assert direct(1, 1) == (1, 2)


def pi(n, t):
    if n == 0:
        return F(t == 0)
    return F(comb(t-1, n-1), 1 << t) if t >= n else F(0)


def parents(y, t):
    for d in range(1, t+1):
        x, r = divmod((y << d)-1, 3)
        if r == 0:
            yield x, d


@lru_cache(None)
def tilted(n, y, t):
    if n == 0:
        return F(t == 0, y)
    return sum((F(3*x, 3*x+1)*tilted(n-1, x, t-d)
                for x, d in parents(y, t)), F())


@lru_cache(None)
def beta(n, y, t):
    if n == 0:
        return F(t == 0, y)
    if y < 2*3**n:
        return F()
    return tilted(n, y, t)-sum(pi(1, d)*tilted(n-1, y, t-d)
                                for d in range(1, t+1))


@lru_cache(None)
def J(n, y, t):
    return sum(pi(n-k, t-u)*beta(k, y, u)
               for k in range(n+1) for u in range(t+1))


@lru_cache(None)
def source(i, y, t):
    return (sum(beta(i-1, x, t-d) for x, d in parents(y, t))
            - beta(i, y, t) - (pi(1, t)/y if i == 1 else 0))


def test_truncated_telescope_and_upper_bound():
    strict = count = 0
    for Y in (4, 9, 15, 32):
        @lru_cache(None)
        def paths(j, w, t):
            if not j:
                return ((w, t),)
            return tuple(a for x, d in parents(w, t) if 3*x+1 < 4*Y
                         for a in paths(j-1, x, t-d))

        for w in range(1, 2*Y, 2):
            if 3*w+1 < 4*Y:
                continue
            for n in range(5):
                for t in range(n, 10):
                    m = sum(2*3**k <= w for k in range(1, n+1))
                    base = J(n, w, t)
                    assert base == sum(pi(n-m, t-u)*tilted(m, w, u)
                                       for u in range(t+1))
                    bound = exact = base
                    for j in range(n):
                        for v, cap in paths(j, w, t):
                            for i in range(1, n-j+1):
                                for u in range(cap+1):
                                    add = source(i, v, u)*pi(n-i-j, cap-u)
                                    exact += add
                                    bound += abs(add)
                            loss = sum(J(n-j-1, x, cap-d)
                                       for x, d in parents(v, cap) if 3*x+1 >= 4*Y)
                            assert loss >= 0
                            exact -= loss
                    assert exact == sum(F(1, u) for u, b in paths(n, w, t) if b == 0)
                    assert 0 <= exact <= bound
                    strict += (bound > exact)
                    count += 1
    assert count > 500 and strict > 30


def test_adversarial_words():
    words = {"11101", "1100"}
    for n in range(1, 6):
        words.update(map("".join, product(("110", "111"), repeat=n)))
        words.update("11101"*n+"1100"*j for j in range(1, 5))
    starts = {2**m-1 for m in range(2, 18)} | {8**m-5 for m in range(1, 8)}
    for word in words:
        a = 0
        q = 0
        for j, b in enumerate(word):
            if b == "1":
                a = 3*a + 2**j
                q += 1
        N = 1 << len(word)
        x = -a * pow(3**q, -1, N) % N
        starts.update([x, x+N])
    for x in starts:
        for Y in (x, x//2+1, (3*x+1)//4):
            assert direct(x, Y) == odd_clock(x, Y)


def tabulate(m):
    Y = 1 << m
    daily, by_site = Counter(), defaultdict(Counter)
    for x in range(Y, 2*Y):
        out = odd_clock(x, Y)
        if out and out[0] >= m:
            s, z = out
            daily[s] += 1
            by_site[z][s] += 1
    return (m, sum(daily.values()), max(daily.values(), default=0),
            sum(max(c.values()) for c in by_site.values()))


def inverse_max(n):
    # Split at the unique time of the maximum. Count a reversed
    # strict-positive prefix and a strict-negative suffix separately.
    a = [1]
    b = [1]
    rows = [{0: 1}, {0: 1}]
    p3 = [3**j for j in range(n+1)]
    for j in range(1, n+1):
        for side in range(2):
            new = Counter()
            for q, num in rows[side].items():
                for k in (q, q+1):
                    if (p3[k] < 1 << j) == bool(side):
                        new[k] += num
            rows[side] = new
        a.append(sum(num*p3[j-q] for q, num in rows[0].items()))
        b.append(sum(rows[1].values()))
    return F(sum((a[j]*b[n-j]*p3[n-j]) << j for j in range(n+1)), 6**n)


def test_inverse_max_and_survival_constant():
    for n in range(11):
        total = F()
        for bits in product((0, 1), repeat=n):
            w = peak = F(1)
            for bit in bits:
                w *= F(3**bit, 2)
                peak = max(peak, w)
            total += 1/peak
        assert total / (1 << n) == inverse_max(n)
    assert (4*(F(29, 30)**2-F(1, 2)))**2 > 3
    n = 1200
    upper = F(2, 3)*inverse_max(n)
    lower = upper-20*F(29, 30)**(n+1)
    assert F(395321733406793, 10**15) < lower
    assert upper < F(395321733406794, 10**15)


if __name__ == "__main__":
    for j in (5, 8, 10, 12, 14, 16, 18):
        print(*tabulate(j))
