#!/usr/bin/env python3
"""Generate a clearly labelled synthetic review demonstration; no actor dispatch."""
import argparse
import json
from pathlib import Path
import tempfile
import editorial as e


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--narrative-lab', required=True)
    parser.add_argument('--id', required=True)
    args = parser.parse_args()
    e.prepare(e.ROOT / 'examples/demo.intake.json', args.narrative_lab, args.id)
    packet = e.load('packet', args.id)
    path, m, binding = packet

    def loc(aid, start, end, quote):
        return {'artifact_id': aid, 'sha256': m['inputs'][aid]['sha256'],
                'start': start, 'end': end, 'quote': quote}

    key = loc('script', 4, 4, 'Khách sẽ trả 18 triệu lúc 17 giờ, nên bạn bảo đã đủ tiền thanh toán đúng 9 giờ.')
    ending = loc('script', 5, 5, 'Cửa hàng mở, nhưng tờ hẹn vẫn nằm trước mặt.')
    oracle = loc('oracle', 2, 5, 'Tại 09:00 thiếu 2 triệu vì 10 - 12 = -2; khoản thu 17:00 không có sẵn lúc 09:00.')
    for role in ['S3', 'S4']:
        r = e.template(m, binding, role)
        r.update(actor_id='synthetic-fixture-generator', execution_id=args.id + '-' + role.lower(),
                 status='COMPLETE', read_scope=[{'artifact_id': aid, 'start': 1, 'end': info['lines']}
                                               for aid, info in m['inputs'].items()],
                 limitations=['Fixture được viết sẵn để kiểm transport; không có critic/auditor/model thực thi.'],
                 disposition='Giữ tờ hẹn, sửa logic trả tiền theo timeline rồi kiểm lại bản mới.')
        if role == 'S3':
            r.update(full_read=True, brief_assessment='Fixture: vật thể tờ hẹn giữ mạch cảnh; cầu nối tiền cần sửa.',
                     strengths=[{'summary': 'Giữ tờ hẹn ở câu kết: vật thể gắn với nghĩa vụ còn mở.', 'evidence': [ending]}],
                     findings=[{'id': 'F1', 'severity': 'Major', 'confirmed': True, 'material_hold': False,
                                'affected': ['script'], 'locator': key,
                                'summary': 'Sự tự tin trả đúng 9 giờ không được chuỗi sự kiện hỗ trợ.',
                                'impact': 'Người đọc nhận một cơ chế phục hồi tiền không hợp lý.',
                                'proposed_change': 'Cho nhân vật nhận ra thiếu 2 triệu và xử lý nghĩa vụ trong phạm vi brief.',
                                'verification': 'Đọc lại causal bridge và đối chiếu từng mốc thu/chi.',
                                'limitation': 'Nhận định viết sẵn cho fixture; không là audience evidence.'}])
        else:
            r.update(audit_scope='Chỉ chronology khoản thu/chi trong oracle mô phỏng.',
                     uninspected=['Nguồn thực tế, luật, tính khả thi kinh doanh, quyền quyết định ngoài cảnh này.'],
                     claims=[{'id': 'C1', 'material': True, 'status': 'FAIL', 'label': 'SIMULATION',
                              'locator': key, 'oracle': [oracle],
                              'reasoning': 'Tại 09:00, 10 - 12 = -2 triệu; 18 triệu đến lúc 17:00 không trả được nghĩa vụ sáng.',
                              'dependencies': ['script', 'oracle'],
                              'required_action': 'Sửa hoặc bỏ claim đã đủ tiền lúc 9 giờ; không bịa khoản vay để lấp thiếu hụt.',
                              'limitations': 'Chỉ đối chiếu fixture định trước; không kiểm kế toán/pháp lý thực.'}])
        raw = ('# FIXTURE ' + role + '\n\nKhông có reviewer/model thực thi. Đây là nội dung minh họa định trước.\n\n'
               + json.dumps(r, ensure_ascii=False, indent=2) + '\n').encode()
        normalized = e.encode(r)
        receipt = {k: r[k] for k in ['packet_sha256', 'actor_id', 'execution_id', 'role', 'mode']}
        receipt.update(format='yciel.execution/1', review_sha256=e.sha(normalized), raw_sha256=e.sha(raw),
                       method='Synthetic fixture construction by demo.py; no S3/S4 actor execution.',
                       evidence_reference='demo.py fixture source; not an independent review receipt.')
        with tempfile.TemporaryDirectory(prefix='yciel-fixture-') as tmp:
            work = Path(tmp).resolve()
            (work / 'review.json').write_bytes(normalized)
            (work / 'raw.md').write_bytes(raw)
            (work / 'receipt.json').write_bytes(e.encode(receipt))
            _, _, checked = e.collect(args.id, work / 'review.json', work / 'raw.md', work / 'receipt.json',
                                      args.id + '-' + role.lower())
            e.need(checked['status'] == 'VALID', 'fixture invalid: ' + str(checked['errors']))
    dest, _ = e.report(args.id, args.id + '-s3', args.id + '-s4', args.id)
    result = json.loads((dest / 'report.json').read_text())
    e.need(result['readiness'] == 'BLOCKED_MATERIAL', 'fixture must retain the material blocker')
    print('DEMO_PASS: BLOCKED_MATERIAL, fixture only; no reviewer execution.')


if __name__ == '__main__':
    main()
