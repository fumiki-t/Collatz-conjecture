"""Verify exact-odd lengths using dynamic programming on a closed graph."""
import json


def verify(data):
    # All possible ties or improvements lie in this pool for the 64 rows.
    # Compute its closure independently, with a rejecting resource bound.
    graph = {}
    for start in range(1, 2154):
        x = start
        while x not in graph:
            if len(graph) > 30000:
                return False
            graph[x] = x//2 if x%2 == 0 else (3*x+1)//2
            x = graph[x]
    nodes = sorted(graph)
    # For zero odds only powers of two reach 1.
    previous = {x:x.bit_length()-1 for x in nodes if x & (x-1) == 0}
    rows = data.get("root", [])
    if len(rows) != 64:
        return False
    for d,row in enumerate(rows, 1):
        current = {}
        for x in nodes:
            nxt = graph[x]
            table = previous if x%2 else current
            if nxt in table:
                current[x] = 1+table[nxt]
        length = min(current.values())
        source = row.get("source")
        if type(source) is not int or current.get(source) != length:
            return False
        if 2**length >= 2154*3**d:
            return False
        r = row.get("extra")
        if type(r) is not int or not 1 <= r <= d:
            return False
        if not (2**(length+r)<3**(d+r) and 2**(length+r-1)>=3**(d+r-1)):
            return False
        if json.dumps(row,sort_keys=True) != json.dumps(
            dict(d=d,length=length,source=source,extra=r),sort_keys=True):
            return False
        previous = current
    # Check the entire infinite tail for each small-height modulus, using
    # finite first arrivals and cycle multiplication by 4/3 afterwards.
    horizons = []
    for h in (1,2,4,8,16,32,33,64,128,256,512,1024):
        occupied = set()
        for root in range(1,h+1):
            x, p, v, q = root, 1, 1, 0
            for _ in range(len(nodes)+1):
                if x == 1:
                    break
                p *= 2
                if x%2:
                    q += 1
                    v *= 3
                x = graph[x]
            else:
                return False
            while p <= h*v:
                occupied.add(q)
                q,p,v = q+1,4*p,3*v
        cutoff = max(occupied)+1
        horizons.append(dict(h=h,cutoff=cutoff,holes=sorted(set(range(cutoff))-occupied)))
    expected = dict(root=rows,horizons=horizons,proves_collatz=False)
    return json.dumps(data,sort_keys=True)==json.dumps(expected,sort_keys=True)


if __name__ == "__main__":
    import sys
    from pathlib import Path
    if not verify(json.loads(Path(sys.argv[1]).read_text())):
        raise SystemExit("certificate rejected")
    print("verified 64 shortest lengths and 12 all-future cutoffs")
