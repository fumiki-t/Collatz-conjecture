"""Exact odd budgets at the root 1 and finite all-future certificates."""
import json
from functools import lru_cache


@lru_cache(None)
def first_one(source, odd_limit):
    x, length, odds = source, 0, 0
    while x != 1 and odds <= odd_limit:
        odds += x % 2
        x = (3*x+1)//2 if x%2 else x//2
        length += 1
    return (length, odds) if x == 1 and odds <= odd_limit else None


def root_rows(limit):
    length = 0
    rows = []
    for d in range(1, limit+1):
        length += 2  # append the cycle at 1
        witness = 1 if not rows else rows[-1]["source"]
        for n in range(1, (1 << length)//3**d+1):
            hit = first_one(n, limit)
            if hit is None:
                continue
            t, q = hit
            if q <= d and t+2*(d-q) < length:
                length, witness = t+2*(d-q), n
        r = 1
        while 2**(length+r) >= 3**(d+r):
            r += 1
        rows.append(dict(d=d, length=length, source=witness, extra=r))
    return rows


def horizon(h):
    occupied = set()
    for n in range(1, h+1):
        hit = first_one(n, 1024)
        if hit is None:
            raise ValueError("unresolved finite source")
        length, q = hit
        while 2**length <= h * 3**q:
            occupied.add(q)
            length += 2
            q += 1
    return max(occupied)+1, sorted(set(range(max(occupied)+1))-occupied)


def evidence():
    return dict(root=root_rows(64), horizons=[
        dict(h=h, cutoff=f, holes=holes)
        for h in (1, 2, 4, 8, 16, 32, 33, 64, 128, 256, 512, 1024)
        for f, holes in [horizon(h)]], proves_collatz=False)


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.dumps(evidence(), indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(record, encoding="utf-8")
    else:
        print(record, end="")
