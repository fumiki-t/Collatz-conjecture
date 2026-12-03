"""Only literal forward arithmetic; no generator import."""
import sys


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def verify(row):
    m,s,n,budget,length = row
    if not (m>=1 and 0<n<s and length>=budget>=1):
        raise ValueError("invalid input")
    y=s
    for bit in (1,1,0)*m+(0,):
        if y%2!=bit:
            raise ValueError("bad source word")
        y=step(y)
    x,q,last=n,0,0
    for _ in range(length):
        last=x%2
        q+=last
        x=step(x)
    if (x,q,last)!=(y,budget,1):
        raise ValueError("wrong endpoint, odd budget or last edge")


def kernel(target=2):
    hits=[]
    for h in range(2,21):
        x,q=h,0
        seen=set()
        while x!=target and x not in seen:
            seen.add(x)
            q+=x%2
            x=(3*x-1)//2 if x%2 else x//2
        if x==target:
            hits.append((h,q))
    return hits


if __name__=="__main__":
    verify(tuple(map(int,sys.stdin.read().split())))
    if max(q for _,q in kernel())!=2 or kernel(29):
        raise ValueError("wrong kernel")
    print("literal paths and finite negative kernel verified")
