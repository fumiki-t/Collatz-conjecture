import json
from pathlib import Path
import subprocess
import sys

import pytest


@pytest.mark.parametrize("mode", ["original", "missing", "source", "ancestor", "endpoint"])
def test_literal_verifier(mode):
    path = Path(__file__).resolve().parents[1]/"research"/"notes"
    rows = json.loads(subprocess.check_output([sys.executable, path/"self_sampled_controls.py"]))
    if mode == "missing":
        rows.pop(0)
    elif mode != "original":
        rows[-1][{"source": 2, "ancestor": 3, "endpoint": 4}[mode]] += 1
    result = subprocess.run([sys.executable, "-I", "-S", "-O", path/"self_sampled_verify.py"],
                            input=json.dumps(rows), text=True, capture_output=True)
    assert (result.returncode == 0) == (mode == "original")
