#!/usr/bin/env python3
"""Read-only release reconciliation plus one new JSON receipt; no tests/review dispatch.

Validate the historical engineering record against its actual committed scope,
then explicitly compare current code/contracts and the allowed prose delta.
Do not rewrite the historical record or masquerade this check as runtime testing.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
IMPLEMENTATION = 'f70ad029d6a33bf8b59ef2b0715f4ee175419742'
DOC_CHANGES = {'editorial-support/README.md', 'editorial-support/HANDOFF.md',
               'editorial-support/operations/operational-acceptance.md'}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '--no-optional-locks', '-C', str(ROOT), *args])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    output = (ROOT / args.output).resolve()
    assert output.parent == HERE and not output.exists(), 'new receipt path required'
    before = json.loads((HERE/'baseline.json').read_text())
    changes = [p for p, h in before['tracked_files_before_closure'].items() if digest(ROOT/p) != h]
    assert set(changes) == DOC_CHANGES, 'unexpected closure changes: ' + repr(changes)
    implementation_files = git('diff','--name-status',before['historical_r1_baseline'],IMPLEMENTATION).decode()
    assert implementation_files == (HERE/'implementation-files.tsv').read_text()
    assert all(row.split('\t')[-1].startswith('editorial-support/') for row in implementation_files.splitlines())

    record_path = ROOT/'editorial-support/evidence/r1/verification.json'
    record = json.loads(record_path.read_text())
    scope = {Path(p).resolve() for p in record['scope_files']}
    frozen = {p: hashlib.sha256(git('show', IMPLEMENTATION+':'+str(p.relative_to(ROOT)))).hexdigest() for p in scope}
    validator = Path.home()/'.agents/skills/expert-orchestration/scripts/verify-evidence.py'
    spec = importlib.util.spec_from_file_location('historical_evidence_validator', validator)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.digest = lambda path: frozen[Path(path).resolve()] if Path(path).resolve() in frozen else digest(path)
    errors = module.validate(record, record_path.parent)
    assert not errors, errors
    scope_delta = {str(p.relative_to(ROOT)): {'verified_sha256': h, 'current_sha256': digest(p)}
                   for p, h in frozen.items() if digest(p) != h}
    assert set(scope_delta) == {'editorial-support/README.md', 'editorial-support/HANDOFF.md'}

    receipts = []
    for c in record['checks']:
        r = json.loads((record_path.parent/c['artifact']).read_text())
        assert c['status']=='pass' and r['exit_code']==0
        for attempt in c['attempts']:
            for field in ['artifact','intent']:
                assert digest(record_path.parent/attempt[field]) == attempt[field+'_sha256']
        receipts.append({'check':c['id'],'status':'pass','exit_code':0,'path':c['artifact'],
                         'sha256':c['artifact_sha256'],'executed_in_closure':False})

    original = json.loads((ROOT/'editorial-support/evidence/r1/baseline.json').read_text())
    for p,h in original['protected_yciel'].items():
        assert digest(ROOT/p)==h, 'historical artifact changed: '+p
    source = Path(original['source_root'])
    for p,h in original['observed_narrativelab'].items():
        assert digest(source/p)==h, 'observed NarrativeLab reference changed: '+p
    source_head = subprocess.check_output(['git','--no-optional-locks','-C',str(source),'rev-parse','HEAD'],text=True).strip()
    source_status = subprocess.check_output(['git','--no-optional-locks','-C',str(source),'status','--porcelain'],text=True)
    assert source_head==original['narrativelab_head'] and source_status==''

    approved = {'B001-v2-YCIEL-for-approval.md':'8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc',
                'B002-v2-for-approval.md':'a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71',
                'C003-v2-for-approval.md':'58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742'}
    approved_root = ROOT/'research/youtube-content-intelligence/decisions/agent-led-editorial-selection-01'
    for name,h in approved.items():
        assert digest(approved_root/name)==h

    decision = json.loads((HERE/'owner-decision.json').read_text())
    assert decision['owner_decision']=='ACCEPTED_WITH_LIMITATIONS'
    assert decision['live_use_execution']==decision['human_usefulness']=='NOT_RUN'
    assert decision['start_commission_authorized_in_this_task'] is False
    fixture = ROOT/'editorial-support/evidence/r1/lifecycle-03/runs/reports'
    draft = json.loads((fixture/'draft-report/report.json').read_text())
    final = json.loads((fixture/'final-report/report.json').read_text())
    assert draft['not_required']==['S4'] and final['not_required']==['S3']
    assert set(final['reviews'])=={'S4'} and final['script_sha256']!=draft['script_sha256']
    assert final['history']['issues'][0]['canonical_resolution']=='NOT_DECIDED_BY_YCIEL'
    assert final['owner_approval']=='NOT_REQUESTED_BY_TOOL'

    documents = [ROOT/p for p in DOC_CHANGES]
    documents += [ROOT/'editorial-support/operations'/p for p in ['release-closure.md','r2-handoff.md','input-contract.md',
                  'output-contract.md','operating-procedure.md','first-use-checklist.md','live-use-observation-template.md']]
    links = 0
    for path in documents:
        for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)',path.read_text()):
            if link.startswith(('http:','https:','#')):
                continue
            target=(path.parent/link.split('#')[0]).resolve()
            assert target.exists() or target==output, 'broken link: '+link
            links+=1
    current_doc_hashes = {str(p.relative_to(ROOT)):digest(p) for p in documents}
    result = {'format':'yciel.release-consistency/1','status':'pass','claim_scope':'Static reconciliation and evidence reuse only; no new runtime/reviewer test.',
              'implementation_commit':IMPLEMENTATION,'head_at_check':git('rev-parse','HEAD').decode().strip(),
              'historical_record_sha256':digest(record_path),'historical_validator_script_sha256':digest(validator),
              'historical_record_validated_against':'Committed f70ad029 scope for scope files; actual preserved bytes for receipts.',
              'historical_scope_file_count':len(scope),'unchanged_scope_files':len(scope)-len(scope_delta),'prose_only_scope_delta':scope_delta,
              'reused_receipts':receipts,'tests_rerun':False,'reason_not_rerun':'Product code, tests, contracts and all fixture evidence unchanged; only acceptance/navigation prose added or updated.',
              'preclosure_tracked_files_unchanged':len(before['tracked_files_before_closure'])-len(changes),
              'changed_preclosure_files':changes,'protected_baseline_artifacts':len(original['protected_yciel']),
              'three_approved_script_hashes':approved,'narrativelab_head':source_head,'narrativelab_worktree':'clean',
              'observed_source_files':len(original['observed_narrativelab']),'links_checked':links,'current_document_hashes':current_doc_hashes,
              'owner_decision_sha256':digest(HERE/'owner-decision.json'),'live_use_execution':'NOT_RUN','human_usefulness':'NOT_RUN',
              'r1_status':decision['r1_closure_status'],'r2_status':decision['r2_status'],
              'checker_sha256':digest(__file__),'command':['python3',str(Path(__file__).relative_to(ROOT)),'--output',str(output.relative_to(ROOT))],
              'cwd':str(ROOT)}
    with output.open('x') as handle:
        json.dump(result,handle,ensure_ascii=False,indent=2);handle.write('\n')
    print('CLOSURE_CONSISTENCY_PASS: unchanged implementation and preserved evidence; owner accepted; live use NOT_RUN.')


if __name__=='__main__':
    main()
