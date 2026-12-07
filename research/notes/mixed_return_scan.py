"""Exact mixed-return exceptional rows. Columns: type, word, peer, J, delta, h, i."""
from itertools import product
from research.notes.uniform_return_scan import arrival


def numerator(w,x):
    for i,b in enumerate(w):
        if b=="1":
            x=3*x+2**i
    return x


def words(k):
    return map("".join,product("01",repeat=k))


def census():
    for l in range(1,6):
        for v in words(l):
            for w in words(l):
                if numerator(v,-5)==numerator(w,-1):
                    yield "match",v,w,1,0,0,0
    for v,limit in [("0000",2),("0100",3)]:
        C=numerator(v,-5)+80
        for d in range(1,limit+1):
            for h in range(6,5*3**d+1):
                i=arrival(h,d)
                if i is None:
                    continue
                for w in words(4):
                    J,rem=divmod(16*h-3**d*C+numerator(w,0),3**w.count("1"))
                    if not rem and J>0:
                        yield "cut",v,w,J,d,h,i


if __name__=="__main__":
    for row in census():
        print(*row)
