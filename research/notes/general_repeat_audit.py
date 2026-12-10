"""Regenerate the finite audit, using exact inverse search with a height cut."""
from fractions import Fraction as F


def affine(w):
    p, b = 1, 0
    for i, bit in enumerate(w):
        if bit == "1":
            p, b = 3*p, 3*b+2**i
    return p, b, 2**len(w)


def least(y, budget):
    best = y
    pending = [(y,budget)]
    while pending:
        x,b = pending.pop()
        if (x+1)*2**b > best*3**b:
            continue
        best = min(best,x)
        pending.append((2*x,b))
        if b and x%3==2:
            pending.append(((2*x-1)//3,b-1))
    return best


def sample(w,m):
    p,c,k = affine(w*m)
    R = 1+(-c*pow(p,-1,k)-1)%k
    p,c,k = affine(w)
    alpha = F(c,p-k)
    H,d = alpha.numerator,alpha.denominator
    rows=[]
    for B in range(6):
        y=R
        a=least(y,B)
        for j in range(1,m+1):
            y=(p*y+c)//k
            z=least(y,B+j*w.count("1"))
            if z<a and not (F(p,k)**(j-1)<H*F(3,2)**B*(3*d)**d*(j*w.count("1")+1)**d):
                raise ValueError("cutoff violation")
            rows.append((w,B,j,R,z))
            a=z
    return rows


def cut110(B):
    j=1
    while (F(9,8)**(6*(j-1))<F(3,2)**(6*B)*(4*j+1)
           or 9**6*(4*j+1)<8**6*(4*j+5)):
        j+=1
    return j


if __name__=="__main__":
    for w,m in (("1",5),("110",4),("1110",3),("1011",3),("11101",2),("11011",2)):
        for row in sample(w,m):
            print(*row)
