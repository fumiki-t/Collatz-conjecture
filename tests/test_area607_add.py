"""Finite checks for the weighted extension M611."""
from collections import Counter


def short_depth(H):
    result = Counter()
    for x in range(1, H + 1):
        seen = set()
        q = 0
        while x <= H and x not in seen:
            seen.add(x)
            if x % 2:
                q += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
        if x > H and q >= 2:
            result[x, q] += 1
    return result


def odd_depth(H):
    N = (2 * H - 1) // 3
    result, raw = Counter(), Counter()
    for x in range(1, N + 1, 2):
        mult = (H // x).bit_length()
        seen = set()
        j = 0
        while x <= N and x not in seen:
            seen.add(x)
            v = x
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
            j += 1
        if N < x <= H:
            n = (3 * x + 1) // 2
            assert n > H and (3 * v + 1) // 2 == x
            result[n, j + 1] += mult
            raw[n, j + 1] += 1
    return result, raw


def test_area611_odd_depth():
    for H in range(4, 330):
        weighted, raw = odd_depth(H)
        assert short_depth(H) == weighted
        for n in {key[0] for key in raw}:
            degrees = sorted((q for y, q in raw if y == n), reverse=True)
            odd = everyone = 0
            for q in degrees:
                odd += raw[n, q]
                everyone += weighted[n, q]
                assert odd <= everyone <= 7 * odd


if __name__ == "__main__":
    test_area611_odd_depth()
    print("odd exit depth and trailing powers checked")
