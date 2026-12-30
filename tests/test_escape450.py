"""Exact finite checks of supporting identities in M450–454 only."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def shortcut(x):
    return (3*x + 1)//2 if x & 1 else x//2


def affine(word):
    """Obtain 2^length f(x) as slope times x plus a constant."""
    indices = [i for i, bit in enumerate(word) if bit]
    return 3**len(indices), sum(2**i * 3**k for k, i in enumerate(indices[::-1]))


def paired_state(s, j, word):
    k, d = s, j
    other = []
    for a in word:
        if not k:
            break
        b = (a+d) % 2
        other.append(b)
        k += a-b
        numerator = 3**a * d + 3**k * b - a
        assert numerator >= 0 and numerator % 2 == 0
        d = numerator//2
    return k, d, tuple(other)


def check_pair(s, j, word):
    k, d, other = paired_state(s, j, word)
    n = len(other)
    a, c = affine(word[:n])
    b, e = affine(other)
    assert a*3**s == 3**k*b
    assert c-a*j == 3**k*e - (2**n)*d
    if not k and not d:
        assert word[:n] != other


def test_coupled_affine_updates_and_adversarial_words():
    for s, j, word in product(range(1, 6), range(30), product((0, 1), repeat=7)):
        check_pair(s, j, word)
    for length in range(1, 7):
        families = [''.join(p) for p in product(('110', '111'), repeat=length)]
        families += ['11101'*a + '1100'*(length-a) for a in range(length+1)]
        for bits in families:
            for j in (2**length-1, 8**length-5, int(bits, 2)):
                check_pair(length, j, tuple(map(int, bits)))


def valuation(n):
    assert n > 0
    return (n & -n).bit_length()-1


def test_waiting_valuation_and_stopped_green_function():
    for k in range(1, 65):
        v = valuation(3**k - 1)
        assert v == (1 if k % 2 else 2+valuation(k))
        for d in range(0, 128, 2):
            values = [paired_state(k, d, (a,))[1] for a in (0, 1)]
            assert sum(bool(w and valuation(w) < v) for w in values) >= 1
            if d and valuation(d) < v:
                assert all(valuation(w) == valuation(d)-1 for w in values)
    for s in range(1, 13):
        end = 4*s
        for k in range(1, end):
            visits = [Fraction(2*min(i, k)*(end-max(i, k)), end)
                      for i in range(end+1)]
            assert visits[0] == visits[end] == 0
            for i in range(1, end):
                assert visits[i] == (i == k) + (visits[i-1]+visits[i+1])/2
                assert visits[i] <= 2*k


def rectangles(n, length):
    """Real units are 2^-n, ternary units are cylinders modulo 3^n."""
    modulus = 3**n
    inv = pow(2**n, -1, modulus)
    for word in product((0, 1), repeat=n):
        slope, base = affine(word)
        for z in range((base*inv) % slope, modulus, slope):
            yield z, base, base + slope*length


def union(rows):
    by_residue = defaultdict(list)
    for z, a, b in rows:
        by_residue[z].append((a, b))
    merged = []
    for z, intervals in by_residue.items():
        for a, b in sorted(intervals):
            if merged and merged[-1][0] == z and merged[-1][2] >= a:
                merged[-1] = (z, merged[-1][1], max(merged[-1][2], b))
            else:
                merged.append((z, a, b))
    return sorted(merged)


def test_image_volume_and_multiplicity_loss():
    losses = []
    for length in (1, 2, 5):
        for n in range(7):
            rows = list(rectangles(n, length))
            assert sum(b-a for z, a, b in rows) == length*6**n
            current = union(rows)
            size = sum(b-a for z, a, b in current)
            modulus = 3**(n+1)
            inv = pow(2, -1, modulus)
            def image(bit):
                # The two columns have different numbers of ternary lifts.
                for z, a, b in current:
                    d = 3**bit
                    low = ((d*z+bit)*inv) % (d*3**n)
                    for w in range(low, modulus, d*3**n):
                        yield w, d*a+bit*2**n, d*b+bit*2**n
            left, right = list(image(0)), list(image(1))
            assert union(left+right) == union(rectangles(n+1, length))
            next_size = sum(b-a for z, a, b in union(left+right))
            assert next_size <= 6*size
            hits = Counter()
            for column in [left, right]:
                for z, a, b in column:
                    hits[z, a] += 1
                    hits[z, b] -= 1
            overlap = prev = count = 0
            for z, position in sorted(hits):
                if count == 2:
                    overlap += position-prev
                count += hits[z, position]
                assert 0 <= count <= 2
                prev = position
            assert count == 0
            assert overlap == 6*size-next_size
            losses.append(overlap)
    assert max(losses) > 0


def test_reverse_gap_ternary_slice():
    for gaps in product(range(1, 5), repeat=5):
        times, total = [], 0
        for e in gaps:
            total += e
            times.append(total)
        endpoint = sum(3**r * Fraction(1, 2**i) for r, i in enumerate(times))
        outer = tuple(map(int, ''.join('0'*(e-1)+'1' for e in gaps)))
        for n in range(1, len(outer)+1):
            slope, offset = affine(outer[:n][::-1])
            tail = (2**n*endpoint-offset)/slope
            assert tail >= 0 and tail.denominator % 3 != 0
            assert (2**n*endpoint.numerator-offset*endpoint.denominator) % slope == 0


def test_nested_likelihood_bound_and_conditional_counts():
    for m in range(3, 10):
        X = 2**m
        rows = []
        values = list(range(X, 2*X))
        for _ in range(300):
            rows.append(values)
            if max(values) <= 2:
                break
            values = [shortcut(x) for x in values]
        assert max(rows[-1]) == 2
        for H in (2, 2**(m//2), X):
            minima = [Fraction(H) for _ in range(X)]
            bins = [i*H//X for i in range(X)]
            for values in rows:
                by_y = Counter(values)
                joint = Counter(zip(bins, values))
                for i, (b, y) in enumerate(zip(bins, values)):
                    minima[i] = min(minima[i], Fraction(H*joint[b, y], by_y[y]))
            for delta in [Fraction(k, 16) for k in range(1, 17)]:
                assert sum(z <= delta for z in minima) <= X*delta
            # Relative entropy of a restricted empirical distribution against
            # the unrestricted posterior, exponentiated to avoid logarithms.
            values = rows[min(6*m, len(rows)-1)]
            by_y = Counter(values)
            joint = Counter(zip(bins, values))
            kept = [i for i in range(X) if i % 5 != 1]
            by_label = Counter((values[i], i % 3) for i in kept)
            parts = Counter((bins[i], values[i], i % 3) for i in kept)
            lhs, rhs = 1, 1
            for (b, y, c), mass in parts.items():
                lhs *= (joint[b, y]*by_label[y, c])**mass
                rhs *= (by_y[y]*mass)**mass
            assert lhs <= rhs


def test_height_and_prefix_product_before_arrival():
    # Given the first arrival at a fixed odd target, recover every earlier
    # state from reverse gaps and the product of the discarded affine errors.
    cases = 0
    for x in range(5, 513):
        values = [x]
        for _ in range(300):
            if values[-1] in (1, 2, 5):
                break
            values.append(shortcut(values[-1]))
        if values[-1] != 5:
            continue
        cases += 1
        k = len(values)-1
        odds = [i for i in range(k) if values[i] & 1]
        n = len(odds)
        sums = [0]+[k-i for i in odds[::-1]]
        offsets = [Fraction(0)]
        for i in range(1, n+1):
            offsets.append(offsets[-1]+Fraction(3**(i-1), 2**sums[i]))
        odd_count, error = 0, Fraction(1)
        for t, y in enumerate(values):
            u, remaining = k-t, n-odd_count
            assert sums[remaining] <= u
            if remaining < n:
                assert u < sums[remaining+1]
            assert (5-offsets[remaining])*2**u == y*3**remaining
            assert y*2**t == x*3**odd_count*error
            if y & 1:
                odd_count += 1
                error *= Fraction(3*y+1, 3*y)
    assert cases > 400
