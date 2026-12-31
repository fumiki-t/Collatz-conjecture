"""Small examples only. Fourier magnitudes are exploratory floats."""
from cmath import exp
from math import log2, tau


def example(m):
    y = 1 << m
    counts = {}
    exact = 0
    for x in range(y, 2*y):
        seen = set()
        s = 0
        while 1 < x < 2*y and x not in seen:
            seen.add(x)
            s += 1
            x = (3*x+1)//2 if x % 2 else x//2
        exact += x == 2*y
        if x >= 2*y and s >= m:
            counts[s] = counts.get(s, 0)+1
    total = sum(counts.values())
    # These floats are for display only.
    z = sum(n * exp(-1j*t*tau/log2(3)) for t, n in counts.items())
    return m, total, exact, round(abs(z)/y, 7), round(abs(z)/total, 4) if total else None


if __name__ == '__main__':
    for power in range(5, 19):
        print(*example(power))
