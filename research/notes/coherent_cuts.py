"""Single-centre regression: cut after the prescribed number of inverse odds."""
import json


def extra(k):
    for s in range(20):  # fixture guard, never a proof of nonexistence
        nodes = [(5, 0, 0)]
        while nodes:
            y, r, t = nodes.pop()
            if 2*3**(k+s) <= 3*2**(t+s):
                continue
            if r == k:
                return s
            nodes.append((2*y, r, t+1))
            if y % 3 == 2:
                nodes.append(((2*y-1)//3, r+1, t+1))
    raise ValueError("insufficient search limit")


if __name__ == "__main__":
    print(json.dumps([extra(k) for k in range(1, 6)]))
