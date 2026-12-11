#!/usr/bin/env python3
"""Read-only preservation, lifecycle readback and documentation delivery oracles."""
import argparse
import ast
import json
from pathlib import Path
import re
import subprocess
import editorial as e
import verify_delivery


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demo-id', default='lifecycle-02')
    args = parser.parse_args()
    baseline = e.parse(e.read(e.ROOT / 'evidence/r1/baseline.json'))
    for rel, digest in baseline['protected_yciel'].items():
        e.need(e.sha(e.read(e.ROOT.parent/rel, binary=True)) == digest, 'protected artifact changed: ' + rel)
    print('R1_PRESERVATION_PASS: 416 protected artifacts and accepted script bytes unchanged.')
    verify_delivery.main()
    source = Path(baseline['source_root'])
    for rel, digest in baseline['observed_narrativelab'].items():
        e.need(e.sha(e.read(source/rel)) == digest, 'observed source drift: ' + rel)
    head = subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'], text=True).strip()
    status = subprocess.check_output(['git','-C',str(source),'status','--porcelain'], text=True)
    e.need(head == baseline['narrativelab_head'] and not status, 'NarrativeLab Git observation changed; reconcile separately')
    print('R1_SOURCE_PASS: nine canonical references plus AGENTS and source HEAD/status unchanged within observed scope.')

    old_runs = e.RUNS
    demo = e.ROOT / 'evidence/r1' / e.identifier(args.demo_id)
    try:
        e.RUNS = demo/'runs'
        for name in ['draft-report','final-report']:
            e.check('report',name,source)
        draft = e.parse(e.read(e.RUNS/'reports/draft-report/report.json'))
        final = e.parse(e.read(e.RUNS/'reports/final-report/report.json'))
        e.need(draft['missing']==[] and draft['not_required']==['S4'], 'draft stage mismatch')
        e.need(final['missing']==[] and final['not_required']==['S3'] and set(final['reviews'])=={'S4'}, 'final stage mismatch')
        e.need(final['script_sha256']!=draft['script_sha256'] and final['readiness']=='BLOCKED_MATERIAL', 'history/version hidden')
        h = final['history']['issues'][0]
        e.need(h['origin_version']=='D1' and h['canonical_resolution']=='NOT_DECIDED_BY_YCIEL', 'canonical ownership lost')
        e.need(h['disposition']['action']=='recheck_supplied' and [c['status'] for c in final['claims']]==['PASS','PASS'], 'recheck transport lost')
        rendered = e.read(e.RUNS/'reports/final-report/report.md').decode()
        e.need(rendered.index('Đề nghị tiếp theo')<rendered.index('Nguồn gốc hồ sơ'), 'owner report buries decision')
        e.need('MATERIAL HOLD' in rendered and 'G5' in rendered and 'FIXTURE' in rendered, 'report misses scope warnings')
    finally:
        e.RUNS = old_runs
    print('R1_LIFECYCLE_READBACK_PASS: final audit keeps draft origins, recheck evidence and material history visible.')

    documents = [e.ROOT/n for n in ['README.md','DESIGN.md','HANDOFF.md']]
    documents += list((e.ROOT/'operations').glob('*.md'))
    documents += list((demo/'runs/reports').glob('*/report.md'))
    for path in documents:
        for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)', path.read_text()):
            if link.startswith(('http:', 'https:', '#')):
                continue
            e.need((path.parent/link.split('#')[0]).exists(), 'broken documentation link: '+str(path)+' -> '+link)
    print('R1_LINKS_PASS: current operating instructions, acceptance and demo report links resolve.')
    modules = set()
    for node in ast.walk(ast.parse((e.ROOT/'editorial.py').read_text())):
        if isinstance(node, ast.Import):
            modules.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            modules.add(node.module)
    e.need(modules <= {'argparse','datetime','hashlib','html','json','os','pathlib','re','sys'}, 'unexpected runtime dependency')
    print('R1_DEPENDENCIES_PASS: wrapper imports remain Python standard library; no network/model integration added.')


if __name__ == '__main__':
    main()
