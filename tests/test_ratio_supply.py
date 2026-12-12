import json
from pathlib import Path
import subprocess
import sys
from fractions import Fraction

import pytest

BASE = Path(__file__).resolve().parents[1]/"research"/"notes"/"ratio-20261212"


@pytest.mark.parametrize("mode", ["valid", "missing", "length", "sibling", "order"])
def test_ratio_witness(mode):
    data = json.loads(subprocess.check_output([sys.executable, BASE/"controls.py"]))
    if mode == "missing":
        data.pop()
    elif mode == "length":
        data[-1][-1][1] += 1
    elif mode == "sibling":
        data[2][4][3] += 6
    elif mode == "order":
        data[0], data[1] = data[1], data[0]
    result = subprocess.run([sys.executable, "-I", "-S", "-O", BASE/"verify.py"],
                            input=json.dumps(data), text=True, capture_output=True)
    assert (result.returncode == 0) == (mode == "valid")


def test_real_source_separation_fails_with_ones():
    def coordinate(x):
        u, c = x, Fraction(1)
        for _ in range(4):
            if u == 5:
                return x*c
            assert u % 6 in (1, 5)
            n = 3*u+1
            c *= Fraction(3, n & -n)
            u = n // (n & -n)
        pytest.fail("missing root")

    assert coordinate(23) < coordinate(13) < coordinate(35)
