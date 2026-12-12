"""Independent forward checks. No import of the inverse generator."""
import json
import sys
from fractions import Fraction


def require(ok):
    if not ok:
        raise ValueError("invalid finite ratio control")


def step(x):
    require(type(x) is int and x > 0 and x % 6 in (1, 5))
    t, e = 3*x+1, 0
    while not t % 2:
        t //= 2
        e += 1
    return t, e


def check(rows, root, degree, bits):
    require(len(rows) == len(bits))
    parent, prev = root, 0
    low, high = Fraction(0), Fraction(root)
    for j, (e, length, x, w) in enumerate(rows, 1):
        require(type(e) is int and type(length) is int and 7 <= e <= 120)
        require(step(x) == (parent, e) and step(w) == (parent, e-6))
        require(length == prev+e)
        start = 7 if degree == 1 else 6+j**degree-(j-1)**degree
        # Test integrality and unit status directly, not a modular exponent table.
        legal = []
        for t in range(start, start+6):
            v, rem = divmod((parent << t)-1, 3)
            if not rem and v % 6 in (1, 5):
                legal.append(t)
        require(len(legal) == 2 and legal[int(bits[j-1])] == e)
        a = Fraction(3**j*x, 2**length)
        b = Fraction(3**j*w, 2**(length-6))
        delta = high-a
        require(0 < low <= a < high if j > 1 else 0 < a < high)
        require(high-b == 64*delta)
        newlow = a-Fraction(3, 125)*delta
        require(low <= newlow and b < newlow)
        # Reconstruct the complete path from the sibling, including dyadic
        # divisibility at every forward carry cut (E=0 at the left endpoint).
        y, offset, correction = w, 0, 0
        for i in range(j):
            correction += 3**(j-1-i) << offset
            y, k = step(y)
            offset += k
            require(correction % (1 << offset) == (-(3**j)*w) % (1 << offset))
        require((y, offset) == (root, length-6))
        require(3**j*w+correction == root << offset)
        low, high = newlow, a
        parent, prev = x, length
    return low, high


def verify(data):
    require(len(data) == 27)
    it = iter(data)
    for root in (5, 7, 11):
        for d in (1, 2, 3):
            bands = sorted(check(next(it), root, d, bits)
                           for bits in ("000000", "111111", "010101"))
            require(all(x[1] < y[0] for x, y in zip(bands, bands[1:])))


if __name__ == "__main__":
    verify(json.load(sys.stdin))
    print("verified 27 prefixes, 162 sibling crossings and forward carry cuts")
