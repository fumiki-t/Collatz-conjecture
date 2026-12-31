"""Separate small-minimum check for M709 by lifting the initial odd number.
No inverse of an affine coefficient, odd-run enumeration, or search import.
"""
def check_range(bound, limit):
    # At a node, starts and their current T-values are x+i*dx, y+i*dy,
    # for all integers 0 <= i < size. dx is even, dy is odd after the first step.
    stack = [(3, 2, 3, 2, (bound-1)//2, 0)]
    total = longest = 0
    while stack:
        x, dx, y, dy, size, t = stack.pop()
        assert size > 0 and x + (size-1)*dx <= bound
        if y % 2 and dy % 2 == 0:
            y, dy = 3*y+1, 3*dy
        if dy % 2 == 0:
            assert y % 2 == 0
            stack.append((x,dx,y//2,dy//2,size,t+1))
            continue
        assert t <= limit
        for bit in (0,1):
            if size <= bit:
                continue
            X, Y = x+bit*dx, y+bit*dy
            count = (size-bit+1)//2
            if Y % 2 == 0:
                stack.append((X,2*dx,Y//2,dy,count,t+1))
                continue
            # The odd site must satisfy Y-X >= 0 and 177X-50Y >= 0.
            lo, hi = 0, count-1
            for base, slope in ((Y-X,2*(dy-dx)),
                                (177*X-50*Y,2*(177*dx-50*dy))):
                if slope > 0:
                    lo = max(lo,-(base//slope))
                elif slope < 0:
                    hi = min(hi,base//(-slope))
                elif base < 0:
                    hi = -1
            remaining = max(0,hi-lo+1)
            if remaining < count:
                total += count-remaining
                longest = max(longest,t)
            if remaining:
                stack.append((X+2*lo*dx,2*dx,(3*(Y+2*lo*dy)+1)//2,
                              3*dy,remaining,t+1))
    return total, longest


def test_independent_small_minima():
    bound = 2**40
    total, longest = check_range(bound, 256)
    assert total == 2**39 - 1
    assert longest == 90


def test_small_bound_direct():
    end = 4096
    longest = 0
    for x in range(3,end,2):
        y = x
        for h in range(1,257):
            y = (3*y+1)//2 if y % 2 else y//2
            if y%2 and (y<x or 50*y>177*x):
                longest = max(longest,h)
                break
        else:
            raise AssertionError(x)
    assert check_range(end,256) == (end//2-1,longest)
