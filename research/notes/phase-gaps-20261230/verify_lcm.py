"""Second check for the M365 floor inequality. Integer arithmetic only."""
import ast
from math import lcm
from pathlib import Path


def verify(data):
    if len(data) != 149 or not all(type(v) is int for v in data):
        return False
    unit = lcm(*range(1, 151))
    den = unit * 10**7
    a = [0, -sum(v*(unit//d) for d, v in enumerate(data, 2))]
    a.extend(v*unit for v in data)
    if sum(max(v, 0) for v in a) >= 18*den:
        return False
    jumps = [0]*2001
    for d in range(1,151):
        for j in range(d,2001,d):
            jumps[j] += a[d]
    value = 0
    for v in jumps[1:]:
        value += v
        if 100000*value < 99999*den:
            return False
    k = 2**17
    cap = 0
    for d in range(2,151):
        power = d**k
        digit = power.bit_length()-1
        cap -= (a[d]//d)*(digit + (a[d] < 0))
    return cap*1000 < 1495*k*den


if __name__ == '__main__':
    source = Path(__file__).resolve().parents[3] / 'tests/test_gap365.py'
    data, = [ast.literal_eval(n.value) for n in ast.parse(source.read_text()).body
             if isinstance(n, ast.Assign) and n.targets[0].id == 'CERTIFICATE']
    if not verify(data):
        raise SystemExit("invalid M365 coefficients")
    print("verified 149 supplied coefficients, 2000 steps and logarithm bound")
