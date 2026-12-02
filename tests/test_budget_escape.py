import copy
import json
from itertools import product
from pathlib import Path

from research.notes.ancestor_budget_envelope import least_ancestor, tail_line
from research.notes.large_target_ancestor import large_target_ancestor
from research.notes.budget_escape_search import evidence
from research.notes.budget_escape_verify import verify


RECORD = Path(__file__).resolve().parents[1]/"research/notes/budget_escape_evidence.json"


def test_certificate_and_tampering():
    data = json.loads(RECORD.read_text())
    assert evidence() == data and verify(data)
    for field in ("source","length","extra","d"):
        corrupt = copy.deepcopy(data)
        corrupt["root"][40][field] = 0
        assert not verify(corrupt)
    corrupt = copy.deepcopy(data)
    corrupt["horizons"][6]["holes"] = []
    assert not verify(corrupt)


def test_small_power_gap_and_coattainment():
    for q in range(1,19):
        p = (3**q).bit_length()-1
        assert 4*min(3**q-2**p,2**(p+1)-3**q) >= 2**q
    for d in range(2,41):
        x = 2*(2**d-1)
        bits = []
        for _ in range(d+1):
            bits.append(x%2)
            x = (3*x+1)//2 if x%2 else x//2
        assert bits == [0]+[1]*d and x == 3**d-1
        def slope(word):
            return 2**len(word)*3**(d-sum(word))
        assert slope(bits[3:])-slope(bits) == 2**(d-2)


def test_large_target_cut_including_representatives():
    for d in range(1,8):
        threshold = (2*d*3**d+2**d-1)//2**d
        for y in range(threshold, threshold+43):
            k, rem = divmod(y-1,3**d)
            z,g,_ = tail_line(rem+1,d)
            assert least_ancestor(y,d) == z+g*k == large_target_ancestor(y,d)
    for d in range(1,6):
        for r in range(1,3**d+1):
            assert tail_line(r,d)[2] == 1


def test_direct_forward_table_and_historical_words():
    # Independent of inverse prototype enumeration, including k=0.
    for d in range(9):
        smallest = {}
        for source in range(1,1601):
            x, odd = source, 0
            while odd <= d:
                if x <= 1600:
                    smallest.setdefault(x,source)
                odd += x % 2
                x = (3*x+1)//2 if x % 2 else x//2
        for y,n in smallest.items():
            if y*2**d >= 2*d*3**d:
                assert large_target_ancestor(y,d) == n
    words = {"11101"*r+"1100"*s for r,s in product(range(5),repeat=2)}
    for size in range(4):
        words.update("".join(bits) for bits in product(("110","111"),repeat=size))
    for m in range(1,12):
        for x in (2**m-1,8**m-5):
            word = ""
            for _ in range(32):
                word += str(x%2)
                x = (3*x+1)//2 if x%2 else x//2
            words.add(word)
    # For these literal words the factorization of the integer slopes applies
    # even when the words come from different endpoints.
    for w in words:
        for v in words:
            d = max(w.count("1"),v.count("1"))
            if d == 0:
                continue
            gap = abs(2**len(w)*3**(d-w.count("1"))-2**len(v)*3**(d-v.count("1")))
            assert gap == 0 or 4*gap >= 2**d


def test_literal_escape_construction():
    for row in json.loads(RECORD.read_text())["root"]:
        d,l,b,r = (row[key] for key in ("d","length","source","extra"))
        k = -(b+1)*pow(2**l,-1,3**r) % (3**r) or 3**r
        target = 1 + 3**d*k
        n = 2**r*((b+1+2**l*k)//3**r)-1
        assert 1 <= n < target
        x, q = n, 0
        for _ in range(l+r):
            q += x%2
            x = (3*x+1)//2 if x%2 else x//2
        assert (x,q) == (target,d+r)
        if d <= 3:
            assert l == 2*d and r == d
            assert all(2**(l+j)-3**(d+j)>=3**j for j in range(r))


def test_target_46_all_budgets():
    arrivals = []
    for n in range(1,47):
        x,q,seen = n,0,set()
        while x not in seen and x != 46:
            seen.add(x)
            q += x%2
            x = (3*x+1)//2 if x%2 else x//2
        if x == 46:
            arrivals.append((q,n))
    records = []
    for q,n in sorted(arrivals):
        if not records or n < records[-1][1]:
            records.append((q,n))
    assert records == [(0,46),(35,31),(37,27)]
