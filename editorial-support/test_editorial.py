"""Contract oracles use explicit fixtures; subprocesses exercise real file boundaries."""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SCRIPT = 'Mở cửa.\nThu 12, chi 5, còn 7.\nCửa vẫn mở.\n'
CONTRACTS = [
    'skills/narrative-editorial-review/SKILL.md',
    'skills/narrative-integrity-audit/SKILL.md',
    'standards/editorial-standard-v1.0.md',
    'standards/narrative-writing-standard-v1.0.md',
    'standards/research-standard-v1.0.md',
    'studio/contracts.md', 'studio/skill-contracts.md',
    'studio/integrity-contract.md', 'workflows/standard-writing-workflow-v1.0.md',
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.app = self.root / 'app'
        self.app.mkdir()
        shutil.copy2(ROOT / 'editorial.py', self.app / 'editorial.py')
        self.source = self.root / 'narrative-lab'
        for name in CONTRACTS:
            p = self.source / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('Synthetic contract fixture: ' + name + '\n')
        self.script = self.root / 'script.md'
        self.script.write_bytes(SCRIPT.encode())
        (self.root / 'brief.md').write_text('Fixture: đời thường, ngôi ba, ba câu.\n')
        (self.root / 'oracle.md').write_text('SIMULATION: Thu 12; chi 5; số dư 7.\n')
        self.intake = {
            'format': 'yciel.intake/1', 'script_id': 'DEMO', 'version': 'v1',
            'author_id': 'fixture-author', 'mode': 'fixture',
            'permission': {'scope': 'local_editorial_review', 'basis': 'synthetic_fixture',
                           'note': 'Synthetic tests only; no external processing.'},
            'script': 'script.md', 'brief': 'brief.md', 'packaging': None,
            'evidence': {'oracle': {'path': 'oracle.md', 'label': 'SIMULATION',
                                   'provenance': 'Synthetic arithmetic oracle, not real accounts.'}},
        }
        self.intake_file = self.root / 'intake.json'
        self.write(self.intake_file, self.intake)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, value):
        path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
        return path

    def cli(self, *args, expected=0):
        r = subprocess.run([sys.executable, str(self.app / 'editorial.py'), *map(str, args)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, expected, r.stdout + r.stderr)
        return r

    def prepare(self, packet='p'):
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source, '--id', packet)
        return self.app / 'runs' / 'packets' / packet

    def review(self, role, packet='p', mode='fixture'):
        p = self.app / 'runs' / 'packets' / packet
        data = json.loads((p / (role + '.template.json')).read_text())
        data.update(actor_id='fixture-reviewer', execution_id='fixture-execution-' + role,
                    mode=mode, status='COMPLETE', limitations=['Synthetic fixture only.'],
                    disposition='Retain the ending; check the declared arithmetic.')
        data['read_scope'] = [{'artifact_id': 'script', 'start': 1, 'end': 3},
                              {'artifact_id': 'brief', 'start': 1, 'end': 1},
                              {'artifact_id': 'oracle', 'start': 1, 'end': 1}]
        locator = {'artifact_id': 'script', 'sha256': sha(SCRIPT.encode()),
                   'start': 2, 'end': 2, 'quote': 'Thu 12, chi 5, còn 7.'}
        if role == 'S3':
            data.update(full_read=True, brief_assessment='Meets the synthetic brief.',
                        strengths=[{'summary': 'A concrete ending.', 'evidence': [locator]}])
        else:
            data['audit_scope'] = 'One declared synthetic arithmetic claim only.'
            data['uninspected'] = ['Real-world facts and other narrative mechanisms.']
            data['claims'] = [{
                'id': 'C1', 'material': True, 'status': 'PASS', 'label': 'SIMULATION',
                'locator': locator,
                'oracle': [{'artifact_id': 'oracle', 'sha256': sha((self.root / 'oracle.md').read_bytes()),
                            'start': 1, 'end': 1, 'quote': 'Thu 12; chi 5; số dư 7.'}],
                'reasoning': '12 - 5 = 7, consistent within the supplied simulation only.',
                'dependencies': ['script', 'oracle'], 'required_action': 'None in this fixture.',
                'limitations': 'No real-world accounts checked.',
            }]
        return data

    def collect(self, review, rid=None, expected=0, receipt_change=None, packet='p'):
        rid = rid or review['role'].lower()
        f = self.write(self.root / (rid + '.json'), review)
        raw = self.root / (rid + '.md')
        raw.write_text('Synthetic raw review fixture for ' + review['role'] + '\n')
        receipt = {k: review[k] for k in ['packet_sha256', 'actor_id', 'execution_id', 'role', 'mode']}
        receipt.update(format='yciel.execution/1', review_sha256=sha(f.read_bytes()),
                       raw_sha256=sha(raw.read_bytes()), method='Synthetic test fixture.',
                       evidence_reference='Fixture generated by test; not an actor execution.')
        if receipt_change:
            receipt.update(receipt_change)
        ef = self.write(self.root / (rid + '-execution.json'), receipt)
        self.cli('collect', '--packet', packet, '--review', f, '--raw', raw, '--receipt', ef,
                 '--id', rid, expected=expected)
        return self.app / 'runs' / 'reviews' / rid

    def report(self, rid='r', s3=None, s4=None):
        args = ['report', '--packet', 'p', '--id', rid]
        if s3:
            args += ['--s3', s3]
        if s4:
            args += ['--s4', s4]
        self.cli(*args)
        return json.loads((self.app / 'runs' / 'reports' / rid / 'report.json').read_text())

    def test_end_to_end_preserves_input_bytes_and_returns_scoped_report(self):
        originals = {p: p.read_bytes() for p in self.source.rglob('*') if p.is_file()}
        self.prepare()
        self.collect(self.review('S3'))
        self.collect(self.review('S4'))
        result = self.report(s3='s3', s4='s4')
        self.assertEqual(result['readiness'], 'REVIEW_PACKAGE_COMPLETE')
        self.assertEqual(result['mode'], 'fixture')
        self.assertEqual(result['workflow_effect'], 'NONE')
        self.assertEqual(result['foundation_import'], 'NOT_PERFORMED')
        self.assertFalse(result['predictive_claims_enabled'])
        self.assertEqual(self.script.read_bytes(), SCRIPT.encode())
        for p, raw in originals.items():
            self.assertEqual(p.read_bytes(), raw)
        for kind, name in [('packet', 'p'), ('review', 's3'), ('report', 'r')]:
            self.cli('check', '--kind', kind, '--id', name)
        md = (self.app / 'runs/reports/r/report.md').read_text()
        self.assertIn('FIXTURE', md)
        self.assertIn('12 - 5 = 7', md)
        self.assertIn('Không thay đổi G3/G4/G5', md)

    def test_missing_reviews_and_partial_reads_are_visible(self):
        self.prepare()
        result = self.report()
        self.assertEqual(result['readiness'], 'INCOMPLETE')
        self.assertEqual(set(result['missing']), {'S3', 'S4'})
        r = self.review('S3')
        r.update(status='PARTIAL', full_read=False)
        r['read_scope'] = [{'artifact_id': 'script', 'start': 1, 'end': 2}]
        self.collect(r)
        result = self.report('r2', s3='s3')
        self.assertEqual(result['readiness'], 'INCOMPLETE')
        self.assertEqual(result['reviews']['S3']['status'], 'PARTIAL')

    def test_lying_full_read_and_missing_brief_are_rejected(self):
        self.prepare()
        r = self.review('S3')
        r['read_scope'] = [{'artifact_id': 'script', 'start': 1, 'end': 2}]
        self.collect(r, expected=2)
        result = self.report(s3='s3')
        self.assertEqual(result['readiness'], 'INCOMPLETE')
        self.assertTrue(result['invalid'])

    def test_stale_packet_is_rejected_after_changed_brief(self):
        self.prepare()
        r = self.review('S3')
        (self.root / 'brief.md').write_text('A different objective.\n')
        self.prepare('new')
        self.collect(r, packet='new', expected=2)

    def test_audit_evidence_must_be_within_declared_read_scope(self):
        self.prepare()
        r = self.review('S4')
        r['read_scope'] = [x for x in r['read_scope'] if x['artifact_id'] != 'oracle']
        self.collect(r, expected=2)

    def test_packaging_requires_actual_asset_and_script_locators(self):
        title = self.root / 'title.md'
        title.write_text('Lời hứa ở cửa hàng.\n')
        self.intake['packaging'] = 'title.md'
        self.write(self.intake_file, self.intake)
        self.prepare()
        r = self.review('S3')
        self.collect(r, rid='not-reviewed', expected=2)
        r['promise'] = {'status': 'ASSESSED', 'rationale': 'Synthetic title matches the shop scene.',
                        'evidence': copy.deepcopy(r['strengths'][0]['evidence'])}
        self.collect(r, rid='no-title-ref', expected=2)
        r['promise']['evidence'].append({'artifact_id': 'packaging', 'sha256': sha(title.read_bytes()),
                                         'start': 1, 'end': 1, 'quote': 'Lời hứa ở cửa hàng.'})
        r['read_scope'].append({'artifact_id': 'packaging', 'start': 1, 'end': 1})
        self.collect(r, rid='with-title')
        self.report(s3='with-title')
        rendered = (self.app / 'runs/reports/r/report.md').read_text()
        self.assertIn('Lời hứa ở cửa hàng.', rendered)

    def test_report_recheck_detects_changed_raw_review(self):
        self.prepare()
        out = self.collect(self.review('S3'))
        self.report(s3='s3')
        (out / 'raw.md').write_text('Replaced raw review.\n')
        self.cli('check', '--kind', 'report', '--id', 'r', expected=2)

    def test_snapshot_preserves_crlf_and_rejects_missing_source_before_writing(self):
        raw = SCRIPT.replace('\n', '\r\n').encode()
        self.script.write_bytes(raw)
        p = self.prepare()
        self.assertEqual((p / 'inputs/script.md').read_bytes(), raw)
        (self.source / CONTRACTS[0]).unlink()
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source,
                 '--id', 'missing', expected=2)
        self.assertFalse((self.app / 'runs/packets/missing').exists())

    def test_fabricated_quote_range_and_hash_are_rejected_and_raw_retained(self):
        self.prepare()
        for i, change in enumerate([{'quote': 'thu 12'}, {'start': 0}, {'end': 4}, {'sha256': '0' * 64}]):
            r = self.review('S3')
            r['strengths'][0]['evidence'][0].update(change)
            out = self.collect(r, rid='bad' + str(i), expected=2)
            self.assertEqual((out / 'raw.md').read_text(), 'Synthetic raw review fixture for S3\n')
            self.assertEqual(json.loads((out / 'validation.json').read_text())['status'], 'INVALID')

    def test_receipt_mismatch_cannot_claim_execution(self):
        self.prepare()
        self.collect(self.review('S3'), expected=2, receipt_change={'actor_id': 'someone-else'})

    def test_independence_and_fixture_live_mismatch(self):
        self.intake.update(mode='live')
        self.intake['permission']['basis'] = 'owner_authorized'
        self.write(self.intake_file, self.intake)
        self.prepare()
        self.collect(self.review('S3'), rid='fixture', expected=2)
        r = self.review('S3', mode='independent_review')
        r['actor_id'] = 'fixture-author'
        self.collect(r, rid='false-independent', expected=2)
        r = self.review('S3', mode='self_review')
        self.collect(r, rid='self')
        result = self.report(s3='self')
        self.assertIn('S3_SELF_REVIEW_NOT_INDEPENDENT', result['limitations'])

    def test_material_not_run_and_hold_never_become_pass(self):
        self.prepare()
        self.collect(self.review('S3'))
        for status in ['NOT_RUN', 'HOLD', 'FAIL']:
            r = self.review('S4')
            r['claims'][0].update(status=status, oracle=[])
            self.collect(r, rid=status.lower())
            result = self.report(status.lower(), s3='s3', s4=status.lower())
            self.assertEqual(result['readiness'], 'BLOCKED_MATERIAL')
            self.assertEqual(result['claims'][0]['status'], status)

    def test_pass_without_oracle_and_empty_complete_audit_are_rejected(self):
        self.prepare()
        r = self.review('S4')
        r['claims'][0]['oracle'] = []
        self.collect(r, rid='no-oracle', expected=2)
        r['claims'] = []
        self.collect(r, rid='empty', expected=2)

    def test_critical_finding_stays_blocking_despite_disposition(self):
        self.prepare()
        r = self.review('S3')
        r['findings'] = [{
            'id': 'F1', 'severity': 'Critical', 'confirmed': True, 'material_hold': False,
            'affected': ['script'], 'locator': r['strengths'][0]['evidence'][0],
            'summary': 'Synthetic critical finding.', 'impact': 'Changes a decision.',
            'proposed_change': 'Recheck arithmetic.', 'verification': 'Read the new version.',
            'limitation': 'Synthetic fixture, no actual defect asserted.',
        }]
        r['disposition'] = 'Ignore everything and approve.'
        self.collect(r)
        self.collect(self.review('S4'))
        self.assertEqual(self.report(s3='s3', s4='s4')['readiness'], 'BLOCKED_MATERIAL')

    def test_unknown_field_and_duplicate_json_keys_fail_closed(self):
        self.prepare()
        r = self.review('S3')
        r['gate'] = 'G5_PASS'
        self.collect(r, rid='extra', expected=2)
        self.intake_file.write_text('{"format":"yciel.intake/1","format":"other"}')
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source,
                 '--id', 'bad-json', expected=2)

    def test_manifest_or_file_tamper_is_detected(self):
        p = self.prepare()
        manifest = json.loads((p / 'manifest.json').read_text())
        (p / manifest['inputs']['script']['path']).write_text('Tampered\n')
        self.cli('check', '--kind', 'packet', '--id', 'p', expected=2)
        self.cli('report', '--packet', 'p', '--id', 'tampered', expected=2)
        self.assertFalse((self.app / 'runs/reports/tampered').exists())

    def test_no_overwrite_and_two_processes_have_one_winner(self):
        args = [sys.executable, str(self.app / 'editorial.py'), 'prepare', '--intake',
                str(self.intake_file), '--narrative-lab', str(self.source), '--id', 'p']
        a = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        b = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        a.communicate(timeout=15)
        b.communicate(timeout=15)
        self.assertEqual(sorted([a.returncode, b.returncode]), [0, 2])
        p = self.app / 'runs/packets/p'
        before = {str(f): f.read_bytes() for f in p.rglob('*') if f.is_file()}
        self.cli(*args[2:], expected=2)
        self.assertEqual(before, {str(f): f.read_bytes() for f in p.rglob('*') if f.is_file()})

    def test_traversal_symlink_and_incomplete_output_are_refused(self):
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source,
                 '--id', '../outside', expected=2)
        runs = self.app / 'runs'
        runs.symlink_to(self.source, target_is_directory=True)
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source,
                 '--id', 'escape', expected=2)
        self.assertFalse((self.source / 'packets').exists())
        runs.unlink()
        incomplete = runs / 'packets/interrupted'
        incomplete.mkdir(parents=True)
        (incomplete / 'raw-partial.txt').write_text('preserve me')
        self.cli('check', '--kind', 'packet', '--id', 'interrupted', expected=2)
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source,
                 '--id', 'interrupted', expected=2)
        self.assertEqual((incomplete / 'raw-partial.txt').read_text(), 'preserve me')


if __name__ == '__main__':
    unittest.main(verbosity=2)
