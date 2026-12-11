#!/usr/bin/env python3
"""Deterministic draft/final fixture; no reviewer execution or canonical mutation."""
import argparse
from pathlib import Path
import editorial as e


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--narrative-lab', required=True)
    parser.add_argument('--id', required=True)
    args = parser.parse_args()
    root = e.ROOT / 'evidence/r1' / e.identifier(args.id)
    root.mkdir()  # preserve every attempt; a retry needs a new ID
    e.RUNS = root / 'runs'
    inputs = root / 'inputs'
    inputs.mkdir()
    texts = {
        'draft.md': 'Mở cửa.\nThu 12, chi 5, nên lợi nhuận là 12.\nTờ hẹn vẫn nằm trước mặt.\n',
        'final.md': 'Mở cửa.\nThu 12, chi 5, dòng tiền thuần còn 7; chưa đủ dữ kiện tính lợi nhuận.\nTờ hẹn vẫn nằm trước mặt.\n',
        'brief.md': 'Fixture ba câu về quyết định tại cửa tiệm; phân biệt dòng tiền với lợi nhuận.\n',
        'ledger.md': 'SIMULATION: thu 12, chi 5, dòng tiền thuần 7; chưa có đủ dữ liệu tính lợi nhuận.\n',
        'draft-title.md': 'Thu 12, lãi trọn 12.\n', 'final-title.md': 'Thu 12, còn bao nhiêu?\n',
        'concept.md': 'Concept: cửa tiệm và tờ hẹn, con số thu nằm sau nghĩa vụ phải trả.\n'}
    for name, content in texts.items():
        e.write_new(inputs / name, content.encode())
    intake = {'format': 'yciel.intake/2', 'project_id': 'R1-SYNTHETIC', 'script_id': 'CASH-FIXTURE',
              'version': 'D1', 'author_id': 'fixture-author', 'mode': 'fixture',
              'permission': {'scope': 'local_editorial_review', 'basis': 'synthetic_fixture', 'note': 'R1 deterministic fixture only.'},
              'stage': 'draft_review', 'review_scope': 'Ba câu, lời hứa và packaging được cung cấp; không kiểm thị trường.',
              'content_promise': 'Phân biệt tiền thu và lợi nhuận qua cửa tiệm.',
              'source_limitations': ['Dữ liệu và nhận xét dựng sẵn; chưa có reviewer hay phản hồi người xem.'],
              'script': 'draft.md', 'script_sha256': e.sha((inputs/'draft.md').read_bytes()), 'brief': 'brief.md',
              'title': 'draft-title.md', 'thumbnail': {'kind': 'concept', 'path': 'concept.md', 'inspection_available': False},
              'evidence': {'ledger': {'path': 'ledger.md', 'label': 'SIMULATION', 'provenance': 'Predetermined arithmetic fixture.'}}}

    def prepare(name):
        path = inputs / (name + '.intake.json')
        e.write_new(path, e.encode(intake))
        e.prepare(path, args.narrative_lab, name)
        return e.load('packet', name)

    def loc(packet, aid, line):
        p, m, _ = packet
        return {'artifact_id': aid, 'sha256': m['inputs'][aid]['sha256'], 'start': line, 'end': line,
                'quote': e.read(p/m['inputs'][aid]['path']).decode().splitlines()[line-1]}

    def review(packet, role):
        r = e.template(packet[1], packet[2], role)
        r.update(actor_id='fixture-reviewer', execution_id=packet[1]['id'] + '-' + role,
                 status='COMPLETE', read_scope=[{'artifact_id': a, 'start': 1, 'end': v['lines']} for a, v in packet[1]['inputs'].items()],
                 limitations=['Predetermined fixture; no live reviewer execution.'], disposition='Đối soát tại NarrativeLab; fixture không cấp gate.')
        return r

    def collect(packet, r, name):
        raw = b'# SYNTHETIC FIXTURE, NOT A LIVE REVIEW\n\n' + e.encode(r)
        normalized = e.encode(r)
        receipt = {k: r[k] for k in ['packet_sha256', 'actor_id', 'execution_id', 'role', 'mode']}
        receipt.update(format='yciel.execution/1', review_sha256=e.sha(normalized), raw_sha256=e.sha(raw),
                       method='demo_r1.py deterministic fixture', evidence_reference='Source fixture; no actor execution.')
        for suffix, data in [('json', normalized), ('md', raw), ('receipt.json', e.encode(receipt))]:
            e.write_new(inputs/(name+'.'+suffix), data)
        _, _, validation = e.collect(packet[1]['id'], inputs/(name+'.json'), inputs/(name+'.md'), inputs/(name+'.receipt.json'), name)
        e.need(validation['status'] == 'VALID', str(validation))

    draft = prepare('draft')
    r = review(draft, 'S3')
    script, promise, title, concept = [loc(draft, a, n) for a, n in [('script',2),('content_promise',1),('title',1),('thumbnail_concept',1)]]
    r.update(full_read=True, brief_assessment='Cần sửa phân biệt tiền thu và lợi nhuận để đáp ứng brief.',
             strengths=[{'summary': 'Giữ tờ hẹn: kết thúc nối với nghĩa vụ còn mở.', 'evidence': [loc(draft,'script',3)]}])
    for cap, evidence in {'narrative':[script], 'economic_storytelling':[script,loc(draft,'ledger',1)],
                          'content_promise':[script,promise], 'title':[script,title],
                          'thumbnail':[concept,script], 'alignment':[script,promise,title,concept]}.items():
        r['coverage'][cap].update(status='ASSESSED', rationale='Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.', evidence=evidence)
    r['coverage']['character'].update(status='NOT_APPLICABLE', rationale='Fixture ba câu không đủ character arc.')
    r['findings'] = [{'id':'F1','category':'economic_storytelling','severity':'Major','confirmed':True,'material_hold':True,
                     'affected':['script','title'],'locator':script,'summary':'Đồng nhất tiền thu với lợi nhuận.',
                     'reasoning':'Thu 12 không có nghĩa lãi 12 khi có chi 5 và chưa có đầy đủ chi phí.',
                     'impact':'Cơ chế kinh tế và lời hứa title gây hiểu sai.','proposed_change':'Nêu dòng tiền thuần 7 và giới hạn dữ liệu; sửa title.',
                     'verification':'S4 đối chiếu script/title mới với ledger.','limitation':'Finding dựng sẵn; không chứng minh reviewer tự phát hiện.'}]
    collect(draft, r, 'draft-s3')
    e.report('draft', 'draft-s3', None, 'draft-report')
    intake.update(version='F1', stage='final_integrity', script='final.md', title='final-title.md',
                  script_sha256=e.sha((inputs/'final.md').read_bytes()))
    final = prepare('final')
    audit = review(final, 'S4')
    audit.update(audit_scope='Dòng tiền thuần và title mới theo ledger mô phỏng.', uninspected=['Kế toán thực tế, pháp lý, chất lượng truyện và thị trường.'])
    for aid, line, cid in [('script',2,'C1'), ('title',1,'C2')]:
        audit['claims'].append({'id':cid,'material':True,'status':'PASS','label':'SIMULATION','locator':loc(final,aid,line),
                               'oracle':[loc(final,'ledger',1)], 'reasoning':'12 - 5 = 7; phiên bản mới không khẳng định lợi nhuận là 12.',
                               'dependencies':[aid,'ledger'],'required_action':'Coordinator đối soát với finding gốc.',
                               'limitations':'Chỉ fixture; không xác minh báo cáo tài chính thực.'})
    audit['coverage']['integrity'].update(status='ASSESSED', rationale='Hai claim theo audit_scope.', evidence=[loc(final,'script',2),loc(final,'ledger',1)])
    collect(final, audit, 'final-s4')
    revision = {'format':'yciel.revision/1','parent_packet_sha256':draft[2],'final_packet_sha256':final[2],
                'changed_inputs':['script','title'],'changed_scope':'Tác giả sửa câu tiền và title; giữ tờ hẹn.',
                'dispositions':[{'origin_review':'draft-s3','item_type':'finding','id':'F1','action':'recheck_supplied',
                                 'reason':'Có audit hiện tại; coordinator vẫn quyết định canonical disposition.',
                                 'required_recheck':'Cơ chế tiền, title và dependencies.',
                                 'evidence':[loc(final,'script',2),loc(final,'title',1)],'recheck_claim_ids':['C1','C2']}]}
    e.write_new(inputs/'revision.json', e.encode(revision))
    dest, _ = e.report('final', None, 'final-s4', 'final-report', 'draft-report', inputs/'revision.json')
    e.check('report','final-report',args.narrative_lab)
    out=e.parse(e.read(dest/'report.json'))
    e.need(out['readiness']=='BLOCKED_MATERIAL' and out['missing']==[] and out['not_required']==['S3'], 'stage/history invariant failed')
    e.need(out['history']['issues'][0]['canonical_resolution']=='NOT_DECIDED_BY_YCIEL', 'canonical resolution changed')
    e.need(set(out['reviews'])=={'S4'} and out['script_sha256']!=draft[1]['inputs']['script']['sha256'], 'draft review rebound')
    print('R1_DEMO_PASS: draft S3 and final S4 separated; historical material issue visible; fixture only.')


if __name__ == '__main__':
    main()
