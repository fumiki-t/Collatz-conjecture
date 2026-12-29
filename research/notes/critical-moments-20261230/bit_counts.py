"""Exact counts for M292 and the dyadic version. No asymptotic inference."""
from functools import lru_cache


def critical_time(k):
    t = k
    while 4**(t+1) <= 4**k * 3**(t+1):
        t += 1
    return t


@lru_cache(maxsize=16)
def table(b):
    result = []
    for x in range(1 << b):
        q = 0
        for _ in range(b):
            q += x & 1
            x = (3*x+1)//2 if x & 1 else x//2
        result.append((x, 3**q))
    return result


def count(N, t):
    a, b = divmod(t, 12)
    block, end = table(12), table(b)
    total = 0
    mask = (1 << b)-1
    for y in range(1, N+1):
        for _ in range(a):
            r, factor = block[y & 4095]
            y = r + factor*(y >> 12)
        r, factor = end[y & mask]
        total += (r + factor*(y >> b)) & 1
    return total


def rows():
    for n in range(1, 49):
        N = 4**n//3**n
        yield ("n", n, N, 2*n, count(N, 2*n))
    for k in range(1, 21):
        t = critical_time(k)
        yield ("k", k, 2**k, t, count(2**k, t))


if __name__ == "__main__":
    print("parameter,index,starts,steps,odd")
    for row in rows():
        print(*row, sep=",")
