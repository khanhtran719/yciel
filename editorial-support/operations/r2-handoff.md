# R2 — hướng dẫn lần dùng thật tiếp theo

**R2_READY_AWAITING_ACTUAL_COMMISSION_INPUT. Chưa bắt đầu R2.** Commission dự kiến: FLAGSHIP-018. Owner đã cho phép dùng YCIEL tùy chọn trong một commission thật qua [quyết định R1](../evidence/r1/closure/owner-decision.json); đây không phải lệnh khởi chạy commission.

1. **Khi sử dụng:** sau khi NarrativeLab có draft D1 thực sự được đóng băng, coordinator chọn dùng YCIEL và bàn giao input. NarrativeLab dừng lượt trước khi YCIEL chạy; chỉ một invocation trong workflow hai lab. Không cần YCIEL ở bước research/architecture.
2. **Input:** project/script ID, version/hash, author, brief, content promise, full script, nguồn/ledger liên quan và limitations, review_scope, permission basis, current canonical contracts; title/thumbnail nếu có. Dùng [intake v2](input-contract.md), không chép cả lịch sử. Thiếu packaging không chặn script review; ảnh chưa inspect giữ VISUAL_ASSESSMENT_NOT_RUN.
3. **S3/S4:** YCIEL prepare P1 rồi dừng. NarrativeLab coordinator giao independent S3 trong workflow đang có, kèm supplement trong chính lượt review. Khi có raw/normalized/receipt thật, YCIEL collect/report rồi dừng để NarrativeLab disposition và tác giả gốc sửa. Không tạo một lượt reviewer cho từng tiêu chí.
4. **Draft/final:** D1/P1/S3 giữ nguyên binding. F1 có version/hash mới, P2 stage final_integrity, S4 chỉ audit F1. Final report tham chiếu draft qua prior-report/revision, không ép S3 toàn bộ lần hai để điền report. Coordinator chỉ định recheck cần thiết; không chuyển approval từ D1 sang F1.
5. **Output:** packet identity/input bindings, raw review, execution receipt, normalized strengths/findings/claims, material blockers/missing coverage, đề nghị sửa/kiểm lại, report Markdown/JSON và limitations theo [output contract](output-contract.md). Historical material issue vẫn cần canonical reconciliation; YCIEL không tự resolve hoặc cấp G3/G4/G5.
6. **Quan sát:** điền [mẫu live-use](live-use-observation-template.md) bằng dữ kiện thực: supported/unsupported findings, nhận/từ chối sửa, strengths, mismatches/invalid packages, normalization/coordination, calls/token/time nếu có và owner feedback. Tách usefulness của reviewer và wrapper; thiếu dữ kiện giữ NOT_RECORDED/NOT_RUN, không suy causal saving từ script tốt.
7. **Fallback:** NarrativeLab dùng S3/S4 trực tiếp nếu wrapper không phù hợp; không migration/rollback canonical state. Dùng [SOP](operating-procedure.md) và [checklist](first-use-checklist.md) cho mỗi lượt.

## Stop conditions

- Chưa có commission input hoặc chỉ thị bắt đầu: giữ trạng thái awaiting input, không tự làm research/draft/review.
- Invocation bên kia đang chạy, identity/hash/permission không rõ, hoặc current contracts drift: dừng giao gói để coordinator đối soát; không sửa snapshot cũ.
- Packet/receipt/locator không hợp lệ, output dở dang hoặc version mismatch: giữ attempt/bằng chứng, sửa đúng scope với ID mới; không relabel receipt cũ thành execution mới.
- Material HOLD hoặc thiếu oracle: giữ vấn đề rõ và dừng chuyển bước liên quan cho tới canonical disposition/recheck; không lấy score hoặc technical completeness để bỏ qua.
- Scope cần thêm quyền, dịch vụ, model calls ngoài workflow hoặc thay contract/ownership: dừng phần vượt scope và báo owner; không tự mở rộng R2/R3, market research, prediction, analytics platform hoặc Skills.

NarrativeLab giữ script, author/reviewer assignment, disposition, revision và G3/G4. Owner duyệt đúng final ở G5. KEEP_CURRENT_SYSTEM; không có production certification hoặc claim superiority/uplift/time saving/predictive validity.
