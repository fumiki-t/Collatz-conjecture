"""M314–M317 の有限検査。全て整数または分数で比較する。

同じ終点と二手数を前向きと後ろ向きで復元し、低い着地点ごとの指定、
補正積、奇数の相異性、有限の最大値の候補を確認する。
局所極限定理、誤差の一様性、逃走の有無・速度、漸近判定は検証しない。
"""

from collections import defaultdict
from fractions import Fraction


def _step(v):
    w = 3 * v + 1
    e = 0
    while w % 2 == 0:
        w //= 2
        e += 1
    return w, e


def _forward(u, limit):
    """Yield an odd endpoint, both clocks, and the finite correction."""
    seen = {u}
    v, m, s = u, 0, 0
    correction = Fraction(1)
    while s < limit:
        w, e = _step(v)
        if s + e > limit or w in seen:
            break
        correction *= Fraction(3 * v, 3 * v + 1)
        seen.add(w)
        m, s, v = m + 1, s + e, w
        yield v, m, s, correction


def _inverse(y, limit, target_m=None):
    """Enumerate legal inverse gaps, discarding any repeated odd value."""
    stack = [(y, 0, 0, {y})]
    while stack:
        v, m, s, seen = stack.pop()
        if m and (target_m is None or m == target_m):
            yield v, m, s
        if target_m is not None and m >= target_m:
            continue
        reserve = 0 if target_m is None else target_m - m - 1
        for e in range(1, limit - s - reserve + 1):
            w, rem = divmod((v << e) - 1, 3)
            if not rem and w not in seen:
                assert w > 0 and w % 2 == 1
                stack.append((w, m + 1, s + e, seen | {w}))


def test_two_clocks_exhaustive():
    cap, limit = 81, 10
    forward = defaultdict(set)
    reverse = defaultdict(set)
    # u <= 2^s y / 3^m, with m >= 1.
    for u in range(1, (cap << limit) // 3 + 1, 2):
        for y, m, s, correction in _forward(u, limit):
            if y <= cap:
                assert u == Fraction(y << s, 3**m) * correction
                forward[y, m, s].add(u)
    for y in range(1, cap + 1, 2):
        for u, m, s in _inverse(y, limit):
            assert u not in reverse[y, m, s]
            reverse[y, m, s].add(u)
    assert forward == reverse
    assert (1, 1, 2) not in forward  # U(1)=1 is a repeat.
    assert forward[1, 1, 4] == {5}


def test_first_landing_with_endpoint_dependent_clocks():
    # Targets are prescribed separately for each first landing z <= B.
    # Only the two-clock identities and selection are tested.
    B, limit = 41, 14
    chosen = {z: (1 + z % 3, 6 + z % 9) for z in range(1, B + 1, 2)}
    by_start = set()
    for u in range(B + 2, (B << limit) // 3 + 1, 2):
        v = u
        s = 0
        for m in range(1, limit + 1):
            v, gap = _step(v)
            s += gap
            if s > limit:
                break
            if v <= B:
                if chosen[v] == (m, s):
                    by_start.add((u, v, m, s))
                break
    by_end = set()
    for z, (m, s) in chosen.items():
        stack = [(z, 0, 0)]
        while stack:
            v, i, t = stack.pop()
            if i == m:
                if t == s:
                    by_end.add((v, z, m, s))
                continue
            for e in range(1, s - t + 1):
                w, rem = divmod((v << e) - 1, 3)
                if not rem and w > B:
                    stack.append((w, i + 1, t + e))
    assert by_start == by_end
    assert len({z for _, z, _, _ in by_end}) >= 2


def test_supercritical_finite_maximum_candidates():
    for Z, X, distinct, total, peak in (
        (8, 3, 0, 0, 0),
        (35, 16, 7, 7, 1),
        (200, 90, 85, 89, 2),
        (512, 250, 180, 232, 4),
    ):
        assert 2 * X < Z
        counts = defaultdict(set)
        for u in range(1, 2 * X, 2):
            for y, m, s, correction in _forward(u, 3 * Z):
                if y < Z or 2 * y > 3 * Z + 1:
                    continue
                Y = Fraction(y << s, 3**m)
                if X <= Y < 2 * X:
                    assert 3**m > 2**s
                    assert u == Y * correction
                    counts[y, m, s].add(u)
        assert len(counts) == distinct
        assert sum(map(len, counts.values())) == total
        assert max(map(len, counts.values()), default=0) == peak
    preimages = {u for u, m, s in _inverse(593, 31, 20) if s == 31}
    assert preimages == counts[593, 20, 31] == {343, 345, 347, 353}
