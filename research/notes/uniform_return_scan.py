"""Finite first arrivals for all return indices, not just the first few."""
from collections import defaultdict
from itertools import product


def signed(word):
    z = -1
    for i, bit in enumerate(word):
        if bit == "1":
            z = 3*z + 2**i
    return z


def arrival(h, delta):
    if delta == 0:
        return 0 if h == 5 else None
    x, odds = h, 0
    seen = set()
    for length in range(48*delta):
        if x == 5:
            i, rem = divmod(length, 3)
            return i if not rem and 2*i-odds == delta else None
        if x in seen:
            return None
        seen.add(x)
        odds += x % 2
        x = (3*x-1)//2 if x % 2 else x//2
    return None


def return_minimum(R, B, j, least):
    """Compute via the finite kernel; least(target,budget) is an exact oracle."""
    if R<1 or min(B,j)<0 or (R+5)%8**j:
        raise ValueError("not a literal return segment")
    best=least(R,B)
    d=1
    while 2**(B+d)*R < 3**B*best:
        for h in range(6,5*3**d+1):
            i=arrival(h,d)
            if i is not None and i<=j:
                best=min(best,least(3**d*(R+5)-h,B+d))
        d+=1
    return best


def census(limit=11):
    for size in range(limit+1):
        k = size+2
        index = defaultdict(list)
        for bits in product("01", repeat=k):
            w = "".join(bits)
            c = signed(w)
            index[c % 2**k].append((c, w))
        for bits in product("01", repeat=max(size-1, 0)):
            g = "0"+"".join(bits) if size else ""
            s = g.count("1")
            a = 3*(signed(g)+5*2**size)
            for d in range(size-s+1):
                for c,w in index[a*3**d % 2**k]:
                    gain = w.count("1")-s-1-d
                    h = (a*3**d-c)//2**k
                    if gain>0 and 5<=h<=5*3**d:
                        i = arrival(h,d)
                        if i is not None:
                            yield g,w,d,h,i,gain


if __name__ == "__main__":
    for row in census():
        print(*row)
