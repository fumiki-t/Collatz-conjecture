"""M594. Count shortened representatives and align the total on an exact grid."""
from fractions import Fraction as F
from itertools import product


def trace(w, k):
    # (length, odd count, minimal dyadic exponent, 3-adic labels).
    a, q, c = 22, 0, 0
    for j,b in enumerate(w, 1):
        if b:
            q += 1
            c = 3*c + (1 << (j-1))
        while 10001*(3*(k+1) << a)*3**q < 10000*(3 << (24+j)):
            a += 1
        pair = ()
        if b:
            z = 3**q
            pair = tuple((c+t*z)*pow(2,-j,3*z) % (3*z) for t in (1,2))
        yield j, q, a, pair


def valid_prefixes(k):
    blocked = {}
    for p in range(2,14):
        for mid in product((0,1),repeat=p-2):
            _, q, a, pair = list(trace((1,)+mid+(1,), k))[-1]
            for r in pair:
                for j in range(p+1,15):
                    key = j,q,r
                    blocked[key] = min(blocked.get(key,513), a+j-p)
    hist = {a:[0]*15 for a in range(22,37)}
    for mid in product((0,1),repeat=13):
        until = [513,513]
        for j,q,a,pair in trace((1,)+mid, k):
            for i,r in enumerate(pair):
                until[i] = min(until[i],blocked.get((j,q,r),513))
        for stop in until:
            assert a <= 36 and (stop == 513 or stop <= 36)
            for h in range(a,min(37, stop)):
                hist[h][q] += 1
    return hist


def pascal(hist):
    return [a+b for a,b in zip([0]+hist,hist+[0])]


def cost():
    total = F(0)
    powers = [3**i for i in range(513)]
    for k in range(4,8):
        tbl = valid_prefixes(k)
        num = 0
        for a in range(22,513):
            if a<=36:
                hist = tbl[a]
                for _ in range(a-15):
                    hist = pascal(hist)
            else:
                hist = pascal(hist)
            assert len(hist) == a
            col = 0
            for r in range(a-1,0,-1):
                rem = sum(max(0,10000*powers[r+1]-(2599 << (a-1))*(b+3*(k<=5))) for b in (6,2))
                if not rem:
                    break
                col += hist[r]*rem*powers[511-r]
            num += col << (512-a)
        total += F(num,3*k*10000*6**512)
    return total


def test_fourteen_step_cost():
    value = cost()
    assert F('0.66633065') < value < F('0.66633066')
    strips = sum(F(2*(1<<13)+2,3*k*(1<<a)) for k in range(4,8) for a in range(22,513))
    assert F('0.00197816') < strips < F('0.00197817')
    M = 3 << 24
    assert F('.672')+F('.26')*(F('1.334')*F('1.029')+F(2,M)) < F('1.029')
    assert (F('1.029')+F(1,M))/3 < F('.496')*2*(F(1,3)+F(1,81)+F(1,1215))
    assert F('.39')*F('.42')*F('.4')*F('.0025') > F('.00015')
    assert F('.39')*F('.42')*(F('.0025') - F(2,3*512)) > F('.00015')
