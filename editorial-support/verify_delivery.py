#!/usr/bin/env python3
"""Read-only delivery checks against preserved research and explicit example oracles."""
import json
from pathlib import Path
import re
import editorial as e

APP = Path(__file__).resolve().parent
WORKSPACE = APP.parent
EXPECTED = {
    'B001-v2-YCIEL-for-approval.md': '8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc',
    'B002-v2-for-approval.md': 'a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71',
    'C003-v2-for-approval.md': '58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742',
}


def main():
    before = json.loads((APP / 'evidence/preservation-before.json').read_text())['files']
    changed = [rel for rel, h in before.items()
               if not (WORKSPACE / rel).is_file() or e.sha((WORKSPACE / rel).read_bytes()) != h]
    e.need(not changed, 'preexisting research changed: ' + repr(changed))
    print('PRESERVATION_PASS: ' + str(len(before)) + ' preexisting research files unchanged.')
    d = WORKSPACE / 'research/youtube-content-intelligence/decisions/agent-led-editorial-selection-01'
    for name, digest in EXPECTED.items():
        e.need(e.sha((d / name).read_bytes()) == digest, 'approved script mismatch: ' + name)
    print('APPROVED_SCRIPTS_PASS: all 3 exact accepted hashes preserved.')

    e.check('packet', 'approved-001')
    _, m, _ = e.load('packet', 'approved-001')
    e.need(m['inputs']['script']['sha256'] == EXPECTED['B001-v2-YCIEL-for-approval.md'], 'wrong 001 selected')
    e.need(m['version'] == 'B001-v2-YCIEL' and m['mode'] == 'live', 'wrong 001 identity')
    e.check('report', 'approved-001-pending')
    pending = json.loads((APP / 'runs/reports/approved-001-pending/report.json').read_text())
    e.need(pending['readiness'] == 'INCOMPLETE' and pending['missing'] == ['S3', 'S4'], 'old review mislabelled as new')
    e.need(pending['workflow_effect'] == 'NONE' and pending['foundation_import'] == 'NOT_PERFORMED', 'workflow must not be mutated')
    print('LIVE_INPUT_PASS: approved 001 exact hash; no new S3/S4 review or gate inferred.')

    e.check('report', 'demo-02')
    demo = json.loads((APP / 'runs/reports/demo-02/report.json').read_text())
    e.need(demo['mode'] == 'fixture' and demo['readiness'] == 'BLOCKED_MATERIAL', 'demo masks material issue')
    e.need(demo['material_blockers'] == ['S4:C1'], 'wrong fixture blocker')
    e.need(demo['strengths'][0]['summary'].startswith('Giữ tờ hẹn'), 'fixture strengths lost')
    e.need(demo['claims'][0]['status'] == 'FAIL', 'fixture failure lost')
    e.need('10 - 12 = -2' in demo['claims'][0]['reasoning'], 'fixture arithmetic oracle not retained')
    print('DEMO_REPORT_PASS: strengths, prioritized findings and material cash-timing failure retained.')

    # Check our direct user-facing Markdown links, not the historical source corpus.
    documents = [APP / 'README.md', APP / 'DESIGN.md', APP / 'HANDOFF.md',
                 APP / 'evidence/verification-notes.md',
                 APP / 'runs/reports/demo-02/report.md',
                 APP / 'runs/reports/approved-001-pending/report.md']
    for p in documents:
        for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)', p.read_text()):
            if link.startswith(('https:', 'http:', '#')):
                continue
            target = link.split('#', 1)[0]
            e.need((p.parent / target).exists(), 'broken handoff link: ' + str(p) + ' -> ' + link)
    print('HANDOFF_LINKS_PASS: new user-facing direct links resolve.')

    # Observe source drift; a concurrently edited source is not a change made by this wrapper.
    mismatches = []
    for name in ['demo-02', 'approved-001']:
        _, packet, _ = e.load('packet', name)
        source = Path(packet['contract_source'])
        for rel in e.CONTRACTS:
            if not (source / rel).is_file() or e.sha((source / rel).read_bytes()) != packet['files']['contracts/' + rel]:
                mismatches.append(name + ':' + rel)
    if mismatches:
        print('SOURCE_DRIFT_OBSERVED: frozen contracts differ from current source; inspect before next packet.')
    else:
        print('SOURCE_SNAPSHOT_PASS: both packets match all 9 current canonical S3/S4 reference files.')


if __name__ == '__main__':
    main()
