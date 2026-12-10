"""Check ordinary forward histories; no generator import, modular inverse or CRT."""
import json
import sys


def trace(x, steps):
    xs = [x]
    for _ in range(steps):
        x = (3*x+1)//2 if x % 2 else x//2
        xs.append(x)
    return xs


def require(ok):
    if not ok:
        raise ValueError("invalid self-sampling control")


def verify(rows):
    require([(n, m) for n, m, *_ in rows] ==
            [(1, 0), (2, 0), (3, 0), (4, 0), (2, 10), (3, 24), (4, 48)])
    for n, m, x, u, y in rows:
        require(0 < u < x < y)
        for start, steps in [(x, n), (u, n+1)]:
            tr = trace(start, steps)
            require(tr[-1] == y and all(t % 2 for t in tr[:-1]))
        if m == 0:
            tail = trace(y, 3**n+2)
            require(not any(t % 2 for t in tail[:-3]) and tail[-3:] == [1, 2, 1])
        else:
            tr = trace(x, n+1+3*m)
            require([z % 2 for z in tr[n:-1]] == [0]+[1, 1, 0]*m)
            require(all((z-y) % 27 for z in tr[n+1:]))
            require(3**(2*m)*2**n > 2**(3*m)*3**n)
            r = 0
            for t, z in enumerate(tr[:-1], 1):
                r += z % 2
                require(3**r > 2**t)
    xs = trace(63, 24)
    require(len(set(xs)) == 25)
    for u, b, a_hits in [(47, 6, [16]), (27, 10, [])]:
        path = trace(u, b)
        require(not (set(path[:-1]) & set(xs)) and path[-1] == xs[8])
        r = sum(t % 2 for t in path[:-1])
        s = sum(t % 2 for t in xs[:8])
        require(3**r*2**8 > 3**s*2**b)
        hits = [a for a in range(25-b) if a+b > 8 and
                [t % 2 for t in xs[a:a+b]] == [t % 2 for t in path[:-1]]]
        require(hits == a_hits)
    require([l for l in (6, 7, 8) if
             (xs[16+l]-xs[8+l-6]) % 3**sum(t % 2 for t in xs[16:16+l]) == 0
             and xs[16] - 2**l*((xs[16+l]-xs[8+l-6]) //
                                  3**sum(t % 2 for t in xs[16:16+l])) == 47] == [6, 7])


if __name__ == "__main__":
    verify(json.load(sys.stdin))
    print("verified 7 literal constructions and the 63 first-join control")
