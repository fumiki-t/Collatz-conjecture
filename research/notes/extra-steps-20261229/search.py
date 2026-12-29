"""Exploratory reverse search for M48 and screening for M50.

Only call search on the M48 class. The empty prefix is also supported
for b=1 as a control. No completion guarantee for large inputs.
"""


def lift(w, b, H):
    C = A = 0
    for e in w:
        C = 3*C + 2**A
        A += e
    m = 2**(1+A)
    s = (2**A-C)*pow(3**len(w), -1, m) % m
    t = (s-b)*pow(3**H, -1, m) % m or m
    S = b + 3**H*t
    return (3**len(w)*S+C) >> A, A, t


def search(w, b, H):
    y, A, t = lift(w, b, H)
    best = 2*H + (2 if b == 0 else 0)
    pairs = []

    def back(y, q, length, v):
        nonlocal best, pairs
        if length + q > A + best:
            return
        if not q:
            if length - A < best:
                best = length - A
                pairs = []
            pairs.append((y - 2**best*t, v))
            return
        if y % 3 == 0:
            return
        # The next exponent has prescribed parity. Leave one per future step.
        for e in range(3-y%3, A+best-length-q+2, 2):
            back(((y << e)-1)//3, q-1, length+e, (e,)+v)

    back(y, H+len(w), 0, ())
    r = 0
    while 2**(best+r) >= 3**(H+r):
        r += 1
    return best, r, pairs


def last(r):
    # Test the relaxed necessary condition (5).
    top = (0, 0)
    count = 0
    for u in range(1, (8*3**r+2**r-1)//2**r, 2):
        count += 1
        x, h, B = u, 0, 0
        while x != 1 or 2**(B+r) < 3**(h+r):
            if h >= 500:
                raise RuntimeError("unknown")
            y = 3*x+1
            x = y//(y & -y)
            h += 1
            B += (y & -y).bit_length()-1
            k = (x//8).bit_length()
            if 2**(B+k+r) < 3**(h+r):
                top = max(top, (h, u))
    return count, top


if __name__ == '__main__':
    print(last(8))
    for i in range(9):
        print(i, search(tuple(map(int, '11212121'[:i])), 1, 11))
