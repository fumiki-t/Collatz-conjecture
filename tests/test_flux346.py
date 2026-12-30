"""Finite checks for M346--M348. No asymptotic conclusion is inferred."""

from fractions import Fraction as Q
from itertools import product


def _step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def _factor(x):
    return Q(3 * x, 3 * x + 1) if x % 2 else Q(1)


def _pos(x):
    return max(x, 0)


def _branch(a, b, t):
    return _pos(a + b - t) - _pos(a - t) - _pos(b - t)


def test_grid_and_integer_power_mixture():
    for a, b in product(range(11), repeat=2):
        for t in range(24):
            assert _branch(a, b, t) == min(t, a, b, _pos(a + b - t))
            assert 0 <= _branch(a + 1, b, t) - _branch(a, b, t) <= 1
        for p in range(2, 6):
            # D_t is linear between successive integer knots. Integrate
            # p(p-1)t^(p-2)D_t there, exactly, by antiderivatives.
            answer = 0
            for t in range(a + b):
                slope = _branch(a, b, t + 1) - _branch(a, b, t)
                constant = _branch(a, b, t) - slope * t
                answer += slope * (p - 1) * ((t + 1) ** p - t**p)
                answer += constant * p * ((t + 1) ** (p - 1) - t ** (p - 1))
            assert answer == (a + b) ** p - a**p - b**p
        for delta in range(1, 6):
            t = Q(a + b) + Q(delta, 2)
            if a >= delta:
                assert _branch(a, b, t) == 0
                assert _branch(a + 1, b + delta, t) >= Q(delta, 2)


def test_boundary_orientation_and_attenuation():
    for cap in range(1, 101):
        # Boundary identity for arbitrary point weights, including both ends.
        weights = {x: Q(x % 11, x + 1) for x in range(1, 2 * cap + 1)}
        out = sum(w for x, w in weights.items() if x % 2 and 2 * cap - 1 < 3 * x <= 3 * cap)
        back = sum(w for x, w in weights.items() if not x % 2 and x > cap)
        divergence = sum(
            w * (int(x <= cap) - int(_step(x) <= cap)) for x, w in weights.items()
        )
        assert out - back == divergence
        for x in range(1, 2 * cap + 1, 2):
            assert _factor(x) / x == Q(3, 2 * _step(x))


def test_finite_predecessor_tree_with_discount():
    # Root 5 has a path to 1 and is outside the cycle. All edges below
    # are actual T edges. At the cut put a distribution of total mass one.
    layers = [[5]]
    children = {}
    for _ in range(15):
        layer = []
        for y in layers[-1]:
            kids = [2 * y]
            if y % 3 == 2:
                kids.append((2 * y - 1) // 3)
            assert all(_step(x) == y for x in kids)
            children[y] = kids
            layer.extend(kids)
        layers.append(layer)
    assert len(set().union(*layers)) == sum(map(len, layers))
    total = sum(x % 7 + 1 for x in layers[-1])
    mass = {x: Q(x % 7 + 1, total) for x in layers[-1]}
    h = dict(mass)
    for layer in reversed(layers[:-1]):
        for y in layer:
            mass[y] = sum(mass[x] for x in children[y])
            h[y] = sum(_factor(x) * h[x] for x in children[y])
            assert 0 < h[y] <= mass[y]
    for t in (Q(0), Q(1, 1000), Q(1, 100), Q(1, 10), Q(1, 2), Q(1)):
        d_m = d_h = loss = 0
        for y, kids in children.items():
            a, b = ([mass[x] for x in kids] + [0])[:2]
            c, d = ([_factor(x) * h[x] for x in kids] + [0])[:2]
            assert 0 <= _branch(c, d, t) <= _branch(a, b, t)
            d_m += _branch(a, b, t)
            d_h += _branch(c, d, t)
            for x in kids:
                loss += _pos(h[x] - t) - _pos(_factor(x) * h[x] - t)
        assert d_m == _pos(1 - t) - sum(_pos(mass[x] - t) for x in layers[-1])
        assert d_h - loss == _pos(h[5] - t) - sum(_pos(h[x] - t) for x in layers[-1])


def test_finite_ternary_pushforward():
    # Check the two-branch map used to obtain the Haar mean identity.
    # At each of d shortcut steps, apply either z/2 or (1+3z)/2 modulo 3^k.
    modulus = 3**4
    counts = [1] * modulus
    inverse_two = pow(2, -1, modulus)
    for depth in range(8):
        pushed = [0] * modulus
        for z, value in enumerate(counts):
            pushed[z * inverse_two % modulus] += value
            pushed[(1 + 3 * z) * inverse_two % modulus] += value
        assert sum(pushed) == modulus * 2 ** (depth + 1)
        for y in range(modulus):
            even = counts[2 * y % modulus]
            odd = 0
            if y % 3 == 2:
                v = (2 * y - 1) // 3
                odd = sum(counts[(v + i * (modulus // 3)) % modulus] for i in range(3))
            assert pushed[y] == even + odd
        counts = pushed
