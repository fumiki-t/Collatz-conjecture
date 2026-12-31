"""Finite checks of the two thresholds and the shared prior record."""
from collections import defaultdict
from fractions import Fraction as F


def gap_threshold(z, R, k, strict):
    if R < 1 or (strict and R == 1):
        return 0
    ans = 0
    g = 1
    while (2 ** g < 3 * R if strict else 2 ** g <= 3 * R):
        ans += 1
        y = (z << g) - 1
        if k > 0 and y % 3 == 0:
            ans += gap_threshold(y // 3, R * F(3, 2 ** g), k - 1, strict)
        g += 1
    return ans


def gap_formula(n, a, k, strict):
    if n % 3 != 2 or (a == F(2, 3) and strict):
        return 0
    y = (2 * n - 1) // 3
    if y % 3 != 2:
        return 1
    return 1 + gap_threshold((2 * y - 1) // 3, F(3, 2) * a, k - 2, strict)


def integer_tall(n, k):
    stack = [(n, 0, (), ())]
    words = []
    while stack:
        z, depth, code, sites = stack.pop()
        if sites:
            words.append((code, sites))
        if 2 * z < n:
            stack.append((2 * z, depth, code + (0,), sites + (2 * z,)))
        if depth < k and z % 3 == 2:
            y = (2 * z - 1) // 3
            stack.append((y, depth + 1, code + (1,), sites + (y,)))
    return words


def test_area_shape_endpoints():
    for k in range(2, 7):
        candidates = [(F(2 ** i, 3 ** q), i, q) for q in range(1, k + 1)
                      for i in range(q, 2 * q)
                      if F(2, 3) <= F(2 ** i, 3 ** q) < 1]
        for residue in range(3 ** k):
            n = 3 ** (20 * k) + residue
            words = integer_tall(n, k)
            assert gap_formula(n, F(1), k, True) == len(words)
            for a, i, q in candidates:
                closed = sum(max(path) <= n * a for _, path in words)
                lower = sum(max(path) <= n * a - 4 ** (2 * k)
                            for _, path in words)
                assert closed == gap_formula(n, a, k, False)
                assert lower == gap_formula(n, a, k, True)
                grouped = defaultdict(set)
                for code, path in words:
                    if n * a - 4 ** (2 * k) < max(path) <= n * a:
                        assert len(code) >= i and sum(code[:i]) == q
                        assert max(path) == path[i - 1]
                        grouped[code[:i]].add(max(path))
                assert all(len(prev) == 1 for prev in grouped.values())


def test_area_shape_atoms():
    for j in range(1, 100):
        H = (3 ** (j + 1)).bit_length() - 2
        last = H - (j - 1)
        h = F(2 ** (H + 1), 3 ** (j + 1))
        if h <= F(2, 3):
            continue
        assert last >= 1 and h < 1
        w = F(3, 2)
        inv = [1 / w]
        for g in [1] * (j - 1) + [last]:
            w *= F(3, 2 ** g)
            inv.append(1 / w)
        assert max(inv) == inv[-1] == h
        for q in range(1, 5):
            moment = h ** (q + 1) + (1 - h ** (q + 1)) / (q + 1)
            assert 1 - moment == F(q, q + 1) * (1 - h ** (q + 1))


if __name__ == "__main__":
    test_area_shape_endpoints()
    test_area_shape_atoms()
    print("two endpoint and limiting-atom identities checked")
