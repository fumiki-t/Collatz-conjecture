"""Rational finite-depth mark, change of measure and integer threshold tests."""

from collections import Counter
from fractions import Fraction as F
from itertools import product


def exterior(y, label, depth):
    # Direct traversal by ordinary inverse steps, each node is a word.
    nodes = []
    todo = [(y, label, depth)]
    while todo:
        u, a, k = todo.pop()
        if u <= 1:
            nodes.append(u)
        if k:
            if 2*u <= 1:
                todo.append((2*u, 2*a, k-1))
            if a % 3 == 2:
                todo.append((2*u/3, (2*a-1)//3, k-1))
    return nodes


def inside(x, a, k):
    if x > 1:
        return []
    out = [x]
    if k:
        out += inside(2*x, 2*a, k-1)
        if a % 3 == 2:
            out += inside(2*x/3, (2*a-1)//3, k-1)
    return out


def through_mark(x, a, bits, depth):
    nodes = inside(x, a, depth-len(bits))
    for i, bit in enumerate(bits, 1):
        x, a = (1+2*bit)*x/2, ((1+2*bit)*a+bit)*F(1, 2)
        # 3-adic division by two, read only the required low digits.
        a = a.numerator*pow(a.denominator, -1, 3**depth) % 3**depth
        if i == len(bits):
            assert x > 1
            break
        assert x <= 1
        nodes.append(x)
        room = depth-len(bits)+i-1
        if bit:
            nodes += inside(2*x, 2*a, room)
        elif a % 3 == 2:
            nodes += inside(2*x/3, (2*a-1)//3, room)
    return nodes


def signature(nodes):
    return min(nodes), len(nodes), sum(v <= F(2, 3) for v in nodes), nodes.count(min(nodes))


def test_minimum_mark_and_tilt():
    # At fixed y the extra Jacobian for x=y/G is 1/G.
    # Compare the entire mass function, including minimum and ties.
    repeated_positions = 0
    for depth, y in product(range(1, 9), (F(9, 8), F(5, 4), F(3, 2))):
        direct = Counter()
        for a in range(2, 3**depth, 3):
            nodes = exterior(y, a, depth)
            key = signature(nodes)
            for pos, mult in Counter(nodes).items():
                direct[key, pos] += F(1, 3**depth)
                repeated_positions += mult > 1
        via = Counter()
        for l in range(1, depth+1):
            for bits in product((0, 1), repeat=l):
                g = [F(1)]
                for e in bits:
                    g.append(g[-1]*(1+2*e)/2)
                x = y/g[-1]
                if x*max(g[:-1]) > 1:
                    continue
                tilt = F(3**sum(bits), 4**l)
                assert tilt/g[-1] == F(1, 2**l)
                for a in range(3**(depth-sum(bits))):
                    nodes = through_mark(x, a, bits, depth)
                    key = signature(nodes)
                    via[key, x] += tilt/g[-1]**2/3**(depth-sum(bits))/nodes.count(x)
        assert direct == via
        assert {k:v for k,v in direct.items() if k[0][0] == k[1]} == {
            k:v for k,v in via.items() if k[0][0] == k[1]}
    # Ties occur for positions in this table, not necessarily for minima.
    assert repeated_positions


def test_two_integer_thresholds():
    for N in range(2, 72):
        edges = [set() for _ in range(N+1)]
        labels = {}
        for i in range(1, N+1):
            def step(x):
                return (x*(3 if x % 2 else 1)+x % 2)//2
            if step(i) <= N:
                edges[i].add(step(i))
                edges[step(i)].add(i)
            u, seen = i, set()
            while u <= N and u not in seen:
                seen.add(u)
                u = step(u)
            labels[i] = u if u > N else 0  # only the 1,2 cycle in this table
        left = set(range(1, N+1))
        groups = []
        while left:
            g = {left.pop()}
            todo = list(g)
            while todo:
                new = edges[todo.pop()] & left
                left -= new
                g |= new
                todo.extend(new)
            groups.append(g)
        for X in {N, N//2, N-1}:
            sizes = Counter(labels[i] for i in range(1, X+1))
            for limit in (0, 1, X//2, X, N):
                low = {labels[i] for i in range(1, limit+1)}
                for j in (1, 2, 5, 12):
                    assert sum(sizes[label] >= j for label in low) == sum(
                        min(group) <= limit and sum(v <= X for v in group) >= j
                        for group in groups)
