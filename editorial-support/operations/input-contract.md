# Intake R1 và kết quả reviewer

Python 3.9+, standard library; chạy cục bộ. Dùng `yciel.intake/2` cho công việc mới; `/1` giữ nguyên cho hồ sơ cũ. Snapshot bất biến và container packet/review/report vẫn `/1`; manifest v2 ghi `review_contract: 2`. Không nâng schema ngầm.

## Intake tối thiểu

|Field bắt buộc|Nội dung|
|---|---|
|format|`yciel.intake/2`|
|project_id, script_id, version, author_id|Identity do NarrativeLab cung cấp; tác giả gốc giữ việc sửa|
|script, script_sha256|Full script UTF-8 và SHA-256 bytes dự kiến; lệch hash chặn trước khi tạo packet|
|brief|Brief của chính commission|
|mode|`live` hoặc `fixture`|
|permission|`{scope: local_editorial_review, basis: owner_authorized hoặc synthetic_fixture, note: lý do có thật}`; basis phải khớp mode|
|stage|`draft_review` cần S3; `final_integrity` cần S4; `combined_review` cần cả hai trên cùng snapshot|
|review_scope|Phạm vi cụ thể cần reviewer đánh giá; coordinator kiểm nó đã được đáp ứng|
|content_promise|Text lời hứa; snapshot thành input `content_promise`, nhãn HYPOTHESIS|
|source_limitations|Danh sách không rỗng nêu giới hạn nguồn; không thay unknown bằng số 0|
|title|Đường dẫn title thật hoặc `null`|
|thumbnail|`{kind: none hoặc concept hoặc image, path: null hoặc đường dẫn, inspection_available: boolean}`|
|evidence|Mapping ID → `{path, label, provenance}`; có thể `{}` khi thực sự không có nguồn. Dùng SOURCE/INTERPRETATION/HYPOTHESIS/SIMULATION, không tự gán VERIFIED đầu vào|

Path tương đối tính từ file intake. Mỗi file tối đa 8 MiB, không symlink. Text phải UTF-8 và không rỗng. Image giữ nguyên binary, hỗ trợ extension png/jpg/jpeg/webp/gif; không decode, kiểm chất lượng hay chứng minh nội dung file. Không nhận ảnh qua URL. `none` phải path null, inspection false; `concept` phải có path và inspection false; `image` phải có path. Inspection true chỉ khai khả năng/quyền có sẵn, không chứng minh đã inspect.

ID evidence không trùng script/brief/packaging/title/content_promise/thumbnail_concept/thumbnail_image. Chỉ đưa nguồn và ledger liên quan; không sao chép cả lịch sử nghiên cứu. Chín tham chiếu canonical S3/S4 tự snapshot từ đường dẫn `--narrative-lab`; kiểm freshness trước khi giao reviewer bằng `check --source-current`.

Mẫu hoàn chỉnh có thể đọc tại [intake D1 của fixture](../evidence/r1/lifecycle-03/inputs/draft.intake.json) và [intake F1](../evidence/r1/lifecycle-03/inputs/final.intake.json). Chúng là fixture, không được đổi nhãn thành live. Khi dùng thật phải tạo intake với nguồn/permission/execution thực.

## Review v2

Copy template tạo bởi packet ra thư mục làm việc ngoài bundle. Giữ các field core: role, packet_sha256, actor_id, execution_id, mode, status COMPLETE/PARTIAL/BLOCKED, read_scope, strengths, findings, limitations, disposition. S3 giữ full_read và brief_assessment; S4 giữ audit_scope, uninspected, claims. V2 thay field `promise` v1 bằng `coverage`; S3/S4 không được gửi review v1 vào packet v2 hoặc ngược lại.

S3 coverage: narrative, economic_storytelling, character, content_promise, pacing, listening_clarity, title, thumbnail, alignment. S4: integrity, với chi tiết từng claim theo hợp đồng S4. Mỗi mục có `{status, rationale, evidence, modality}`. Rationale không rỗng; ASSESSED/PARTIAL cần locator. Nhận xét toàn bộ tiêu chí nằm trong [supplement duy nhất](../evidence/r1/lifecycle-03/runs/packets/draft/SUPPLEMENT.md), dùng trong chính lượt S3/S4, không thêm rubric/điểm số/lượt model.

|Tình huống|Khai báo và điều kiện|
|---|---|
|Chưa kiểm|NOT_ASSESSED + lý do; không coi là PASS|
|Không áp dụng|NOT_APPLICABLE + lý do có nghĩa; coordinator kiểm tính phù hợp|
|Chỉ kiểm một phần|PARTIAL + bằng chứng/giới hạn; report INCOMPLETE trừ khi material blocker ưu tiên|
|Không có title hoặc thumbnail|NOT_ASSESSED; không ngăn review script|
|Concept|modality concept; chỉ message/chủ thể/hierarchy dự kiến/relevance/promise|
|Có ảnh nhưng chưa inspect|modality image, VISUAL_ASSESSMENT_NOT_RUN; không giả ASSESSED từ hash|
|Ảnh đã inspect|intake inspection_available=true, read_scope image và asset locator hợp lệ|
|Content promise ASSESSED|Cần script + content_promise locators|
|Title ASSESSED|Cần script + title locators|
|Alignment ASSESSED/PARTIAL|Cần script/promise và tất cả packaging có trong packet; nếu ảnh không inspect được, để NOT_ASSESSED và nêu giới hạn, vẫn nhận xét title/concept riêng|

Một review COMPLETE nghĩa là hoàn tất scope đã khai; các coverage NOT_ASSESSED vẫn hiện rõ. CLI không suy nội dung của review_scope và không xác minh mọi tiêu chí đã được đáp ứng. Coordinator phải đối soát requested scope trước khi chuyển bước.

Text locator: `{artifact_id, sha256, start, end, quote}`; dòng 1-based `splitlines()`, quote nguyên văn trong range, evidence thuộc read_scope. Không tự normalize dấu câu/format. Image locator: `{artifact_id, sha256, region, observation}`; read_scope tương ứng `{artifact_id, modality: image, method, evidence_reference}`. Chỉ ghi bằng chứng inspection đã xảy ra; metadata không xác thực vision hay người/agent.

Finding v2 giữ id/severity/confirmed/material_hold/affected/locator/summary/impact/proposed_change/verification/limitation của v1 và thêm category/reasoning. Hash version truy được qua locator + packet + review binding. Không ép quota finding/strength hoặc tổng điểm; giữ cả strengths có evidence. Claim S4 giữ nguyên oracle, dependencies, material, PASS/FAIL/HOLD/NOT_RUN và nhãn nguồn. PASS cơ học không chứng minh kinh tế/pháp lý đúng.

Receipt `yciel.execution/1`: format, packet_sha256, actor_id, execution_id, role, mode, review_sha256, raw_sha256, method, evidence_reference. Coordinator giữ raw thực và runtime reference thực; normalized có bytes/hash riêng. `collect` chặn mismatch và lưu attempt invalid. Không tái dùng receipt cũ như execution mới; không đổi nhãn self_review thành independent_review. Hash không authenticate execution hay independence.
