"""Finite checks of identities and graph boundaries, not the Subspace Theorem."""
from fractions import Fraction
from itertools import product
from collections import defaultdict


def forward(x, length):
    states = [x]
    for _ in range(length):
        x = (3*x+1)//2 if x % 2 else x//2
        states.append(x)
    return states


def parity(xs):
    return "".join(str(x % 2) for x in xs)


def lift(w):
    x = 0
    for i, bit in enumerate(w):
        if forward(x, i)[-1] % 2 != int(bit):
            x += 2**i
    return (1 << len(w)) + x


def affine(w):
    ones = [i for i, b in enumerate(w) if b == "1"]
    return 3**len(ones), 2**len(w), sum(3**j*2**i for j, i in enumerate(reversed(ones)))


def anchor(w):
    a, b, z = affine(w)
    return Fraction(z, b-a)


def check_switches(xs, w, gaps, powers):
    assert parity(xs[:-1]) == w
    assert len(gaps) == len(powers)+1
    v = [Fraction(xs[0])] + [anchor(p) for p, _ in powers] + [Fraction(0)]
    partial = Fraction(0)
    pos = 0
    for j, gap in enumerate(gaps):
        a, b, z = affine(gap)
        end = pos+len(gap)
        assert gap == w[pos:end]
        scale = 3**w[end:].count("1")
        partial += (2**pos)*scale*(a*v[j]+z-b*v[j+1])
        assert partial == 2**end*scale*(xs[end]-v[j+1]) != 0
        pos = end
        if j < len(powers):
            p, r = powers[j]
            pos += len(p)*r
            assert w[end:pos] == p*r
            for t in range(end, pos+1):
                if (t-end) % len(p) == 0:
                    assert partial == 2**t*3**w[t:].count("1")*(xs[t]-v[j+1])
    assert pos == len(w)
    assert partial == 2**pos*xs[-1]


def test_mixed_and_zero_connectors():
    patterns = [("11101", "1100"), ("1", "0"), ("10", "1110"), ("110", "110")]
    patterns += list(product(("110", "111"), repeat=2))
    for (p, q), r, s, bridge in product(patterns, (1, 3), (1, 4), ("", "00111")):
        w = "11"+p*r+bridge+q*s+"01"
        check_switches(forward(lift(w), len(w)), w,
                       ["11", bridge, "01"], [(p, r), (q, s)])


def test_integer_families_and_nonconstant_loss():
    for r in range(1, 8):
        k = 2**r
        w = "1"*k + "0"*(r+2)
        xs = forward(2**k-1, len(w))
        assert xs[-1] % 2
        check_switches(xs, w, ["", "", ""], [("1", k), ("0", r+2)])
    for m in range(2, 12):
        xs = forward(8**m-5, 3*m+5)
        w = parity(xs[:-1])
        check_switches(xs, w, ["", w[2:]], [("1", 2)])


def test_copy_cuts_forward_replay():
    # Include two adjacent powers, repeated dictionary entries, and shifted copies.
    W = "1100101"
    blocks = [(W, None), ("11101"*3, "11101"), ("1100"*2, "1100"),
              (W, None), ("0"*4, "0"), (W, None)]
    w = "".join(word for word, _ in blocks)
    xs = forward(lift(w), len(w))
    assert parity(xs[:-1]) == w
    split = [(0, Fraction(3**w.count("1")*xs[0]))]
    expected = {}
    pos = 0
    for word, p in blocks:
        end = pos+len(word)
        f = 3**w[pos:].count("1")
        g = 3**w[end:].count("1")
        v = anchor(p) if p else Fraction(0)
        if p:
            split.extend([(pos, -v*2**pos*f), (end, v*2**end*g)])
        else:
            split.append((pos, Fraction(2**pos*g*affine(word)[2])))
        for cut in range(pos+1, end+1):
            expected[cut] = (xs[pos]-v)*2**pos*f if p else xs[end]*2**end*g
        pos = end
    for a, b in [(0, 1), (1, 0), (3, 4)]:
        for cut, val in expected.items():
            total = sum(x*2**a*3**b for i, x in split if i+a < cut+a)
            assert total == val*2**a*3**b
            assert total.numerator % 2**(cut+a) == 0
            assert total.denominator % 2


def test_graph_partition_and_short_returns():
    for seq in product("01", repeat=9):
        w = "".join(seq)
        for m in range(1, len(w)):
            vertices = [w[i:i+m] for i in range(len(w)-m+1)]
            outgoing, incoming = defaultdict(set), defaultdict(set)
            for u, v in zip(vertices, vertices[1:]):
                outgoing[u].add(v)
                incoming[v].add(u)
            marks = {vertices[0], vertices[-1]} | {
                u for u in vertices if len(outgoing[u]) != 1 or len(incoming[u]) != 1}
            cuts = [i for i, u in enumerate(vertices) if u in marks]
            chains = {tuple(vertices[i:j+1]) for i, j in zip(cuts, cuts[1:])}
            edges = set(zip(vertices, vertices[1:]))
            assert sum(len(ch)-1 for ch in chains) == len(edges)
            assert "".join(w[i:j] for i, j in zip(cuts, cuts[1:])) == w[:-m]
            # Two short returns from a vertex, including different occurrences.
            choices = defaultdict(set)
            for i, u in enumerate(vertices[:-1]):
                for j in range(i+1, min(i+m//2+1, len(vertices))):
                    if vertices[j] == u:
                        choices[u].add(vertices[i+1])
            assert all(len(s) <= 1 for s in choices.values())
