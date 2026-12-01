"""Independent reverse reachability replay for the finite 763 certificate."""
from collections import deque
import json
from pathlib import Path


def verify(certificate):
    source, length, target, pool = 763, 18, 1552, 765
    peak, depth = 125252, 108
    # Rebuild first-hit basins backwards. Treat 1 and target as terminals.
    label = {1: (1, 0, 0), target: (target, 0, 0)}
    queue = deque(label)
    while queue:
        y = queue.popleft()
        root, steps, odd = label[y]
        if steps == depth:
            continue
        parents = [(2*y, 0)]
        if y % 3 == 2:
            parents.append(((2*y-1)//3, 1))
        for x, bit in parents:
            if x > peak or x in label:
                continue
            label[x] = root, steps+1, odd+bit
            queue.append(x)
    if any(s not in label for s in range(1, pool+1)):
        return False
    hits = [[s, n, q] for s in range(1, pool+1)
            for root,n,q in [label[s]] if root == target]
    if hits != [[source,length,12]] or target*2**length//3**12 != pool:
        return False
    # Verify exact reported extrema on the subset used by the forward search.
    used = {target, 1}
    for start in range(1, pool+1):
        x = start
        while x not in used:
            used.add(x)
            x = x//2 if x%2 == 0 else (3*x+1)//2
    expected = dict(source=source,length=length,endpoint=target,odds=12,
                    pool=pool,peak=max(used),
                    depth=max(label[s][1] for s in range(1,pool+1)),hits=hits)
    return json.dumps(certificate, sort_keys=True) == json.dumps(expected, sort_keys=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    if not verify(json.loads(args.record.read_text(encoding="utf-8"))):
        raise SystemExit("seed certificate rejected")
    print("verified 765 starting values, unique hit at 763")
