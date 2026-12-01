"""Find first visits and explicit distant ancestors for the 763 notebook."""
from fractions import Fraction
import json
from pathlib import Path


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def seed_certificate(source=763, length=18):
    y, q = source, 0
    for _ in range(length):
        q += y % 2
        y = step(y)
    pool = y * 2**length // 3**q
    peak, depth, hits = y, 0, []
    for start in range(1, pool+1):
        x, odds, seen = start, 0, set()
        while x not in (1, y) and x not in seen:
            seen.add(x)
            peak = max(peak, x)
            odds += x % 2
            x = step(x)
        if x not in (1, y):
            raise ValueError("unexpected cycle in the finite source pool")
        depth = max(depth, len(seen))
        if x == y:
            hits.append([start, len(seen), odds])
    return dict(source=source, length=length, endpoint=y, odds=q, pool=pool,
                peak=peak, depth=depth, hits=hits)


def distant_ancestor(a, seed=763, length=19):
    """Choose a positive lift and return a smaller source and its word to it."""
    if a < 1 or seed <= 0 or seed % 3 == 0 or length < 0:
        raise ValueError("a positive budget and a positive unit seed are required")
    b, inverse_bits = seed, []
    for _ in range(a):
        for e in range(4):
            numerator = 2**(e+1)*b-1
            if numerator % 3 == 0 and numerator % 9:
                b = numerator//3
                inverse_bits.extend([0]*e + [1])
                break
        else:
            raise ArithmeticError("missing unit predecessor")
    l = len(inverse_bits)
    # Choose the first r making the leading coefficient at most one.
    r, inverse_slope = 0, Fraction(2**l, 3**a)
    while inverse_slope > 1:
        inverse_slope *= Fraction(2, 3)
        r += 1
    r = max(r, 1)
    modulus = 3**r
    k = (-(b+1)*pow(2**(length+l), -1, modulus)) % modulus or modulus
    lift = seed + 2**length * 3**a * k
    ancestor = 2**r*((b+1 + 2**(length+l)*k)//modulus)-1
    return lift, ancestor, [1]*r + list(reversed(inverse_bits))


def power_endpoint(a):
    """Find e such that replacing the step-19 endpoint by 2**e keeps both joins.

    Return a modular certificate. The possibly enormous integer 2**e is
    never constructed.
    """
    s, _, path = distant_ancestor(a)
    r = sum(path)-a
    k = (s-763)//(2**19 * 3**a)
    target = 776+3**(12+a)*k
    digits = 12+a+r
    e = 0 if target % 3 == 1 else 1
    modulus, period = 3, 2
    for _ in range(1, digits):
        modulus *= 3
        e = next(e+i*period for i in range(3)
                 if pow(2, e+i*period, modulus) == target % modulus)
        period *= 3
    if e < 10:
        e += period
    return e, digits, target % modulus


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.dumps(seed_certificate(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(record, encoding="utf-8")
    else:
        print(record, end="")
