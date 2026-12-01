"""Elementary checks for the odd-count cost of joining an all-odd segment."""


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def valuation3(x):
    a = 0
    while x % 3 == 0:
        x //= 3
        a += 1
    return a


def test_inverse_tree():
    for t in range(1, 7):
        for a in range(1, 4):
            modulus = 2**t
            s = 3**a * (-pow(3**a, -1, modulus) % modulus)
            x = s
            for _ in range(t):
                assert x % 2 == 1
                x = step(x)
            assert x == 3**t*((s+1)//modulus)-1
            layer = {(x, 0)}
            for _ in range(t+a+8):
                assert all(z >= s or q > t+valuation3(s) for z,q in layer)
                layer = {(2*z, q) for z,q in layer} | {
                    ((2*z-1)//3, q+1) for z,q in layer if z%3 == 2
                }


def test_forward_and_sharp_example():
    hits = set()
    for s in range(3, 81, 2):
        targets = {}
        x = s
        while x % 2:
            x = step(x)
            targets[x] = len(targets)+1
        for n in range(1, s):
            y, q = n, 0
            for _ in range(41):
                if y in targets:
                    assert q >= targets[y]+valuation3(s)+1
                    hits.add((s,n,y,q))
                q += y%2
                y = step(y)
    assert (5,3,8,2) in hits


def test_second_halving_peer():
    for a in range(1, 32):
        k = -15 * pow(64, -1, 3**a) % (3**a)
        s, peer = 64*k+15, 54*k+13
        x = s
        for bit in (1, 1, 1, 1, 0, 0):
            assert x%2 == bit
            x = step(x)
        assert s % 3**a == 0 and peer < s
        assert step(peer) == x == 81*k+20
