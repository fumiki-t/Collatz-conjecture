"""Reconstruct over ordinary integers; no symbolic generator imports."""
from fractions import Fraction as F
import sys


def forward(x,L):
    word=""
    for _ in range(L):
        bit=x%2
        word+=str(bit)
        x=(3*x+1)//2 if bit else x//2
    return word,x


def literal_rows():
    out=[]
    for L in range(1,5):
        found=set()
        for t in range(1,2**L+1):
            A=9**5*t
            v,z=forward(A-5,L)
            if v in found:
                raise ValueError("duplicate cylinder")
            found.add(v)
            if v.startswith("110") or "1101".startswith(v):
                continue
            tree=[("",z)]
            for _ in range(L):
                tree=[(d+w,y) for w,x in tree for d,y in
                      ([("0",2*x)]+([("1",(2*x-1)//3)] if x%3==2 else []))]
            for w,x in tree:
                if w[-1]!=v[-1]:
                    out.append((v,w,A*3**v.count("1")//3**w.count("1")-x))
    return sorted(out)


def verify(rows):
    if sorted(rows)!=literal_rows() or len(rows)!=29:
        raise ValueError("suffix table mismatch")
    cyclic=set()
    for v,w,J in rows:
        if J<2 or F(3**v.count("1"),J*3**w.count("1"))<F(1,9):
            raise ValueError("bad mirror bound")
        x=J
        seen=set()
        while x not in seen:
            seen.add(x)
            x=(3*x-1)//2 if x%2 else x//2
        if x==J:
            cyclic.add((v,w,J))
    if cyclic!={("0001","0000",7),("0100","0001",7),
                ("0011","0000",25),("1001","0000",34)}:
        raise ValueError("unexpected periodic target")
    x=25
    bits=[]
    while not bits or x!=25:
        bits.append(x%2)
        x=(3*x-1)//2 if x%2 else x//2
    if (len(bits),sum(bits))!=(11,7):
        raise ValueError("period mismatch")
    r=F(2048,2187)
    if not ((F(8,81)*F(9,8)**40)**42*r**504>84**7
            and F(9,8)**42*r**12*F(84,86)**7>1):
        raise ValueError("induction constants")


if __name__=="__main__":
    rows=[(v,w,int(j)) for v,w,j in (s.split() for s in sys.stdin)]
    verify(rows)
    print("29 ordinary inverse rows; four periodic returns; constants verified")
