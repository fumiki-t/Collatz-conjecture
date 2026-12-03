import pytest
from research.notes.four_bit_scan import rows
from research.notes.four_bit_verify import verify,forward


def test_table_and_tamper():
    data=list(rows())
    verify(data)
    with pytest.raises(ValueError):
        verify(data[:-1])


@pytest.mark.parametrize("m",[1,2,3,13,40,41,127])
def test_literal_return(m):
    for t in range(1,17):
        s=8**m*t-5
        v,z=forward(s,3*m+4)
        if v.endswith("0100"):
            assert v=="110"*m+"0100"
            for j in range(min(4,m)):
                n=3*9**j*(s+5)//(4*8**j)-5
                w="110"*(m-1-j)+"10001"
                assert forward(n,len(w))==(w,z)
                assert n>0
                if m>=40:
                    assert (n<s)==(j<=2)
            break
    else:
        pytest.fail("no suffix")


def test_interior_replay():
    # Test necessity and sufficiency by trying the original prefix backwards
    # from the replacement, not by constructing the conjugated source.
    nontrivial=set()
    for x in range(1,500):
        for d in range(9):
            u,y=forward(x,d)
            if forward(y,7)[0]!="1100100":
                continue
            z=(3*y-5)//4
            for bit in reversed(u):
                if bit=="0":
                    z*=2
                elif z%3==2:
                    z=(2*z-1)//3
                else:
                    break
            else:
                assert 0<z<x and (y+5)%3**u.count("1")==0
                if "1" in u:
                    nontrivial.add(True)
                continue
            assert (y+5)%3**u.count("1")!=0
            nontrivial.add(False)
    assert nontrivial=={True,False}
