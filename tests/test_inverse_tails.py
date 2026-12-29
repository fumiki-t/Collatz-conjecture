"""Small exact regressions for M181--M190, not an asymptotic verifier."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def trace(x, n):
    w = ""
    for _ in range(n):
        w += str(x % 2)
        x = (3*x+1 if x % 2 else x)//2
    return x, w


def lift(w):
    a = 0
    for i, c in enumerate(w):
        if trace(a, i)[0] % 2 != int(c):
            a += 2**i
    return a or 2**len(w)


def inverse(y, n):
    yield y, ""
    if n:
        for a, w in inverse(2*y, n-1):
            yield a, "0"+w
        if y % 3 == 2:
            for a, w in inverse((2*y-1)//3, n-1):
                yield a, "1"+w


def gain(w):
    return F(3**w.count("1"), 2**len(w))


def words(n):
    for i in range(n+1):
        for w in product("01", repeat=i):
            yield "".join(w)


def image(w, x):
    for c in w:
        x = F(3*x+1 if c == "1" else x, 2)
    return x


def test_m181_labels_before_repetition():
    for x in [27, 703, 871]:
        found = defaultdict(set)
        assert len({trace(x, j)[0] for j in range(14)}) == 14
        for j in range(1, 7):
            y, ref = trace(x, j)
            for u, w in inverse(y, 12):
                if w.count("1") != ref.count("1")+j:
                    continue
                for h in range(len(w)+1):
                    v, start = trace(u, h)
                    found[h, v, start.count("1")].add(j)
        assert found and all(len(a) == 1 for a in found.values())


def test_m182_periodic_laps_cannot_be_ignored():
    # Every even j can have the same source u=1, with different lap costs.
    for j in range(2, 30, 2):
        l = 3*j
        y, w = trace(1, l)
        z, ref = trace(1, j)
        assert y == z == 1 and w.count("1") == ref.count("1")+j
        assert gain(w) == F(3, 4)**(3*j//2)


def test_m183_disjoint_identity_with_lex_ties():
    n = 7
    mod = 3**n
    wins = Counter()
    ties = 0
    for y in range(mod):
        options = [w[::-1] for _, w in inverse(y, n)]
        top = max(map(gain, options))
        ww = [w for w in options if gain(w) == top]
        ties += len(ww) > 1
        wins[min(ww)] += 1
    assert ties == 0  # all lengths up to 7, including the empty word
    fixed = [w[::-1] for _, w in inverse(1, n) if len(w) == n]
    same = sorted(w for w in fixed if gain(w) == max(map(gain, fixed)))
    assert same == ["0101010", "1100010"]
    assert wins[same[0]] == 0 and wins[same[1]] == 0
    # Independent affine cylinder enumeration in forward order.
    seen = set()
    total = F(0)
    for w in sorted(words(n), key=lambda t: (-gain(t), t)):
        q = w.count("1")
        d = 3**q
        b = image(w, 0)
        a = (b.numerator*pow(b.denominator, -1, d)) % d
        legal = set(range(a, mod, d))
        count = len(legal-seen)
        assert count == wins[w]
        prob = F(3**q, 4**len(w))
        total += prob * F(count, len(legal)) / gain(w)**2
        seen.update(legal)
    assert total == 1


def test_m184_same_start_mark_on_each_subclass():
    for w in words(6):
        q = w.count("1")
        b = image(w, 0)
        r = (b.numerator*pow(b.denominator, -1, 3**q)) % 3**q
        vals = [(r+i*3**q-b)/gain(w) for i in range(9)]
        assert {v.numerator*pow(v.denominator, -1, 9) % 9 for v in vals} == set(range(9))


def test_m185_short_unit_paths():
    for y in range(1, 300):
        if y % 3 == 0:
            continue
        v = y
        for h in range(1, 13):
            e = next(i for i in range(1, 5) if 2**i*v % 9 in (4, 7))
            u = (2**e*v-1)//3
            assert trace(u, e) == (v, "1"+"0"*(e-1))
            assert u % 3
            v = u


def first(w, bound):
    return gain(w) > bound and all(gain(w[:i]) <= bound for i in range(len(w)))


def test_m186_overlapping_stopped_cylinders():
    assert {w for _, w in inverse(20, 6) if first(w, 1)} == {"1", "001111"}
    for n in [4, 6, 8]:
        for bound in [1, 2, 3]:
            hits = [w for w in words(n) if first(w, bound)]
            assert sum(gain(w)**2/3**w.count("1") for w in hits) <= 1
            assert all(gain(w) <= F(3, 2)*bound for w in hits)


def test_m187_shifts_and_late_crossings():
    for m in range(1, 7):
        d = 3**m
        U = d+5
        active = {y for y in range(d) if any(gain(w) > 2 for _, w in inverse(y, m))}
        for b in [1, 2, 16]:
            for z in [0, 1, 8, 31]:
                count = sum((s+b*z) % d in active for s in range(1, 2*U+1))
                assert count*4 <= 2*U+d
        delayed = [w for w in words(10) if len(w) > m and first(w, 3)
                   and max(gain(w[:i]) for i in range(m+1)) <= 2]
        fair = sum(F(1, 2**len(w)) for w in delayed)
        tilt = sum(F(3**w.count("1"), 4**m) for w in words(m)
                   if len(w) == m and gain(w) <= 2)
        assert 3*fair <= tilt


def test_m188_cut_translations():
    xs = [1, 7, 27, 703]
    for m in range(1, 10):
        xs.extend([2**m-1, 8**m-5])
    for r in range(1, 5):
        xs.extend(lift("".join(w)) for w in product(("110", "111"), repeat=r))
        xs.extend(lift("11101"*r+"1100"*s) for s in range(1, 5))
    hits = 0
    for x in xs:
        for j in range(1, 5):
            y, w = trace(x, j)
            r = j+w.count("1")
            for u, t in inverse(y, 10):
                if t.count("1") != r or t[-1] != "1":
                    continue
                hits += 1
                assert trace(u, len(t)) == (y, t[::-1])
                for i in (1, 5):
                    z = x+6**j*i
                    assert trace(u+2**len(t)*i, len(t)) == (trace(z, j)[0], t[::-1])
    assert hits > 300


def test_m189_cut_does_not_depend_on_later_time():
    for x in [27, 703]:
        lags = {}
        for m in range(1, 12):
            y, w = trace(x, m)
            for u, t in inverse(y, m+4):
                if t.count("1") == w.count("1") and t.endswith("1"):
                    assert lags.setdefault(u, len(t)-m) == len(t)-m
                    assert u <= y/gain(t)
        assert len(lags) > 1


def test_m190_physical_slope_and_period():
    for h in range(1, 8):
        assert {pow(2, i, 3**h) for i in range(2*3**(h-1))} == {
            v for v in range(3**h) if v % 3}
    for x in [7, 27, 703]:
        m = 14
        z = x+2**m
        y, w = trace(z, m)
        hits = 0
        for u, t in inverse(y, m+3):
            if u >= z or t.count("1") <= w.count("1"):
                continue
            cut = t.index("1", 0) + 1
            while t[:cut].count("1") < w.count("1"):
                cut = t.index("1", cut)+1
            if len(t)-cut <= m-2:
                hits += 1
                assert gain(t[cut:]) >= F(2)**(cut-m-1)
        assert hits > 0


def offsets(x, t):
    y, w = trace(x, t)
    return y/gain(w)-x, w


def test_m191_short_prefix_budget():
    for center in [F(51, 2), F(515, 3), F(513)]:
        seen = {}
        for u in range(1, int(center)+1):
            dist = center-u
            if dist < 1:
                continue
            h = (dist.numerator//dist.denominator).bit_length()-1
            for t in range(1, 26):
                d, w = offsets(u, t)
                if d < dist:
                    continue
                a = w[:h].count("1")
                z = w.count("0")
                assert h < z and 2**(h+1)*3**a < 3*2**(z+a)
                assert seen.setdefault(w[:h], u) == u
        assert seen


def test_m192_pointwise_copy_budget():
    events = Counter()
    for b in [1, 3, 7, 11, 27, 31, 63, 167, 703]:
        for m in [8, 11, 13]:
            y, w = trace(b, m)
            k = w.count("1")
            A = y/gain(w)
            a = (int(-(-A//1))-1).bit_length()
            H = 5
            floor = max(i for i in range(H+1) if 3**i <= 2**H)
            if m < a+H-floor+2 or b > 2**(m-1):
                continue
            target = y+3**k
            groups = {}
            for u, v in inverse(target, m+H):
                if u >= b+2**m:
                    continue
                e, q = len(v)-m, v.count("1")-k
                slope = F(2)**e/F(3)**q
                assert slope < 2
                P = slope*2**m
                if q <= 0:
                    assert 0 < u-P < 2*A and e <= 0
                    events["short"] += 1
                    continue
                assert -a <= e <= H and q <= e+a
                if u >= P:
                    assert u-P < 2*A
                    events["right"] += 1
                    continue
                events["left"] += 1
                if P-u >= 1:
                    h = int(P-u).bit_length()-1
                    i = trace(u, h)[1].count("1")
                    r = e+a-q
                    assert h < r and 2**(h+1)*3**i < 3*2**(r+i)
                    label = e, q, h, u % 2**h
                    assert groups.setdefault(label, u) == u
                    events["prefix"] += 1
    assert set(events) == {"left", "right", "short", "prefix"}


def test_m193_center_and_both_budgets():
    groups = defaultdict(set)
    for u in range(1, 161):
        for t in range(1, 20):
            d, w = offsets(u, t)
            for dist in (d, d/2):
                if dist < 1:
                    continue
                h = int(dist).bit_length()-1
                v, prefix = trace(u, h)
                a = prefix.count("1")
                center = u+dist
                transformed = center*gain(prefix)
                delta, suffix = offsets(v, t-h)
                assert F(2, 3)*3**a < transformed-v < 2*3**a
                assert transformed-v <= delta
                assert v/gain(prefix)-u == offsets(u, h)[0]
                assert h-a+suffix.count("0") == w.count("0")
                groups[center, h, a, v].add(u)
    assert max(map(len, groups.values())) > 1


def test_m194_strict_entropy_bound():
    assert 7**80 < 2**39 * 5**80 and 5**40 < 2**93
    assert 3**12 > 2**19 and 3**5 < 2**8
    a, b, c = F(19, 12), F(39, 80), F(53, 40)
    disc = (c-a*b+F(2, 3))**2 + 4*a*c*(b-F(2, 3))
    assert disc == F(-1599, 102400)
