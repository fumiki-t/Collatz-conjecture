"""M607–611. Exact finite comparisons only, no asymptotic certification."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def shortcut(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def forward_counts(H):
    out = Counter()
    for x in range(1, H + 1):
        seen = set()
        while x <= H and x not in seen:
            seen.add(x)
            x = shortcut(x)
        if x > H:
            out[x] += 1
    return out


def integer_tree(n):
    seen = {}
    work = [(n, 0)]
    while work:
        z, prev = work.pop()
        choices = [2 * z]
        if z % 3 == 2:
            choices.append((2 * z - 1) // 3)
        for y in choices:
            if y < n:
                assert y not in seen and shortcut(y) == z
                seen[y] = max(prev, y)
                work.append((y, seen[y]))
    return seen


def test_area607_integer():
    hist = [forward_counts(H) for H in range(145)]
    for n in range(2, 146):
        peaks = integer_tree(n)
        for H in range(1, n):
            assert hist[H][n] == sum(p <= H for p in peaks.values())
        assert sum(hist[H][n] for H in range(1, n)) == sum(n - p for p in peaks.values())


def binary_peaks(n, k):
    """Formal homogeneous heights. Keep all trailing E at the final odd count."""
    work = [(n, 0, F(1), F(0))]
    peaks = []
    while work:
        z, j, h, past = work.pop()
        if j < k and z % 3 == 2:
            h1 = h * F(2, 3)
            peaks.append(max(h1, past))
            work.append(((2 * z - 1) // 3, j + 1, h1, max(h1, past)))
        if h * 2 < 1:
            peaks.append(max(h * 2, past))
            work.append((2 * z, j, h * 2, max(h * 2, past)))
    return peaks


def multiplicity(R):
    n = 0
    while 2 ** n <= F(3, 2) * R:
        n += 1
    return n


@lru_cache(None)
def gap_nodes(z, R, k):
    """D(log R,z) times R, cut at k further odd operations."""
    if R < 1:
        return 0
    ell = multiplicity(R)
    total = ell
    if k:
        for g in range(1, ell + 1):
            num = (z << g) - 1
            if num % 3 == 0:
                total += gap_nodes(num // 3, R * F(3, 2 ** g), k - 1)
    return total


def gap_count(n, a, k):
    if n % 3 != 2 or a < F(2, 3):
        return 0
    y = (2 * n - 1) // 3
    if y % 3 != 2:
        return 1
    return 1 + gap_nodes((2 * y - 1) // 3, F(3, 2) * a, k - 2)


def test_area610_formal():
    for k in range(2, 7):
        cuts = {F(0), F(1), F(3, 4), F(9, 10)}
        cuts.update(F(2 ** i, 3 ** q) for q in range(1, k + 1)
                    for i in range(q, 2 * q) if 2 ** i < 3 ** q)
        cuts = sorted(cuts)
        for n in range(1, 3 ** k + 1):
            peaks = binary_peaks(n, k)
            assert peaks == binary_peaks(n + 3 ** k, k)
            sums = [F(0)] * 3
            for a, b in zip(cuts, cuts[1:]):
                count = gap_count(n, a, k)
                assert count == sum(p <= a for p in peaks)
                sums[int(a >= F(3, 4)) + int(a >= F(9, 10))] += count * (b - a)
            ends = [F(0), F(3, 4), F(9, 10), F(1)]
            assert sums == [sum(max(0, b - max(a, p)) for p in peaks)
                            for a, b in zip(ends, ends[1:])]


def integral_from_counts(z, R, lower, k):
    """Integral of exp(-2s) D(log R - s) for 0 <= s <= -log(lower)."""
    cuts = {lower, F(1)}
    for j in range(k + 1):
        # Threshold for reaching an odd node or for j gaps followed by E's.
        for i in range(j, 2 * j + 8):
            x = F(2 ** i, 3 ** j) / R
            for threshold in (x, x * F(2, 3)):
                if lower < threshold < 1:
                    cuts.add(threshold)
    cuts = sorted(cuts)
    return sum((b - a) * gap_nodes(z, R * a, k)
               for a, b in zip(cuts, cuts[1:])) / R


def integral_recursion(z, R, lower, k):
    if R <= 1 or lower >= 1:
        return F(0)
    new_lower = max(lower, 1 / R)
    ans = F(0)
    for g in range(1, multiplicity(R) + 1):
        ans += max(0, 1 - max(new_lower, F(2 ** g, 3) / R)) / R
        num = (z << g) - 1
        if num % 3 == 0 and k > 0:
            u = F(3, 2 ** g)
            ans += u * integral_recursion(num // 3, R * u, new_lower, k - 1)
    return ans


def test_area609_cap():
    for z, R, a in product(range(1, 82), (F(5, 4), F(3, 2), F(9, 4)),
                           (F(2, 3), F(3, 4), F(9, 10))):
        assert integral_from_counts(z, R, a, 4) == integral_recursion(z, R, a, 4)


def test_area609_branch():
    for g in range(1, 8):
        legal = [((z << g) - 1) // 3 % 81 for z in range(243)
                 if (z << g) % 3 == 1]
        assert sorted(legal) == list(range(81))
        assert F(len(legal), 243) * F(3, 2 ** g) ** 2 == F(3, 4 ** g)
    for gaps in product(range(1, 5), repeat=5):
        lower, w = F(2, 3), F(1)
        all_w = [w]
        for g in gaps:
            lower = max(lower, min(1, F(2, 3) / w))
            w *= F(3, 2 ** g)
            all_w.append(w)
        assert lower == min(1, F(2, 3) / min(all_w[:-1]))

if __name__ == "__main__":
    test_area607_integer()
    test_area609_branch()
    test_area609_cap()
    test_area610_formal()
    print("4 exact finite checks passed")
