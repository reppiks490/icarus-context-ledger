import json,unittest
from pathlib import Path
from mffu_seam import inspect_join, MergeContractError
DATA=json.loads(Path(__file__).with_name('source_seams.json').read_text())['branches']

class MffuSeam(unittest.TestCase):
    def test_each_branch_signature_matches_its_server_call(self):
        for label in ('517','530'):
            self.assertTrue(inspect_join(DATA[label],DATA[label])['keyword_compatible'])
    def test_cross_wiring_517_server_to_530_bridge_denied(self):
        r=inspect_join(DATA['517'],DATA['530']);self.assertEqual(r['unsupported_keywords'],['journal_path']);self.assertFalse(r['keyword_compatible'])
    def test_cross_wiring_530_server_to_517_bridge_denied(self):
        r=inspect_join(DATA['530'],DATA['517']);self.assertEqual(r['unsupported_keywords'],['readback_root']);self.assertFalse(r['keyword_compatible'])
    def test_omitted_persistence_not_satisfied_by_clock_only(self):
        a=dict(DATA['517'],call='mffu_bridge = MffuBridge(clock=None)');r=inspect_join(a,DATA['517']);self.assertFalse(r['persistence_wired'])
    def test_bare_constructor_does_not_preserve_either_journal(self):
        a=dict(DATA['517'],call='mffu_bridge = MffuBridge()');self.assertFalse(inspect_join(a,DATA['517'])['persistence_wired'])
    def test_kwargs_splat_cannot_be_proven(self):
        a=dict(DATA['517'],call='mffu_bridge = MffuBridge(**kwargs)');self.assertRaises(MergeContractError,inspect_join,a,DATA['517'])
    def test_signature_variadic_cannot_hide_dropped_persistence(self):
        b=dict(DATA['517'],signature='def __init__(self, **kwargs):');self.assertRaises(MergeContractError,inspect_join,DATA['517'],b)
    def test_other_function_not_accepted(self):
        a=dict(DATA['517'],call='mffu_bridge = SomethingElse(journal_path=None)');self.assertRaises(MergeContractError,inspect_join,a,DATA['517'])
    def test_commands_are_never_promoted(self):
        for b in DATA.values():
            self.assertFalse(inspect_join(b,b)['execution_authorized'])
            self.assertTrue(inspect_join(b,b)['commands_blocked_in_excerpt'])
    def test_nonempty_commands_denied(self):
        a=dict(DATA['517'],command_contract={'commands':[{}],'execution_authorized':False,'orders_blocked':True});self.assertFalse(inspect_join(a,a)['commands_blocked_in_excerpt'])
    def test_wrong_type_authority_denied(self):
        a=dict(DATA['517'],command_contract={'commands':[],'execution_authorized':0,'orders_blocked':True});self.assertFalse(inspect_join(a,a)['commands_blocked_in_excerpt'])
    def test_explicit_none_storage_not_wired(self):
        a=dict(DATA['517'],call='mffu_bridge = MffuBridge(journal_path=None)');self.assertFalse(inspect_join(a,DATA['517'])['persistence_wired'])
    def test_required_keyword_missing(self):
        b=dict(DATA['517'],signature='def __init__(self, *, journal_path=None, required):');r=inspect_join(DATA['517'],b);self.assertFalse(r['keyword_compatible']);self.assertEqual(r['missing_required_keywords'],['required'])
    def test_unrelated_statement_rejected(self):
        a=dict(DATA['517'],call=DATA['517']['call']+'\nother_call()');self.assertRaises(MergeContractError,inspect_join,a,DATA['517'])
    def test_empty_storage_path_not_wired(self):
        a=dict(DATA['517'],call='mffu_bridge = MffuBridge(journal_path="")');self.assertFalse(inspect_join(a,DATA['517'])['persistence_wired'])
