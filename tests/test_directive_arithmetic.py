from __future__ import annotations
import copy,json,unittest
from pathlib import Path
from verifier import verify_directive_arithmetic as v
BASE=Path(__file__).resolve().parents[1]
DATA=json.loads((BASE/'artifacts/directive_arithmetic_evidence.json').read_text())

class Tests(unittest.TestCase):
    def test_complete_finite_evidence(self):
        r=v.validate(DATA,extra=False)
        self.assertTrue(r['valid']);self.assertEqual(r['source_exclusion_queries'],20)
        self.assertEqual(r['distinct_finite_prefixes'],10)
    def test_functional_equations(self):self.assertEqual(v.finite_FE(),2667)
    def test_flatness(self):self.assertEqual(v.flatness_diagnostics(),1206)
    def test_periodic_boundaries(self):self.assertEqual(v.periodic_controls(),4)
    def test_duplicate_json(self):
        with self.assertRaises(ValueError):json.loads('{"a":1,"a":2}',object_pairs_hook=v.unique_object)
    def test_proof_flag(self):
        d=copy.deepcopy(DATA);d['proves_collatz']=True
        with self.assertRaises(ValueError):v.validate(d,False)
    def test_status(self):
        d=copy.deepcopy(DATA);d['status']='VERIFIED_THEOREM'
        with self.assertRaises(ValueError):v.validate(d,False)
    def test_missing_query(self):
        d=copy.deepcopy(DATA);d['certificates'].pop()
        with self.assertRaises(ValueError):v.validate(d,False)
    def test_extra_field(self):
        c=copy.deepcopy(DATA['certificates'][0]);c['guaranteed_all_orbits']=True
        with self.assertRaises(ValueError):v.check_cert(c,DATA['auxiliaries'])
    def test_float_int(self):
        c=copy.deepcopy(DATA['certificates'][0]);c['R']=float(c['R'])
        with self.assertRaises(ValueError):v.check_cert(c,DATA['auxiliaries'])
    def test_bad_auxiliary(self):
        key=next(iter(DATA['auxiliaries']));a=copy.deepcopy(DATA['auxiliaries'][key])
        a['p'][0]['0']=a['p'][0].get('0',0)+3
        with self.assertRaises(ValueError):v.validate_aux(key,a)
    def test_common_factor(self):
        key=next(iter(DATA['auxiliaries']));a=copy.deepcopy(DATA['auxiliaries'][key])
        for side in ('p','q'):
            for i,p in enumerate(a[side]):a[side][i]={str(int(e)+1):c for e,c in p.items()}
        with self.assertRaises(ValueError):v.validate_aux(key,a)
    def test_composition_float(self):
        rows=copy.deepcopy(DATA['compositions']);rows[0]['R']=1.0
        with self.assertRaises(ValueError):v.check_compositions(rows)

for field in ('R','P','D','leading_order','leading_v2','height_exponent','valuation_loss','prefix_length','source_bits','aux_norm','height_cost','height_factor'):
    def test(self,key=field):
        c=copy.deepcopy(DATA['certificates'][0]);c[key]+=1
        with self.assertRaises(ValueError):v.check_cert(c,DATA['auxiliaries'])
    setattr(Tests,'test_modified_'+field,test)
for field in ('word_sha256','source_hex_sha256'):
    def test(self,key=field):
        c=copy.deepcopy(DATA['certificates'][0]);c[key]='0'*64
        with self.assertRaises(ValueError):v.check_cert(c,DATA['auxiliaries'])
    setattr(Tests,'test_modified_'+field,test)

del test


class BoundaryTests(unittest.TestCase):
    def test_full_degree_shifted_flatness(self):
        data=json.loads((BASE/'artifacts/directive_arithmetic_regressions.json').read_text())
        self.assertEqual(v.boundary_regressions(data)['full_degree_flatness_cases'],80)
    def test_rational_separation(self):
        result=v.rational_separation_checks()
        self.assertEqual(result['rational_source_presentations'],315)
        self.assertGreater(result['rational_distinct_pairs'],0)
        self.assertGreater(result['rational_equal_pairs'],0)
    def test_s10_rank_zero_and_late_split(self):
        P=[0]*10+[-1];Q=[0]*10+[1]
        w='1'+'0'*4095
        self.assertEqual(v.flatness_witness(w,P,Q,v.F(1,3)),(11,12,4074))
        with self.assertRaises(ValueError):v.flatness_witness(w[:4085]+'1'+w[4086:],P,Q,v.F(1,3))
        # No constraint after coefficient 4095: the input need not be periodic forever.
        self.assertEqual(v.flatness_witness(w+'1',P,Q,v.F(1,3)),(11,12,4074))
    def test_flatness_premises(self):
        for b,P,Q in [(0,[0],[1]),(1,[0],[0]),(1,[1],[1])]:
            with self.subTest(b=b,P=P,Q=Q),self.assertRaises(ValueError):v.flatness_witness('0'*4096,P,Q,b)
    def test_endpoint_arithmetic(self):
        self.assertEqual(4096-10-1035,3051)
        self.assertEqual(3051-1035,2016)
        self.assertEqual(1035-11+1,1025)
        self.assertLess(81,128)  # f=2/3 repeat-only threshold, not a float decision.
    def test_unbounded_level_rejected(self):
        c=copy.deepcopy(DATA['certificates'][0]);c['level']=9
        with self.assertRaises(ValueError):v.check_cert(c,DATA['auxiliaries'])
    def test_composition_order_matters(self):
        images=lambda x,y:tuple(''.join(x[int(c)] for c in w) for w in y)
        self.assertNotEqual(images(v.PATTERNS[0],v.PATTERNS[1]),images(v.PATTERNS[1],v.PATTERNS[0]))
    def test_uniform_delay_corruption(self):
        data=json.loads((BASE/'artifacts/directive_arithmetic_regressions.json').read_text())
        data['uniform_delay'][0]['next_source']=1
        with self.assertRaises(ValueError):v.boundary_regressions(data)


import pytest


@pytest.mark.parametrize('group,key',[('height_gap','two'),('height_gap','three'),('flatness_constants','degree'),('flatness_constants','states'),('flatness_constants','last_second_start'),('flatness_constants','test_coefficients'),('flatness_constants','repeat_margin')])
@pytest.mark.parametrize('convert',[float,bool])
def test_constant_types(group,key,convert):
    d=copy.deepcopy(DATA);d[group][key]=convert(d[group][key])
    with pytest.raises(ValueError):v.validate(d,False)


@pytest.mark.parametrize('field',['P','D','level','bound_power','height_cost','valuation_loss','leading_order','prefix_length'])
def test_certificate_bool(field):
    c=copy.deepcopy(DATA['certificates'][0]);c[field]=bool(c[field])
    with pytest.raises(ValueError):v.check_cert(c,DATA['auxiliaries'])


def test_verifier_import_boundary():
    import ast
    tree=ast.parse(Path(v.__file__).read_text())
    for node in ast.walk(tree):
        names=[x.name for x in node.names] if isinstance(node,ast.Import) else [node.module or ''] if isinstance(node,ast.ImportFrom) else []
        assert not any(n.split('.')[0] in {'src','sympy','directive_arithmetic_search'} for n in names)


if __name__=='__main__':unittest.main()
