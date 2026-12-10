"""Check witness integrity and exercise the transfer on adversarial words."""
import json
from pathlib import Path
import subprocess
import sys
import pytest

ROOT = Path(__file__).resolve().parents[1] / "research" / "notes"


@pytest.mark.parametrize("mode", ["valid", "source", "slope", "missing"])
def test_witness(mode):
    rows = json.loads(subprocess.check_output([sys.executable, ROOT/"precision_budget.py"]))
    if mode == "source":
        rows[-1][-1] += 1
    if mode == "slope":
        rows[0][2] = "1"
    if mode == "missing":
        rows.pop()
    proc = subprocess.run([sys.executable, "-I", "-S", "-O", ROOT/"precision_verify.py"],
                          input=json.dumps(rows), text=True, capture_output=True)
    assert (proc.returncode == 0) == (mode == "valid")


@pytest.mark.parametrize("seed", [2**9-1, 8**4-5])
def test_fixed_source(seed):
    from math import gcd
    x, b, q = seed, 0, 0
    for t in range(1, 46):
        bit = x % 2
        if bit:
            b = 3*b + 2**(t-1)
        q += bit
        x = (3*x+1)//2 if bit else x//2
        D = 3**q-2**t
        if D > 0:
            g = gcd(D, b)
            assert g % 3 != 0
            assert (D//g*seed + b//g)*g == 2**t*(x-seed)


@pytest.mark.parametrize("word", ["1"*9, "110111110", "11101", "1100",
                                   "11101"*2+"1100"*3])
def test_literal_suffix_transfer(word):
    # Start with the actual least positive source of the chosen finite word.
    x = 0
    for j, bit in enumerate(word):
        z = x
        for _ in range(j):
            z = (3*z+1)//2 if z % 2 else z//2
        if z % 2 != int(bit):
            x += 2**j
    x = x or 2**len(word)
    y = x
    for bit in word:
        assert y % 2 == int(bit)
        y = (3*y+1)//2 if y % 2 else y//2
    r = word.count("1")
    # Same ternary class guarantees the transported source and literal path.
    for delta in (1, 2):
        z = x+delta*2**len(word)
        for bit in word:
            assert z % 2 == int(bit)
            z = (3*z+1)//2 if z % 2 else z//2
        assert z == y+delta*3**r
