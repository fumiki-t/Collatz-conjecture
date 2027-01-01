"""Exact local and combinatorial checks for M795--799, not asymptotic proofs."""

from itertools import combinations, product


def test_thresholds():
    assert 2 * 42535 > 3 * 28356
    assert 42535**10000 < 30000**10000 * 2**5037
    assert 2 * 39287 > 3 * 26190
    # 0.7915 * log_3(3.9287 / 3) < 0.19435
    assert 39287**15830 < 30000**15830 * 3**3887
    assert 5145 * 19435 < 10**8


def test_strict_descent_ranks():
    # lambda = 2. Ties at the boundary may not extend a decreasing chain.
    checked = 0
    for heights in product((2, 4, 9, 19), repeat=6):
        ranks = []
        for t, height in enumerate(heights):
            ranks.append(1 + max((ranks[i] for i in range(t)
                                  if heights[i] > 2 * height), default=0))
            same = [heights[i] for i in range(t) if ranks[i] == ranks[t]]
            assert all(previous <= 2 * height for previous in same)
        for k in (1, 2, 3):
            chain = any(all(heights[i] > 2 * heights[j]
                            for i, j in zip(seq, seq[1:]))
                        for seq in combinations(range(len(heights)), k+1))
            assert chain == (max(ranks) > k)
            checked += 1
    assert checked == 12288


def test_record_charges():
    # Integer log heights, g=2 and log lambda=1. A short gap is at most K=2.
    # There are two windows of 6 dates. Long gaps are charged per window.
    examples = updates = 0
    for heights in product(range(6), repeat=5):
        times = (0, 2, 5, 6, 8)
        if any(abs(b-a) < 2 and j-i <= 2
               for (i, a), (j, b) in combinations(zip(times, heights), 2)):
            continue
        ranks = []
        for t, height in enumerate(heights):
            ranks.append(1 + max((ranks[i] for i in range(t)
                                  if heights[i] > height + 1), default=0))
        for rank in set(ranks):
            indices = [t for t, r in enumerate(ranks) if r == rank]
            record = heights[indices[0]]
            charges = [1, 0] if times[indices[0]] < 6 else [0, 1]
            used = 0
            for i, j in zip(indices, indices[1:]):
                if times[j] - times[i] <= 2:
                    assert heights[j] >= record + 1
                    used += 1
                else:
                    charges[times[j] // 6] += 1
                record = max(record, heights[j])
            assert used <= max(heights) - min(heights)
            assert max(charges) <= 1 + 6 // 2
            assert used + sum(charges) == len(indices)
            updates += used
        examples += 1
    assert examples and updates


def test_cutting_closed_intervals():
    # Detect one triple on a finite list. The cut point may be reused, but
    # choosing only alternate triples produces genuinely disjoint closed spans.
    examples = 0
    for y in product((1, 3, 7), repeat=7):
        triples = [(a,b,t) for a,b,t in combinations(range(len(y)), 3)
                   if y[b] > 2*y[a] and y[a] > 2*y[t]]
        cuts = [0]
        chosen = []
        while True:
            candidates = [item for item in triples if item[0] >= cuts[-1]]
            if not candidates:
                break
            item = min(candidates, key=lambda z: z[-1])
            chosen.append(item)
            cuts.append(item[-1])
        cuts.append(len(y))
        for left, right in zip(cuts, cuts[1:]):
            assert not any(left <= a < t < right for a, b, t in triples)
        assert all(a[2] < b[0] for a,b in zip(chosen[::2],chosen[2::2]))
        examples += len(chosen) >= 2
    assert examples


def test_shortcut_to_odd_rises():
    cases = 0
    for start in range(10001, 13001):
        x = [start]
        for step in range(18):
            x.append((3*x[-1]+1)//2 if x[-1] % 2 else x[-1]//2)
        for j in range(1, len(x)):
            for r,f in ((42535,28356), (39287,26190)):
                if 10000*x[j] <= r*x[0]:
                    continue
                odd = [i for i in range(j) if x[i] % 2]
                assert len(odd) >= 2
                a,b = odd[0],odd[-1]
                assert x[a] <= x[0] and 2*x[j] <= 3*x[b]+1
                assert 10000*x[b] > f*x[a]
                cases += 1
    assert cases > 1000


def test_mean_change_width():
    # The residue-average argument only needs increments bounded by 1.
    checks = 0
    for steps in product((-1, 0, 1), repeat=6):
        h = [0]
        for delta in steps:
            h.append(h[-1]+delta)
        for r in range(1, len(h)+1):
            for cut in range(1, len(h)):
                width = sum(max(z)-min(z) for z in (h[:cut], h[cut:]))
                total = sum(abs(y-x) for x, y in zip(h, h[r:]))
                assert width*r <= 4*r*r + total
                checks += 1
    assert checks == 30618
