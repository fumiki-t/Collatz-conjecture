from itertools import product

from research.notes.safe_hierarchy_width import (
    cut, first_cut, safe_prefix, separation_horizon, trajectory,
)
from research.notes.safe_hierarchy_verify import verify


def literal_source(word):
    q = offset = 0
    for t, bit in enumerate(word):
        if bit == "1":
            q += 1
            offset = 3*offset + (1 << t)
    modulus = 1 << len(word)
    return (-offset * pow(3**q, -1, modulus)) % modulus or modulus


def test_aligned_certificate_and_tampering():
    states = trajectory(27, 14)
    word = "".join(str(x % 2) for x in states[:-1])
    proof = cut(word, 4)
    assert safe_prefix(word) == word
    assert first_cut(word, 4) == 14
    assert verify(states, 4, proof)
    assert not verify(states, 4, {d: row for d, row in proof.items() if d != 3})
    assert not verify(states, 4, {**proof, 3: (0, 0, 9)})
    assert not verify([states[0]+1, *states[1:]], 4, proof)
    assert cut(word, len(word)) is None


def test_horizon_and_formal_stretch():
    assert separation_horizon(1, 5) == (2, "crossing")
    assert separation_horizon(27, 4) == (16, "three blocks")
    for m in range(1, 25):
        states = trajectory(2**m-1, m)
        assert all(x % 2 for x in states[:-1])
        assert cut("1"*m, 2) is None


def test_unrestricted_smaller_source_join_delay():
    cloud = set(range(1, 27)) | {29, 32, 35, 38, 40, 44, 53, 80}
    assert all(trajectory(z, 1)[1] in cloud for z in cloud)
    reached = set().union(*(trajectory(z, len(cloud)) for z in range(1, 27)))
    assert reached == cloud
    hits = [(t, z) for t,z in enumerate(trajectory(27, 59)) if z in cloud]
    assert hits == [(59, 23)]


def test_adversarial_controls():
    words = {"11101"*r + "1100"*s for r,s in product(range(5), repeat=2)}
    for k in (1, 2, 3):
        words.update("".join(parts) for parts in product(("110", "111"), repeat=k))
    for m in range(1, 13):
        for s in (2**m-1, 8**m-5):
            words.add("".join(str(x % 2) for x in trajectory(s, 48)[:-1]))
    for word in words:
        states = trajectory(literal_source(word), len(word))
        assert word == "".join(str(x % 2) for x in states[:-1])
        for cap in (2, 3, 4):
            proof = cut(word, cap)
            if proof is not None:
                assert verify(states, cap, proof)
        p = safe_prefix(word)
        images = (p+"1101", p+"1110")
        sample = "".join(images[int(bit)] for bit in "1111001100")
        assert safe_prefix(sample) == sample


def test_finite_table_by_backward_residue_search():
    # Determine first horizon for each scale directly from its third residue.
    # A parent closes when its own witness arrives or its last child closes.
    expected = {2: (20, 27, 12), 3: (17, 27, 14), 4: (17, 27, 14)}
    for cap, summary in expected.items():
        observed = []
        for source in range(1, 257):
            states = trajectory(source, 128)
            limit = 128
            odd = 0
            for n, x in enumerate(states[:-1], 1):
                odd += x % 2
                if 3**odd < 2**n:
                    limit = n-1
                    break
            deadline = {}
            absent = limit+1
            for d in range(limit//3, 0, -1):
                residues = set()
                own = absent
                for t in range(0, limit-d+1, d):
                    residues.add(states[t] % (2**d))
                    if len(residues) == 3:
                        own = t+d
                        break
                children = max(deadline.get(r*d, absent) for r in range(2, cap+1))
                deadline[d] = min(own, children)
            if deadline.get(1, absent) <= limit:
                observed.append((source, deadline[1]))
        assert (len(observed), *observed[0]) == summary
