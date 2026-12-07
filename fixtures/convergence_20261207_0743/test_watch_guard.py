import copy
import math
import unittest
from datetime import timedelta
from probe_upstream import NOW, cases, inputs, u
from watch_guard import guarded_assess

class WatchGuard(unittest.TestCase):
    def test_exact_upstream_reproduces_permissive_cases(self):
        actual={n:u.assess(s,NOW,p)[0] for n,s,p in cases()}
        self.assertEqual(actual['clean'],'GREEN')
        self.assertEqual(actual['chained_unknown'],'UNKNOWN')
        self.assertEqual({k:v for k,v in actual.items() if k not in ('clean','chained_unknown')},
                         {k:'GREEN' for k in ('missing_attempted','success_exceeds_attempts','negative_attempted','nan_age','inf_bound','nan_floor','bool_floor','future_40ms','over_bound_40ms','fallback')})
    def test_guard_denies_all_ten_permissive_cases(self):
        for name,s,p in cases():
            with self.subTest(name=name):
                verdict,reasons=guarded_assess(s,NOW,p)
                if name=='clean': self.assertEqual((verdict,reasons),('GREEN',[]))
                elif name=='chained_unknown': self.assertEqual(verdict,'UNKNOWN')
                else: self.assertIn(verdict,('RED','UNKNOWN')); self.assertTrue(reasons)
    def test_valid_exact_age_boundary(self):
        s,p=inputs();s['canonical_gate']['at']=(NOW-timedelta(seconds=60)).isoformat()
        self.assertEqual(guarded_assess(s,NOW,p),('GREEN',[]))
    def test_nonfinite_peer_bound_denied(self):
        s,p=inputs();p['components']['peer_packet']['max_age_s']=float('nan')
        self.assertEqual(guarded_assess(s,NOW,p)[0],'UNKNOWN')
    def test_missing_policy_denied(self):
        s,p=inputs();self.assertEqual(guarded_assess(s,NOW,{})[0],'UNKNOWN')
    def test_empty_delivery_denied(self):
        s,p=inputs();p['delivery']={};self.assertEqual(guarded_assess(s,NOW,p)[0],'UNKNOWN')
    def test_invalid_count_types(self):
        for val in (True,2.0,'2',None,-1):
            with self.subTest(val=val):
                s,p=inputs();s['scheduled_runs_24h']['canonical_gate']['attempted']=val
                self.assertNotEqual(guarded_assess(s,NOW,p)[0],'GREEN')
    def test_invalid_policy_type_does_not_crash(self):
        s,p=inputs();p['components']['canonical_gate']=None
        self.assertEqual(guarded_assess(s,NOW,p)[0],'UNKNOWN')
    def test_unaware_now_denied(self):
        s,p=inputs();self.assertEqual(guarded_assess(s,NOW.replace(tzinfo=None),p)[0],'UNKNOWN')
    def test_failing_run_cannot_be_laundered(self):
        s,p=inputs();s['canonical_gate']['conclusion']='failure'
        self.assertEqual(guarded_assess(s,NOW,p)[0],'RED')
    def test_does_not_mutate_inputs(self):
        s,p=inputs();before=copy.deepcopy((s,p));guarded_assess(s,NOW,p);self.assertEqual((s,p),before)
    def test_huge_integer_bound_denied_without_overflow(self):
        s,p=inputs();p['components']['canonical_gate']['max_age_s']=10**1000
        self.assertEqual(guarded_assess(s,NOW,p)[0],'UNKNOWN')
    def test_remote_cadence_missing_derivation_denied(self):
        s,p=inputs();p['delivery']['canonical_gate'].pop('schedule_derivation')
        self.assertEqual(guarded_assess(s,NOW,p)[0],'UNKNOWN')
    def test_known_failed_run_wins_over_unknown_delivery(self):
        s,p=inputs();s['canonical_gate']['conclusion']='failure';s['scheduled_runs_24h']['canonical_gate']['attempted']=None
        self.assertEqual(guarded_assess(s,NOW,p)[0],'RED')
