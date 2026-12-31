"""Integer and rational checks for M707. No limiting rates are fitted here."""
from fractions import Fraction as F
from itertools import product


def test_even_loss_is_between_two_fixed_multiples():
    # exp2 of the loss from the all-odd multiplier on x+1:
    # (9/4)^e <= (3/2)^j * (x+1)/(T^j x+1) <= 3^e.
    pairs = 0
    for start in range(1, 513):
        u = start
        evens = 0
        for j in range(1, 81):
            if u % 2:
                u = (3*u+1)//2
            else:
                u //= 2
                evens += 1
            e = evens
            numerator = 3**j*(start+1)
            denominator = 2**j*(u+1)
            assert 9**e * denominator <= 4**e * numerator
            assert numerator <= 3**e * denominator
            pairs += 1
    assert pairs == 40960


def test_large_record_keeps_power_delay():
    # Use delta=2/3 and rational heights on both sides of a last large jump.
    # x <= a*t^(2/3) iff x^3 <= a^3*t^2 for either sign of a.
    n = 0
    for b, a in product((2, 4), (-2, -1, 0, 1, 2)):
        for h0, r0 in product(range(50, 140, 3), range(42, 147, 4)):
            h, r = F(h0, 2), F(r0, 2)
            j = int(b*h) + 20
            while (j-b*h)**3 > a**3*h**2:
                j -= 1
            i = min(j, j-2*b*(h-r))
            if i <= 0:
                continue
            assert (i-b*r)**3 <= a**3*r**2
            n += 1
    assert n > 5000
