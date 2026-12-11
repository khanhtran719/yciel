#!/usr/bin/env python3
"""Local, append-only S3/S4 editorial packets. No model dispatch or gate mutation."""
import argparse
import datetime
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / 'runs'
CONTRACTS = (
    'skills/narrative-editorial-review/SKILL.md',
    'skills/narrative-integrity-audit/SKILL.md',
    'standards/editorial-standard-v1.0.md',
    'standards/narrative-writing-standard-v1.0.md',
    'standards/research-standard-v1.0.md',
    'studio/contracts.md', 'studio/skill-contracts.md',
    'studio/integrity-contract.md', 'workflows/standard-writing-workflow-v1.0.md',
)
LABELS = {'SOURCE', 'INTERPRETATION', 'HYPOTHESIS', 'VERIFIED', 'SIMULATION'}
MAX_BYTES = 8 * 1024 * 1024


def need(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, name):
    need(type(value) is str and bool(value.strip()), name + ': nonempty text required')


def keys(value, expected, name):
    need(type(value) is dict and set(value) == set(expected.split()), name + ': unexpected/missing keys')


def array(value, name):
    need(type(value) is list, name + ': array required')


def strings(value, name, nonempty=False):
    array(value, name)
    need(not nonempty or bool(value), name + ': nonempty array required')
    for s in value:
        text(s, name)


def identifier(value):
    need(type(value) is str and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', value), 'invalid ID')
    return value


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode('utf-8')


def parse(raw):
    def pairs(items):
        result = {}
        for k, v in items:
            need(k not in result, 'duplicate JSON key: ' + k)
            result[k] = v
        return result

    def invalid(value):
        raise ValueError('non-finite JSON: ' + value)

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=invalid)


def no_symlink(path):
    for p in [path, *path.parents]:
        need(not p.is_symlink(), 'symlink refused: ' + str(p))


def read(path, binary=False):
    path = Path(path).absolute()
    no_symlink(path)
    need(path.is_file(), 'missing regular file: ' + str(path))
    with path.open('rb') as f:
        raw = f.read(MAX_BYTES + 1)
    need(len(raw) <= MAX_BYTES, 'file exceeds 8 MiB limit: ' + str(path))
    if not binary:
        raw.decode('utf-8')
    return raw


def local_path(root, relative):
    need(type(relative) is str, 'relative path required')
    p = Path(relative)
    need(not p.is_absolute() and bool(p.parts) and not any(x in {'.', '..', '.git'} for x in p.parts),
         'unsafe bundle path')
    dest = root / p
    no_symlink(dest)
    return dest


def location(kind, name):
    identifier(name)
    need(kind in {'packet', 'review', 'report'}, 'invalid bundle kind')
    p = RUNS / (kind + 's') / name
    no_symlink(p)
    return p


def write_new(path, raw):
    no_symlink(path)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())


def seal(kind, name, files, metadata, auxiliary=None):
    """Exclusive directory creation is the reservation; READY is written last.

    Interrupted output remains in place, never accepted or automatically retried.
    Auxiliary templates refer to the core manifest hash, avoiding circular hashes.
    """
    dest = location(kind, name)
    dest.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    dest.mkdir(mode=0o700)  # one winner, including across processes
    manifest = dict(metadata, format='yciel.' + kind + '/1', id=name,
                    created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    files={rel: sha(raw) for rel, raw in files.items()})
    for rel, raw in files.items():
        write_new(local_path(dest, rel), raw)
    manifest_bytes = encode(manifest)
    write_new(dest / 'manifest.json', manifest_bytes)
    binding = sha(manifest_bytes)
    extra = auxiliary(manifest, binding) if auxiliary else {}
    for rel, raw in extra.items():
        write_new(local_path(dest, rel), raw)
    write_new(dest / 'READY.json', encode({'manifest_sha256': binding,
                                          'auxiliary': {rel: sha(raw) for rel, raw in extra.items()}}))
    return dest, binding


def load(kind, name):
    dest = location(kind, name)
    ready = parse(read(dest / 'READY.json'))
    keys(ready, 'manifest_sha256 auxiliary', 'READY')
    raw = read(dest / 'manifest.json')
    need(sha(raw) == ready['manifest_sha256'], 'manifest digest mismatch')
    m = parse(raw)
    need(m['format'] == 'yciel.' + kind + '/1' and m['id'] == name, 'bundle identity mismatch')
    for mapping in [m['files'], ready['auxiliary']]:
        need(type(mapping) is dict, 'invalid file inventory')
        for rel, digest in mapping.items():
            need(sha(read(local_path(dest, rel), binary=True)) == digest, 'file digest mismatch: ' + rel)
    if kind == 'packet':
        for aid, info in m['inputs'].items():
            identifier(aid)
            need(m['files'].get(info['path']) == info['sha256'], 'input binding mismatch')
            if info.get('modality') == 'image':
                need(info['lines'] is None, 'image cannot declare text lines')
            else:
                content = read(local_path(dest, info['path'])).decode('utf-8')
                need(len(content.splitlines()) == info['lines'], 'input line count mismatch')
    return dest, m, sha(raw)


def prepare(intake_file, source, name):
    intake_file = Path(intake_file).absolute()
    intake_raw = read(intake_file)
    data = parse(intake_raw)
    need(type(data) is dict, 'intake must be an object')
    v2 = data.get('format') == 'yciel.intake/2'
    base = 'format script_id version author_id mode permission script brief evidence '
    keys(data, base + ('project_id stage review_scope content_promise source_limitations script_sha256 title thumbnail'
                      if v2 else 'packaging'), 'intake')
    need(data['format'] in {'yciel.intake/1', 'yciel.intake/2'}, 'unsupported intake format')
    if v2:
        for k in ['project_id', 'review_scope', 'content_promise']:
            text(data[k], k)
        strings(data['source_limitations'], 'source_limitations', nonempty=True)
        need(data['stage'] in {'draft_review', 'final_integrity', 'combined_review'}, 'invalid stage')
        t = data['thumbnail']
        keys(t, 'kind path inspection_available', 'thumbnail')
        need(t['kind'] in {'none', 'concept', 'image'}, 'invalid thumbnail kind')
        need(type(t['inspection_available']) is bool, 'inspection_available must be boolean')
        need(t['kind'] == 'image' or not t['inspection_available'], 'visual inspection requires image')
        need((t['kind'] == 'none') == (t['path'] is None), 'thumbnail kind/path mismatch')
    for k in ['script_id', 'version', 'author_id']:
        text(data[k], k)
    need(data['mode'] in {'live', 'fixture'}, 'invalid intake mode')
    permission = data['permission']
    keys(permission, 'scope basis note', 'permission')
    need(permission['scope'] == 'local_editorial_review', 'only local editorial review supported')
    need(permission['basis'] in {'owner_authorized', 'synthetic_fixture'}, 'unsupported permission basis')
    need((data['mode'] == 'fixture') == (permission['basis'] == 'synthetic_fixture'), 'mode/permission mismatch')
    text(permission['note'], 'permission note')
    need(type(data['evidence']) is dict, 'evidence must be a mapping')
    files, inputs, originals = {'intake.json': intake_raw}, {}, {intake_file: intake_raw}

    def snapshot(aid, supplied, label, provenance, binary=False):
        identifier(aid)
        text(supplied, aid + ' path')
        path = Path(supplied)
        if not path.is_absolute():
            path = intake_file.parent / path
        path = path.absolute()
        raw = read(path, binary=binary)
        need(bool(raw if binary else raw.decode('utf-8').strip()), 'empty input: ' + aid)
        suffix = path.suffix.lower() if binary else '.md'
        if binary:
            need(suffix in {'.png', '.jpg', '.jpeg', '.webp', '.gif'}, 'unsupported image extension')
        rel = 'inputs/' + aid + suffix
        files[rel] = raw
        originals[path] = raw
        inputs[aid] = {'path': rel, 'sha256': sha(raw), 'lines': None if binary else len(raw.decode('utf-8').splitlines()),
                       'source_path': str(path), 'label': label, 'provenance': provenance}
        if binary:
            inputs[aid]['modality'] = 'image'

    for aid in ['script', 'brief']:
        snapshot(aid, data[aid], 'CONTEXT', 'Supplied intake; ' + permission['note'])
    if v2:
        need(data['script_sha256'] == inputs['script']['sha256'], 'expected script hash mismatch')
        raw = (data['content_promise'] + '\n').encode('utf-8')
        files['inputs/content_promise.md'] = raw
        inputs['content_promise'] = {'path': 'inputs/content_promise.md', 'sha256': sha(raw),
                                     'lines': len(raw.decode('utf-8').splitlines()), 'label': 'HYPOTHESIS',
                                     'source_path': str(intake_file), 'provenance': 'Declared promise, not audience evidence.'}
        if data['title'] is not None:
            snapshot('title', data['title'], 'CONTEXT', 'Supplied title; not market evidence.')
        if t['kind'] != 'none':
            snapshot('thumbnail_' + t['kind'], t['path'], 'CONTEXT', 'Supplied thumbnail ' + t['kind'], t['kind'] == 'image')
    elif data['packaging'] is not None:
        snapshot('packaging', data['packaging'], 'CONTEXT', 'Supplied title/packaging; not audience evidence.')
    for aid, entry in data['evidence'].items():
        reserved = {'script', 'brief', 'packaging'}
        if v2:
            reserved |= {'title', 'content_promise', 'thumbnail_concept', 'thumbnail_image'}
        need(aid not in reserved, 'reserved evidence ID')
        keys(entry, 'path label provenance', 'evidence entry')
        need(entry['label'] in LABELS - {'VERIFIED'}, 'evidence label requires scoped audit; VERIFIED is an output')
        text(entry['provenance'], 'provenance')
        snapshot(aid, entry['path'], entry['label'], entry['provenance'])
    source = Path(source).absolute()
    for rel in CONTRACTS:
        raw = read(source / rel)
        files['contracts/' + rel] = raw
        originals[source / rel] = raw
    # Fail before reservation if a source changes while capturing this packet.
    for path, raw in originals.items():
        need(read(path, binary=True) == raw, 'source changed during capture: ' + str(path))
    metadata = {k: data[k] for k in ['script_id', 'version', 'author_id', 'mode', 'permission']}
    metadata.update(inputs=inputs, contract_source=str(source), workflow_effect='NONE')
    if v2:
        metadata.update({k: data[k] for k in ['project_id', 'stage', 'review_scope', 'source_limitations', 'thumbnail']})
        metadata['review_contract'] = 2
    return seal('packet', name, files, metadata, packet_auxiliary)


def template(m, binding, role):
    result = {
        'format': 'yciel.review/1', 'role': role, 'packet_sha256': binding,
        'actor_id': '', 'execution_id': '', 'mode': 'fixture' if m['mode'] == 'fixture' else 'self_review',
        'status': 'BLOCKED', 'read_scope': [], 'strengths': [], 'findings': [],
        'limitations': ['Chưa thực hiện review.'], 'disposition': 'Chờ review theo workflow hiện có.',
    }
    if role == 'S3':
        result.update(full_read=False, brief_assessment='',
                      promise={'status': 'NOT_RUN', 'rationale': 'Chưa kiểm packaging; không suy audience outcome.',
                               'evidence': []})
    else:
        result.update(audit_scope='', uninspected=['Chưa kiểm script/nguồn.'], claims=[])
    if m.get('review_contract') == 2:
        result['format'] = 'yciel.review/2'
        result.pop('promise', None)
        result['coverage'] = coverage_template(m, role)
    return result


def coverage_template(m, role):
    caps = ('narrative economic_storytelling character content_promise pacing listening_clarity title thumbnail alignment'
            if role == 'S3' else 'integrity').split()
    result = {c: {'status': 'NOT_ASSESSED', 'rationale': 'Chưa đánh giá trong lượt này.',
                  'evidence': [], 'modality': 'text'} for c in caps}
    if role == 'S3':
        kind = m['thumbnail']['kind']
        result['thumbnail']['modality'] = kind
        if kind == 'image':
            result['thumbnail'].update(status='VISUAL_ASSESSMENT_NOT_RUN', rationale='Chưa có khai báo inspect ảnh hợp lệ.')
    return result


def packet_auxiliary(m, binding):
    files = {}
    for role, skill in [('S3', 'narrative-editorial-review'), ('S4', 'narrative-integrity-audit')]:
        files[role + '.template.json'] = encode(template(m, binding, role))
        guidance = (
            'Đọc toàn script và brief trước; giữ ranges đã đọc. Không nhận điểm cũ hoặc verdict mong muốn. '
            'Sau đó mới mở nguồn cần thiết. Nhận xét lời hứa/packaging trong cùng lượt khi có asset. '
            'Ghi strengths cần giữ và findings có impact/change/verification/counterevidence. '
            'Tự review phải ghi self_review, không đổi tên actor để nhận độc lập.'
            if role == 'S3' else
            'Kiểm các claim vật chất về số/đơn vị/kỳ, chronology, quyền biết/quyền quyết định, nguồn và simulation. '
            'Ghi audit_scope và uninspected; mỗi claim có oracle/applicability, dependencies và correction/recheck. '
            'Thiếu oracle trọng yếu => HOLD; chưa làm => NOT_RUN. PASS chỉ trong scope; giả định không xác minh chính nó. '
            'Nếu cần ledger helper, dùng quy trình S4 hiện có và giữ output thật; wrapper không chạy helper.'
        )
        lines = [f'# {role}: gói {m["script_id"]} / {m["version"]}', '',
                 f'Packet SHA-256: `{binding}`.', '',
                 f'Áp dụng [skill gốc chụp nguyên byte](contracts/skills/{skill}/SKILL.md).', '', guidance, '',
                 'Không sửa packet. Copy template ra ngoài rồi điền kết quả thật. Lưu raw review và receipt thực thi '
                 'riêng theo README. Hash/ranges là khai báo kiểm tra được, không chứng minh người/agent đã đọc.', '',
                 '## Inputs', '']
        for aid, info in m['inputs'].items():
            lines.append(f'- [{aid}]({info["path"]}): {info["lines"]} dòng; SHA-256 `{info["sha256"]}`; {info["label"]}.')
        lines += ['', 'Gói local hỗ trợ bước review/revision/delivery; không tự cấp G3, G4, G5. '
                  'Nếu context/nguồn chưa đủ, giữ PARTIAL/BLOCKED và giới hạn. Fixture không dùng làm live evidence.', '']
        files['REVIEW-' + role + '.md'] = '\n'.join(lines).encode('utf-8')
    if m.get('review_contract') == 2:
        files['SUPPLEMENT.md'] = ('''# Phần bổ sung trong chính lượt S3/S4

Giữ nguyên skill/standard đã snapshot; không tạo hội đồng, điểm số hoặc lượt S3 thứ hai.
S3 đọc full script và brief trước, đánh giá lời hứa theo brief của chính bản này.
Ghi strengths có căn cứ và không ép số finding. Nhóm coverage:
- narrative: opening/câu hỏi, causality, stakes/hệ quả, temporal orientation, payoff,
  originality/repetition, scope/genre.
- character: động cơ, ambition/vision/experience gap, agency, phát triển cảm xúc.
- economic_storytelling: cơ chế kinh tế thành hành động/hệ quả trong truyện.
- content_promise: người xem dự kiến, trải nghiệm/câu hỏi, payoff có đáp ứng/overpromise;
  giá trị kinh tế và cảm xúc. Audience relevance chỉ là hypothesis.
- pacing: nhịp, mật độ thông tin, textual attention risk; không phải retention đo được.
- listening_clarity: naturalness, câu/định hướng nghe qua văn bản; chưa thử audio/listener.
- title: clarity, specificity, curiosity, relevance, distinctiveness, dilemma và lời hứa trung thực.
- thumbnail concept: chủ thể, thông điệp, relevance, hierarchy dự kiến, alignment;
  không tuyên bố đã thấy typography/readability/contrast/composition/quality của ảnh.
- thumbnail image: chỉ nhận xét ảnh thật nếu được giao và có khả năng inspect;
  ghi asset hash, region, observation và read_scope image method/evidence_reference.
- alignment: Topic → Title → Thumbnail → Opening → Story → Payoff trên asset hiện có.

S4 giữ claims/oracle/dependencies: dòng tiền theo thời điểm; vốn/doanh thu/lợi nhuận;
simulation; tài sản/tồn kho; continuity; quyền biết/quyết định; applicability của nguồn;
legal scope; fiction disclosure; claim vật chất thiếu căn cứ. SOURCE/INTERPRETATION/
HYPOTHESIS/VERIFIED/SIMULATION không thay thế lẫn nhau. Thiếu oracle trọng yếu giữ HOLD.

Coverage có status/rationale/evidence/modality. NOT_ASSESSED/NOT_APPLICABLE cần lý do;
PARTIAL ghi rõ giới hạn. Không có title/thumbnail: NOT_ASSESSED. Ảnh chưa inspect:
VISUAL_ASSESSMENT_NOT_RUN. Hashing không phải vision hoặc xác thực execution.
Finding quan trọng có category/reasoning, impact, proposed_change, verification,
limitation/counterevidence và locator nguyên văn; đổi wording thì giữ raw, nộp ID mới.
Đừng sửa snapshot hoặc chuyển approval của bản trước. NarrativeLab giữ disposition,
revision và G3/G4; owner giữ G5. Wrapper chỉ kiểm ràng buộc và báo cáo advisory.
''').encode('utf-8')
    return files


def range_check(start, end, count):
    need(type(start) is int and type(end) is int and 1 <= start <= end <= count, 'invalid line range')


def locator(loc, dest, m):
    need(type(loc) is dict, 'locator must be an object')
    aid = loc['artifact_id']
    need(type(aid) is str and aid in m['inputs'], 'unknown locator artifact')
    info = m['inputs'][aid]
    need(loc['sha256'] == info['sha256'], 'stale locator hash')
    if info.get('modality') == 'image':
        keys(loc, 'artifact_id sha256 region observation', 'image locator')
        need(m['thumbnail']['inspection_available'], 'image inspection unavailable')
        text(loc['region'], 'image region')
        text(loc['observation'], 'image observation')
        return
    keys(loc, 'artifact_id sha256 start end quote', 'locator')
    range_check(loc['start'], loc['end'], info['lines'])
    text(loc['quote'], 'locator quote')
    lines = read(local_path(dest, info['path'])).decode('utf-8').splitlines()
    need(loc['quote'] in '\n'.join(lines[loc['start'] - 1:loc['end']]), 'quote does not match exact range')


def locators(items, dest, m, nonempty=True):
    array(items, 'evidence')
    need(not nonempty or bool(items), 'evidence locator required')
    for item in items:
        locator(item, dest, m)


def covers(ranges, aid, count):
    spans = sorted((r['start'], r['end']) for r in ranges if r['artifact_id'] == aid)
    end = 0
    for a, b in spans:
        if a > end + 1:
            return False
        end = max(end, b)
    return end == count


def evidence_was_declared_read(loc, ranges):
    if 'region' in loc:
        need(any(r['artifact_id'] == loc['artifact_id'] and r.get('modality') == 'image' for r in ranges),
             'image inspection not declared')
        return
    end = loc['start'] - 1
    for a, b in sorted((r['start'], r['end']) for r in ranges if r['artifact_id'] == loc['artifact_id']):
        if b < loc['start']:
            continue
        if a > end + 1:
            break
        end = max(end, b)
    need(end >= loc['end'], 'evidence outside declared read scope')


def validate_review(r, receipt, raw, normalized, packet):
    dest, m, binding = packet
    base = 'format role packet_sha256 actor_id execution_id mode status read_scope strengths findings limitations disposition'
    need(type(r) is dict and r.get('role') in {'S3', 'S4'}, 'invalid role')
    v2 = m.get('review_contract') == 2
    base += ' coverage' if v2 else ''
    keys(r, base + ((' full_read brief_assessment' + ('' if v2 else ' promise')) if r['role'] == 'S3'
                    else ' audit_scope uninspected claims'), 'review')
    need(r['format'] == ('yciel.review/2' if v2 else 'yciel.review/1'), 'unsupported review format')
    need(r['packet_sha256'] == binding, 'stale review packet')
    for k in ['actor_id', 'execution_id', 'disposition']:
        text(r[k], k)
    need(r['mode'] in {'independent_review', 'self_review', 'fixture'}, 'invalid review mode')
    need((r['mode'] == 'fixture') == (m['mode'] == 'fixture'), 'fixture/live mismatch')
    if r['mode'] == 'independent_review':
        need(r['actor_id'] != m['author_id'], 'author cannot declare independent review')
    need(r['status'] in {'COMPLETE', 'PARTIAL', 'BLOCKED'}, 'invalid review status')
    keys(receipt, 'format packet_sha256 actor_id execution_id role mode review_sha256 raw_sha256 method evidence_reference', 'execution receipt')
    need(receipt['format'] == 'yciel.execution/1', 'unsupported execution receipt')
    for k in ['packet_sha256', 'actor_id', 'execution_id', 'role', 'mode']:
        need(receipt[k] == r[k], 'receipt mismatch: ' + k)
    need(receipt['review_sha256'] == sha(normalized) and receipt['raw_sha256'] == sha(raw), 'receipt content digest mismatch')
    text(raw.decode('utf-8'), 'raw review')
    for k in ['method', 'evidence_reference']:
        text(receipt[k], k)
    strings(r['limitations'], 'limitations', nonempty=True)
    array(r['read_scope'], 'read_scope')
    for entry in r['read_scope']:
        need(type(entry) is dict, 'invalid read scope')
        need(type(entry['artifact_id']) is str and entry['artifact_id'] in m['inputs'], 'unknown read artifact')
        if m['inputs'][entry['artifact_id']].get('modality') == 'image':
            keys(entry, 'artifact_id modality method evidence_reference', 'image read scope')
            need(entry['modality'] == 'image' and m['thumbnail']['inspection_available'], 'image inspection unavailable')
            text(entry['method'], 'inspection method')
            text(entry['evidence_reference'], 'inspection evidence_reference')
        else:
            keys(entry, 'artifact_id start end', 'read scope')
            range_check(entry['start'], entry['end'], m['inputs'][entry['artifact_id']]['lines'])
    array(r['strengths'], 'strengths')
    for s in r['strengths']:
        keys(s, 'summary evidence', 'strength')
        text(s['summary'], 'strength summary')
        locators(s['evidence'], dest, m)
    array(r['findings'], 'findings')
    ids = set()
    for f in r['findings']:
        keys(f, 'id severity confirmed material_hold affected locator summary impact proposed_change verification limitation'
             + (' category reasoning' if v2 else ''), 'finding')
        if v2:
            text(f['category'], 'category')
            text(f['reasoning'], 'finding reasoning')
        identifier(f['id'])
        need(f['id'] not in ids, 'duplicate finding ID')
        ids.add(f['id'])
        need(f['severity'] in {'Critical', 'Major', 'Minor'}, 'invalid severity')
        for k in ['confirmed', 'material_hold']:
            need(type(f[k]) is bool, 'finding ' + k + ' must be boolean')
        strings(f['affected'], 'affected', nonempty=True)
        need(set(f['affected']) <= set(m['inputs']), 'unknown affected artifact')
        locator(f['locator'], dest, m)
        need(f['locator']['artifact_id'] in f['affected'], 'locator outside affected scope')
        for k in ['summary', 'impact', 'proposed_change', 'verification', 'limitation']:
            text(f[k], k)
        need(f['severity'] != 'Critical' or f['confirmed'], 'unconfirmed uncertainty must be HOLD, not Critical')
    if r['role'] == 'S3':
        need(type(r['full_read']) is bool, 'full_read must be boolean')
        if r['full_read']:
            need(covers(r['read_scope'], 'script', m['inputs']['script']['lines']), 'full_read has gaps')
        if r['status'] == 'COMPLETE':
            need(r['full_read'], 'COMPLETE S3 requires full_read')
            need(covers(r['read_scope'], 'brief', m['inputs']['brief']['lines']), 'COMPLETE S3 requires own brief')
            text(r['brief_assessment'], 'brief_assessment')
        else:
            need(type(r['brief_assessment']) is str, 'brief_assessment must be text')
        if not v2:
            p = r['promise']
            keys(p, 'status rationale evidence', 'promise')
            need(p['status'] in {'ASSESSED', 'NOT_RUN'}, 'invalid promise status')
            text(p['rationale'], 'promise rationale')
            locators(p['evidence'], dest, m, nonempty=p['status'] == 'ASSESSED')
            if p['status'] == 'ASSESSED':
                need('packaging' in m['inputs'], 'cannot assess absent packaging')
                need({'script', 'packaging'} <= {e['artifact_id'] for e in p['evidence']}, 'promise needs script and packaging evidence')
            elif r['status'] == 'COMPLETE':
                need('packaging' not in m['inputs'], 'packaging supplied but not reviewed')
    else:
        need(type(r['audit_scope']) is str, 'audit_scope must be text')
        strings(r['uninspected'], 'uninspected')
        array(r['claims'], 'claims')
        if r['status'] == 'COMPLETE':
            text(r['audit_scope'], 'audit_scope')
            need(bool(r['claims']), 'COMPLETE S4 requires scoped claims')
        ids = set()
        for c in r['claims']:
            keys(c, 'id material status label locator oracle reasoning dependencies required_action limitations', 'claim')
            identifier(c['id'])
            need(c['id'] not in ids, 'duplicate claim ID')
            ids.add(c['id'])
            need(type(c['material']) is bool, 'material must be boolean')
            need(c['status'] in {'PASS', 'FAIL', 'HOLD', 'NOT_RUN'}, 'invalid claim status')
            need(c['label'] in LABELS, 'invalid evidence label')
            locator(c['locator'], dest, m)
            locators(c['oracle'], dest, m, nonempty=c['status'] == 'PASS')
            if c['status'] == 'PASS':
                need(any(e != c['locator'] for e in c['oracle']), 'claim cannot verify itself')
                if c['label'] == 'VERIFIED':
                    need(any(m['inputs'][e['artifact_id']]['label'] != 'SIMULATION' for e in c['oracle']),
                         'simulation alone cannot establish real-world VERIFIED')
            strings(c['dependencies'], 'dependencies', nonempty=True)
            need(set(c['dependencies']) <= set(m['inputs']), 'unknown claim dependency')
            need({c['locator']['artifact_id'], *(e['artifact_id'] for e in c['oracle'])} <= set(c['dependencies']),
                 'claim dependencies omit consumed evidence')
            for k in ['reasoning', 'required_action', 'limitations']:
                text(c[k], k)
    evidence = [e for s in r['strengths'] for e in s['evidence']]
    evidence += [f['locator'] for f in r['findings']]
    if v2:
        defaults = coverage_template(m, r['role'])
        keys(r['coverage'], ' '.join(defaults), 'coverage')
        for cap, item in r['coverage'].items():
            keys(item, 'status rationale evidence modality', 'coverage item')
            need(item['status'] in {'ASSESSED', 'PARTIAL', 'NOT_ASSESSED', 'NOT_APPLICABLE', 'VISUAL_ASSESSMENT_NOT_RUN'}, 'invalid coverage status')
            need(item['modality'] == defaults[cap]['modality'], 'coverage modality mismatch')
            text(item['rationale'], 'coverage rationale')
            assessed = item['status'] in {'ASSESSED', 'PARTIAL'}
            locators(item['evidence'], dest, m, nonempty=assessed)
            aids = {e['artifact_id'] for e in item['evidence']}
            if cap == 'thumbnail':
                kind = m['thumbnail']['kind']
                if kind == 'none':
                    need(item['status'] == 'NOT_ASSESSED', 'absent thumbnail cannot be assessed')
                elif kind == 'image':
                    need(assessed or item['status'] == 'VISUAL_ASSESSMENT_NOT_RUN', 'uninspected image status required')
                if assessed:
                    need('thumbnail_' + kind in aids, 'thumbnail coverage needs supplied asset')
            elif cap == 'title':
                if 'title' not in m['inputs']:
                    need(item['status'] == 'NOT_ASSESSED', 'absent title cannot be assessed')
                if assessed:
                    need({'script', 'title'} <= aids, 'title coverage needs title and script')
            else:
                need(item['status'] != 'VISUAL_ASSESSMENT_NOT_RUN', 'visual status only for thumbnail image')
                if assessed:
                    need('script' in aids, 'coverage needs script evidence')
            if assessed and cap == 'content_promise':
                need('content_promise' in aids, 'promise coverage needs declared promise evidence')
            if assessed and cap == 'alignment':
                required = {'script', 'content_promise', 'title', 'thumbnail_concept', 'thumbnail_image'} & set(m['inputs'])
                need(required <= aids, 'alignment needs all supplied packaging/promise artifacts; use NOT_ASSESSED if inspection unavailable')
            if cap == 'thumbnail' and m['thumbnail']['kind'] != 'image':
                need(item['status'] != 'VISUAL_ASSESSMENT_NOT_RUN', 'visual status only for image')
            evidence += item['evidence']
    elif r['role'] == 'S3':
        evidence += r['promise']['evidence']
    if r['role'] == 'S4':
        evidence += [e for c in r['claims'] for e in [c['locator'], *c['oracle']]]
    for loc in evidence:
        evidence_was_declared_read(loc, r['read_scope'])


def checked_submission(packet, normalized, raw, receipt_raw):
    try:
        r, receipt = parse(normalized), parse(receipt_raw)
        validate_review(r, receipt, raw, normalized, packet)
        return {'status': 'VALID', 'errors': [], 'identity_authentication': 'NOT_PERFORMED'}, r
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return {'status': 'INVALID', 'errors': [str(exc)], 'identity_authentication': 'NOT_PERFORMED'}, None


def collect(packet_id, review_file, raw_file, receipt_file, name):
    packet = load('packet', packet_id)
    normalized, raw, receipt_raw = read(review_file), read(raw_file), read(receipt_file)
    validation, review = checked_submission(packet, normalized, raw, receipt_raw)
    files = {'normalized.json': normalized, 'raw.md': raw, 'execution.json': receipt_raw,
             'validation.json': encode(validation)}
    dest, binding = seal('review', name, files, {'packet_id': packet_id, 'packet_sha256': packet[2]})
    return dest, binding, validation


def read_review(name, packet, expected_role=None):
    dest, m, binding = load('review', name)
    need(m['packet_id'] == packet[1]['id'] and m['packet_sha256'] == packet[2], 'review bundle targets another packet')
    validation, r = checked_submission(packet, read(dest / 'normalized.json'), read(dest / 'raw.md'), read(dest / 'execution.json'))
    need(parse(read(dest / 'validation.json')) == validation, 'stored validation differs from recheck')
    if r and expected_role:
        need(r['role'] == expected_role, 'review supplied in wrong role slot')
    return validation, r, binding


def synthesize(packet, selected):
    _, m, binding = packet
    result = {
        'format': 'yciel.synthesis/1', 'script_id': m['script_id'], 'version': m['version'],
        'script_sha256': m['inputs']['script']['sha256'], 'packet_sha256': binding,
        'mode': m['mode'], 'readiness': 'INCOMPLETE', 'reviews': {}, 'missing': [], 'invalid': [],
        'strengths': [], 'findings': [], 'claims': [], 'material_blockers': [],
        'limitations': ['Identity/full-read/semantic correctness require coordinator verification.',
                        'No audience, market, CTR, retention, ROI or production validation.'],
        'workflow_effect': 'NONE', 'foundation_import': 'NOT_PERFORMED',
        'owner_approval': 'NOT_REQUESTED_BY_TOOL', 'predictive_claims_enabled': False,
    }
    dependencies = {}
    incomplete = False
    v2 = m.get('review_contract') == 2
    required = {'draft_review': ['S3'], 'final_integrity': ['S4'], 'combined_review': ['S3', 'S4']}
    roles = required[m['stage']] if v2 else ['S3', 'S4']
    if v2:
        result.update(format='yciel.synthesis/2', project_id=m['project_id'], stage=m['stage'],
                      review_scope=m['review_scope'], not_required=[r for r in ['S3', 'S4'] if r not in roles],
                      coverage={}, source_limitations=m['source_limitations'])
        for role in ['S3', 'S4']:
            coverage = coverage_template(m, role)
            if role not in roles:
                for item in coverage.values():
                    item['rationale'] = role + ' không bắt buộc tại stage này; không chuyển đánh giá từ bản trước.'
            result['coverage'].update(coverage)
    for role in ['S3', 'S4']:
        name = selected.get(role)
        if not name:
            if role in roles:
                result['missing'].append(role)
            continue
        validation, r, digest = read_review(name, packet, role)
        dependencies[role] = {'id': name, 'sha256': digest}
        if not r:
            result['invalid'].append({'role': role, 'id': name, 'errors': validation['errors']})
            continue
        result['reviews'][role] = dict(r, bundle_id=name, bundle_sha256=digest)
        incomplete = incomplete or r['status'] != 'COMPLETE'
        result['limitations'].extend(r['limitations'])
        if role == 'S3' and r['mode'] == 'self_review':
            result['limitations'].append('S3_SELF_REVIEW_NOT_INDEPENDENT')
        if v2:
            result['coverage'].update(r['coverage'])
            incomplete = incomplete or any(c['status'] == 'PARTIAL' for c in r['coverage'].values())
        elif role == 'S3' and r['promise']['status'] == 'NOT_RUN':
            result['limitations'].append('PACKAGING_NOT_ASSESSED: ' + r['promise']['rationale'])
        for field in ['strengths', 'findings', 'claims']:
            for item in r.get(field, []):
                result[field].append(dict(item, origin_role=role, origin_review=name, origin_sha256=digest))
    priority = {'Critical': 0, 'Major': 1, 'Minor': 2}
    result['findings'].sort(key=lambda f: (not (f['material_hold'] or (f['confirmed'] and f['severity'] == 'Critical')),
                                           priority[f['severity']], f['origin_role'], f['id']))
    for f in result['findings']:
        if f['material_hold'] or (f['confirmed'] and f['severity'] == 'Critical'):
            result['material_blockers'].append(f['origin_role'] + ':' + f['id'])
    for c in result['claims']:
        if c['material'] and c['status'] in {'FAIL', 'HOLD', 'NOT_RUN'}:
            result['material_blockers'].append('S4:' + c['id'])
    if result['material_blockers']:
        result['readiness'] = 'BLOCKED_MATERIAL'
    elif result['missing'] or result['invalid'] or incomplete:
        result['readiness'] = 'INCOMPLETE'
    elif result['findings'] or any(c['status'] != 'PASS' for c in result['claims']):
        result['readiness'] = 'REVISION_RECOMMENDED'
    else:
        result['readiness'] = 'REVIEW_PACKAGE_COMPLETE'
    return result, dependencies


def link_history(result, packet, prior_id, revision_raw):
    """One bounded draft→final link. Canonical disposition is never decided here."""
    dest, m, binding = packet
    need(m.get('review_contract') == 2 and m['stage'] == 'final_integrity', 'lifecycle link requires final_integrity v2')
    prior_dest, prior_m, prior_hash = load('report', prior_id)
    prior_packet = load('packet', prior_m['packet_id'])
    pm = prior_packet[1]
    need(pm.get('review_contract') == 2 and pm['stage'] == 'draft_review', 'prior report must be a draft_review v2')
    check('report', prior_id)
    for key in ['project_id', 'script_id', 'author_id', 'mode']:
        need(m[key] == pm[key], 'lifecycle identity mismatch: ' + key)
    need(prior_packet[2] != binding, 'parent and final packet must differ')
    need(m['inputs']['script']['sha256'] == pm['inputs']['script']['sha256'] or m['version'] != pm['version'],
         'changed script bytes require a new version label')
    prior = parse(read(prior_dest / 'report.json'))
    rev = parse(revision_raw)
    keys(rev, 'format parent_packet_sha256 final_packet_sha256 changed_inputs changed_scope dispositions', 'revision')
    need(rev['format'] == 'yciel.revision/1', 'unsupported revision format')
    need(rev['parent_packet_sha256'] == prior_packet[2] and rev['final_packet_sha256'] == binding, 'revision packet mismatch')
    strings(rev['changed_inputs'], 'changed_inputs')
    changed = sorted(a for a in set(pm['inputs']) | set(m['inputs'])
                     if any(pm['inputs'].get(a, {}).get(k) != m['inputs'].get(a, {}).get(k) for k in ['sha256', 'label', 'provenance']))
    need(len(rev['changed_inputs']) == len(set(rev['changed_inputs'])) and set(changed) == set(rev['changed_inputs']),
         'changed_inputs differs from frozen inputs')
    text(rev['changed_scope'], 'changed_scope')
    issues = {(f['origin_review'], 'finding', f['id']): f for f in prior['findings']}
    issues.update({(c['origin_review'], 'claim', c['id']): c for c in prior['claims'] if c['status'] != 'PASS'})
    array(rev['dispositions'], 'dispositions')
    seen, history = set(), []
    claims = {c['id']: c for c in result['claims']}
    for d in rev['dispositions']:
        keys(d, 'origin_review item_type id action reason required_recheck evidence recheck_claim_ids', 'disposition')
        for k in ['origin_review', 'item_type', 'id', 'action', 'reason', 'required_recheck']:
            text(d[k], k)
        key = (d['origin_review'], d['item_type'], d['id'])
        need(key in issues and key not in seen, 'unknown/duplicate prior issue')
        seen.add(key)
        need(d['action'] in {'keep', 'revise', 'reject', 'defer', 'recheck_supplied'}, 'invalid disposition action')
        locators(d['evidence'], dest, m, nonempty=d['action'] == 'recheck_supplied')
        strings(d['recheck_claim_ids'], 'recheck_claim_ids', nonempty=d['action'] == 'recheck_supplied')
        for cid in d['recheck_claim_ids']:
            need(cid in claims and claims[cid]['status'] == 'PASS', 'recheck requires current S4 PASS claim')
            need(any(e in [claims[cid]['locator'], *claims[cid]['oracle']] for e in d['evidence']),
                 'recheck evidence must be consumed by referenced claim')
        if d['action'] == 'recheck_supplied':
            consumed = [e for cid in d['recheck_claim_ids'] for e in [claims[cid]['locator'], *claims[cid]['oracle']]]
            need(all(e in consumed for e in d['evidence']), 'recheck evidence outside current audit')
        issue = issues[key]
        material = ((issue['material_hold'] or (issue['confirmed'] and issue['severity'] == 'Critical'))
                    if key[1] == 'finding' else issue['material'])
        history.append({'origin_version': pm['version'], 'origin_script_sha256': pm['inputs']['script']['sha256'],
                        'origin_packet_id': pm['id'], 'origin_packet_sha256': prior_packet[2], 'item_type': key[1],
                        'issue': issue, 'disposition': d, 'material': material, 'canonical_resolution': 'NOT_DECIDED_BY_YCIEL'})
        if material:
            result['material_blockers'].append('HISTORY:' + key[0] + ':' + key[1] + ':' + key[2])
    need(seen == set(issues), 'disposition missing for historical issue')
    result['history'] = {'prior_report_id': prior_id, 'prior_report_sha256': prior_hash,
                         'prior_packet_sha256': prior_packet[2], 'prior_readiness': prior['readiness'],
                         'strengths': prior['strengths'],
                         'issues': history, 'changed_inputs': changed, 'changed_scope': rev['changed_scope'],
                         'changed_contracts': [p for p in pm['files'] if p.startswith('contracts/') and pm['files'][p] != m['files'].get(p)]}
    result['limitations'].append('Historical dispositions/rechecks are proposals; semantic relevance and canonical resolution remain NarrativeLab-owned.')
    if result['material_blockers']:
        result['readiness'] = 'BLOCKED_MATERIAL'
    elif prior['readiness'] == 'INCOMPLETE':
        result['readiness'] = 'INCOMPLETE'
    elif history and result['readiness'] == 'REVIEW_PACKAGE_COMPLETE':
        result['readiness'] = 'REVISION_RECOMMENDED'
    return {'id': prior_id, 'sha256': prior_hash}


def md(value):
    # Reviewer text is content, never executable Markdown/HTML or a control label.
    s = html.escape(str(value)).replace('\n', ' ')
    return re.sub(r'([\\`*_{}\[\]()#!|])', r'\\\1', s)


def render_r1(result, packet):
    m = packet[1]

    def ref(loc, manifest=m):
        info = manifest['inputs'][loc['artifact_id']]
        link = '../../packets/' + manifest['id'] + '/' + info['path']
        detail = (md(loc['region']) + ': ' + md(loc['observation']) if 'region' in loc else
                  f'L{loc["start"]}–{loc["end"]}: “{md(loc["quote"])}”')
        return f'[{loc["artifact_id"]}]({link}) · {detail}'

    recommendations = {
        'BLOCKED_MATERIAL': 'Xử lý vấn đề trọng yếu trước khi quyết định tiếp tục.',
        'INCOMPLETE': 'Bổ sung phần review thiếu, không hợp lệ hoặc chưa hoàn tất trong scope.',
        'REVISION_RECOMMENDED': 'Coordinator xem các đề nghị sửa và disposition trước khi chuyển bước.',
        'REVIEW_PACKAGE_COMPLETE': 'Hồ sơ đủ trong phạm vi khai báo; chuyển coordinator xem xét nội dung và giới hạn.'}
    if result['material_blockers'] and all(b.startswith('HISTORY:') for b in result['material_blockers']):
        recommendations['BLOCKED_MATERIAL'] = ('Đối soát finding bản nháp và bằng chứng kiểm lại tại NarrativeLab; '
                                               'wrapper chưa có quyết định canonical, không kết luận bản cuối còn sai.')
    lines = ['# Báo cáo hỗ trợ quyết định biên tập', '',
             '**FIXTURE — dữ liệu dựng sẵn; chưa chạy reviewer thật.**' if result['mode'] == 'fixture' else
             '**LIVE — chỉ áp dụng cho phiên bản được ghi trong báo cáo này.**', '',
             f'**{md(m["script_id"])} / {md(m["version"])}** · {md(m["stage"])}', '',
             '**Đề nghị tiếp theo:** ' + recommendations[result['readiness']], '',
             'Phạm vi yêu cầu: ' + md(m['review_scope']), '',
             f'Trạng thái hồ sơ: **{result["readiness"]}**. Đây là tư vấn; NarrativeLab giữ G3/G4, owner giữ G5.', '']
    if result['material_blockers']:
        lines += ['**Vấn đề trọng yếu còn phải đối soát:** ' + md(', '.join(result['material_blockers'])), '']
    if result['missing']:
        lines += ['Thiếu lượt cần cho stage này: ' + ', '.join(result['missing']) + '.', '']
    for i in result['invalid']:
        lines += [f'Review {i["role"]} không hợp lệ: ' + md('; '.join(i['errors'])), '']
    missing = [k + ' (' + c['status'] + ')' for k, c in result['coverage'].items() if c['status'] != 'ASSESSED']
    lines += ['**Chưa đánh giá đầy đủ / không áp dụng:** ' + (md('; '.join(missing)) or 'Xem giới hạn từng mục.'), '',
              'Không bắt buộc trong stage này: ' + (', '.join(result['not_required']) or 'Không có') + '.', '',
              '## Điểm mạnh cần giữ', '']
    for s in result['strengths']:
        lines += ['- ' + md(s['summary']) + ' — ' + '; '.join(ref(e) for e in s['evidence'])]
    if not result['strengths']:
        lines += ['Chưa có điểm mạnh được gửi kèm bằng chứng hợp lệ.']
    lines += ['', '## Ưu tiên sửa', '']
    for f in result['findings']:
        lines += [f'### {f["origin_role"]}:{f["id"]} · {f["severity"]} · {md(f["category"])}', '',
                  md(f['summary']), '', ref(f['locator']), '',
                  '- Lập luận: ' + md(f['reasoning']), '- Tác động: ' + md(f['impact']),
                  '- Đề nghị: ' + md(f['proposed_change']), '- Kiểm lại: ' + md(f['verification']),
                  '- Giới hạn / cân nhắc: ' + md(f['limitation']), '']
    if not result['findings']:
        lines += ['Không có finding hợp lệ mới; không suy rằng nội dung không có lỗi.']
    lines += ['', '## Nội dung và packaging đã kiểm', '']
    if m['thumbnail']['kind'] == 'concept':
        lines += ['**Chỉ concept**: chưa đánh giá bố cục, typography, độ đọc, tương phản hoặc chất lượng ảnh thật.', '']
    for cap, c in result['coverage'].items():
        lines += [f'- **{cap} — {c["status"]} / {c["modality"]}**: ' + md(c['rationale'])]
        lines.extend('  Căn cứ: ' + ref(e) for e in c['evidence'])
    lines += ['', 'Attention risk/độ rõ khi nghe ở đây là nhận xét văn bản; chưa có đo retention hoặc thử với người nghe.', '',
              '## Integrity trong phạm vi audit', '']
    for c in result['claims']:
        lines += [f'### S4:{c["id"]} · {c["status"]} · {c["label"]}', '', ref(c['locator']), '',
                  md(c['reasoning']), '', 'Oracle: ' + ('; '.join(ref(e) for e in c['oracle']) or 'Chưa có.'), '',
                  'Phụ thuộc: ' + md(', '.join(c['dependencies'])), '',
                  'Cần làm: ' + md(c['required_action']), '', 'Giới hạn: ' + md(c['limitations']), '']
    if not result['claims']:
        lines += ['Chưa có audit claim cho bản này; ở draft_review, S4 không bắt buộc.']
    if 'history' in result:
        h = result['history']
        lines += ['', '## Bản nháp và kiểm lại', '',
                  f'[Báo cáo gốc](../{h["prior_report_id"]}/report.md) · trạng thái lúc review: {h["prior_readiness"]}.', '',
                  'Phạm vi sửa: ' + md(h['changed_scope']), '',
                  'Inputs đã đổi: ' + md(', '.join(h['changed_inputs']) or 'Không đổi bytes input.'), '',
                  '**Finding lịch sử chưa được YCIEL đóng.** Recheck chỉ xác nhận có gói bằng chứng liên kết; '
                  'coordinator phải kiểm tính liên quan và ghi quyết định tại NarrativeLab.', '']
        pm = load('packet', load('report', h['prior_report_id'])[1]['packet_id'])[1]
        for strength in h['strengths']:
            lines += ['- Điểm mạnh từ bản nháp (chưa tái đánh giá ở bản cuối): ' + md(strength['summary'])
                      + ' — ' + '; '.join(ref(e, pm) for e in strength['evidence'])]
        for row in h['issues']:
            f, d = row['issue'], row['disposition']
            pm = load('packet', row['origin_packet_id'])[1]
            lines += [f'- **{md(f["origin_review"])}:{f["id"]} / {md(row["origin_version"])}**'
                      + (' · MATERIAL HOLD' if row['material'] else '') + ': ' + md(f.get('summary', f.get('reasoning'))),
                      '  Căn cứ bản gốc: ' + ref(f['locator'], pm),
                      '  Đề xuất ' + md(d['action']) + ': ' + md(d['reason']),
                      '  Cần kiểm lại: ' + md(d['required_recheck'])]
            lines.extend('  Bằng chứng hiện tại: ' + ref(e) for e in d['evidence'])
        if h['changed_contracts']:
            lines += ['Contracts đã đổi giữa hai snapshot: ' + md(', '.join(h['changed_contracts']))]
    elif m['stage'] == 'final_integrity':
        lines += ['', 'Chưa liên kết report bản nháp: báo cáo này chỉ là audit hiện tại, không chứng minh lịch sử G3.']
    lines += ['', '## Bước tiếp theo và giới hạn', '',
              'NarrativeLab nhận finding, quyết định disposition, giao tác giả sửa rồi kiểm lại đúng phạm vi. '
              'Owner duyệt bản cuối riêng. Bản thay đổi không kế thừa approval của bản trước.', '']
    lines.extend('- ' + md(s) for s in dict.fromkeys(result['limitations'] + result['source_limitations']))
    lines += ['', '## Nguồn gốc hồ sơ', '', f'Script SHA-256: `{result["script_sha256"]}`.', '',
              f'Packet SHA-256: `{result["packet_sha256"]}`.', '',
              '[Dữ liệu báo cáo đầy đủ](report.json). Hash/metadata không xác thực độc lập, đúng nghĩa hoặc thực thi thật.', '']
    for role, r in result['reviews'].items():
        link = '../../reviews/' + r['bundle_id']
        lines += [f'- {role} {r["status"]} / {r["mode"]}: {md(r["actor_id"])}; '
                  f'[Raw]({link}/raw.md) · [Normalized và read scope]({link}/normalized.json) · [Receipt]({link}/execution.json).',
                  '  Disposition: ' + md(r['disposition'])]
        if role == 'S3':
            lines += ['  Theo brief: ' + md(r['brief_assessment'])]
        else:
            lines += ['  Audit scope: ' + md(r['audit_scope']), '  Chưa kiểm: ' + md('; '.join(r['uninspected']))]
    return ('\n'.join(lines) + '\n').encode('utf-8')


def render(result, packet):
    if result['format'] == 'yciel.synthesis/2':
        return render_r1(result, packet)
    m = packet[1]

    def ref(loc):
        info = m['inputs'][loc['artifact_id']]
        link = '../../packets/' + m['id'] + '/' + info['path']
        return f'[{loc["artifact_id"]} L{loc["start"]}–{loc["end"]}]({link}) · `{loc["sha256"][:12]}` · “{md(loc["quote"])}”'

    lines = ['# Gói hỗ trợ biên tập', '',
             '**FIXTURE — minh họa kỹ thuật, không phải review thực.**' if result['mode'] == 'fixture'
             else '**LIVE — báo cáo chỉ cho snapshot được ghi bên dưới.**', '',
             f'**{result["readiness"]}** · {md(result["script_id"])} / {md(result["version"])}', '',
             f'Script SHA-256: `{result["script_sha256"]}`.', '',
             '**Không thay đổi G3/G4/G5.** Không nhập foundation, không tự cấp quyền xuất bản. '
             'REVIEW_PACKAGE_COMPLETE chỉ nói đủ hồ sơ review trong phạm vi khai báo; không xác nhận mọi claim đúng.', '',
             '## Việc cần xử lý trước', '']
    lines += ['- Thiếu lượt: ' + ', '.join(result['missing'])] if result['missing'] else []
    for item in result['invalid']:
        lines.append(f'- {item["role"]}: review không hợp lệ — {md("; ".join(item["errors"]))}. Giữ raw trong bundle.')
    if result['material_blockers']:
        lines.append('- Cần xử lý bằng chứng/lỗi trọng yếu: ' + ', '.join(result['material_blockers']) + '.')
    if not result['missing'] and not result['invalid'] and not result['material_blockers']:
        lines.append('- Xem findings, phạm vi chưa kiểm và disposition bên dưới trước khi quyết định.')
    lines += ['', '## Phạm vi và người thực hiện', '']
    for role, r in result['reviews'].items():
        link = '../../reviews/' + r['bundle_id']
        lines += [f'- **{role} {r["status"]} / {r["mode"]}**: {md(r["actor_id"])}; execution `{md(r["execution_id"])}`. '
                  f'[Raw]({link}/raw.md) · [Normalized]({link}/normalized.json) · [Receipt]({link}/execution.json).',
                  '  Phạm vi khai báo: ' + md(json.dumps(r['read_scope'], ensure_ascii=False)),
                  '  Disposition của reviewer: ' + md(r['disposition'])]
        if role == 'S3':
            lines += ['  Own-brief: ' + md(r['brief_assessment']),
                      '  Packaging: ' + r['promise']['status'] + ' — ' + md(r['promise']['rationale'])]
            lines.extend('  Căn cứ packaging/promise: ' + ref(e) for e in r['promise']['evidence'])
        else:
            lines.append('  Audit scope: ' + md(r['audit_scope']))
            lines.extend('  Chưa kiểm: ' + md(s) for s in r['uninspected'])
    lines += ['', '## Những điểm cần giữ', '']
    for s in result['strengths']:
        lines.append(f'- {md(s["summary"])} ({s["origin_role"]}); ' + '; '.join(ref(e) for e in s['evidence']))
    if not result['strengths']:
        lines.append('Chưa có strengths hợp lệ trong gói này.')
    lines += ['', '## Findings theo ưu tiên', '']
    for f in result['findings']:
        lines += [f'### {f["origin_role"]}:{f["id"]} · {f["severity"]}' + (' · MATERIAL HOLD' if f['material_hold'] else ''), '',
                  md(f['summary']), '', ref(f['locator']), '',
                  '- Tác động: ' + md(f['impact']), '- Đề nghị sửa: ' + md(f['proposed_change']),
                  '- Kiểm lại: ' + md(f['verification']), '- Giới hạn/counterevidence: ' + md(f['limitation']), '']
    if not result['findings']:
        lines.append('Không có finding hợp lệ được gửi; không suy rằng script không có lỗi.')
    lines += ['', '## Integrity theo claim', '']
    for c in result['claims']:
        lines += [f'### {c["id"]} · {c["status"]} trong phạm vi · {c["label"]}', '', ref(c['locator']), '',
                  md(c['reasoning']), '', 'Oracle: ' + ('; '.join(ref(e) for e in c['oracle']) or 'Không có — chưa được kiểm chứng.'), '',
                  'Dependencies: ' + ', '.join(c['dependencies']) + '.', '',
                  'Cần làm: ' + md(c['required_action']), '', 'Giới hạn: ' + md(c['limitations']), '']
    lines += ['', '## Giới hạn và bước tiếp theo', '']
    lines.extend('- ' + md(s) for s in dict.fromkeys(result['limitations']))
    lines += ['', 'Coordinator kiểm thực thi thật và chọn giữ/sửa theo brief. Writer sửa ở workflow hiện có; '
              'nếu đổi bytes, tạo packet mới và recheck scope liên quan. Chủ sở hữu duyệt bản cuối; '
              'thread Narrative Lab giữ quyền cập nhật state/gates. Không dùng báo cáo này làm quyết định tự động.', '']
    return '\n'.join(lines).encode('utf-8')


def report(packet_id, s3, s4, name, prior=None, revision=None):
    packet = load('packet', packet_id)
    result, dependencies = synthesize(packet, {'S3': s3, 'S4': s4})
    files, metadata = {}, {'packet_id': packet_id, 'packet_sha256': packet[2], 'reviews': dependencies}
    need(bool(prior) == bool(revision), 'prior-report and revision must be supplied together')
    if prior:
        files['revision.json'] = read(revision)
        metadata['prior_report'] = link_history(result, packet, prior, files['revision.json'])
    files.update({'report.json': encode(result), 'report.md': render(result, packet)})
    return seal('report', name, files, metadata)


def check(kind, name, source_current=None):
    dest, m, digest = load(kind, name)
    if kind in {'review', 'report'}:
        packet = load('packet', m['packet_id'])
        need(packet[2] == m['packet_sha256'], 'upstream packet changed')
        if kind == 'review':
            validation, _, _ = read_review(name, packet)
            need(validation['status'] == 'VALID', 'review INVALID: ' + '; '.join(validation['errors']))
        else:
            for role, dep in m['reviews'].items():
                _, _, actual = read_review(dep['id'], packet, role)
                need(actual == dep['sha256'], 'upstream review changed')
            if packet[1].get('review_contract') == 2:
                result, _ = synthesize(packet, {role: dep['id'] for role, dep in m['reviews'].items()})
                if 'prior_report' in m:
                    dep = link_history(result, packet, m['prior_report']['id'], read(dest / 'revision.json'))
                    need(dep == m['prior_report'], 'upstream report changed')
                need(parse(read(dest / 'report.json')) == result, 'stored synthesis differs from recheck')
                need(read(dest / 'report.md') == render(result, packet), 'stored rendering differs from recheck')
    if source_current:
        source = Path(source_current).absolute()
        p = (dest, m, digest) if kind == 'packet' else packet
        for rel in CONTRACTS:
            need(sha(read(source / rel)) == p[1]['files']['contracts/' + rel], 'current contract drift: ' + rel)
    return dest, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('prepare')
    p.add_argument('--intake', required=True)
    p.add_argument('--narrative-lab', required=True)
    p.add_argument('--id', required=True)
    c = sub.add_parser('collect')
    for name in ['packet', 'review', 'raw', 'receipt', 'id']:
        c.add_argument('--' + name, required=True)
    r = sub.add_parser('report')
    r.add_argument('--packet', required=True)
    r.add_argument('--id', required=True)
    r.add_argument('--s3')
    r.add_argument('--s4')
    r.add_argument('--prior-report')
    r.add_argument('--revision')
    v = sub.add_parser('check')
    v.add_argument('--kind', choices=['packet', 'review', 'report'], required=True)
    v.add_argument('--id', required=True)
    v.add_argument('--source-current')
    args = parser.parse_args()
    try:
        if args.command == 'prepare':
            dest, digest = prepare(args.intake, args.narrative_lab, args.id)
        elif args.command == 'collect':
            dest, digest, validation = collect(args.packet, args.review, args.raw, args.receipt, args.id)
            print(json.dumps(dict(validation, path=str(dest), sha256=digest), ensure_ascii=False))
            return 0 if validation['status'] == 'VALID' else 2
        elif args.command == 'report':
            dest, digest = report(args.packet, args.s3, args.s4, args.id, args.prior_report, args.revision)
        else:
            dest, digest = check(args.kind, args.id, args.source_current)
        print(json.dumps({'status': 'OK', 'path': str(dest), 'sha256': digest}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'status': 'BLOCKED', 'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
