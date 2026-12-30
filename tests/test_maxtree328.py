"""Bounded exact checks of M328–M331. No asymptotic assertion is tested."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def crossings(length):
    """First upcrossings by surviving prefixes; rescale to common denominators."""
    v, pnum, wnum, denom = [1], 0, 0, 1
    for j in range(1, length+1):
        u = [a+b for a, b in zip(v+[0], [0]+v)]
        if 3**(len(u)-1) > 2**j:
            count = u.pop()
        else:
            count = 0
        pnum = 2*pnum+count
        # Maintain denominator 3**j, using the number of ups at the crossing.
        wnum = 3*wnum+count*3**(j-len(u)) if count else 3*wnum
        denom *= 3
        v = u
    return Q(pnum, 2**length), Q(wnum, denom)


def test_walk_and_dp():
    for length in range(1, 11):
        p = w = Q(0)
        for bits in product((0, 1), repeat=length):
            value = Q(1)
            for bit in bits:
                value *= Q(3**bit, 2)
                if value > 1:
                    p += 1
                    w += 1/value
                    break
        assert crossings(length) == (p/2**length, w/2**length)

    p, w = crossings(2048)
    # gamma**2 = (2 + sqrt(3))/4.
    assert (4*Q(97, 100)**2-2)**2 > 3
    rem = Q(97, 100)**2049*Q(100, 3)
    assert 0 < w < p < 1-rem
    assert Q("0.59298260011018959991") < (1-p-rem)/(1-w)
    assert (1-p)/(1-w-rem) < Q("0.59298260011018959992")


def test_reflection():
    for bits in product((0, 1), repeat=9):
        for cap in (Q(1), Q(9, 8), Q(4, 3), Q(2)):
            pos = free = peak = weight = Q(1)
            for bit in bits:
                ratio = Q(3**bit, 2)
                free *= ratio
                peak = max(peak, free)
                pos *= ratio
                if pos > cap:
                    weight *= cap/pos
                    pos = cap
                assert weight == min(1, cap/peak)
                assert pos == free*weight


def terminal(x, n):
    """Return first point beyond n or the minimum of the eventual cycle."""
    path, seen = [], {}
    while x <= n and x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = step(x)
    if x > n:
        t = len(path)
        label = x
    else:
        t = seen[x]
        label = min(path[t:])
    return label, t, sum(y%2 for y in path[:t])


def graph_labels(n):
    """Construct weak components without following orbits to completion."""
    adjacent = defaultdict(set)
    for x in range(1, n+1):
        y = step(x)
        if y <= n:
            adjacent[x].add(y)
            adjacent[y].add(x)
    result = {}
    for x in range(1, n+1):
        if x in result:
            continue
        component, todo = set(), [x]
        while todo:
            z = todo.pop()
            if z not in component:
                component.add(z)
                todo.extend(adjacent[z])
        exits = {step(z) for z in component if step(z) > n}
        if exits:
            assert len(exits) == 1
            label = exits.pop()
        else:
            live = set(component)
            while True:
                nxt = {step(z) for z in live}
                if nxt == live:
                    break
                live = nxt
            label = min(live)
        result.update({z: label for z in component})
    return result


def test_cap_defect():
    for n in (4, 7, 8, 17, 48, 257, 1024, 1500):
        length = (n.bit_length()-1)//2
        labels = graph_labels(n)
        values = {x: terminal(x, n) for x in range(1, n+1)}
        early = defaultdict(int)
        for x, (z, t, q) in values.items():
            assert z == labels[x]
            if z > n and t <= length:
                assert x > isqrt(n)
                early[z] += 1
            if z <= n and t == 0:
                continue
            if t and step(x) <= n:
                v, s, h = values[step(x)]
                assert (z, t, q) == (v, s+1, h+x%2)
                assert ((z > n and t == length+1)
                        == ((z <= n or t > length) !=
                            (v <= n or s > length)))
        assert all(v <= 2*isqrt(n) for v in early.values())
