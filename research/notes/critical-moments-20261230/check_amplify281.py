"""Integer checks for M302. Neither a cycle proof nor asymptotic evidence."""
from math import comb


def min_exclusion():
    maximum_steps = count = 0
    for start in range(3, 2**19, 2):
        value = start
        for steps in range(1, 1001):
            value = (3 * value + 1) // 2 if value % 2 else value // 2
            if value < start:
                count += 1
                maximum_steps = max(steps, maximum_steps)
                break
        else:
            raise AssertionError(start)
    return count, maximum_steps


def binomial_bound():
    numerator = 0
    for a in range(20, 513):
        cutoff = 0
        while 100 * 3**cutoff <= 99 * 2**(a-1):
            cutoff += 1
        mass = sum(comb(a, q) for q in range(cutoff, a+1))
        numerator += mass << (512-a)
    assert 1000*numerator < 4315 * 2**512
    assert 2*100*3**20 < 4**20
    assert 27**10 > 10**14
    assert 3**5 < 2**8 and 3**12 > 2**19
    assert 10**4 < (3**4) * 2**7
    assert 3**10 < 4**8 < 3**11
    return (10**8 * numerator) // 2**512


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions")
    print("odd starts, maximum steps:", min_exclusion())
    print("finite sum times 10^8, rounded down:", binomial_bound())
