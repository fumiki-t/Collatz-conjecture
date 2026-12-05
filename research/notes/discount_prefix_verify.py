"""Forward signed rational images at each level, independent of the search."""
from fractions import Fraction
import sys


def census():
    signed={-1:0}
    tails={"":Fraction(-1)}
    requests={}
    for L in range(15):
        for g,z in tails.items():
            for j,limit in enumerate((14,11,11)):
                if L>limit:
                    continue
                y=Fraction(3,4)*(z+5)-5
                for _ in range(j):
                    y=(9*y+5)/8
                k=L+2+3*j
                c=y*2**k
                if c.denominator!=1:
                    raise ValueError("bad denominator")
                requests.setdefault(k,[]).append((j,g,int(c),g.count("1")+1+2*j))
        if L<14:
            tails={g+ch:((3*z+1)/2 if ch=="1" else z/2)
                   for g,z in tails.items() for ch in ("01" if L else "0")}
    expected=[]
    for k in range(max(requests)+1):
        for j,g,c,h in requests.get(k,[]):
            if signed.get(c,-1)>h:
                expected.append((j,g,signed[c]-h))
        if k<max(requests):
            nextlevel=signed.copy()
            for c,r in signed.items():
                u=3*c+2**k
                nextlevel[u]=max(nextlevel.get(u,-1),r+1)
            signed=nextlevel
    return sorted(expected)


def verify(rows):
    if sorted(rows)!=census():
        raise ValueError("wrong or incomplete census")


if __name__=="__main__":
    rows=[(int(j),g,int(d)) for j,g,d in (line.split() for line in sys.stdin)]
    verify(rows)
    print("forward verification passed:",len(rows),"positive rows")
