"""EXT05-based exact minimum-source formula in its proved high-target range."""
from research.notes.ancestor_budget_envelope import prototype_lines


def large_target_ancestor(target, budget):
    if type(target) is not int or type(budget) is not int or target <= 0 or budget < 0:
        raise ValueError("positive integer target and nonnegative integer budget required")
    if budget == 0:
        return target
    modulus = 3**budget
    if target * 2**budget < 2*budget*modulus:
        raise ValueError("target below the uniform gap threshold")
    k, rem = divmod(target-1, modulus)
    lines = prototype_lines(rem+1, budget, modulus)
    slope = min(lines)
    return lines[slope] + slope*k
