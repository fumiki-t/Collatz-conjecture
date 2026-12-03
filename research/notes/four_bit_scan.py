"""Candidate suffixes from the signed affine equation; print TSV to stdout."""
from itertools import product


def affine(word):
    p,b=1,0
    for i,ch in enumerate(word):
        if ch=="1":
            p,b=3*p,3*b+2**i
    return p,b


def rows():
    for L in range(1,5):
        words=["".join(bits) for bits in product("01",repeat=L)]
        for v in words:
            if v.startswith("110") or "1101".startswith(v):
                continue
            p,b=affine(v)
            for w in words:
                if w[-1]==v[-1]:
                    continue
                r,d=affine(w)
                J,rem=divmod(5*p-b+d,r)
                if not rem:
                    yield v,w,J


if __name__=="__main__":
    for row in rows():
        print(*row,sep="\t")
