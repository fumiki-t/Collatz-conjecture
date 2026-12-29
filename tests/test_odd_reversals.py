"""Exploratory integer controls M35-M40. No asymptotic status promotion."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache

def odd(x):
    z=3*x+1
    e=(z&-z).bit_length()-1
    return z>>e,e

def trace(x,n):
    y=[x];v=[]
    for _ in range(n):
        x,k=odd(x)
        y.append(x);v.append(k)
    return y,v

def test_exact_weights():
    assert 3**6308<2**9998
    for t,l,b in [(Q(91,200),Q(809,1250),7402),(Q(11,25),Q(689,1000),8455),
                  (Q(3,8),Q(289,500),9163)]:
        assert l**6308 < 2**b*t**10000
        z=t/(1-t)/l
        a=t/l
        assert z+z*z+z**3 <16
        if b==7402:
            c=t*t/l
            s=1+a; w=1+c+c*c
            assert 0<1-(z-a)*s and s<16384*(1-(z-a)*s)
            assert 0<1-a*w and w<16384*(1-a*w)
        else:
            d=t**3/l/(1-t) if b==8455 else t**3/l
            h=[1,1-d] if b==8455 else [1,1-a*d,1-a*d-d]
            # Potential for proper prefix of 13+ or 113. All rows checked.
            for j,value in enumerate(h):
                assert value>0
                row=a*h[min(j+1,len(h)-1)]+z-a-(d if j==len(h)-1 else 0)
                assert value-row>Q(1,16384)
    assert 7405*135<10**6 and 8460*118<10**6 and 9170*109<10**6

def test_parity_residues_and_half():
    for x in range(1,2**16,2):
        y,v=trace(x,3)
        assert (x%16==3)==(v[0]==1 and v[1]>=3)
        assert (x%64==55)==(v==[1,1,3])
        assert (x%64==61)==(v==[3,1,1])
        assert (x%128==1)==(v==[2,2,2])
        if x%16==3:
            yy,vv=trace((x-1)//2,2)
            assert yy[2]==y[2] and vv==[2,v[1]-2]
            assert yy[1]!=y[1]
        if v[:2]==[1,1]:assert 4*y[2]>9*x
        if v[0]>=3:assert 4*x>9*y[1]
        if x>1 and v==[2,2,2]:assert 4*x>9*y[3]
    assert trace(1,3)[0]==[1]*4
    assert trace(7,3)[0]==[7,11,17,13]
    assert trace(7,4)[0][-1]==5

def test_truncation():
    # The stored complete letters stop BEFORE threshold. Check all 2^b lifts.
    for b in range(2,15):
        seen={}
        for x in range(1,2**(b+1),2):
            u=x; v=[]; cost=0
            while True:
                u,e=odd(u)
                if cost+e>=b:break
                v.append(e);cost+=e
            key=tuple(v)
            assert seen.setdefault(key,x%(2**b))==x%(2**b)
        assert len(seen)==2**(b-1)

def hits(w,p):
    return (w==(1,1) if p=='U' else
            (w==(2,2,2) or len(w)==1 and w[0]>=3) if p=='D' else
            (len(w)==2 and w[0]==1 and w[1]>=3) if p=='H' else
            w==(1,1,3) if p=='P' else w==(3,1,1))

def greedy(w,requests):
    start=count=0
    for j in range(1,len(w)+1):
        if any(hits(w[i:j],requests[count%len(requests)]) for i in range(max(start,j-3),j)):
            start=j;count+=1
    return count

def optimal(w,requests):
    @lru_cache(None)
    def dp(i,k):
        if i==len(w):return 0
        a=dp(i+1,k)
        for j in range(i+1,min(len(w),i+3)+1):
            if hits(w[i:j],requests[k%len(requests)]):
                a=max(a,1+dp(j,k+1))
        return a
    return dp(0,0)

def test_matches():
    for w in product((1,2,3),repeat=7):
        for req in ('UD','DU','H','PV','UDPHDV'):
            assert greedy(w,req)==optimal(w,req)

def test_adversarial_and_tight_examples():
    words={'11101'*a+'1100'*b for a in range(5) for b in range(5)}
    words.update(map(''.join,product(('110','111'),repeat=4)))
    starts={2**m-1 for m in range(1,26)}|{8**m-5 for m in range(1,26)}
    for w in words:
        m=len(w)
        if not m:continue
        q=C=0
        for i,ch in enumerate(w):
            if ch=='1':q+=1;C=3*C+2**i
        x=(-C*pow(3**q,-1,2**m))%(2**m) + 2**m
        u=x
        for ch in w:
            assert u%2==int(ch)
            u=(3*u+1)//2 if u%2 else u//2
        while x%2==0:x//=2
        starts.add(x)
    for x in starts:
        y,v=trace(x,40)
        for i in range(38):
            assert (y[i]%16==3)==(v[i]==1 and v[i+1]>=3)
        for req in ('DU','H','PV'):
            assert greedy(tuple(v),req)==optimal(tuple(v),req)
    # The smallest nontrivial half-join on a trajectory with z>initial.
    cases=[]
    for x in range(3,16,2):
        y,_=trace(x,20)
        for i,z in enumerate(y):
            if z%16==3 and (z-1)//2>x:cases.append((x,i,z))
    assert min(cases)==(15,2,35)

def test_pullback_depth_and_spacing():
    good=bad=pairs=0
    for x in range(1,20001,2):
        y,v=trace(x,36)
        marks=[]
        for j in range(len(y)-2):
            if y[j]%16!=3: continue
            z=(y[j]-1)//2
            for b in range(1,j+1):
                q=2**v[j-b]*z-1
                if q%3:
                    assert (y[j]+1)%3**b
                    bad+=1
                    break
                z=q//3
                assert z%2 and 0<z<y[j-b]
                assert not (y[j]+1)%3**b
                assert y[j-b]+1>=4*2**b
                good+=1
            for i in marks:
                b=0
                while (y[i]+1)%3**(b+1)==0 and (y[j]+1)%3**(b+1)==0:b+=1
                r=j-i
                P=2**sum(v[i:j])
                E=P*(y[j]+1)-3**r*(y[i]+1)
                assert 0<E<=3**r*(P//2**r-1)
                assert E%3**b==0 and P>2**b
                pairs+=1
            marks.append(j)
    assert min(good,bad,pairs)>0
    assert trace(15,4)[0]==[15,23,35,53,5]
    assert trace(17,2)[0]==[17,13,5]
    assert trace(7,4)[0]==[7,11,17,13,5]
    # Earliest odd source >=3 with an H hit at j>=1 and even one blocked inverse step.
    assert min((s,i,y) for s in range(3,41,2)
                  for i,y in enumerate(trace(s,40)[0][1:],1) if y%16==3 and (y+1)%3)==(25,1,19)

def test_depth_markers():
    t=Q(3,8);l=Q(5921,10000)
    z=t/(1-t)/l;a=t/l;c=t*t/l;d=z-a-c
    assert z+z*z+z**3<16 and l**6308<2**9382*t**10000 and 9385*1065<10**7
    for m in (2,3):
        f=[1]+[1-a**(m-i)*d for i in range(1,m+1)]
        for i,x in enumerate(f):
            row=c*f[1]+a*f[i+1 if 1<=i<m else 0]+(d if i!=m else 0)
            assert x-row==1-z+c*a**(m-1)*d>Q(1,16384)
        count=0
        for x in range(1,2**13,2):
            y,v=trace(x,m+1)
            if v[:-1]!=[2]+[1]*(m-1) or v[-1]<3:continue
            assert y[m-1]%16==3
            assert (y[m-1]+1)%3**(m-2)==0 and (y[m-1]+1)%3**(m-1)
            count+=1
        assert count
