"""Exact finite counts for M271–M274. Standard library, no random sampling."""
from math import isqrt


def limits(n):
    return tuple((i * 4**n + 3**n - 1) // 3**n for i in (1, 2))


def counts(n):
    low, high = limits(n)
    radius = isqrt(n//2)
    correction = radius + int(2*radius**2 < n)
    cutoffs = (n-correction, n, n+radius)
    negative = central = positive = 0
    for x in range(low, high):
        y, q = x, 0
        for _ in range(2*n):
            q += y & 1
            y = (3*y+1)//2 if y & 1 else y//2
        negative += q <= cutoffs[0]
        central += q <= cutoffs[1]
        positive += q <= cutoffs[2]
    return low, high, high-low, negative, central, positive


if __name__ == "__main__":
    print("n,lo,hi_exclusive,total,z_le_minus1,z_le_0,z_le_1")
    for n in (8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48):
        print(n, *counts(n), sep=",")
