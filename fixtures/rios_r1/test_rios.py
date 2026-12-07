import tempfile
import unittest
from pathlib import Path
from rios import run, verify

class RiosTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / 'research.sqlite'
        self.rows = [dict(root='a', event=1, received=2, local=3, value=2),
                     dict(root='b', event=2, received=3, local=4, value=-2)]
        self.h = dict(id='synthetic-v1', cutoff=4, threshold=1, max_rows=2)
    def test_negative_result_persists_and_replays_after_reopen(self):
        result = run(self.db, self.h, self.rows, True)
        self.assertEqual(result['verdict'], 'REJECTED')
        self.assertEqual(result['proposal']['status'], 'REVIEW_REQUIRED')
        self.assertEqual(run(self.db, self.h, self.rows, True), result)
        self.assertTrue(verify(self.db, result['id'], self.h, self.rows))
    def test_positive_control(self):
        self.rows[1]['value'] = 4
        self.assertEqual(run(self.db, self.h, self.rows, True)['verdict'], 'SUPPORTED_FIXTURE')
    def test_future_local_receipt(self):
        self.rows[1]['local'] = 5
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True)
    def test_missing_evidence(self):
        del self.rows[0]['received']
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True)
    def test_duplicate_ancestry(self):
        self.rows[1]['root'] = 'a'
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True)
    def test_no_authority(self):
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, False)
    def test_budget(self):
        self.h['max_rows'] = 1
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True)
    def test_tamper(self):
        r = run(self.db, self.h, self.rows, True)
        self.rows[0]['value'] = 99
        self.assertFalse(verify(self.db, r['id'], self.h, self.rows))
    def test_boolean_clock_rejected(self):
        self.rows[0]['event'] = True
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True)
    def test_nonzero_cost_rejected(self):
        with self.assertRaises(ValueError): run(self.db, self.h, self.rows, True, cost_cents=1)

if __name__ == '__main__': unittest.main()
