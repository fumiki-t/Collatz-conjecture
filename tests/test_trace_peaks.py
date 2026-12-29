"""Arithmetic checks for M259. Finite passages, retained words and weighted tails."""
from fractions import Fraction
from itertools import product


def test_m259_stopped_tilt_and_overshoot():
    # A hit within depth 12 has S_j <= log_2(3^12) at that hit.
    # This gives a finite exact enumeration up to depth 12.
    for threshold in (2, 3, 5, 9, 16, 31):
        hits = []

        def visit(length, total):
            if length == 12:
                return
            numerator = 3**(length+1)
            for s in range(total+1, (3**12).bit_length() - (12-length-1)):
                if numerator >= threshold * 2**s:
                    hits.append((length+1, s))
                else:
                    visit(length+1, s)

        visit(0, 0)
        p = sum(Fraction(1, 2**s) for j, s in hits)
        q = sum(Fraction(3**j, 4**s) for j, s in hits)
        assert 0 < threshold * p <= q <= 1
        assert q < Fraction(3, 2) * threshold * p
        assert all(threshold * 2**s <= 3**j < 3 * threshold * 2**(s-1)
                   for j, s in hits)


def _residue(row, digits):
    total = value = 0
    for index, gap in enumerate(row):
        total += gap
        value += 3**index * pow(2, -total, 3**digits)
    return value % 3**digits


def test_m259_earlier_gap_block_translated_digits():
    # Fixed suffix and earlier total, including two extra digits.
    for row in product((1, 2, 3), repeat=5):
        for split in (3, 4):
            first, last = row[:split], row[split:]
            for digits in (4, 5):
                modulus = 3**digits
                shift = 3**split * pow(2, -sum(first), modulus) * _residue(last, digits)
                assert (_residue(first, digits) + shift) % modulus == _residue(row, digits)


def test_m259_later_gap_block_lift_preserves_l1():
    # A signed difference at precisions q and q-1. Embedding at a fixed
    # prefix multiplies densities by 3^r but divides Haar mass by 3^r.
    q = 3
    deltas = [0] * (3**q)
    for suffix in product((1, 2, 3), repeat=q):
        residue = _residue(suffix, q)
        for y in range(residue % 3**(q-1), 3**q, 3**(q-1)):
            deltas[y] += 2 ** (3*q-sum(suffix)) * (3*(residue == y)-1)
    assert sum(deltas) == 0
    assert sum(map(abs, deltas)) > 0
    for prefix in product((1, 2, 3), repeat=2):
        r = len(prefix)
        modulus = 3**(q+r)
        lifted = [0] * modulus
        for y in range(3**q):
            z = (_residue(prefix, q+r) + 3**r * pow(2, -sum(prefix), modulus) * y)
            lifted[z % modulus] += 3**r * deltas[y]
        assert sum(map(abs, lifted)) == 3**r * sum(map(abs, deltas))


def test_m259_weighted_tail_decomposition():
    # Geometric probabilities truncated without renormalization.
    for length in range(1, 6):
        rows = list(product(range(1, 5), repeat=length))
        for threshold in (1, 2, 3):
            full = [Fraction(0)] * (3**length)
            clipped = [Fraction(0)] * (3**length)
            for gaps in rows:
                value = Fraction(3**length, 2**sum(gaps))
                z = _residue(gaps, length)
                full[z] += value
                if all(3**j <= threshold * 2**sum(gaps[:j]) for j in range(1, length+1)):
                    clipped[z] += value
            exceptional = sum(full) - sum(clipped)
            assert threshold * exceptional <= 3**length
            tail = sum(w for w in full if w > threshold)
            assert tail <= 2*exceptional + 4*sum(c**3 for c in clipped) / threshold**2


def test_m259_two_thresholds_overlap():
    # For hits within the next three steps, gaps >= 6 cannot give
    # hits involving that step. Cap the tail at 6 to preserve finiteness.
    for delay in (1, 2):
        law = list(product(range(1, 7), repeat=3 + delay))
        for s, t in ((2, 3), (3, 2), (3, 3)):
            independence = late_pair = second = 0
            first_probability = second_probability = joint_probability = 0
            for gaps in law:
                weight = Fraction(1, 2**sum(min(e, 5) for e in gaps))
                first = any(3**k >= s * 2**sum(gaps[:k]) for k in range(1, 4))
                other = any(3**k >= t * 2**sum(gaps[delay:delay+k]) for k in range(1, 4))
                early = any(3**k >= s * 2**sum(gaps[:k]) for k in range(1, delay+1))
                first_probability += weight * first
                second_probability += weight * other
                joint_probability += weight * first * other
                independence += weight * early
                late_pair += weight * first * other * (not early)
                second += weight * early * other
            assert second == independence * second_probability
            assert joint_probability <= first_probability*second_probability + late_pair
            # kappa^2 = 3/(9-4 sqrt(2)) < 9/10
            assert late_pair**2 * s*t <= Fraction(9, 10)**delay
