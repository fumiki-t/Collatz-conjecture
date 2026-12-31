"""Exact cycle-decomposition recurrence, independent of the maximum-time DP."""
from fractions import Fraction as F
from itertools import product


def scaled_means(n):
    # a[m] = 6**m E[1/M_m], b[m] = 6**m E[min(1,1/C_m)].
    a, b = [1], [0]
    for m in range(1, n+1):
        power = 3**m
        small = power << m
        b_m = 0
        choose = 1
        for q in range(m+1):
            b_m += choose * min(power, small)
            choose = choose*(m-q)//(q+1)
            small //= 3
        b.append(b_m)
        value, remainder = divmod(sum(a[m-k]*b[k] for k in range(1, m+1)), m)
        assert remainder == 0
        a.append(value)
    return a


def test_enumerate_maxima():
    for m, value in enumerate(scaled_means(11)):
        check = 0
        for word in product((1, 3), repeat=m):
            c = high = F(1)
            for b in word:
                c *= F(b, 2)
                high = max(c, high)
            check += 1/high
        assert 3**m*check == value


def test_eta_by_spitzer():
    n = 1600
    upper = F(2*scaled_means(n)[-1], 3*6**n)
    lower = upper - 20*F(29, 30)**(n+1)
    assert F(39532173340679302, 10**17) < lower < upper < F(39532173340679307, 10**17)
    assert 39532173340679306661010 < 10**23*lower < 10**23*upper < 39532173340679306661016
