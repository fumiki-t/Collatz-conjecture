"""Independent finite all-word check from actual forward parity cylinders."""
import json
import sys


def verify(data):
    if type(data) != list or len(data) != 5 or any(type(s) != int or not 1 <= s <= 6
                                                   for s in data):
        raise ValueError("invalid sample")
    for k, claimed in enumerate(data, 1):
        budget = k+claimed
        # A winner has 3^r/2^t > 3/2, hence t at most this exact cap.
        cap = ((2*3**budget-1)//3).bit_length()-1
        best = None
        for x in range(1, 2**cap+1):
            y, r = x, 0
            for t in range(1, cap+1):
                r += y % 2
                y = (3*y+1)//2 if y % 2 else y//2
                if r > budget:
                    break
                if (2*3**r > 3*2**t and (y-5) % 3**min(k, r) == 0):
                    best = r if best is None else min(best, r)
        if best != k+claimed:
            raise ValueError("incomplete or incorrect optimum")


if __name__ == "__main__":
    verify(json.load(sys.stdin))
    print("verified five single-centre minimum excesses by forward parity cylinders")
