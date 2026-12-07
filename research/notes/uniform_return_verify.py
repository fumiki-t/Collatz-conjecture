"""Independent fixed-weight parity recovery and compressed M orbit checks."""
from fractions import Fraction
from itertools import product
import sys


def expected():
    for l in range(12):
        k = l+2
        modulus = 2**k
        for bits in product("01", repeat=max(0,l-1)):
            g = "0"+"".join(bits) if l else ""
            z = Fraction(-1)
            for bit in g:
                z = (3*z+1)/2 if bit=="1" else z/2
            a = 3*(z+5)*2**l
            if a.denominator != 1:
                raise ValueError("nonintegral numerator")
            s = g.count("1")
            for d in range(l-s+1):
                target = int(a)*3**d
                for r in range(s+2+d,k+1):
                    # B_w = target + 3^r (mod 2^k) determines the source.
                    n = (-1-target*pow(3**r,-1,modulus))%modulus
                    x = n
                    w = ""
                    for _ in range(k):
                        w += str(x%2)
                        x = (3*x+1)//2 if x%2 else x//2
                    if w.count("1")!=r:
                        continue
                    h = (target+3**r*(n+1))//modulus-x
                    if not 5<=h<=5*3**d:
                        continue
                    x,steps,q = h,0,0
                    while x!=5 and steps<48*d:
                        if x%2:
                            q += 1
                            x = (3*x-1)//2
                            steps += 1
                        shift = (x & -x).bit_length()-1
                        x >>= shift
                        steps += shift
                    if x==5 and steps%3==0 and 2*(steps//3)-q==d:
                        yield g,w,d,h,steps//3,r-s-1-d


def verify(rows):
    if sorted(rows)!=sorted(expected()):
        raise ValueError("invalid all-index census")
    if not (8**6*9**96 > 32*3**6*9**6*8**96
            and 9**6*16>8**6*17 and 9**96>3**6*2*8**96):
        raise ValueError("cutoff constants")


if __name__=="__main__":
    rows=[(g,w,*map(int,nums)) for g,w,*nums in (line.split() for line in sys.stdin)]
    verify(rows)
    print("verified",len(rows),"rows; cutoff inequalities verified")
