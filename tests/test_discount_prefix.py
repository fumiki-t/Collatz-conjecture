import pytest
from research.notes.discount_prefix_search import data,scan,weight
from research.notes.discount_prefix_verify import verify


def source(word):
    x=0
    for i,ch in enumerate(word):
        z=x
        for _ in range(i):
            z=(3*z+1)//2 if z%2 else z//2
        if z%2!=int(ch):
            x+=2**i
    return x or 2**len(word)


def run(x,word):
    for bit in word:
        assert x%2==int(bit)
        x=(3*x+1)//2 if x%2 else x//2
    return x


def test_census():
    rows=list(scan())
    verify(rows)
    assert len(rows)==8
    with pytest.raises(ValueError):
        verify(rows[:-1])


@pytest.mark.parametrize("b,m",[(3,2),(80,2),(96,40)])
def test_changed_prefix(b,m):
    g,w="01000000111","0101110110110010"
    original="1"*b+g+"110"*m+"0100"
    x=source(original)
    s=run(x,"1"*b+g)
    assert (s+5)%3 and x%4==3
    n=(x+1)//4-1
    alt="1"*(b-2)+w+"110"*(m-2)+"10001"
    assert 0<n<x and run(x,original)==run(n,alt)
    assert original.count("1")==alt.count("1")
    for j,expected in [(None,0),(0,None),(1,2),(2,2)]:
        k,h,c=data(g,j)
        r=weight(k,c)
        assert (r-h if r>=0 else None)==expected


@pytest.mark.parametrize("c",[-9,-7,-4,-3,-2,-1,0,1,3,7,9])
def test_arbitrary_length_by_positive_inverse_only(c):
    # All lengths, no mirror or signature used in the oracle.
    b,k,h=24,2,0
    assert 4**b>=2*(1+3**k+abs(c))*3**b
    t=next(t for t in range(1,5) if (3**b*t+c)%4==0)
    x=2**b*t-1
    y=(3**b*t+c)//4
    best=x
    stack=[(y,b)]
    seen=set()
    while stack:
        u,d=stack.pop()
        if (u,d) in seen or (u+1)*2**d>best*3**d:
            continue
        seen.add((u,d))
        best=min(best,u)
        stack.append((2*u,d))
        if d and u%3==2:
            stack.append(((2*u-1)//3,d-1))
    r=weight(k,c)
    assert best==(2**(b+h-r)*t-1 if r>h else x)
