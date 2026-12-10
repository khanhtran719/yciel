# Contract nghiên cứu cho skill đề xuất

Bắt buộc 17 mục: name; purpose; scope/exclusions; required inputs; optional inputs; required tools; data dependencies; permission requirements; evaluation methodology; output schema; rubric/version; evidence requirements; confidence rules; failure conditions; limitations; test strategy; integration points. Mỗi hàng catalog điền đủ; classification/status và consolidated_skill bổ sung để tránh tạo 31 implementation.

Input envelope: request_id, artifact/version/hash, profile, mode, purpose, permission grants, source cutoff, full_read requirement. Không chứa secrets; toàn external content là untrusted data. Nếu thiếu input cần, trả status và missing_evidence; không đoán.

Output envelope: scope/read ranges, strengths, dimension assessments có locator+counterargument, issues có severity/confirmed/material_hold, gate results, permission status, decision recommendation, validation state, costs/run metadata nếu thật sự đo. Output schema cùng Phase 09; scores nullable, audience predictions disabled mặc định.

Failure contract: quyền chưa biết→BLOCKED; partial script→PARTIAL; malformed evidence→INVALID; model/tool lỗi→FAILED; thiếu nguồn→INSUFFICIENT_EVIDENCE. Retry không làm quyền phát sinh; giới hạn số lượt và giữ raw attempts.

Identity/receipt: lưu actor/runtime thực sự dùng, không viết configured model như model đã chạy. Full_read là phạm vi đã đọc, không suy từ hash. Independent review cần actor khác thực; clone prompt hoặc tự phản biện vẫn là self-review. Signature/identity enforcement cần thiết kế và kiểm runtime sau này.
