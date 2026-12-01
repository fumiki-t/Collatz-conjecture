"""Exact least positive ancestor with bounded odd count and unlimited length."""
from collections import deque


def prototype_lines(residue, budget, max_slope):
    """Return the smallest intercept at each allowed integer slope."""
    lines = {}
    queue = deque([(residue, 0, 0)])
    while queue:
        source, length, odds = queue.popleft()
        slope = 2**length * 3**(budget-odds)
        if slope <= max_slope:
            lines[slope] = min(source, lines.get(slope, source))
        if 2**(length+1) > max_slope:
            continue
        queue.append((2*source, length+1, odds))
        if odds < budget and source % 3 == 2:
            queue.append(((2*source-1)//3, length+1, odds+1))
    return lines


def tail_line(residue, budget):
    """Return (intercept, slope, first k>=1 from which the line suffices)."""
    if budget < 0 or not 1 <= residue <= 3**budget:
        raise ValueError("use the least positive residue modulo 3**budget")
    lines = prototype_lines(residue, budget, 3**budget+residue-1)
    slope = min(lines)
    intercept = lines[slope]
    start = 1
    for g,z in lines.items():
        if g > slope and z < intercept:
            start = max(start, (intercept-z+g-slope-1)//(g-slope))
    return intercept, slope, start


def least_ancestor(target, budget):
    if target < 1 or budget < 0:
        raise ValueError("positive target and nonnegative odd budget required")
    modulus = 3**budget
    k, remainder = divmod(target-1, modulus)
    residue = remainder+1
    if k:
        lines = prototype_lines(residue, budget, (target-1)//k)
        return min(z+g*k for g,z in lines.items())
    # At the representative itself use ordinary forward states. After the
    # last allowed odd step there may still be any number of even steps.
    for source in range(1, target+1):
        x, odds = source, 0
        while odds <= budget:
            if x == target:
                return source
            odds += x % 2
            x = (3*x+1)//2 if x%2 else x//2
    raise ArithmeticError("empty path missing")
