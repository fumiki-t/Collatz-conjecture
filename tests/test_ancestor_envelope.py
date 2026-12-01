from research.notes.ancestor_budget_envelope import least_ancestor, tail_line


def literal_minima(height, budget):
    """Increasing sources, marking all targets through the allowed odd count."""
    minima = {}
    for start in range(1, height+1):
        x, odd = start, 0
        while odd <= budget:
            if x <= height:
                minima.setdefault(x, start)
            odd += x % 2
            x = (3*x+1)//2 if x % 2 else x//2
    return minima


def test_all_targets():
    for d in range(6):
        truth = literal_minima(1200, d)
        for y in range(1, 1201):
            assert least_ancestor(y,d) == truth[y]
        for r in range(1, 3**d+1):
            z,g,k0 = tail_line(r,d)
            assert k0 <= max(1, min(z-1, (d+1)//2))
            for k in range(k0, 1+(1200-r)//3**d):
                assert truth[r+3**d*k] == z+g*k


def test_examples():
    assert tail_line(5,2) == (3,6,1)
    assert tail_line(1552,12) == (763,262144,1)
    assert tail_line(776,12) == (459,314928,1)
