"""Exact small trees and weighted cylinder identities. No limiting experiment."""

from fractions import Fraction as F
from itertools import combinations, product


def tree(s, a):
    todo = [(F(1), a, True)]
    count = units = 0
    even = odd = F(0)
    while todo:
        g, b, head = todo.pop()
        if g < s:
            assert g >= s/2
            even += g
            # Sum two successive terms and then the geometric series.
            odd += g*sum(F(3, 2**(j+1)) for j in range(2)
                         if (b*2**j) % 3 == 2)*F(4, 3)
            continue
        count += 1
        units += bool(head and b % 3)
        todo.append((g/2, 2*b, False))
        if b % 3 == 2:
            todo.append((3*g/2, (2*b-1)//3, True))
    return count, units, even, odd


def compressed(s, a):
    todo = [(F(1), a)]
    total = units = 0
    even = odd = F(0)
    while todo:
        g, b = todo.pop()
        units += bool(b % 3)
        k = 0
        while g/2**k >= s:
            k += 1
        total += k
        out = g/2**k
        even += out
        odd += out*((b*2**k) % 3)
        for e in range(1, k+1):
            v = 2**e*b
            if v % 3 == 1:
                todo.append((3*g/2**e, (v-1)//3))
    return total, units, even, odd


def test_unit_and_nonunit_fronts():
    for s, a in product((F(1), F(2, 3), F(1, 2), F(3, 8), F(1, 9), F(1, 32)),
                        range(1, 170)):
        result = tree(s, a)
        assert result == compressed(s, a)
        n, b, re, ro = result
        assert re <= s*n
        if a % 3:
            assert b <= n <= 25*b
            assert s*n/50 <= s*b/2 <= ro <= 2*s*b
        else:
            assert ro == b == 0 and re < s


def test_extra_digits_with_fixed_total():
    # Compare residual labels from iteration against the shifted kernel in (7).
    for n, h in product(range(1, 5), (1, 2, 3)):
        m = 3**(n+h)
        for t in range(n, 2*n+4):
            for ds in combinations(range(1, t), n-1):
                times = ds+(t,)
                B = sum(3**i*pow(2, -d, m) for i, d in enumerate(times)) % m
                for a in (B % 3**n, B % 3**n + m, B, B+3**n):
                    z = a
                    prev = 0
                    for d in times:
                        num = z*2**(d-prev)-1
                        assert num % 3 == 0
                        z, prev = num//3, d
                    assert (a-3**n*pow(2, -t, m)*(z % 3**h)) % m == B


def test_gap_recovery_and_unit_assignment():
    for a in range(1, 10):
        if a % 3 == 0:
            continue
        for k in range(1, 35):
            children = [(2**e*a-1)//3 if 2**e*a % 3 == 1 else None
                        for e in range(1, k+1)]
            assert sum(bool(z and z % 3) for z in children) >= 2*(k//6)
            for i, z in enumerate(children):
                if i >= 2 and z is not None and z % 3 == 0:
                    assert children[i-2] % 3 == 2
    for n in range(1, 6):
        seen = set()
        for gaps in product(range(1, 6), repeat=n):
            c = 0
            for j, e in enumerate(gaps):
                c = 2**e*c + 3**j
            key = sum(gaps), c
            assert key not in seen
            seen.add(key)
            for j in reversed(range(1, n)):
                delta = c-3**j
                assert delta & -delta == 1 << gaps[j]
                c = delta >> gaps[j]
            assert c == 1


def test_energy_cylinder_recurrence():
    rho = [F(1)]
    for n in range(1, 7):
        m = 3**n
        # Sum first-gap contributions around each orbit of a -> 2a.
        def value(a):
            period = 1
            while (a*2**period-a) % m:
                period += 1
            return sum((F(3, 2**j)*rho[((a*2**j-1)//3) % (m//3)]
                        for j in range(1, period+1) if a*2**j % 3 == 1),
                       F(0))/(1-F(1, 2**period))
        nxt = [value(a) for a in range(m)]
        U = [nxt[(2*a) % m]/2 for a in range(m)]
        V = [3*rho[(2*a-1)//3 % (m//3)]/2 if a % 3 == 2 else 0 for a in range(m)]
        assert nxt == [u+v for u, v in zip(U, V)]
        assert sum(nxt) == m
        diff = sum(y*y for y in nxt)-3*sum(y*y for y in rho)
        assert diff == F(8, 3)*sum(u*v for u, v in zip(U, V))
        rho = nxt
