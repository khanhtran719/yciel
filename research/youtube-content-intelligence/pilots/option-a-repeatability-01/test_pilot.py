"""Independent fixtures: reference arithmetic and actual subprocess/filesystem failures."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
import pilot

SCRIPT = 'Dòng mở.\nCái giá hiện ra.\nKết còn mở.\n'

def sample():
    evidence = [{'start': 2, 'end': 2, 'quote': 'Cái giá hiện ra.'}]
    return {
        'script_id': 'YT-EXP-001', 'full_read': True,
        'dimensions': [{'id': f'N{i:02d}', 'anchor': 75, 'rationale': 'Fixture rationale',
                        'counterevidence': 'Fixture limitation', 'confidence': 'medium',
                        'evidence': copy.deepcopy(evidence)} for i in range(1, 11)],
        'strengths': [{'text': 'Fixture strength', 'evidence': evidence}],
        'issues': [{'dimension': 'N08', 'severity': 'minor', 'text': 'Fixture issue',
                    'evidence': evidence, 'change': 'Read aloud', 'validation': 'Ask a listener'}],
        'brief_compliance': 'Fixture only', 'limitations': ['Not real evaluation'],
        'editorial_decision': 'REVISE_AND_REVIEW', 'integrity': 'NOT_ASSESSED',
        'production': 'NOT_ASSESSED', 'market': 'NE', 'ctr': 'NE', 'retention': 'NE'}

class ContractTests(unittest.TestCase):
    def test_reference_arithmetic(self):
        self.assertEqual(pilot.validate_output(sample(), SCRIPT, 'YT-EXP-001'), [])
        self.assertEqual(pilot.score(sample()), {'total': 75.0, 'coverage': 100})
        x = sample(); x['dimensions'][2]['anchor'] = 50
        self.assertEqual(pilot.score(x)['total'], 71.25)

    def test_ne_never_becomes_zero_or_reweighted(self):
        x = sample(); x['dimensions'][2]['anchor'] = None; x['dimensions'][2]['evidence'] = []
        self.assertEqual(pilot.validate_output(x, SCRIPT, 'YT-EXP-001'), [])
        self.assertEqual(pilot.score(x), {'total': None, 'coverage': 85})

    def test_bad_contracts(self):
        mutations = []
        x=sample(); x['dimensions'].pop(); mutations.append(x)
        x=sample(); x['dimensions'][1]['id']='N01'; mutations.append(x)
        x=sample(); x['dimensions'][0]['anchor']=True; mutations.append(x)
        x=sample(); x['dimensions'][0]['anchor']=80; mutations.append(x)
        x=sample(); x['script_id']='YT-EXP-002'; mutations.append(x)
        x=sample(); x['full_read']=False; mutations.append(x)
        x=sample(); x['retention']='90%'; mutations.append(x)
        x=sample(); x['extra']='unsupported'; mutations.append(x)
        x=sample(); x['dimensions'][0]['evidence']=[]; mutations.append(x)
        for x in mutations:
            with self.subTest(x=x): self.assertTrue(pilot.validate_output(x, SCRIPT, 'YT-EXP-001'))

    def test_invalid_locators_and_quotes(self):
        for e in [{'start':0,'end':2,'quote':'Dòng'}, {'start':3,'end':2,'quote':'Cái'},
                  {'start':2,'end':4,'quote':'Cái'}, {'start':2,'end':2,'quote':'Invented'},
                  {'start':2,'end':2,'quote':''}]:
            x=sample(); x['dimensions'][0]['evidence']=[e]
            self.assertTrue(pilot.validate_output(x, SCRIPT, 'YT-EXP-001'))

    def test_summary_excludes_failed_without_imputation(self):
        good = [{'status':'VALID', 'script_id':'YT-EXP-001', 'output':sample()} for _ in range(2)]
        good[1]['output']['dimensions'][2]['anchor']=50
        out=pilot.summarize(good+[{'status':'FAILED','script_id':'YT-EXP-001'}], ['YT-EXP-001'])
        row=out['scripts']['YT-EXP-001']
        self.assertEqual((row['attempts'],row['valid'],row['planned']), (3,2,5))
        self.assertEqual(row['totals'],[75.0,71.25])
        self.assertEqual(row['median_total'],73.125)
        self.assertEqual(row['range_total'],[71.25,75.0])

    def test_strict_json(self):
        for value in ['{', '{"a":1,"a":2}', '{"a":NaN}']:
            with self.assertRaises(ValueError): pilot.read_json(value)

    def test_event_contract(self):
        events=[{'type':'thread.started','thread_id':'fixture'},
                {'type':'turn.started'}, {'type':'item.completed','item':{'type':'agent_message','text':'{}'}},
                {'type':'turn.completed','usage':{'input_tokens':12,'cached_input_tokens':0,'output_tokens':3}}]
        parsed=pilot.parse_events('\n'.join(json.dumps(e) for e in events))
        self.assertEqual(parsed['usage']['input_tokens'],12)
        self.assertEqual(parsed['errors'],[])
        events.insert(2,{'type':'item.started','item':{'type':'command_execution','command':'echo forbidden'}})
        self.assertTrue(pilot.parse_events('\n'.join(json.dumps(e) for e in events))['tool_events'])
        self.assertTrue(pilot.parse_events('{}')['errors'])

class ProcessTests(unittest.TestCase):
    def test_process_success_failure_preserve_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'ok'
            receipt=pilot.capture_process([sys.executable,'-c','import sys; print(sys.stdin.read()); sys.stderr.write("diagnostic")'], 'fixture', p, 2)
            self.assertEqual(receipt['exit_code'],0)
            self.assertEqual((p/'stdout.jsonl').read_text(),'fixture\n')
            with self.assertRaises(FileExistsError): pilot.capture_process([sys.executable,'-V'],'',p,2)
            bad=pilot.capture_process([sys.executable,'-c','raise SystemExit(7)'],'',Path(tmp)/'bad',2)
            self.assertEqual(bad['exit_code'],7)
            self.assertTrue((Path(tmp)/'bad'/'process-receipt.json').exists())

    def test_timeout_has_unknown_not_success_and_partial_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'timeout'
            r=pilot.capture_process([sys.executable,'-c','import time; print("partial",flush=True); time.sleep(5)'],'',p,0.15)
            self.assertEqual(r['stop_reason'],'TIMEOUT')
            self.assertNotEqual(r['exit_code'],0)
            self.assertEqual(r['outcome'],'UNKNOWN')
            self.assertIn('partial',(p/'stdout.jsonl').read_text())

    def test_tool_event_and_output_limit_stop_process(self):
        with tempfile.TemporaryDirectory() as tmp:
            event=json.dumps({'type':'item.started','item':{'type':'command_execution'}})
            code=f'import time; print({event!r},flush=True); time.sleep(5)'
            r=pilot.capture_process([sys.executable,'-c',code],'',Path(tmp)/'tool',2,monitor_events=True)
            self.assertEqual(r['stop_reason'],'TOOL_EVENT')
            r=pilot.capture_process([sys.executable,'-c','import time; print("x"*10000,flush=True); time.sleep(5)'],'',Path(tmp)/'large',2,max_bytes=100)
            self.assertEqual(r['stop_reason'],'OUTPUT_LIMIT')

if __name__ == '__main__': unittest.main(verbosity=2)
