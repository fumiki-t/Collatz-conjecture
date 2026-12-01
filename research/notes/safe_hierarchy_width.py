"""Exploratory aligned-block cut for shortcut Collatz. Standard library only."""
from collections import deque
import json

if __package__:
    from .safe_hierarchy_verify import verify
else:
    from safe_hierarchy_verify import verify


def trajectory(source, length):
    states = [source]
    for _ in range(length):
        x = states[-1]
        states.append((3*x+1)//2 if x % 2 else x//2)
    return states


def cut(word, cap):
    """Return first bad scales on every path, or None if one path survives."""
    if type(cap) is not int or cap < 2:
        raise ValueError("cap must be an integer >= 2")
    pending = deque([1])
    seen = set()
    witnesses = {}
    while pending:
        d = pending.popleft()
        if d in seen:
            continue
        seen.add(d)
        if 3*d > len(word):
            return None
        starts = {}
        for t in range(0, len(word)-d+1, d):
            starts.setdefault(word[t:t+d], t)
            if len(starts) == 3:
                witnesses[d] = tuple(starts.values())
                break
        else:
            pending.extend(d*r for r in range(2, cap+1))
    return witnesses


def first_cut(word, cap):
    if cut(word, cap) is None:
        return None
    lo, hi = 0, len(word)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if cut(word[:mid], cap) is None:
            lo = mid
        else:
            hi = mid
    return hi


def safe_prefix(word):
    p = 1
    for n, bit in enumerate(word, 1):
        if bit == "1":
            p *= 3
        if p < 1 << n:
            return word[:n-1]
    return word


def separation_horizon(source, cap):
    """Find a sufficient disagreement length. Termination uses the note's lemma."""
    if type(source) is not int or source < 1:
        raise ValueError("positive integer source required")
    if type(cap) is not int or cap < 2:
        raise ValueError("integer cap >= 2 required")
    length = 1
    while True:
        states = trajectory(source, length)
        word = "".join(str(x % 2) for x in states[:-1])
        safe = safe_prefix(word)
        if len(safe) < length:
            return len(safe)+1, "crossing"
        proof = cut(word, cap)
        if proof is not None:
            if not verify(states, cap, proof):
                raise RuntimeError("invalid residue witness")
            return length, "three blocks"
        length *= 2


def run():
    result = {}
    for cap in (2, 3, 4):
        hits = []
        for source in range(1, 257):
            states = trajectory(source, 128)
            word = safe_prefix("".join(str(x%2) for x in states[:-1]))
            n = first_cut(word, cap)
            if n is not None:
                proof = cut(word[:n], cap)
                if not verify(states[:n+1], cap, proof):
                    raise RuntimeError("cut failed independent residue replay")
                hits.append((source, n, proof))
        result[cap] = dict(count=len(hits), first=hits[:1])
    return json.dumps(result, sort_keys=True)


if __name__ == "__main__":
    print(run())
