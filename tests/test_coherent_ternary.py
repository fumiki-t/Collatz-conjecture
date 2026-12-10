from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys
import pytest


@pytest.mark.parametrize("change", [None, "short", "low", "high"])
def test_cut_verifier(change):
    root = Path(__file__).resolve().parents[1]/"research"/"notes"
    data = json.loads(subprocess.check_output([sys.executable, root/"coherent_cuts.py"]))
    if change == "short":
        data.pop()
    elif change == "low":
        data[1] -= 1
    elif change == "high":
        data[2] += 1
    p = subprocess.run([sys.executable, "-I", "-S", "-O", root/"coherent_verify.py"],
                       input=json.dumps(data), text=True, capture_output=True)
    assert (p.returncode == 0) == (change is None)


def test_coherent_shift():
    path = lambda z: (3*z+1)//2 if z % 2 else z//2
    x, y, r = 5, 17, 0
    for i, (a, b) in enumerate(zip((5, 8, 4), (17, 26, 13))):
        assert (x, y) == (a, b)
        assert (y-x)*2**i == 3**(r+1)*4
        assert path(3) == 5 and path(path(7)) == 17
        assert path(7)-3 == 2**((i+1)-i)*4
        r += x % 2
        x, y = path(x), path(y)


@pytest.mark.parametrize("threshold", [1, Fraction(3, 2), 2])
def test_first_crossing_mass(threshold):
    words = [(0, 0)]
    kraft = mass = Fraction(0)
    while words:
        t, r = words.pop()
        c = Fraction(3**r, 2**t)
        if c > threshold:
            kraft += c*c/3**r
            mass += Fraction(1, 3**r)
        elif t < 12:
            words.extend([(t+1, r), (t+1, r+1)])
    assert 0 < mass*threshold**2 < kraft <= 1
