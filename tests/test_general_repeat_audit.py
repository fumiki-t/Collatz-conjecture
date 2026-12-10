from fractions import Fraction as F
import pytest
from research.notes.general_repeat_audit import sample,cut110,affine
from research.notes.general_repeat_verify import verify,step
from research.notes.ordered_switch import classify,cycle,incoming,index


def literal(w):
    p,b,k=affine(w)
    x=1+(-b*pow(p,-1,k)-1)%k
    y=x
    for bit in w:
        assert y%2==int(bit)
        y=step(y)
    return x


def test_attachment_replay():
    rows=[]
    for w,m in (("1",5),("110",4),("1110",3),("1011",3),("11101",2),("11011",2)):
        rows+=sample(w,m)
    verify(rows)
    with pytest.raises(ValueError):
        verify(rows[:-1])
    assert [cut110(b) for b in (1,2,4,8,16,32,64)]==[10,14,22,36,64,120,231]


@pytest.mark.parametrize("u",["1","110","110110","1011","1110","11101","111011100",
                              "110"+"111"*3,"11101"*4+"1100"*4])
def test_rational_mirror(u):
    c,a=cycle(u)
    d=a.denominator
    x=a.numerator
    p=F(1)
    for bit in u:
        assert x%2==int(bit)
        if x%2:
            p*=1-F(d,3*x)
            x=(3*x-d)//2
        else:
            x//=2
        assert x>0
    assert x==a.numerator and p*c==1


def test_switch_regimes():
    assert classify("110","1","101")==0
    assert classify("110","","1")==-4
    assert not incoming("110","","1",100,0,100,1)
    assert classify("1","","1110")==F(8,11)
    for z,m,J in [("110",4,21),("1110",1,217)]:
        x=literal("1"*m+z*(J+1))
        assert incoming("1","",z,m,0,x,x)
        assert index(z,"",classify("1","",z))==J
    # Construct one ordinary source across both blocks by CRT, without
    # simulating a 100000-step run. Both dyadic divisibilities are exact.
    m,j=25000,22
    t=(-36*pow(pow(27,m,8**j),-1,8**j))%(8**j)
    t+=8**j*((19*pow(pow(16,m,11),-1,11)-t)*pow(8**j,-1,11)%11)
    R,rem=divmod(16**m*t-19,11)
    Z,rem2=divmod(27**m*t-19,11)
    assert rem==rem2==0 and R>0 and (Z+5)%8**j==0
    assert incoming("1110","","110",m,0,R,R)
    assert not incoming("1110","","110",1,0,10**8,10**8)


def test_signed_crossing():
    # Scaled +11 map moves a negative source into a positive target.
    assert (3*(-1)+11)//2==4
    # Enough to contradict the shortcut that all predecessors stay positive.
    assert (2*4-11)//3==-1


@pytest.mark.parametrize("B,X,R,n,global_drop",[
    (1,80543,120815,30201,True),(6,82861055,943839215,235959801,False)])
def test_fixed_source_order(B,X,R,n,global_drop):
    w="11110111000"
    assert X==literal("1"*B+w+"000"+"1"*7)
    assert R==3**B*(X+1)//2**B-1 and n==(R+17)//4-7
    assert n<R and (n<X)==global_drop
    assert (R+17<=4*(X+6))==global_drop


@pytest.mark.parametrize("m",[1,7,41,83])
def test_reverse_order_supply(m):
    w,p,u="11110111000","101","000"+"1"*7
    R=literal(w*m+u*2)
    assert cycle(w)[1]==17 and cycle(p)[1]==7
    assert classify(w,"",u)==F(16472,1163)-17<0
    n=(R+17)//2**((m+3)//2)-7
    assert 0<n<R
    alt=p*((7*m-1)//2)+"001"
    def end(x,word):
        for b in word:
            assert x%2==int(b)
            x=step(x)
        return x
    assert end(R,w*m+"000")==end(n,alt)
    assert alt.count("1")==7*m
    if m>=41:
        a,b=1,1
        for bit in w*m+u*2:
            a*=3 if bit=="1" else 1
            b*=2
            assert a>b
