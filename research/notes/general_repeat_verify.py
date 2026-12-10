"""Independent ordinary forward replay of all six finite attachment controls."""
import sys


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def rows():
    for w,m in (("1",5),("110",4),("1110",3),("1011",3),("11101",2),("11011",2)):
        for R in range(1,2**(m*len(w))+1):
            y=R
            ends=[]
            for t,bit in enumerate(w*m,1):
                if y%2!=int(bit):
                    break
                y=step(y)
                if t%len(w)==0:
                    ends.append(y)
            else:
                break
        if len(ends)!=m:
            raise ValueError("missing literal source")
        # For each source, first visit is the cheapest one; no search
        # above R is needed since R itself always works.
        answers={}
        for n in range(1,R+1):
            x,q=n,0
            seen=set()
            while x not in seen and q<=5+m*w.count("1"):
                seen.add(x)
                if x in ends:
                    j=ends.index(x)+1
                    for b in range(max(0,q-j*w.count("1")),6):
                        answers.setdefault((b,j),n)
                q+=x%2
                x=step(x)
        for b in range(6):
            for j in range(1,m+1):
                yield w,b,j,R,answers[b,j]


def verify(data):
    if list(rows())!=data:
        raise ValueError("incorrect or incomplete audit")


if __name__=="__main__":
    data=[(w,*map(int,v)) for w,*v in (s.split() for s in sys.stdin)]
    verify(data)
    print("verified",len(data),"finite minima by ordinary forward iteration")
