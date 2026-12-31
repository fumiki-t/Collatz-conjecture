"""Integer checks for the correction product on simple paths."""
from array import array
from fractions import Fraction as F
from math import comb


M = 3 << 24


def test_disjoint_charges():
    # A common denominator 10000 * 2^512 * 3^512 is used for each k.
    total = F(0)
    for k in range(4,8):
        numerator = 0
        for a in range(22, 513):
            surviving = [0,1]
            for j in range(2,12):
                left = surviving+[0]
                right = [0]+surviving
                surviving = [
                    (u+v if 10001*(3*(k+1) << a)*3**q >= 10000*(M << j) else 0)
                    for q,(u,v) in enumerate(zip(left,right))
                ]
            # r = odd count before the last bit. Only r with positive
            # residual contribute. Every survivor has a free middle.
            n = a - 12
            part = 0
            for r in range(a-1,0,-1):
                p = 3**(r+1)
                debit = 2599 << (a-1)
                rem = sum(max(0,10000*p-debit*(s+3*(k<=5))) for s in (6,2))
                if rem == 0:
                    break
                if a >= 33:  # No 11-step test can fail.
                    num = comb(a-2, r-1)
                else:
                    num = sum(v*comb(n,r-q) for q,v in enumerate(surviving) if v and q <= r)
                part += num * rem * 3**(512-r-1)
            numerator += part << (512-a)
        total += (F(1,3*k)+F(1,3*k+1))*F(numerator,10000*(6**512))
    assert total < F(89,100)
    assert 5**5 * 2**3 * 53**5 < 4**5 * 3**3 * 52**5
    assert (F(27,32)*(1+F(1,3*M))**5)**100 < F(1,5)
    assert F(1,3)*sum(F(1,k) for k in range(4,8))*53*F(52,53)**513 < F(1,1000)


def test_small_odd_tails():
    d = 1 << 20
    costs = array("I", [0])  # Indexed by x//2 on odd positive integers.
    high, at = 0, 1
    for start in range(3, M, 2):
        x, c = start, 0
        while x >= start:
            c += (d+x-1)//x
            y = 3*x+1
            x = y//(y & -y)
        c += costs[x//2]
        if high < c:
            high, at = c, start
        costs.append(c)
    assert (high, at) == (723388, 993)
    assert 10*high < 7*d
