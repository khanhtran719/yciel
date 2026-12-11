"""R1 scenarios reuse the original CLI fixture helpers; no reviewer/model invocation."""
import base64
import copy
import json
import unittest
import test_editorial
from test_editorial import sha


class R1Tests(unittest.TestCase):
    tearDown = test_editorial.WorkflowTests.tearDown
    write = test_editorial.WorkflowTests.write
    cli = test_editorial.WorkflowTests.cli
    prepare = test_editorial.WorkflowTests.prepare
    collect = test_editorial.WorkflowTests.collect

    def setUp(self):
        test_editorial.WorkflowTests.setUp(self)
        self.intake.pop('packaging')
        self.intake.update(format='yciel.intake/2', project_id='FIXTURE-PROJECT', stage='draft_review',
                           review_scope='Whole-script own-brief review with optional packaging.',
                           content_promise='Show a small shop through its cash decision.',
                           source_limitations=['Synthetic ledger, not real-world evidence.'],
                           script_sha256=sha(self.script.read_bytes()), title=None,
                           thumbnail={'kind': 'none', 'path': None, 'inspection_available': False})
        self.write(self.intake_file, self.intake)

    def review(self, role, packet='p'):
        r = test_editorial.WorkflowTests.review(self, role, packet)
        m = json.loads((self.app / 'runs/packets' / packet / 'manifest.json').read_text())
        r['read_scope'] = [{'artifact_id': a, 'start': 1, 'end': v['lines']}
                           for a, v in m['inputs'].items() if v['lines'] is not None]
        loc = r['strengths'][0]['evidence'][0] if role == 'S3' else r['claims'][0]['locator']
        for key in (['narrative', 'content_promise'] if role == 'S3' else ['integrity']):
            r['coverage'][key].update(status='ASSESSED', rationale='Fixture finding basis, not reviewer validation.',
                                      evidence=[copy.deepcopy(loc)])
        if role == 'S3':
            r['coverage']['content_promise']['evidence'].append({
                'artifact_id': 'content_promise', 'sha256': m['inputs']['content_promise']['sha256'],
                'start': 1, 'end': 1, 'quote': self.intake['content_promise']})
        return r

    def test_coverage_must_consume_promise_and_alignment_assets(self):
        (self.root/'title.md').write_text('Một cửa hàng.\n')
        self.intake['title'] = 'title.md'; self.write(self.intake_file, self.intake)
        self.prepare(); r = self.review('S3')
        r['coverage']['content_promise']['evidence'].pop()
        self.collect(r, rid='missing-promise', expected=2)
        r = self.review('S3')
        r['coverage']['alignment'].update(status='ASSESSED', evidence=r['strengths'][0]['evidence'])
        self.collect(r, rid='missing-alignment-assets', expected=2)

    def test_title_only_and_concept_only_keep_missing_optional_asset_visible(self):
        for kind in ['title', 'concept']:
            with self.subTest(kind=kind):
                (self.root/'optional.md').write_text('Một cửa hàng.\n')
                self.intake['title'] = 'optional.md' if kind == 'title' else None
                self.intake['thumbnail'] = {'kind': 'concept' if kind == 'concept' else 'none',
                                            'path': 'optional.md' if kind == 'concept' else None, 'inspection_available': False}
                self.write(self.intake_file, self.intake); p = self.prepare(kind)
                m = json.loads((p/'manifest.json').read_text()); r = self.review('S3', kind)
                cap, aid = ('title', 'title') if kind == 'title' else ('thumbnail', 'thumbnail_concept')
                r['coverage'][cap].update(status='ASSESSED', evidence=[r['strengths'][0]['evidence'][0],
                    {'artifact_id': aid, 'sha256': m['inputs'][aid]['sha256'], 'start': 1, 'end': 1, 'quote': 'Một cửa hàng.'}])
                self.collect(r, rid=kind+'-s3', packet=kind)
                out = self.report(kind+'-report', kind, s3=kind+'-s3')
                self.assertEqual(out['coverage']['thumbnail' if kind == 'title' else 'title']['status'], 'NOT_ASSESSED')
                self.assertEqual(out['readiness'], 'REVIEW_PACKAGE_COMPLETE')

    def test_missing_invalid_and_not_applicable_are_distinct(self):
        self.prepare()
        self.assertEqual(self.report('missing')['missing'], ['S3'])
        r = self.review('S3'); r['coverage']['character'].update(status='NOT_APPLICABLE', rationale='No character in this synthetic scope.')
        self.collect(r)
        self.assertEqual(self.report('na', s3='s3')['coverage']['character']['status'], 'NOT_APPLICABLE')
        r['coverage']['narrative']['evidence'][0]['quote'] = 'Invented text'
        self.collect(r, rid='invalid', expected=2)
        out = self.report('invalid-report', s3='invalid')
        self.assertEqual(out['invalid'][0]['id'], 'invalid')
        self.assertEqual(out['readiness'], 'INCOMPLETE')

    def report(self, name='r', packet='p', s3=None, s4=None, prior=None, revision=None, expected=0):
        args = ['report', '--packet', packet, '--id', name]
        for flag, value in [('s3', s3), ('s4', s4), ('prior-report', prior), ('revision', revision)]:
            if value:
                args += ['--' + flag, str(value)]
        self.cli(*args, expected=expected)
        if expected:
            return None
        return json.loads((self.app / 'runs/reports' / name / 'report.json').read_text())

    def test_draft_does_not_require_s4_or_optional_packaging(self):
        self.prepare()
        r = self.review('S3')
        self.collect(r)
        out = self.report(s3='s3')
        self.assertEqual(out['stage'], 'draft_review')
        self.assertEqual(out['missing'], [])
        self.assertEqual(out['not_required'], ['S4'])
        self.assertEqual(out['readiness'], 'REVIEW_PACKAGE_COMPLETE')
        self.assertEqual(out['coverage']['title']['status'], 'NOT_ASSESSED')
        self.assertEqual(out['coverage']['thumbnail']['status'], 'NOT_ASSESSED')
        self.assertEqual(out['coverage']['content_promise']['status'], 'ASSESSED')
        self.assertEqual(out['workflow_effect'], 'NONE')

    def test_expected_script_and_contract_drift_fail_closed(self):
        self.write(self.intake_file, [])
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source, '--id', 'bad-type', expected=2)
        self.assertFalse((self.app/'runs/packets/bad-type').exists())
        self.intake['script_sha256'] = '0' * 64
        self.write(self.intake_file, self.intake)
        self.cli('prepare', '--intake', self.intake_file, '--narrative-lab', self.source, '--id', 'bad', expected=2)
        self.intake['script_sha256'] = sha(self.script.read_bytes())
        self.write(self.intake_file, self.intake)
        self.prepare()
        self.cli('check', '--kind', 'packet', '--id', 'p', '--source-current', self.source)
        (self.source / 'studio/contracts.md').write_text('Changed contract.\n')
        self.cli('check', '--kind', 'packet', '--id', 'p', '--source-current', self.source, expected=2)
        self.cli('check', '--kind', 'packet', '--id', 'p')  # valid historical snapshot

    def test_title_concept_scope_and_mismatch_finding_are_visible(self):
        (self.root / 'title.md').write_text('Chắc chắn giàu ngay.\n')
        (self.root / 'concept.md').write_text('Concept: tay cầm tiền cạnh tờ hẹn.\n')
        self.intake.update(title='title.md', thumbnail={'kind':'concept','path':'concept.md','inspection_available':False})
        self.write(self.intake_file, self.intake)
        p = self.prepare()
        m = json.loads((p/'manifest.json').read_text())
        r = self.review('S3')
        sl = r['strengths'][0]['evidence'][0]
        for cap, aid, quote in [('title','title','Chắc chắn giàu ngay.'),('thumbnail','thumbnail_concept','tay cầm tiền')]:
            r['coverage'][cap].update(status='ASSESSED', rationale='Synthetic mismatch against the script.',
                                      evidence=[sl,{'artifact_id':aid,'sha256':m['inputs'][aid]['sha256'],
                                                    'start':1,'end':1,'quote':quote}])
        r['findings'] = [self.finding(sl, category='title')]
        self.collect(r)
        out = self.report(s3='s3')
        self.assertEqual(out['readiness'], 'REVISION_RECOMMENDED')
        rendered = (self.app/'runs/reports/r/report.md').read_text()
        self.assertIn('Chỉ concept', rendered)
        self.assertIn('Đề nghị tiếp theo', rendered)
        self.assertNotIn('artifact_id&quot;', rendered)
        r['coverage']['thumbnail']['modality'] = 'image'
        self.collect(r, rid='false-visual', expected=2)

    def image_intake(self, available):
        raw = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aX1sAAAAASUVORK5CYII=')
        (self.root/'thumb.png').write_bytes(raw)
        self.intake['thumbnail']={'kind':'image','path':'thumb.png','inspection_available':available}
        self.write(self.intake_file,self.intake)
        return raw

    def test_actual_image_uninspected_stays_not_run_and_hash_is_not_vision(self):
        raw=self.image_intake(False)
        p=self.prepare()
        self.assertEqual((p/'inputs/thumbnail_image.png').read_bytes(),raw)
        r=self.review('S3'); self.collect(r)
        out=self.report(s3='s3')
        self.assertEqual(out['coverage']['thumbnail']['status'],'VISUAL_ASSESSMENT_NOT_RUN')
        r['coverage']['thumbnail'].update(status='ASSESSED',evidence=[r['strengths'][0]['evidence'][0]])
        self.collect(r,rid='invented-vision',expected=2)

    def test_visual_locator_requires_explicit_inspection_and_valid_asset_hash(self):
        raw=self.image_intake(True); self.prepare(); r=self.review('S3')
        asset={'artifact_id':'thumbnail_image','sha256':sha(raw),'region':'whole image','observation':'Synthetic asset fixture only.'}
        r['coverage']['thumbnail'].update(status='ASSESSED',rationale='Fixture: declared visual transport only.',evidence=[asset])
        self.collect(r,rid='no-inspection',expected=2)
        r['read_scope'].append({'artifact_id':'thumbnail_image','modality':'image','method':'synthetic fixture inspection declaration',
                                'evidence_reference':'fixture, no live reviewer execution'})
        self.collect(r,rid='visual')
        self.report(s3='visual')
        r['coverage']['thumbnail']['evidence'][0]['sha256']='0'*64
        self.collect(r,rid='bad-image-hash',expected=2)

    def finding(self, loc, material=False, category='narrative'):
        return {'id':'F1','category':category,'severity':'Major','confirmed':False,'material_hold':material,
                'affected':['script'],'locator':copy.deepcopy(loc),'summary':'Fixture mismatch.',
                'reasoning':'Fixture contrast between the promise and the text.','impact':'Misleads the decision.',
                'proposed_change':'Narrow the claim.','verification':'Check revised text against evidence.',
                'limitation':'Predetermined fixture; not reviewer discovery.'}

    def lifecycle(self):
        self.prepare(); r=self.review('S3')
        r['findings']=[self.finding(r['strengths'][0]['evidence'][0],True)]
        self.collect(r); self.report('draft',s3='s3')
        self.script.write_text('Mở cửa.\nThu 12, chi 5, còn 7.\nCửa vẫn mở, chưa bảo đảm giàu.\n')
        self.intake.update(version='F1',stage='final_integrity',script_sha256=sha(self.script.read_bytes()))
        self.write(self.intake_file,self.intake); p=self.prepare('final')
        a=self.review('S4','final')
        a['claims'][0]['locator']['sha256']=sha(self.script.read_bytes())
        a['coverage']['integrity']['evidence'][0]['sha256']=sha(self.script.read_bytes())
        self.collect(a,rid='audit',packet='final')
        parent=json.loads((self.app/'runs/packets/p/READY.json').read_text())['manifest_sha256']
        final=json.loads((p/'READY.json').read_text())['manifest_sha256']
        rev={'format':'yciel.revision/1','parent_packet_sha256':parent,'final_packet_sha256':final,
             'changed_inputs':['script'],'changed_scope':'Narrowed ending, same author; fixture only.',
             'dispositions':[{'origin_review':'s3','item_type':'finding','id':'F1','action':'revise',
                              'reason':'Narrowed claim; canonical reconciliation still required.',
                              'required_recheck':'Original material issue and dependencies.',
                              'evidence':[],'recheck_claim_ids':[]}]}
        self.write(self.root/'revision.json',rev)
        return r,a,rev

    def test_final_links_draft_without_reassigning_s3_or_hiding_material_issue(self):
        _,_,rev=self.lifecycle()
        out=self.report('final-report','final',s4='audit',prior='draft',revision=self.root/'revision.json')
        self.assertEqual(out['missing'],[])
        self.assertEqual(out['not_required'],['S3'])
        self.assertEqual(set(out['reviews']),{'S4'})
        self.assertEqual(out['history']['issues'][0]['origin_version'],'v1')
        self.assertEqual(out['history']['issues'][0]['canonical_resolution'],'NOT_DECIDED_BY_YCIEL')
        self.assertEqual(out['coverage']['narrative']['status'], 'NOT_ASSESSED')
        self.assertEqual(out['history']['strengths'][0]['origin_review'], 's3')
        self.assertIn('bản nháp', (self.app/'runs/reports/final-report/report.md').read_text())
        self.assertTrue(out['material_blockers'])
        self.assertEqual(out['owner_approval'],'NOT_REQUESTED_BY_TOOL')
        self.cli('check','--kind','report','--id','final-report')
        self.report('wrong-current','final',s3='s3',s4='audit',expected=2)

    def test_revision_resolution_requires_bound_evidence_and_does_not_resolve_canonical(self):
        _,audit,rev=self.lifecycle()
        row=rev['dispositions'][0]; row['action']='recheck_supplied'
        self.write(self.root/'revision.json',rev)
        self.report('empty-resolution','final',s4='audit',prior='draft',revision=self.root/'revision.json',expected=2)
        row.update(evidence=[audit['claims'][0]['locator']],recheck_claim_ids=['C1'])
        self.write(self.root/'revision.json',rev)
        out=self.report('evidence-linked','final',s4='audit',prior='draft',revision=self.root/'revision.json')
        self.assertTrue(out['material_blockers'])
        self.assertEqual(out['history']['issues'][0]['disposition']['action'],'recheck_supplied')
        rev['dispositions']=[]; self.write(self.root/'revision.json',rev)
        self.report('hide-issue','final',s4='audit',prior='draft',revision=self.root/'revision.json',expected=2)

    def test_prior_receipt_cannot_be_new_final_execution(self):
        old,_,rev=self.lifecycle()
        self.collect(old,rid='stale-final',packet='final',expected=2)
        rev['parent_packet_sha256']='0'*64; self.write(self.root/'revision.json',rev)
        self.report('wrong-parent','final',s4='audit',prior='draft',revision=self.root/'revision.json',expected=2)

    def test_wrong_revision_identity_changes_and_nonpass_recheck_are_rejected(self):
        _, audit, rev = self.lifecycle()
        for field, value in [('changed_inputs', []), ('final_packet_sha256', '0'*64)]:
            bad = copy.deepcopy(rev); bad[field] = value; self.write(self.root/'bad.json', bad)
            self.report('bad-'+field, 'final', s4='audit', prior='draft', revision=self.root/'bad.json', expected=2)
        audit['claims'][0]['status'] = 'HOLD'
        self.collect(audit, rid='hold', packet='final')
        rev['dispositions'][0].update(action='recheck_supplied', evidence=[audit['claims'][0]['locator']], recheck_claim_ids=['C1'])
        self.write(self.root/'bad.json', rev)
        self.report('nonpass', 'final', s4='hold', prior='draft', revision=self.root/'bad.json', expected=2)
        self.report('no-revision', 'final', s4='audit', prior='draft', expected=2)
        self.intake['project_id']='OTHER'; self.write(self.intake_file,self.intake); self.prepare('other')
        self.report('cross-project', 'other', prior='draft', revision=self.root/'revision.json', expected=2)

    def test_image_and_lifecycle_dependencies_detect_tamper(self):
        self.image_intake(True); p = self.prepare(); r = self.review('S3'); self.collect(r)
        self.report('image-report', s3='s3')
        (p/'inputs/thumbnail_image.png').write_bytes(b'changed')
        self.cli('check', '--kind', 'report', '--id', 'image-report', expected=2)
        # Restore only this synthetic input; separate lifecycle uses new fixture IDs.
        self.tearDown(); self.setUp()
        self.lifecycle()
        self.report('chain', 'final', s4='audit', prior='draft', revision=self.root/'revision.json')
        (self.app/'runs/reviews/s3/raw.md').write_text('Changed historical raw output')
        self.cli('check','--kind','report','--id','chain', expected=2)

    def test_context_and_ledger_changes_invalidate_review(self):
        self.prepare(); r=self.review('S3')
        (self.root/'oracle.md').write_text('Changed ledger/source context.\n')
        self.prepare('different')
        self.collect(r,rid='stale-ledger',packet='different',expected=2)

    def test_v1_review_not_relabelled_as_v2_and_partial_coverage_visible(self):
        self.prepare(); r=self.review('S3')
        r['format']='yciel.review/1'
        self.collect(r,rid='downgrade',expected=2)
        r['format']='yciel.review/2'; r['status']='PARTIAL'; r['full_read']=False
        r['coverage']['narrative']['status']='PARTIAL'
        self.collect(r,rid='partial')
        out=self.report(s3='partial')
        self.assertEqual(out['readiness'],'INCOMPLETE')
        self.assertEqual(out['coverage']['narrative']['status'],'PARTIAL')


if __name__=='__main__':
    unittest.main(verbosity=2)
