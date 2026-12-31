"""M575–589. Only count record trees with root <= limit. No convergence oracle."""
from fractions import Fraction


def tables(limit):
    """Indexed from 1. Use limit + 1 both for infinity and for higher records."""
    if limit < 1:
        raise ValueError("positive limit required")
    stop = limit + 1
    parent = list(range(stop + 1))
    higher = [stop] * stop
    size = [1] * stop
    least = list(range(stop))
    area = [0] * stop

    def endpoint(v):
        root = v
        while parent[root] != root:
            root = parent[root]
        while parent[v] != v:
            old = v
            v = parent[old]
            parent[old] = root
        return root

    for v in range(1, stop):
        if v % 2:
            n = min(stop, (3 * v + 1) // 2)
        else:
            n = endpoint(v // 2)
            if n == v:
                n = stop
        assert v < n <= stop
        higher[v] = parent[v] = n
        if n != stop:
            size[n] += size[v]
            area[n] += (n - v) * size[v]
            least[n] = min(least[n], least[v])
    return higher, size, least, area


def readout(limit, cutoff):
    higher, size, _, area = tables(limit)
    roots = [v for v in range(1, limit + 1) if higher[v] > limit]
    assert sum(size[v] for v in roots) == limit
    mass = sum((Fraction(size[v], v) for v in roots
                if 3 * v >= 2 * limit and size[v] > cutoff), Fraction(0))
    energy = sum(size[v] ** 2 for v in roots)
    weighted = sum(r * i for r, i in zip(size[1:], area[1:]))
    return mass, energy, weighted


if __name__ == "__main__":
    for k in (5, 8, 12, 16, 18):
        x = 1 << k
        mass, energy, weighted = readout(x, k)
        print(x, k, float(mass), energy, weighted)
