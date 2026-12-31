"""Exact finite record and date identities for M590–596."""
from fractions import Fraction as F


def first(a, b):
    seen = set()
    while a < b:
        if a in seen:
            return None, None
        seen.add(a)
        a = (3*a+1)//2 if a%2 else a//2
    return len(seen),a


def nearest(x, steps):
    # Return 2**(the signed representative of -steps modulo log2(3)).
    j = 0
    while 3**(2*j+1) < 2**(2*steps):
        j += 1
    return F(3**j,1 << steps)


def test_record_labels_and_date_lags():
    jumps = zero = late = 0
    for y in range(9,137):
        labels = set()
        for x in range(y,2*y):
            h,z = first(x,2*y)
            if z is None:
                continue
            h1,z1 = first(x,2*y+2)
            if z1 is None or z1 == z:
                continue
            jumps += 1
            labels.add(z)
            assert z in (2*y,2*y+1) and z%3 == 2
            assert first(z,2*y+2) == (h1-h,z1)
            v,q,correction = z,0,F(1)
            for _ in range(h1-h):
                if v%2:
                    q += 1
                    correction *= F(3*v+1,3*v)
                    v = (3*v+1)//2
                else:
                    v //= 2
            assert v == z1 and F(z1,z) == correction*F(3**q,1 << (h1-h))
            r = nearest(z,h1-h)
            assert max(r,1/r) <= F(z1,z)*correction
            if correction**2 < 3 and z1*z1 < 3*z*z:
                assert r == F(3**q,1 << (h1-h))
                zero += 1
            if y <= 2**h:
                late += 1
        assert len(labels)<=1
    assert jumps > 40 and zero > 30 and late > 0


def test_twisted_clock_telescopes():
    # Check the identity modulo the circle by exponentiating in base 2.
    changes = 0
    for X in (10,20,41,97):
        for x in range(1,2*X):
            h,z = first(x,2*X)
            h2,z2 = first(x,4*X)
            if h2 is None:
                continue
            acc = F(1)
            for y in range(X,2*X):
                h1,z1 = first(x,2*y+2)
                # u(Y+1)-u(Y) = delta(Y)-log2(1+1/Y)
                assert F(z1,2*y+2)/F(z,2*y)==F(z1,z)*F(y,y+1)
                if z1!=z:
                    assert 2*y <= z < 2*y+2 and z1 <= 3*y+2
                    changes += 1
                acc *= max(nearest(z,h1-h),1/nearest(z,h1-h))
                h,z = h1,z1
            assert z==z2 and acc<6
    assert changes>40
