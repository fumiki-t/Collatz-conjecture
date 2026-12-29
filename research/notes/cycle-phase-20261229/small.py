"""Reject small cycle minima by intersecting necessary interval and parity conditions."""
from collections import Counter

def small():
    stats = Counter()

    def rec(k, L, C, P, lo, hi):
        stats[k] += 1
        d = 1 << L + 1
        a = (d // 2 - C) * pow(P, -1, d) % d
        x = lo + (a - lo) % d
        if x > hi:
            return
        if x + d > hi:
            y = x
            for i in range(1, 251):
                z = 3 * y + 1
                y = z // (z & -z)
                if y < x or 5 * y > 14 * x:
                    break
            else:
                raise RuntimeError(f'Undecided at {x}')
            stats['checked'] += 1
            stats['max'] = max(stats['max'], i)
            return
        for e in range(1, 4):
            b = 2 ** (L + e)
            c = 3 * C + 2 ** L
            p = 3 * P
            if 14 * b <= 5 * p:
                continue
            lower = max(lo, (5 * c + 14 * b - 5 * p - 1) // (14 * b - 5 * p))
            upper = hi if b <= p else min(hi, c // (b - p))
            if lower <= upper:
                rec(k + 1, L + e, c, p, lower, upper)
    rec(0, 0, 0, 1, 3, 2 ** 35)
    print(stats)

if __name__ == "__main__":
    small()
