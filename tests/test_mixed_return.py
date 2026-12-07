import pytest
from research.notes.mixed_return_scan import census
from research.notes.mixed_return_verify import verify


def trace(n,word):
    for c in word:
        assert n%2==int(c)
        n=(3*n+1)//2 if n%2 else n//2
    return n


def test_cuts_and_tamper():
    rows=list(census())
    verify(rows)
    with pytest.raises(ValueError):
        verify(rows[:-1])
    with pytest.raises(ValueError):
        verify([(*rows[0][:3],7,*rows[0][4:]),*rows[1:]])


@pytest.mark.parametrize("v,t", [("0000",629),("0100",383)])
def test_literal_comparison(v,t):
    m=40
    R=8**m*t-5
    assert R%3==0
    word="110"*m+v+"110"*2
    if v=="0000":
        n=(R+5)//2**(m+1)-1
        other="1"*(2*m-1)+"01100"+"10"+"110"
    else:
        n=(3*R-5)//4
        other="110"*(m-1)+"10001"+"110"*2
    assert 0<n<R and trace(R,word)==trace(n,other)
    assert other.count("1")<=word.count("1")
    p,q=1,1
    for c in word:
        p*=3 if c=="1" else 1
        q*=2
        assert p>q


def test_positive_inverse_sharp_drop():
    # Finite precursor checks below the sufficient m>=40 theorem.
    for m in (5,6,7,8):
        t=next(i for i in range(1,33) if (9**m*i-5)%32==16)
        z=trace(8**m*t-5,"110"*m+"00001")
        todo=[(z,2*m+1)]
        best=z
        while todo:
            u,b=todo.pop()
            if (u+1)*2**b>best*3**b:
                continue
            best=min(best,u)
            todo.append((2*u,b))
            if b and u%3==2:
                todo.append(((2*u-1)//3,b-1))
        assert best==2**(2*m-1)*t-1
