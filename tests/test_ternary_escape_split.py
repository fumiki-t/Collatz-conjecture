import pytest
from research.notes.ternary_escape_split import shortest, split, remainder
from research.notes.ternary_escape_verify import verify, step


def table():
    return [[d, *(split(d,j)[0] for j in (1,2)),
             *(len(remainder(d,j)) for j in (1,2))] for d in range(1,16)]


def test_forward_exhaustion():
    assert verify(table()) == 39


def test_tamper():
    rows = table()
    rows[0][2] -= 1
    with pytest.raises(ValueError):
        verify(rows)


@pytest.mark.parametrize('d',range(1,16))
def test_realizers(d):
    for j in (1,2):
        Q,L,b = split(d,j)
        h = d+1
        r = Q-h
        k = (-(b+1)*pow(2**L,-1,3**r)) % 3**r if r else 0
        slope_gap = 3**Q-2**(L+r)
        k += 3**r*(1+b*2**r//slope_gap)
        n = (2**r*(b+1+2**L*k))//3**r-1
        y = 1+j*3**d+3**h*k
        assert 0 < n < y
        x,q = n,0
        for _ in range(L+r):
            q += x%2
            x = step(x)
        assert (q,x) == (Q,y)


def test_generic_digit_repair():
    for d in range(1,5):
        for c in range(1,3**d,3):
            L = shortest(c,d)[0]
            inc = sorted(shortest(c+j*3**d,d+1)[0]-L for j in range(3))
            assert inc[0] == 1 and inc[1] <= 2 and inc[2] <= 4
    assert sorted(shortest(1+j*3,2)[0]-2 for j in range(3)) == [1,2,4]


def test_root_22_ties():
    # Independently rule out every length <=43 with its positive source bound.
    hits = []
    for b in range(1,2**43//3**22+1):
        x,q=b,0
        for L in range(1,44):
            q += x%2
            x = step(x)
            if (x,q)==(1,22):
                hits.append((L,b))
    assert hits==[(43,251)]


def test_seven_mod_nine_exact_coverage():
    hits = []
    for n in range(1, 2**6*7//9+1):
        x,q = n,0
        for _ in range(6):
            q += x%2
            x = step(x)
        if (x,q)==(7,2):
            hits.append(n)
    assert hits == [49]
    assert (-50*pow(64,-1,243)) % 243 == 22
    for y in range(7, (14*3**7+127)//128, 9):
        early = False
        for n in range(1,y):
            x,q = n,0
            while q<=7:
                early |= x==y
                q += x%2
                x = step(x)
        assert early == (y==205)
