"""Verify an aligned-block cut in memory using ordinary trajectory residues."""


def verify(states, cap, witnesses):
    """Check the supplied trajectory, three residues per leaf and path coverage."""
    n = len(states)-1
    if type(cap) is not int or cap < 2 or not states:
        return False
    if any(type(x) is not int or x < 1 for x in states):
        return False
    if any(2*y != (3*x+1 if x % 2 else x) for x,y in zip(states,states[1:])):
        return False
    blocked = set()
    for d, starts in witnesses.items():
        if type(d) is not int or not 1 <= d <= n//3 or len(starts) != 3:
            return False
        if any(type(t) is not int or t < 0 or t % d or t+d > n for t in starts):
            return False
        if len({states[t] % (1 << d) for t in starts}) != 3:
            return False
        blocked.add(d)
    for d in range(n//3, 0, -1):
        if all(r*d in blocked for r in range(2, cap+1)):
            blocked.add(d)
    return 1 in blocked
