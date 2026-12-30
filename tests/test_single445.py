"""Exact finite checks for M445--M449. Synthetic cycles are rational."""
from fractions import Fraction as F
from itertools import product


def test_constants445():
    lower, upper = F(1054, 665), F(24727, 15601)
    assert 2**1054 < 3**665 and 2**24727 > 3**15601
    assert upper**2 < 3 and lower < upper
    exp = 4 - upper - 3 / upper - F(1000, 923) * (F(10, 99) - F(1, 1000))
    assert exp < F(413895, 10**6)
    assert 3**500 < 2**923 < F(3596, 1000)**500
    assert F(7599, 1000)**500 < 3**923


def test_cycles445():
    # Enumerate every admissible phase-layer choice and solve the odd
    # recurrence over rationals. All denominators divide the same odd h.
    a, b, length = 18, 11, 2
    h = 2**a - 3**b
    points = []
    for inner in product(range(2), repeat=b - 2*length - 1):
        layer = (1,) + inner + (1,) * (2*length)
        e = [2**layer[i*a % b] for i in range(b)]
        times = [i*a//b + layer[i*a % b] - 1 for i in range(b+1)]
        if any(t >= u for t, u in zip(times, times[1:])):
            continue
        y = [sum(3**(b-1-i)*2**times[i] for i in range(b))]
        for t, u in zip(times, times[1:]):
            out, rem = divmod(3*y[-1]+h, 2**(u-t))
            assert not rem and out % 2
            y.append(out)
        assert y[-1] == y[0]
        for i in range(b):
            s = i*a % b
            if s >= 2*length:
                continue
            past = {}
            prev = None
            for t in range(-b, 1):
                m, k = divmod(t*a+2*length, b)
                k -= 2*length
                w = e[(i+t) % b] // (2 if s+k < 0 else 1)
                z = w*y[(i+t) % b]
                assert w in (1, 2)
                if prev:
                    old_m, old_z, old_w = prev
                    assert 2**(m-old_m)*z == 3*old_z + old_w*h
                    if m-old_m == 1:
                        assert (old_w, w) != (2, 1)
                prev = m, z, w
                past[k] = w
            assert z == e[i]*y[i]
            points.append((s, z, past))
    assert len(points) > 30
    labels = {}
    for s, z, past in points:
        for r, u, other in points:
            if r < length <= s:
                assert min(k for k in past if past[k] != other[k]) == -s
                assert labels.setdefault(z-u, s) == s


def test_polynomial446():
    # Coefficients of (1-z^4)^3(1+z^3)-(1-z^5)^3.
    def multiply(a, b):
        out = [0] * (len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i+j] += x*y
        return out
    left = multiply([1, 0, 0, 0, -3, 0, 0, 0, 3, 0, 0, 0, -1],
                    [1, 0, 0, 1])
    for i, v in enumerate((1, -3, 3, -1)):
        left[5*i] -= v
    right = multiply([0, 0, 0, 1, -3, 3, -1], [1, 0, 0, 1, 0, 0, 1])
    assert left == right + [0, 0, 0]


def test_weighted_differences447():
    # One ternary pair and one binary symbol. All 63^2 nonempty subset pairs.
    # Check equality cases by polynomial expansion in x=2^p, y=3^p.
    # The remaining cases admit coarse rational bounds for the two weights.
    words = [(a,b,c) for a,b,c in product((1,2),repeat=3) if a <= b]
    sets = [[x for i,x in enumerate(words) if bit >> i & 1]
            for bit in range(1, 64)]
    for u, v in product(sets, repeat=2):
        diffs = {(a-d,b-e,c-f) for a,b,c in u for d,e,f in v}
        a0 = sum(a == b == 0 for a,b,c in diffs)
        b0 = sum(c == 0 for a,b,c in diffs)
        both = int((0,0,0) in diffs)
        # (3y-7) and (2x-3) are the excess masses above weight one.
        poly = (len(diffs)-7*a0-3*b0+21*both, 2*b0-14*both,
                3*a0-9*both, 6*both)
        if len(u) in (1,2,3,6) and poly == tuple(
                len(v) if i == len(u) else 0 for i in (1,2,3,6)):
            continue
        m = sum((1599 if a == b == 0 else 1000) * (1595 if c == 0 else 1000)
                for a,b,c in diffs)
        assert m**500 >= len(u)**423 * (10**6 * len(v))**500
    assert F(3595, 1000)**500 < 2**923
    # Unit weights fail already for two letters of the ternary alphabet.
    assert 3**500 < 2**923


def test_finite_prefixes448():
    # Actual ordinary integer trajectories. Only the local layer constraints
    # are imposed, not a return to the starting integer.
    for a, b, length in [(11,7,2), (18,11,2), (22,13,4)]:
        high, low = {}, set()
        for x in range(1, 2**15, 2):
            y, v, e = x, 0, []
            for i in range(10):
                phase = a*i % b
                power = 1 + v - a*i//b
                if power not in (0,1) or (phase >= b - 2*length and power == 0):
                    break
                e.append(2**power)
                z = y*e[-1]
                if length <= phase < 2*length and i < 9:
                    word = []
                    for j in range(1, i+1):
                        k = (2*length - j*a) % b - 2*length
                        word.append(0 if k > -length else
                                    e[i-j] // (2 if phase+k < 0 else 1))
                    assert word[-1] == 2
                    high.setdefault(tuple(word), set()).add(z)
                if phase < length and i >= 8:
                    low.add(z)
                y = 3*y + 1
                while y % 2 == 0:
                    y //= 2
                    v += 1
        assert len(high) >= 2 and low
        seen = {}
        for w in sorted(high, key=len):
            for z, u in product(high[w], low):
                old = seen.get(z-u, w)
                assert w[:len(old)] == old
                assert a*len(old) % b <= a*len(w) % b
                seen[z-u] = w


def test_tree_cut449():
    # Full binary tree, repeated terminations at some internal nodes.
    words = [w for d in range(1,10) for w in product((0,1),repeat=d)
             for _ in range(1+w[0]+w[-1])]
    threshold = 150
    mass = {}
    for w in words:
        for i in range(len(w)+1):
            mass[w[:i]] = mass.get(w[:i],0) + 1
    cut = [w for w in mass if w and mass[w] <= threshold < mass[w[:-1]]]
    retained = sum(mass[w] for w in cut)
    assert retained == sum(mass[w] <= threshold for w in words)
    assert retained > len(words)//2
    assert len(words)-retained <= 3*9*len(words)//threshold
    assert all(w == v or w[:len(v)] != v for w,v in product(cut,repeat=2))
    nu, eta = F(99,10), F(1,1000)
    a = F(24727,15601)
    exp = 4-a-3/a-1/nu+eta-F(77,923)*(1/nu**2-eta*(1-1/nu))
    assert exp < F(421462,10**6)


if __name__ == "__main__":
    test_constants445()
    test_cycles445()
    test_polynomial446()
    test_weighted_differences447()
    test_finite_prefixes448()
    test_tree_cut449()
    print("M445--M449: six exact checks passed")
