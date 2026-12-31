"""Exact arithmetic for M640–644. The small matching tests do not prove uniqueness."""
from fractions import Fraction as F
from itertools import product
from test_occupancy623 import log2_bounds


def test_capacity_and_mask_predictions():
    rows = (('0.585','0.00359','3'), ('0.6','0.00281','3.031'),
            ('0.625','0.00156','3.084'), ('0.640','0.00086','3.116'),
            ('0.650','0.00044','3.138'), ('0.65536','0.00023','3.15'),
            ('0.66','0.000075','3.16'), ('0.66267','0.000001','3.166'))
    assert log2_bounds('3.36')[1] < F('1.749')
    for row in rows:
        l,e,A = map(F,row)
        D = F('.749')-l
        assert log2_bounds(A)[1] < 1+l and 0 < 2*e < D
        H = e*log2_bounds(D/e)[1]+(D-e)*log2_bounds(D/(D-e))[1]
        for a in log2_bounds(3):
            p = a-1
            n,t = 2*p-l, l-p
            assert 0<t<F('.16')*n
            g2 = (F('.90933')*n+F('2.13325')*t)/2
            g3 = (F('1.48032')*n+F('2.44195')*t)/3
            assert F('.416')*n+F('.98')*t < g3
            assert max(g2,g3)+H < a/F('5.054324')


def test_all_free_subsets_on_short_rotations():
    for p,q in [(7,12),(17,29),(31,53)]:
        for start in range(q):
            a = [(start-t*p)%q for t in range(10)]
            edges = [(i,i+1) for i in range(9) if a[i]>=p]
            assert len(set(sum(edges,()))) == 2*len(edges)
            assert all(a[j]==a[i]-p for i,j in edges)
            for mask in product((0,1),repeat=len(a)):
                kept = sum(mask[i]*mask[j] for i,j in edges)
                assert kept >= len(edges) - (len(a)-sum(mask))


def test_cover_with_empty_and_double_fibers():
    # Two candidate levels on the first four phases, one on the last.
    for a in product((0,1,2,3),repeat=4):
        for last in (0,1):
            for l in range(4):
                if sum(v.bit_count() for v in a)+last > 5+l:
                    continue
                for weights in product((0,1,3),repeat=4):
                    errors = sorted(min(t,4-t) for t in weights)
                    missed = 4*(1-last)
                    for v,t in zip(a,weights):
                        missed += (4-t)*(1-v%2)+t*(1-v//2)
                    assert sum(errors[:4-l]) <= missed
