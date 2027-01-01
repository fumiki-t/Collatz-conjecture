"""M776-784. Reversible coding and integer lifts, without real logarithms."""

from itertools import combinations, product, accumulate


def log_ratio(a, b):
    """floor(log2(a/b)), including a/b < 1."""
    k = a.bit_length() - b.bit_length()
    return k - ((a << max(0, -k)) < (b << max(0, k)))


def lift(vals, x_min):
    v, c = 0, 0
    for d in vals:
        c = 3*c + (1 << v)
        v += d
    m = 2 << v
    x = x_min + (((1 << v)-c)*pow(3, -len(vals), m)-x_min) % m
    return orbit(x, len(vals), vals)


def orbit(x, n, vals=None):
    y = [x]
    for i in range(n):
        a = 3*y[-1]+1
        d = (a & -a).bit_length()-1
        if vals is not None:
            assert vals[i] == d
        y.append(a >> d)
    return y


def no_return(y):
    return not any(y[j] > 2*y[i] and y[k] < y[i]
                   for i, j, k in combinations(range(len(y)), 3))


def encode(y, q):
    assert min(y) >= q*q
    n = len(y)
    v = [0]
    for x, z in zip(y, y[1:]):
        v.append(v[-1] + ((3*x+1)//z).bit_length()-1)
    bins = [log_ratio(x**q, y[0]**q) for x in y]
    stack, codes, pushed, popped = [], [], [], []
    for l in range(0, n, q):
        r = min(n, l+q)
        g, f = min(bins[l:]), min(bins[r-1:])+1
        e = log_ratio((y[l] << v[l])**q, (y[0]*3**l)**q)
        count = 0
        while stack and stack[-1] < f:
            popped.append(stack.pop())
            count += 1
        lo, hit, extra = [], [], []
        for i in range(l, r):
            b = bins[i]
            if b < f:
                assert b >= g
                lo.append((i, v[i]))
            elif not stack or b < stack[-1]:
                stack.append(b)
                pushed.append(b)
                hit.append((i, v[i]))
            else:
                assert stack[-1] <= b <= stack[-1]+q
                extra.append((i, v[i]))
        codes.append((g, f, e, count, lo, hit, extra))
    popped.extend(reversed(stack))
    assert popped == sorted(set(pushed))
    return n, sorted(pushed), codes, v


def decode(n, labels, codes, q):
    # Recover insertion labels from the two counts per block and sorted set.
    operations = []
    order = []
    for _, _, _, count, _, hit, _ in codes:
        for _ in range(count):
            order.append(operations.pop())
        start = len(order)+len(operations)
        operations.extend(range(start, start+len(hit)))
    order.extend(reversed(operations))
    assert sorted(order) == list(range(len(labels)))
    pushed = dict(zip(order, labels))
    pos, prev_e, ambiguities = 0, 0, 0
    stack, result = [], []
    for k, (g, f, e, count, lo, hit, extra) in enumerate(codes):
        assert 0 <= e-prev_e <= 1
        prev_e = e
        for _ in range(count):
            stack.pop()
        aux = dict(extra)
        entries = dict(hit)
        low = dict(lo)
        l, r = k*q, min(n, (k+1)*q)
        ambiguous = 0
        for i in range(l, r):
            if i in entries:
                stack.append(pushed[pos])
                pos += 1
                a, b = stack[-1], stack[-1]+1
                tag = entries[i]
                ambiguous = 0
            elif i in low:
                a, b, tag = g, f, low[i]
            else:
                a, b, tag = stack[-1], stack[-1]+q+1, aux[i]
            # Send just a candidate rank. An actual timestamp in lo/hit
            # must also be in its grid shortlist, handled by the same check.
            d = (3**(q*i)).bit_length()-1+e
            choices = range(-((b-1-d)//q), (d+2-a)//q+1)
            assert tag in choices
            if i in aux and len(choices) > 1:
                ambiguous += 1
                ambiguities += 1
                assert ambiguous <= 12
            result.append(choices[choices.index(tag)])
    return result, ambiguities


def test_stack_and_pop_order():
    samples = removals = pushes = ambiguous = 0
    for vals in product((1, 2, 3), repeat=7):
        y = lift(vals, 10**5)
        if not no_return(y):
            continue
        for q in (1, 2, 5, 12):
            n, labels, codes, original = encode(y, q)
            v, amb = decode(n, labels, codes, q)
            assert v == original == list(accumulate(vals, initial=0))
            samples += 1
            removals += sum(row[3] for row in codes)
            pushes += len(labels)
            ambiguous += amb
    assert samples > 500 and min(removals, pushes, ambiguous) > 0


def test_two_signs_freedom_and_ordinary_lifts():
    # 8/5 above alpha, 19/12 below. The rational line encodes endpoints.
    for a, u in ((8, 5), (19, 12)):
        m = 4
        n = m*u
        X = 16*3**n
        ends = set()
        for flags in product((0, 1), repeat=m):
            V = [(i*a)//u for i in range(n+1)]
            for j, bit in enumerate(flags, 1):
                V[j*u] -= bit
            word = [b-a0 for a0, b in zip(V, V[1:])]
            assert set(word) <= {1, 2}
            y = lift(word, X)
            assert y[0] < 2*X and max(y) < 4*min(y) and no_return(y)
            if 3**u < 2**a:
                assert all(z < 2*x for x, z in combinations(y, 2))
            else:
                assert all(x < 2*z for x, z in combinations(y, 2))
            ends.add(y[-1] % (2*3**n))
            for q in (2, 5, 12, 41):
                assert decode(*encode(y, q)[:3], q)[0] == V
        assert len(ends) == 1 << m


def test_affine_spacing_and_width_boundary():
    for n in range(1, 11):
        count = 0
        X = max(16, n*n)*3**n
        for vals in product((1, 2), repeat=n):
            y = lift(vals, X)
            z = lift(vals, y[0]+1)
            assert y[0] < 2*X
            t = sum(vals)
            for j in range(n+1):
                assert z[j]-y[j] == (2 << t)*3**j
                if j < n:
                    t -= vals[j]
            count += max(y) < 2*min(y)
        assert count == n+1


def truncated(h, tau):
    best = [0]
    for j in range(1, len(h)):
        best.append(max([best[-1]]+[best[i]+abs(h[j]-h[i])-tau
                                    for i in range(j)]))
    return best[-1]


def disjoint_count(h, unit):
    start = d = 0
    for k in range(len(h)):
        if any(h[j] > h[i]+unit and h[k] < h[i]
               for i, j in combinations(range(start, k), 2)):
            d += 1
            start = k+1
    return d


def test_overlapping_window_costs_and_all_tau():
    for h in product((0, 1, 3), repeat=7):
        for tau in (0, 1, 2, 4):
            scores = []
            for l in range(4):
                block = h[l:l+4]
                d = disjoint_count(block, 1)
                scores.append((1+tau)*d+truncated(block, tau))
            total = (1+tau)*disjoint_count(h, 1)+truncated(h, tau)
            assert sum(scores) <= 4*total
        assert truncated(h, 0) == sum(abs(a-b) for a, b in zip(h, h[1:]))


def test_named_adversarial_and_backtracking_cases():
    starts = [z for m in range(2, 18) for z in (2**m-1, 8**m-5)]
    for w in ([''.join(t) for t in product(('110', '111'), repeat=5)]
              + ['11101'*r+'1100'*s for r, s in product(range(1, 7), repeat=2)]):
        n = len(w)
        c = t = 0
        for i, a in enumerate(w):
            if a == '1':
                c = 3*c+2**i
                t += 1
        x = (1 << (n+32))+(-c*pow(3, -t, 1 << n)) % (1 << n)
        starts.append(x)
    seen = 0
    for x in starts+[1095, 7, 703]:
        y = orbit(x, 24)
        for l in range(0, 21, 5):
            block = y[l:l+5]
            if no_return(block) and min(block) >= 25:
                n, labels, codes, expected = encode(block, 5)
                assert decode(n, labels, codes, 5)[0] == expected
                seen += 1
    assert seen > 100
