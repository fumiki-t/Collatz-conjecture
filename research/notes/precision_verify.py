"""Ordinary forward replay, independent of inverse enumeration."""
from fractions import Fraction
import json
import sys


def check(rows):
    expected = []
    for y, q, l, h, d in [(26, 1, 1, 1, 1), (724, 2, 3, 5, 1),
                           (3577, 3, 4, 19, 11)]:
        if (d*y+h) % 3**(3*q):
            raise ValueError("endpoint precision")
        ans = []
        for p in (2*q, 3*q):
            least, tie, best = y, y, Fraction(1)
            for u in range(1, y+1):
                x, r = u, 0
                for t in range(2*p+1):
                    if x == y:
                        least = min(u, least)
                        c = Fraction(3**r, 2**t)
                        if c > best or (c == best and u < tie):
                            tie, best = u, c
                    r += x % 2
                    if r > p:
                        break
                    x = (3*x+1)//2 if x % 2 else x//2
            if least != tie:
                raise ValueError("optima do not coincide in selected example")
            expected.append([y, p, str(best), tie, least])
            ans.append((best, least))
        if (ans[0][0]*3**q != ans[1][0]*2**l or
                (d*ans[0][1]+h)*2**l != (d*ans[1][1]+h)*3**q):
            raise ValueError("one-lap relation")
    if rows != expected:
        raise ValueError("incomplete or incorrect ordinary minima")


if __name__ == "__main__":
    check(json.load(sys.stdin))
    print("verified 6 endpoint/budget optima by forward replay")
