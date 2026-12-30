"""Integer regression tests of M340–M344, M349–M351. No asymptotic test."""

from collections import Counter, defaultdict
from itertools import product


def trajectory(x, n):
    values, counts = [x], [0]
    for _ in range(n):
        e = x % 2
        x = (3*x+1)//2 if e else x//2
        values.append(x)
        counts.append(counts[-1]+e)
    return values, counts


def code(w):
    q = c = 0
    for h, e in enumerate(w):
        q += e
        c = (3*c + 2**h) if e else c
    return q, c


def central(x, m):
    return (x + m//2) % m - m//2


def test_record_segments_and_telescope():
    # One short gap between the two long intervals. Recover both
    # nonzero coefficients independently from centered representatives.
    for word, cut in [("11010"*8, 20), ("01101"*16, 30), ("10110"*12, 40)]:
        n, r = len(word), 5
        w = tuple(map(int, word))
        q = [sum(w[:i]) for i in range(n+1)]
        modulus = 2**(n+r)
        d = pow(3**q[-1] - 2**(n-cut)*3**q[cut], -1, modulus)
        z = {}
        for t in range(0, n+1, 2):
            m = 2**(n+r-t)
            z[t] = central(3 * pow(d * 3**(1+q[t]), -1, m), m)
        differences = {t: 3**(q[t+2]-q[t])*z[t+2]-z[t] for t in range(0, n, 2)}
        assert {t for t, c in differences.items() if c} <= set(range(cut, cut+r))
        groups = defaultdict(set)
        for t in z:
            if cut < t < cut+r:
                continue
            groups[t >= cut+r].add(3**q[t]*z[t])
        (f0,), (f1,) = map(tuple, (groups[False], groups[True]))
        m0, rem = divmod(d*f0-1, 2**n)
        assert not rem and m0 % 2**r == 0
        m1, rem = divmod(f1-f0, 2**(n-cut)*3**q[cut])
        assert not rem and m1 == 1
        assert f1 == 3**q[n]
        _, c = code(w)
        i = ((-c * pow(f1, -1, 2**n)-1) * pow(d, -1, 2**n)) % 2**n
        xs, qs = trajectory(1+d*i, n)
        assert qs == q
        assert (xs[n]-m0*i-xs[cut])*2**n == f0+i+c-code(w[:cut])[1]*2**(n-cut)


def test_aligned_input_parities():
    for n in range(1, 5):
        for coeffs, offset in [((1, 3), 7), ((-7, 5, 3), -2), ((3, -1, 5), 17)]:
            observed = {}
            for xs in product(range(1, 2**n+1), repeat=len(coeffs)):
                y = (sum(a*x for a, x in zip(coeffs, xs))+offset)*pow(5, -1, 2**n)
                y %= 2**n
                records = [trajectory(x, n)[0] for x in (*xs, y)]
                for j in range(n):
                    key = j, tuple(x % (2**j) for x in xs)
                    flag = sum(row[j] for row in records) % 2
                    assert observed.setdefault(key, flag) == flag


def test_type_one_lift():
    n, h, q = 12, 6, 7
    d = pow(3**q, -1, 2**(n+h))
    ends = Counter()
    for j in range(2**n):
        vals, qs = trajectory(1+d*j, n)
        if qs[-1] == q:
            ends[vals[n] % 2**h] += 1
    end, size = ends.most_common(1)[0]
    assert size > 100
    w = ((-1-end)*pow(3**q, -1, 2**h)) % 2**h
    shifted = [trajectory(1+d*j+2**n*w, n+h)[1] for j in range(2**n)]
    assert sum(qs[n] == q and qs[-1] == q+h for qs in shifted) >= size


def test_type_two_lift():
    n, h, q = 12, 6, 8
    # Negative ell, positive and negative slope shift, unequal prefix lengths.
    for L, ell in [(8, 2), (12, -1), (13, 1), (8, 3), (9, 1)]:
        modulus = 2**(n+h)
        d = pow(3**q - (1 << L)*pow(3, ell, modulus), -1, modulus)
        t = max(0, n-L)
        k = L-(n-t)
        groups = defaultdict(list)
        f = 3
        for j in range(2**n):
            xs, qs = trajectory(1+d*j, n)
            if qs[n] != q:
                continue
            l = ell-qs[t]
            prefix = tuple(x % 2 for x in xs[t:t+f])
            e = f+k
            Q = sum(prefix)-l
            if not 0 <= Q <= e < h:
                continue
            b = (xs[n]-2**k*pow(3, l, 2**h)*xs[t]) % 2**h
            groups[l, prefix, b].append(j)
        (l, prefix, b), indices = max(groups.items(), key=lambda pair: len(pair[1]))
        assert len(indices) >= 3
        e, Q = f+k, sum(prefix)-l
        output = (1,)*Q+(0,)*(e-Q)
        b_star = (2**k*code(prefix)[1]-code(output)[1])*pow(3**Q, -1, 2**h)
        lift = ((b_star-b)*pow(3**q, -1, 2**h)) % 2**h
        for j in indices:
            shifted, counts = trajectory(1+d*j+2**n*lift, n+h)
            bits = tuple(x % 2 for x in shifted)
            assert counts[n] == q and bits[n:n+e] == output
            assert bits[n+e:n+h] == bits[t+f:t+f+h-e]


def test_frequency_and_union_constants():
    assert 3**4096 > 100000**98 * 2**4096
    assert 100012**3200 < 2*100000**3200
    assert 3**53 < 2**85 and 3**53 > 2**83
    # Hoeffding coefficient 2 delta^2 / 25 exceeds ln(2) * 2^(-27.5).
    assert (2*10)**2 * 2**7 > (25*7)**2
    assert 2**16 * 33 < 2**22
    assert 4096*80+6 < 400000


def test_noncoalescent_sharpness():
    for l in range(1, 8):
        for q in range(l + 1):
            words = [w for w in product((0, 1), repeat=l) if sum(w) == q]
            h = 2*l + 6
            d = 3**q * pow(2**(l+2)-3**(q+1), -1, 2**h) % 2**h
            for u, v in product(words, repeat=2):
                p, r = (1, 0), (0, 1)
                w = p+u+p+v+p
                t, c = code(w)
                x = -c * pow(3**t, -1, 2**h) % 2**h
                a, b = (trajectory(y, h)[0] for y in (x, x+d))
                assert tuple(y % 2 for y in a[:-1]) == w
                assert tuple(y % 2 for y in b[:-1]) == r+u+r+v+r
                assert all(i != j for i, j in zip(a, b))


def test_adversarial_orbits_and_affine_ledger():
    words = {"11101", "1100"}
    words.update("11101"*r + "1100"*s for r, s in product(range(6), repeat=2))
    words.update("".join(blocks) for k in range(1, 7)
                 for blocks in product(("110", "111"), repeat=k))
    runs = []
    for m in range(1, 100):
        runs.extend([(2**m-1, 3*m), (8**m-5, 3*m)])
    for w in words:
        q, c = code(tuple(map(int, w)))
        x = (-c*pow(3**q, -1, 2**len(w))) % 2**len(w) or 2**len(w)
        assert ''.join(str(y % 2) for y in trajectory(x, len(w))[0][:-1]) == w
        runs.append((x, len(w)))
    for x, n in runs:
        xs, qs = trajectory(x, n)
        w = tuple(y % 2 for y in xs[:-1])
        q, c = code(w)
        assert q == qs[-1] and (xs[-1] << n) == 3**q*x+c
        k = next((i for i in range(1, n+1) if 3**qs[i] < 2**i), None)
        if k is not None and xs[k] >= x:
            assert 0 < (2**k-3**qs[k])*x <= code(w[:k])[1]
