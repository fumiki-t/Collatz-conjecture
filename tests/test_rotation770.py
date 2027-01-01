"""Mechanical words and controls on both implications of M770–772."""
from fractions import Fraction
from itertools import product


def sign(a, b):
    # Sign of a log_2(3) - b.
    z = Fraction(3)**a-Fraction(2)**b
    return (z > 0)-(z < 0)


def prefix(k):
    n = 0
    while 3**(n+1) <= 2**k:
        n += 1
    return n


def mechanical(r):
    # Left endpoints u={-i/log_2(3)}, including the exact discontinuities.
    result = set()
    for i in range(r+1):
        nums = [prefix(k-i) if k >= i else -1-prefix(i-k) for k in range(r+1)]
        result.add(tuple(b-a for a, b in zip(nums, nums[1:])))
    return result


def lift(bits):
    x = 2**80
    y = x
    q = 0
    for i, a in enumerate(bits):
        if y % 2 != a:
            x += 2**i
            y += 3**q
        y = (3*y+1)//2 if a else y//2
        q += a
    out = [x]
    for a in bits:
        assert out[-1] % 2 == a
        out.append((3*out[-1]+1)//2 if a else out[-1]//2)
    return out


def test_all_binary_words_to_nine():
    for r in range(1, 10):
        table = mechanical(r)
        assert len(table) == r+1
        for bits in product((0, 1), repeat=r):
            seq = lift(bits)
            q = sum(bits)
            if sign(q-1, r) > 0:
                odds = [x for x in seq[:-1] if x % 2]
                assert odds[-1] > 2*odds[0]
            good = all(prefix(j-i) <= sum(bits[i:j]) <= prefix(j-i)+1
                       for i in range(r) for j in range(i+1, r+1))
            assert good == (bits in table)
            if good:
                assert all(seq[j] < 2*seq[i] for i in range(r) for j in range(i+1, r)
                           if bits[i] and bits[j])


def test_residues_and_spacing():
    words = {lift(w)[0] % 8: w for w in mechanical(3)}
    assert words == {1: (1, 0, 1), 2: (0, 1, 0), 3: (1, 1, 0), 6: (0, 1, 1)}
    for bits in product((0, 1), repeat=11):
        seq = lift(bits)
        rises = []
        for i in range(8):
            odds = [t for t in range(i, i+4) if bits[t]]
            if odds and seq[odds[-1]] > 2*seq[odds[0]]:
                rises.append((odds[0], odds[-1]))
        if any(seq[t] < seq[u] for u, v in rises for t in range(v+1, 11) if bits[t]):
            continue
        assert all(seq[u] < seq[a] for u, v in rises for a, _ in rises if v < a)


def test_sublinear_net_score_need_not_control_windows():
    # Varying ordinary starts, no claim about one infinite path.
    for m in (12, 24, 48):
        a = prefix(m)
        bits = ([1]*a+[0]*(m-a))*m
        q = sum(bits)
        assert (3**q < 2**(m*m) < 3**(q+m))
        assert sum(sum(bits[i:i+3]) in (0, 3) for i in range(len(bits)-2)) >= m*(m-4)


def test_joint_residues_from_direct_past_future():
    from functools import cmp_to_key

    # Phase {-i p} expressed as (c,k) for c+k*p.
    def boundary(i):
        if i == 0:
            return (0, 0)
        return (1+prefix(i) if i > 0 else -prefix(-i), -i)

    def compare(a, b):
        return sign(a[0]-b[0], b[1]-a[1])

    for r, b in product(range(10), repeat=2):
        d = (3**b).bit_length()
        cuts = sorted((boundary(i) for i in range(1-d, r+1)),
                      key=cmp_to_key(compare))
        residues = []
        for c, k in cuts:
            def num(j):
                return c + (prefix(j+k) if j+k >= 0 else -prefix(-j-k)-1)
            word = tuple(num(j+1)-num(j) for j in range(-d, r))
            direct = lift(word)[d]
            assert direct % 2**r == lift(word[d:])[0] % 2**r
            def alpha_floor(l):
                if l < 0:
                    return -(3**(-l)).bit_length()
                return (3**l).bit_length()-1
            gaps = [1+k+alpha_floor(c+j) for j in range(b)]
            actual = [i for i in range(1, d+1) if word[d-i]]
            assert gaps == actual[:b]
            back = sum(3**j*pow(2, -gap, 3**b) for j, gap in enumerate(gaps))
            assert (direct-back) % (3**b) == 0
            residues.append(direct % (2**r*3**b))
        assert len(set(residues)) == d+r
        if (r, b) == (2, 2):
            assert residues == [26, 2, 29, 13, 31, 19]
