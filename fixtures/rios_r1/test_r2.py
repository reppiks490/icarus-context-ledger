import json, os, sqlite3, subprocess, sys, tempfile, unittest
from pathlib import Path
from r2 import execute, verify, identity

class R2(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/'r.db'
        self.spec=dict(cutoff=5, threshold=1, max_rows=4, max_bytes=4096, cost_cents=0, rival=0)
        self.rows=[dict(root='a',event=1,received=2,local=3,value=-2),dict(root='b',event=2,received=3,local=4,value=2)]
    def runit(self, **kw): return execute(self.db,self.spec,self.rows,authorized=True,**kw)
    def test_negative_and_rival(self):
        r=self.runit(); self.assertEqual(r['verdict'],'REJECTED'); self.assertEqual(r['rival'],'TIED'); self.assertTrue(verify(self.db,self.spec,self.rows))
    def test_positive(self):
        self.rows[0]['value']=3; self.assertEqual(self.runit()['verdict'],'SUPPORTED_FIXTURE')
    def test_order_idempotency(self):
        a=self.runit(); self.rows.reverse(); self.assertEqual(a,self.runit())
        with sqlite3.connect(self.db) as c: self.assertEqual(c.execute('select count(*) from results').fetchone()[0],1)
    def test_cost_unknown(self):
        self.spec['cost_cents']=None
        with self.assertRaises(ValueError): self.runit()
    def test_byte_budget(self):
        self.spec['max_bytes']=1
        with self.assertRaises(ValueError): self.runit()
    def test_future(self):
        self.rows[0]['local']=6
        with self.assertRaises(ValueError): self.runit()
    def test_duplicate(self):
        self.rows[1]['root']='a'
        with self.assertRaises(ValueError): self.runit()
    def test_unauthorized(self):
        with self.assertRaises(ValueError): execute(self.db,self.spec,self.rows)
    def test_crash_before_commit(self):
        cmd=[sys.executable,'-c','import json,sys,os; from r2 import execute; execute(sys.argv[1],json.loads(sys.argv[2]),json.loads(sys.argv[3]),authorized=True,before_commit=lambda:os._exit(73))',str(self.db),json.dumps(self.spec),json.dumps(self.rows)]
        self.assertEqual(subprocess.run(cmd).returncode,73)
        self.assertFalse(verify(self.db,self.spec,self.rows)); self.assertTrue(self.runit()); self.assertTrue(verify(self.db,self.spec,self.rows))
    def test_corrupt_receipt(self):
        self.runit()
        with sqlite3.connect(self.db) as c: c.execute("update results set body='{}'")
        self.assertFalse(verify(self.db,self.spec,self.rows))
        with self.assertRaises(ValueError): self.runit()
    def test_spec_change_identity(self):
        a=identity(self.spec,self.rows); self.spec['rival']=3; self.assertNotEqual(a,identity(self.spec,self.rows))
    def test_replay_input_change(self):
        self.runit(); self.rows[0]['value']=5; self.assertFalse(verify(self.db,self.spec,self.rows))
    def test_bool_budget(self):
        self.spec['max_rows']=True
        with self.assertRaises(ValueError): self.runit()
    def test_no_schema_extension(self):
        self.spec['live']=True
        with self.assertRaises(ValueError): self.runit()
    def test_missing_root(self):
        self.rows[0]['root']=''
        with self.assertRaises(ValueError): self.runit()
    def test_positive_cost(self):
        self.spec['cost_cents']=1
        with self.assertRaises(ValueError): self.runit()
if __name__=='__main__': unittest.main()
