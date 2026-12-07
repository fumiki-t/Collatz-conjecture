"""Independent: rational map images and literal integer preimages at full precision."""
from fractions import Fraction as F
import sys


def images(x):
    layer={"":F(x)}
    for _ in range(5):
        layer={w+b:y for w,z in layer.items() for b,y in
               (("0",z/2),("1",(3*z+1)/2))}
        yield layer


def rows():
    for left,right in zip(images(-5),images(-1)):
        for v,x in left.items():
            for w,y in right.items():
                if x==y:
                    yield "match",v,w,1,0,0,0
    for t in range(1,17):
        A=9**40*t
        z=A-5
        v=""
        for _ in range(4):
            v+=str(z%2)
            z=(3*z+1)//2 if z%2 else z//2
        if v not in ("0000","0100"):
            continue
        for h in range(6,136):
            x,q=h,0
            for length in range(1,144):
                q+=x%2
                x=(3*x-1)//2 if x%2 else x//2
                if x==5:
                    break
            if x!=5 or length%3:
                continue
            i=length//3
            d=2*i-q
            if not 1<=d<=(2 if v=="0000" else 3) or h>5*3**d:
                continue
            tree=[("",3**d*(z+5)-h)]
            for _ in range(4):
                tree=[(b+w,y) for w,u in tree for b,y in
                      ([("0",2*u)]+([("1",(2*u-1)//3)] if u%3==2 else []))]
            for w,y in tree:
                J=3**(d+v.count("1"))*A//3**w.count("1")-y
                if J>0:
                    yield "cut",v,w,J,d,h,i


def verify(data):
    if sorted(data)!=sorted(rows()) or len(data)!=18:
        raise ValueError("incomplete mixed table")
    if not (F(9,8)**40>81 and F(9,8)**4>F(3,2)
            and 80*F(8,9)+F(65,27)<75
            and 80*F(8,9)**2+F(65,81)<67):
        raise ValueError("growth threshold")
    for kind,v,w,J,d,h,i in data:
        if kind=="match":
            ok=v=="00001" and w in ("00100","01100")
        elif v=="0000":
            ok=i==1 and J==1 and d-w.count("1") in (-1,0)
        else:
            k=d+1-w.count("1")
            ok=(i<=2 and J>=2 and k>=0 and
                F(3**k,J)*F(8,9)**(1+(k+1)//2)>F(1,4))
        if not ok:
            raise ValueError("bad row bound")


if __name__=="__main__":
    verify([(kind,v,w,*map(int,nums)) for kind,v,w,*nums in
            (line.split() for line in sys.stdin)])
    print("verified: 2 short matches and 16 exceptional cuts")
