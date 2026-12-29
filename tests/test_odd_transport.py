"""Exact finite regression controls for the M41-M43 working proofs."""
from itertools import product
from fractions import Fraction as Q
import pytest

L = [('122','113'), ('121211122222','111111211153'),
     ('1212122121221','1111111132124')]
T = ('12121212212212121221211','11111111111211212214125')
E = ('2121212222212111','1111111111221217')

def path(x,w):
    values=[x]
    for d in map(int,w):
        x,r=divmod(3*x+1,1<<d)
        if r or not x%2:raise ValueError('not an exact odd step')
        values.append(x)
    return values

def at(x,w):
    x=Q(x)
    for d in map(int,w):
        x=(3*x+1)/(1<<d)
    return x

def depth_min(z,n,limit):
    # Find least input <= limit, or None, without enumerating inverse words.
    for x in range(1,limit+1,2):
        a=x
        for _ in range(n):
            a=3*a+1
            while a%2==0:a//=2
        if a==z:return x
    return None

def test_exact_inverse_minimum():
    # Generate the original y independently by a forward scan.
    cases=set()
    for y in range(3,3001,2):
        x=3*y+1;e=(x&-x).bit_length()-1
        if e<2:continue
        a=x>>e; x=a
        for d in range(10):
            if x%16==3:
                cases.add((min(d,2),min(e,6)))
                if e%2:
                    expected=(a-2)//3
                elif d:
                    expected=(8*a-5)//3
                else:
                    assert (x-1)//2%3==0
                    break
                assert depth_min((x-1)//2,d+1,expected)==expected
                assert (expected<y)==(e>=3)
                break
            if x%4!=3:break
            x=(3*x+1)//2
    assert {(1,2),(1,3),(1,4),(2,2),(2,4)}<=cases

def test_rational_conjugacy():
    for left,right in L+[T,E]:
        assert len(left)==len(right) and sum(map(int,left))==sum(map(int,right))
        for x in (0,1):
            offset=5 if left==E[0] else 3
            out=3 if (left,right) in L else -1
            assert 2*at(Q(x+offset,2),right)==at(x,left)+out
        # Changing a single exponent must break the identity.
        for j,d in enumerate(right):
            bad=right[:j]+str(int(d)+1)+right[j+1:]
            assert 2*at(Q(101+offset,2),bad)!=at(101,left)+out

def test_prefix_safety():
    for i,j in L[1:]+[T]:
        for w in (i,j):
            assert all(2**sum(map(int,w[:k]))<3**k for k in range(1,len(w)+1))
    for left,right in [T]:
        for w in (left+'13',right+'21'):
            assert all(2**sum(map(int,w[:k]))<3**k for k in range(1,len(w)+1))
    assert 2**sum(map(int,L[0][0]))>3**len(L[0][0])

def lift(w):
    # Start at terminal value 1 mod 2 and fix ternary digits backwards.
    y=1
    for k,v in enumerate(map(int,w[::-1])):
        y=next((2**v*(y+t*2**(1+sum(map(int,w[len(w)-k:]))))-1)//3
               for t in range(3)
               if (2**v*(y+t*2**(1+sum(map(int,w[len(w)-k:]))))-1)%3==0)
    return y

def test_schedules():
    for k in range(5):
        for sched in product(L,repeat=k):
            for d in (3,4,7):
                w=''.join(a for a,b in sched)+T[0]+'1'+str(d)
                v=''.join(b for a,b in sched)+T[1]+'2'+str(d-2)
                x=lift(w)
                for offset in (0,1):
                    s=x+offset*2**(1+sum(map(int,w)))
                    u=(s+3)//2
                    p=path(s,w);q=path(u,v)
                    assert 0<u<s and p[-1]==q[-1] and p[-2]!=q[-2]
                    assert 2*q[-3]==p[-3]-1
                    j=0
                    for a,b in sched:
                        j+=len(a)
                        assert 2*q[j]==p[j]+3
                assert sum(map(int,w))==1+sum(map(int,v))
                with pytest.raises(ValueError):path(x+2,w)

def test_explicit_pairs():
    for i,(w,v),c,d,z in [(256282617,E,5,3,184940435),
                          (689911095291,T,3,3,1063297190873)]:
        p=path(i,w+'1'+str(d));q=path((i+c)//2,v+'2'+str(d-2))
        assert p[-1]==q[-1]==z
        assert all(a!=b for a,b in zip(p[:-1],q[:-1]))
        assert (min(p[1:])>i)==(c==3)
