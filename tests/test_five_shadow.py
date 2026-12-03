import pytest
from research.notes.five_shadow_verify import minus_kernel, path, verify


def first_budget(s,y,limit):
    best = limit+1
    for n in range(1,s):
        x,q = n,0
        while q<best:
            if x==y:
                best=q
                break
            q += x%2
            x=(3*x+1)//2 if x%2 else x//2
    return best


def test_kernel_and_tamper():
    rows=[(5,0,0),(9,7,4),(19,5,2)]
    verify(rows,(1275,1007,1615))
    with pytest.raises(ValueError):
        verify(rows[:-1],(1275,1007,1615))
    with pytest.raises(ValueError):
        verify(rows,(1275,1006,1615))


@pytest.mark.parametrize("m", [1,2,3])
def test_literal_minimum(m):
    for s in range(8**m-5,2000,8**m):
        y,p=path(s,3*m)
        budget=first_budget(s,y,p+(4 if s%3==0 else 1))
        assert budget>p
        assert (budget==p+1)==(s%3==2)
        if s%3==0:
            assert budget == p+(4 if m>=2 and s%81==60 else 5)


def test_partial_phases():
    for s in range(59,500,64):
        for t in range(7):
            y,p=path(s,t)
            assert first_budget(s,y,p+1)==p+(1 if s%3==2 else 2)
