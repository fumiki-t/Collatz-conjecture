from itertools import product

from research.notes.ancestor_transport_search import distant_ancestor, power_endpoint, seed_certificate
from research.notes.ancestor_transport_verify import verify


def follow(x, word):
    for bit in word:
        assert x % 2 == int(bit)
        x = (3*x+int(bit))//2 if int(bit) else x//2
    return x


def test_seed_and_tamper():
    cert = seed_certificate()
    assert verify(cert)
    for key in cert:
        assert not verify({**cert, key: [] if key == "hits" else cert[key]+1})


def test_literal_distant_joins():
    word = "1101101110101011100"
    for a in (*range(1, 33), 64, 128, 256):
        s, smaller, path = distant_ancestor(a)
        assert 0 < smaller < s and (s-763) % (2**19 * 3**a) == 0
        assert a < sum(path) <= 6*a
        assert follow(smaller, path) == s
        y = follow(s, word)
        assert y > s and (2*y-1)%3 == 0
        peer = (2*y-1)//3
        assert 0 < peer < s and follow(peer, [1]) == y
        for t in range(1, 20):
            assert 3**word[:t].count("1") > 2**t
    for seed in range(1, 41):
        if seed % 3:
            for a in range(1, 8):
                s, smaller, path = distant_ancestor(a, seed=seed, length=5)
                assert follow(smaller, path) == s and 0 < smaller < s


def inverse(y, bits):
    for bit in reversed(bits):
        if bit == "1":
            if y%3 != 2:
                return None
            y = (2*y-1)//3
        else:
            y *= 2
    return y


def test_two_sided_inverse_transport():
    words = {"11101"*r + "1100"*s for r,s in product(range(5), repeat=2)}
    for size in range(4):
        words.update("".join(p) for p in product(("110", "111"), repeat=size))
    for m in range(1, 13):
        for x in (2**m-1, 8**m-5):
            bits = []
            for _ in range(32):
                bits.append(str(x%2))
                x = (3*x+1)//2 if x%2 else x//2
            words.add("".join(bits))
    for size in range(7):
        words.update("".join(p) for p in product("01", repeat=size))
    for word in words:
        q = word.count("1")
        for y in range(1, 41):
            z = inverse(y, word)
            other = inverse(y+3**q, word)
            assert (z is None) == (other is None)
            if z is not None:
                assert other-z == 2**len(word)
                assert follow(z, word) == y


def test_sharp_modulus_and_missing_source_order():
    # At budget one higher, even the sets of words may differ.
    for q in range(1, 10):
        y = 3**q-1
        assert inverse(y, "1"*q) == 2**q-1
        assert inverse(y+3**(q-1), "1"*q) is None
    # Source order alone cannot distinguish different visits by the same source.
    assert follow(1, "101") == follow(1, "1") == 2
    assert 3**2 * 2 < 3 * 2**3


def test_compressed_convergent_examples():
    for a in (*range(1, 17), 32, 64):
        e, digits, residue = power_endpoint(a)
        s, _, path = distant_ancestor(a)
        k = (s-763)//(2**19 * 3**a)
        assert e >= 10 and digits == 12+sum(path)
        assert pow(2,e,3**digits) == residue == (776+3**(12+a)*k) % 3**digits
