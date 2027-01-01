"""M765–769. Exact finite checks only, including endpoints and bad-scale loss."""
from collections import Counter
from fractions import Fraction as Q


def _simple(x):
    path,seen = [],set()
    while x not in seen:
        seen.add(x)
        path.append(x)
        x = (3*x+1)//2 if x%2 else x//2
    return path


def _windows(r):
    # Integer r_i=32 R_i. Never use the final, potentially repeated endpoint.
    n = len(r)
    assert min(r) >= 32
    assert all(-1 <= b-a <= 32 for a,b in zip(r,r[1:]))
    start = 0
    while True:
        t = 1
        while 16*t < r[start]:
            t *= 8
        assert 2*r[start] <= 32*t < 16*r[start]
        end = min(n,start+t)
        assert all(t < v <= 64*t for v in r[start:end])
        if start+t >= n:
            return start
        yield start,t
        start += t


def test_local_suffix_and_cut_accounting():
    trials = windows = 0
    for x in range(1,401):
        path = _simple(x)
        n = len(path)
        bits = [z%2 for z in path]
        for i,z in enumerate(path):
            for p in range(1,min(9,n-i)):
                # Longest prefix at i of period p with both endpoints simple.
                j = i+p
                while j < n-1 and bits[j] == bits[j-p]:
                    j += 1
                assert 2**(j-i) <= (z+1)*3**p
                trials += 1
        r = []
        for z in path:
            r.append(max(32*z.bit_length(),r[-1]-1 if r else 32))
        cuts = {j for j in range(1,n) if bits[j] != bits[j-1]}
        used = set()
        units = 0
        for start,t in _windows(r):
            assert (path[start]+1)**2 <= 2**t
            local = {j for j in cuts if start < j < start+t}
            assert not local & used
            used.update(local)
            windows += 1
            units += 1
        # End check via number of windows, including a last tail of length t.
        assert sum(Q(32,v) for v in r) <= 32*(units+1)
    assert trials > 50000 and windows > 50


def test_bad_scales_and_tail():
    # Exercise the threshold 2R=8^j, immediately above it, and a steep decline.
    for r in ([128]*8,[128]*9,[129]*65,[1024]*321,
              [2048-i for i in range(2000)]+[49+i//4 for i in range(4000)]):
        win = list(_windows(r))
        n = len(r)
        if n==8:
            assert not win
        if n in (9,65):
            assert win == [(0,n-1)]
        loss = Counter()
        tail = 0
        for start,t in win:
            assert start == tail
            tail = start+t
            loss[t] += sum(Q(32,v) for v in r[start:tail])
        for t in loss:
            assert loss[t] <= sum(Q(32,v) for v in r if t < v <= 64*t)
        assert sum(Q(32,v) for v in r[tail:]) <= 32


def test_scale_constants():
    # L=2^k. By construction u=floor((L/k)^(1/8)/128).
    for k in (72, 80, 96, 160, 320):
        L = 2**k
        lo,hi = 0,2**((k+7)//8)
        while hi-lo > 1:
            mid = (lo+hi)//2
            if (128*mid)**8*k <= L:
                lo = mid
            else:
                hi = mid
        assert lo >= 2 and 64*lo <= L
        B = (32*lo)**8
        c = (B-1).bit_length()
        assert 512*64*B*c <= L and 1024*B*(16*c+1) <= L


def test_packing_after_deep_drops():
    # R, m stored in units of 1/32. Check rational bounds on each telescoping step.
    inequal = good = 0
    for x in range(1,401):
        floor = 1 if x%2 else 10
        r = [32*max(floor,z.bit_length()) for z in _simple(x)]
        m = r.copy()
        n = len(r)
        for s in reversed(range(n-1)):
            m[s] = min(r[s],m[s+1]+1)
        for s in range(n):
            assert m[s]==min(v+i for i,v in enumerate(r[s:]))
        for s in range(n-1):
            if m[s]!=r[s]:
                inequal += 1
                assert m[s]-m[s+1]==1
                # ln(a/b) >= (a-b)/a when a>=b.
                assert Q(32,r[s]) <= 32*Q(m[s]-m[s+1],m[s])
            else:
                good += 1
                # ln(b/a) <= (b-a)/a.
                assert Q(m[s+1]-m[s],m[s]) <= Q(32,r[s])
        marked = {i for i in range(n) if m[i]==r[i]}
        while marked:
            s = min(marked)
            t = 1
            while 16*t < r[s]:
                t *= 8
            assert all(t < v <= 64*t for v in r[s:s+t])
            marked.difference_update(range(s,s+t))
    assert inequal > 500 and good > 500
