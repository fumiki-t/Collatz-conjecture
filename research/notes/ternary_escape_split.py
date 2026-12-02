"""Shortest inverse prefixes and the finite low-target remainder for two digits."""
from collections import deque


def shortest(c, h):
    queue = deque([(c, 0, 0)])
    while queue:
        x, q, length = queue.popleft()
        if q == h:
            return length, x
        if x % 3:
            queue.append((2*x, q, length+1))
            if x % 3 == 2:
                queue.append(((2*x-1)//3, q+1, length+1))
    raise ValueError("no inverse path")


def split(d, j):
    if d < 1 or j not in (1, 2):
        raise ValueError("positive valuation and nonzero next digit required")
    h = d+1
    c = 1+j*3**d
    length, source = shortest(c, h)
    r = 0
    while 2**(length+r) >= 3**(h+r):
        r += 1
    return h+r, length, source


def remainder(d, j):
    escape, _, _ = split(d,j)
    q = escape-1
    c, modulus = 1+j*3**d, 3**(d+1)
    # Only endpoints strictly below the analytic threshold need a finite test.
    return range(c, (2*q*3**q + 2**q-1)//2**q, modulus)


if __name__ == "__main__":
    for d in range(1,16):
        print(d, *(split(d,j)[0] for j in (1,2)),
              *(len(remainder(d,j)) for j in (1,2)))
