"""Small exact tests for M411--M415. The 10^9 sweep is separate C++."""
from itertools import product
from math import gcd


def ceiling(j):
    return (24727*j+15600)//15601


def backwards(j):
    return 2**(ceiling(j)-ceiling(j-1))


def test_word_and_base_size():
    # Integer bracketing of j log_2 3. The inequalities are strict.
    for j in range(1,257):
        t=ceiling(j)
        assert 2**(t-1) < 3**j < 2**t
        if backwards(j)==2:
            assert j>1 and backwards(j-1)==4
    assert backwards(15)==backwards(256)==2
    assert sum(backwards(i)==2 for i in range(1,16))==6
    assert 7**6*3**3==3176523
    assert ceiling(15)==24 and 3**15==14348907


def test_two_symbol_differences():
    codes=[3*e+2*f for e,f in product([1,2],repeat=2) if (e,f)!=(2,1)]
    differences={i-j for i,j in product(codes,repeat=2)}
    assert differences=={0,2,-2,3,-3,5,-5}
    assert {8*d % 9 for d in differences}==set(range(9))-{1,8}
    for u in range(500):
        v=(4*u+1)//3
        w=(2*v+1)//3
        assert (8*u-9*w in differences)==(u%9 not in (1,8))


def scan(d,first,last):
    # Test the residual after both nearest-integer steps, not the C++ formula.
    for i in range(first,last+1):
        if backwards(i)==4:
            base=d
        d=(backwards(i)*d+1)//3
        if backwards(i)==2 and abs(8*base-9*d) not in (0,2,3,5):
            return None
    return d


def test_lifts_and_smaller_scan():
    for m in [3,5,10]:
        assert backwards(m)==2
        n=sum(backwards(i)==2 for i in range(1,m+1))
        assert sum(scan(u,1,m) is not None for u in range(3**m))==7**n*3**(m-2*n)
    for u in range(3**5):
        w=scan(u,1,5)
        for k in (0,1,7,11):
            v=scan(u+k*3**5,1,5)
            assert v==(None if w is None else w+k*2**ceiling(5))
    assert [u for u in range(1,30001) if scan(u,1,256) is not None]==[2,3,4,5,56,57,58,59]


def test_phase_counts():
    # Consecutive forward R-words in all phases. Decompose by disjoint pairs.
    for a,b in [(8,5),(19,12),(65,41),(84,53),(485,306)]:
        assert gcd(a,b)==1
        for n in range(1,min(24,b)+1):
            words={tuple(2**((s+(i+1)*a)//b-(s+i*a)//b)
                         for i in range(n)) for s in range(b)}
            assert len(words)<=n+1
            for word in words:
                assert all((r,t)!=(2,2) for r,t in zip(word,word[1:]))
                m=word[:-1].count(2)
                assert abs(b*m-(2*b-a)*n)<2*b
                if n<=9:
                    residues=set()
                    for e in product([1,2],repeat=n):
                        if any(word[i]==2 and e[i:i+2]==(2,1) for i in range(n-1)):
                            continue
                        z=0
                        for r,d in zip(word,e):
                            z=(3*z+d)*pow(r,-1,3**n)%(3**n)
                        residues.add(z)
                    assert len(residues)==3**m*2**(n-2*m)


def test_unique_odd_predecessor_in_narrow_intervals():
    for y in range(1,400,2):
        prev=[(2**j*y-1)//3 for j in range(1,13) if (2**j*y-1)%3==0]
        for a,b in zip(prev,prev[1:]):
            assert b==4*a+1
    # The strict inequality matters for the inverse branching threshold.
    assert 3*13+1==4*10 and 3*3+1==10
def test_transfer_across_defects():
    """Finite synthetic nearby slopes test the partition and both alternatives.

    These rational pairs enforce the spacing inequality on delta by construction.
    They need not arise from a Collatz return or approximate log_2(3) as well
    as the asymptotic theorem assumes.
    """
    from bisect import bisect_right
    from math import gcd

    branches=set()
    for a,b,det in [(13,8,3),(84,53,2)]:
        # det=a*B-A*b and B>100*det*b^2.
        B=100*det*b*b+1
        while (a*B-det)%b or gcd((a*B-det)//b,B)!=1:
            B+=1
        A=(a*B-det)//b
        cuts=sorted((-i*A)%B for i in range(b))
        labels=[bisect_right(cuts,p)-1 for p in range(B)]
        r=a-b
        for p,s in enumerate(labels):
            assert (p+A)//B==1+int(s>=b-r)
            assert labels[(p+A)%B]==(r-1 if p<det else (s+r)%b)
        phases=[(-i*A)%B for i in range(B+1)]
        exceptional=[i for i,p in enumerate(phases) if p<det]
        assert exceptional[0]==0 and exceptional[-1]==B
        assert min(j-i for i,j in zip(exceptional,exceptional[1:]))>2*b*b
        jtop=phases.index(B-1)
        assert jtop>b*b and labels[B-1]==b-1

        def one_round(v):
            row=[0]*b
            for j in range(1,b+1):
                s=(-j*a)%b
                v=((2 if s<b-r else 4)*v+1)//3
                row[s]=v
            return row

        for u in [1,b//2]:
            v=u
            for _ in range(b):
                v=one_round(v)[0]
            small=v<b
            branches.add(small)
            row=one_round(v)
            if small:
                assert row[0]==v and row[-1]%2 and row[r-1]==row[r]
            w=u
            for j,p in enumerate(phases[1:],1):
                w=((1<<((p+A)//B))*w+1)//3
                if j==b*b:
                    assert w==v
                if small and j>=b*b:
                    assert w==row[labels[p]]
                elif not small and p<det:
                    assert 2*w>b
    assert branches=={True,False}
