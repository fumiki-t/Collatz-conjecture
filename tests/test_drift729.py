"""M729–730. Exact moving-band lifts and controlled changes near rational slopes."""
from fractions import Fraction as F
from math import isqrt


def floorlog(f):
    k = f.numerator.bit_length() - f.denominator.bit_length()
    return k - (f < F(2)**k)


def odd_lift(V, start):
    """Use one linear congruence. Check the entire history by direct iteration."""
    a, b = 1, 0
    for v in V[:-1]:
        a, b = 3*a, 3*b + (1<<v)
    m = 2 << V[-1]
    x = start + (((1 << V[-1])-b)*pow(a,-1,m)-start)%m
    assert x % 2 and start <= x < start+m
    path = [x]
    for left, right in zip(V,V[1:]):
        y = 3*path[-1]+1
        d = y & -y
        assert d == 1 << (right-left)
        path.append(y//d)
    assert len(set(path)) == len(path)
    return path


def test_prescribed_geometric_bands():
    # n = floor((H-log H-6)/lambda), H the exact binary log of U.
    for H in [32, 65, 96, 157]:
        U = 1 << H
        for ratio in [F(3,2), F(6,5), F(4,3), F(1),
                      F(1)+F(1,1<<180), F(1)-F(1,1<<180), F(3,4), F(5,7), F(1,2), F(3,8)]:
            f = F(3)/ratio
            powers = [F(1)]
            while 64*H*powers[-1]*f <= U:
                powers.append(powers[-1]*f)
            floors = [floorlog(r) for r in powers]
            cuts = sorted({F(1),F(2)} | {F(2 << k)/r for k,r in zip(floors,powers)})
            lo, hi = max(zip(cuts,cuts[1:]),key=lambda z:z[1]/z[0])
            V = [floorlog(r*lo) for r in powers]
            low, high = U**4*lo**3*hi, U**4*lo*hi**3
            start = 1 + isqrt(isqrt(low.numerator//low.denominator))
            assert low < start**4 and (start+(2<<V[-1])-1)**4 < high
            for i,y in enumerate(odd_lift(V,start)):
                assert U*ratio**i < y < 2*U*ratio**i


def test_boundary_residue_switch():
    # Dyadic powers of the ratio, so upward irrational ratios need no approximation.
    for a,q in [(1,1),(3,2),(2,1),(5,2),(7,3)]:
        for switch in [3*q,7*q,13*q]:
            V = [(a*i+q-1)//q+int(i%q==0 and i>=switch) for i in range(20*q+1)]
            path = odd_lift(V,1<<240)
            w = [F(y<<v,3**i) for i,(y,v) in enumerate(zip(path,V))]
            assert all(l<r for l,r in zip(w,w[1:]))
            # Equality at either seam is permitted. A middle choice has no ties.
            for U in [w[switch-q]/2, w[switch]/2, (w[switch-q]+w[switch])/4]:
                flags = []
                for i,y in enumerate(path):
                    value = F(y,3**i)**q * (1 << (a*i))
                    assert U**q <= value <= (2*U)**q
                    if i%q==0:
                        flags.append(V[i]-a*i//q)
                assert flags==[0]*(switch//q)+[1]*(21-switch//q)


def test_admissible_factor_count():
    # Small rational rotation periods. Shift one residue independently on each
    # class mod Lq, as on a piece between changes in M729.
    for q in [1,2,5,13,31]:
        for L in [1,2,5]:
            a = 2*q+1
            for mask in range(1 << L):
                V = [a*i//q - (int(i%q==0) & (mask >> ((i//q)%L)))
                     for i in range(4*L*q+1)]
                word = tuple(r-l for l,r in zip(V,V[1:]))
                assert min(word)>=1
                for k in {1,2,3,max(1,q-1),q,q+1,2*q}:
                    distinct = {word[i:i+k] for i in range(len(word)-k+1)}
                    assert len(distinct) <= (L*q if q<=k else 3*(k+1))


def test_two_switches_and_affine_recurrence():
    # q=2, a=3, boundaries i=2j. Prescribe a lift with two changes, then
    # exhibit U, R=2^(2 delta) using rational arithmetic only.
    n = 40
    B = [3*i//2+1 for i in range(n+1)]
    u = [int(i%2==0 and not 6<=i<26) for i in range(n+1)]
    y = odd_lift([b-f for b,f in zip(B,u)],1<<240)
    A,C = F(9,8),F(5,8)
    R = A*(1+F(1,2*y[0]))
    U = F(y[0],2)+F(1,4)
    assert min(y) >= (n+2)**6
    assert 1 < R < F(9,4)
    for i,t in enumerate(y):
        assert U**2*R**i < t**2 < 4*U**2*R**i
    # For even i, 2^(beta_i-B_i)=(y[0]/(2U))*(A/R)^(i/2).
    # 2^(-eps) <= 1-eps/2 for 0<=eps<=1.
    eps = F(n,(n+2)**6)
    assert 1-eps/2 < y[0]/(2*U)*(A/R)**(n//2) < 1
    Z = [F(y[i],1+u[i])-U*R**(i//2) for i in range(0,n+1,2)]
    assert [int(z<0) for z in Z] == u[::2]
    assert sum(a!=b for a,b in zip(u[::2],u[2::2])) == 2
    for j in range(n//2):
        force = C+(A-R)*U*R**j
        assert Z[j+1] == A*Z[j]+force-A*u[2*j]/6
        if u[2*j] > u[2*j+2]:
            assert force >= A/6
        if u[2*j] < u[2*j+2]:
            assert force <= 0
