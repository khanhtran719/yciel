# R2 — hướng dẫn lần dùng thật tiếp theo

**R2_READY_AWAITING_ACTUAL_COMMISSION_INPUT. Lần dùng thật YCIEL chưa bắt đầu; commission tiếp theo chưa được chọn.** Owner đã cho phép dùng YCIEL tùy chọn trong một commission thật qua [quyết định R1](../evidence/r1/closure/owner-decision.json). Hướng dẫn này chưa khởi chạy commission, reviewer hoặc packet; không yêu cầu nghiệm thu lại R1 cho cùng phạm vi đã được phép.

## Đối soát sau FLAGSHIP-018

Cập nhật ngày 11/12/2026 từ [hồ sơ nghiệm thu NarrativeLab](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-018/acceptance-d2.md) tại commit `8221a6384ce17292faa6e991b44767236172bc82` và [bàn giao D2](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-018/phase-r2.2-d2-handover.md). Hồ sơ bàn giao D2 là snapshot trước G5; hồ sơ nghiệm thu ghi quyết định mới nhất.

|Phần|Trạng thái thực tế|
|---|---|
|FLAGSHIP-018|Đã đóng tại D2; G1–G5 PASS, stage `accepted`|
|Bản được duyệt|`draft-d2.md`, SHA-256 `e9f2dd278ed935cbf3cb19e02f2ba57e109ef1805fce3fc2cfebff68924be18c`|
|Review đã thực hiện|S3 độc lập trên D1; S4 và hậu kiểm D2 do tác giả/coordinator thực hiện theo workflow NarrativeLab|
|YCIEL trên commission 018|Không dùng luồng `prepare → collect → report`; live-use execution `NOT_RUN`|
|Human usefulness của YCIEL|`NOT_RUN`; chưa có quan sát lần dùng thật|

Các hoạt động chuyển lệnh, kiểm tra tiến độ và đưa toàn văn trong thread YCIEL không phải execution của wrapper. Không hồi tố packet/receipt hoặc gán review/approval của 018 cho một lần YCIEL chưa xảy ra. Giữ nguyên D2 đã duyệt và canonical state của NarrativeLab.

R2 ở đây chỉ lần dùng thật của YCIEL, không phải các phase R2 của FLAGSHIP-018. Các hồ sơ closure R1 tại commit `35b8565be616f4d312f7e0508875465ca4d16ef1` còn ghi 018 là commission dự kiến theo thời điểm cũ; chúng được giữ nguyên. Cập nhật hướng dẫn này không sửa evidence/receipts lịch sử hoặc tuyên bố một lượt test mới.

## Phương án cho commission tiếp theo

Chọn một commission vốn cần được thực hiện và đã được giao trong NarrativeLab; dùng YCIEL tùy chọn tại lượt review thật đầu tiên. Không tạo commission chỉ để lấp mẫu quan sát hoặc chạy lại review 018. Tái dùng [SOP tuần tự](operating-procedure.md), [checklist](first-use-checklist.md) và các contracts hiện có.

1. **Khi sử dụng:** sau khi NarrativeLab có draft D1 thực sự được đóng băng, coordinator chọn dùng YCIEL và bàn giao input. Mỗi bên dừng lượt trước khi bên kia chạy; đối soát task đang active ở mỗi lần bàn giao, chỉ một invocation trong workflow hai lab. Không cần YCIEL ở bước research/architecture.
2. **Input:** project/script ID, version/hash, author, brief, content promise, full script, nguồn/ledger liên quan và limitations, review_scope, permission basis, current canonical contracts; title/thumbnail nếu có. Dùng [intake v2](input-contract.md), không chép cả lịch sử. Thiếu packaging không chặn script review; ảnh chưa inspect giữ VISUAL_ASSESSMENT_NOT_RUN.
3. **S3:** YCIEL prepare P1 rồi dừng. NarrativeLab coordinator giao independent S3 trong workflow đang có, kèm supplement trong chính lượt review. Khi có raw/normalized/receipt và execution reference thật, YCIEL collect/report rồi dừng để NarrativeLab disposition và tác giả gốc sửa. Không chạy S3 trước rồi thêm một S3 riêng cho wrapper; không tạo một lượt reviewer cho từng tiêu chí. Việc chuẩn hóa phải truy về raw, không bổ sung nhận xét mà reviewer chưa thực hiện.
4. **Draft/final và S4:** D1/P1/S3 giữ nguyên binding. F1 có version/hash mới, P2 stage final_integrity, S4 chỉ audit F1 cùng dependencies/recheck liên quan. NarrativeLab giữ cách phân công S4 theo workflow; nếu tác giả tự hậu kiểm thì khai đúng self-review, không đổi nhãn thành independent review. YCIEL collect S4 và xuất final report tham chiếu draft qua prior-report/revision, không ép S3 toàn bộ lần hai để điền report. Coordinator chỉ định recheck cần thiết; không chuyển approval từ D1 sang F1. F1 là nhãn bản sửa trong hướng dẫn; giữ tên/version canonical thực tế của commission khi lập intake.
5. **Output:** packet identity/input bindings, raw review, execution receipt, normalized strengths/findings/claims, material blockers/missing coverage, đề nghị sửa/kiểm lại, report Markdown/JSON và limitations theo [output contract](output-contract.md). Historical material issue vẫn cần canonical reconciliation; YCIEL không tự resolve hoặc cấp G3/G4/G5.
6. **Quan sát:** điền [mẫu live-use](live-use-observation-template.md) bằng dữ kiện thực: supported/unsupported findings, nhận/từ chối sửa, strengths, mismatches/invalid packages, normalization/coordination, calls/token/time nếu có và owner feedback. Tách usefulness của reviewer và wrapper; thiếu dữ kiện giữ NOT_RECORDED/NOT_RUN, không suy causal saving từ script tốt.
7. **Fallback:** NarrativeLab dùng S3/S4 trực tiếp nếu wrapper không phù hợp; không migration/rollback canonical state. Dùng [SOP](operating-procedure.md) và [checklist](first-use-checklist.md) cho mỗi lượt.

Sau lần dùng thật, coordinator và owner xem riêng chất lượng reviewer và giá trị của wrapper: có giữ đúng phiên bản/provenance, report có giúp quyết định, normalization và bàn giao tốn thêm công gì. Dùng các lựa chọn trong mẫu quan sát: `CONTINUE_OPTIONAL_USE`, `SIMPLIFY_WORKFLOW`, `TARGETED_FIX_REQUIRED`, `KEEP_EXISTING_NARRATIVELAB_WORKFLOW` hoặc `INCONCLUSIVE`. Không đặt quota finding, điểm số hay mục tiêu tiết kiệm giả định; một commission không chứng minh superiority, uplift hoặc causal time saving. Chỉ cân nhắc sửa công cụ khi có lỗi/friction thực tế trong phạm vi được giao.

## Stop conditions

- Chưa có commission input hoặc chỉ thị bắt đầu: giữ trạng thái awaiting input, không tự làm research/draft/review.
- Invocation bên kia đang chạy, identity/hash/permission không rõ, hoặc current contracts drift: dừng giao gói để coordinator đối soát; không sửa snapshot cũ.
- Packet/receipt/locator không hợp lệ, output dở dang hoặc version mismatch: giữ attempt/bằng chứng, sửa đúng scope với ID mới; không relabel receipt cũ thành execution mới.
- Material HOLD hoặc thiếu oracle: giữ vấn đề rõ và dừng chuyển bước liên quan cho tới canonical disposition/recheck; không lấy score hoặc technical completeness để bỏ qua.
- Scope cần thêm quyền, dịch vụ, model calls ngoài workflow hoặc thay contract/ownership: dừng phần vượt scope và báo owner; không tự mở rộng R2/R3, market research, prediction, analytics platform hoặc Skills.

NarrativeLab giữ script, author/reviewer assignment, disposition, revision và G3/G4. Owner duyệt đúng final ở G5. KEEP_CURRENT_SYSTEM; không có production certification hoặc claim superiority/uplift/time saving/predictive validity.
