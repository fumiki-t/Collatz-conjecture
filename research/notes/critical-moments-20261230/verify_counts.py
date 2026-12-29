"""Independent exact check. Read CSV counters and recompute by ordinary stepping."""
import csv
from pathlib import Path


def verify(rows):
    expected = [(c, j) for c, top in (("n", 48), ("k", 20)) for j in range(1, top+1)]
    if [(r["parameter"], int(r["index"])) for r in rows] != expected:
        raise ValueError("Index mismatch")
    # Pool one pass over the starts. Record the requested times using
    # direct T and reuse only the known two-cycle after the first 1.
    totals = [0] * len(rows)
    tasks = []
    for i, r in enumerate(rows):
        k = int(r["index"])
        N, t = int(r["starts"]), int(r["steps"])
        if r["parameter"] == "n":
            ok = N*3**k <= 4**k < (N+1)*3**k and t == 2*k
        else:
            ok = N == 1 << k and 4**t <= (1 << (2*k))*3**t and 4**(t+1) > 3**(t+1) * (1 << (2*k))
        if not ok:
            raise ValueError("Range or time mismatch")
        tasks.append((t, N, i))
    tasks.sort()
    for x in range(1, max(w for _, w, _ in tasks)+1):
        y, j = x, 0
        for t, N, i in tasks:
            if x > N:
                continue
            while j < t and y != 1:
                if y % 2 == 0:
                    y //= 2
                else:
                    y += y//2+1
                j += 1
            totals[i] += y % 2 if j == t else int((t-j) % 2 == 0)
    if totals != [int(r["odd"]) for r in rows]:
        raise ValueError("Odd count mismatch")
    return len(rows), sum(n for _, n, _ in tasks)


if __name__ == "__main__":
    with Path(__file__).with_name("bit_counts.csv").open() as f:
        print("Rows and total starts checked:", verify(list(csv.DictReader(f))))
