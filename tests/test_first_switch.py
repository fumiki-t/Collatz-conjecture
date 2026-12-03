from fractions import Fraction as F
import pytest
from research.notes.first_switch_search import witness
from research.notes.first_switch_verify import verify, kernel


@pytest.mark.parametrize("m",[1,5,9,10,14,20,45])
def test_constructive_upper(m):
    row=witness(m)
    verify(row)
    assert row[3]<=11*m
    with pytest.raises(ValueError):
        verify((*row[:3],row[3]+1,row[4]))


def test_constant_certificates():
    a=F(9,8)
    assert (2*F(8,9)*a**10/3)**6>19
    assert (4*F(8,9)*a**10*F(27,116))**6>23
    assert a**6*19>21 and a**24*19>F(3,2)**6*27
    assert min(8**m-3**(2*m-1) for m in range(1,10))>3
    assert min(2*8**m-9**m for m in range(1,6))>5
    assert a**6>2
    assert kernel()==[(2,0),(3,1),(4,0),(6,1),(8,0),(11,1),(12,1),(15,2),(16,0)]
    assert not kernel(29)


@pytest.mark.parametrize("m",[9,10,11,14])
def test_literal_odd_entry_boundary(m):
    # Independent inverse exhaustion. Every remaining ancestor of n<s has
    # x+1 <= (3/2)^b s; prune even-only tails too, counting no signed states.
    s=8**m-5
    z=(9**m-5)//2
    w=(2*z-1)//3
    budget=2*m+4+max(0,(m-10)//4)
    todo=[(w,budget-1)]
    seen=set()
    while todo:
        x,b=todo.pop()
        if (x,b) in seen or (x+1)*2**b>s*3**b:
            continue
        if x<s:
            break
        seen.add((x,b))
        todo.append((2*x,b))
        if b and x%3==2:
            todo.append(((2*x-1)//3,b-1))
    else:
        assert m>=10
        return
    assert m<=9


@pytest.mark.parametrize("m",[10,14])
def test_other_two_phases(m):
    for phase, tail in [(1,(1,0)),(2,(1,1,1))]:
        for t in range(1,9):
            s=8**m*t-5
            x=9**m*t-5
            for bit in tail:
                if x%2!=bit:
                    break
                x=(3*x+1)//2 if bit else x//2
            else:
                assert x>s
                if phase==1:
                    assert x%3!=2
                    break
                todo=[(2*x,2*m+3+4+(m-10)//4)]
                while todo:
                    y,b=todo.pop()
                    if (y+1)*2**b>s*3**b:
                        continue
                    assert y>=s
                    todo.append((2*y,b))
                    if b and y%3==2:
                        todo.append(((2*y-1)//3,b-1))
                break
        else:
            pytest.fail("no literal phase representative")
