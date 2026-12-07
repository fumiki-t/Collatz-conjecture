import pytest
from research.notes.uniform_return_scan import census,return_minimum
from research.notes.uniform_return_verify import verify
from research.notes.ancestor_budget_envelope import least_ancestor


def direct(y,budget):
    best=y
    todo=[(y,budget)]
    while todo:
        u,q=todo.pop()
        if (u+1)*2**q>best*3**q:
            continue
        best=min(best,u)
        todo.append((2*u,q))
        if q and u%3==2:
            todo.append(((2*u-1)//3,q-1))
    return best


def test_complete_census():
    rows=list(census())
    verify(rows)
    assert len(rows)==8 and {len(r[0]) for r in rows}=={11}
    with pytest.raises(ValueError):
        verify(rows[:-1])


def test_plateau():
    R=229371
    for j,expected in enumerate([229371,229371,181231,181231,181231,181231]):
        assert return_minimum(R,4,j,least_ancestor)==expected
        assert direct(9**j*((R+5)//8**j)-5,4+2*j)==expected


@pytest.mark.parametrize("j",[1,2,3,4])
def test_kernel(j):
    for t in range(1,10):
        R=8**j*t-5
        for b in range(7):
            assert return_minimum(R,b,j,least_ancestor)==direct(9**j*t-5,b+2*j)


def test_unbounded_family_instance():
    def follow(x,w):
        for ch in w:
            assert x%2==int(ch)
            x=(3*x+1)//2 if x%2 else x//2
        return x
    b=104
    x=2**b*104016203-1
    images=[(-1,0)]
    for i in range(11):
        images += [(3*c+2**i,r+1) for c,r in images]
    assert max(r for c,r in images if c==253)==2
    s=follow(x,"1"*b+"01000000100")
    n=(x+1)//4-1
    r=follow(n,"1"*(b-2)+"0101110111101"+"000010010")
    assert n<x<s<r and 2048*(r+5)==2187*(s+5)
    assert follow(r,"10001")==follow(s,"110"*4+"0100")
