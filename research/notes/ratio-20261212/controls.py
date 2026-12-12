"""Generate finite prefixes and sibling witnesses, not a universal threshold algorithm."""
import json


def sample(root, degree, bits):
    x, length = root, 0
    rows = []
    for j, bit in enumerate(bits, 1):
        start = 7 if degree == 1 else 6 + j**degree - (j-1)**degree
        e = [i for i in range(start, start+6) if pow(2, i, 9)*x % 9 in (4, 7)][int(bit)]
        sibling = (2**(e-6)*x-1)//3
        x = (2**e*x-1)//3
        length += e
        rows.append([e, length, x, sibling])
    return rows


if __name__ == "__main__":
    print(json.dumps([sample(z, d, bits) for z in (5, 7, 11)
                      for d in (1, 2, 3) for bits in ("000000", "111111", "010101")]))
