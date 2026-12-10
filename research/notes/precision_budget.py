"""Exact small regression witnesses, not an acceptance artifact or a depth search."""
from fractions import Fraction
import json


def inverse(y, p):
    nodes = [(y, 0, 0)]
    best, least, tie = Fraction(1), y, y
    while nodes:
        x, n, r = nodes.pop()
        slope = Fraction(3**r, 2**n)
        least = min(least, x)
        if slope > best:
            best, tie = slope, x
        elif slope == best:
            tie = min(tie, x)
        if n < 2*p:
            nodes.append((2*x, n+1, r))
            if r < p and x % 3 == 2:
                nodes.append(((2*x-1)//3, n+1, r+1))
    return [y, p, str(best), tie, least]


if __name__ == "__main__":
    print(json.dumps([inverse(y, p) for y, q in [(26, 1), (724, 2), (3577, 3)]
                      for p in (2*q, 3*q)]))
