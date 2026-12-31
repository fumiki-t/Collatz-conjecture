"""Finite checks for M661, M662. No asymptotic assertion is tested."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from runpy import run_path


def tree_table(x):
    rel = Path("research/notes/threshold-20261231/records.py")
    for root in (Path(__file__).resolve().parents[1], Path.cwd(), Path.cwd() / "repo"):
        if (root / rel).is_file():
            return run_path(str(root / rel))["tables"](3 * x)[:2]
    raise FileNotFoundError(rel)


def measurements(m, k, eta):
    x = 2 ** m
    g, r = tree_table(x)
    seen, odd = set(), set()
    parents, selected = Counter(), Counter()
    hit = all_selected = 0
    for v in range(1, 2 * x):
        n = g[v]
        if x <= v:
            all_selected += r[v] >= k
            if n <= 3 * x:
                parents[n] += 1
                if r[v] >= k:
                    selected[n] += 1
                    hit += n in seen
                    if v % 2 and r[n] ** 2 <= x:
                        assert n == (3 * v + 1) // 2 and n not in odd
                        odd.add(n)
        if n <= 3 * x and F(r[v], v) > eta:
            seen.add(n)
    return all_selected, hit, parents, selected, odd


def test_sibling_count_and_strict_thresholds():
    positive = tied = 0
    for m in (5, 7, 9):
        x = 2 ** m
        g, r = tree_table(x)
        for k in (1, m, m ** 2):
            for eta in (F(2, 29), F(1, 20), F(1, 5), F(1, 2)):
                total, n, parents, sel, _ = measurements(m, k, eta)
                assert total == sum(r[v] >= k for v in range(x, 2 * x))
                expected = 0
                for v in range(x, 2 * x):
                    if g[v] > 3 * x or r[v] < k:
                        continue
                    candidates = [F(r[w], w) for w in range(1, v) if g[w] == g[v]]
                    peak = max(candidates, default=F(0))
                    expected += peak > eta
                    tied += peak == eta
                assert n == expected
                assert all(sel[j] <= parents[j] for j in sel)
                positive += n > 0
    assert positive and tied


def test_odd_subset_and_discrepancy_maximum():
    nonempty = 0
    for m in (4, 6, 8, 11, 14):
        x = 2 ** m
        for k in (1, 2, m):
            total, _, parents, sel, odd = measurements(m, k, F(1, 10))
            p = F(total, x)
            diff = {j: abs(sel[j] - p * nj) for j, nj in parents.items()}
            assert odd <= set(sel)
            assert sum(diff[j] for j in odd) >= len(odd) - p * sum(parents[j] for j in odd)
            nonempty += bool(odd and k == m)
            if m <= 6:
                for size in range(4):
                    top = sum(sorted(diff.values(), reverse=True)[:size])
                    brute = max(sum(diff[j] for j in subset)
                                for i in range(size + 1)
                                for subset in combinations(diff, i))
                    assert top == brute
    assert nonempty


def test_combined_parity_progressions():
    for depth in range(1, 7):
        modulus = 3 ** depth
        # Arbitrary test event in the odd modulus.
        keep = {r for r in range(modulus) if (r * r + 2 * r + 1) % modulus <= 7}
        for h in (1, 3, 5):
            bits = Counter()
            length = (2 ** h) * modulus
            for v in range(length, 2 * length):
                if v % modulus not in keep:
                    continue
                y = v
                code = 0
                for _ in range(h):
                    code = 2 * code + (y & 1)
                    y = (3 * y + 1) // 2 if y & 1 else y // 2
                bits[code] += 1
            assert len(bits) == 2 ** h and set(bits.values()) == {len(keep)}
