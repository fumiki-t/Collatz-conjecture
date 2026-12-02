"""Independent forward reconstruction. Read five integer columns on stdin."""
import sys


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def lengths(d):
    limit = 2*d+4
    candidates = [[], []]
    for b in range(1, 2**(limit-1)//3**d+1, 2):
        x, q = b, 0
        for l in range(1, limit):
            q += x % 2
            x = step(x)
            if x == 1 and q == d:
                for j in (1, 2):
                    v = (b+j*2**l) % 3
                    if v:
                        candidates[j-1].append(l+(3-v))
    return [min(col) for col in candidates]


def verify(rows):
    expected = []
    for d in range(1, 16):
        budgets, counts = [], []
        for j, length in enumerate(lengths(d), 1):
            h = d+1
            Q = next(q for q in range(h, 4*h+10) if
                     3**q > 2**(length+q-h))
            B = Q-1
            y, count = 1+j*3**d, 0
            while y*2**B < 2*B*3**B:
                for n in range(1, y):
                    x, q = n, 0
                    while q <= B:
                        if x == y:
                            raise ValueError(('early hit', d,j,y,n,q))
                        q += x % 2
                        x = step(x)
                count += 1
                y += 3**h
            budgets.append(Q)
            counts.append(count)
        expected.append([d, *budgets, *counts])
    if rows != expected:
        raise ValueError('incorrect or incomplete table')
    return sum(a+b for _,_,_,a,b in expected)


if __name__ == '__main__':
    print('verified; low endpoints:', verify([list(map(int, line.split())) for line in sys.stdin]))
