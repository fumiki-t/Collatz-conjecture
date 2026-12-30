"""Finite checks for M336–M339. Run with Python 3, assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def log_bounds(n):
    """Rational enclosure of ln(n), argument reduction to [1,2]."""
    def ln12(x):
        z = (x - 1) / (x + 1)
        a = 2 * sum(z**i / i for i in range(1, 33, 2))
        return a, a + 2 * z**33 / (33 * (1 - z*z))
    e = n.bit_length() - 1
    a, b = ln12(F(n, 2**e))
    l, u = ln12(F(2))
    return e*l + a, e*u + b


def entropy_checks():
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    assert F(158496, 100000) < l3/u2 < u3/l2 < F(158497, 100000)
    for h, lower, u in ((1,3818,3), (2,5091,5), (4,7522,7),
                        (6,9819,9), (8,12008,12)):
        c = [comb(h,k) for k in range(h+1)]
        entropy_upper = h - sum(i*log_bounds(i)[0] for i in c) / (2**h*u2)
        assert h*l3/u2 > F(lower, 1000)*(2-l3/u2)*entropy_upper
        assert 1000*u < lower
    assert 12001 < 12008 and 1053 < 1200


def split_log(x):
    """x = 2**b * s, 1 <= s < 2, exactly."""
    b = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**b:
        b -= 1
    return b, x/F(2)**b


def actual_checks():
    beta = F(10,9)  # 2**beta in the note
    theta = F(4,3)   # 2**theta
    cap = F(9,4)
    assert cap*beta/2 < theta
    cases = carried = nonconstant = 0
    for m in range(1, 16384, 2):
        y, V, coeff = [m], [0], [F(1)]
        for i in range(1, 20):
            z = 3*y[-1]+1
            v = (z & -z).bit_length()-1
            r = coeff[-1] * F(3, 2**v)
            if max(max(coeff),r) > cap*min(min(coeff),r):
                break
            y.append(z >> v)
            V.append(V[-1]+v)
            coeff.append(r)
        minimum = min(coeff)
        levels = [split_log(z/minimum) for z in coeff]
        for j,k in combinations(range(1,len(y)),2):
            if levels[j][0] != levels[k][0]:
                continue
            b = levels[j][0]
            low,high = sorted((levels[j][1],levels[k][1]))
            H = min(low, 2/beta)
            if high > H*beta:
                continue
            cases += 1
            last_C = last_Y = last_x = None
            for t in range(j+1):
                x = split_log(H*beta/F(3)**t)[1]
                e = x/beta
                C = H*2**b/(3**t*e)
                assert C.denominator & (C.denominator-1) == 0
                if last_x is not None:
                    assert x == split_log(last_x*theta)[1]
                weights = []
                for u in (j,k):
                    z = levels[u][1]/H
                    w = F(2)**(1 + split_log(z*e)[0] - levels[u-t][0])
                    assert w in (1,2)
                    assert F(2)**(V[u-t]-V[u]) == C*w/2
                    assert x <= cap*beta/2 or w == 2
                    weights.append(w)
                U = weights[0]-weights[1]
                Y = weights[0]*y[j-t]-weights[1]*y[k-t]
                if not t:
                    assert U == 0
                else:
                    assert last_C/C in (2,4)
                    assert 3*Y == (last_C/C)*last_Y-U
                    carried += 1
                    nonconstant += int(U != 0)
                P_w = 2**V[j-t]-F(2)**(V[j]-V[k]+V[k-t])
                P_Z = 2**V[j-t]*y[j-t]-F(2)**(V[j]-V[k]+V[k-t])*y[k-t]
                assert P_w == 2**V[j]*C*U/2
                assert P_Z == 2**V[j]*C*Y/2
                last_C,last_Y,last_x = C,Y,x
    assert cases and carried and nonconstant
    return cases, carried, nonconstant


def factored(vectors):
    support = {}
    for eps in product(range(2), repeat=len(vectors)):
        i = sum(e*u for e,(u,v) in zip(eps,vectors))
        j = sum(e*v for e,(u,v) in zip(eps,vectors))
        assert i not in [a for a,b in support]
        support[i,j] = (-1)**sum(eps)
    return support


def synthetic_checks():
    # Two slopes, each repeated twice. There are four points per edge.
    S = factored([(12,19),(24,38),(41,65),(82,130)])
    assert len(S) == 16 and sum(S.values()) == 0
    edge_cost = 0
    for b,a in ((12,19),(41,65)):
        classes = {}
        for i,j in S:
            classes.setdefault(b*j-a*i,[]).append((i,j))
        edge_cost += min(len(classes[min(classes)]),len(classes[max(classes)]))-1
        for group in classes.values():
            for k in range(2):
                assert sum(S[i,j]*i**k for i,j in group)==0
            assert sum(S[i,j]*i**2 for i,j in group)
    assert edge_cost == 6 <= len(S)//2
    # Collinear support. Exact multiplicity 4, coordinate 1.
    S = factored([(41*2**k,65*2**k) for k in range(4)])
    moments = [sum(c*(i//41)**k for (i,j),c in S.items()) for k in range(5)]
    assert moments[:4] == [0]*4 and moments[4]
    # Normalised evaluations with denominator a power of 2.
    # Artificial periodic valuation sequence, not an integer Collatz cycle.
    for n in (1,67,71,67*71):
        for i in range(1,42):
            assert sum(c*F(2)**(((i+n*l)*65)//41-(i*65)//41-n*a)
                       for (l,a),c in S.items()) == 0
    for h in range(1,9):
        for u in range(-h,h+1):
            for f in (2,4):
                if u and u % 3 == 0:
                    assert (f*(u//3)) % 3 != 0
    return edge_cost


def two_value_checks():
    # Synthetic rational recurrence, sampled at stride 2.
    # Three-term normalised cycle on one residue, two on the other.
    a, b = 3, 2
    labels = ((1,2,1), (2,4))
    periods = [len(row) for row in labels]
    d = b*6
    w, C, D = {}, {}, {}
    for i in range(-200,201):
        t, s = divmod(i,b)
        row = labels[s]
        A, B = min(row), max(row)
        w[i] = F(2)**(a*t)*row[t % periods[s]]
        C[i] = F(2)**(a*t)*(A+B)
        D[i] = F(2)**(2*a*t)*A*B
        assert w[i]**2-C[i]*w[i]+D[i] == 0
        if i-d >= -200:
            assert w[i] == w[i-d]*2**(6*a)
            assert C[i] == C[i-b]*2**a
            assert D[i] == D[i-b]*2**(2*a)
    assert d*d+b*d+b <= 3*d*d
    for L in (20,32,150,331,891):
        for b in range(1,L+1):
            for delta in (F(b,100*L**2), F(2*b,100*L**2), F(1,8)):
                k = min(F(L**2,b),1/delta).__floor__()
                assert F(1,200) <= k*delta <= 1
                assert k*b <= L**2
    return len(w)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    entropy_checks()
    print("entropy thresholds: 5")
    print("orbit pairs, transport steps, nonzero differences:", actual_checks())
    print("synthetic convex-hull cost:", synthetic_checks())
    print("synthetic two-value identity positions:", two_value_checks())
    print("proves_collatz=false")


def test_entropy_thresholds():
    entropy_checks()


def test_phase_transport():
    assert actual_checks() == (253, 419, 144)


def test_convex_hull():
    assert synthetic_checks() == 6


def test_two_values():
    assert two_value_checks() == 401


def test_moving_width_margins():
    eps = F(1, 128)
    u = F(1, 12)+eps
    assert (u, 2*u) == (F(35, 384), F(35, 192))
    assert 2*u < F(1, 5)
    assert F(1053, 100)*u < 1
    for h, lower, v in ((8, 12008, F(1053, 100)),
                        (6, 9819, 9), (4, 7522, 7)):
        assert v < (1-eps*v)*F(lower, 1000)
    # Small inputs only. They cannot certify "all sufficiently large".
    missed = []
    counts = [0, 0]
    for m in range(2, 20001):
        n = 1
        while (n+1)**192 <= m**35:
            n += 1
        x, a, b = m, 1, 1
        for _ in range(2*n):
            a *= 3 if x % 2 else 1
            b *= 2
            x = (3*x+1)//2 if x % 2 else x//2
            if a < b:
                assert x < m
                counts[0] += 1
                break
            if a >= 4*b or (4*b-a)**128*m < b**128:
                counts[1] += 1
                break
        else:
            missed.append(m)
    assert counts == [17081, 2827]
    assert (len(missed), missed[0], missed[-1]) == (91, 3, 19451)
