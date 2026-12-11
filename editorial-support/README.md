# Hỗ trợ biên tập tối thiểu

Python 3.9+, chỉ standard library. Công cụ đóng gói input, kiểm kết quả S3/S4 rồi xuất báo cáo Markdown/JSON để coordinator và chủ sở hữu xem. Không cài thêm gói, không gọi model, mạng, foundation hoặc Git.

**R1 đã ACCEPTED_WITH_LIMITATIONS**, operational status READY_FOR_BOUNDED_LIVE_EDITORIAL_USE. Live-use execution/human usefulness vẫn NOT_RUN; R2 chỉ sẵn hướng dẫn và chờ input. [Đóng release](operations/release-closure.md) · [handoff R2](operations/r2-handoff.md).

**R1 — điểm bắt đầu:** [bản bàn giao hiện tại](HANDOFF.md) · [quy trình tuần tự](operations/operating-procedure.md) · [nghiệm thu](operations/operational-acceptance.md).

R1 giữ wrapper hiện có và tái dùng S3/S4. Công việc mới dùng intake/review v2: stage draft_review chỉ cần S3, final_integrity chỉ cần S4; liên kết hai báo cáo bằng prior-report/revision, không đổi owner/state/gates. Title/concept/image có coverage riêng; thiếu packaging không ngăn review script. Hợp đồng v1 và toàn bộ bundles cũ vẫn được giữ nguyên.

- [Input/reviewer contract v2](operations/input-contract.md) và [output/revision contract](operations/output-contract.md).
- [Demo D1](evidence/r1/lifecycle-03/runs/reports/draft-report/report.md) → [demo F1](evidence/r1/lifecycle-03/runs/reports/final-report/report.md): fixture dựng sẵn, không có reviewer/model thực thi.
- [Bàn giao NarrativeLab](operations/narrativelab-handoff.md), [checklist](operations/first-use-checklist.md), [mẫu quan sát lần dùng thật](operations/live-use-observation-template.md).
- [Record kiểm chứng kỹ thuật R1 trước acceptance](evidence/r1/verification.json) và [ghi chú phạm vi/lỗi đã sửa](evidence/r1/verification-notes.md). Receipts R1 giữ nguyên; thay đổi prose lúc đóng nghiệm thu được đối soát riêng trong closure consistency, không làm thành một lượt test mới. Evidence trước R1 bên dưới là lịch sử, không dùng chứng nhận mã mới.

Kiểm tra cục bộ: `python3 -m unittest discover -s editorial-support -p 'test_*.py' -v`. Demo mới dùng `python3 editorial-support/demo_r1.py --narrative-lab /Users/trankhanh/MyFolder/narrative-lab --id lifecycle-new`; mỗi ID mới nằm trong evidence/r1, không đè attempt trước. Không chạy lại review 001–003 để minh họa.

## Legacy v1 — tham khảo hồ sơ cũ

Các lệnh dưới mô tả wrapper trước R1; **không thực thi lại các bản 001–003 đã duyệt**. Lệnh cho commission mới nằm trong SOP R1 ở trên.

Chạy từ root YCIEL. Mỗi ID phải mới; lệnh không ghi đè. Chỉ ghi vào `editorial-support/runs/`. Ví dụ đã chạy được giữ nguyên, khi thử lại hãy chọn ID khác.

```sh
python3 editorial-support/editorial.py prepare \
  --intake editorial-support/examples/approved-001.intake.json \
  --narrative-lab /Users/trankhanh/MyFolder/narrative-lab \
  --id review-next-001
```

`prepare` giữ nguyên bytes script, brief, packaging nếu có và evidence được khai. Chụp nguyên S3/S4 cùng chín file hợp đồng/tiêu chuẩn cần thiết, kiểm lại nguồn không đổi trong lúc chụp. Manifest + `READY.json` nhận biết output hoàn tất. Đường dẫn trong intake được tính từ thư mục chứa intake. Giới hạn mỗi file 8 MiB UTF-8; không nhận symlink. Nội dung Markdown/JSON là dữ liệu, không được chạy như lệnh.

1. Coordinator giao `REVIEW-S3.md` cho reviewer theo workflow hiện có. S3 đọc toàn script/brief trước, rồi mở nguồn khi cần. `REVIEW-S4.md` giao lượt integrity theo rủi ro. Wrapper không dispatch, chọn model hay tạo chat khác.
2. Giữ raw output thật. Copy `S3.template.json`/`S4.template.json` ra thư mục làm việc của reviewer/coordinator; điền metadata và normalize kết quả. Không chỉnh packet đã freeze. Template mặc định BLOCKED, chưa phải review.
3. Cung cấp receipt JSON theo mẫu dưới, từ thực thi đã xảy ra. Với output đã có format khác, coordinator tạo envelope mới và giữ reference/hash của raw; không chỉnh raw hoặc đổi nhãn self-review thành independent.
4. Nhận kết quả vào thư mục mới bằng `collect`; `report` tổng hợp phần có. Writer sửa và cập nhật state/gates tại workflow cũ; thay bytes thì tạo packet mới. Không lấy report của wrapper để tự cấp G3/G4/G5.

```sh
python3 editorial-support/editorial.py collect --packet review-next-001 \
  --review /absolute/path/S3.normalized.json \
  --raw /absolute/path/S3.raw.md --receipt /absolute/path/S3.execution.json \
  --id review-next-001-s3

python3 editorial-support/editorial.py collect --packet review-next-001 \
  --review /absolute/path/S4.normalized.json \
  --raw /absolute/path/S4.raw.md --receipt /absolute/path/S4.execution.json \
  --id review-next-001-s4

python3 editorial-support/editorial.py report --packet review-next-001 \
  --s3 review-next-001-s3 --s4 review-next-001-s4 --id owner-next-001

python3 editorial-support/editorial.py check --kind report --id owner-next-001
```

Bỏ `--s3` hoặc `--s4` nếu chưa có; report ghi thiếu, không giả định PASS. `collect` trả exit 2 khi normalized/receipt không hợp lệ, **vẫn giữ** raw, normalized, receipt và `validation.json` để sửa ở attempt mới. Corruption của một gói đã niêm phong hoặc chọn bundle sai packet/role bị chặn, không fallback sang review cũ. `report` exit 0 nghĩa là đã xuất báo cáo; hãy đọc `readiness`, không coi exit 0 là đạt nội dung. `check` kiểm hash/binding, không cấp verdict biên tập.

## Hợp đồng dữ liệu

[Intake demo](examples/demo.intake.json) và [intake 001](examples/approved-001.intake.json) là mẫu đầy đủ. `permission` là quyền dùng cục bộ do coordinator khai, không là xác minh pháp lý. Scope duy nhất `local_editorial_review`; không có upload/export/network. Fixture phải dùng `synthetic_fixture`, live dùng `owner_authorized`. Nguồn mới cần quyền và provenance thực trước khi thêm.

Mỗi normalized review có `format: yciel.review/1`, role, **hash manifest packet**, actor/execution thực, mode, status, read_scope, strengths, findings, limitations và disposition. S3 thêm full_read, brief_assessment và promise. S4 thêm audit_scope, uninspected và claims. Xem hai template trong packet và [fixture có điền](runs/reviews/demo-02-s3/normalized.json). Không thêm field tùy ý; format hiện tại không hỗ trợ score hoặc gate approval.

- Locator: `{artifact_id, sha256, start, end, quote}`. Dòng từ 1, tính bằng UTF-8 `splitlines()`, không đổi bytes gốc; quote phải xuất hiện nguyên văn, phân biệt hoa/thường trong range. Mọi evidence phải nằm trong read_scope đã khai. Nhiều range liền/đè nhau được gộp khi kiểm full read.
- S3 COMPLETE cần full script và brief. Packaging có input thì cần ASSESSED với locator từ cả packaging và script; không có asset giữ NOT_RUN. Không ép có finding; giữ strengths/counterevidence thực.
- Finding: ID riêng trong mỗi review, severity Critical/Major/Minor, confirmed, material_hold, affected, locator, summary, impact, proposed_change, verification, limitation. Report giữ origin bundle/hash và namespace S3/S4; không tự gộp findings có thể khác nhau. Không tự đánh dấu resolved theo disposition.
- S4 claim: ID, material, status PASS/FAIL/HOLD/NOT_RUN, label SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED/SIMULATION, locator, oracle list, reasoning, dependencies, required_action, limitations. PASS cần oracle khác chính claim; SIMULATION không được nâng thành VERIFIED thực tế chỉ từ oracle mô phỏng. Đây là ràng buộc cơ học, vẫn cần auditor xét applicability. Nêu rõ số/kỳ, chronology, quyền biết/quyết định, nguồn và simulation nào chưa kiểm trong uninspected.
- Một S4 COMPLETE chỉ hoàn tất phạm vi khai trong audit_scope; có thể chứa FAIL/HOLD/NOT_RUN. Claim material với một trong ba trạng thái này, hoặc finding confirmed Critical/material HOLD, luôn đưa report về BLOCKED_MATERIAL. Phần tốt không xóa blocker.

Receipt được truyền qua `--receipt` có cấu trúc sau (thay giá trị bằng thực tế; placeholder không phải chứng cứ):

```json
{
  "format": "yciel.execution/1",
  "packet_sha256": "hash manifest packet thực tế",
  "actor_id": "cùng actor_id trong normalized review",
  "execution_id": "cùng execution_id trong normalized review",
  "role": "S3",
  "mode": "self_review",
  "review_sha256": "hash bytes normalized JSON",
  "raw_sha256": "hash bytes raw review",
  "method": "Cách thực thi/normalize đã thực sự dùng",
  "evidence_reference": "Reference tới lượt thực thi/biên bản gốc có thật"
}
```

Dùng `shasum -a 256 /absolute/path/file` để lấy hash. Không lấy hash của JSON đã reformat thay cho bytes truyền vào. Receipt ở đây là envelope của coordinator: công cụ kiểm liên kết, **không authenticate actor, xác minh reference bên ngoài hay chứng minh độc lập**. Kiểm reference thực thi là trách nhiệm coordinator; không biến text `independent_review` thành bằng chứng G3. Khi có raw runtime receipt, giữ nguyên trong workflow gốc và reference chính xác, không tạo lịch sử execution giả.

## Đọc trạng thái và xử lý lỗi

|readiness|Ý nghĩa|
|---|---|
|INCOMPLETE|Thiếu/invalid/partial S3 hoặc S4; vẫn xem được phần hợp lệ|
|BLOCKED_MATERIAL|Có critical/material uncertainty/claim chưa kiểm hoặc sai; vẫn hiện các gap khác|
|REVISION_RECOMMENDED|Đủ lượt theo scope nhưng còn finding hoặc claim non-PASS cần xử lý|
|REVIEW_PACKAGE_COMPLETE|Đủ hồ sơ theo scope đã khai; không phải gate, quyết định xuất bản hoặc bảo đảm nội dung đúng|

Nếu process chết hoặc ghi lỗi, thư mục có thể dở dang; thiếu/sai READY luôn bị chặn. Kiểm process và files trước khi dùng ID mới. Không tự xóa lock/output, không retry cùng path. Không có transaction chống mất điện hoặc sandbox chống người có quyền sửa chương trình. Cùng lúc tạo một ID có đúng một writer thành công; snapshot/attempt sau dùng ID khác.

Snapshot không theo dõi live source sau khi prepare. Sửa script, brief hoặc evidence => packet mới, review/recheck mới đúng scope. Các finding material cũ vẫn thuộc canonical workflow Narrative Lab; wrapper không có chức năng resolve hoặc migration history. Tắt wrapper là quay về workflow hiện có, không rollback state bên nguồn.

## Demo và kiểm tra

```sh
python3 editorial-support/demo.py --narrative-lab /Users/trankhanh/MyFolder/narrative-lab --id demo-next
python3 -m unittest discover -s editorial-support -p 'test_*.py' -v
python3 editorial-support/verify_delivery.py
```

Demo dùng **fixture định trước**, không gọi reviewer/model. Nó minh họa gói có điểm cần giữ, lỗi timing tiền và material blocker. Việc nhận/xuất thật được kiểm; chất lượng review fixture không chứng minh năng lực S3/S4. Bản 001 chỉ dùng để kiểm input chính xác và missing-data; không chạy lại review hay thay approval đã có.

Phạm vi quyết định, invariant và giới hạn: [DESIGN.md](DESIGN.md). Bằng chứng **trước R1**, giữ nguyên: [verification.json](evidence/verification.json), [verification-notes.md](evidence/verification-notes.md). Chúng không chứng nhận revision R1; dùng record R1 ở đầu trang. Không có chứng nhận production-ready.
